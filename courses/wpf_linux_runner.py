"""Motor WPF multiplataforma para Linux (parser XAML + vista previa SVG + .NET 10 MVVM).

Cuando Taller de Código corre en Linux (donde no existe `net10.0-windows`):
- Lecciones `xaml`: parsea el XAML real con `xml.etree.ElementTree`, valida el
  árbol de controles, recursos, estilos, bindings y DataGrid, genera una vista
  previa visual en SVG (`data:image/svg+xml;base64,...`) y ejecuta las
  comprobaciones deterministas de la lección.
- Lecciones `csharp` (MVVM: `IValueConverter`, `INotifyPropertyChanged`,
  `ObservableCollection`, `ICommand`, SQLite): compila y ejecuta C# real con
  `.NET 10` (`net10.0`) usando un shim ligero de controles WPF + caché SHA-256.
"""

from __future__ import annotations

import base64
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from courses.csharp_runner import (
    parse_compiler_error,
    seed_sqlite_files,
    snapshot_sandbox,
)

BASE_DIR = Path(__file__).resolve().parent.parent
LINUX_RUNNER_DIR = BASE_DIR / ".wpf_linux_runner"
LINUX_CACHE_DIR = LINUX_RUNNER_DIR / ".cache"
LINUX_CSPROJ_PATH = LINUX_RUNNER_DIR / "WpfLinuxRunner.csproj"
LINUX_LOCK = threading.Lock()
MAX_DLL_CACHE = 24

WPF_NS = "http://schemas.microsoft.com/winfx/2006/xaml/presentation"
X_NS = "http://schemas.microsoft.com/winfx/2006/xaml"

LINUX_CSPROJ_CONTENT = """<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>disable</Nullable>
    <GenerateAssemblyInfo>false</GenerateAssemblyInfo>
  </PropertyGroup>
  <ItemGroup>
    <PackageReference Include="Microsoft.Data.Sqlite" Version="10.0.0" />
  </ItemGroup>
</Project>
"""

WPF_LINUX_SHIM_CS = r"""
using System;
using System.Collections;
using System.Collections.Generic;
using System.Collections.Specialized;
using System.ComponentModel;
using System.Globalization;
using System.Reflection;
using System.Windows.Input;

namespace System.Windows
{
    public enum Visibility { Visible, Hidden, Collapsed }

    public sealed class DependencyProperty
    {
        public string Name { get; }
        public DependencyProperty(string name) => Name = name;
    }

    public class FrameworkElement
    {
        public object DataContext { get; set; }
        public bool IsEnabled { get; set; } = true;
        public Visibility Visibility { get; set; } = Visibility.Visible;
        public string Name { get; set; } = "";
    }
}

namespace System.Windows.Data
{
    public enum BindingMode { Default, TwoWay, OneWay, OneTime, OneWayToSource }
    public enum UpdateSourceTrigger { Default, PropertyChanged, LostFocus, Explicit }

    public interface IValueConverter
    {
        object Convert(object value, Type targetType, object parameter, CultureInfo culture);
        object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture);
    }

    public class PropertyPath
    {
        public string Path { get; set; }
        public PropertyPath(string path) => Path = path;
    }

    public class Binding
    {
        public PropertyPath Path { get; set; }
        public BindingMode Mode { get; set; } = BindingMode.Default;
        public UpdateSourceTrigger UpdateSourceTrigger { get; set; } = UpdateSourceTrigger.Default;
        public string StringFormat { get; set; }
        public IValueConverter Converter { get; set; }
        public object Source { get; set; }

        public Binding() { }
        public Binding(string path) => Path = new PropertyPath(path);
    }
}

namespace System.Windows.Media
{
    public class Brush { }
    public class SolidColorBrush : Brush
    {
        public string ColorHex { get; }
        public SolidColorBrush(string hex = "#2563EB") => ColorHex = hex;
    }
    public static class Brushes
    {
        public static SolidColorBrush White { get; } = new("#FFFFFF");
        public static SolidColorBrush Black { get; } = new("#000000");
        public static SolidColorBrush Red { get; } = new("#DC2626");
        public static SolidColorBrush Green { get; } = new("#16A34A");
        public static SolidColorBrush Blue { get; } = new("#2563EB");
        public static SolidColorBrush Gray { get; } = new("#64748B");
        public static SolidColorBrush Orange { get; } = new("#EA580C");
        public static SolidColorBrush SeaGreen { get; } = new("#2E8B57");
        public static SolidColorBrush SteelBlue { get; } = new("#4682B4");
        public static SolidColorBrush Firebrick { get; } = new("#B22222");
    }
}

namespace System.Windows.Controls
{
    using System.Windows;
    using System.Windows.Data;
    using System.Windows.Input;

    public class TextBlock : FrameworkElement
    {
        public static readonly DependencyProperty TextProperty = new("Text");
        public string Text { get; set; } = "";
        private Binding _textBinding;

        public void SetBinding(DependencyProperty dp, Binding binding)
        {
            if (dp == TextProperty)
            {
                _textBinding = binding;
                RefreshText();
                if (DataContext is INotifyPropertyChanged inpc)
                    inpc.PropertyChanged += (_, __) => RefreshText();
            }
        }

        private void RefreshText()
        {
            if (_textBinding?.Path?.Path == null) return;
            var src = _textBinding.Source ?? DataContext;
            if (src == null) return;
            var prop = src.GetType().GetProperty(_textBinding.Path.Path, BindingFlags.Public | BindingFlags.Instance);
            if (prop == null) return;
            var val = prop.GetValue(src);
            if (_textBinding.Converter != null)
                val = _textBinding.Converter.Convert(val, typeof(string), null, CultureInfo.InvariantCulture);
            if (!string.IsNullOrEmpty(_textBinding.StringFormat))
            {
                var fmt = _textBinding.StringFormat.StartsWith("{}") ? _textBinding.StringFormat[2..] : _textBinding.StringFormat;
                Text = string.Format(CultureInfo.InvariantCulture, fmt, val);
            }
            else
            {
                Text = Convert.ToString(val, CultureInfo.InvariantCulture) ?? "";
            }
        }
    }

    public class ItemsCollection : List<object> { }

    public class ListBox : FrameworkElement
    {
        private IEnumerable _itemsSource;
        public ItemsCollection Items { get; } = new();
        public IEnumerable ItemsSource
        {
            get => _itemsSource;
            set
            {
                _itemsSource = value;
                SyncItems();
                if (_itemsSource is INotifyCollectionChanged ncc)
                    ncc.CollectionChanged += (_, __) => SyncItems();
            }
        }

        private void SyncItems()
        {
            Items.Clear();
            if (_itemsSource == null) return;
            foreach (var it in _itemsSource) Items.Add(it);
        }
    }

    public class Button : FrameworkElement
    {
        private ICommand _command;
        public object Content { get; set; }
        public object CommandParameter { get; set; }
        public ICommand Command
        {
            get => _command;
            set
            {
                _command = value;
                SyncEnabled();
                if (_command != null)
                    _command.CanExecuteChanged += (_, __) => SyncEnabled();
            }
        }

        private void SyncEnabled()
        {
            IsEnabled = _command == null || _command.CanExecute(CommandParameter);
        }
    }
}
"""


