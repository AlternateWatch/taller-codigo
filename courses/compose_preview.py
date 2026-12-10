"""Renderizador visual SVG de móvil Android (Material 3) para Jetpack Compose.

Convierte el árbol `_compose_tree.json` generado por `compose_shim.py` en una
imagen `data:image/svg+xml;base64,...` lista para la pestaña «Vista previa».
"""

from __future__ import annotations

import base64
import html
import re


_COLOR_MAP = {
    "white": "#FFFFFF",
    "black": "#0F172A",
    "gray": "#94A3B8",
    "lightgray": "#F1F5F9",
    "darkgray": "#334155",
    "red": "#EF4444",
    "blue": "#2563EB",
    "green": "#10B981",
    "yellow": "#F59E0B",
    "cyan": "#06B6D4",
    "magenta": "#D946EF",
    "purple": "#7C3AED",
    "transparent": "none",
}


def _esc(text: object) -> str:
    return html.escape(str(text if text is not None else ""), quote=True)


def _parse_color(raw: str | None, default: str = "#0F172A") -> str:
    if not raw:
        return default
    s = str(raw).strip()
    if s.startswith("#") and len(s) in (4, 7, 9):
        return s[:7]
    low = s.lower().replace("color.", "").strip()
    return _COLOR_MAP.get(low, default)


def _extract_dp(modifiers: list[str], prefix: str, default: float = 0.0) -> float:
    for m in modifiers or []:
        if m.startswith(prefix):
            nums = re.findall(r"(\d+(?:\.\d+)?)", m)
            if nums:
                return float(nums[0])
    return default


def _extract_bg(modifiers: list[str]) -> str | None:
    for m in modifiers or []:
        if m.startswith("background(") and m.endswith(")"):
            inner = m[len("background(") : -1].strip()
            return _parse_color(inner, "#FFFFFF")
    return None


def _has_padding_values(modifiers: list[str]) -> bool:
    return any("PaddingValues" in m for m in (modifiers or []))


def _icon_svg(icon_name: str, x: float, y: float, size: float = 20, color: str = "#6750A4") -> str:
    low = (icon_name or "").lower()
    if "favorite" in low or "heart" in low:
        return (
            f'<g transform="translate({x},{y}) scale({size/24:.3f})">'
            f'<path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 '
            f'2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 '
            f'16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z" '
            f'fill="#E11D48"/></g>'
        )
    if "add" in low or "plus" in low:
        return (
            f'<g transform="translate({x},{y}) scale({size/24:.3f})">'
            f'<path d="M19 13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z" fill="{color}"/></g>'
        )
    if "person" in low or "account" in low:
        return (
            f'<g transform="translate({x},{y}) scale({size/24:.3f})">'
            f'<circle cx="12" cy="8" r="4" fill="{color}"/>'
            f'<path d="M4 20c0-4 3.6-6 8-6s8 2 8 6" fill="{color}"/></g>'
        )
    if "check" in low or "done" in low:
        return (
            f'<g transform="translate({x},{y}) scale({size/24:.3f})">'
            f'<path d="M9 16.2L4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4L9 16.2z" fill="#10B981"/></g>'
        )
    if "star" in low:
        return (
            f'<g transform="translate({x},{y}) scale({size/24:.3f})">'
            f'<path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77 '
            f'l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z" fill="#F59E0B"/></g>'
        )
    return (
        f'<g transform="translate({x},{y})">'
        f'<circle cx="{size/2:.1f}" cy="{size/2:.1f}" r="{size/2 - 1:.1f}" fill="{color}" opacity="0.16"/>'
        f'<circle cx="{size/2:.1f}" cy="{size/2:.1f}" r="{size/4:.1f}" fill="{color}"/></g>'
    )


def _node_text(node: dict) -> str:
    if node.get("tag") == "Text":
        return str(node.get("props", {}).get("text", ""))
    parts = [_node_text(c) for c in node.get("children") or []]
    return " ".join(p for p in parts if p).strip()


