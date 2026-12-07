"""Motor real de WPF (.NET 10 WindowsDesktop) con vista previa PNG en vivo.

Soporta dos tipos de lección:
- `xaml`: parsea XAML real con `XamlReader.Parse` en hilo `[STAThread]`, inyecta
  `DataContext` de ejemplo si existe, renderiza un PNG HiDPI con
  `RenderTargetBitmap`, inspecciona el árbol lógico de controles y ejecuta
  comprobaciones sobre los objetos WPF reales. Usa caché de compilación SHA-256
  para que las ediciones XAML se ejecuten en ~200 ms.
- `csharp`: compila ViewModels, `IValueConverter`, `ICommand` y repositorios
  SQLite en `net10.0-windows` (`<UseWPF>true</UseWPF>`), los prueba sobre
  controles WPF reales y opcionalmente renderiza un PNG enlazado al ViewModel.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

from courses.csharp_runner import (
    COMPILER_HINTS,
    parse_compiler_error,
    seed_sqlite_files,
    snapshot_sandbox,
)

BASE_DIR = Path(__file__).resolve().parent.parent
RUNNER_DIR = BASE_DIR / ".wpf_runner"
CSPROJ_PATH = RUNNER_DIR / "WpfRunner.csproj"
BUILD_HASH_PATH = RUNNER_DIR / ".last_build_hash"
WPF_LOCK = threading.Lock()

CSPROJ_CONTENT = """<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net10.0-windows</TargetFramework>
    <UseWPF>true</UseWPF>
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