def _local_tag(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def _attr(elem: ET.Element, name: str, default: str = "") -> str:
    if name in elem.attrib:
        return elem.attrib[name]
    if name.startswith("x:"):
        k = f"{{{X_NS}}}{name[2:]}"
        if k in elem.attrib:
            return elem.attrib[k]
    for k, v in elem.attrib.items():
        if k.rsplit("}", 1)[-1] == name:
            return v
    return default


def _parse_xaml(code: str) -> tuple[ET.Element | None, dict | None]:
    raw = (code or "").strip()
    if not raw:
        return None, {
            "type": "XamlVacio",
            "message": "El editor XAML está vacío.",
            "line": 1,
            "hint": "Escribe al menos una etiqueta raíz como <Border> o <Grid>.",
        }
    # Inyectar xmlns por defecto si el usuario no los puso
    if "xmlns=" not in raw:
        raw = re.sub(
            r"^<([A-Za-z_][A-Za-z0-9_.]*)",
            rf'<\1 xmlns="{WPF_NS}" xmlns:x="{X_NS}"',
            raw,
            count=1,
        )
    elif "xmlns:x=" not in raw:
        raw = re.sub(
            r"^<([A-Za-z_][A-Za-z0-9_.]*)",
            rf'<\1 xmlns:x="{X_NS}"',
            raw,
            count=1,
        )
    try:
        return ET.fromstring(raw), None
    except ET.ParseError as exc:
        line = exc.position[0] if getattr(exc, "position", None) else None
        return None, {
            "type": "XamlParseException",
            "message": f"Error de sintaxis XAML: {exc}",
            "line": line,
            "hint": "Revisa que todas las etiquetas estén cerradas (<Tag ... /> o </Tag>) y que los atributos usen comillas.",
        }


def _iter_controls(root: ET.Element):
    for elem in root.iter():
        tag = _local_tag(elem.tag)
        if "." not in tag:
            yield elem, tag


def _find_by_name(root: ET.Element, name: str) -> ET.Element | None:
    for elem in root.iter():
        if _attr(elem, "x:Name") == name or _attr(elem, "Name") == name:
            return elem
    return None


def _parse_num(val: str) -> float:
    m = re.search(r"-?\d+(?:\.\d+)?", str(val or ""))
    return float(m.group(0)) if m else 0.0


def _collect_resources(root: ET.Element) -> tuple[dict[str, str], dict[str, ET.Element]]:
    brushes: dict[str, str] = {}
    styles: dict[str, ET.Element] = {}
    for elem in root.iter():
        tag = _local_tag(elem.tag)
        key = _attr(elem, "x:Key")
        if not key:
            continue
        if tag == "SolidColorBrush":
            brushes[key] = _attr(elem, "Color", "#2563EB")
        elif tag == "Style":
            styles[key] = elem
    return brushes, styles


def _resolve_color(val: str, brushes: dict[str, str], default: str) -> str:
    v = (val or "").strip()
    if not v:
        return default
    m = re.search(r"StaticResource\s+([A-Za-z0-9_]+)", v)
    if m and m.group(1) in brushes:
        return brushes[m.group(1)]
    if v.startswith("#") or re.match(r"^[A-Za-z]+$", v):
        return v
    return default


def _build_xaml_tree_vars(root: ET.Element) -> list[dict]:
    items = []
    for elem, tag in _iter_controls(root):
        if tag in ("SolidColorBrush", "Style", "Setter", "RowDefinition", "ColumnDefinition", "DataTemplate"):
            continue
        xname = _attr(elem, "x:Name") or _attr(elem, "Name")
        parts = []
        if xname:
            parts.append(f'x:Name="{xname}"')
        for k in ("Text", "Content", "Header", "ItemsSource", "Orientation", "Grid.Row", "Grid.Column", "DockPanel.Dock"):
            v = _attr(elem, k)
            if v:
                parts.append(f'{k}="{v}"')
        items.append({
            "name": xname or tag,
            "type": tag,
            "preview": " | ".join(parts) if parts else "(contenedor WPF)",
        })
        if len(items) >= 24:
            break
    return items


def _render_xaml_svg(root: ET.Element, title_hint: str = "Vista previa WPF (Linux SVG)") -> str:
    brushes, _ = _collect_resources(root)
    bg = _resolve_color(_attr(root, "Background"), brushes, "#FFFFFF")
    border_col = _resolve_color(_attr(root, "BorderBrush"), brushes, "#CBD5E1")
    w, h = 640, 360
    shapes: list[str] = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="12" fill="#F1F5F9"/>',
        f'<rect x="16" y="14" width="{w-32}" height="28" rx="8" fill="#0F172A"/>',
        '<circle cx="32" cy="28" r="4.5" fill="#F87171"/>',
        '<circle cx="46" cy="28" r="4.5" fill="#FBBF24"/>',
        '<circle cx="60" cy="28" r="4.5" fill="#34D399"/>',
        f'<text x="78" y="32" fill="#E2E8F0" font-family="Segoe UI, sans-serif" font-size="11.5" font-weight="600">{html.escape(title_hint)}</text>',
        f'<rect x="16" y="48" width="{w-32}" height="{h-64}" rx="10" fill="{html.escape(bg)}" stroke="{html.escape(border_col)}" stroke-width="1.5"/>',
    ]

    y = 74
    x_left = 36
    max_w = w - 72

    for elem, tag in _iter_controls(root):
        if y > h - 34:
            break
        if tag == "TextBlock":
            txt = _attr(elem, "Text") or (elem.text or "").strip() or "(TextBlock)"
            txt = re.sub(r"\{Binding[^}]*\}", "Dato enlazado", txt)
            fg = _resolve_color(_attr(elem, "Foreground"), brushes, "#0F172A")
            fw = "700" if _attr(elem, "FontWeight").lower() in ("bold", "semibold") else "400"
            fs = min(22, max(12, int(_parse_num(_attr(elem, "FontSize")) or 14)))
            shapes.append(
                f'<text x="{x_left}" y="{y + fs}" fill="{html.escape(fg)}" font-family="Segoe UI, sans-serif" font-size="{fs}" font-weight="{fw}">{html.escape(txt[:68])}</text>'
            )
            y += fs + 12
        elif tag == "TextBox":
            txt = _attr(elem, "Text") or _attr(elem, "x:Name") or "Escribe aquí..."
            txt = re.sub(r"\{Binding[^}]*\}", "Texto enlazado", txt)
            shapes.append(f'<rect x="{x_left}" y="{y}" width="{min(360, max_w)}" height="30" rx="6" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.2"/>')
            shapes.append(f'<text x="{x_left + 10}" y="{y + 19}" fill="#475569" font-family="Segoe UI, sans-serif" font-size="12.5">{html.escape(txt[:48])}</text>')
            y += 38
        elif tag == "Button":
            txt = _attr(elem, "Content") or (elem.text or "").strip() or "Botón"
            bt_bg = _resolve_color(_attr(elem, "Background"), brushes, "#2563EB")
            if "BotonPeligro" in _attr(elem, "Style"):
                bt_bg = "#DC2626"
            shapes.append(f'<rect x="{x_left}" y="{y}" width="150" height="32" rx="7" fill="{html.escape(bt_bg)}"/>')
            shapes.append(f'<text x="{x_left + 75}" y="{y + 20}" text-anchor="middle" fill="#FFFFFF" font-family="Segoe UI, sans-serif" font-size="12.5" font-weight="600">{html.escape(txt[:22])}</text>')
            y += 40
        elif tag == "CheckBox":
            txt = _attr(elem, "Content") or "Opción"
            shapes.append(f'<rect x="{x_left}" y="{y + 2}" width="16" height="16" rx="4" fill="#2563EB"/>')
            shapes.append(f'<path d="M{x_left+3} {y+10} l3 3 l6 -6" stroke="#FFFFFF" stroke-width="2" fill="none" stroke-linecap="round"/>')
            shapes.append(f'<text x="{x_left + 24}" y="{y + 14}" fill="#1E293B" font-family="Segoe UI, sans-serif" font-size="13">{html.escape(txt[:50])}</text>')
            y += 28
        elif tag == "Slider":
            shapes.append(f'<rect x="{x_left}" y="{y + 8}" width="260" height="6" rx="3" fill="#CBD5E1"/>')
            shapes.append(f'<rect x="{x_left}" y="{y + 8}" width="130" height="6" rx="3" fill="#0284C7"/>')
            shapes.append(f'<circle cx="{x_left + 130}" cy="{y + 11}" r="8" fill="#0284C7" stroke="#FFFFFF" stroke-width="2"/>')
            y += 28
        elif tag == "DataGrid":
            cols = [_attr(c, "Header") or "Col" for c in elem.iter() if _local_tag(c.tag) in ("DataGridTextColumn", "DataGridCheckBoxColumn")]
            if not cols:
                cols = ["Columna 1", "Columna 2"]
            col_w = max(80, max_w // len(cols))
            shapes.append(f'<rect x="{x_left}" y="{y}" width="{max_w}" height="96" rx="7" fill="#FFFFFF" stroke="#CBD5E1"/>')
            shapes.append(f'<rect x="{x_left}" y="{y}" width="{max_w}" height="28" rx="7" fill="#E2E8F0"/>')
            for i, ch in enumerate(cols[:6]):
                shapes.append(f'<text x="{x_left + 10 + i * col_w}" y="{y + 18}" fill="#0F172A" font-family="Segoe UI, sans-serif" font-size="11.5" font-weight="700">{html.escape(ch[:14])}</text>')
            for r_i, sample in enumerate([("Clean Code", "R. Martin", "38.50 EUR", "✓"), ("WPF Pro", "A. Díaz", "42.00 EUR", "✓")]):
                ry = y + 28 + r_i * 32
                shapes.append(f'<line x1="{x_left}" y1="{ry}" x2="{x_left + max_w}" y2="{ry}" stroke="#E2E8F0"/>')
                for i in range(min(len(cols), len(sample))):
                    shapes.append(f'<text x="{x_left + 10 + i * col_w}" y="{ry + 20}" fill="#334155" font-family="Segoe UI, sans-serif" font-size="11.5">{html.escape(sample[i])}</text>')
            y += 108
        elif tag == "ListBox":
            shapes.append(f'<rect x="{x_left}" y="{y}" width="{max_w}" height="78" rx="7" fill="#F8FAFC" stroke="#CBD5E1"/>')
            for r_i, lbl in enumerate(["Teclado Mecánico · Periféricos · 69.00 EUR", "Monitor 27 UHD · Monitores · 299.00 EUR"]):
                ry = y + 24 + r_i * 30
                shapes.append(f'<text x="{x_left + 12}" y="{ry}" fill="#1E293B" font-family="Segoe UI, sans-serif" font-size="12">{html.escape(lbl)}</text>')
            y += 86

    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + "".join(shapes) + "</svg>"
    b64 = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f"data:image/svg+xml;base64,{b64}"


def _grade_xaml_lesson(lesson_id: str, root: ET.Element, raw_code: str) -> list[dict]:
    tests: list[dict] = []

    def check(name: str, cond: bool, detail: str = ""):
        tests.append({"name": name, "passed": bool(cond), "detail": "" if cond else detail})

    brushes, styles = _collect_resources(root)
    controls = list(_iter_controls(root))

    if lesson_id == "wpf-01-xaml-stack":
        check(
            "La raíz es un Border con CornerRadius y Padding > 0",
            _local_tag(root.tag) == "Border" and _parse_num(_attr(root, "CornerRadius")) > 0 and _parse_num(_attr(root, "Padding")) > 0,
            'Usa <Border CornerRadius="12" Padding="20"> como etiqueta raíz.',
        )
        sp = next((e for e, t in controls if t == "StackPanel"), None)
        check("Contiene un StackPanel vertical", sp is not None and _attr(sp, "Orientation", "Vertical").lower() == "vertical", "Añade un <StackPanel> dentro del Border.")
        bold_tb = any(t == "TextBlock" and _attr(e, "FontWeight").lower() == "bold" and (_attr(e, "Text") or (e.text or "").strip()) for e, t in controls)
        check("Incluye un TextBlock de título en negrita", bold_tb, 'Añade un <TextBlock FontWeight="Bold" Text="..."/>.')
        txt_u = _find_by_name(root, "TxtUsuario")
        check('TextBox llamado x:Name="TxtUsuario"', txt_u is not None and _local_tag(txt_u.tag) == "TextBox", 'Define <TextBox x:Name="TxtUsuario"/>.')
        btn = _find_by_name(root, "BtnEntrar")
        check('Button x:Name="BtnEntrar" con Content="Entrar"', btn is not None and _local_tag(btn.tag) == "Button" and (_attr(btn, "Content") or (btn.text or "").strip()) == "Entrar", 'Define <Button x:Name="BtnEntrar" Content="Entrar"/>.')

    elif lesson_id == "wpf-02-grid":
        g = next((e for e, t in controls if t == "Grid"), None)
        rows = [e for e in g.iter() if _local_tag(e.tag) == "RowDefinition"] if g is not None else []
        cols = [e for e in g.iter() if _local_tag(e.tag) == "ColumnDefinition"] if g is not None else []
        check("Grid con 3 filas y 2 columnas", g is not None and len(rows) == 3 and len(cols) == 2, f"Filas={len(rows)}, Columnas={len(cols)}")
        if len(cols) == 2:
            c0 = _attr(cols[0], "Width", "").lower()
            c1 = _attr(cols[1], "Width", "")
            check("Columna 0 es Auto y Columna 1 es proporcional (*)", c0 == "auto" and "*" in c1, f"Col0={c0}, Col1={c1}")
        tn = _find_by_name(root, "TxtNombre")
        te = _find_by_name(root, "TxtEmail")
        bg = _find_by_name(root, "BtnGuardar")
        check('TxtNombre en fila 0, columna 1', tn is not None and _attr(tn, "Grid.Row", "0") == "0" and _attr(tn, "Grid.Column") == "1", 'Coloca TxtNombre en Grid.Row="0" Grid.Column="1".')
        check('TxtEmail en fila 1, columna 1', te is not None and _attr(te, "Grid.Row") == "1" and _attr(te, "Grid.Column") == "1", 'Coloca TxtEmail en Grid.Row="1" Grid.Column="1".')
        check('BtnGuardar en fila 2 ocupando 2 columnas (ColumnSpan="2")', bg is not None and _attr(bg, "Grid.Row") == "2" and _attr(bg, "Grid.ColumnSpan") == "2", 'Coloca BtnGuardar en Grid.Row="2" Grid.ColumnSpan="2".')

    elif lesson_id == "wpf-03-dock-wrap":
        dock = next((e for e, t in controls if t == "DockPanel"), None)
        check("Contiene un DockPanel con LastChildFill='True' y Height >= 200", dock is not None and _attr(dock, "LastChildFill", "True").lower() == "true" and _parse_num(_attr(dock, "Height")) >= 200, 'Usa <DockPanel Height="220" LastChildFill="True">.')
        cab = _find_by_name(root, "Cabecera")
        pie = _find_by_name(root, "Pie")
        menu = _find_by_name(root, "MenuLateral")
        check("Cabecera acoplada en Top", cab is not None and _attr(cab, "DockPanel.Dock").lower() == "top", 'Define x:Name="Cabecera" DockPanel.Dock="Top".')
        check("Pie acoplado en Bottom", pie is not None and _attr(pie, "DockPanel.Dock").lower() == "bottom", 'Define x:Name="Pie" DockPanel.Dock="Bottom".')
        check("MenuLateral acoplado en Left", menu is not None and _attr(menu, "DockPanel.Dock").lower() == "left", 'Define x:Name="MenuLateral" DockPanel.Dock="Left".')
        wp = next((e for e, t in controls if t == "WrapPanel"), None)
        wp_children = [c for c in list(wp) if "." not in _local_tag(c.tag)] if wp is not None else []
        check("Incluye un WrapPanel con al menos 3 controles dentro", wp is not None and len(wp_children) >= 3, f"Controles en WrapPanel: {len(wp_children)}")

    elif lesson_id == "wpf-04-recursos":
        check("Recurso SolidColorBrush 'ColorPrimario' definido", "ColorPrimario" in brushes, 'Falta <SolidColorBrush x:Key="ColorPrimario" Color="..."/>.')
        check("Recurso SolidColorBrush 'ColorSuperficie' definido", "ColorSuperficie" in brushes, 'Falta <SolidColorBrush x:Key="ColorSuperficie" Color="..."/>.')
        tarj = _find_by_name(root, "Tarjeta")
        btn = _find_by_name(root, "BtnAccion")
        tit = _find_by_name(root, "TxtTitulo")
        check("Tarjeta usa ColorSuperficie en Background", tarj is not None and "ColorSuperficie" in _attr(tarj, "Background"), 'Usa Background="{StaticResource ColorSuperficie}" en Tarjeta.')
        check("BtnAccion usa ColorPrimario en Background", btn is not None and "ColorPrimario" in _attr(btn, "Background"), 'Usa Background="{StaticResource ColorPrimario}" en BtnAccion.')
        check("TxtTitulo usa ColorPrimario en Foreground", tit is not None and "ColorPrimario" in _attr(tit, "Foreground"), 'Usa Foreground="{StaticResource ColorPrimario}" en TxtTitulo.')

    elif lesson_id == "wpf-05-estilos":
        sb = styles.get("BotonBase")
        sp = styles.get("BotonPeligro")
        sb_setters = [s for s in sb.iter() if _local_tag(s.tag) == "Setter"] if sb is not None else []
        check("Style 'BotonBase' para Button con >= 2 Setters", sb is not None and "Button" in _attr(sb, "TargetType") and len(sb_setters) >= 2, 'Define <Style x:Key="BotonBase" TargetType="Button"> con al menos 2 Setter.')
        sp_bg = any(_attr(s, "Property") == "Background" and "#DC2626" in _attr(s, "Value").upper() for s in (sp.iter() if sp is not None else []))
        check("Style 'BotonPeligro' hereda de BotonBase con BasedOn y Background #DC2626", sp is not None and "BotonBase" in _attr(sp, "BasedOn") and sp_bg, 'Añade BasedOn="{StaticResource BotonBase}" y Background="#DC2626".')
        bg = _find_by_name(root, "BtnGuardar")
        be = _find_by_name(root, "BtnEliminar")
        check("BtnGuardar usa BotonBase y BtnEliminar usa BotonPeligro", bg is not None and "BotonBase" in _attr(bg, "Style") and be is not None and "BotonPeligro" in _attr(be, "Style"), 'Aplica Style="{StaticResource BotonBase}" y "{StaticResource BotonPeligro}".')

    elif lesson_id == "wpf-06-datatemplate":
        lb = _find_by_name(root, "ListaProductos")
        src = _attr(lb, "ItemsSource") if lb is not None else ""
        check("ListBox enlazado con ItemsSource='{Binding Productos}'", lb is not None and "Binding" in src and "Productos" in src, 'Añade ItemsSource="{Binding Productos}" a ListaProductos.')
        dt = next((e for e in (lb.iter() if lb is not None else []) if _local_tag(e.tag) == "DataTemplate"), None)
        check("Define un ItemTemplate (DataTemplate)", dt is not None, "Falta <ListBox.ItemTemplate><DataTemplate>...")
        dt_xml = ET.tostring(dt, encoding="unicode") if dt is not None else ""
        check("El DataTemplate enlaza Nombre, Categoria y Precio", all(p in dt_xml for p in ("Nombre", "Categoria", "Precio")), "Enlaza {Binding Nombre}, {Binding Categoria} y {Binding Precio} dentro del DataTemplate.")

    elif lesson_id == "wpf-07-binding-xaml":
        txt = _find_by_name(root, "TxtNombre")
        bt = _attr(txt, "Text") if txt is not None else ""
        check("TxtNombre enlazado a Nombre (TwoWay + PropertyChanged)", "Binding" in bt and "Nombre" in bt and "TwoWay" in bt and "PropertyChanged" in bt, 'Usa Text="{Binding Nombre, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}".')
        lbl = _find_by_name(root, "LblPrecio")
        bl = _attr(lbl, "Text") if lbl is not None else ""
        check("LblPrecio enlazado a Precio con StringFormat 'EUR'", "Binding" in bl and "Precio" in bl and "StringFormat" in bl and "EUR" in bl, 'Usa StringFormat con EUR en LblPrecio.')
        chk = _find_by_name(root, "ChkDisponible")
        bc = _attr(chk, "IsChecked") if chk is not None else ""
        check("ChkDisponible enlazado a Disponible con Mode=TwoWay", "Binding" in bc and "Disponible" in bc and "TwoWay" in bc, 'Usa IsChecked="{Binding Disponible, Mode=TwoWay}".')

    elif lesson_id == "wpf-08-elementname":
        sl = _find_by_name(root, "SliderTamano")
        tm = _find_by_name(root, "TxtMuestra")
        chk = _find_by_name(root, "ChkAceptar")
        btn = _find_by_name(root, "BtnContinuar")
        val = _parse_num(_attr(sl, "Value")) if sl is not None else 0
        check("SliderTamano con Value inicial de 26", sl is not None and 25.9 <= val <= 26.1, f'Value actual: {val} (esperado 26).')
        bfs = _attr(tm, "FontSize") if tm is not None else ""
        check("TxtMuestra.FontSize enlazado a SliderTamano.Value", "ElementName=SliderTamano" in bfs.replace(" ", "") and "Value" in bfs, 'Usa FontSize="{Binding ElementName=SliderTamano, Path=Value}".')
        ben = _attr(btn, "IsEnabled") if btn is not None else ""
        check("BtnContinuar.IsEnabled enlazado a ChkAceptar.IsChecked", chk is not None and "ElementName=ChkAceptar" in ben.replace(" ", "") and "IsChecked" in ben, 'Usa IsEnabled="{Binding ElementName=ChkAceptar, Path=IsChecked}".')

    elif lesson_id == "wpf-08b-trampas-stringformat-culture":
        tn = _find_by_name(root, "TxtNombre")
        bn = _attr(tn, "Text") if tn is not None else ""
        check("TxtNombre enlazado a Nombre con UpdateSourceTrigger=PropertyChanged", "Binding" in bn and "Nombre" in bn and "PropertyChanged" in bn, 'Añade Text="{Binding Nombre, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}".')
        tc = _find_by_name(root, "TxtContador")
        bc = _attr(tc, "Text") if tc is not None else ""
        check("TxtContador usa Path multinivel ElementName=TxtNombre, Path=Text.Length", "ElementName=TxtNombre" in bc.replace(" ", "") and "Text.Length" in bc, 'Enlaza TxtContador a {Binding ElementName=TxtNombre, Path=Text.Length}.')
        tq = _find_by_name(root, "TxtCuota")
        bq = _attr(tq, "Text") if tq is not None else ""
        check("TxtCuota enlazado a Cuota con ConverterCulture=es-ES y sin PropertyChanged", "Binding" in bq and "Cuota" in bq and "ConverterCulture=es-ES" in bq.replace(" ", "") and "PropertyChanged" not in bq, 'Usa Text="{Binding Cuota, Mode=TwoWay, ConverterCulture=es-ES}" dejando LostFocus para los decimales.')
        lq = _find_by_name(root, "LblCuota")
        blq = _attr(lq, "Text") if lq is not None else ""
        check("LblCuota usa StringFormat con {}, N2, € y ConverterCulture=es-ES", "Cuota" in blq and "StringFormat" in blq and "{}" in blq and "N2" in blq and "€" in blq and "ConverterCulture=es-ES" in blq.replace(" ", ""), "Usa StringFormat='{}{0:N2} € al mes' y ConverterCulture=es-ES en LblCuota.")

    elif lesson_id == "wpf-06b-maestro-detalle-combobox":
        lst = _find_by_name(root, "LstJuegos")
        b_src = _attr(lst, "ItemsSource") if lst is not None else ""
        check("LstJuegos enlazado a {Binding Juegos} con DisplayMemberPath='Nombre'", lst is not None and "Juegos" in b_src and _attr(lst, "DisplayMemberPath") == "Nombre", 'Añade ItemsSource="{Binding Juegos}" DisplayMemberPath="Nombre" en LstJuegos.')
        ficha = _find_by_name(root, "PanelFicha")
        b_dc = _attr(ficha, "DataContext") if ficha is not None else ""
        check("PanelFicha enlaza su DataContext a LstJuegos.SelectedItem", "ElementName=LstJuegos" in b_dc.replace(" ", "") and "SelectedItem" in b_dc, 'Añade DataContext="{Binding ElementName=LstJuegos, Path=SelectedItem}" en PanelFicha.')
        txt = _find_by_name(root, "TxtNombreJuego")
        b_txt = _attr(txt, "Text") if txt is not None else ""
        check("TxtNombreJuego enlazado a Nombre con UpdateSourceTrigger=PropertyChanged", "Nombre" in b_txt and "PropertyChanged" in b_txt, 'Enlaza TxtNombreJuego a Nombre con UpdateSourceTrigger=PropertyChanged.')
        cmb = _find_by_name(root, "CmbCategoria")
        c_src = _attr(cmb, "ItemsSource") if cmb is not None else ""
        c_sel = _attr(cmb, "SelectedItem") if cmb is not None else ""
        check("CmbCategoria enlaza ItemsSource a Categorias y SelectedItem a Categoria", "Categorias" in c_src and "Categoria" in c_sel, 'Enlaza ItemsSource a DataContext.Categorias y SelectedItem="{Binding Categoria}".')

    elif lesson_id == "wpf-06c-itemscontrol-tarjetas":
        sv = root if _local_tag(root.tag) == "ScrollViewer" else next((e for e, t in controls if t == "ScrollViewer"), None)
        check("Envuelto en ScrollViewer con VerticalScrollBarVisibility=Auto y sin scroll horizontal Auto", sv is not None and _attr(sv, "VerticalScrollBarVisibility").lower() == "auto" and _attr(sv, "HorizontalScrollBarVisibility").lower() != "auto", 'Usa <ScrollViewer VerticalScrollBarVisibility="Auto">.')
        ic = _find_by_name(root, "IcJuegos")
        ic_src = _attr(ic, "ItemsSource") if ic is not None else ""
        check("ItemsControl IcJuegos enlazado a {Binding Juegos}", ic is not None and "Juegos" in ic_src, 'Añade ItemsSource="{Binding Juegos}" a IcJuegos.')
        has_wp = any(_local_tag(e.tag) == "WrapPanel" for e in (ic.iter() if ic is not None else []))
        has_ipt = any(_local_tag(e.tag) == "ItemsPanelTemplate" for e in (ic.iter() if ic is not None else []))
        check("Define ItemsPanel con WrapPanel (ItemsPanelTemplate)", has_wp and has_ipt, "Añade <ItemsControl.ItemsPanel><ItemsPanelTemplate><WrapPanel/></ItemsPanelTemplate></ItemsControl.ItemsPanel>.")
        dt = next((e for e in (ic.iter() if ic is not None else []) if _local_tag(e.tag) == "DataTemplate"), None)
        dt_xml = ET.tostring(dt, encoding="unicode") if dt is not None else ""
        check("Define ItemTemplate (DataTemplate) con Nombre, Categoria y Button", dt is not None and "Nombre" in dt_xml and "Categoria" in dt_xml and "Button" in dt_xml, "Añade DataTemplate mostrando Nombre, Categoria y un Button.")

    elif lesson_id == "wpf-13-datagrid":
        dg = _find_by_name(root, "GridLibros")
        src = _attr(dg, "ItemsSource") if dg is not None else ""
        check("GridLibros enlazado a {Binding Libros}, AutoGenerateColumns=False e IsReadOnly=True", dg is not None and "Libros" in src and _attr(dg, "AutoGenerateColumns").lower() == "false" and _attr(dg, "IsReadOnly").lower() == "true", 'Revisa ItemsSource, AutoGenerateColumns="False" e IsReadOnly="True".')
        tcols = [c for c in (dg.iter() if dg is not None else []) if _local_tag(c.tag) == "DataGridTextColumn"]
        ccols = [c for c in (dg.iter() if dg is not None else []) if _local_tag(c.tag) == "DataGridCheckBoxColumn"]
        check("Define exactamente 4 columnas (3 texto + 1 checkbox)", len(tcols) == 3 and len(ccols) == 1, f"Texto={len(tcols)}, CheckBox={len(ccols)}")
        all_b = " ".join(_attr(c, "Binding") for c in tcols + ccols)
        check("Enlaza Titulo, Autor, Precio (con EUR) y Disponible", all(k in all_b for k in ("Titulo", "Autor", "Precio", "EUR", "Disponible")), "Comprueba los Binding de las 4 columnas (incluyendo StringFormat EUR en Precio).")

    else:
        check("XAML válido y renderizado", True, "")

    return tests


def _ensure_linux_mvvm_project():
    LINUX_RUNNER_DIR.mkdir(parents=True, exist_ok=True)
    if not LINUX_CSPROJ_PATH.exists() or LINUX_CSPROJ_PATH.read_text(encoding="utf-8") != LINUX_CSPROJ_CONTENT:
        LINUX_CSPROJ_PATH.write_text(LINUX_CSPROJ_CONTENT, encoding="utf-8")
    shim_path = LINUX_RUNNER_DIR / "WpfLinuxShim.cs"
    if not shim_path.exists() or shim_path.read_text(encoding="utf-8") != WPF_LINUX_SHIM_CS:
        shim_path.write_text(WPF_LINUX_SHIM_CS, encoding="utf-8")


def _execute_mvvm_csharp_linux(
    code: str,
    mode: str,
    sandbox_files: dict | None,
    sandbox_sqlite: dict | None,
    tests_code: str,
) -> dict:
    with tempfile.TemporaryDirectory(prefix="taller_wpf_mvvm_") as tmpdir:
        tmp = Path(tmpdir)
        for fname, content in (sandbox_files or {}).items():
            p = tmp / fname
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8")
        initial_db = seed_sqlite_files(tmp, sandbox_sqlite or {})
        initial_all = {**(sandbox_files or {}), **initial_db}
        initial_statuses = {k: "unchanged" for k in initial_all}

        harness = (
            "using System;\n"
            "using System.Collections.Generic;\n"
            "using System.Collections.ObjectModel;\n"
            "using System.ComponentModel;\n"
            "using System.Globalization;\n"
            "using System.IO;\n"
            "using System.Linq;\n"
            "using System.Runtime.CompilerServices;\n"
            "using System.Text.Json;\n"
            "using System.Windows;\n"
            "using System.Windows.Controls;\n"
            "using System.Windows.Data;\n"
            "using System.Windows.Input;\n"
            "using System.Windows.Media;\n"
            "using Microsoft.Data.Sqlite;\n"
            "public static class _CourseHarness {\n"
            "    public static int Main(string[] args) {\n"
            "        var tests = new List<Dictionary<string, object>>();\n"
            "        Action<string, bool, string> check = (name, ok, detail) =>\n"
            "            tests.Add(new Dictionary<string, object> { [\"name\"] = name, [\"passed\"] = ok, [\"detail\"] = ok ? \"\" : (detail ?? \"\") });\n"
            "        try {\n"
            f"            {tests_code if mode == 'grade' else 'Console.WriteLine(\"ViewModel/MVVM compilado correctamente en .NET 10 (Linux).\");'}\n"
            "            File.WriteAllText(args[0], JsonSerializer.Serialize(new Dictionary<string, object> { [\"tests\"] = tests, [\"error\"] = null }));\n"
            "            return 0;\n"
            "        } catch (Exception ex) {\n"
            "            File.WriteAllText(args[0], JsonSerializer.Serialize(new Dictionary<string, object> { [\"tests\"] = tests, [\"error\"] = new Dictionary<string, object> { [\"type\"] = ex.GetType().Name, [\"message\"] = ex.Message, [\"line\"] = null, [\"hint\"] = \"Revisa los valores nulos, tipos y propiedades del ViewModel.\" } }));\n"
            "            return 0;\n"
            "        }\n"
            "    }\n"
            "}\n"
        )

        # Limpiar usings duplicados de WPF desktop que ya existen en el shim
        user_src = (
            "using System;\n"
            "using System.Collections.Generic;\n"
            "using System.Collections.ObjectModel;\n"
            "using System.ComponentModel;\n"
            "using System.Globalization;\n"
            "using System.IO;\n"
            "using System.Linq;\n"
            "using System.Runtime.CompilerServices;\n"
            "using System.Windows;\n"
            "using System.Windows.Controls;\n"
            "using System.Windows.Data;\n"
            "using System.Windows.Input;\n"
            "using System.Windows.Media;\n"
            "using Microsoft.Data.Sqlite;\n"
            "#line 1 \"UserCode.cs\"\n"
            + code
            + "\n"
        )

        t0 = time.perf_counter()
        result_json = tmp / "_result.json"

        with LINUX_LOCK:
            _ensure_linux_mvvm_project()
            LINUX_CACHE_DIR.mkdir(parents=True, exist_ok=True)
            build_key = hashlib.sha256((user_src + "\n---\n" + harness + "\n---\n" + WPF_LINUX_SHIM_CS).encode("utf-8")).hexdigest()[:24]
            cached_dll = LINUX_CACHE_DIR / f"{build_key}.dll"
            dll_path = LINUX_RUNNER_DIR / "bin" / "Debug" / "net10.0" / "WpfLinuxRunner.dll"
            rt_cfg = LINUX_RUNNER_DIR / "bin" / "Debug" / "net10.0" / "WpfLinuxRunner.runtimeconfig.json"

            if cached_dll.is_file() and rt_cfg.is_file():
                shutil.copy2(cached_dll, dll_path)
            else:
                (LINUX_RUNNER_DIR / "UserCode.cs").write_text(user_src, encoding="utf-8")
                (LINUX_RUNNER_DIR / "Program.cs").write_text(harness, encoding="utf-8")
                build_proc = subprocess.run(
                    ["dotnet", "build", str(LINUX_CSPROJ_PATH), "--nologo", "-v", "q"],
                    cwd=str(LINUX_RUNNER_DIR),
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=60,
                )
                if build_proc.returncode != 0:
                    err = parse_compiler_error((build_proc.stdout or "") + "\n" + (build_proc.stderr or ""))
                    return {
                        "stdout": "",
                        "stderr": "",
                        "duration_ms": round((time.perf_counter() - t0) * 1000, 1),
                        "variables": [],
                        "error": err,
                        "files": initial_all,
                        "file_statuses": initial_statuses,
                        "tests": [],
                        "all_passed": False,
                    }
                if dll_path.is_file():
                    shutil.copy2(dll_path, cached_dll)
                    cached_files = sorted(LINUX_CACHE_DIR.glob("*.dll"), key=lambda p: p.stat().st_mtime)
                    for old in cached_files[:-MAX_DLL_CACHE]:
                        old.unlink(missing_ok=True)

            run_proc = subprocess.run(
                ["dotnet", str(dll_path), str(result_json)],
                cwd=str(tmp),
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=12,
            )

        dur = round((time.perf_counter() - t0) * 1000, 1)
        tests = []
        error = None
        if result_json.is_file():
            payload = json.loads(result_json.read_text(encoding="utf-8"))
            tests = payload.get("tests") or []
            error = payload.get("error")
        final_files, final_statuses = snapshot_sandbox(tmp, sandbox_files or {}, initial_db)
        final_files.pop("_result.json", None)
        final_statuses.pop("_result.json", None)
        return {
            "stdout": (run_proc.stdout or "")[:12000],
            "stderr": (run_proc.stderr or "")[:4000],
            "duration_ms": dur,
            "variables": [],
            "error": error,
            "files": final_files,
            "file_statuses": final_statuses,
            "tests": tests,
            "all_passed": (mode == "grade" and error is None and len(tests) > 0 and all(t["passed"] for t in tests)),
        }


def execute_wpf_linux(
    kind: str,
    code: str,
    mode: str,
    lesson_id: str = "",
    sandbox_files: dict | None = None,
    sandbox_sqlite: dict | None = None,
    tests_code: str = "",
) -> dict:
    if kind == "csharp":
        return _execute_mvvm_csharp_linux(code, mode, sandbox_files, sandbox_sqlite, tests_code)

    t0 = time.perf_counter()
    root, err = _parse_xaml(code)
    if err or root is None:
        return {
            "stdout": "",
            "stderr": "",
            "duration_ms": round((time.perf_counter() - t0) * 1000, 1),
            "variables": [],
            "error": err,
            "files": {},
            "file_statuses": {},
            "tests": [],
            "all_passed": False,
        }

    tree_vars = _build_xaml_tree_vars(root)
    svg_uri = _render_xaml_svg(root, f"Vista previa WPF · {lesson_id or 'Laboratorio XAML'}")
    tests = _grade_xaml_lesson(lesson_id, root, code) if mode == "grade" else []
    dur = round((time.perf_counter() - t0) * 1000, 1)
    return {
        "stdout": f"XAML parseado correctamente ({len(tree_vars)} elementos en el árbol visual).\nVista previa SVG generada en Linux.",
        "stderr": "",
        "duration_ms": dur,
        "variables": tree_vars,
        "preview_image": svg_uri,
        "error": None,
        "files": {},
        "file_statuses": {},
        "tests": tests,
        "all_passed": (mode == "grade" and len(tests) > 0 and all(t["passed"] for t in tests)),
    }
