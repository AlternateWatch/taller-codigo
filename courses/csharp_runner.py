"""Compilador y ejecutor sandbox para C# (.NET 10 + Microsoft.Data.Sqlite).

Usa un proyecto pre-restaurado en `.csharp_runner/` para compilar rápido en local
con `--no-restore` y ejecuta cada intento en un directorio temporal aislado con
ficheros reales y bases de datos SQLite generadas al vuelo.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import tempfile
import threading
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RUNNER_DIR = BASE_DIR / ".csharp_runner"
CSPROJ_PATH = RUNNER_DIR / "Runner.csproj"
CSHARP_LOCK = threading.Lock()

CSPROJ_CONTENT = """<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>disable</Nullable>
    <EnableDefaultCompileItems>false</EnableDefaultCompileItems>
    <AppendTargetFrameworkToOutputPath>false</AppendTargetFrameworkToOutputPath>
    <AppendRuntimeIdentifierToOutputPath>false</AppendRuntimeIdentifierToOutputPath>
    <ProduceReferenceAssembly>false</ProduceReferenceAssembly>
    <GenerateAssemblyInfo>false</GenerateAssemblyInfo>
  </PropertyGroup>
  <ItemGroup>
    <Compile Include="UserCode.cs" />
    <Compile Include="Harness.cs" />
  </ItemGroup>
  <ItemGroup>
    <PackageReference Include="Microsoft.Data.Sqlite" Version="10.0.0" />
  </ItemGroup>
