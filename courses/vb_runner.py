"""Compilador y ejecutor sandbox para Visual Basic (.NET 10 + Microsoft.Data.Sqlite).

Usa un proyecto pre-restaurado en `.vb_runner/` para compilar rápido offline con
`--no-restore` y ejecuta cada intento en un directorio temporal aislado con
ficheros reales y bases de datos SQLite generadas al vuelo.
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

from courses.csharp_runner import (
    render_sqlite_preview,
    render_sqlite_sql_preview,
    seed_sqlite_files,
    snapshot_sandbox,
)

BASE_DIR = Path(__file__).resolve().parent.parent
RUNNER_DIR = BASE_DIR / ".vb_runner"
VBPROJ_PATH = RUNNER_DIR / "VbRunner.vbproj"
VB_LOCK = threading.Lock()

VBPROJ_CONTENT = """<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <OptionExplicit>On</OptionExplicit>
    <OptionCompare>Binary</OptionCompare>
    <OptionStrict>On</OptionStrict>
    <OptionInfer>On</OptionInfer>
    <RootNamespace></RootNamespace>
    <StartupObject>_CourseHarness</StartupObject>
    <MyType>Empty</MyType>
    <EnableDefaultCompileItems>false</EnableDefaultCompileItems>
    <AppendTargetFrameworkToOutputPath>false</AppendTargetFrameworkToOutputPath>
    <AppendRuntimeIdentifierToOutputPath>false</AppendRuntimeIdentifierToOutputPath>
    <ProduceReferenceAssembly>false</ProduceReferenceAssembly>
    <GenerateAssemblyInfo>false</GenerateAssemblyInfo>
  </PropertyGroup>
  <ItemGroup>
    <Compile Include="UserCode.vb" />
    <Compile Include="Harness.vb" />
  </ItemGroup>
  <ItemGroup>
    <PackageReference Include="Microsoft.Data.Sqlite" Version="10.0.0" />
  </ItemGroup>