XAML_HELPERS_CS = r'''
internal static class _WpfHelpers
{
    public static string EnsureNamespaces(string raw)
    {
        var s = (raw ?? "").Trim();
        if (string.IsNullOrEmpty(s))
            throw new InvalidOperationException("El editor XAML está vacío.");
        // Quita declaración XML si el alumno la incluye
        if (s.StartsWith("<?xml", StringComparison.OrdinalIgnoreCase))
        {
            var end = s.IndexOf("?>", StringComparison.Ordinal);
            if (end > 0) s = s[(end + 2)..].TrimStart();
        }
        // Inyecta xmlns estándar si la etiqueta raíz no lo trae
        var firstTagEnd = s.IndexOf('>');
        if (firstTagEnd > 1 && s[0] == '<')
        {
            var head = s[..firstTagEnd];
            var insertPos = head.EndsWith("/") ? firstTagEnd - 1 : firstTagEnd;
            var add = "";
            if (!head.Contains("xmlns=", StringComparison.Ordinal))
                add += " xmlns=\"http://schemas.microsoft.com/winfx/2006/xaml/presentation\"";
            if (!head.Contains("xmlns:x=", StringComparison.Ordinal))
                add += " xmlns:x=\"http://schemas.microsoft.com/winfx/2006/xaml\"";
            if (add.Length > 0)
                s = s[..insertPos] + add + s[insertPos..];
        }
        return s;
    }

    public static FrameworkElement WrapForRender(object parsed, out FrameworkElement logicalRoot, double width = 560)
    {
        if (parsed is Window win)
        {
            logicalRoot = win;
            var content = win.Content as UIElement;
            win.Content = null;
            var chrome = new DockPanel();
            var titleBar = new Border
            {
                Background = new SolidColorBrush((Color)ColorConverter.ConvertFromString("#1E293B")),
                Padding = new Thickness(12, 7, 12, 7),
                Child = new TextBlock
                {
                    Text = string.IsNullOrWhiteSpace(win.Title) ? "Ventana WPF" : win.Title,
                    Foreground = Brushes.White,
                    FontSize = 12,
                    FontWeight = FontWeights.SemiBold,
                }
            };
            DockPanel.SetDock(titleBar, Dock.Top);
            chrome.Children.Add(titleBar);
            var body = new Border
            {
                Background = win.Background ?? Brushes.White,
                Child = content,
                Padding = win.Padding,
            };
            chrome.Children.Add(body);
            var frame = new Border
            {
                Child = chrome,
                BorderBrush = new SolidColorBrush((Color)ColorConverter.ConvertFromString("#CBD5E1")),
                BorderThickness = new Thickness(1),
                CornerRadius = new CornerRadius(8),
                Width = width - 32,
                Background = Brushes.White,
            };
            return new Border
            {
                Background = new SolidColorBrush((Color)ColorConverter.ConvertFromString("#F1F5F9")),
                Padding = new Thickness(16),
                Width = width,
                Child = frame,
            };
        }

        if (parsed is FrameworkElement fe)
        {
            logicalRoot = fe;
            return new Border
            {
                Background = new SolidColorBrush((Color)ColorConverter.ConvertFromString("#F8FAFC")),
                Padding = new Thickness(18),
                Width = width,
                Child = fe,
            };
        }

        throw new InvalidOperationException($"El elemento raíz debe ser un control WPF (se recibió {parsed?.GetType().Name ?? "null"}).");
    }

    public static string RenderToBase64Png(FrameworkElement host, double width = 560, double scale = 1.5)
    {
        host.Measure(new Size(width, double.PositiveInfinity));
        var desiredH = host.DesiredSize.Height;
        if (double.IsNaN(desiredH) || double.IsInfinity(desiredH) || desiredH < 110)
            desiredH = Math.Max(130, desiredH);
        var height = Math.Clamp(Math.Ceiling(desiredH), 110, 620);

        host.Arrange(new Rect(0, 0, width, height));
        host.UpdateLayout();

        // Fuerza una pasada del Dispatcher para que Bindings e ItemsControl generen contenedores
        var frame = new System.Windows.Threading.DispatcherFrame();
        System.Windows.Threading.Dispatcher.CurrentDispatcher.BeginInvoke(
            System.Windows.Threading.DispatcherPriority.Background,
            new Action(() => frame.Continue = false)
        );
        System.Windows.Threading.Dispatcher.PushFrame(frame);

        host.Measure(new Size(width, double.PositiveInfinity));
        height = Math.Clamp(Math.Ceiling(Math.Max(height, host.DesiredSize.Height)), 110, 620);
        host.Arrange(new Rect(0, 0, width, height));
        host.UpdateLayout();

        int pxW = (int)Math.Ceiling(width * scale);
        int pxH = (int)Math.Ceiling(height * scale);
        var rtb = new RenderTargetBitmap(pxW, pxH, 96 * scale, 96 * scale, PixelFormats.Pbgra32);
        rtb.Render(host);

        var enc = new PngBitmapEncoder();
        enc.Frames.Add(BitmapFrame.Create(rtb));
        using var ms = new MemoryStream();
        enc.Save(ms);
        return "data:image/png;base64," + Convert.ToBase64String(ms.ToArray());
    }

    public static IEnumerable<DependencyObject> WalkLogical(DependencyObject root)
    {
        if (root == null) yield break;
        yield return root;
        foreach (var child in LogicalTreeHelper.GetChildren(root))
        {
            if (child is DependencyObject dep)
            {
                foreach (var sub in WalkLogical(dep))
                    yield return sub;
            }
        }
    }

    public static T FindByName<T>(DependencyObject root, string name) where T : FrameworkElement
    {
        return WalkLogical(root).OfType<T>().FirstOrDefault(e => e.Name == name);
    }

    public static List<T> FindAll<T>(DependencyObject root) where T : DependencyObject
    {
        return WalkLogical(root).OfType<T>().ToList();
    }

    public static List<_VarItem> InspectLogicalTree(DependencyObject root)
    {
        var items = new List<_VarItem>();
        void Visit(DependencyObject node, int depth)
        {
            if (node == null || items.Count >= 32) return;
            var indent = new string(' ', depth * 2);
            var tname = node.GetType().Name;
            var name = node is FrameworkElement fe && !string.IsNullOrEmpty(fe.Name) ? $"x:Name=\"{fe.Name}\"" : "";
            var details = new List<string>();
            if (!string.IsNullOrEmpty(name)) details.Add(name);
            if (node is TextBlock tb && !string.IsNullOrEmpty(tb.Text)) details.Add($"Text=\"{tb.Text}\"");
            if (node is ContentControl cc && cc.Content is string s && !string.IsNullOrEmpty(s)) details.Add($"Content=\"{s}\"");
            if (node is TextBox tbox && !string.IsNullOrEmpty(tbox.Text)) details.Add($"Text=\"{tbox.Text}\"");
            if (node is Grid g) details.Add($"{g.RowDefinitions.Count} filas, {g.ColumnDefinitions.Count} cols");
            if (node is DataGrid dg) details.Add($"{dg.Columns.Count} columnas");
            if (node is Panel p && node is not Grid) details.Add($"{p.Children.Count} hijos");
            if (node is UIElement uie)
            {
                var r = Grid.GetRow(uie);
                var c = Grid.GetColumn(uie);
                if (r > 0 || c > 0) details.Add($"Row={r}, Col={c}");
            }
            var label = $"{indent}<{tname}>";
            items.Add(new _VarItem(label, tname, details.Count > 0 ? string.Join(" · ", details) : "(contenedor)"));
            foreach (var ch in LogicalTreeHelper.GetChildren(node))
            {
                if (ch is DependencyObject dep) Visit(dep, depth + 1);
            }
        }
        Visit(root, 0);
        return items;
    }

    public static _ErrItem FriendlyXamlError(Exception ex)
    {
        var inner = ex;
        while (inner.InnerException != null && inner is not XamlParseException)
            inner = inner.InnerException;
        if (inner is XamlParseException xpe)
        {
            int? line = xpe.LineNumber > 0 ? xpe.LineNumber : null;
            var msg = xpe.InnerException?.Message ?? xpe.Message;
            var hint = "Revisa que todas las etiquetas estén bien cerradas, los atributos lleven comillas dobles y las propiedades existan en WPF.";
            if (msg.Contains("StaticResource", StringComparison.OrdinalIgnoreCase) || msg.Contains("recurso", StringComparison.OrdinalIgnoreCase))
                hint = "No se encontró el StaticResource indicado. Comprueba que está definido en Resources ANTES de usarlo y con la misma clave x:Key.";
            else if (msg.Contains("not found", StringComparison.OrdinalIgnoreCase) || msg.Contains("no se encontr", StringComparison.OrdinalIgnoreCase))
                hint = "El control o propiedad no existe en WPF. Revisa mayúsculas (por ejemplo TextBlock, StackPanel, Background).";
            return new _ErrItem("XamlParseException", msg, line, hint);
        }
        return new _ErrItem(inner.GetType().Name, inner.Message, null, "Revisa la sintaxis XML/XAML y los valores de cada propiedad.");
    }
}
'''


