"""Compilador y ejecutor sandbox offline para Kotlin 2.2 (JVM + Coroutines).

Localiza automáticamente el JDK 21 y los JARs de `kotlin-compiler-embeddable`,
`kotlin-stdlib` y `kotlinx-coroutines-core-jvm` en la caché local de Gradle
(sin descargas ni dependencias externas).
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time
from pathlib import Path

from courses.compose_preview import render_compose_svg_data_uri
from courses.compose_shim import COMPOSE_SHIM_CLASSES, COMPOSE_SHIM_KT, needs_compose_shim
from courses.csharp_runner import snapshot_sandbox

BASE_DIR = Path(__file__).resolve().parent.parent
KOTLIN_CACHE_DIR = BASE_DIR / ".kotlin_cache"

KOTLIN_LOCK = threading.Lock()
_TOOLCHAIN_CACHE: dict | None = None

KT_ERROR_RE = re.compile(r"Main\.kt:(\d+):(\d+):\s*error:\s*(.+)$")
ANY_KT_ERROR_RE = re.compile(r":(\d+):(\d+):\s*error:\s*(.+)$")

INTERNAL_KT_FILES = {
    "Main.kt",
    "_Harness.kt",
    "_ComposeKit.kt",
    "_app.jar",
    "_kt_result.json",
    "_compose_tree.json",
    "prueba_extra.txt",
    "test_log.txt",
    "resumen_test.json",
    "nota_test.json",
}


def _find_jar(gradle_root: Path, group: str, artifact: str, preferred_version: str | None = None) -> Path | None:
    base = gradle_root / group / artifact
    if not base.is_dir():
        return None
    if preferred_version:
        vdir = base / preferred_version
        if vdir.is_dir():
            for p in vdir.rglob("*.jar"):
                if not p.name.endswith(("-sources.jar", "-javadoc.jar")):
                    return p
    candidates = [
        p for p in base.rglob("*.jar")
        if not p.name.endswith(("-sources.jar", "-javadoc.jar"))
    ]
    if not candidates:
        return None
    candidates.sort(key=lambda p: str(p))
    return candidates[-1]


def discover_toolchain() -> dict:
    global _TOOLCHAIN_CACHE
    if _TOOLCHAIN_CACHE is not None:
        return _TOOLCHAIN_CACHE

    home = Path.home()
    java_name = "java.exe" if os.name == "nt" else "java"
    java_exe = None
    jdks_dir = home / ".jdks"
    if jdks_dir.is_dir():
        for name_pref in ("ms-21", "corretto-21", "temurin-21", "openjdk-21", "dragonwell-21", "21", "17"):
            for d in sorted(jdks_dir.iterdir()):
                cand = d / "bin" / java_name
                if d.is_dir() and name_pref in d.name.lower() and cand.is_file():
                    java_exe = str(cand)
                    break
            if java_exe:
                break
    if not java_exe:
        jh = os.environ.get("JAVA_HOME")
        if jh and (Path(jh) / "bin" / java_name).is_file():
            java_exe = str(Path(jh) / "bin" / java_name)
    if not java_exe:
        java_exe = shutil.which("java")

    gradle_root = home / ".gradle" / "caches" / "modules-2" / "files-2.1"
    compiler_jar = _find_jar(gradle_root, "org.jetbrains.kotlin", "kotlin-compiler-embeddable")
    kt_ver = compiler_jar.parent.parent.name if compiler_jar else None

    stdlib_jar = _find_jar(gradle_root, "org.jetbrains.kotlin", "kotlin-stdlib", kt_ver)
    script_jar = _find_jar(gradle_root, "org.jetbrains.kotlin", "kotlin-script-runtime", kt_ver)
    coroutines_jar = _find_jar(gradle_root, "org.jetbrains.kotlinx", "kotlinx-coroutines-core-jvm")
    annotations_jar = _find_jar(gradle_root, "org.jetbrains", "annotations")

    # Fallback Linux/instalación estándar de kotlinc (/opt/kotlinc/lib, KOTLIN_HOME/lib, .kotlin_libs)
    if not compiler_jar or not stdlib_jar:
        lib_dirs = []
        if os.environ.get("KOTLIN_HOME"):
            lib_dirs.append(Path(os.environ["KOTLIN_HOME"]) / "lib")
        lib_dirs.extend([
            BASE_DIR / ".kotlin_libs",
            Path("/opt/kotlinc/lib"),
            Path("/usr/share/kotlin/lib"),
            Path("/usr/local/lib/kotlinc/lib"),
        ])
        for ld in lib_dirs:
            if not ld.is_dir():
                continue
            if not compiler_jar:
                for cand in (ld / "kotlin-compiler.jar", ld / "kotlin-compiler-embeddable.jar"):
                    if cand.is_file():
                        compiler_jar = cand
                        break
            if not stdlib_jar and (ld / "kotlin-stdlib.jar").is_file():
                stdlib_jar = ld / "kotlin-stdlib.jar"
            if not script_jar and (ld / "kotlin-script-runtime.jar").is_file():
                script_jar = ld / "kotlin-script-runtime.jar"
            if not annotations_jar and (ld / "annotations-13.0.jar").is_file():
                annotations_jar = ld / "annotations-13.0.jar"
            if not coroutines_jar:
                c_jars = sorted(ld.glob("kotlinx-coroutines-core-jvm*.jar"))
                if c_jars:
                    coroutines_jar = c_jars[-1]

    if not java_exe or not compiler_jar or not stdlib_jar:
        raise RuntimeError(
            "No se encontró el JDK o Kotlin (kotlin-compiler.jar / caché de Gradle)."
        )

    compiler_cp = [str(compiler_jar), str(stdlib_jar)]
    runtime_cp = [str(stdlib_jar)]
    for extra in (script_jar, coroutines_jar, annotations_jar):
        if extra:
            compiler_cp.append(str(extra))
    for extra in (coroutines_jar, annotations_jar):
        if extra:
            runtime_cp.append(str(extra))

    _TOOLCHAIN_CACHE = {
        "java": java_exe,
        "version": kt_ver or "2.x",
        "compiler_cp": os.pathsep.join(compiler_cp),
        "runtime_cp": os.pathsep.join(runtime_cp),
    }
    return _TOOLCHAIN_CACHE


def _translate_kotlin_error(msg: str) -> str:
    low = msg.lower()
    if "unresolved reference" in low:
        return "Referencia no encontrada: revisa mayúsculas/minúsculas, si falta declarar la variable o si falta un `import`."
    if "cannot be reassigned" in low or "val cannot" in low:
        return "Intentas modificar una variable inmutable (`val`). Cámbiala a `var` solo si realmente debe cambiar."
    if "only safe (?.) or non-null asserted" in low:
        return "El tipo admite nulos (`Tipo?`). Usa llamada segura `?.`, operador Elvis `?:` o comprueba `!= null`."
    if "type mismatch" in low or "argument type mismatch" in low or "return type mismatch" in low:
        return "El tipo no coincide con el esperado (por ejemplo `Int` frente a `Double`, o `String?` frente a `String`)."
    if "must be exhaustive" in low:
        return "El bloque `when` debe cubrir todas las ramas posibles (añade las subclases faltantes o una rama `else`)."
    if "suspend function" in low:
        return "Una función `suspend` solo puede llamarse desde otra función `suspend` o dentro de una corrutina (`runBlocking`, `launch`, `async`)."
    if "missing return" in low or "a 'return' expression required" in low:
        return "Falta devolver un valor con `return` en alguno de los caminos de la función."
    if "expecting" in low or "syntax error" in low:
        return "Error de sintaxis: revisa paréntesis, llaves `{ }`, comillas o comas."
    if "no value passed for parameter" in low:
        return "Falta pasar un argumento obligatorio al llamar a la función o constructor."
    return "Revisa la línea señalada y los tipos de cada expresión."


def parse_kotlin_compile_error(output: str, line_offset: int = 0) -> dict:
    for raw in output.splitlines():
        line = raw.strip()
        m = KT_ERROR_RE.search(line)
        if m:
            ln, _col, msg = m.groups()
            adj = max(1, int(ln) - line_offset)
            return {
                "type": "CompileError",
                "message": msg.strip(),
                "line": adj,
                "hint": _translate_kotlin_error(msg),
            }
    for raw in output.splitlines():
        line = raw.strip()
        m = ANY_KT_ERROR_RE.search(line)
        if m:
            _ln, _col, msg = m.groups()
            return {
                "type": "CompileError",
                "message": msg.strip(),
                "line": None,
                "hint": "Asegúrate de conservar los nombres exactos de funciones, `data class` y `sealed class` pedidos.",
            }
    snippet = "\n".join(output.strip().splitlines()[:6]) or "No se pudo compilar el código Kotlin."
    return {
        "type": "CompileError",
        "message": snippet,
        "line": None,
        "hint": "Revisa la sintaxis de Kotlin y los imports.",
    }


def prepare_kotlin_code(code: str, allow_top_level: bool) -> tuple[str, int]:
    """Si es sandbox sin `fun main`, envuelve las líneas ejecutables dentro de `fun main()`."""
    if not allow_top_level or re.search(r"\bfun\s+main\s*\(", code):
        return code, 0

    lines = code.splitlines()
    imports = []
    body = []
    in_header = True
    for line in lines:
        s = line.strip()
        if in_header and (s == "" or s.startswith("//") or s.startswith("import ")):
            imports.append(line)
        else:
            in_header = False
            body.append(line)

    # Inserta exactamente 1 línea (`fun main() = kotlinx.coroutines.runBlocking {`) antes del cuerpo
    wrapped = "\n".join(imports) + "\nfun main() {\n" + "\n".join(body) + "\n}\n"
    return wrapped, 1


def build_kotlin_harness(mode: str, tests_code: str) -> str:
    grade_block = tests_code if (mode == "grade" and tests_code.strip()) else ""
    is_grade_lit = "true" if (mode == "grade" and tests_code.strip()) else "false"
    return f'''@file:JvmName("_CourseHarness")

import java.io.ByteArrayOutputStream
import java.io.File
import java.io.PrintStream
import java.lang.reflect.InvocationTargetException
import java.lang.reflect.Modifier
import java.nio.charset.StandardCharsets
import java.util.jar.JarFile
import kotlinx.coroutines.*

private fun _jEsc(s: String): String {{
    val sb = StringBuilder(s.length + 8)
    sb.append('"')
    for (ch in s) {{
        when (ch) {{
            '"' -> sb.append('\\\\').append('"')
            '\\\\' -> sb.append('\\\\').append('\\\\')
            '\\b' -> sb.append('\\\\').append('b')
            '\\u000C' -> sb.append('\\\\').append('f')
            '\\n' -> sb.append('\\\\').append('n')
            '\\r' -> sb.append('\\\\').append('r')
            '\\t' -> sb.append('\\\\').append('t')
            else -> if (ch.code < 0x20) sb.append(String.format("\\\\u%04x", ch.code)) else sb.append(ch)
        }}
    }}
    sb.append('"')
    return sb.toString()
}}

private data class _KtTest(val name: String, val passed: Boolean, val detail: String)
private data class _KtVar(val name: String, val type: String, val preview: String)
private data class _KtErr(val type: String, val message: String, val line: Int?, val hint: String)

private fun _runtimeHint(type: String): String = when (type) {{
    "NullPointerException" -> "Valor nulo inesperado (evita usar `!!`; prefiere `?.` y `?:`)."
    "NumberFormatException" -> "No se pudo convertir el texto a número. Usa `toIntOrNull()` o `toDoubleOrNull()`."
    "IllegalArgumentException" -> "Un argumento no cumplió la validación (por ejemplo con `require(...)`)."
    "NoSuchElementException" -> "La colección está vacía o no existe un elemento que cumpla la condición (usa `firstOrNull()`)."
    "IndexOutOfBoundsException" -> "Índice fuera del rango de la lista o cadena (usa `getOrNull(i)`)."
    "FileNotFoundException", "NoSuchFileException" -> "No se encontró el archivo indicado. Comprueba su nombre en la pestaña Archivos y API."
    "ArithmeticException" -> "Error aritmético (por ejemplo división entera entre cero)."
    "ConnectException", "IOException" -> "Error de entrada/salida o conexión HTTP. Comprueba la URL http://127.0.0.1:8765/api/mock/..."
    else -> "Revisa la línea señalada e imprime valores intermedios con `println()`."
}}

private fun _friendlyErr(raw: Throwable, lineOffset: Int): _KtErr {{
    val ex = if (raw is InvocationTargetException && raw.targetException != null) raw.targetException else raw
    val tname = ex.javaClass.simpleName.ifEmpty {{ "Exception" }}
    val line = ex.stackTrace.firstOrNull {{ it.fileName == "Main.kt" && it.lineNumber > 0 }}
        ?.let {{ maxOf(1, it.lineNumber - lineOffset) }}
    return _KtErr(tname, ex.message ?: tname, line, _runtimeHint(tname))
}}

private fun _inspectSymbols(): List<_KtVar> {{
    val list = mutableListOf<_KtVar>()
    try {{
        val jarFile = File("_app.jar")
        if (jarFile.exists()) {{
            val shimSkip = setOf(
                "Composable", "Preview", "Dp", "PaddingValues", "Color", "Modifier",
                "Arrangement", "Alignment", "Icons", "State", "MutableState",
                "LazyListScope", "NavKey", "NavEntry", "EntryProviderBuilder",
                "ViewModel", "DisposableEffectResult", "DisposableEffectScope"
            )
            JarFile(jarFile).use {{ jf ->
                val names = jf.entries().asSequence()
                    .map {{ it.name }}
                    .filter {{ it.endsWith(".class") && !it.startsWith("_") && !it.contains("$") }}
                    .map {{ it.removeSuffix(".class").replace('/', '.') }}
                    .filter {{ it !in shimSkip }}
                    .sorted()
                    .toList()
                for (cn in names) {{
                    val cls = Class.forName(cn)
                    if (cn == "MainKt") {{
                        for (m in cls.declaredMethods.sortedBy {{ it.name }}) {{
                            if (!Modifier.isPublic(m.modifiers) || m.name == "main" || m.name.contains("$") || m.isSynthetic) continue
                            val params = m.parameterTypes.joinToString(", ") {{ it.simpleName }}
                            list.add(_KtVar(m.name, "fun", "fun ${{m.name}}($params): ${{m.returnType.simpleName}}"))
                        }}
                    }} else {{
                        val kind = when {{
                            cls.isInterface -> "interface"
                            cls.isEnum -> "enum"
                            cls.declaredMethods.any {{ it.name == "component1" }} -> "data class"
                            Modifier.isAbstract(cls.modifiers) -> "sealed / abstract"
                            else -> "class"
                        }}
                        val fields = cls.declaredFields.filter {{ !Modifier.isStatic(it.modifiers) && !it.isSynthetic }}
                            .joinToString(", ") {{ "${{it.name}}: ${{it.type.simpleName}}" }}
                        list.add(_KtVar(cls.simpleName, kind, if (fields.isEmpty()) kind else "($fields)"))
                    }}
                    if (list.size >= 28) break
                }}
            }}
        }}
    }} catch (_: Throwable) {{}}
    return list
}}

fun main(args: Array<String>) {{
    val lineOffset = args.firstOrNull()?.toIntOrNull() ?: 0
    val origOut = System.out
    val origErr = System.err
    val outBaos = ByteArrayOutputStream()
    val errBaos = ByteArrayOutputStream()
    val capOut = PrintStream(outBaos, true, StandardCharsets.UTF_8)
    val capErr = PrintStream(errBaos, true, StandardCharsets.UTF_8)

    var errInfo: _KtErr? = null
    val tests = mutableListOf<_KtTest>()
    val t0 = System.nanoTime()

    try {{
        System.setOut(capOut)
        System.setErr(capErr)
        val mainCls = try {{ Class.forName("MainKt") }} catch (_: ClassNotFoundException) {{ null }}
        val m0 = mainCls?.methods?.firstOrNull {{ it.name == "main" && it.parameterCount == 0 && Modifier.isStatic(it.modifiers) }}
        val m1 = mainCls?.methods?.firstOrNull {{ it.name == "main" && it.parameterCount == 1 && Modifier.isStatic(it.modifiers) }}
        if (m0 != null) m0.invoke(null)
        else if (m1 != null) m1.invoke(null, emptyArray<String>())
    }} catch (t: Throwable) {{
        errInfo = _friendlyErr(t, lineOffset)
    }} finally {{
        capOut.flush()
        capErr.flush()
        System.setOut(origOut)
        System.setErr(origErr)
    }}
    val durationMs = Math.round(((System.nanoTime() - t0) / 1_000_000.0) * 10.0) / 10.0

    val isGrade = {is_grade_lit}
    if (isGrade && errInfo == null) {{
        fun check(name: String, cond: Boolean, detail: String = "") {{
            tests.add(_KtTest(name, cond, if (cond) "" else detail))
        }}
        val nullPs = PrintStream(ByteArrayOutputStream(), true, StandardCharsets.UTF_8)
        try {{
            System.setOut(nullPs)
            System.setErr(nullPs)
            runBlocking {{
                {grade_block}
            }}
        }} catch (t: Throwable) {{
            val fe = _friendlyErr(t, lineOffset)
            tests.add(_KtTest("Ejecución de pruebas automáticas", false, "Tu código lanzó ${{fe.type}}: ${{fe.message}}. ${{fe.hint}}"))
        }} finally {{
            System.setOut(origOut)
            System.setErr(origErr)
        }}
    }}

    val vars = _inspectSymbols()
    val allPassed = tests.isNotEmpty() && tests.all {{ it.passed }} && errInfo == null

    val errJson = errInfo?.let {{ e ->
        "{{" +
            "\\"type\\":" + _jEsc(e.type) + "," +
            "\\"message\\":" + _jEsc(e.message) + "," +
            "\\"line\\":" + (e.line?.toString() ?: "null") + "," +
            "\\"hint\\":" + _jEsc(e.hint) +
        "}}"
    }} ?: "null"

    val varsJson = vars.joinToString(",", "[", "]") {{ v ->
        "{{\\"name\\":${{_jEsc(v.name)}},\\"type\\":${{_jEsc(v.type)}},\\"preview\\":${{_jEsc(v.preview)}}}}"
    }}
    val testsJson = tests.joinToString(",", "[", "]") {{ tt ->
        "{{\\"name\\":${{_jEsc(tt.name)}},\\"passed\\":${{tt.passed}},\\"detail\\":${{_jEsc(tt.detail)}}}}"
    }}

    val json = "{{" +
        "\\"stdout\\":" + _jEsc(outBaos.toString(StandardCharsets.UTF_8)) + "," +
        "\\"stderr\\":" + _jEsc(errBaos.toString(StandardCharsets.UTF_8)) + "," +
        "\\"error\\":" + errJson + "," +
        "\\"duration_ms\\":" + durationMs + "," +
        "\\"variables\\":" + varsJson + "," +
        "\\"tests\\":" + testsJson + "," +
        "\\"all_passed\\":" + allPassed +
    "}}"

    File("_kt_result.json").writeText(json, StandardCharsets.UTF_8)
}}
'''


def execute_kotlin_in_sandbox(
    sandbox_files: dict,
    code: str,
    mode: str,
    tests_code: str = "",
    allow_top_level: bool = False,
) -> dict:
    """Compila con K2JVMCompiler (Kotlin 2.2) y ejecuta en un directorio temporal aislado."""
    with tempfile.TemporaryDirectory(prefix="taller_kt_") as tmpdir:
        tmp = Path(tmpdir)
        for fname, content in (sandbox_files or {}).items():
            target = tmp / fname
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

        initial_statuses = {k: "unchanged" for k in (sandbox_files or {})}

        try:
            tc = discover_toolchain()
        except Exception as exc:
            return {
                "stdout": "",
                "stderr": "",
                "duration_ms": 0.0,
                "variables": [],
                "error": {
                    "type": "SetupError",
                    "message": str(exc),
                    "line": None,
                    "hint": "Asegúrate de tener un JDK 17/21 y Kotlin en la caché local de Gradle.",
                },
                "files": dict(sandbox_files or {}),
                "file_statuses": initial_statuses,
                "tests": [],
                "all_passed": False,
            }

        user_src, line_offset = prepare_kotlin_code(code, allow_top_level=allow_top_level)
        harness_src = build_kotlin_harness(mode, tests_code)
        use_compose = needs_compose_shim(user_src, tests_code)
        (tmp / "Main.kt").write_text(user_src, encoding="utf-8")
        (tmp / "_Harness.kt").write_text(harness_src, encoding="utf-8")
        src_files = ["Main.kt", "_Harness.kt"]
        shim_tag = ""
        if use_compose:
            (tmp / "_ComposeKit.kt").write_text(COMPOSE_SHIM_KT, encoding="utf-8")
            src_files.append("_ComposeKit.kt")
            shim_tag = hashlib.sha256(COMPOSE_SHIM_KT.encode("utf-8")).hexdigest()[:12]

        digest = hashlib.sha256(
            f"{tc.get('kotlin_version','')}\0{shim_tag}\0{user_src}\0{harness_src}".encode("utf-8")
        ).hexdigest()[:24]
        cache_dir = KOTLIN_CACHE_DIR
        try:
            cache_dir.mkdir(parents=True, exist_ok=True)
        except OSError:
            cache_dir = Path(tempfile.gettempdir()) / "taller_kotlin_cache"
            cache_dir.mkdir(parents=True, exist_ok=True)
        cached_jar = cache_dir / f"{digest}.jar"
        jar_to_run: Path = tmp / "_app.jar"

        with KOTLIN_LOCK:
            if cached_jar.exists():
                jar_to_run = cached_jar
            else:
                t0 = time.perf_counter()
                try:
                    build_proc = subprocess.run(
                        [
                            tc["java"],
                            "-Xmx512m",
                            "-Dfile.encoding=UTF-8",
                            "-cp",
                            tc["compiler_cp"],
                            "org.jetbrains.kotlin.cli.jvm.K2JVMCompiler",
                            *src_files,
                            "-no-stdlib",
                            "-cp",
                            tc["runtime_cp"],
                            "-jvm-target",
                            "21",
                            "-nowarn",
                            "-d",
                            "_app.jar",
                        ],
                        cwd=str(tmp),
                        capture_output=True,
                        text=True,
                        encoding="utf-8",
                        errors="replace",
                        timeout=30,
                    )
                except subprocess.TimeoutExpired:
                    return {
                        "stdout": "",
                        "stderr": "",
                        "duration_ms": 30000.0,
                        "variables": [],
                        "error": {
                            "type": "TimeoutError",
                            "message": "La compilación de Kotlin tardó más de 30 segundos.",
                            "line": None,
                            "hint": "Vuelve a intentarlo.",
                        },
                        "files": dict(sandbox_files or {}),
                        "file_statuses": initial_statuses,
                        "tests": [],
                        "all_passed": False,
                    }

                if build_proc.returncode != 0:
                    combined = (build_proc.stderr or "") + "\n" + (build_proc.stdout or "")
                    return {
                        "stdout": "",
                        "stderr": "",
                        "duration_ms": round((time.perf_counter() - t0) * 1000, 1),
                        "variables": [],
                        "error": parse_kotlin_compile_error(combined, line_offset=line_offset),
                        "files": dict(sandbox_files or {}),
                        "file_statuses": initial_statuses,
                        "tests": [],
                        "all_passed": False,
                    }
                try:
                    shutil.copy2(tmp / "_app.jar", cached_jar)
                    jar_to_run = cached_jar
                    jars = sorted(cache_dir.glob("*.jar"), key=lambda p: p.stat().st_mtime, reverse=True)
                    for old in jars[24:]:
                        old.unlink(missing_ok=True)
                except OSError:
                    jar_to_run = tmp / "_app.jar"

        try:
            run_proc = subprocess.run(
                [
                    tc["java"],
                    "-Dfile.encoding=UTF-8",
                    "-cp",
                    f"{jar_to_run}{os.pathsep}{tc['runtime_cp']}",
                    "_CourseHarness",
                    str(line_offset),
                ],
                cwd=str(tmp),
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=10,
            )
        except subprocess.TimeoutExpired:
            return {
                "stdout": "",
                "stderr": "",
                "duration_ms": 10000.0,
                "variables": [],
                "error": {
                    "type": "TimeoutError",
                    "message": "El programa Kotlin tardó más de 10 segundos y se detuvo automáticamente.",
                    "line": None,
                    "hint": "Revisa si tienes un bucle infinito o una corrutina bloqueada.",
                },
                "files": dict(sandbox_files or {}),
                "file_statuses": initial_statuses,
                "tests": [],
                "all_passed": False,
            }

        res_path = tmp / "_kt_result.json"
        files, file_statuses = snapshot_sandbox(tmp, sandbox_files or {}, {})
        for name in list(files.keys()):
            if name in INTERNAL_KT_FILES:
                files.pop(name, None)
                file_statuses.pop(name, None)

        if not res_path.exists():
            return {
                "stdout": run_proc.stdout,
                "stderr": run_proc.stderr,
                "duration_ms": 0.0,
                "variables": [],
                "error": {
                    "type": "RuntimeError",
                    "message": (run_proc.stderr or run_proc.stdout).strip() or "No se pudo completar la ejecución.",
                    "line": None,
                    "hint": "Revisa si el programa cerró la JVM con exitProcess().",
                },
                "files": files,
                "file_statuses": file_statuses,
                "tests": [],
                "all_passed": False,
            }

        data = json.loads(res_path.read_text(encoding="utf-8"))
        data["files"] = files
        data["file_statuses"] = file_statuses
        compose_tree_path = tmp / "_compose_tree.json"
        if compose_tree_path.exists():
            try:
                tree = json.loads(compose_tree_path.read_text(encoding="utf-8"))
                preview_uri = render_compose_svg_data_uri(tree)
                if preview_uri:
                    data["preview_image"] = preview_uri
            except Exception:
                pass
        return data