</Project>
"""

COMPILER_HINTS = {
    "BC30002": "Tipo no definido. Comprueba el nombre exacto o si falta una línea `Imports` arriba.",
    "BC30451": "Nombre no declarado. Revisa si falta `Dim`, una errata o un `Imports`.",
    "BC30512": "Con Option Strict On no se permiten conversiones implícitas con pérdida. Usa `CInt`, `CDbl`, `CDec`, `CStr` o el sufijo literal (`D` para Decimal).",
    "BC30205": "Se esperaba fin de instrucción. En Visual Basic no hace falta `;` al final de línea.",
    "BC30081": "Bloque `If` sin cerrar: falta `End If`.",
    "BC30026": "Bloque `Sub` sin cerrar: falta `End Sub`.",
    "BC30027": "Bloque `Function` sin cerrar: falta `End Function`.",
    "BC30481": "Bloque `Class` sin cerrar: falta `End Class`.",
    "BC30625": "Bloque `Module` sin cerrar: falta `End Module`.",
    "BC30095": "Bloque `Select Case` sin cerrar: falta `End Select`.",
    "BC30084": "Bucle `For` sin cerrar: falta `Next`.",
    "BC30083": "Bucle `Do` sin cerrar: falta `Loop`.",
    "BC30384": "Bloque `Try` sin cerrar: falta `End Try`.",
    "BC30085": "Bloque `Using` sin cerrar: falta `End Using`.",
    "BC30198": "Falta cerrar un paréntesis `)`.",
    "BC30648": "Cadena de texto sin cerrar: revisa las comillas dobles `\"`.",
    "BC30201": "Se esperaba una expresión válida después del operador o signo `=`.",
    "BC30455": "Falta un argumento obligatorio al llamar al `Sub` o `Function`.",
    "BC30456": "Ese miembro, método o propiedad no existe en el tipo indicado.",
    "BC30074": "No puedes reasignar una constante (`Const`). Usa `Dim` si debe cambiar.",
    "BC30526": "La propiedad es de solo lectura (`ReadOnly`) y no se puede asignar fuera del constructor.",
    "BC30516": "Ninguna sobrecarga coincide con esos argumentos; revisa cantidad y tipos.",
    "BC30037": "Carácter no válido en Visual Basic (recuerda que los comentarios empiezan con `'`, no con `//`).",
    "BC36945": "`Await` solo puede usarse dentro de un `Sub` o `Function` marcado con `Async`.",
    "BC30652": "Falta referencia o `Imports` del ensamblado requerido.",
}

VB_ERROR_RE = re.compile(
    r"UserCode\.vb\((\d+),(\d+)\):\s*error\s+(BC\d+):\s*(.+?)(?:\s*\[[^\]]+\])?$",
    re.IGNORECASE,
)
ANY_VB_ERROR_RE = re.compile(r":\s*error\s+(BC\d+):\s*(.+?)(?:\s*\[[^\]]+\])?$", re.IGNORECASE)

TOP_LEVEL_DECL_RE = re.compile(
    r"^\s*(?:Public\s+|Friend\s+|Private\s+)?(?:MustInherit\s+|NotInheritable\s+|Partial\s+)?"
    r"(?:Module|Class|Structure|Interface|Namespace|Enum)\b",
    re.IGNORECASE | re.MULTILINE,
)

VB_INTERNAL_FILES = {
    "_vb_result.json",
    "vb_grade.db",
    "vb_sync_test.db",
    "vb_resumen_test.txt",
    "vb_log_test.txt",
    "vb_pedidos_test.json",
    "vb_csv_test.txt",
}


def prepare_vb_code(code: str, allow_top_level: bool = False) -> tuple[str, int]:
    """Envuelve fragmentos rápidos del laboratorio dentro de `Module Solucion`."""
    cleaned = code.replace("\r\n", "\n").replace("\r", "\n")
    if not allow_top_level or TOP_LEVEL_DECL_RE.search(cleaned):
        return cleaned, 0

    imports_lines: list[str] = []
    body_lines: list[str] = []
    in_header = True
    for line in cleaned.split("\n"):
        stripped = line.strip()
        if in_header and (
            stripped.lower().startswith("imports ")
            or stripped.lower().startswith("option ")
            or stripped == ""
            or stripped.startswith("'")
        ):
            imports_lines.append(line)
        else:
            in_header = False
            body_lines.append(line)

    default_imports = [
        "Imports System",
        "Imports System.Collections.Generic",
        "Imports System.Globalization",
        "Imports System.IO",
        "Imports System.Linq",
        "Imports System.Net.Http",
        "Imports System.Text",
        "Imports System.Text.Json",
        "Imports Microsoft.Data.Sqlite",
    ]
    existing_lower = {l.strip().lower() for l in imports_lines}
    extra = [imp for imp in default_imports if imp.lower() not in existing_lower]

    has_sub_or_func = any(
        re.match(r"^\s*(?:Public\s+|Private\s+|Friend\s+)?(?:Async\s+)?(?:Sub|Function)\b", l, re.I)
        for l in body_lines
    )

    if has_sub_or_func:
        prefix = extra + imports_lines + ["Public Module Solucion"]
        wrapped = "\n".join(prefix + body_lines + ["End Module"]) + "\n"
        offset = len(extra) + 1
    else:
        prefix = extra + imports_lines + ["Public Module Solucion", "    Public Sub Main()"]
        indented = ["        " + l for l in body_lines]
        wrapped = "\n".join(prefix + indented + ["    End Sub", "End Module"]) + "\n"
        offset = len(extra) + 2

    return wrapped, offset


def build_vb_harness(mode: str, tests_code: str, line_offset: int) -> str:
    is_grade = "True" if mode == "grade" else "False"
    grade_lines = []
    if mode == "grade" and tests_code.strip():
        for raw in tests_code.strip("\r\n").splitlines():
            grade_lines.append("                " + raw)
    grade_block = "\n".join(grade_lines) if grade_lines else "                ' Sin pruebas"

    return f'''Imports System
Imports System.Collections.Generic
Imports System.Diagnostics
Imports System.Globalization
Imports System.IO
Imports System.Linq
Imports System.Net.Http
Imports System.Reflection
Imports System.Text
Imports System.Text.Json
Imports System.Threading.Tasks
Imports Microsoft.Data.Sqlite

Public Class _VbErrItem
    Public Property type As String
    Public Property message As String
    Public Property line As Integer?
    Public Property hint As String
End Class

Public Class _VbVarItem
    Public Property name As String
    Public Property type As String
    Public Property preview As String
End Class

Public Class _VbTestItem
    Public Property name As String
    Public Property passed As Boolean
    Public Property detail As String
End Class

Public Module _CourseHarness
    Private _tests As New List(Of _VbTestItem)()
    Private ReadOnly _lineOffset As Integer = {line_offset}

    Private ReadOnly _runtimeHints As New Dictionary(Of String, String)(StringComparer.Ordinal) From {{
        {{"ArgumentException", "Un argumento no cumple las reglas de validación esperadas."}},
        {{"ArgumentNullException", "Se pasó Nothing a un parámetro que no admite nulos."}},
        {{"ArgumentOutOfRangeException", "Índice o valor fuera del rango permitido."}},
        {{"IndexOutOfRangeException", "Intentaste leer una posición fuera de los límites del array."}},
        {{"KeyNotFoundException", "Esa clave no existe en el Dictionary. Usa ContainsKey o TryGetValue."}},
        {{"NullReferenceException", "Intentaste usar una variable que vale Nothing. Compruébala antes con IsNot Nothing."}},
        {{"InvalidCastException", "No se pudo convertir el valor al tipo destino."}},
        {{"FormatException", "El texto no tiene el formato esperado (por ejemplo para número usa CultureInfo.InvariantCulture o TryParse)."}},
        {{"FileNotFoundException", "No se encontró el archivo. Revisa el nombre exacto en la pestaña Archivos y API."}},
        {{"DirectoryNotFoundException", "La carpeta indicada no existe."}},
        {{"JsonException", "El JSON no es válido o los nombres/tipos de propiedad no coinciden."}},
        {{"SqliteException", "Error SQL en SQLite: revisa nombres de tablas, columnas, tipos o restricciones."}},
        {{"HttpRequestException", "Error al conectar con la API HTTP local. Comprueba http://127.0.0.1:8765/api/mock/..."}},
        {{"DivideByZeroException", "No se puede dividir entre cero."}},
        {{"OverflowException", "Desbordamiento numérico al calcular o convertir un valor."}},
        {{"InvalidOperationException", "Operación no válida en el estado actual (por ejemplo conexión SQLite cerrada o secuencia vacía en LINQ)."}}
    }}

    Private Sub Check(name As String, cond As Boolean, Optional detail As String = "")
        _tests.Add(New _VbTestItem With {{
            .name = name,
            .passed = cond,
            .detail = If(cond, "", detail)
        }})
    End Sub

    Private Function ExtractUserLine(ex As Exception) As Integer?
        Dim st As New StackTrace(ex, True)
        Dim frames = st.GetFrames()
        If frames Is Nothing Then Return Nothing
        For Each frame In frames
            Dim fn = frame.GetFileName()
            If Not String.IsNullOrEmpty(fn) AndAlso fn.EndsWith("UserCode.vb", StringComparison.OrdinalIgnoreCase) Then
                Dim ln = frame.GetFileLineNumber()
                If ln > 0 Then
                    Dim adj = ln - _lineOffset
                    Return If(adj >= 1, adj, ln)
                End If
            End If
        Next
        Return Nothing
    End Function

    Private Function Friendly(raw As Exception) As _VbErrItem
        Dim ex As Exception = raw
        While TypeOf ex Is TargetInvocationException AndAlso ex.InnerException IsNot Nothing
            ex = ex.InnerException
        End While
        If TypeOf ex Is AggregateException Then
            Dim agg = DirectCast(ex, AggregateException).Flatten()
            If agg.InnerExceptions.Count > 0 Then ex = agg.InnerExceptions(0)
        End If
        Dim tname = ex.GetType().Name
        Dim hint As String = Nothing
        If Not _runtimeHints.TryGetValue(tname, hint) Then
            hint = "Revisa la línea señalada e imprime valores intermedios con Console.WriteLine()."
        End If
        Return New _VbErrItem With {{
            .type = tname,
            .message = ex.Message,
            .line = ExtractUserLine(ex),
            .hint = hint
        }}
    End Function

    Private Function InspectSymbols() As List(Of _VbVarItem)
        Dim list As New List(Of _VbVarItem)()
        Dim asm = GetType(_CourseHarness).Assembly
        For Each t In asm.GetTypes().OrderBy(Function(x) x.Name)
            If Not t.IsPublic Then Continue For
            If t.Name.StartsWith("_") OrElse t.Name.StartsWith("<") OrElse t.Name.StartsWith("$") Then Continue For
            If String.Equals(t.Namespace, "My", StringComparison.OrdinalIgnoreCase) Then Continue For

            Dim isStdMod = t.IsDefined(GetType(Microsoft.VisualBasic.CompilerServices.StandardModuleAttribute), False)
            If isStdMod AndAlso (String.Equals(t.Name, "Solucion", StringComparison.OrdinalIgnoreCase) OrElse String.Equals(t.Name, "Program", StringComparison.OrdinalIgnoreCase)) Then
                For Each m In t.GetMethods(BindingFlags.Public Or BindingFlags.Static Or BindingFlags.DeclaredOnly)
                    If m.IsSpecialName Then Continue For
                    If String.Equals(m.Name, "Main", StringComparison.OrdinalIgnoreCase) OrElse
                       String.Equals(m.Name, "Ejecutar", StringComparison.OrdinalIgnoreCase) OrElse
                       String.Equals(m.Name, "EjecutarAsync", StringComparison.OrdinalIgnoreCase) Then Continue For
                    Dim ps = String.Join(", ", m.GetParameters().Select(Function(p) p.Name & " As " & p.ParameterType.Name))
                    Dim isSub = m.ReturnType Is GetType(System.Void)
                    Dim kindStr = If(isSub, "Sub", "Function")
                    Dim sig = If(isSub, $"Sub {{m.Name}}({{ps}})", $"Function {{m.Name}}({{ps}}) As {{m.ReturnType.Name}}")
                    list.Add(New _VbVarItem With {{.name = m.Name, .type = kindStr, .preview = sig}})
                    If list.Count >= 28 Then Return list
                Next
                Continue For
            End If

            Dim kind As String
            If t.IsInterface Then
                kind = "Interface"
            ElseIf t.IsEnum Then
                kind = "Enum"
            ElseIf t.IsValueType Then
                kind = "Structure"
            ElseIf isStdMod Then
                kind = "Module"
            Else
                kind = "Class"
            End If
            Dim props = String.Join(", ", t.GetProperties(BindingFlags.Public Or BindingFlags.Instance).Select(Function(p) p.Name & " As " & p.PropertyType.Name))
            list.Add(New _VbVarItem With {{
                .name = t.Name,
                .type = kind,
                .preview = If(String.IsNullOrEmpty(props), kind & " " & t.Name, "{{ " & props & " }}")
            }})
            If list.Count >= 28 Then Exit For
        Next
        Return list
    End Function

    Public Sub Main()
        RunAsync().GetAwaiter().GetResult()
    End Sub

    Private Async Function RunAsync() As Task
        Console.OutputEncoding = Encoding.UTF8
        Dim origOut = Console.Out
        Dim origErr = Console.Error
        Dim outSw As New StringWriter()
        Dim errSw As New StringWriter()
        Dim errorInfo As _VbErrItem = Nothing
        Dim sw = Stopwatch.StartNew()

        Try
            Console.SetOut(outSw)
            Console.SetError(errSw)

            Dim asm = GetType(_CourseHarness).Assembly
            Dim entryType = asm.GetTypes().FirstOrDefault(Function(t) _
                String.Equals(t.Name, "Solucion", StringComparison.OrdinalIgnoreCase) OrElse _
                String.Equals(t.Name, "Program", StringComparison.OrdinalIgnoreCase))

            If entryType IsNot Nothing Then
                Dim mAsync = entryType.GetMethods(BindingFlags.Public Or BindingFlags.Static Or BindingFlags.IgnoreCase).
                    FirstOrDefault(Function(m) (String.Equals(m.Name, "EjecutarAsync", StringComparison.OrdinalIgnoreCase) OrElse
                                                String.Equals(m.Name, "MainAsync", StringComparison.OrdinalIgnoreCase)) AndAlso
                                                m.GetParameters().Length = 0)
                Dim mSync0 = entryType.GetMethods(BindingFlags.Public Or BindingFlags.Static Or BindingFlags.IgnoreCase).
                    FirstOrDefault(Function(m) (String.Equals(m.Name, "Main", StringComparison.OrdinalIgnoreCase) OrElse
                                                String.Equals(m.Name, "Ejecutar", StringComparison.OrdinalIgnoreCase)) AndAlso
                                                m.GetParameters().Length = 0)
                Dim mSync1 = entryType.GetMethods(BindingFlags.Public Or BindingFlags.Static Or BindingFlags.IgnoreCase).
                    FirstOrDefault(Function(m) String.Equals(m.Name, "Main", StringComparison.OrdinalIgnoreCase) AndAlso
                                                m.GetParameters().Length = 1)
                If mAsync IsNot Nothing Then
                    Dim res = mAsync.Invoke(Nothing, Nothing)
                    If TypeOf res Is Task Then Await DirectCast(res, Task)
                ElseIf mSync0 IsNot Nothing Then
                    Dim res = mSync0.Invoke(Nothing, Nothing)
                    If TypeOf res Is Task Then Await DirectCast(res, Task)
                ElseIf mSync1 IsNot Nothing Then
                    mSync1.Invoke(Nothing, New Object() {{Array.Empty(Of String)()}})
                End If
            End If
        Catch ex As Exception
            errorInfo = Friendly(ex)
        Finally
            sw.Stop()
            Console.SetOut(origOut)
            Console.SetError(origErr)
        End Try

        Dim isGrade As Boolean = {is_grade}
        If isGrade AndAlso errorInfo Is Nothing Then
            Try
                Console.SetOut(TextWriter.Null)
                Console.SetError(TextWriter.Null)
{grade_block}
            Catch ex As Exception
                Dim fe = Friendly(ex)
                _tests.Add(New _VbTestItem With {{
                    .name = "Ejecución de pruebas automáticas",
                    .passed = False,
                    .detail = $"Tu código lanzó {{fe.type}}: {{fe.message}}. {{fe.hint}}"
                }})
            Finally
                Console.SetOut(origOut)
                Console.SetError(origErr)
            End Try
        End If

        SqliteConnection.ClearAllPools()

        Dim payload = New With {{
            .stdout = outSw.ToString(),
            .stderr = errSw.ToString(),
            .error = errorInfo,
            .duration_ms = Math.Round(sw.Elapsed.TotalMilliseconds, 1),
            .variables = InspectSymbols(),
            .tests = _tests,
            .all_passed = _tests.Count > 0 AndAlso _tests.All(Function(x) x.passed) AndAlso errorInfo Is Nothing
        }}

        File.WriteAllText("_vb_result.json", JsonSerializer.Serialize(payload), New UTF8Encoding(False))
    End Function
End Module
'''


def parse_vb_compiler_error(output: str, line_offset: int = 0) -> dict:
    for raw_line in output.splitlines():
        line = raw_line.strip()
        m = VB_ERROR_RE.search(line)
        if m:
            ln, _col, code, msg = m.groups()
            code_up = code.upper()
            adj = int(ln) - line_offset
            return {
                "type": f"Error {code_up}",
                "message": msg.strip(),
                "line": adj if adj >= 1 else int(ln),
                "hint": COMPILER_HINTS.get(code_up, "Revisa la línea señalada y la sintaxis de Visual Basic."),
            }
    for raw_line in output.splitlines():
        line = raw_line.strip()
        m = ANY_VB_ERROR_RE.search(line)
        if m:
            code, msg = m.groups()
            code_up = code.upper()
            return {
                "type": f"Error {code_up}",
                "message": msg.strip(),
                "line": None,
                "hint": COMPILER_HINTS.get(
                    code_up,
                    "Asegúrate de mantener los nombres exactos de Module, Class, Sub y Function pedidos.",
                ),
            }
    snippet = "\n".join(output.strip().splitlines()[:6]) or "No se pudo compilar el código Visual Basic."
    return {
        "type": "CompileError",
        "message": snippet,
        "line": None,
        "hint": "Revisa los cierres (`End If`, `End Sub`, `End Function`, `End Module`) y los `Imports`.",
    }


def ensure_vb_restored():
    RUNNER_DIR.mkdir(parents=True, exist_ok=True)
    if not VBPROJ_PATH.exists():
        VBPROJ_PATH.write_text(VBPROJ_CONTENT, encoding="utf-8")
    assets = RUNNER_DIR / "obj" / "project.assets.json"
    if not assets.exists():
        nuget_cache = Path.home() / ".nuget" / "packages"
        cmd = ["dotnet", "restore", str(VBPROJ_PATH), "--nologo"]
        if nuget_cache.exists():
            cmd.extend(["--source", str(nuget_cache), "--ignore-failed-sources"])
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if proc.returncode != 0:
            raise RuntimeError(proc.stderr or proc.stdout or "Error en dotnet restore (VB.NET)")


def execute_vb_in_sandbox(
    sandbox_files: dict,
    code: str,
    mode: str,
    tests_code: str = "",
    sandbox_sqlite: dict | None = None,
    allow_top_level: bool = False,
) -> dict:
    """Compila y ejecuta código Visual Basic (.NET 10) con SQLite real en carpeta temporal."""
    with tempfile.TemporaryDirectory(prefix="taller_vb_") as tmpdir:
        tmp = Path(tmpdir)
        for filename, content in (sandbox_files or {}).items():
            target = tmp / filename
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

        initial_db_previews = seed_sqlite_files(tmp, sandbox_sqlite or {})
        initial_all_files = {**(sandbox_files or {}), **initial_db_previews}
        initial_statuses = {k: "unchanged" for k in initial_all_files}

        user_src, line_offset = prepare_vb_code(code, allow_top_level=allow_top_level)
        harness_src = build_vb_harness(mode, tests_code, line_offset)

        env = os.environ.copy()
        env["DOTNET_NOLOGO"] = "1"
        env["DOTNET_CLI_TELEMETRY_OPTOUT"] = "1"

        with VB_LOCK:
            try:
                ensure_vb_restored()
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
            dll_path = RUNNER_DIR / "bin" / "Debug" / "VbRunner.dll"
            deps_ok = (RUNNER_DIR / "bin" / "Debug" / "VbRunner.runtimeconfig.json").exists()

            if cached_dll.exists() and deps_ok:
                shutil.copy2(cached_dll, dll_path)
            else:
                (RUNNER_DIR / "UserCode.vb").write_text(user_src, encoding="utf-8")
                (RUNNER_DIR / "Harness.vb").write_text(harness_src, encoding="utf-8")

                t_build = time.perf_counter()
                try:
                    build_proc = subprocess.run(
                        [
                            "dotnet",
                            "build",
                            str(VBPROJ_PATH),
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
                            "message": "La compilación de Visual Basic tardó demasiado.",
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
                        "error": parse_vb_compiler_error(combined, line_offset=line_offset),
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
                        "message": "El programa Visual Basic tardó más de 10 segundos y se detuvo automáticamente.",
                        "line": None,
                        "hint": "Revisa si tienes un bucle Do/While infinito o una llamada HTTP bloqueada.",
                    },
                    "files": initial_all_files,
                    "file_statuses": initial_statuses,
                    "tests": [],
                    "all_passed": False,
                }

        res_path = tmp / "_vb_result.json"
        files, file_statuses = snapshot_sandbox(tmp, sandbox_files or {}, initial_db_previews)
        for internal in VB_INTERNAL_FILES:
            files.pop(internal, None)
            file_statuses.pop(internal, None)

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
                    "hint": "Comprueba si hubo una terminación abrupta (Environment.Exit o recursión infinita).",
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


__all__ = [
    "execute_vb_in_sandbox",
    "ensure_vb_restored",
    "render_sqlite_preview",
    "render_sqlite_sql_preview",
]