def _render_node(node: dict, x: float, y: float, w: float, in_lazy_row: bool = False) -> tuple[str, float]:
    """Dibuja un nodo Compose y devuelve (svg_fragment, altura_consumida)."""
    tag = node.get("tag", "")
    props = node.get("props") or {}
    mods = node.get("modifiers") or []
    children = node.get("children") or []

    # Contenedores transparentes (Root, NavDisplay, NavEntry, LazyItem)
    if tag in ("Root", "NavDisplay", "NavEntry", "LazyItem"):
        parts = []
        cy = y
        for ch in children:
            frag, h = _render_node(ch, x, cy, w, in_lazy_row=in_lazy_row)
            parts.append(frag)
            cy += h
        return "\n".join(parts), max(0.0, cy - y)

    # Scaffold: TopAppBar + contenido + FAB
    if tag == "Scaffold":
        top_bars = [c for c in children if c.get("tag") == "TopAppBar"]
        fabs = [c for c in children if c.get("tag") == "FloatingActionButton"]
        body_nodes = [c for c in children if c.get("tag") not in ("TopAppBar", "FloatingActionButton")]
        parts = []
        cy = y
        for tb in top_bars:
            title = _node_text(tb) or "App"
            parts.append(
                f'<rect x="{x:.1f}" y="{cy:.1f}" width="{w:.1f}" height="48" fill="#6750A4"/>'
                f'<text x="{x + 16:.1f}" y="{cy + 30:.1f}" font-family="IBM Plex Sans, Segoe UI, sans-serif" '
                f'font-size="16" font-weight="600" fill="#FFFFFF">{_esc(title)}</text>'
            )
            cy += 48
        cy += 8
        for bn in body_nodes:
            frag, h = _render_node(bn, x + 10, cy, w - 20)
            parts.append(frag)
            cy += h + 6
        if fabs:
            fx = x + w - 62
            fy = max(cy + 10, y + 470)
            if fy > y + 482:
                fy = y + 482
            parts.append(
                f'<rect x="{fx:.1f}" y="{fy:.1f}" width="46" height="46" rx="14" fill="#6750A4" filter="url(#fabShadow)"/>'
                + _icon_svg("Add", fx + 12, fy + 12, size=22, color="#FFFFFF")
            )
        return "\n".join(parts), max(530.0, cy - y)

    # Column / LazyColumn
    if tag in ("Column", "LazyColumn"):
        bg = _extract_bg(mods)
        pad = _extract_dp(mods, "padding(", 10.0 if bg else 4.0)
        if _has_padding_values(mods):
            pad = max(pad, 10.0)
        pad = min(pad, 20.0)
        gap = 8.0
        inner_x = x + pad
        inner_w = max(40.0, w - 2 * pad)
        cy = y + pad
        inner_parts = []
        for idx, ch in enumerate(children):
            frag, h = _render_node(ch, inner_x, cy, inner_w)
            inner_parts.append(frag)
            cy += h + (gap if idx < len(children) - 1 else 0.0)
        total_h = max(24.0, (cy - y) + pad)
        bg_svg = ""
        if bg and bg != "none":
            stroke = "#E2E8F0" if bg.upper() == "#FFFFFF" else "none"
            bg_svg = (
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{total_h:.1f}" '
                f'rx="14" fill="{bg}" stroke="{stroke}" stroke-width="1" filter="url(#cardShadow)"/>'
            )
        return bg_svg + "\n" + "\n".join(inner_parts), total_h

    # Row / LazyRow
    if tag in ("Row", "LazyRow"):
        bg = _extract_bg(mods)
        pad = _extract_dp(mods, "padding(", 6.0 if bg else 0.0)
        is_lazy = tag == "LazyRow"
        cx = x + pad
        cy = y + pad
        max_h = 28.0
        inner_parts = []
        n = max(1, len(children))
        space_between = "SpaceBetween" in str(props.get("horizontalArrangement", ""))
        if space_between and n == 2:
            f0, h0 = _render_node(children[0], cx, cy, w * 0.68, in_lazy_row=is_lazy)
            f1, h1 = _render_node(children[1], x + w - pad - 56, cy, 56, in_lazy_row=is_lazy)
            inner_parts.extend([f0, f1])
            max_h = max(h0, h1, 24.0)
        else:
            for ch in children:
                ctag = ch.get("tag", "")
                if ctag == "LazyItem" and ch.get("children"):
                    ch = ch["children"][0]
                    ctag = ch.get("tag", "")
                if is_lazy and ctag == "Text":
                    txt = str(ch.get("props", {}).get("text", ""))
                    chip_w = min(w - 8, max(54.0, len(txt) * 7.2 + 22))
                    if cx + chip_w > x + w - pad:
                        break
                    inner_parts.append(
                        f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{chip_w:.1f}" height="28" rx="14" '
                        f'fill="#EDE9FE" stroke="#C4B5FD" stroke-width="1"/>'
                        f'<text x="{cx + chip_w/2:.1f}" y="{cy + 18:.1f}" text-anchor="middle" '
                        f'font-family="IBM Plex Sans, Segoe UI, sans-serif" font-size="12" font-weight="600" '
                        f'fill="#4C1D95">{_esc(txt)}</text>'
                    )
                    cx += chip_w + 8
                    max_h = max(max_h, 28.0)
                elif ctag in ("RadioButton", "Checkbox", "Switch", "Icon"):
                    f, h = _render_node(ch, cx, cy, 34)
                    inner_parts.append(f)
                    cx += 36
                    max_h = max(max_h, h)
                else:
                    slot_w = max(50.0, (w - 2 * pad - (n - 1) * 8) / n)
                    f, h = _render_node(ch, cx, cy, slot_w)
                    inner_parts.append(f)
                    cx += slot_w + 8
                    max_h = max(max_h, h)
        total_h = max_h + 2 * pad
        bg_svg = ""
        if bg and bg != "none":
            bg_svg = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{total_h:.1f}" rx="10" fill="{bg}"/>'
        return bg_svg + "\n" + "\n".join(inner_parts), total_h

    # Box (badge si tiene un texto corto)
    if tag == "Box":
        txt = _node_text(node)
        if len(children) == 1 and children[0].get("tag") == "Text" and len(txt) <= 6:
            bw = max(28.0, len(txt) * 9 + 14)
            bx = x + max(0.0, (w - bw) / 2)
            return (
                f'<rect x="{bx:.1f}" y="{y:.1f}" width="{bw:.1f}" height="24" rx="12" fill="#E11D48"/>'
                f'<text x="{bx + bw/2:.1f}" y="{y + 16:.1f}" text-anchor="middle" '
                f'font-family="IBM Plex Sans, Segoe UI, sans-serif" font-size="12" font-weight="700" '
                f'fill="#FFFFFF">{_esc(txt)}</text>',
                24.0,
            )
        parts = []
        max_h = 24.0
        for ch in children:
            f, h = _render_node(ch, x, y, w)
            parts.append(f)
            max_h = max(max_h, h)
        return "\n".join(parts), max_h

    # Spacer
    if tag == "Spacer":
        sh = _extract_dp(mods, "height(", 10.0)
        return "", max(4.0, min(sh, 64.0))

    # Text
    if tag == "Text":
        txt = str(props.get("text", ""))
        fsize = float(props.get("fontSize") or 14)
        fsize = max(11.0, min(fsize, 22.0))
        color = _parse_color(props.get("color"), "#0F172A")
        weight = "700" if fsize >= 17 else "500"
        shown = txt if len(txt) <= 38 else txt[:36] + "…"
        return (
            f'<text x="{x:.1f}" y="{y + fsize + 2:.1f}" font-family="IBM Plex Sans, Segoe UI, sans-serif" '
            f'font-size="{fsize:.1f}" font-weight="{weight}" fill="{color}">{_esc(shown)}</text>',
            fsize + 8.0,
        )

    # Button
    if tag == "Button":
        enabled = props.get("enabled", True) is not False
        label = _node_text(node) or "Botón"
        bw = min(w, max(96.0, len(label) * 8.2 + 36))
        bg = "#6750A4" if enabled else "#E2E8F0"
        fg = "#FFFFFF" if enabled else "#94A3B8"
        return (
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="36" rx="18" fill="{bg}"/>'
            f'<text x="{x + bw/2:.1f}" y="{y + 22.5:.1f}" text-anchor="middle" '
            f'font-family="IBM Plex Sans, Segoe UI, sans-serif" font-size="13" font-weight="600" '
            f'fill="{fg}">{_esc(label)}</text>',
            38.0,
        )

    # CircularProgressIndicator
    if tag == "CircularProgressIndicator":
        cx = x + 18
        cy = y + 18
        return (
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="12" fill="none" stroke="#E2E8F0" stroke-width="3"/>'
            f'<path d="M{cx:.1f},{cy - 12:.1f} A12,12 0 0,1 {cx + 12:.1f},{cy:.1f}" '
            f'fill="none" stroke="#6750A4" stroke-width="3" stroke-linecap="round"/>',
            36.0,
        )

    # Icon
    if tag == "Icon":
        icon_name = str(props.get("icon", ""))
        return _icon_svg(icon_name, x, y + 2, size=22), 26.0

    # Image
    if tag == "Image":
        painter = str(props.get("painter", "imagen")).replace("res:", "")
        ih = 76.0
        if "android" in painter.lower():
            cx = x + w / 2
            cy = y + 34
            svg = (
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{ih:.1f}" rx="12" fill="#ECFDF5" stroke="#A7F3D0"/>'
                f'<path d="M{cx-20:.1f},{cy+8:.1f} A20,20 0 0,1 {cx+20:.1f},{cy+8:.1f} Z" fill="#3DDC84"/>'
                f'<line x1="{cx-10:.1f}" y1="{cy-9:.1f}" x2="{cx-15:.1f}" y2="{cy-17:.1f}" stroke="#3DDC84" stroke-width="2.5" stroke-linecap="round"/>'
                f'<line x1="{cx+10:.1f}" y1="{cy-9:.1f}" x2="{cx+15:.1f}" y2="{cy-17:.1f}" stroke="#3DDC84" stroke-width="2.5" stroke-linecap="round"/>'
                f'<circle cx="{cx-7:.1f}" cy="{cy-1:.1f}" r="2.2" fill="#FFFFFF"/>'
                f'<circle cx="{cx+7:.1f}" cy="{cy-1:.1f}" r="2.2" fill="#FFFFFF"/>'
                f'<text x="{cx:.1f}" y="{y + 64:.1f}" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#065F46">{_esc(painter)}</text>'
            )
            return svg, ih
        svg = (
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{ih:.1f}" rx="12" fill="#EFF6FF" stroke="#BFDBFE"/>'
            f'<text x="{x + w/2:.1f}" y="{y + 42:.1f}" text-anchor="middle" font-family="IBM Plex Sans, sans-serif" '
            f'font-size="12" font-weight="600" fill="#1D4ED8">IMG · {_esc(painter)}</text>'
        )
        return svg, ih

    # OutlinedTextField / TextField
    if tag in ("OutlinedTextField", "TextField"):
        val_txt = str(props.get("value", ""))
        is_err = bool(props.get("isError", False))
        lbl = ""
        sup = ""
        for ch in children:
            if ch.get("tag") == "Label":
                lbl = _node_text(ch)
            elif ch.get("tag") == "SupportingText":
                sup = _node_text(ch)
        border_col = "#DC2626" if is_err else "#6750A4"
        fill_col = "#FFFFFF" if tag == "OutlinedTextField" else "#F1F5F9"
        parts = [
            f'<rect x="{x:.1f}" y="{y + 6:.1f}" width="{w:.1f}" height="42" rx="8" fill="{fill_col}" stroke="{border_col}" stroke-width="1.6"/>'
        ]
        if lbl:
            lw = len(lbl) * 6.5 + 10
            parts.append(
                f'<rect x="{x + 10:.1f}" y="{y:.1f}" width="{lw:.1f}" height="12" fill="#F8FAFC"/>'
                f'<text x="{x + 14:.1f}" y="{y + 10:.1f}" font-family="IBM Plex Sans, sans-serif" font-size="10.5" font-weight="600" fill="{border_col}">{_esc(lbl)}</text>'
            )
        shown_v = val_txt or "Escribe aquí…"
        v_col = "#0F172A" if val_txt else "#94A3B8"
        parts.append(
            f'<text x="{x + 12:.1f}" y="{y + 32:.1f}" font-family="IBM Plex Sans, sans-serif" font-size="13" fill="{v_col}">{_esc(shown_v)}</text>'
        )
        total_h = 52.0
        if sup:
            s_col = "#DC2626" if is_err else "#64748B"
            parts.append(
                f'<text x="{x + 10:.1f}" y="{y + 63:.1f}" font-family="IBM Plex Sans, sans-serif" font-size="11" fill="{s_col}">{_esc(sup)}</text>'
            )
            total_h = 68.0
        return "\n".join(parts), total_h

    # Switch
    if tag == "Switch":
        checked = bool(props.get("checked", False))
        track = "#6750A4" if checked else "#CBD5E1"
        kx = x + (30 if checked else 14)
        return (
            f'<rect x="{x:.1f}" y="{y + 2:.1f}" width="44" height="24" rx="12" fill="{track}"/>'
            f'<circle cx="{kx:.1f}" cy="{y + 14:.1f}" r="9" fill="#FFFFFF"/>',
            28.0,
        )

    # Checkbox
    if tag == "Checkbox":
        checked = bool(props.get("checked", False))
        if checked:
            svg = (
                f'<rect x="{x + 2:.1f}" y="{y + 3:.1f}" width="20" height="20" rx="4" fill="#6750A4"/>'
                f'<path d="M{x+6:.1f},{y+13:.1f} l3.5,3.5 6.5,-7" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
            )
        else:
            svg = f'<rect x="{x + 2:.1f}" y="{y + 3:.1f}" width="20" height="20" rx="4" fill="#FFFFFF" stroke="#64748B" stroke-width="1.8"/>'
        return svg, 26.0

    # RadioButton
    if tag == "RadioButton":
        selected = bool(props.get("selected", False))
        stroke = "#6750A4" if selected else "#64748B"
        dot = f'<circle cx="{x + 12:.1f}" cy="{y + 13:.1f}" r="5" fill="#6750A4"/>' if selected else ""
        return (
            f'<circle cx="{x + 12:.1f}" cy="{y + 13:.1f}" r="9" fill="#FFFFFF" stroke="{stroke}" stroke-width="2"/>'
            + dot,
            26.0,
        )

    # Slider
    if tag == "Slider":
        val_f = float(props.get("value") or 0.0)
        lo, hi = 0.0, 100.0
        vr = str(props.get("valueRange", "0..100"))
        nums = re.findall(r"-?\d+(?:\.\d+)?", vr)
        if len(nums) >= 2:
            lo, hi = float(nums[0]), float(nums[1])
        pct = 0.0 if hi <= lo else max(0.0, min(1.0, (val_f - lo) / (hi - lo)))
        tw = max(60.0, w - 16)
        tx = x + 8
        ty = y + 14
        fill_w = tw * pct
        return (
            f'<rect x="{tx:.1f}" y="{ty - 2:.1f}" width="{tw:.1f}" height="4" rx="2" fill="#E2E8F0"/>'
            f'<rect x="{tx:.1f}" y="{ty - 2:.1f}" width="{fill_w:.1f}" height="4" rx="2" fill="#6750A4"/>'
            f'<circle cx="{tx + fill_w:.1f}" cy="{ty:.1f}" r="8" fill="#6750A4" stroke="#FFFFFF" stroke-width="2"/>',
            28.0,
        )

    # Fallback genérico para otros nodos
    parts = []
    cy = y
    for ch in children:
        f, h = _render_node(ch, x, cy, w)
        parts.append(f)
        cy += h + 4
    return "\n".join(parts), max(0.0, cy - y)