</Project>
"""

COMPILER_HINTS = {
    "CS1002": "Falta un punto y coma (;) al final de la sentencia.",
    "CS1003": "Error de sintaxis: revisa paréntesis, comas o palabras clave.",
    "CS1026": "Falta cerrar un paréntesis ')'.",
    "CS1513": "Falta cerrar una llave '}'.",
    "CS0103": "El nombre no existe en el contexto actual. Revisa mayúsculas/minúsculas o si falta declararlo.",
    "CS0246": "Tipo o espacio de nombres no encontrado. Revisa si falta una directiva `using` arriba.",
    "CS0117": "Ese tipo no contiene el método o propiedad indicado.",
    "CS0029": "No se puede convertir implícitamente entre esos dos tipos (por ejemplo double a decimal: usa sufijo m).",
    "CS0266": "Requiere conversión explícita (cast) entre tipos numéricos o compatibles.",
    "CS0161": "No todos los caminos del método devuelven un valor con return.",
    "CS1501": "Ninguna sobrecarga del método acepta ese número de argumentos.",
    "CS1503": "El tipo de uno de los argumentos no coincide con el parámetro esperado.",
    "CS0120": "Para usar un miembro no estático necesitas una instancia (o marcar el método como static).",
    "CS4033": "El operador await solo puede usarse dentro de un método marcado con async.",
    "CS0136": "Ya existe una variable local con ese mismo nombre en este ámbito.",
    "CS0664": "Para literales decimal añade el sufijo m (por ejemplo 19.95m en lugar de 19.95).",
}

CS_ERROR_RE = re.compile(
    r"UserCode\.cs\((\d+),(\d+)\):\s*error\s+(CS\d+):\s*(.+?)(?:\s*\[[^\]]+\])?$"
)
ANY_ERROR_RE = re.compile(r":\s*error\s+(CS\d+):\s*(.+?)(?:\s*\[[^\]]+\])?$")

INTERNAL_GRADE_FILES = {
    "_cs_result.json",
    "almacen_grade.db",
    "banco_grade.db",
    "crm_grade.db",
    "sync_test.db",
    "reporte_test.json",
    "test_resumen.json",
    "log_test.log",
    "vacio.json",
}


def render_sqlite_preview(db_path: Path) -> str:
    """Convierte un archivo .db SQLite en una vista tabular legible para el inspector."""
    conn = None
    try:
        conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
        cur = conn.cursor()
        tables = [
            row[0]
            for row in cur.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name;"
            ).fetchall()
        ]
        if not tables:
            return "(Base SQLite sin tablas todavía)"

        sections = []
        for tbl in tables:
            cols = [info[1] for info in cur.execute(f'PRAGMA table_info("{tbl}");').fetchall()]
            rows = cur.execute(f'SELECT * FROM "{tbl}" LIMIT 30;').fetchall()
            total = cur.execute(f'SELECT COUNT(*) FROM "{tbl}";').fetchone()[0]

            str_rows = [[("NULL" if v is None else str(v)) for v in r] for r in rows]
            widths = [len(c) for c in cols]
            for r in str_rows:
                for i, cell in enumerate(r):
                    if len(cell) > 34:
                        cell = cell[:31] + "..."
                        r[i] = cell
                    if len(cell) > widths[i]:
                        widths[i] = len(cell)

            header = " | ".join(c.ljust(widths[i]) for i, c in enumerate(cols))
            sep = "-+-".join("-" * w for w in widths)
            body = [" | ".join(r[i].ljust(widths[i]) for i in range(len(cols))) for r in str_rows]
            suffix = f" (mostrando 30 de {total})" if total > 30 else f" ({total} filas)"
            block = [f"Tabla: {tbl}{suffix}", header, sep] + (body if body else ["(sin filas)"])
            sections.append("\n".join(block))
        return "\n\n".join(sections)
    except Exception as exc:
        return f"(No se pudo leer la base SQLite: {exc})"
    finally:
        if conn is not None:
            conn.close()


def render_sqlite_sql_preview(sql_script: str) -> str:
    """Genera vista previa inicial de una base SQLite a partir de su script SQL."""
    with tempfile.TemporaryDirectory(prefix="cs_preview_") as td:
        p = Path(td) / "preview.db"
        conn = sqlite3.connect(str(p))
        try:
            conn.executescript(sql_script)
            conn.commit()
        finally:
            conn.close()
        return render_sqlite_preview(p)


def seed_sqlite_files(target_dir: Path, sqlite_defs: dict[str, str]) -> dict[str, str]:
    """Crea archivos .db reales y devuelve su vista previa inicial para diff de estado."""
    previews = {}
    for fname, sql in (sqlite_defs or {}).items():
        p = target_dir / fname
        p.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(p))
        try:
            conn.executescript(sql)
            conn.commit()
        finally:
            conn.close()
        previews[fname] = render_sqlite_preview(p)
    return previews


def snapshot_sandbox(target_dir: Path, initial_text: dict[str, str], initial_db: dict[str, str]):
    files = {}
    statuses = {}
    for entry in sorted(target_dir.iterdir(), key=lambda x: x.name.lower()):
        if entry.is_dir() or entry.name in INTERNAL_GRADE_FILES:
            continue
        if entry.name.endswith(("-wal", "-shm", "-journal")):
            continue
        name = entry.name
        if entry.suffix.lower() in (".db", ".sqlite", ".sqlite3"):
            content = render_sqlite_preview(entry)
            files[name] = content
            if name not in initial_db:
                statuses[name] = "created"
            elif initial_db[name] != content:
                statuses[name] = "modified"
            else:
                statuses[name] = "unchanged"
        else:
            try:
                content = entry.read_text(encoding="utf-8", errors="replace")[:16000]
            except OSError:
                continue
            files[name] = content
            if name not in initial_text:
                statuses[name] = "created"
            elif initial_text[name] != content:
                statuses[name] = "modified"
            else:
                statuses[name] = "unchanged"
    return files, statuses


def prepare_user_code(code: str, allow_top_level: bool) -> tuple[str, int]:
    """Si es sandbox/demo sin clase Solucion, envuelve sentencias top-level conservando usings."""
    if not allow_top_level or re.search(r"\bclass\s+Solucion\b", code):
        return code, 0

    lines = code.splitlines()
    usings = []
    body = []
    in_header = True
    for line in lines:
        stripped = line.strip()
        if in_header and (
            stripped == ""
            or stripped.startswith("//")
            or (stripped.startswith("using ") and stripped.endswith(";") and "=" not in stripped.split("(")[0])
        ):
            usings.append(line)
        else:
            in_header = False
            body.append(line)

    # Usamos #line para que los errores de compilación mantengan el número de línea real del editor
    start_body_line = len(usings) + 1
    wrapped = "\n".join(usings) + (
        "\npublic static class Solucion {\n"
        "public static async Task EjecutarAsync() {\n"
        f"#line {start_body_line} \"UserCode.cs\"\n"
        + "\n".join(body)
        + "\n#line default\n"
        "await Task.CompletedTask;\n"
        "}\n}\n"
    )
    return wrapped, 0


def build_harness(mode: str, tests_code: str) -> str:
    grade_block = tests_code if (mode == "grade" and tests_code.strip()) else ""
    return f'''using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Net.Http;
using System.Net.Http.Json;
using System.Reflection;
using System.Text;
using System.Text.Json;
using System.Threading.Tasks;
using System.Xml.Linq;
using Microsoft.Data.Sqlite;

internal record _TestItem(string name, bool passed, string detail);
internal record _VarItem(string name, string type, string preview);
internal record _ErrItem(string type, string message, int? line, string hint);

internal static class _CourseHarness
{{
    static readonly Dictionary<string, string> RuntimeHints = new()
    {{
        ["SqliteException"] = "Error SQLite: revisa el nombre exacto de tablas, columnas, tipos o la sintaxis SQL.",
        ["FileNotFoundException"] = "No se encontró el archivo indicado. Comprueba el nombre exacto en la pestaña Archivos y API.",
        ["DirectoryNotFoundException"] = "La carpeta destino no existe todavía. Créala con Directory.CreateDirectory(...).",
        ["FormatException"] = "No se pudo convertir el texto al tipo numérico esperado. Usa CultureInfo.InvariantCulture y TryParse.",
        ["JsonException"] = "El texto no es un JSON válido o no coincide con los tipos del record/clase.",
        ["XmlException"] = "El documento XML tiene un problema de formato o etiquetas sin cerrar.",
        ["KeyNotFoundException"] = "Esa clave no existe en el diccionario. Usa TryGetValue o GetValueOrDefault.",
        ["NullReferenceException"] = "Intentaste acceder a una propiedad o método de un objeto que es null.",
        ["ArgumentException"] = "Se recibió un argumento con un valor inválido.",
        ["HttpRequestException"] = "Error al conectar con la API HTTP. Comprueba la URL http://127.0.0.1:8765/api/mock/...",
        ["DivideByZeroException"] = "No se puede dividir entre cero.",
        ["InvalidOperationException"] = "Operación no válida en el estado actual (por ejemplo, comando sin conexión abierta o sin transacción asignada).",
    }};

    static int? ExtractUserLine(Exception ex)
    {{
        var st = new StackTrace(ex, true);
        foreach (var frame in st.GetFrames() ?? Array.Empty<StackFrame>())
        {{
            var fn = frame.GetFileName();
            if (!string.IsNullOrEmpty(fn) && fn.EndsWith("UserCode.cs", StringComparison.OrdinalIgnoreCase))
            {{
                var ln = frame.GetFileLineNumber();
                if (ln > 0) return ln;
            }}
        }}
        return null;
    }}

    static _ErrItem Friendly(Exception raw)
    {{
        var ex = raw is TargetInvocationException tie && tie.InnerException != null ? tie.InnerException : raw;
        var tname = ex.GetType().Name;
        var hint = RuntimeHints.GetValueOrDefault(tname, "Revisa la línea señalada e imprime valores intermedios con Console.WriteLine().");
        return new _ErrItem(tname, ex.Message, ExtractUserLine(ex), hint);
    }}

    static List<_VarItem> InspectSymbols()
    {{
        var list = new List<_VarItem>();
        var asm = typeof(_CourseHarness).Assembly;
        foreach (var t in asm.GetTypes().OrderBy(x => x.Name))
        {{
            if (!t.IsPublic || t.Name.StartsWith("_") || t.Name.StartsWith("<")) continue;
            if (t.Name == "Solucion")
            {{
                foreach (var m in t.GetMethods(BindingFlags.Public | BindingFlags.Static | BindingFlags.DeclaredOnly))
                {{
                    if (m.IsSpecialName || m.Name is "Ejecutar" or "EjecutarAsync") continue;
                    var ps = string.Join(", ", m.GetParameters().Select(p => $"{{p.ParameterType.Name}} {{p.Name}}"));
                    list.Add(new _VarItem(m.Name, "method", $"{{m.ReturnType.Name}} {{m.Name}}({{ps}})"));
                }}
                continue;
            }}
            var kind = t.IsInterface ? "interface" : (t.GetMethod("<Clone>$") != null ? "record" : "class");
            var props = string.Join(", ", t.GetProperties(BindingFlags.Public | BindingFlags.Instance).Select(p => $"{{p.PropertyType.Name}} {{p.Name}}"));
            list.Add(new _VarItem(t.Name, kind, string.IsNullOrEmpty(props) ? $"{{kind}} {{t.Name}}" : "{{ " + props + " }}"));
            if (list.Count >= 28) break;
        }}
        return list;
    }}

    static async Task Main()
    {{
        Console.OutputEncoding = Encoding.UTF8;
        var origOut = Console.Out;
        var origErr = Console.Error;
        var outSw = new StringWriter();
        var errSw = new StringWriter();

        _ErrItem errorInfo = null;
        var tests = new List<_TestItem>();
        var sw = Stopwatch.StartNew();

        try
        {{
            Console.SetOut(outSw);
            Console.SetError(errSw);

            var solType = typeof(_CourseHarness).Assembly.GetType("Solucion");
            if (solType != null)
            {{
                var mAsync = solType.GetMethod("EjecutarAsync", BindingFlags.Public | BindingFlags.Static, Type.EmptyTypes);
                var mSync = solType.GetMethod("Ejecutar", BindingFlags.Public | BindingFlags.Static, Type.EmptyTypes);
                if (mAsync != null)
                {{
                    var taskObj = mAsync.Invoke(null, null);
                    if (taskObj is Task t) await t;
                }}
                else if (mSync != null)
                {{
                    mSync.Invoke(null, null);
                }}
            }}
        }}
        catch (Exception ex)
        {{
            errorInfo = Friendly(ex);
        }}
        finally
        {{
            sw.Stop();
            Console.SetOut(origOut);
            Console.SetError(origErr);
        }}

        var isGrade = {"true" if mode == "grade" else "false"};
        if (isGrade && errorInfo == null)
        {{
            void check(string name, bool cond, string detail = "")
            {{
                tests.Add(new _TestItem(name, cond, cond ? "" : detail));
            }}
            try
            {{
                Console.SetOut(TextWriter.Null);
                Console.SetError(TextWriter.Null);
                {grade_block}
            }}
            catch (Exception ex)
            {{
                var fe = Friendly(ex);
                tests.Add(new _TestItem(
                    "Ejecución de pruebas automáticas",
                    false,
                    $"Tu código lanzó {{fe.type}}: {{fe.message}}. {{fe.hint}}"
                ));
            }}
            finally
            {{
                Console.SetOut(origOut);
                Console.SetError(origErr);
            }}
        }}

        SqliteConnection.ClearAllPools();

        var payload = new
        {{
            stdout = outSw.ToString(),
            stderr = errSw.ToString(),
            error = errorInfo,
            duration_ms = Math.Round(sw.Elapsed.TotalMilliseconds, 1),
            variables = InspectSymbols(),
            tests = tests,
            all_passed = tests.Count > 0 && tests.All(x => x.passed) && errorInfo == null,
        }};

        File.WriteAllText("_cs_result.json", JsonSerializer.Serialize(payload), new UTF8Encoding(false));
    }}
}}
'''


def parse_compiler_error(output: str) -> dict:
    for raw_line in output.splitlines():
        line = raw_line.strip()
        m = CS_ERROR_RE.search(line)
        if m:
            ln, _col, code, msg = m.groups()
            return {
                "type": f"Error {code}",
                "message": msg.strip(),
                "line": int(ln),
                "hint": COMPILER_HINTS.get(code, "Revisa la línea señalada y la sintaxis de C#."),
            }
    for raw_line in output.splitlines():
        line = raw_line.strip()
        m = ANY_ERROR_RE.search(line)
        if m:
            code, msg = m.groups()
            return {
                "type": f"Error {code}",
                "message": msg.strip(),
                "line": None,
                "hint": COMPILER_HINTS.get(code, "Asegúrate de mantener los nombres exactos de clases, records y métodos pedidos."),
            }
    snippet = "\n".join(output.strip().splitlines()[:6]) or "No se pudo compilar el código C#."
    return {
        "type": "CompileError",
        "message": snippet,
        "line": None,
        "hint": "Revisa llaves, puntos y coma y las directivas using.",
    }


def ensure_restored():
    RUNNER_DIR.mkdir(parents=True, exist_ok=True)
    if not CSPROJ_PATH.exists():
        CSPROJ_PATH.write_text(CSPROJ_CONTENT, encoding="utf-8")
    assets = RUNNER_DIR / "obj" / "project.assets.json"
    if not assets.exists():
        proc = subprocess.run(
            ["dotnet", "restore", str(CSPROJ_PATH), "--nologo"],
            capture_output=True,
            text=True,
            timeout=60,
        )
        if proc.returncode != 0:
            raise RuntimeError(proc.stderr or proc.stdout or "Error en dotnet restore")


def execute_csharp_in_sandbox(
    sandbox_files: dict,
    code: str,
    mode: str,
    tests_code: str = "",
    sandbox_sqlite: dict | None = None,
    allow_top_level: bool = False,
) -> dict:
    """Compila y ejecuta código C# con SQLite real dentro de una carpeta temporal."""
    with tempfile.TemporaryDirectory(prefix="taller_cs_") as tmpdir:
        tmp = Path(tmpdir)
        for filename, content in (sandbox_files or {}).items():
            target = tmp / filename
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

        initial_db_previews = seed_sqlite_files(tmp, sandbox_sqlite or {})
        initial_all_files = {**(sandbox_files or {}), **initial_db_previews}
        initial_statuses = {k: "unchanged" for k in initial_all_files}

        user_src, _ = prepare_user_code(code, allow_top_level=allow_top_level)
        harness_src = build_harness(mode, tests_code)

        env = os.environ.copy()
        env["DOTNET_NOLOGO"] = "1"
        env["DOTNET_CLI_TELEMETRY_OPTOUT"] = "1"

        with CSHARP_LOCK:
            try:
                ensure_restored()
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
                        "hint": "Verifica que el SDK de .NET 10 está instalado (`dotnet --version`).",
                    },
                    "files": initial_all_files,
                    "file_statuses": initial_statuses,
                    "tests": [],
                    "all_passed": False,
                }

            cache_dir = RUNNER_DIR / ".cache"
            cache_dir.mkdir(parents=True, exist_ok=True)
            digest = hashlib.sha256(f"{user_src}\0{harness_src}".encode("utf-8")).hexdigest()[:24]
            cached_dll = cache_dir / f"{digest}.dll"
            dll_path = RUNNER_DIR / "bin" / "Debug" / "Runner.dll"
            deps_ok = (RUNNER_DIR / "bin" / "Debug" / "Runner.runtimeconfig.json").exists()

            if cached_dll.exists() and deps_ok:
                shutil.copy2(cached_dll, dll_path)
            else:
                (RUNNER_DIR / "UserCode.cs").write_text(user_src, encoding="utf-8")
                (RUNNER_DIR / "Harness.cs").write_text(harness_src, encoding="utf-8")

                t_build = time.perf_counter()
                try:
                    build_proc = subprocess.run(
                        [
                            "dotnet",
                            "build",
                            str(CSPROJ_PATH),
                            "--no-restore",
                            "--nologo",
                            "-v",
                            "minimal",
                            "-p:GenerateFullPaths=false",
                            "-p:UseSharedCompilation=true",
                        ],
                        capture_output=True,
                        text=True,
                        encoding="utf-8",
                        errors="replace",
                        timeout=25,
                        env=env,
                    )
                except subprocess.TimeoutExpired:
                    return {
                        "stdout": "",
                        "stderr": "",
                        "duration_ms": 25000.0,
                        "variables": [],
                        "error": {
                            "type": "TimeoutError",
                            "message": "La compilación tardó demasiado.",
                            "line": None,
                            "hint": "Vuelve a intentarlo en unos segundos.",
                        },
                        "files": initial_all_files,
                        "file_statuses": initial_statuses,
                        "tests": [],
                        "all_passed": False,
                    }

                if build_proc.returncode != 0:
                    combined = (build_proc.stdout or "") + "\n" + (build_proc.stderr or "")
                    return {
                        "stdout": "",
                        "stderr": "",
                        "duration_ms": round((time.perf_counter() - t_build) * 1000, 1),
                        "variables": [],
                        "error": parse_compiler_error(combined),
                        "files": initial_all_files,
                        "file_statuses": initial_statuses,
                        "tests": [],
                        "all_passed": False,
                    }
                try:
                    shutil.copy2(dll_path, cached_dll)
                    old_dlls = sorted(cache_dir.glob("*.dll"), key=lambda p: p.stat().st_mtime, reverse=True)
                    for old in old_dlls[24:]:
                        old.unlink(missing_ok=True)
                except OSError:
                    pass
            try:
                run_proc = subprocess.run(
                    ["dotnet", str(dll_path)],
                    cwd=str(tmp),
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=10,
                    env=env,
                )
            except subprocess.TimeoutExpired:
                return {
                    "stdout": "",
                    "stderr": "",
                    "duration_ms": 10000.0,
                    "variables": [],
                    "error": {
                        "type": "TimeoutError",
                        "message": "El programa C# tardó más de 10 segundos y se detuvo automáticamente.",
                        "line": None,
                        "hint": "Revisa si tienes un bucle infinito o una llamada HTTP bloqueada.",
                    },
                    "files": initial_all_files,
                    "file_statuses": initial_statuses,
                    "tests": [],
                    "all_passed": False,
                }

        res_path = tmp / "_cs_result.json"
        files, file_statuses = snapshot_sandbox(tmp, sandbox_files or {}, initial_db_previews)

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
                    "hint": "Comprueba si hubo una terminación abrupta (Environment.Exit o StackOverflowException).",
                },
                "files": files,
                "file_statuses": file_statuses,
                "tests": [],
                "all_passed": False,
            }

        data = json.loads(res_path.read_text(encoding="utf-8"))
        data["files"] = files
        data["file_statuses"] = file_statuses
        return data