def build_xaml_harness(datacontext_code: str, tests_code: str) -> str:
    dc_block = datacontext_code.strip() or "object dataContext = null;"
    grade_block = tests_code.strip() or ""
    return f'''using System;
using System.Collections.Generic;
using System.Collections.ObjectModel;
using System.Diagnostics;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;
using System.Text.Json;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Data;
using System.Windows.Markup;
using System.Windows.Media;
using System.Windows.Media.Imaging;

internal record _TestItem(string name, bool passed, string detail);
internal record _VarItem(string name, string type, string preview);
internal record _ErrItem(string type, string message, int? line, string hint);

public class _MutableArticulo
{{
    public string Nombre {{ get; set; }} = "Auriculares Pro";
    public decimal Precio {{ get; set; }} = 129.90m;
    public bool Disponible {{ get; set; }} = true;
}}

public class _MutableLibro
{{
    public string Titulo {{ get; set; }} = "";
    public string Autor {{ get; set; }} = "";
    public decimal Precio {{ get; set; }}
    public bool Disponible {{ get; set; }}
}}

{XAML_HELPERS_CS}

internal static class _WpfCourseHarness
{{
    [STAThread]
    static void Main(string[] args)
    {{
        Console.OutputEncoding = Encoding.UTF8;
        bool isGrade = args.Contains("--grade");
        var rawXaml = File.ReadAllText("_user.xaml", Encoding.UTF8);

        var sw = Stopwatch.StartNew();
        _ErrItem errorInfo = null;
        string previewPng = null;
        var vars = new List<_VarItem>();
        var tests = new List<_TestItem>();
        var stdout = new StringBuilder();
        FrameworkElement root = null;
        FrameworkElement host = null;

        try
        {{
            var normalized = _WpfHelpers.EnsureNamespaces(rawXaml);
            var parsed = XamlReader.Parse(normalized);
            host = _WpfHelpers.WrapForRender(parsed, out root);

            {dc_block}
            if (dataContext != null)
            {{
                root.DataContext = dataContext;
                host.DataContext = dataContext;
            }}

            previewPng = _WpfHelpers.RenderToBase64Png(host);
            vars = _WpfHelpers.InspectLogicalTree(root);
            var totalControls = _WpfHelpers.FindAll<FrameworkElement>(root).Count;
            stdout.AppendLine($"XAML válido. Raíz: <{{root.GetType().Name}}> ({{totalControls}} controles renderizados).");
            stdout.AppendLine("Abre la pestaña «Vista previa» para ver tu interfaz WPF renderizada.");
        }}
        catch (Exception ex)
        {{
            errorInfo = _WpfHelpers.FriendlyXamlError(ex);
        }}
        finally
        {{
            sw.Stop();
        }}

        if (isGrade && errorInfo == null && root != null)
        {{
            void check(string name, bool cond, string detail = "")
            {{
                tests.Add(new _TestItem(name, cond, cond ? "" : detail));
            }}
            try
            {{
                {grade_block}
            }}
            catch (Exception ex)
            {{
                tests.Add(new _TestItem("Comprobación del árbol WPF", false, ex.Message));
            }}
        }}

        var payload = new
        {{
            stdout = stdout.ToString(),
            stderr = "",
            error = errorInfo,
            duration_ms = Math.Round(sw.Elapsed.TotalMilliseconds, 1),
            variables = vars,
            preview_image = previewPng,
            tests = tests,
            all_passed = tests.Count > 0 && tests.All(x => x.passed) && errorInfo == null,
        }};

        File.WriteAllText("_wpf_result.json", JsonSerializer.Serialize(payload), new UTF8Encoding(false));
    }}
}}
'''