def render_compose_svg_data_uri(tree: dict) -> str | None:
    """Genera un SVG de móvil Android Material 3 en data URI base64 a partir del árbol JSON."""
    if not isinstance(tree, dict) or not tree.get("children"):
        return None

    phone_w, phone_h = 336, 628
    scr_x, scr_y, scr_w, scr_h = 14, 14, 308, 600
    status_h = 28
    nav_h = 24
    content_y = scr_y + status_h

    has_scaffold = any(c.get("tag") == "Scaffold" for c in tree.get("children") or [])
    if has_scaffold:
        body_svg, _ = _render_node(tree, scr_x, content_y, scr_w)
    else:
        body_svg, _ = _render_node(tree, scr_x + 12, content_y + 12, scr_w - 24)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{phone_w}" height="{phone_h}" viewBox="0 0 {phone_w} {phone_h}">
  <defs>
    <clipPath id="phoneScreen">
      <rect x="{scr_x}" y="{scr_y}" width="{scr_w}" height="{scr_h}" rx="24"/>
    </clipPath>
    <filter id="cardShadow" x="-10%" y="-10%" width="120%" height="130%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0F172A" flood-opacity="0.08"/>
    </filter>
    <filter id="fabShadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="#4C1D95" flood-opacity="0.32"/>
    </filter>
  </defs>

  <!-- Marco del teléfono Android -->
  <rect x="2" y="2" width="{phone_w - 4}" height="{phone_h - 4}" rx="34" fill="#0F172A" stroke="#334155" stroke-width="2"/>
  <rect x="{scr_x}" y="{scr_y}" width="{scr_w}" height="{scr_h}" rx="24" fill="#F8FAFC"/>

  <g clip-path="url(#phoneScreen)">
    <!-- Barra de estado Android -->
    <rect x="{scr_x}" y="{scr_y}" width="{scr_w}" height="{status_h}" fill="#4C1D95" opacity="{0.95 if has_scaffold else 0.08}"/>
    <text x="{scr_x + 18}" y="{scr_y + 18}" font-family="IBM Plex Sans, Segoe UI, sans-serif" font-size="11" font-weight="600" fill="{'#FFFFFF' if has_scaffold else '#334155'}">9:41</text>
    <circle cx="{phone_w / 2:.1f}" cy="{scr_y + 14}" r="5.5" fill="#0F172A"/>
    <rect x="{scr_x + scr_w - 36}" y="{scr_y + 10}" width="18" height="9" rx="2" fill="none" stroke="{'#FFFFFF' if has_scaffold else '#334155'}" stroke-width="1.3"/>
    <rect x="{scr_x + scr_w - 34}" y="{scr_y + 12}" width="12" height="5" rx="1" fill="{'#FFFFFF' if has_scaffold else '#334155'}"/>

    <!-- Contenido Jetpack Compose -->
    {body_svg}

    <!-- Barra gestual inferior Android -->
    <rect x="{scr_x}" y="{scr_y + scr_h - nav_h}" width="{scr_w}" height="{nav_h}" fill="#F8FAFC" opacity="0.92"/>
    <rect x="{phone_w / 2 - 46:.1f}" y="{scr_y + scr_h - 11}" width="92" height="4" rx="2" fill="#94A3B8"/>
  </g>
</svg>'''

    b64 = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f"data:image/svg+xml;base64,{b64}"