def build_csharp_wpf_harness(mode: str, tests_code: str, preview_code: str) -> str:
    grade_block = tests_code if (mode == "grade" and tests_code.strip()) else ""
    pv_block = preview_code.strip()
    return f'''using System;
using System.Collections.Generic;
using System.Collections.ObjectModel;
using System.Collections.Specialized;
using System.ComponentModel;
using System.Diagnostics;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Text;
using System.Text.Json;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Data;
using System.Windows.Input;
using System.Windows.Markup;
using System.Windows.Media;
using System.Windows.Media.Imaging;
using Microsoft.Data.Sqlite;

internal record _TestItem(string name, bool passed, string detail);
internal record _VarItem(string name, string type, string preview);
internal record _ErrItem(string type, string message, int? line, string hint);

public class _MutableArticulo
{{
    public string Nombre {{ get; set; }} = "Auriculares Pro";
    public decimal Precio {{ get; set; }} = 129.90m;
    public bool Disponible {{ get; set; }} = true;
}}

public class _MutableLibro
{{
    public string Titulo {{ get; set; }} = "";
    public string Autor {{ get; set; }} = "";
    public decimal Precio {{ get; set; }}
    public bool Disponible {{ get; set; }}
}}

{XAML_HELPERS_CS}

internal static class _WpfCsHarness
{{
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
        var hints = new Dictionary<string, string>
        {{
            ["NullReferenceException"] = "Intentaste usar un objeto null (revisa si inicializaste la colección o el comando en el constructor).",
            ["SqliteException"] = "Error SQLite: revisa los nombres de tabla/columnas y los parámetros @...",
            ["ArgumentException"] = "Argumento inválido recibido por un método o constructor.",
            ["InvalidOperationException"] = "Operación no válida en el estado actual del control o conexión.",
            ["InvalidCastException"] = "Conversión de tipo incorrecta (usa pattern matching `if (value is int n)` en tus IValueConverter).",
        }};
        var t = ex.GetType().Name;
        return new _ErrItem(t, ex.Message, ExtractUserLine(ex), hints.GetValueOrDefault(t, "Revisa la línea señalada e imprime valores con Console.WriteLine()."));
    }}

    static List<_VarItem> InspectSymbols()
    {{
        var list = new List<_VarItem>();
        var asm = typeof(_WpfCsHarness).Assembly;
        foreach (var t in asm.GetTypes().OrderBy(x => x.Name))
        {{
            if (!t.IsPublic || t.Name.StartsWith("_") || t.Name.StartsWith("<")) continue;
            if (t.Name == "Solucion") continue;
            var kind = t.IsInterface ? "interface" : (t.GetMethod("<Clone>$") != null ? "record" : "class");
            var ifaces = t.GetInterfaces()
                .Where(i => i.Name is "INotifyPropertyChanged" or "ICommand" or "IValueConverter")
                .Select(i => i.Name)
                .ToList();
            var props = t.GetProperties(BindingFlags.Public | BindingFlags.Instance).Select(p => p.Name).Take(6);
            var desc = string.Join(", ", props);
            if (ifaces.Count > 0) desc = $"[{{string.Join(", ", ifaces)}}] " + desc;
            list.Add(new _VarItem(t.Name, kind, string.IsNullOrWhiteSpace(desc) ? kind : desc));
        }}
        return list;
    }}

    [STAThread]
    static void Main()
    {{
        Console.OutputEncoding = Encoding.UTF8;
        var origOut = Console.Out;
        var origErr = Console.Error;
        var outSw = new StringWriter();
        var errSw = new StringWriter();

        _ErrItem errorInfo = null;
        string previewPng = null;
        var tests = new List<_TestItem>();
        var sw = Stopwatch.StartNew();

        try
        {{
            Console.SetOut(outSw);
            Console.SetError(errSw);
            var solType = typeof(_WpfCsHarness).Assembly.GetType("Solucion");
            var m = solType?.GetMethod("Ejecutar", BindingFlags.Public | BindingFlags.Static, Type.EmptyTypes);
            m?.Invoke(null, null);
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

        if (errorInfo == null)
        {{
            try
            {{
                {pv_block}
            }}
            catch
            {{
                // La vista previa es auxiliar; no bloquea pruebas si el alumno aún no completó la clase
            }}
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
                tests.Add(new _TestItem("Ejecución de pruebas WPF", false, $"{{fe.type}}: {{fe.message}}. {{fe.hint}}"));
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
            preview_image = previewPng,
            tests = tests,
            all_passed = tests.Count > 0 && tests.All(x => x.passed) && errorInfo == null,
        }};

        File.WriteAllText("_wpf_result.json", JsonSerializer.Serialize(payload), new UTF8Encoding(false));
    }}
}}
'''


def _ensure_restored():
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
            raise RuntimeError(proc.stderr or proc.stdout or "Error en dotnet restore WPF")


def _build_if_changed(user_cs: str, harness_cs: str, env: dict) -> dict | None:
    """Compila solo si UserCode.cs o Harness.cs cambiaron (caché SHA-256)."""
    digest = hashlib.sha256((user_cs + "\n---SPLIT---\n" + harness_cs).encode("utf-8")).hexdigest()
    dll_path = RUNNER_DIR / "bin" / "Debug" / "WpfRunner.dll"
    if dll_path.exists() and BUILD_HASH_PATH.exists():
        if BUILD_HASH_PATH.read_text(encoding="utf-8").strip() == digest:
            return None

    (RUNNER_DIR / "UserCode.cs").write_text(user_cs, encoding="utf-8")
    (RUNNER_DIR / "Harness.cs").write_text(harness_cs, encoding="utf-8")

    proc = subprocess.run(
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
        timeout=30,
        env=env,
    )
    if proc.returncode != 0:
        combined = (proc.stdout or "") + "\n" + (proc.stderr or "")
        if BUILD_HASH_PATH.exists():
            BUILD_HASH_PATH.unlink(missing_ok=True)
        return parse_compiler_error(combined)

    BUILD_HASH_PATH.write_text(digest, encoding="utf-8")
    return None


def execute_wpf_in_sandbox(
    kind: str,
    code: str,
    mode: str,
    sandbox_files: dict | None = None,
    sandbox_sqlite: dict | None = None,
    tests_code: str = "",
    datacontext_code: str = "",
    preview_code: str = "",
) -> dict:
    """Ejecuta una lección XAML o C# WPF y devuelve salida, árbol/símbolos, tests y PNG en base64."""
    if sys.platform != "win32":
        return {
            "stdout": "",
            "stderr": "",
            "duration_ms": 0,
            "variables": [],
            "error": {
                "type": "EntornoNoSoportado",
                "message": "WPF requiere Windows Desktop (.NET WindowsDesktop) y este servidor corre en Linux.",
                "line": None,
                "hint": "Puedes estudiar toda la teoría, el código XAML y las preguntas aquí, o ejecutar las vistas WPF en local en Windows.",
            },
            "files": {},
            "file_statuses": {},
            "tests": [],
            "all_passed": False,
        }
    with tempfile.TemporaryDirectory(prefix="taller_wpf_") as tmpdir:
        tmp = Path(tmpdir)
        for fname, content in (sandbox_files or {}).items():
            p = tmp / fname
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8")

        initial_db = seed_sqlite_files(tmp, sandbox_sqlite or {})
        initial_all = {**(sandbox_files or {}), **initial_db}
        initial_statuses = {k: "unchanged" for k in initial_all}

        env = os.environ.copy()
        env["DOTNET_NOLOGO"] = "1"
        env["DOTNET_CLI_TELEMETRY_OPTOUT"] = "1"

        if kind == "xaml":
            (tmp / "_user.xaml").write_text(code, encoding="utf-8")
            user_cs = "internal static class _UnusedUser {}"
            harness_cs = build_xaml_harness(datacontext_code, tests_code)
            extra_args = ["--grade"] if mode == "grade" else []
        else:
            user_cs = code
            harness_cs = build_csharp_wpf_harness(mode, tests_code, preview_code)
            extra_args = []

        with WPF_LOCK:
            try:
                _ensure_restored()
                t0 = time.perf_counter()
                compile_err = _build_if_changed(user_cs, harness_cs, env)
            except Exception as exc:
                return {
                    "stdout": "",
                    "stderr": "",
                    "duration_ms": 0.0,
                    "variables": [],
                    "preview_image": None,
                    "error": {
                        "type": "SetupError",
                        "message": str(exc),
                        "line": None,
                        "hint": "Verifica que WindowsDesktop .NET 10 está instalado.",
                    },
                    "files": initial_all,
                    "file_statuses": initial_statuses,
                    "tests": [],
                    "all_passed": False,
                }

            if compile_err is not None:
                return {
                    "stdout": "",
                    "stderr": "",
                    "duration_ms": round((time.perf_counter() - t0) * 1000, 1),
                    "variables": [],
                    "preview_image": None,
                    "error": compile_err,
                    "files": initial_all,
                    "file_statuses": initial_statuses,
                    "tests": [],
                    "all_passed": False,
                }

            dll_path = RUNNER_DIR / "bin" / "Debug" / "WpfRunner.dll"
            try:
                run_proc = subprocess.run(
                    ["dotnet", str(dll_path), *extra_args],
                    cwd=str(tmp),
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=12,
                    env=env,
                )
            except subprocess.TimeoutExpired:
                return {
                    "stdout": "",
                    "stderr": "",
                    "duration_ms": 12000.0,
                    "variables": [],
                    "preview_image": None,
                    "error": {
                        "type": "TimeoutError",
                        "message": "El renderizado o código WPF tardó más de 12 segundos.",
                        "line": None,
                        "hint": "Evita abrir ventanas modales (ShowDialog) o bucles infinitos.",
                    },
                    "files": initial_all,
                    "file_statuses": initial_statuses,
                    "tests": [],
                    "all_passed": False,
                }

        res_path = tmp / "_wpf_result.json"
        for hidden_tmp in ("_user.xaml", "_wpf_result.json", "biblio_grade.db"):
            hp = tmp / hidden_tmp
            if hp.exists():
                if hidden_tmp == "_wpf_result.json":
                    continue
                hp.unlink(missing_ok=True)

        files, file_statuses = snapshot_sandbox(tmp, sandbox_files or {}, initial_db)
        files.pop("_wpf_result.json", None)
        file_statuses.pop("_wpf_result.json", None)

        if not res_path.exists():
            return {
                "stdout": run_proc.stdout,
                "stderr": run_proc.stderr,
                "duration_ms": 0.0,
                "variables": [],
                "preview_image": None,
                "error": {
                    "type": "RuntimeError",
                    "message": (run_proc.stderr or run_proc.stdout).strip() or "No se pudo ejecutar WPF.",
                    "line": None,
                    "hint": "Comprueba que tu código no llama a Application.Current.Shutdown() ni ShowDialog().",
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
