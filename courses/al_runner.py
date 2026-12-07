"""Intérprete determinista local de AL (Dynamics 365 Business Central) + SQLite.

No requiere servidor Business Central ni `alc.exe`: analiza y ejecuta objetos AL
reales (`codeunit`, `table`, `tableextension`, `page`, `pageextension`, `enum`,
`report`, `query`), respalda `Record` sobre tablas SQLite reales (`bc_sandbox.db`),
ejecuta triggers (`OnRun`, `OnValidate`, `OnInsert`, `OnModify`, `OnDelete`),
dispara eventos `[IntegrationEvent]` / `[EventSubscriber]`, realiza llamadas HTTP
locales (`HttpClient` + `JsonObject`/`JsonArray`) y genera una vista previa SVG
estilo Business Central para `page` y `pageextension`.
"""

from __future__ import annotations

import base64
import copy
import datetime
import fnmatch
import html
import json
import math
import re
import sqlite3
import tempfile
import time
import urllib.error
import urllib.request
import uuid
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP, ROUND_CEILING, ROUND_FLOOR
from pathlib import Path
from typing import Any

from courses.csharp_runner import (
    render_sqlite_preview,
    render_sqlite_sql_preview,
    seed_sqlite_files,
    snapshot_sandbox,
)

# =============================================================================
# Errores amigables en español
# =============================================================================

class ALError(Exception):
    def __init__(self, err_type: str, message: str, line: int | None = None, hint: str = ""):
        super().__init__(message)
        self.err_type = err_type
        self.message = message
        self.line = line
        self.hint = hint or "Revisa la línea señalada y recuerda que en AL se asigna con `:=` y las cadenas usan comillas simples `'...'`."


class _ALExit(Exception):
    def __init__(self, has_value: bool = False, value: Any = None):
        self.has_value = has_value
        self.value = value


# =============================================================================
# Lexer AL (insensible a mayúsculas, comillas simples texto, dobles identificador)
# =============================================================================

@dataclass
class Token:
    kind: str   # IDENT, QIDENT, INT, DEC, STR, DATE, OP, PUNC, EOF
    value: Any
    line: int

    @property
    def low(self) -> str:
        return self.value.lower() if isinstance(self.value, str) else ""


TWO_CHAR_OPS = {":=", "<>", "<=", ">=", "..", "::", "+=", "-=", "*=", "/="}
SINGLE_OPS = set("+-*/=<>")
PUNCS = set("()[]{};:,.@")


def tokenize(source: str, line_offset: int = 0) -> list[Token]:
    tokens: list[Token] = []
    i = 0
    n = len(source)
    line = 1

    def uline() -> int:
        adj = line - line_offset
        return adj if adj >= 1 else line

    while i < n:
        ch = source[i]
        if ch in " \t\r":
            i += 1
            continue
        if ch == "\n":
            line += 1
            i += 1
            continue
        # Comentario de línea //
        if ch == "/" and i + 1 < n and source[i + 1] == "/":
            i += 2
            while i < n and source[i] != "\n":
                i += 1
            continue
        # Comentario de bloque /* ... */
        if ch == "/" and i + 1 < n and source[i + 1] == "*":
            start_ln = uline()
            i += 2
            closed = False
            while i + 1 < n:
                if source[i] == "\n":
                    line += 1
                if source[i] == "*" and source[i + 1] == "/":
                    i += 2
                    closed = True
                    break
                i += 1
            if not closed:
                raise ALError("SyntaxError", "Comentario de bloque `/*` sin cerrar.", start_ln, "Añade `*/` al final del comentario.")
            continue
        # Cadena literal '...' (escape '')
        if ch == "'":
            start_ln = uline()
            i += 1
            buf = []
            closed = False
            while i < n:
                c = source[i]
                if c == "'":
                    if i + 1 < n and source[i + 1] == "'":
                        buf.append("'")
                        i += 2
                    else:
                        i += 1
                        closed = True
                        break
                else:
                    if c == "\n":
                        line += 1
                    buf.append(c)
                    i += 1
            if not closed:
                raise ALError("SyntaxError", "Cadena de texto `'...'` sin cerrar.", start_ln, "Cierra la cadena con comilla simple `'`.")
            tokens.append(Token("STR", "".join(buf), start_ln))
            continue
        # Identificador entre comillas dobles "..."
        if ch == '"':
            start_ln = uline()
            i += 1
            buf = []
            closed = False
            while i < n:
                c = source[i]
                if c == '"':
                    if i + 1 < n and source[i + 1] == '"':
                        buf.append('"')
                        i += 2
                    else:
                        i += 1
                        closed = True
                        break
                elif c == "\n":
                    break
                else:
                    buf.append(c)
                    i += 1
            if not closed:
                raise ALError(
                    "SyntaxError",
                    'Identificador `"..."` sin cerrar.',
                    start_ln,
                    "En AL las comillas dobles `\"...\"` son para nombres con espacios o puntos; para texto usa comillas simples `'...'`.",
                )
            tokens.append(Token("QIDENT", "".join(buf), start_ln))
            continue
        # Números y fechas literales (0D, 20261206D)
        if ch.isdigit():
            start_ln = uline()
            j = i
            while j < n and source[j].isdigit():
                j += 1
            # Literal fecha AL: YYYYMMDD + D o 0D
            if j < n and source[j] in "dD" and (j + 1 >= n or not (source[j + 1].isalnum() or source[j + 1] == "_")):
                raw = source[i:j]
                i = j + 1
                if raw == "0":
                    tokens.append(Token("DATE", None, start_ln))
                elif len(raw) == 8:
                    try:
                        dval = datetime.date(int(raw[:4]), int(raw[4:6]), int(raw[6:8]))
                        tokens.append(Token("DATE", dval, start_ln))
                    except ValueError:
                        raise ALError("SyntaxError", f"Fecha literal inválida: {raw}D.", start_ln, "Usa formato AAAAMMDDD (por ejemplo 20261206D).")
                else:
                    raise ALError("SyntaxError", f"Fecha literal inválida: {raw}D.", start_ln, "Usa 0D o AAAAMMDDD (por ejemplo 20261206D).")
                continue
            # Decimal solo si '.' va seguido de dígito (para no romper rango `1..10`)
            is_dec = False
            if j < n and source[j] == "." and j + 1 < n and source[j + 1].isdigit():
                is_dec = True
                j += 1
                while j < n and source[j].isdigit():
                    j += 1
            raw = source[i:j]
            if j < n and source[j] in "lL" and not is_dec:
                j += 1
            i = j
            if is_dec:
                tokens.append(Token("DEC", float(raw), start_ln))
            else:
                tokens.append(Token("INT", int(raw), start_ln))
            continue
        # Identificadores / palabras clave
        if ch.isalpha() or ch == "_":
            start_ln = uline()
            j = i
            while j < n and (source[j].isalnum() or source[j] == "_"):
                j += 1
            tokens.append(Token("IDENT", source[i:j], start_ln))
            i = j
            continue
        # Operadores de 2 caracteres
        if i + 1 < n and source[i:i + 2] in TWO_CHAR_OPS:
            tokens.append(Token("OP", source[i:i + 2], uline()))
            i += 2
            continue
        if ch in SINGLE_OPS:
            tokens.append(Token("OP", ch, uline()))
            i += 1
            continue
        if ch in PUNCS:
            tokens.append(Token("PUNC", ch, uline()))
            i += 1
            continue
        raise ALError("SyntaxError", f"Carácter no reconocido en AL: `{ch}`.", uline())

    tokens.append(Token("EOF", "", uline()))
    return tokens


# =============================================================================
# Parser AL (objetos, propiedades, triggers, procedures, sentencias, expresiones)
# =============================================================================

OBJECT_KINDS = {
    "codeunit", "table", "tableextension", "page", "pageextension",
    "enum", "enumextension", "report", "query", "permissionset",
}


class ALParser:
    def __init__(self, tokens: list[Token]):
        self.toks = tokens
        self.pos = 0

    def cur(self, offset: int = 0) -> Token:
        idx = self.pos + offset
        if idx < len(self.toks):
            return self.toks[idx]
        return self.toks[-1]

    def eat(self) -> Token:
        t = self.cur()
        self.pos += 1
        return t

    def is_kw(self, *words: str, offset: int = 0) -> bool:
        t = self.cur(offset)
        return t.kind == "IDENT" and t.low in words

    def is_val(self, val: str, offset: int = 0) -> bool:
        t = self.cur(offset)
        return t.kind in ("OP", "PUNC") and t.value == val

    def expect_val(self, val: str, hint: str = "") -> Token:
        t = self.cur()
        if t.kind in ("OP", "PUNC") and t.value == val:
            return self.eat()
        raise ALError(
            "SyntaxError",
            f"Se esperaba `{val}` y se encontró `{t.value or 'fin de archivo'}`.",
            t.line,
            hint or f"Revisa si falta `{val}` o un punto y coma `;` en la línea anterior.",
        )

    def expect_kw(self, word: str, hint: str = "") -> Token:
        t = self.cur()
        if t.kind == "IDENT" and t.low == word:
            return self.eat()
        raise ALError(
            "SyntaxError",
            f"Se esperaba `{word}` y se encontró `{t.value or 'fin de archivo'}`.",
            t.line,
            hint or f"Comprueba la estructura del bloque `{word}`.",
        )

    def expect_name(self) -> str:
        t = self.cur()
        if t.kind in ("IDENT", "QIDENT", "STR"):
            self.eat()
            return str(t.value)
        raise ALError("SyntaxError", f"Se esperaba un identificador y se encontró `{t.value or 'EOF'}`.", t.line)

    def parse_file(self) -> list[dict]:
        objs = []
        while self.cur().kind != "EOF":
            attrs = self.parse_attributes()
            if self.cur().kind == "EOF":
                break
            if self.is_kw("namespace", "using"):
                while self.cur().kind != "EOF" and not self.is_val(";"):
                    self.eat()
                if self.is_val(";"):
                    self.eat()
                continue
            if self.cur().kind == "IDENT" and self.cur().low in OBJECT_KINDS:
                objs.append(self.parse_object(attrs))
            else:
                t = self.cur()
                raise ALError(
                    "SyntaxError",
                    f"Se esperaba una declaración de objeto AL (codeunit, table, page, enum...) y apareció `{t.value}`.",
                    t.line,
                    "Todo archivo AL declara un objeto, por ejemplo: `codeunit 50100 \"Mi Codeunit\" { ... }`.",
                )
        return objs

    def parse_attributes(self) -> list[dict]:
        attrs = []
        while self.is_val("["):
            ln = self.eat().line
            name = self.expect_name()
            args = []
            if self.is_val("("):
                self.eat()
                while not self.is_val(")") and self.cur().kind != "EOF":
                    args.append(self.parse_attr_arg())
                    if self.is_val(","):
                        self.eat()
                self.expect_val(")")
            self.expect_val("]")
            attrs.append({"name": name, "args": args, "line": ln})
        return attrs

    def parse_attr_arg(self) -> Any:
        t = self.cur()
        if t.kind in ("STR", "INT", "DEC"):
            self.eat()
            return t.value
        if self.is_kw("true"):
            self.eat()
            return True
        if self.is_kw("false"):
            self.eat()
            return False
        if t.kind in ("IDENT", "QIDENT"):
            first = self.eat().value
            if self.is_val("::"):
                self.eat()
                second = self.expect_name()
                return f"{first}::{second}"
            return first
        return self.eat().value

    def parse_object(self, attrs: list[dict]) -> dict:
        kind_tok = self.eat()
        kind = kind_tok.low
        obj_id = None
        if self.cur().kind == "INT":
            obj_id = self.eat().value
        name = self.expect_name()
        extends = None
        if self.is_kw("extends"):
            self.eat()
            extends = self.expect_name()

        self.expect_val("{", f"Falta abrir `{{` en `{kind} {name}`.")
        obj: dict[str, Any] = {
            "kind": kind,
            "id": obj_id,
            "name": name,
            "extends": extends,
            "attributes": attrs,
            "line": kind_tok.line,
            "properties": {},
            "vars": [],
            "triggers": {},
            "procedures": [],
            "fields": [],
            "keys": [],
            "values": [],
            "layout": [],
            "actions": [],
            "elements": [],
        }

        while not self.is_val("}") and self.cur().kind != "EOF":
            if self.is_val(";"):
                self.eat()
                continue
            member_attrs = self.parse_attributes()
            if self.is_val("}"):
                break

            if self.is_kw("var"):
                obj["vars"].extend(self.parse_var_section())
            elif self.is_kw("trigger"):
                trig = self.parse_trigger(member_attrs)
                obj["triggers"][trig["name"].lower()] = trig
            elif self.is_kw("local", "internal", "protected", "procedure"):
                obj["procedures"].append(self.parse_procedure(member_attrs))
            elif kind in ("table", "tableextension") and self.is_kw("fields"):
                obj["fields"].extend(self.parse_table_fields())
            elif kind in ("table", "tableextension") and self.is_kw("keys"):
                obj["keys"].extend(self.parse_table_keys())
            elif kind in ("table", "tableextension") and self.is_kw("fieldgroups"):
                self.eat()
                self.skip_brace_block()
            elif kind in ("enum", "enumextension") and self.is_kw("value"):
                obj["values"].append(self.parse_enum_value())
            elif kind in ("page", "pageextension") and self.is_kw("layout"):
                self.eat()
                self.expect_val("{")
                obj["layout"].extend(self.parse_page_nodes())
                self.expect_val("}")
            elif kind in ("page", "pageextension") and self.is_kw("actions"):
                self.eat()
                self.expect_val("{")
                obj["actions"].extend(self.parse_page_nodes())
                self.expect_val("}")
            elif kind in ("page", "pageextension") and self.is_kw("views"):
                self.eat()
                self.skip_brace_block()
            elif kind in ("report", "query") and self.is_kw("dataset", "elements"):
                self.eat()
                self.expect_val("{")
                obj["elements"].extend(self.parse_page_nodes())
                self.expect_val("}")
            elif kind == "report" and self.is_kw("requestpage"):
                self.eat()
                self.skip_brace_block()
            elif self.cur().kind in ("IDENT", "QIDENT") and self.is_val("=", offset=1):
                pk, pv = self.parse_property()
                obj["properties"][pk.lower()] = pv
            else:
                t = self.cur()
                raise ALError(
                    "SyntaxError",
                    f"Elemento inesperado `{t.value}` dentro de `{kind} \"{name}\"`.",
                    t.line,
                    "Revisa propiedades (`Clave = Valor;`), bloques `fields`/`layout`/`actions`, `var`, `trigger` o `procedure`.",
                )

        self.expect_val("}", f"Falta cerrar `}}` en `{kind} \"{name}\"`.")
        return obj

    def skip_brace_block(self):
        self.expect_val("{")
        depth = 1
        while depth > 0 and self.cur().kind != "EOF":
            if self.is_val("{"):
                depth += 1
            elif self.is_val("}"):
                depth -= 1
            self.eat()

    def parse_property(self) -> tuple[str, Any]:
        key = self.eat().value
        self.expect_val("=")
        parts = []
        depth = 0
        while self.cur().kind != "EOF":
            if depth == 0 and (self.is_val(";") or self.is_val("}")):
                break
            t = self.eat()
            if t.kind == "PUNC" and t.value in "([":
                depth += 1
            elif t.kind == "PUNC" and t.value in ")]":
                depth = max(0, depth - 1)
            parts.append(t)
        if self.is_val(";"):
            self.eat()
        if len(parts) == 1:
            t0 = parts[0]
            if t0.kind == "STR":
                return key, t0.value
            if t0.kind in ("INT", "DEC"):
                return key, t0.value
            if t0.kind == "IDENT" and t0.low in ("true", "false"):
                return key, t0.low == "true"
            if t0.kind in ("IDENT", "QIDENT"):
                return key, t0.value
        # Limpiar texto legible (p. ej. "Customer", Comment = '...')
        if parts and parts[0].kind == "STR":
            return key, parts[0].value
        return key, " ".join(str(p.value) for p in parts).strip()

    def parse_table_fields(self) -> list[dict]:
        self.expect_kw("fields")
        self.expect_val("{")
        fields = []
        while not self.is_val("}") and self.cur().kind != "EOF":
            if self.is_val(";"):
                self.eat()
                continue
            fkw = self.cur().low
            if fkw == "field":
                ln = self.eat().line
                self.expect_val("(")
                fid = self.eat().value
                self.expect_val(";")
                fname = self.expect_name()
                self.expect_val(";")
                ftype = self.parse_type()
                self.expect_val(")")
                self.expect_val("{")
                props = {}
                triggers = {}
                while not self.is_val("}") and self.cur().kind != "EOF":
                    if self.is_kw("trigger"):
                        tr = self.parse_trigger([])
                        triggers[tr["name"].lower()] = tr
                    elif self.cur().kind in ("IDENT", "QIDENT") and self.is_val("=", offset=1):
                        pk, pv = self.parse_property()
                        props[pk.lower()] = pv
                    elif self.is_val(";"):
                        self.eat()
                    else:
                        raise ALError("SyntaxError", f"Propiedad o trigger inválido `{self.cur().value}` en field `{fname}`.", self.cur().line)
                self.expect_val("}")
                fields.append({"kind": "field", "id": fid, "name": fname, "type": ftype, "properties": props, "triggers": triggers, "line": ln})
            elif fkw == "modify":
                ln = self.eat().line
                self.expect_val("(")
                fname = self.expect_name()
                self.expect_val(")")
                self.expect_val("{")
                props = {}
                triggers = {}
                while not self.is_val("}") and self.cur().kind != "EOF":
                    if self.is_kw("trigger"):
                        tr = self.parse_trigger([])
                        triggers[tr["name"].lower()] = tr
                    elif self.cur().kind in ("IDENT", "QIDENT") and self.is_val("=", offset=1):
                        pk, pv = self.parse_property()
                        props[pk.lower()] = pv
                    elif self.is_val(";"):
                        self.eat()
                    else:
                        self.eat()
                self.expect_val("}")
                fields.append({"kind": "modify", "id": None, "name": fname, "type": None, "properties": props, "triggers": triggers, "line": ln})
            else:
                raise ALError("SyntaxError", f"Se esperaba `field(...)` o `modify(...)` y apareció `{self.cur().value}`.", self.cur().line)
        self.expect_val("}")
        return fields

    def parse_table_keys(self) -> list[dict]:
        self.expect_kw("keys")
        self.expect_val("{")
        keys = []
        while not self.is_val("}") and self.cur().kind != "EOF":
            if self.is_kw("key"):
                ln = self.eat().line
                self.expect_val("(")
                kname = self.expect_name()
                self.expect_val(";")
                cols = []
                while not self.is_val(")") and self.cur().kind != "EOF":
                    cols.append(self.expect_name())
                    if self.is_val(","):
                        self.eat()
                self.expect_val(")")
                self.expect_val("{")
                props = {}
                while not self.is_val("}") and self.cur().kind != "EOF":
                    if self.cur().kind in ("IDENT", "QIDENT") and self.is_val("=", offset=1):
                        pk, pv = self.parse_property()
                        props[pk.lower()] = pv
                    else:
                        self.eat()
                self.expect_val("}")
                keys.append({"name": kname, "fields": cols, "properties": props, "line": ln})
            else:
                self.eat()
        self.expect_val("}")
        return keys

    def parse_enum_value(self) -> dict:
        ln = self.expect_kw("value").line
        self.expect_val("(")
        vid = self.eat().value
        self.expect_val(";")
        vname = self.expect_name()
        self.expect_val(")")
        self.expect_val("{")
        props = {}
        while not self.is_val("}") and self.cur().kind != "EOF":
            if self.cur().kind in ("IDENT", "QIDENT") and self.is_val("=", offset=1):
                pk, pv = self.parse_property()
                props[pk.lower()] = pv
            else:
                self.eat()
        self.expect_val("}")
        return {"id": vid, "name": vname, "properties": props, "line": ln}

    def parse_page_nodes(self) -> list[dict]:
        nodes = []
        while not self.is_val("}") and self.cur().kind != "EOF":
            if self.is_val(";"):
                self.eat()
                continue
            if self.is_kw("trigger"):
                self.parse_trigger([])
                continue
            if self.cur().kind in ("IDENT", "QIDENT") and self.is_val("=", offset=1):
                self.parse_property()
                continue
            ln = self.cur().line
            nkind = self.eat().value.lower()
            args: list[str] = []
            if self.is_val("("):
                self.eat()
                cur_arg: list[str] = []
                depth = 0
                while self.cur().kind != "EOF":
                    if depth == 0 and self.is_val(")"):
                        if cur_arg:
                            args.append("".join(cur_arg).strip())
                        self.eat()
                        break
                    if depth == 0 and self.is_val(";"):
                        args.append("".join(cur_arg).strip())
                        cur_arg = []
                        self.eat()
                        continue
                    t = self.eat()
                    if t.value in "([":
                        depth += 1
                    elif t.value in ")]":
                        depth = max(0, depth - 1)
                    if t.kind == "QIDENT":
                        cur_arg.append(t.value)
                    elif t.kind == "PUNC" and t.value == ".":
                        cur_arg.append(".")
                    else:
                        if cur_arg and cur_arg[-1] != ".":
                            cur_arg.append(" ")
                        cur_arg.append(str(t.value))
            props: dict[str, Any] = {}
            triggers: dict[str, Any] = {}
            children: list[dict] = []
            if self.is_val("{"):
                self.eat()
                while not self.is_val("}") and self.cur().kind != "EOF":
                    if self.is_val(";"):
                        self.eat()
                    elif self.is_kw("trigger"):
                        tr = self.parse_trigger([])
                        triggers[tr["name"].lower()] = tr
                    elif self.cur().kind in ("IDENT", "QIDENT") and self.is_val("=", offset=1):
                        pk, pv = self.parse_property()
                        props[pk.lower()] = pv
                    else:
                        children.extend(self._parse_single_page_node())
                self.expect_val("}")
            nodes.append({
                "kind": nkind,
                "args": args,
                "name": args[0] if args else "",
                "source": args[1] if len(args) > 1 else "",
                "properties": props,
                "triggers": triggers,
                "children": children,
                "line": ln,
            })
        return nodes

    def _parse_single_page_node(self) -> list[dict]:
        ln = self.cur().line
        nkind = self.eat().value.lower()
        args: list[str] = []
        if self.is_val("("):
            self.eat()
            cur_arg: list[str] = []
            depth = 0
            while self.cur().kind != "EOF":
                if depth == 0 and self.is_val(")"):
                    if cur_arg:
                        args.append("".join(cur_arg).strip())
                    self.eat()
                    break
                if depth == 0 and self.is_val(";"):
                    args.append("".join(cur_arg).strip())
                    cur_arg = []
                    self.eat()
                    continue
                t = self.eat()
                if t.value in "([":
                    depth += 1
                elif t.value in ")]":
                    depth = max(0, depth - 1)
                if t.kind == "QIDENT":
                    cur_arg.append(t.value)
                elif t.kind == "PUNC" and t.value == ".":
                    cur_arg.append(".")
                else:
                    if cur_arg and cur_arg[-1] != ".":
                        cur_arg.append(" ")
                    cur_arg.append(str(t.value))
        props: dict[str, Any] = {}
        triggers: dict[str, Any] = {}
        children: list[dict] = []
        if self.is_val("{"):
            self.eat()
            while not self.is_val("}") and self.cur().kind != "EOF":
                if self.is_val(";"):
                    self.eat()
                elif self.is_kw("trigger"):
                    tr = self.parse_trigger([])
                    triggers[tr["name"].lower()] = tr
                elif self.cur().kind in ("IDENT", "QIDENT") and self.is_val("=", offset=1):
                    pk, pv = self.parse_property()
                    props[pk.lower()] = pv
                else:
                    children.extend(self._parse_single_page_node())
            self.expect_val("}")
        return [{
            "kind": nkind,
            "args": args,
            "name": args[0] if args else "",
            "source": args[1] if len(args) > 1 else "",
            "properties": props,
            "triggers": triggers,
            "children": children,
            "line": ln,
        }]

    def parse_type(self) -> dict:
        t = self.eat()
        base = str(t.value).lower()
        info: dict[str, Any] = {"base": base, "raw": str(t.value)}

        if base in ("text", "code") and self.is_val("["):
            self.eat()
            info["length"] = self.eat().value
            self.expect_val("]")
        elif base in ("record", "codeunit", "enum", "page", "report", "query"):
            info["target"] = self.expect_name()
            if self.is_kw("temporary"):
                self.eat()
                info["temporary"] = True
        elif base == "list" and self.is_kw("of"):
            self.eat()
            self.expect_val("[")
            info["item_type"] = self.parse_type()
            self.expect_val("]")
        elif base == "dictionary" and self.is_kw("of"):
            self.eat()
            self.expect_val("[")
            info["key_type"] = self.parse_type()
            self.expect_val(",")
            info["val_type"] = self.parse_type()
            self.expect_val("]")
        elif base == "label":
            info["default"] = self.eat().value if self.cur().kind == "STR" else ""
            while self.is_val(","):
                self.eat()
                while self.cur().kind != "EOF" and not self.is_val(";") and not self.is_val(","):
                    self.eat()
        elif base == "array" and self.is_val("["):
            self.eat()
            info["size"] = self.eat().value
            self.expect_val("]")
            self.expect_kw("of")
            info["item_type"] = self.parse_type()
        return info

    def parse_var_section(self) -> list[dict]:
        self.expect_kw("var")
        decls = []
        while self.cur().kind != "EOF":
            if self.is_kw("begin", "procedure", "local", "internal", "protected", "trigger", "var") or self.is_val("}") or self.is_val("["):
                break
            if self.cur().kind in ("IDENT", "QIDENT") and self.is_val("=", offset=1):
                break
            if self.is_val(";"):
                self.eat()
                continue
            names = [self.expect_name()]
            while self.is_val(","):
                self.eat()
                names.append(self.expect_name())
            self.expect_val(":", "En AL las variables se declaran como `Nombre: Tipo;` dentro de `var`.")
            vtype = self.parse_type()
            if self.is_val(";"):
                self.eat()
            for nm in names:
                decls.append({"name": nm, "type": vtype})
        return decls

    def parse_params(self) -> list[dict]:
        params = []
        self.expect_val("(")
        while not self.is_val(")") and self.cur().kind != "EOF":
            by_ref = False
            if self.is_kw("var"):
                self.eat()
                by_ref = True
            names = [self.expect_name()]
            while self.is_val(","):
                self.eat()
                names.append(self.expect_name())
            self.expect_val(":")
            ptype = self.parse_type()
            for nm in names:
                params.append({"name": nm, "type": ptype, "by_ref": by_ref})
            if self.is_val(";"):
                self.eat()
        self.expect_val(")")
        return params

    def parse_trigger(self, attrs: list[dict]) -> dict:
        ln = self.expect_kw("trigger").line
        name = self.expect_name()
        params = self.parse_params() if self.is_val("(") else []
        ret_type = None
        if self.is_val(":"):
            self.eat()
            ret_type = self.parse_type()
        if self.is_val(";"):
            self.eat()
        local_vars = self.parse_var_section() if self.is_kw("var") else []
        body = self.parse_begin_end()
        if self.is_val(";"):
            self.eat()
        return {
            "name": name,
            "params": params,
            "return_type": ret_type,
            "vars": local_vars,
            "body": body,
            "attributes": attrs,
            "line": ln,
        }

    def parse_procedure(self, attrs: list[dict]) -> dict:
        access = "public"
        if self.is_kw("local", "internal", "protected"):
            access = self.eat().low
        ln = self.expect_kw("procedure").line
        name = self.expect_name()
        params = self.parse_params()
        ret_name = None
        ret_type = None
        if self.is_val(":"):
            self.eat()
            ret_type = self.parse_type()
        elif self.cur().kind in ("IDENT", "QIDENT") and self.is_val(":", offset=1):
            ret_name = self.eat().value
            self.eat()
            ret_type = self.parse_type()
        if self.is_val(";"):
            self.eat()
        local_vars = self.parse_var_section() if self.is_kw("var") else []
        body = self.parse_begin_end()
        if self.is_val(";"):
            self.eat()
        return {
            "name": name,
            "access": access,
            "params": params,
            "return_name": ret_name,
            "return_type": ret_type,
            "vars": local_vars,
            "body": body,
            "attributes": attrs,
            "line": ln,
        }

    def parse_begin_end(self) -> dict:
        ln = self.expect_kw("begin", "Todo `trigger` o `procedure` necesita un bloque `begin ... end;`.").line
        stmts = []
        while not self.is_kw("end") and self.cur().kind != "EOF":
            if self.is_val(";"):
                self.eat()
                continue
            stmts.append(self.parse_stmt())
            if self.is_val(";"):
                self.eat()
        self.expect_kw("end", "Falta cerrar un bloque `begin` con `end;`.")
        return {"op": "block", "stmts": stmts, "line": ln}

    def parse_stmt(self) -> dict:
        t = self.cur()
        if self.is_kw("begin"):
            return self.parse_begin_end()
        if self.is_kw("if"):
            ln = self.eat().line
            cond = self.parse_expr()
            self.expect_kw("then", "Falta `then` después de la condición del `if`.")
            then_br = self.parse_stmt()
            else_br = None
            if self.is_kw("else"):
                self.eat()
                else_br = self.parse_stmt()
            return {"op": "if", "cond": cond, "then": then_br, "else": else_br, "line": ln}
        if self.is_kw("case"):
            ln = self.eat().line
            expr = self.parse_expr()
            self.expect_kw("of", "La sintaxis correcta es `case <expr> of ... end;`.")
            arms = []
            else_stmts = None
            while not self.is_kw("end") and self.cur().kind != "EOF":
                if self.is_kw("else"):
                    self.eat()
                    est = []
                    while not self.is_kw("end") and self.cur().kind != "EOF":
                        if self.is_val(";"):
                            self.eat()
                            continue
                        est.append(self.parse_stmt())
                        if self.is_val(";"):
                            self.eat()
                    else_stmts = {"op": "block", "stmts": est, "line": self.cur().line}
                    break
                if self.is_val(";"):
                    self.eat()
                    continue
                patterns = []
                while True:
                    lo = self.parse_expr()
                    if self.is_val(".."):
                        self.eat()
                        hi = self.parse_expr()
                        patterns.append(("range", lo, hi))
                    else:
                        patterns.append(("val", lo))
                    if self.is_val(","):
                        self.eat()
                    else:
                        break
                self.expect_val(":", "Cada rama de `case` debe llevar `:` antes de su sentencia.")
                body = self.parse_stmt()
                if self.is_val(";"):
                    self.eat()
                arms.append((patterns, body))
            self.expect_kw("end", "Falta `end;` para cerrar `case ... of`.")
            return {"op": "case", "expr": expr, "arms": arms, "else": else_stmts, "line": ln}
        if self.is_kw("for"):
            ln = self.eat().line
            var_name = self.expect_name()
            self.expect_val(":=", "El bucle `for` en AL usa `:=`, por ejemplo `for i := 1 to 10 do`.")
            start = self.parse_expr()
            if self.is_kw("to"):
                direction = 1
                self.eat()
            elif self.is_kw("downto"):
                direction = -1
                self.eat()
            else:
                raise ALError("SyntaxError", "Se esperaba `to` o `downto` en bucle `for`.", self.cur().line)
            stop = self.parse_expr()
            self.expect_kw("do", "Falta `do` en el bucle `for`.")
            body = self.parse_stmt()
            return {"op": "for", "var": var_name, "start": start, "stop": stop, "dir": direction, "body": body, "line": ln}
        if self.is_kw("foreach"):
            ln = self.eat().line
            var_name = self.expect_name()
            self.expect_kw("in", "La sintaxis es `foreach Item in Lista do`.")
            iterable = self.parse_expr()
            self.expect_kw("do", "Falta `do` en el bucle `foreach`.")
            body = self.parse_stmt()
            return {"op": "foreach", "var": var_name, "iter": iterable, "body": body, "line": ln}
        if self.is_kw("while"):
            ln = self.eat().line
            cond = self.parse_expr()
            self.expect_kw("do", "Falta `do` en el bucle `while`.")
            body = self.parse_stmt()
            return {"op": "while", "cond": cond, "body": body, "line": ln}
        if self.is_kw("repeat"):
            ln = self.eat().line
            stmts = []
            while not self.is_kw("until") and self.cur().kind != "EOF":
                if self.is_val(";"):
                    self.eat()
                    continue
                stmts.append(self.parse_stmt())
                if self.is_val(";"):
                    self.eat()
            self.expect_kw("until", "Falta `until <condición>;` para cerrar `repeat`.")
            cond = self.parse_expr()
            return {"op": "repeat", "stmts": stmts, "cond": cond, "line": ln}
        if self.is_kw("with"):
            ln = self.eat().line
            target = self.parse_expr()
            self.expect_kw("do", "Falta `do` en `with`.")
            body = self.parse_stmt()
            return {"op": "with", "target": target, "body": body, "line": ln}
        if self.is_kw("exit"):
            ln = self.eat().line
            if self.is_val("("):
                self.eat()
                if self.is_val(")"):
                    self.eat()
                    return {"op": "exit", "has_val": False, "val": None, "line": ln}
                val = self.parse_expr()
                self.expect_val(")")
                return {"op": "exit", "has_val": True, "val": val, "line": ln}
            return {"op": "exit", "has_val": False, "val": None, "line": ln}

        # Expresión o asignación (`:=`, `+=`, `-=`, `*=`, `/=`)
        expr = self.parse_postfix()
        if self.cur().kind == "OP" and self.cur().value in (":=", "+=", "-=", "*=", "/="):
            op_tok = self.eat()
            rhs = self.parse_expr()
            return {"op": "assign", "assign_op": op_tok.value, "target": expr, "value": rhs, "line": op_tok.line}
        if self.is_val("="):
            raise ALError(
                "SyntaxError",
                "En AL la asignación se escribe con `:=`, no con `=`.",
                self.cur().line,
                "Cambia `=` por `:=` para asignar valores (en AL `=` solo se usa para comparar).",
            )
        return {"op": "expr", "expr": expr, "line": t.line}

    def parse_expr(self) -> dict:
        return self.parse_or()

    def parse_or(self) -> dict:
        node = self.parse_and()
        while self.is_kw("or", "xor"):
            op = self.eat().low
            rhs = self.parse_and()
            node = {"e": "bin", "op": op, "l": node, "r": rhs, "line": node["line"]}
        return node

    def parse_and(self) -> dict:
        node = self.parse_cmp()
        while self.is_kw("and"):
            op = self.eat().low
            rhs = self.parse_cmp()
            node = {"e": "bin", "op": op, "l": node, "r": rhs, "line": node["line"]}
        return node

    def parse_cmp(self) -> dict:
        node = self.parse_add()
        while True:
            t = self.cur()
            if t.kind == "OP" and t.value in ("=", "<>", "<", "<=", ">", ">="):
                self.eat()
                rhs = self.parse_add()
                node = {"e": "bin", "op": t.value, "l": node, "r": rhs, "line": t.line}
            elif self.is_kw("in"):
                ln = self.eat().line
                rhs = self.parse_set_literal()
                node = {"e": "in", "l": node, "set": rhs, "line": ln}
            else:
                break
        return node

    def parse_set_literal(self) -> list:
        self.expect_val("[")
        items = []
        while not self.is_val("]") and self.cur().kind != "EOF":
            lo = self.parse_expr()
            if self.is_val(".."):
                self.eat()
                hi = self.parse_expr()
                items.append(("range", lo, hi))
            else:
                items.append(("val", lo))
            if self.is_val(","):
                self.eat()
        self.expect_val("]")
        return items

    def parse_add(self) -> dict:
        node = self.parse_mul()
        while self.cur().kind == "OP" and self.cur().value in ("+", "-"):
            op = self.eat().value
            rhs = self.parse_mul()
            node = {"e": "bin", "op": op, "l": node, "r": rhs, "line": node["line"]}
        return node

    def parse_mul(self) -> dict:
        node = self.parse_unary()
        while (self.cur().kind == "OP" and self.cur().value in ("*", "/")) or self.is_kw("div", "mod"):
            op = self.eat().value.lower()
            rhs = self.parse_unary()
            node = {"e": "bin", "op": op, "l": node, "r": rhs, "line": node["line"]}
        return node

    def parse_unary(self) -> dict:
        t = self.cur()
        if self.is_kw("not"):
            self.eat()
            return {"e": "unary", "op": "not", "x": self.parse_unary(), "line": t.line}
        if t.kind == "OP" and t.value in ("+", "-"):
            self.eat()
            return {"e": "unary", "op": t.value, "x": self.parse_unary(), "line": t.line}
        return self.parse_postfix()

    def parse_postfix(self) -> dict:
        node = self.parse_primary()
        while True:
            t = self.cur()
            if self.is_val("."):
                self.eat()
                attr = self.expect_name()
                node = {"e": "attr", "obj": node, "attr": attr, "line": t.line}
            elif self.is_val("::"):
                self.eat()
                member = self.expect_name()
                node = {"e": "scope", "obj": node, "member": member, "line": t.line}
            elif self.is_val("("):
                self.eat()
                args = []
                while not self.is_val(")") and self.cur().kind != "EOF":
                    args.append(self.parse_expr())
                    if self.is_val(","):
                        self.eat()
                self.expect_val(")")
                node = {"e": "call", "fn": node, "args": args, "line": t.line}
            elif self.is_val("["):
                self.eat()
                idx = self.parse_expr()
                self.expect_val("]")
                node = {"e": "index", "obj": node, "idx": idx, "line": t.line}
            else:
                break
        return node

    def parse_primary(self) -> dict:
        t = self.cur()
        if t.kind in ("INT", "DEC", "STR", "DATE"):
            self.eat()
            return {"e": "lit", "val": t.value, "line": t.line}
        if self.is_kw("true"):
            self.eat()
            return {"e": "lit", "val": True, "line": t.line}
        if self.is_kw("false"):
            self.eat()
            return {"e": "lit", "val": False, "line": t.line}
        if t.kind in ("IDENT", "QIDENT"):
            self.eat()
            return {"e": "var", "name": t.value, "line": t.line}
        if self.is_val("("):
            self.eat()
            inner = self.parse_expr()
            self.expect_val(")")
            return inner
        if self.is_val("["):
            items = self.parse_set_literal()
            return {"e": "set", "items": items, "line": t.line}
        raise ALError("SyntaxError", f"Expresión inesperada `{t.value or 'fin de archivo'}`.", t.line)


# =============================================================================
# Tipos nativos AL en ejecución (List, Dictionary, Json, Http, Record, Enum)
# =============================================================================

@dataclass
class ALEnumVal:
    enum_name: str
    value_name: str
    ordinal: int

    def __eq__(self, other: Any) -> bool:
        if isinstance(other, ALEnumVal):
            return self.ordinal == other.ordinal and (
                not self.enum_name or not other.enum_name or self.enum_name.lower() == other.enum_name.lower()
            )
        if isinstance(other, int) and not isinstance(other, bool):
            return self.ordinal == other
        if isinstance(other, str):
            return self.value_name.lower() == other.lower()
        return False

    def __str__(self) -> str:
        return self.value_name

    def __repr__(self) -> str:
        return f'{self.enum_name}::"{self.value_name}"'


class ALList:
    """List of [T] de Business Central (índices 1-based)."""
    def __init__(self, item_type: dict | None = None):
        self.item_type = item_type
        self.items: list[Any] = []

    def __repr__(self) -> str:
        return f"List({len(self.items)}): {self.items!r}"


class ALDictionary:
    """Dictionary of [K, V] de Business Central."""
    def __init__(self, key_type: dict | None = None, val_type: dict | None = None):
        self.key_type = key_type
        self.val_type = val_type
        self.data: dict[Any, Any] = {}

    def __repr__(self) -> str:
        return f"Dictionary({len(self.data)}): {self.data!r}"


class ALJsonToken:
    def __init__(self, data: Any = None):
        self.data = data

    def __repr__(self) -> str:
        return f"JsonToken({self.data!r})"


class ALJsonValue:
    def __init__(self, data: Any = None):
        self.data = data

    def __repr__(self) -> str:
        return f"JsonValue({self.data!r})"


class ALJsonObject:
    def __init__(self, data: dict | None = None):
        self.data: dict[str, Any] = dict(data) if data is not None else {}

    def __repr__(self) -> str:
        return json.dumps(self.data, ensure_ascii=False)


class ALJsonArray:
    def __init__(self, data: list | None = None):
        self.data: list[Any] = list(data) if data is not None else []

    def __repr__(self) -> str:
        return json.dumps(self.data, ensure_ascii=False)


class ALHttpContent:
    def __init__(self, text: str = ""):
        self.text = text
        self.headers: dict[str, str] = {"Content-Type": "application/json; charset=utf-8"}


class ALHttpResponse:
    def __init__(self, status: int = 0, body: str = ""):
        self.status = status
        self._content = ALHttpContent(body)


class ALHttpClient:
    def __init__(self):
        self.headers: dict[str, str] = {}


class ALCodeunitRef:
    def __init__(self, name: str):
        self.name = name


class ALRecord:
    """Record \"<Tabla>\" respaldado por SQLite real (`bc_sandbox.db`)."""
    def __init__(self, rt: "ALRuntime", table_name: str, temporary: bool = False):
        self.rt = rt
        self.table_name = rt.resolve_table_name(table_name)
        self.temporary = temporary
        self.schema = rt.get_table_schema(self.table_name)
        self.values: dict[str, Any] = {}
        self.xvalues: dict[str, Any] = {}
        self.filters: dict[str, list[tuple[str, Any]]] = {}  # col_low -> [("range", (a,b)) | ("expr", str)]
        self.order_cols: list[str] = []
        self.ascending: bool = True
        self._cursor: list[dict[str, Any]] = []
        self._cursor_idx: int = -1
        self._loaded: bool = False
        self.init_defaults()

    def _canon_col(self, name: str, line: int | None = None) -> str:
        low = name.lower()
        if low in self.schema["col_map"]:
            return self.schema["col_map"][low]
        # También permitir quitar puntos/espacios por comodidad si coincide exacto
        raise ALError(
            "FieldError",
            f'El campo "{name}" no existe en la tabla "{self.table_name}".',
            line,
            f"Campos disponibles: {', '.join(self.schema['cols'])}.",
        )

    def _coerce(self, col: str, val: Any) -> Any:
        ftype = self.schema["types"].get(col, {"base": "text"})
        base = ftype.get("base", "text")
        if val is None:
            return self._default_for(ftype)
        if base == "code":
            s = str(val).upper()
            max_len = ftype.get("length")
            if isinstance(max_len, int) and len(s) > max_len:
                s = s[:max_len]
            return s
        if base == "text":
            return str(val)
        if base in ("integer", "biginteger"):
            return int(val)
        if base == "decimal":
            return float(val)
        if base == "boolean":
            if isinstance(val, (int, float)):
                return bool(val)
            if isinstance(val, str):
                return val.lower() in ("true", "1", "yes", "sí", "si")
            return bool(val)
        if base == "enum":
            if isinstance(val, ALEnumVal):
                return val.ordinal
            if isinstance(val, str):
                ev = self.rt.resolve_enum_member(ftype.get("target", ""), val)
                return ev.ordinal if ev else val
            return int(val) if isinstance(val, (int, float)) else val
        if base == "option":
            return str(val)
        return val

    def _default_for(self, ftype: dict) -> Any:
        base = ftype.get("base", "text")
        if base in ("integer", "biginteger", "enum"):
            return 0
        if base == "decimal":
            return 0.0
        if base == "boolean":
            return False
        if base == "date":
            return None
        return ""

    def init_defaults(self):
        self.values = {c: self._default_for(self.schema["types"].get(c, {"base": "text"})) for c in self.schema["cols"]}
        self.xvalues = dict(self.values)
        self._loaded = False

    def get_field(self, name: str, line: int | None = None) -> Any:
        col = self._canon_col(name, line)
        val = self.values.get(col)
        ftype = self.schema["types"].get(col, {"base": "text"})
        if ftype.get("base") == "enum" and isinstance(val, int):
            ev = self.rt.resolve_enum_ordinal(ftype.get("target", ""), val)
            if ev is not None:
                return ev
        return val

    def set_field(self, name: str, val: Any, line: int | None = None):
        col = self._canon_col(name, line)
        self.values[col] = self._coerce(col, val)

    def _row_from_sql(self, row: tuple, cols: list[str]) -> dict[str, Any]:
        out = {}
        for c, v in zip(cols, row):
            ftype = self.schema["types"].get(c, {"base": "text"})
            if ftype.get("base") == "boolean":
                out[c] = bool(v)
            elif ftype.get("base") == "decimal":
                out[c] = float(v) if v is not None else 0.0
            elif ftype.get("base") in ("integer", "biginteger"):
                out[c] = int(v) if v is not None else 0
            elif v is None:
                out[c] = self._default_for(ftype)
            else:
                out[c] = v
        return out

    def _matches_filter(self, row: dict[str, Any]) -> bool:
        for col_low, conds in self.filters.items():
            col = self.schema["col_map"][col_low]
            rval = row.get(col)
            for kind, payload in conds:
                if kind == "eq":
                    if not self._cmp_eq(rval, payload):
                        return False
                elif kind == "range":
                    lo, hi = payload
                    if lo is not None and self._cmp_val(rval, lo) < 0:
                        return False
                    if hi is not None and self._cmp_val(rval, hi) > 0:
                        return False
                elif kind == "expr":
                    if not self._eval_filter_expr(rval, str(payload)):
                        return False
        return True

    def _cmp_eq(self, a: Any, b: Any) -> bool:
        if isinstance(b, ALEnumVal):
            return a == b.ordinal or str(a).lower() == b.value_name.lower()
        if isinstance(a, bool) or isinstance(b, bool):
            return bool(a) == bool(b)
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            return abs(float(a) - float(b)) < 1e-9
        return str(a) == str(b)

    def _cmp_val(self, a: Any, b: Any) -> int:
        if isinstance(b, ALEnumVal):
            b = b.ordinal
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            return -1 if a < b else (1 if a > b else 0)
        sa, sb = str(a), str(b)
        return -1 if sa < sb else (1 if sa > sb else 0)

    def _parse_filter_scalar(self, sample: Any, raw: str) -> Any:
        raw = raw.strip()
        if len(raw) >= 2 and raw[0] == "'" and raw[-1] == "'":
            raw = raw[1:-1].replace("''", "'")
        if isinstance(sample, bool):
            return raw.lower() in ("true", "1", "yes", "sí")
        if isinstance(sample, int):
            try:
                return int(raw)
            except ValueError:
                return raw
        if isinstance(sample, float):
            try:
                return float(raw)
            except ValueError:
                return raw
        return raw

    def _eval_filter_expr(self, val: Any, expr: str) -> bool:
        expr = expr.strip()
        if not expr:
            return True
        # OR con '|'
        if "|" in expr:
            return any(self._eval_filter_expr(val, p) for p in expr.split("|"))
        # AND con '&'
        if "&" in expr:
            return all(self._eval_filter_expr(val, p) for p in expr.split("&"))
        # Rango a..b
        if ".." in expr:
            left, right = expr.split("..", 1)
            if left.strip():
                lo = self._parse_filter_scalar(val, left)
                if self._cmp_val(val, lo) < 0:
                    return False
            if right.strip():
                hi = self._parse_filter_scalar(val, right)
                if self._cmp_val(val, hi) > 0:
                    return False
            return True
        for op in ("<>", ">=", "<=", ">", "<", "="):
            if expr.startswith(op):
                rhs = self._parse_filter_scalar(val, expr[len(op):])
                c = self._cmp_val(val, rhs)
                return {
                    "<>": not self._cmp_eq(val, rhs),
                    ">=": c >= 0,
                    "<=": c <= 0,
                    ">": c > 0,
                    "<": c < 0,
                    "=": self._cmp_eq(val, rhs),
                }[op]
        case_ins = False
        pat = expr
        if pat.startswith("@"):
            case_ins = True
            pat = pat[1:]
        if "*" in pat or "?" in pat:
            sval = str(val)
            if case_ins:
                return fnmatch.fnmatch(sval.lower(), pat.lower())
            return fnmatch.fnmatchcase(sval, pat)
        if case_ins:
            return str(val).lower() == pat.lower()
        return self._cmp_eq(val, self._parse_filter_scalar(val, pat))

    def _fetch_filtered(self) -> list[dict[str, Any]]:
        conn = self.rt.get_db(self.temporary)
        cols = self.schema["cols"]
        col_sql = ", ".join(f'"{c}"' for c in cols)
        rows = conn.execute(f'SELECT {col_sql} FROM "{self.table_name}"').fetchall()
        dicts = [self._row_from_sql(r, cols) for r in rows]
        dicts = [d for d in dicts if self._matches_filter(d)]
        order_by = self.order_cols or self.schema["pk"] or (cols[:1] if cols else [])
        if order_by:
            def sort_key(d: dict[str, Any]):
                return tuple((0, d[c]) if isinstance(d[c], (int, float)) else (1, str(d[c])) for c in order_by if c in d)
            dicts.sort(key=sort_key, reverse=not self.ascending)
        return dicts

    def _load_row(self, row: dict[str, Any]):
        self.values = dict(row)
        self.xvalues = dict(row)
        self._loaded = True

    def reset(self):
        self.filters.clear()
        self.order_cols = []
        self.ascending = True
        self._cursor = []
        self._cursor_idx = -1

    def set_range(self, field: str, args: list[Any], line: int | None = None):
        col = self._canon_col(field, line)
        low = col.lower()
        if len(args) == 0:
            self.filters.pop(low, None)
        elif len(args) == 1:
            self.filters[low] = [("eq", self._coerce(col, args[0]))]
        else:
            self.filters[low] = [("range", (self._coerce(col, args[0]), self._coerce(col, args[1])))]

    def set_filter(self, field: str, fmt: str, extra_args: list[Any], line: int | None = None):
        col = self._canon_col(field, line)
        expr = str(fmt)
        for idx, a in enumerate(extra_args, start=1):
            expr = expr.replace(f"%{idx}", al_format(a))
        self.filters[col.lower()] = [("expr", expr)]

    def find_first(self) -> bool:
        rows = self._fetch_filtered()
        self._cursor = rows
        if not rows:
            self._cursor_idx = -1
            return False
        self._cursor_idx = 0
        self._load_row(rows[0])
        return True

    def find_last(self) -> bool:
        rows = self._fetch_filtered()
        self._cursor = rows
        if not rows:
            self._cursor_idx = -1
            return False
        self._cursor_idx = len(rows) - 1
        self._load_row(rows[-1])
        return True

    def find_set(self) -> bool:
        return self.find_first()

    def next_row(self, steps: int = 1) -> int:
        if not self._cursor:
            return 0
        nxt = self._cursor_idx + steps
        if 0 <= nxt < len(self._cursor):
            self._cursor_idx = nxt
            self._load_row(self._cursor[nxt])
            return steps
        return 0

    def get_by_pk(self, pk_vals: list[Any], line: int | None = None) -> bool:
        pks = self.schema["pk"]
        if not pks:
            pks = self.schema["cols"][:1]
        if len(pk_vals) > len(pks):
            raise ALError("RuntimeError", f'Get() recibió {len(pk_vals)} valores, pero "{self.table_name}" tiene {len(pks)} campo(s) de clave primaria.', line)
        conn = self.rt.get_db(self.temporary)
        cols = self.schema["cols"]
        col_sql = ", ".join(f'"{c}"' for c in cols)
        where = " AND ".join(f'"{c}" = ?' for c in pks[:len(pk_vals)])
        params = [self._to_sql(self._coerce(c, v)) for c, v in zip(pks, pk_vals)]
        row = conn.execute(f'SELECT {col_sql} FROM "{self.table_name}" WHERE {where} LIMIT 1', params).fetchone()
        if row is None:
            return False
        self._load_row(self._row_from_sql(row, cols))
        return True

    def _to_sql(self, val: Any) -> Any:
        if isinstance(val, bool):
            return 1 if val else 0
        if isinstance(val, ALEnumVal):
            return val.ordinal
        if isinstance(val, datetime.date):
            return val.isoformat()
        return val

    def insert(self, run_trigger: bool = False, line: int | None = None) -> bool:
        if run_trigger:
            self.rt.run_table_trigger(self, "oninsert")
        conn = self.rt.get_db(self.temporary)
        cols = self.schema["cols"]
        col_sql = ", ".join(f'"{c}"' for c in cols)
        ph = ", ".join("?" for _ in cols)
        params = [self._to_sql(self.values.get(c)) for c in cols]
        try:
            conn.execute(f'INSERT INTO "{self.table_name}" ({col_sql}) VALUES ({ph})', params)
            conn.commit()
            self.xvalues = dict(self.values)
            self._loaded = True
            return True
        except sqlite3.IntegrityError:
            return False

    def modify(self, run_trigger: bool = False, line: int | None = None) -> bool:
        if run_trigger:
            self.rt.run_table_trigger(self, "onmodify")
        pks = self.schema["pk"] or self.schema["cols"][:1]
        non_pk = [c for c in self.schema["cols"] if c not in pks]
        conn = self.rt.get_db(self.temporary)
        if not non_pk:
            return True
        set_sql = ", ".join(f'"{c}" = ?' for c in non_pk)
        where_sql = " AND ".join(f'"{c}" = ?' for c in pks)
        params = [self._to_sql(self.values.get(c)) for c in non_pk] + [self._to_sql(self.values.get(c)) for c in pks]
        cur = conn.execute(f'UPDATE "{self.table_name}" SET {set_sql} WHERE {where_sql}', params)
        conn.commit()
        if cur.rowcount > 0:
            self.xvalues = dict(self.values)
            return True
        return False

    def modify_all(self, field: str, new_val: Any, run_trigger: bool = False, line: int | None = None):
        col = self._canon_col(field, line)
        coerced = self._coerce(col, new_val)
        rows = self._fetch_filtered()
        for r in rows:
            tmp = ALRecord(self.rt, self.table_name, self.temporary)
            tmp._load_row(r)
            tmp.values[col] = coerced
            tmp.modify(run_trigger=run_trigger, line=line)

    def delete(self, run_trigger: bool = False, line: int | None = None) -> bool:
        if run_trigger:
            self.rt.run_table_trigger(self, "ondelete")
        pks = self.schema["pk"] or self.schema["cols"][:1]
        where_sql = " AND ".join(f'"{c}" = ?' for c in pks)
        params = [self._to_sql(self.values.get(c)) for c in pks]
        conn = self.rt.get_db(self.temporary)
        cur = conn.execute(f'DELETE FROM "{self.table_name}" WHERE {where_sql}', params)
        conn.commit()
        return cur.rowcount > 0

    def delete_all(self, run_trigger: bool = False, line: int | None = None):
        rows = self._fetch_filtered()
        for r in rows:
            tmp = ALRecord(self.rt, self.table_name, self.temporary)
            tmp._load_row(r)
            tmp.delete(run_trigger=run_trigger, line=line)

    def count(self) -> int:
        return len(self._fetch_filtered())

    def is_empty(self) -> bool:
        return len(self._fetch_filtered()) == 0

    def calc_sums(self, fields: list[str], line: int | None = None) -> bool:
        rows = self._fetch_filtered()
        for fname in fields:
            col = self._canon_col(fname, line)
            total = sum(float(r.get(col) or 0) for r in rows)
            ftype = self.schema["types"].get(col, {"base": "decimal"})
            self.values[col] = int(round(total)) if ftype.get("base") in ("integer", "biginteger") else round(total, 6)
        return True

    def test_field(self, field: str, expected: Any = None, has_expected: bool = False, line: int | None = None):
        col = self._canon_col(field, line)
        cur = self.values.get(col)
        if has_expected:
            if not self._cmp_eq(cur, expected):
                raise ALError(
                    "ALTestFieldError",
                    f'"{col}" debe ser igual a \'{al_format(expected)}\' en "{self.table_name}". Valor actual: \'{al_format(cur)}\'.',
                    line,
                    "TestField comprueba que el campo tenga exactamente el valor esperado.",
                )
        else:
            is_blank = cur is None or cur == "" or cur == 0 or cur == 0.0 or cur is False
            if is_blank:
                raise ALError(
                    "ALTestFieldError",
                    f'"{col}" debe tener un valor en "{self.table_name}": no puede estar vacío ni ser 0.',
                    line,
                    "Asigna un valor válido al campo antes de llamar a TestField.",
                )

    def __repr__(self) -> str:
        return f'Record "{self.table_name}"({self.values})'


def al_format(val: Any) -> str:
    if val is None:
        return ""
    if isinstance(val, bool):
        return "Yes" if val else "No"
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        return f"{round(val, 6):g}"
    if isinstance(val, datetime.date):
        return val.strftime("%d/%m/%Y")
    if isinstance(val, ALEnumVal):
        return val.value_name
    return str(val)


def al_round(num: float, precision: float = 0.01, direction: str = "=") -> float:
    d_num = Decimal(str(num))
    d_prec = Decimal(str(precision))
    if d_prec <= 0:
        d_prec = Decimal("0.01")
    mode = ROUND_HALF_UP
    if direction == ">":
        mode = ROUND_CEILING
    elif direction == "<":
        mode = ROUND_FLOOR
    q = (d_num / d_prec).to_integral_value(rounding=mode) * d_prec
    return float(q)


def al_inc_str(text: str) -> str:
    m = re.search(r"(\d+)(?!.*\d)", text)
    if not m:
        raise ALError("ALError", f"No se encontró ningún número para incrementar en '{text}'.")
    num_s = m.group(1)
    nxt = str(int(num_s) + 1).zfill(len(num_s))
    return text[:m.start(1)] + nxt + text[m.end(1):]


# =============================================================================
# Motor de ejecución AL
# =============================================================================

class ALRuntime:
    def __init__(self, objects: list[dict], db_path: Path):
        self.objects = objects
        self.db_path = db_path
        self._conn: sqlite3.Connection | None = None
        self._temp_conn: sqlite3.Connection | None = None
        self.messages: list[str] = []
        self.stdout_lines: list[str] = []
        self.steps = 0
        self.max_steps = 80_000

        self.enums: dict[str, dict] = {}
        self.tables: dict[str, dict] = {}
        self.table_extensions: list[dict] = []
        self.pages: dict[str, dict] = {}
        self.page_extensions: list[dict] = []
        self.codeunits: dict[str, dict] = {}
        self.reports: dict[str, dict] = {}
        self.queries: dict[str, dict] = {}
        self.subscribers: list[dict] = []
        self.table_schemas: dict[str, dict] = {}
        self.table_triggers: dict[str, dict[str, list[dict]]] = {}  # tbl_low -> trig_low -> [trig]
        self.field_triggers: dict[str, dict[str, list[dict]]] = {}  # tbl_low -> field_low -> [onvalidate]
        self.cu_globals: dict[str, dict[str, Any]] = {}
        self.last_locals: dict[str, Any] = {}

        self._index_objects()
        self._init_sqlite_tables()

    def get_db(self, temporary: bool = False) -> sqlite3.Connection:
        if temporary:
            if self._temp_conn is None:
                self._temp_conn = sqlite3.connect(":memory:")
                self._sync_schema_to_conn(self._temp_conn)
            return self._temp_conn
        if self._conn is None:
            self._conn = sqlite3.connect(str(self.db_path))
        return self._conn

    def close(self):
        if self._conn is not None:
            self._conn.close()
            self._conn = None
        if self._temp_conn is not None:
            self._temp_conn.close()
            self._temp_conn = None

    def _index_objects(self):
        for o in self.objects:
            k = o["kind"]
            low = o["name"].lower()
            if k == "enum":
                self.enums[low] = o
            elif k == "enumextension":
                base = (o.get("extends") or "").lower()
                if base in self.enums:
                    self.enums[base]["values"].extend(o["values"])
            elif k == "table":
                self.tables[low] = o
                for tn, tr in o["triggers"].items():
                    self.table_triggers.setdefault(low, {}).setdefault(tn, []).append(tr)
                for f in o["fields"]:
                    if "onvalidate" in f["triggers"]:
                        self.field_triggers.setdefault(low, {}).setdefault(f["name"].lower(), []).append(f["triggers"]["onvalidate"])
            elif k == "tableextension":
                self.table_extensions.append(o)
                base = (o.get("extends") or "").lower()
                for tn, tr in o["triggers"].items():
                    self.table_triggers.setdefault(base, {}).setdefault(tn, []).append(tr)
                for f in o["fields"]:
                    if "onvalidate" in f["triggers"]:
                        self.field_triggers.setdefault(base, {}).setdefault(f["name"].lower(), []).append(f["triggers"]["onvalidate"])
            elif k == "page":
                self.pages[low] = o
            elif k == "pageextension":
                self.page_extensions.append(o)
            elif k == "codeunit":
                self.codeunits[low] = o
                for p in o["procedures"]:
                    for a in p["attributes"]:
                        if a["name"].lower() == "eventsubscriber":
                            args = a["args"]
                            self.subscribers.append({
                                "codeunit": o,
                                "proc": p,
                                "obj_type": str(args[0]).lower() if len(args) > 0 else "",
                                "obj_ref": str(args[1]).lower() if len(args) > 1 else "",
                                "event_name": str(args[2]).lower() if len(args) > 2 else "",
                            })
            elif k == "report":
                self.reports[low] = o
            elif k == "query":
                self.queries[low] = o

    def _sql_type(self, ftype: dict) -> str:
        base = (ftype or {}).get("base", "text")
        if base in ("integer", "biginteger", "boolean", "enum"):
            return "INTEGER"
        if base == "decimal":
            return "REAL"
        return "TEXT"

    def _sql_default(self, ftype: dict) -> str:
        base = (ftype or {}).get("base", "text")
        if base in ("integer", "biginteger", "boolean", "enum"):
            return "0"
        if base == "decimal":
            return "0.0"
        return "''"

    def _sync_schema_to_conn(self, conn: sqlite3.Connection):
        for o in self.tables.values():
            flds = [f for f in o["fields"] if f["kind"] == "field"]
            if not flds:
                continue
            pks = o["keys"][0]["fields"] if o["keys"] else [flds[0]["name"]]
            col_defs = [
                f'"{f["name"]}" {self._sql_type(f["type"])} NOT NULL DEFAULT {self._sql_default(f["type"])}'
                for f in flds
            ]
            pk_sql = ", ".join(f'"{c}"' for c in pks)
            col_defs.append(f"PRIMARY KEY ({pk_sql})")
            conn.execute(f'CREATE TABLE IF NOT EXISTS "{o["name"]}" ({", ".join(col_defs)})')

        for ext in self.table_extensions:
            base_name = ext.get("extends") or ""
            actual = self._find_sql_table(conn, base_name)
            if not actual:
                continue
            existing = {r[1].lower() for r in conn.execute(f'PRAGMA table_info("{actual}")').fetchall()}
            for f in ext["fields"]:
                if f["kind"] == "field" and f["name"].lower() not in existing:
                    conn.execute(
                        f'ALTER TABLE "{actual}" ADD COLUMN "{f["name"]}" {self._sql_type(f["type"])} NOT NULL DEFAULT {self._sql_default(f["type"])}'
                    )
                    existing.add(f["name"].lower())
        conn.commit()

    def _find_sql_table(self, conn: sqlite3.Connection, name: str) -> str | None:
        low = name.lower()
        for (tname,) in conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchall():
            if tname.lower() == low:
                return tname
        return None

    def _init_sqlite_tables(self):
        need_db = self.db_path.exists() or bool(self.tables) or bool(self.table_extensions)
        if not need_db:
            return
        conn = self.get_db(False)
        self._sync_schema_to_conn(conn)
        self._refresh_schemas()

    def _refresh_schemas(self):
        if not self.db_path.exists() and self._conn is None:
            return
        conn = self.get_db(False)
        self.table_schemas.clear()
        for (tname,) in conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchall():
            info = conn.execute(f'PRAGMA table_info("{tname}")').fetchall()
            cols = [r[1] for r in info]
            pks = [r[1] for r in sorted([r for r in info if r[5] > 0], key=lambda x: x[5])]
            types: dict[str, dict] = {}
            for r in info:
                cname, stype = r[1], (r[2] or "TEXT").upper()
                if "INT" in stype:
                    types[cname] = {"base": "integer"}
                elif "REAL" in stype or "DEC" in stype or "NUM" in stype or "FLOA" in stype:
                    types[cname] = {"base": "decimal"}
                elif "BOOL" in stype:
                    types[cname] = {"base": "boolean"}
                else:
                    types[cname] = {"base": "text"}
            # Sobrescribir con tipos AL exactos si la tabla o extensión está en el código
            low = tname.lower()
            if low in self.tables:
                for f in self.tables[low]["fields"]:
                    if f["kind"] == "field" and f["type"]:
                        types[f["name"]] = f["type"]
                if self.tables[low]["keys"]:
                    pks = list(self.tables[low]["keys"][0]["fields"])
            for ext in self.table_extensions:
                if (ext.get("extends") or "").lower() == low:
                    for f in ext["fields"]:
                        if f["kind"] == "field" and f["type"]:
                            types[f["name"]] = f["type"]
            self.table_schemas[low] = {
                "name": tname,
                "cols": cols,
                "col_map": {c.lower(): c for c in cols},
                "pk": pks,
                "types": types,
            }

    def resolve_table_name(self, name: str) -> str:
        low = name.lower()
        if low in self.table_schemas:
            return self.table_schemas[low]["name"]
        if low in self.tables:
            self._init_sqlite_tables()
            if low in self.table_schemas:
                return self.table_schemas[low]["name"]
        raise ALError(
            "TableNotFound",
            f'La tabla "{name}" no existe en este entorno.',
            None,
            "Define la tabla con `table 50100 \"...\" { ... }` o comprueba el nombre exacto en la pestaña Archivos y API.",
        )

    def get_table_schema(self, name: str) -> dict:
        low = name.lower()
        if low not in self.table_schemas:
            self._refresh_schemas()
        if low not in self.table_schemas:
            raise ALError("TableNotFound", f'No se encontró el esquema de la tabla "{name}".')
        return self.table_schemas[low]

    def resolve_enum_member(self, enum_name: str, member: str) -> ALEnumVal | None:
        eo = self.enums.get(enum_name.lower())
        if not eo:
            return None
        for v in eo["values"]:
            if v["name"].lower() == member.lower():
                return ALEnumVal(eo["name"], v["name"], int(v["id"]))
        return None

    def resolve_enum_ordinal(self, enum_name: str, ordinal: int) -> ALEnumVal | None:
        eo = self.enums.get(enum_name.lower())
        if not eo:
            return None
        for v in eo["values"]:
            if int(v["id"]) == ordinal:
                return ALEnumVal(eo["name"], v["name"], int(v["id"]))
        return None

    def make_default(self, vtype: dict | None) -> Any:
        if not vtype:
            return None
        b = vtype.get("base", "")
        if b in ("integer", "biginteger", "byte", "duration"):
            return 0
        if b == "decimal":
            return 0.0
        if b in ("text", "code", "option", "guid", "char"):
            return ""
        if b == "label":
            return vtype.get("default", "")
        if b == "boolean":
            return False
        if b == "date":
            return None
        if b == "enum":
            eo = self.enums.get((vtype.get("target") or "").lower())
            if eo and eo["values"]:
                v0 = eo["values"][0]
                return ALEnumVal(eo["name"], v0["name"], int(v0["id"]))
            return ALEnumVal(vtype.get("target", ""), "", 0)
        if b == "record":
            return ALRecord(self, vtype["target"], temporary=bool(vtype.get("temporary")))
        if b == "codeunit":
            return ALCodeunitRef(vtype["target"])
        if b == "list":
            return ALList(vtype.get("item_type"))
        if b == "dictionary":
            return ALDictionary(vtype.get("key_type"), vtype.get("val_type"))
        if b == "jsonobject":
            return ALJsonObject()
        if b == "jsonarray":
            return ALJsonArray()
        if b == "jsontoken":
            return ALJsonToken()
        if b == "jsonvalue":
            return ALJsonValue()
        if b == "httpclient":
            return ALHttpClient()
        if b == "httpresponsemessage":
            return ALHttpResponse()
        if b == "httpcontent":
            return ALHttpContent()
        if b == "array":
            sz = int(vtype.get("size") or 0)
            return [self.make_default(vtype.get("item_type")) for _ in range(sz)]
        return None

    def _get_cu_globals(self, obj: dict) -> dict[str, Any]:
        low = obj["name"].lower()
        if low not in self.cu_globals:
            g: dict[str, Any] = {}
            for vd in obj.get("vars", []):
                g[vd["name"].lower()] = self.make_default(vd["type"])
            self.cu_globals[low] = g
        return self.cu_globals[low]

    def run_table_trigger(self, rec: ALRecord, trig_name: str):
        trigs = self.table_triggers.get(rec.table_name.lower(), {}).get(trig_name.lower(), [])
        for tr in trigs:
            xrec = copy.copy(rec)
            xrec.values = dict(rec.xvalues)
            env = {"rec": rec, "xrec": xrec}
            for vd in tr.get("vars", []):
                env[vd["name"].lower()] = self.make_default(vd["type"])
            tbl_obj = self.tables.get(rec.table_name.lower())
            self._exec_body(tr["body"], env, {}, tbl_obj, with_stack=[rec])

    def run_field_validate(self, rec: ALRecord, field_name: str):
        col = rec._canon_col(field_name)
        trigs = self.field_triggers.get(rec.table_name.lower(), {}).get(col.lower(), [])
        for tr in trigs:
            xrec = copy.copy(rec)
            xrec.values = dict(rec.xvalues)
            env = {"rec": rec, "xrec": xrec}
            for vd in tr.get("vars", []):
                env[vd["name"].lower()] = self.make_default(vd["type"])
            tbl_obj = self.tables.get(rec.table_name.lower())
            self._exec_body(tr["body"], env, {}, tbl_obj, with_stack=[rec])

    def new_record(self, table_name: str) -> ALRecord:
        return ALRecord(self, table_name)

    def query_sql(self, sql: str, params: tuple = ()) -> list[tuple]:
        conn = self.get_db(False)
        return conn.execute(sql, params).fetchall()

    def run_default_entrypoint(self):
        # Ejecuta OnRun() de las codeunits que lo definan (si hay varias, todas en orden o la primera con OnRun)
        ran = False
        for o in self.objects:
            if o["kind"] == "codeunit" and "onrun" in o["triggers"]:
                self.run_codeunit(o["name"])
                ran = True
        if not ran and self.objects:
            # Si solo hay objetos declarativos (table/page/enum/tableextension/pageextension), mostrar resumen limpio
            for o in self.objects:
                ext = f' extends "{o["extends"]}"' if o.get("extends") else ""
                oid = f' {o["id"]}' if o.get("id") is not None else ""
                extra = ""
                if o["kind"] in ("table", "tableextension"):
                    fcount = len([f for f in o["fields"] if f["kind"] == "field"])
                    extra = f" ({fcount} campo(s))"
                elif o["kind"] == "enum":
                    extra = f" ({len(o['values'])} valor(es))"
                elif o["kind"] in ("page", "pageextension"):
                    ptype = o["properties"].get("pagetype", "")
                    extra = f" (PageType={ptype})" if ptype else ""
                self.stdout_lines.append(f'Objeto validado: {o["kind"]}{oid} "{o["name"]}"{ext}{extra}')

    def run_codeunit(self, name: str):
        cu = self.codeunits.get(name.lower())
        if not cu:
            raise ALError("RuntimeError", f'Codeunit "{name}" no encontrada.')
        tr = cu["triggers"].get("onrun")
        if not tr:
            return
        g = self._get_cu_globals(cu)
        env: dict[str, Any] = {}
        for vd in tr.get("vars", []):
            env[vd["name"].lower()] = self.make_default(vd["type"])
        self._exec_body(tr["body"], env, g, cu, with_stack=[])
        self.last_locals = {k: v for k, v in env.items()}

    def call(self, codeunit_name: str, proc_name: str, *args: Any) -> Any:
        cu = self.codeunits.get(codeunit_name.lower())
        if not cu:
            # Permitir buscar en la única codeunit si codeunit_name está vacío
            if not codeunit_name and self.codeunits:
                cu = next(iter(self.codeunits.values()))
            else:
                raise ALError("RuntimeError", f'Codeunit "{codeunit_name}" no encontrada.')
        proc = self._find_proc(cu, proc_name)
        if not proc:
            raise ALError("RuntimeError", f'Procedimiento "{proc_name}" no encontrado en codeunit "{cu["name"]}".')
        val_list = list(args)
        ret, _ = self._invoke_proc(cu, proc, val_list, line=None)
        return ret

    def call_with_refs(self, codeunit_name: str, proc_name: str, *args: Any) -> tuple[Any, list[Any]]:
        cu = self.codeunits.get(codeunit_name.lower())
        if not cu:
            raise ALError("RuntimeError", f'Codeunit "{codeunit_name}" no encontrada.')
        proc = self._find_proc(cu, proc_name)
        if not proc:
            raise ALError("RuntimeError", f'Procedimiento "{proc_name}" no encontrado en "{cu["name"]}".')
        return self._invoke_proc(cu, proc, list(args), line=None)

    def _find_proc(self, obj: dict | None, name: str) -> dict | None:
        if not obj:
            return None
        low = name.lower()
        for p in obj.get("procedures", []):
            if p["name"].lower() == low:
                return p
        return None

    def _is_event_publisher(self, proc: dict) -> bool:
        return any(a["name"].lower() in ("integrationevent", "businessevent") for a in proc.get("attributes", []))

    def _coerce_type(self, vtype: dict | None, val: Any) -> Any:
        if not vtype:
            return val
        b = vtype.get("base", "")
        if b == "code" and val is not None:
            s = str(val).upper()
            ln = vtype.get("length")
            return s[:ln] if isinstance(ln, int) else s
        if b == "decimal" and isinstance(val, int) and not isinstance(val, bool):
            return float(val)
        return val

    def _invoke_proc(self, obj: dict, proc: dict, arg_vals: list[Any], line: int | None) -> tuple[Any, list[Any]]:
        params = proc["params"]
        if len(arg_vals) != len(params):
            raise ALError(
                "ArgumentError",
                f'"{proc["name"]}" espera {len(params)} parámetro(s) y recibió {len(arg_vals)}.',
                line,
            )

        # Disparar EventSubscribers si es IntegrationEvent / BusinessEvent
        if self._is_event_publisher(proc):
            pub_name = obj["name"].lower()
            pub_kind = obj["kind"].lower()
            ev_name = proc["name"].lower()
            for sub in self.subscribers:
                if sub["event_name"] != ev_name:
                    continue
                if sub["obj_type"] and not sub["obj_type"].endswith(f"::{pub_kind}") and sub["obj_type"] != pub_kind:
                    continue
                ref = sub["obj_ref"]
                if ref and not (ref == pub_name or ref.endswith(f"::{pub_name}") or ref == str(obj.get("id", ""))):
                    continue
                _, updated = self._invoke_proc(sub["codeunit"], sub["proc"], list(arg_vals), line=line)
                for idx, p in enumerate(params):
                    if p["by_ref"] and idx < len(updated):
                        arg_vals[idx] = updated[idx]
            return None, arg_vals

        g = self._get_cu_globals(obj) if obj["kind"] == "codeunit" else {}
        env: dict[str, Any] = {}
        type_map: dict[str, dict] = {}
        for p, v in zip(params, arg_vals):
            plow = p["name"].lower()
            type_map[plow] = p["type"]
            env[plow] = self._coerce_type(p["type"], v)
        for vd in proc.get("vars", []):
            vlow = vd["name"].lower()
            type_map[vlow] = vd["type"]
            env[vlow] = self.make_default(vd["type"])
        if proc.get("return_name"):
            rlow = proc["return_name"].lower()
            type_map[rlow] = proc["return_type"]
            env[rlow] = self.make_default(proc["return_type"])

        ret_val = self.make_default(proc["return_type"]) if proc.get("return_type") else None
        try:
            self._exec_body(proc["body"], env, g, obj, with_stack=[], type_map=type_map)
            if proc.get("return_name"):
                ret_val = env.get(proc["return_name"].lower())
        except _ALExit as ex:
            if ex.has_value:
                ret_val = self._coerce_type(proc.get("return_type"), ex.value)
            elif proc.get("return_name"):
                ret_val = env.get(proc["return_name"].lower())

        out_args = [env[p["name"].lower()] for p in params]
        return ret_val, out_args

    def _tick(self, line: int | None):
        self.steps += 1
        if self.steps > self.max_steps:
            raise ALError(
                "TimeoutError",
                "El código AL superó el límite máximo de pasos y se detuvo automáticamente.",
                line,
                "Revisa si olvidaste llamar a `until Rec.Next() = 0;` o si tienes un bucle `while`/`repeat` infinito.",
            )

    def _exec_body(self, stmt: dict, env: dict, glob: dict, obj: dict | None, with_stack: list, type_map: dict | None = None):
        self._tick(stmt.get("line"))
        op = stmt["op"]
        if op == "block":
            for s in stmt["stmts"]:
                self._exec_body(s, env, glob, obj, with_stack, type_map)
        elif op == "if":
            cond = self._eval(stmt["cond"], env, glob, obj, with_stack)
            if bool(cond):
                self._exec_body(stmt["then"], env, glob, obj, with_stack, type_map)
            elif stmt["else"] is not None:
                self._exec_body(stmt["else"], env, glob, obj, with_stack, type_map)
        elif op == "case":
            val = self._eval(stmt["expr"], env, glob, obj, with_stack)
            matched = False
            for patterns, body in stmt["arms"]:
                for pat in patterns:
                    if pat[0] == "val":
                        pv = self._eval(pat[1], env, glob, obj, with_stack)
                        if self._al_eq(val, pv):
                            matched = True
                            break
                    else:
                        lo = self._eval(pat[1], env, glob, obj, with_stack)
                        hi = self._eval(pat[2], env, glob, obj, with_stack)
                        if self._al_cmp(val, lo) >= 0 and self._al_cmp(val, hi) <= 0:
                            matched = True
                            break
                if matched:
                    self._exec_body(body, env, glob, obj, with_stack, type_map)
                    break
            if not matched and stmt["else"] is not None:
                self._exec_body(stmt["else"], env, glob, obj, with_stack, type_map)
        elif op == "for":
            vlow = stmt["var"].lower()
            start = int(self._eval(stmt["start"], env, glob, obj, with_stack))
            stop = int(self._eval(stmt["stop"], env, glob, obj, with_stack))
            step = stmt["dir"]
            i = start
            while (i <= stop) if step > 0 else (i >= stop):
                self._tick(stmt["line"])
                self._assign_var(vlow, i, env, glob, with_stack, type_map, stmt["line"])
                self._exec_body(stmt["body"], env, glob, obj, with_stack, type_map)
                i += step
        elif op == "foreach":
            vlow = stmt["var"].lower()
            it = self._eval(stmt["iter"], env, glob, obj, with_stack)
            seq: list[Any]
            if isinstance(it, ALList):
                seq = list(it.items)
            elif isinstance(it, ALJsonArray):
                seq = [ALJsonToken(x) for x in it.data]
            elif isinstance(it, list):
                seq = list(it)
            elif isinstance(it, str):
                seq = list(it)
            else:
                raise ALError("TypeError", "Solo se puede recorrer con `foreach` un `List of [T]` o `JsonArray`.", stmt["line"])
            for item in seq:
                self._tick(stmt["line"])
                self._assign_var(vlow, item, env, glob, with_stack, type_map, stmt["line"])
                self._exec_body(stmt["body"], env, glob, obj, with_stack, type_map)
        elif op == "while":
            while bool(self._eval(stmt["cond"], env, glob, obj, with_stack)):
                self._tick(stmt["line"])
                self._exec_body(stmt["body"], env, glob, obj, with_stack, type_map)
        elif op == "repeat":
            while True:
                self._tick(stmt["line"])
                for s in stmt["stmts"]:
                    self._exec_body(s, env, glob, obj, with_stack, type_map)
                if bool(self._eval(stmt["cond"], env, glob, obj, with_stack)):
                    break
        elif op == "with":
            tgt = self._eval(stmt["target"], env, glob, obj, with_stack)
            with_stack.append(tgt)
            try:
                self._exec_body(stmt["body"], env, glob, obj, with_stack, type_map)
            finally:
                with_stack.pop()
        elif op == "exit":
            val = self._eval(stmt["val"], env, glob, obj, with_stack) if stmt["has_val"] else None
            raise _ALExit(stmt["has_val"], val)
        elif op == "assign":
            rhs = self._eval(stmt["value"], env, glob, obj, with_stack)
            aop = stmt["assign_op"]
            if aop != ":=":
                cur_val = self._eval(stmt["target"], env, glob, obj, with_stack)
                if aop == "+=":
                    rhs = (str(cur_val) + str(rhs)) if isinstance(cur_val, str) else cur_val + rhs
                elif aop == "-=":
                    rhs = cur_val - rhs
                elif aop == "*=":
                    rhs = cur_val * rhs
                elif aop == "/=":
                    if rhs == 0:
                        raise ALError("DivideByZeroError", "No se puede dividir entre cero.", stmt["line"])
                    rhs = cur_val / rhs
            self._assign_lvalue(stmt["target"], rhs, env, glob, obj, with_stack, type_map, stmt["line"])
        elif op == "expr":
            self._eval(stmt["expr"], env, glob, obj, with_stack, as_statement=True)

    def _assign_var(self, low: str, val: Any, env: dict, glob: dict, with_stack: list, type_map: dict | None, line: int | None):
        if low in env:
            if type_map and low in type_map:
                val = self._coerce_type(type_map[low], val)
            env[low] = val
            return
        if low in glob:
            glob[low] = val
            return
        for w in reversed(with_stack):
            if isinstance(w, ALRecord) and low in w.schema["col_map"]:
                w.set_field(low, val, line)
                return
        env[low] = val

    def _assign_lvalue(self, target: dict, val: Any, env: dict, glob: dict, obj: dict | None, with_stack: list, type_map: dict | None, line: int | None):
        ek = target["e"]
        if ek == "var":
            self._assign_var(target["name"].lower(), val, env, glob, with_stack, type_map, line)
        elif ek == "attr":
            base = self._eval(target["obj"], env, glob, obj, with_stack)
            if isinstance(base, ALRecord):
                base.set_field(target["attr"], val, line)
            else:
                raise ALError("TypeError", f"No se puede asignar el campo `{target['attr']}` sobre este tipo.", line)
        elif ek == "index":
            arr = self._eval(target["obj"], env, glob, obj, with_stack)
            idx = int(self._eval(target["idx"], env, glob, obj, with_stack))
            if isinstance(arr, list):
                if 1 <= idx <= len(arr):
                    arr[idx - 1] = val
                else:
                    raise ALError("IndexError", f"Índice {idx} fuera de rango (1..{len(arr)}).", line)
            else:
                raise ALError("TypeError", "Indexación no soportada sobre este tipo.", line)
        else:
            raise ALError("SyntaxError", "El lado izquierdo de `:=` debe ser una variable o campo.", line)

    def _al_eq(self, a: Any, b: Any) -> bool:
        if isinstance(a, ALEnumVal) or isinstance(b, ALEnumVal):
            return a == b
        if isinstance(a, bool) or isinstance(b, bool):
            return bool(a) == bool(b)
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            return abs(float(a) - float(b)) < 1e-9
        return a == b

    def _al_cmp(self, a: Any, b: Any) -> int:
        if isinstance(a, ALEnumVal):
            a = a.ordinal
        if isinstance(b, ALEnumVal):
            b = b.ordinal
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            return -1 if a < b else (1 if a > b else 0)
        if isinstance(a, datetime.date) and isinstance(b, datetime.date):
            return -1 if a < b else (1 if a > b else 0)
        sa, sb = str(a), str(b)
        return -1 if sa < sb else (1 if sa > sb else 0)

    def _eval(self, node: dict, env: dict, glob: dict, obj: dict | None, with_stack: list, as_statement: bool = False) -> Any:
        ek = node["e"]
        ln = node.get("line")
        if ek == "lit":
            return node["val"]
        if ek == "var":
            low = node["name"].lower()
            if low in env:
                return env[low]
            if low in glob:
                return glob[low]
            for w in reversed(with_stack):
                if isinstance(w, ALRecord) and low in w.schema["col_map"]:
                    return w.get_field(low, ln)
            # Enum o constante implícita
            if low in self.enums:
                return ("__enum__", self.enums[low]["name"])
            if low in ("database", "codeunit", "page", "enum", "objecttype"):
                return ("__ns__", low)
            # Llamada sin paréntesis a procedimiento o builtin (estilo AL: `Rec.Init;`)
            p = self._find_proc(obj, node["name"])
            if p and len(p["params"]) == 0:
                ret, _ = self._invoke_proc(obj, p, [], ln)
                return ret
            if low == "today":
                return datetime.date.today()
            if low == "createguid":
                return "{" + str(uuid.uuid4()).upper() + "}"
            raise ALError(
                "NameError",
                f"Identificador no declarado: `{node['name']}`.",
                ln,
                "Declara la variable en la sección `var` antes de `begin` o revisa la ortografía.",
            )
        if ek == "unary":
            x = self._eval(node["x"], env, glob, obj, with_stack)
            if node["op"] == "not":
                return not bool(x)
            return -x if node["op"] == "-" else +x
        if ek == "bin":
            op = node["op"]
            if op == "and":
                return bool(self._eval(node["l"], env, glob, obj, with_stack)) and bool(self._eval(node["r"], env, glob, obj, with_stack))
            if op == "or":
                return bool(self._eval(node["l"], env, glob, obj, with_stack)) or bool(self._eval(node["r"], env, glob, obj, with_stack))
            if op == "xor":
                return bool(self._eval(node["l"], env, glob, obj, with_stack)) ^ bool(self._eval(node["r"], env, glob, obj, with_stack))
            l = self._eval(node["l"], env, glob, obj, with_stack)
            r = self._eval(node["r"], env, glob, obj, with_stack)
            if op == "+":
                if isinstance(l, str) or isinstance(r, str):
                    return al_format(l) + al_format(r)
                return l + r
            if op == "-":
                if isinstance(l, datetime.date) and isinstance(r, datetime.date):
                    return (l - r).days
                return l - r
            if op == "*":
                return l * r
            if op == "/":
                if r == 0:
                    raise ALError("DivideByZeroError", "No se puede dividir entre cero.", ln)
                return float(l) / float(r)
            if op == "div":
                if r == 0:
                    raise ALError("DivideByZeroError", "No se puede dividir entre cero (`div`).", ln)
                return int(l) // int(r)
            if op == "mod":
                if r == 0:
                    raise ALError("DivideByZeroError", "No se puede calcular `mod` entre cero.", ln)
                return int(l) % int(r)
            if op == "=":
                return self._al_eq(l, r)
            if op == "<>":
                return not self._al_eq(l, r)
            c = self._al_cmp(l, r)
            return {"<": c < 0, "<=": c <= 0, ">": c > 0, ">=": c >= 0}[op]
        if ek == "in":
            val = self._eval(node["l"], env, glob, obj, with_stack)
            for item in node["set"]:
                if item[0] == "val":
                    if self._al_eq(val, self._eval(item[1], env, glob, obj, with_stack)):
                        return True
                else:
                    lo = self._eval(item[1], env, glob, obj, with_stack)
                    hi = self._eval(item[2], env, glob, obj, with_stack)
                    if self._al_cmp(val, lo) >= 0 and self._al_cmp(val, hi) <= 0:
                        return True
            return False
        if ek == "scope":
            base = self._eval(node["obj"], env, glob, obj, with_stack)
            mem = node["member"]
            if isinstance(base, tuple) and base[0] == "__enum__":
                ev = self.resolve_enum_member(base[1], mem)
                if ev is None:
                    raise ALError("EnumError", f'El valor "{mem}" no existe en el enum "{base[1]}".', ln)
                return ev
            if isinstance(base, ALEnumVal):
                ev = self.resolve_enum_member(base.enum_name, mem)
                if ev is None:
                    raise ALError("EnumError", f'El valor "{mem}" no existe en el enum "{base.enum_name}".', ln)
                return ev
            if isinstance(base, tuple) and base[0] == "__ns__":
                if base[1] == "enum":
                    return ("__enum__", mem)
                return mem
            raise ALError("NameError", f"No se pudo resolver `::{mem}`.", ln)
        if ek == "attr":
            base = self._eval(node["obj"], env, glob, obj, with_stack)
            if isinstance(base, ALRecord):
                return base.get_field(node["attr"], ln)
            raise ALError("TypeError", f"No se puede leer la propiedad `{node['attr']}`.", ln)
        if ek == "index":
            arr = self._eval(node["obj"], env, glob, obj, with_stack)
            idx = int(self._eval(node["idx"], env, glob, obj, with_stack))
            if isinstance(arr, str):
                if 1 <= idx <= len(arr):
                    return arr[idx - 1]
                raise ALError("IndexError", f"Índice {idx} fuera de rango para texto de longitud {len(arr)} (en AL es 1-based).", ln)
            if isinstance(arr, list):
                if 1 <= idx <= len(arr):
                    return arr[idx - 1]
                raise ALError("IndexError", f"Índice {idx} fuera de rango (1..{len(arr)}).", ln)
            raise ALError("TypeError", "Operador `[...]` no soportado sobre este tipo.", ln)
        if ek == "call":
            return self._eval_call(node, env, glob, obj, with_stack, as_statement)
        raise ALError("RuntimeError", f"Nodo de expresión no soportado: {ek}", ln)

    def _field_name_arg(self, arg_node: dict) -> str:
        if arg_node["e"] == "var":
            return arg_node["name"]
        if arg_node["e"] == "attr":
            return arg_node["attr"]
        if arg_node["e"] == "lit" and isinstance(arg_node["val"], str):
            return arg_node["val"]
        raise ALError("SyntaxError", "Se esperaba el nombre de un campo de la tabla.", arg_node.get("line"))

    def _eval_call(self, node: dict, env: dict, glob: dict, obj: dict | None, with_stack: list, as_statement: bool) -> Any:
        fn = node["fn"]
        arg_nodes = node["args"]
        ln = node.get("line")

        # Método sobre objeto: obj.Metodo(...)
        if fn["e"] == "attr":
            target = self._eval(fn["obj"], env, glob, obj, with_stack)
            mlow = fn["attr"].lower()
            if isinstance(target, ALRecord):
                return self._call_record_method(target, mlow, arg_nodes, env, glob, obj, with_stack, as_statement, ln)
            if isinstance(target, ALCodeunitRef):
                cu = self.codeunits.get(target.name.lower())
                if not cu:
                    raise ALError("RuntimeError", f'Codeunit "{target.name}" no encontrada.', ln)
                if mlow == "run":
                    self.run_codeunit(cu["name"])
                    return True
                proc = self._find_proc(cu, fn["attr"])
                if not proc:
                    raise ALError("RuntimeError", f'El procedimiento "{fn["attr"]}" no existe en codeunit "{cu["name"]}".', ln)
                vals = [self._eval(a, env, glob, obj, with_stack) for a in arg_nodes]
                ret, out_vals = self._invoke_proc(cu, proc, vals, ln)
                for p, an, ov in zip(proc["params"], arg_nodes, out_vals):
                    if p["by_ref"]:
                        self._assign_lvalue(an, ov, env, glob, obj, with_stack, None, ln)
                return ret
            if isinstance(target, ALList):
                return self._call_list_method(target, mlow, arg_nodes, env, glob, obj, with_stack, ln)
            if isinstance(target, ALDictionary):
                return self._call_dict_method(target, mlow, arg_nodes, env, glob, obj, with_stack, ln)
            if isinstance(target, ALJsonObject):
                return self._call_jobj_method(target, mlow, arg_nodes, env, glob, obj, with_stack, ln)
            if isinstance(target, ALJsonArray):
                return self._call_jarr_method(target, mlow, arg_nodes, env, glob, obj, with_stack, ln)
            if isinstance(target, ALJsonToken):
                return self._call_jtok_method(target, mlow, ln)
            if isinstance(target, ALJsonValue):
                return self._call_jval_method(target, mlow, ln)
            if isinstance(target, ALHttpClient):
                return self._call_http_method(target, mlow, arg_nodes, env, glob, obj, with_stack, ln)
            if isinstance(target, ALHttpResponse):
                if mlow == "issuccessstatuscode":
                    return 200 <= target.status < 300
                if mlow == "httpstatuscode":
                    return target.status
                if mlow == "content":
                    return target._content
                raise ALError("MethodError", f"Método desconocido en HttpResponseMessage: `{fn['attr']}`.", ln)
            if isinstance(target, ALHttpContent):
                if mlow == "readas":
                    if arg_nodes:
                        self._assign_lvalue(arg_nodes[0], target.text, env, glob, obj, with_stack, None, ln)
                    return True
                if mlow == "writefrom":
                    target.text = str(self._eval(arg_nodes[0], env, glob, obj, with_stack)) if arg_nodes else ""
                    return True
                raise ALError("MethodError", f"Método desconocido en HttpContent: `{fn['attr']}`.", ln)
            if isinstance(target, str):
                vals = [self._eval(a, env, glob, obj, with_stack) for a in arg_nodes]
                if mlow == "toupper": return target.upper()
                if mlow == "tolower": return target.lower()
                if mlow == "trim": return target.strip()
                if mlow == "trimstart": return target.lstrip()
                if mlow == "trimend": return target.rstrip()
                if mlow == "contains": return str(vals[0]) in target
                if mlow == "startswith": return target.startswith(str(vals[0]))
                if mlow == "endswith": return target.endswith(str(vals[0]))
                if mlow == "replace": return target.replace(str(vals[0]), str(vals[1]))
                if mlow == "substring":
                    st = int(vals[0]) - 1
                    return target[st:st + int(vals[1])] if len(vals) > 1 else target[st:]
                if mlow == "split":
                    out = ALList({"base": "text"})
                    out.items = target.split(str(vals[0]))
                    return out
                if mlow == "indexof":
                    idx = target.find(str(vals[0]))
                    return idx + 1 if idx >= 0 else 0
            if isinstance(target, ALEnumVal):
                if mlow == "asinteger":
                    return target.ordinal
            raise ALError("MethodError", f"No se encontró el método `{fn['attr']}`.", ln)

        # Llamada directa: procedimiento local o builtin AL
        if fn["e"] == "var":
            fname = fn["name"]
            flow = fname.lower()

            # Procedimiento del objeto actual
            proc = self._find_proc(obj, fname)
            if proc:
                vals = [self._eval(a, env, glob, obj, with_stack) for a in arg_nodes]
                ret, out_vals = self._invoke_proc(obj, proc, vals, ln)
                for p, an, ov in zip(proc["params"], arg_nodes, out_vals):
                    if p["by_ref"]:
                        self._assign_lvalue(an, ov, env, glob, obj, with_stack, None, ln)
                return ret

            # Builtins con parámetro var o nombre de campo
            if flow == "clear":
                if not arg_nodes:
                    return None
                cur_v = self._eval(arg_nodes[0], env, glob, obj, with_stack)
                if isinstance(cur_v, ALRecord):
                    cur_v.reset()
                    cur_v.init_defaults()
                elif isinstance(cur_v, ALList):
                    cur_v.items.clear()
                elif isinstance(cur_v, ALDictionary):
                    cur_v.data.clear()
                elif isinstance(cur_v, bool):
                    self._assign_lvalue(arg_nodes[0], False, env, glob, obj, with_stack, None, ln)
                elif isinstance(cur_v, int):
                    self._assign_lvalue(arg_nodes[0], 0, env, glob, obj, with_stack, None, ln)
                elif isinstance(cur_v, float):
                    self._assign_lvalue(arg_nodes[0], 0.0, env, glob, obj, with_stack, None, ln)
                elif isinstance(cur_v, str):
                    self._assign_lvalue(arg_nodes[0], "", env, glob, obj, with_stack, None, ln)
                return None

            if flow == "evaluate":
                if len(arg_nodes) < 2:
                    raise ALError("ArgumentError", "`Evaluate(var Destino, Texto)` requiere 2 argumentos.", ln)
                cur_t = self._eval(arg_nodes[0], env, glob, obj, with_stack)
                raw_s = str(self._eval(arg_nodes[1], env, glob, obj, with_stack)).strip()
                try:
                    if isinstance(cur_t, bool):
                        low = raw_s.lower()
                        if low in ("true", "yes", "sí", "si", "1"):
                            parsed: Any = True
                        elif low in ("false", "no", "0"):
                            parsed = False
                        else:
                            return False
                    elif isinstance(cur_t, int):
                        parsed = int(raw_s)
                    elif isinstance(cur_t, float):
                        parsed = float(raw_s.replace(",", "."))
                    else:
                        parsed = raw_s
                    self._assign_lvalue(arg_nodes[0], parsed, env, glob, obj, with_stack, None, ln)
                    return True
                except ValueError:
                    return False

            if flow in ("testfield", "validate") and with_stack and isinstance(with_stack[-1], ALRecord):
                return self._call_record_method(with_stack[-1], flow, arg_nodes, env, glob, obj, with_stack, as_statement, ln)

            vals = [self._eval(a, env, glob, obj, with_stack) for a in arg_nodes]
            if flow == "strsubstno":
                return self._subst(str(vals[0]) if vals else "", vals[1:])
            if flow == "message":
                txt = self._subst(str(vals[0]) if vals else "", vals[1:])
                self.messages.append(txt)
                self.stdout_lines.append(txt)
                return None
            if flow == "error":
                txt = self._subst(str(vals[0]) if vals else "Error de validación AL.", vals[1:])
                raise ALError("ALError", txt, ln, "Se lanzó un `Error(...)` desde el código AL.")
            if flow == "confirm":
                return bool(vals[1]) if len(vals) > 1 else True
            if flow == "format":
                return al_format(vals[0]) if vals else ""
            if flow == "round":
                num = float(vals[0])
                prec = float(vals[1]) if len(vals) > 1 else 0.01
                dire = str(vals[2]) if len(vals) > 2 else "="
                return al_round(num, prec, dire)
            if flow == "abs":
                return abs(vals[0])
            if flow == "power":
                return math.pow(float(vals[0]), float(vals[1]))
            if flow == "strlen":
                return len(str(vals[0]))
            if flow == "uppercase":
                return str(vals[0]).upper()
            if flow == "lowercase":
                return str(vals[0]).lower()
            if flow == "copystr":
                s = str(vals[0])
                pos = int(vals[1])
                st = max(0, pos - 1) if pos > 0 else max(0, len(s) + pos)
                if len(vals) >= 3:
                    return s[st:st + max(0, int(vals[2]))]
                return s[st:]
            if flow == "strpos":
                idx = str(vals[0]).find(str(vals[1]))
                return idx + 1 if idx >= 0 else 0
            if flow == "delchr":
                s = str(vals[0])
                where = str(vals[1]) if len(vals) > 1 else "<>"
                which = str(vals[2]) if len(vals) > 2 else " "
                if "=" in where:
                    for ch in which:
                        s = s.replace(ch, "")
                else:
                    if "<" in where:
                        s = s.lstrip(which)
                    if ">" in where:
                        s = s.rstrip(which)
                return s
            if flow == "padstr":
                s = str(vals[0])
                ln_t = int(vals[1])
                ch = str(vals[2])[0] if len(vals) > 2 and str(vals[2]) else " "
                return s[:ln_t] if len(s) >= ln_t else s + ch * (ln_t - len(s))
            if flow == "incstr":
                return al_inc_str(str(vals[0]))
            if flow == "convertstr":
                s, fr, to = str(vals[0]), str(vals[1]), str(vals[2])
                tbl = str.maketrans(fr[:len(to)], to[:len(fr)])
                return s.translate(tbl)
            if flow == "today":
                return datetime.date.today()
            if flow == "dmy2date":
                return datetime.date(int(vals[2]), int(vals[1]), int(vals[0]))
            if flow == "date2dmy":
                d = vals[0]
                w = int(vals[1])
                if not isinstance(d, datetime.date):
                    return 0
                return {1: d.day, 2: d.month, 3: d.year}.get(w, 0)
            if flow == "calcdate":
                expr = str(vals[0]).strip().strip("<>").upper()
                base_d = vals[1] if len(vals) > 1 and isinstance(vals[1], datetime.date) else datetime.date.today()
                m = re.fullmatch(r"([+-]?)(\d+)([DWMY])", expr)
                if m:
                    sign = -1 if m.group(1) == "-" else 1
                    qty = int(m.group(2)) * sign
                    unit = m.group(3)
                    if unit == "D":
                        return base_d + datetime.timedelta(days=qty)
                    if unit == "W":
                        return base_d + datetime.timedelta(weeks=qty)
                    if unit == "M":
                        return base_d + datetime.timedelta(days=qty * 30)
                    if unit == "Y":
                        return base_d.replace(year=base_d.year + qty)
                return base_d
            if flow == "createguid":
                return "{" + str(uuid.uuid4()).upper() + "}"
            if flow == "maxstrlen":
                return 2048

            raise ALError(
                "NameError",
                f"Procedimiento o función desconocida: `{fname}`.",
                ln,
                "Comprueba el nombre exacto del procedimiento o función integrada de AL.",
            )

        raise ALError("RuntimeError", "Llamada inválida.", ln)

    def _subst(self, fmt: str, args: list[Any]) -> str:
        res = fmt
        for idx, a in enumerate(args, start=1):
            res = res.replace(f"%{idx}", al_format(a))
        return res

    def _call_record_method(self, rec: ALRecord, m: str, arg_nodes: list[dict], env, glob, obj, with_stack, as_statement: bool, ln):
        if m == "init":
            rec.init_defaults()
            return None
        if m == "reset":
            rec.reset()
            return None
        if m == "setrange":
            if not arg_nodes:
                rec.filters.clear()
                return None
            fname = self._field_name_arg(arg_nodes[0])
            vals = [self._eval(a, env, glob, obj, with_stack) for a in arg_nodes[1:]]
            rec.set_range(fname, vals, ln)
            return None
        if m == "setfilter":
            fname = self._field_name_arg(arg_nodes[0])
            fmt = str(self._eval(arg_nodes[1], env, glob, obj, with_stack))
            extras = [self._eval(a, env, glob, obj, with_stack) for a in arg_nodes[2:]]
            rec.set_filter(fname, fmt, extras, ln)
            return None
        if m == "setcurrentkey":
            rec.order_cols = [rec._canon_col(self._field_name_arg(a), ln) for a in arg_nodes]
            return True
        if m == "setascending":
            if len(arg_nodes) >= 2:
                rec.order_cols = [rec._canon_col(self._field_name_arg(arg_nodes[0]), ln)]
                rec.ascending = bool(self._eval(arg_nodes[1], env, glob, obj, with_stack))
            return None
        if m == "findfirst":
            return rec.find_first()
        if m == "findlast":
            return rec.find_last()
        if m == "findset":
            return rec.find_set()
        if m == "find":
            which = str(self._eval(arg_nodes[0], env, glob, obj, with_stack)) if arg_nodes else "-"
            return rec.find_last() if "+" in which else rec.find_first()
        if m == "next":
            steps = int(self._eval(arg_nodes[0], env, glob, obj, with_stack)) if arg_nodes else 1
            return rec.next_row(steps)
        if m == "get":
            vals = [self._eval(a, env, glob, obj, with_stack) for a in arg_nodes]
            ok = rec.get_by_pk(vals, ln)
            if not ok and as_statement:
                raise ALError("RecordNotFound", f'No existe el registro en "{rec.table_name}" con clave {vals}.', ln, "Usa `if Rec.Get(...) then` si el registro puede no existir.")
            return ok
        if m == "insert":
            rt_flag = bool(self._eval(arg_nodes[0], env, glob, obj, with_stack)) if arg_nodes else False
            ok = rec.insert(run_trigger=rt_flag, line=ln)
            if not ok and as_statement:
                raise ALError("DuplicateKeyError", f'Ya existe un registro con esa clave primaria en "{rec.table_name}".', ln, "Comprueba antes con `if not Rec.Get(...) then` o usa `if Rec.Insert() then`.")
            return ok
        if m == "modify":
            rt_flag = bool(self._eval(arg_nodes[0], env, glob, obj, with_stack)) if arg_nodes else False
            return rec.modify(run_trigger=rt_flag, line=ln)
        if m == "modifyall":
            fname = self._field_name_arg(arg_nodes[0])
            new_v = self._eval(arg_nodes[1], env, glob, obj, with_stack)
            rt_flag = bool(self._eval(arg_nodes[2], env, glob, obj, with_stack)) if len(arg_nodes) > 2 else False
            rec.modify_all(fname, new_v, rt_flag, ln)
            return None
        if m == "delete":
            rt_flag = bool(self._eval(arg_nodes[0], env, glob, obj, with_stack)) if arg_nodes else False
            return rec.delete(run_trigger=rt_flag, line=ln)
        if m == "deleteall":
            rt_flag = bool(self._eval(arg_nodes[0], env, glob, obj, with_stack)) if arg_nodes else False
            rec.delete_all(run_trigger=rt_flag, line=ln)
            return None
        if m == "count":
            return rec.count()
        if m == "isempty":
            return rec.is_empty()
        if m == "calcsums":
            fnames = [self._field_name_arg(a) for a in arg_nodes]
            return rec.calc_sums(fnames, ln)
        if m == "validate":
            fname = self._field_name_arg(arg_nodes[0])
            if len(arg_nodes) >= 2:
                val = self._eval(arg_nodes[1], env, glob, obj, with_stack)
                rec.set_field(fname, val, ln)
            self.run_field_validate(rec, fname)
            return None
        if m == "testfield":
            fname = self._field_name_arg(arg_nodes[0])
            if len(arg_nodes) >= 2:
                exp = self._eval(arg_nodes[1], env, glob, obj, with_stack)
                rec.test_field(fname, exp, True, ln)
            else:
                rec.test_field(fname, None, False, ln)
            return None
        if m == "transferfields":
            src = self._eval(arg_nodes[0], env, glob, obj, with_stack)
            if isinstance(src, ALRecord):
                for c in rec.schema["cols"]:
                    if c.lower() in src.schema["col_map"]:
                        rec.values[c] = rec._coerce(c, src.values[src.schema["col_map"][c.lower()]])
            return None
        raise ALError("MethodError", f'Método `Record.{m}` no reconocido.', ln)

    def _call_list_method(self, lst: ALList, m: str, arg_nodes: list[dict], env, glob, obj, with_stack, ln):
        vals = [self._eval(a, env, glob, obj, with_stack) for a in arg_nodes]
        if m == "add":
            lst.items.append(vals[0])
            return None
        if m == "addrange":
            lst.items.extend(vals)
            return None
        if m == "count":
            return len(lst.items)
        if m == "get":
            idx = int(vals[0])
            if 1 <= idx <= len(lst.items):
                if len(arg_nodes) >= 2:
                    self._assign_lvalue(arg_nodes[1], lst.items[idx - 1], env, glob, obj, with_stack, None, ln)
                    return True
                return lst.items[idx - 1]
            if len(arg_nodes) >= 2:
                return False
            raise ALError("IndexError", f"Índice {idx} fuera de rango en List (1..{len(lst.items)}). En AL `List.Get` empieza en 1.", ln)
        if m == "set":
            idx = int(vals[0])
            if 1 <= idx <= len(lst.items):
                lst.items[idx - 1] = vals[1]
                return True
            return False
        if m == "contains":
            return any(self._al_eq(x, vals[0]) for x in lst.items)
        if m == "indexof":
            for i, x in enumerate(lst.items, start=1):
                if self._al_eq(x, vals[0]):
                    return i
            return 0
        if m == "remove":
            for i, x in enumerate(lst.items):
                if self._al_eq(x, vals[0]):
                    lst.items.pop(i)
                    return True
            return False
        if m == "removeat":
            idx = int(vals[0])
            if 1 <= idx <= len(lst.items):
                lst.items.pop(idx - 1)
                return True
            return False
        if m == "reverse":
            lst.items.reverse()
            return None
        raise ALError("MethodError", f"Método `List.{m}` no reconocido.", ln)

    def _call_dict_method(self, d: ALDictionary, m: str, arg_nodes: list[dict], env, glob, obj, with_stack, ln):
        vals = [self._eval(a, env, glob, obj, with_stack) for a in arg_nodes]
        if m == "add":
            if vals[0] in d.data:
                raise ALError("DuplicateKeyError", f"La clave '{vals[0]}' ya existe en el Dictionary. Usa `Set()` para sobrescribir.", ln)
            d.data[vals[0]] = vals[1]
            return None
        if m == "set":
            d.data[vals[0]] = vals[1]
            return None
        if m == "containskey":
            return vals[0] in d.data
        if m == "get":
            k = vals[0]
            if len(arg_nodes) >= 2:
                if k in d.data:
                    self._assign_lvalue(arg_nodes[1], d.data[k], env, glob, obj, with_stack, None, ln)
                    return True
                return False
            if k not in d.data:
                raise ALError("KeyNotFoundError", f"La clave '{k}' no existe en el Dictionary. Usa `ContainsKey()` o `Get(clave, valor)`.", ln)
            return d.data[k]
        if m == "remove":
            return d.data.pop(vals[0], None) is not None
        if m == "keys":
            out = ALList(d.key_type)
            out.items = list(d.data.keys())
            return out
        if m == "values":
            out = ALList(d.val_type)
            out.items = list(d.data.values())
            return out
        if m == "count":
            return len(d.data)
        raise ALError("MethodError", f"Método `Dictionary.{m}` no reconocido.", ln)

    def _unwrap_json(self, v: Any) -> Any:
        if isinstance(v, (ALJsonObject, ALJsonArray, ALJsonToken, ALJsonValue)):
            return v.data
        if isinstance(v, ALEnumVal):
            return v.value_name
        return v

    def _call_jobj_method(self, j: ALJsonObject, m: str, arg_nodes: list[dict], env, glob, obj, with_stack, ln):
        if m == "readfrom":
            raw = str(self._eval(arg_nodes[0], env, glob, obj, with_stack))
            try:
                parsed = json.loads(raw)
                if isinstance(parsed, dict):
                    j.data = parsed
                    return True
                return False
            except json.JSONDecodeError:
                return False
        if m == "get":
            key = str(self._eval(arg_nodes[0], env, glob, obj, with_stack))
            if key in j.data:
                self._assign_lvalue(arg_nodes[1], ALJsonToken(j.data[key]), env, glob, obj, with_stack, None, ln)
                return True
            return False
        if m == "add":
            key = str(self._eval(arg_nodes[0], env, glob, obj, with_stack))
            val = self._unwrap_json(self._eval(arg_nodes[1], env, glob, obj, with_stack))
            j.data[key] = val
            return None
        if m == "replace":
            key = str(self._eval(arg_nodes[0], env, glob, obj, with_stack))
            val = self._unwrap_json(self._eval(arg_nodes[1], env, glob, obj, with_stack))
            j.data[key] = val
            return True
        if m == "contains":
            return str(self._eval(arg_nodes[0], env, glob, obj, with_stack)) in j.data
        if m == "keys":
            out = ALList({"base": "text"})
            out.items = list(j.data.keys())
            return out
        if m == "writeto":
            txt = json.dumps(j.data, ensure_ascii=False)
            self._assign_lvalue(arg_nodes[0], txt, env, glob, obj, with_stack, None, ln)
            return True
        raise ALError("MethodError", f"Método `JsonObject.{m}` no reconocido.", ln)

    def _call_jarr_method(self, ja: ALJsonArray, m: str, arg_nodes: list[dict], env, glob, obj, with_stack, ln):
        if m == "readfrom":
            raw = str(self._eval(arg_nodes[0], env, glob, obj, with_stack))
            try:
                parsed = json.loads(raw)
                if isinstance(parsed, list):
                    ja.data = parsed
                    return True
                return False
            except json.JSONDecodeError:
                return False
        if m == "get":
            idx = int(self._eval(arg_nodes[0], env, glob, obj, with_stack))
            if 0 <= idx < len(ja.data):
                self._assign_lvalue(arg_nodes[1], ALJsonToken(ja.data[idx]), env, glob, obj, with_stack, None, ln)
                return True
            return False
        if m == "add":
            ja.data.append(self._unwrap_json(self._eval(arg_nodes[0], env, glob, obj, with_stack)))
            return None
        if m == "count":
            return len(ja.data)
        if m == "writeto":
            txt = json.dumps(ja.data, ensure_ascii=False)
            self._assign_lvalue(arg_nodes[0], txt, env, glob, obj, with_stack, None, ln)
            return True
        raise ALError("MethodError", f"Método `JsonArray.{m}` no reconocido.", ln)

    def _call_jtok_method(self, jt: ALJsonToken, m: str, ln):
        if m == "asobject":
            if not isinstance(jt.data, dict):
                raise ALError("JsonError", "El JsonToken no contiene un JsonObject.", ln)
            return ALJsonObject(jt.data)
        if m == "asarray":
            if not isinstance(jt.data, list):
                raise ALError("JsonError", "El JsonToken no contiene un JsonArray.", ln)
            return ALJsonArray(jt.data)
        if m == "asvalue":
            return ALJsonValue(jt.data)
        if m == "isobject": return isinstance(jt.data, dict)
        if m == "isarray": return isinstance(jt.data, list)
        if m == "isvalue": return not isinstance(jt.data, (dict, list))
        raise ALError("MethodError", f"Método `JsonToken.{m}` no reconocido.", ln)

    def _call_jval_method(self, jv: ALJsonValue, m: str, ln):
        if m == "astext": return "" if jv.data is None else str(jv.data)
        if m == "asinteger": return int(jv.data)
        if m == "asdecimal": return float(jv.data)
        if m == "asboolean": return bool(jv.data)
        if m == "isnull": return jv.data is None
        raise ALError("MethodError", f"Método `JsonValue.{m}` no reconocido.", ln)

    def _call_http_method(self, client: ALHttpClient, m: str, arg_nodes: list[dict], env, glob, obj, with_stack, ln):
        if m == "get":
            url = str(self._eval(arg_nodes[0], env, glob, obj, with_stack))
            if not (url.startswith("http://127.0.0.1:") or url.startswith("http://localhost:")):
                raise ALError("SecurityError", "Por seguridad, el sandbox AL solo permite peticiones HTTP locales (`http://127.0.0.1:8765/...`).", ln)
            try:
                with urllib.request.urlopen(url, timeout=5) as resp:
                    body = resp.read().decode("utf-8", errors="replace")
                    r_obj = ALHttpResponse(resp.status, body)
            except urllib.error.HTTPError as he:
                body = he.read().decode("utf-8", errors="replace")
                r_obj = ALHttpResponse(he.code, body)
            except Exception as exc:
                raise ALError("HttpError", f"No se pudo conectar a {url}: {exc}", ln, "Asegúrate de que el servidor local está ejecutándose en el puerto 8765.")
            if len(arg_nodes) >= 2:
                self._assign_lvalue(arg_nodes[1], r_obj, env, glob, obj, with_stack, None, ln)
            return True
        if m == "post":
            url = str(self._eval(arg_nodes[0], env, glob, obj, with_stack))
            if not (url.startswith("http://127.0.0.1:") or url.startswith("http://localhost:")):
                raise ALError("SecurityError", "Por seguridad, el sandbox AL solo permite peticiones HTTP locales (`http://127.0.0.1:8765/...`).", ln)
            content = self._eval(arg_nodes[1], env, glob, obj, with_stack)
            raw_body = (content.text if isinstance(content, ALHttpContent) else str(content)).encode("utf-8")
            req = urllib.request.Request(url, data=raw_body, headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
            try:
                with urllib.request.urlopen(req, timeout=5) as resp:
                    body = resp.read().decode("utf-8", errors="replace")
                    r_obj = ALHttpResponse(resp.status, body)
            except urllib.error.HTTPError as he:
                body = he.read().decode("utf-8", errors="replace")
                r_obj = ALHttpResponse(he.code, body)
            if len(arg_nodes) >= 3:
                self._assign_lvalue(arg_nodes[2], r_obj, env, glob, obj, with_stack, None, ln)
            return True
        raise ALError("MethodError", f"Método `HttpClient.{m}` no reconocido.", ln)

    def inspect_symbols(self) -> list[dict]:
        items: list[dict] = []
        for o in self.objects:
            oid = f"{o['id']} " if o.get("id") is not None else ""
            ext = f' → {o["extends"]}' if o.get("extends") else ""
            items.append({
                "name": o["name"],
                "type": o["kind"],
                "preview": f'{o["kind"]} {oid}"{o["name"]}"{ext}',
            })
            for f in o.get("fields", []):
                if f["kind"] == "field":
                    ft = f["type"]["raw"] + (f'[{f["type"]["length"]}]' if f["type"].get("length") else "")
                    items.append({"name": f["name"], "type": "field", "preview": f'({f["id"]}) {ft}'})
            for v in o.get("values", []):
                items.append({"name": v["name"], "type": "enum value", "preview": f'ordinal = {v["id"]}'})
            for p in o.get("procedures", []):
                ps = ", ".join(f'{"var " if a["by_ref"] else ""}{a["name"]}: {a["type"]["raw"]}' for a in p["params"])
                rt = f': {p["return_type"]["raw"]}' if p.get("return_type") else ""
                items.append({"name": p["name"], "type": f'{p["access"]} proc', "preview": f'({ps}){rt}'})
            if len(items) >= 28:
                break
        if len(items) < 28:
            for k, v in self.last_locals.items():
                items.append({"name": k, "type": type(v).__name__, "preview": repr(v)[:100]})
                if len(items) >= 28:
                    break
        return items[:28]


# =============================================================================
# Vista previa visual SVG estilo Dynamics 365 Business Central (page/pageext)
# =============================================================================

def _walk_nodes(nodes: list[dict], kind_filter: set[str]) -> list[dict]:
    found = []
    for n in nodes:
        if n["kind"] in kind_filter:
            found.append(n)
        if n.get("children"):
            found.extend(_walk_nodes(n["children"], kind_filter))
    return found


def render_bc_page_svg(rt: ALRuntime) -> str | None:
    target = None
    is_ext = False
    if rt.pages:
        target = next(iter(rt.pages.values()))
    elif rt.page_extensions:
        target = rt.page_extensions[0]
        is_ext = True
    if not target:
        return None

    esc = html.escape
    props = target["properties"]
    title = str(props.get("caption") or target["name"])
    ptype = str(props.get("pagetype") or ("Extension" if is_ext else "Card"))
    src_tbl = str(props.get("sourcetable") or target.get("extends") or "")

    # Recopilar acciones
    actions = _walk_nodes(target["actions"], {"action"})
    added_action_anchors = []
    if is_ext:
        for ch in _walk_nodes(target["actions"], {"addafter", "addbefore", "addfirst", "addlast"}):
            for a in _walk_nodes(ch["children"], {"action"}):
                added_action_anchors.append((ch["kind"], ch["name"], a))

    # Datos de ejemplo reales desde SQLite si existe la tabla
    sample_rows: list[dict[str, Any]] = []
    if src_tbl and src_tbl.lower() in rt.table_schemas:
        rec = ALRecord(rt, src_tbl)
        sample_rows = rec._fetch_filtered()[:4]

    width = 720
    parts: list[str] = []

    # Determinar si es List (repeater) o Card / Extension
    repeaters = _walk_nodes(target["layout"], {"repeater"})
    groups = _walk_nodes(target["layout"], {"group"})
    ext_ops = _walk_nodes(target["layout"], {"addafter", "addbefore", "addfirst", "addlast", "modify"}) if is_ext else []

    body_y = 114
    body_svg: list[str] = []

    if is_ext:
        # Base simulated card header + anchor + added fields highlighted
        base_fields = [("No.", "C0010", False), ("Name", "Talleres Norte S.L.", False), ("City", "Madrid", False), ("Balance", "1240.50", False)]
        card_items: list[tuple[str, str, bool, str]] = []
        ext_map: dict[str, list[tuple[str, dict]]] = {}
        first_items: list[tuple[str, str, bool, str]] = []
        last_items: list[tuple[str, str, bool, str]] = []
        for op in ext_ops:
            ok = op["kind"]
            anc = op["name"].lower()
            for f in _walk_nodes(op["children"], {"field"}):
                cap = str(f["properties"].get("caption") or f["name"])
                tip = str(f["properties"].get("tooltip") or f["source"] or "Campo añadido")
                entry = (cap, tip, True, f"{ok}({op['name']})")
                if ok == "addfirst":
                    first_items.append(entry)
                elif ok == "addlast":
                    last_items.append(entry)
                else:
                    ext_map.setdefault(anc, []).append((ok, f))
        card_items.extend(first_items)
        placed = set()
        for bf_name, bf_val, _ in base_fields:
            bl = bf_name.lower()
            for ok, f in ext_map.get(bl, []):
                if ok == "addbefore":
                    cap = str(f["properties"].get("caption") or f["name"])
                    card_items.append((cap, str(f["properties"].get("tooltip") or f["source"]), True, f"addbefore({bf_name})"))
                    placed.add(bl)
            card_items.append((bf_name, bf_val, False, ""))
            for ok, f in ext_map.get(bl, []):
                if ok == "addafter":
                    cap = str(f["properties"].get("caption") or f["name"])
                    card_items.append((cap, str(f["properties"].get("tooltip") or f["source"]), True, f"addafter({bf_name})"))
                    placed.add(bl)
        for anc, lst in ext_map.items():
            if anc not in placed:
                for ok, f in lst:
                    cap = str(f["properties"].get("caption") or f["name"])
                    card_items.append((cap, str(f["properties"].get("tooltip") or f["source"]), True, f"{ok}({anc})"))
        card_items.extend(last_items)

        body_svg.append(f'<text x="24" y="{body_y + 18}" font-family="Segoe UI,system-ui,sans-serif" font-size="13" font-weight="700" fill="#0F172A">General — extends "{esc(target.get("extends") or "")}"</text>')
        body_svg.append(f'<line x1="24" y1="{body_y + 26}" x2="{width - 24}" y2="{body_y + 26}" stroke="#CBD5E1" stroke-width="1"/>')
        y = body_y + 40
        for idx, (label, val, is_new, tag) in enumerate(card_items[:10]):
            col_x = 24 if idx % 2 == 0 else 372
            if idx % 2 == 0 and idx > 0:
                y += 52
            if is_new:
                body_svg.append(f'<rect x="{col_x - 4}" y="{y - 4}" width="328" height="44" rx="7" fill="#FEF3C7" stroke="#D97706" stroke-width="1.3" stroke-dasharray="4 2"/>')
                body_svg.append(f'<text x="{col_x + 4}" y="{y + 11}" font-family="Segoe UI,system-ui,sans-serif" font-size="11" font-weight="700" fill="#92400E">+ {esc(label[:26])}</text>')
                body_svg.append(f'<text x="{col_x + 318}" y="{y + 11}" text-anchor="end" font-family="Consolas,monospace" font-size="9.5" fill="#B45309">{esc(tag[:22])}</text>')
                body_svg.append(f'<text x="{col_x + 4}" y="{y + 30}" font-family="Segoe UI,system-ui,sans-serif" font-size="11" fill="#78350F">{esc(str(val)[:38])}</text>')
            else:
                body_svg.append(f'<text x="{col_x}" y="{y + 11}" font-family="Segoe UI,system-ui,sans-serif" font-size="11" fill="#475569">{esc(label)}</text>')
                body_svg.append(f'<rect x="{col_x}" y="{y + 16}" width="320" height="24" rx="4" fill="#F8FAFC" stroke="#CBD5E1"/>')
                body_svg.append(f'<text x="{col_x + 8}" y="{y + 32}" font-family="Segoe UI,system-ui,sans-serif" font-size="11.5" fill="#1E293B">{esc(val)}</text>')
        total_h = y + 66
    elif repeaters:
        cols = _walk_nodes(repeaters[0]["children"], {"field"})[:6]
        col_w = (width - 48) / max(1, len(cols))
        body_svg.append(f'<rect x="24" y="{body_y + 6}" width="{width - 48}" height="32" rx="4" fill="#F1F5F9" stroke="#CBD5E1"/>')
        for ci, f in enumerate(cols):
            cx = 24 + ci * col_w
            cap = str(f["properties"].get("caption") or f["name"])
            body_svg.append(f'<text x="{cx + 10}" y="{body_y + 26}" font-family="Segoe UI,system-ui,sans-serif" font-size="11.5" font-weight="700" fill="#0F172A">{esc(cap[:18])}</text>')
        y = body_y + 38
        rows_to_draw = sample_rows if sample_rows else [{f["name"]: f"({f['source'] or f['name']})" for f in cols}]
        for ri, row in enumerate(rows_to_draw):
            bg = "#FFFFFF" if ri % 2 == 0 else "#F8FAFC"
            body_svg.append(f'<rect x="24" y="{y}" width="{width - 48}" height="30" fill="{bg}" stroke="#E2E8F0"/>')
            for ci, f in enumerate(cols):
                cx = 24 + ci * col_w
                src_raw = (f["source"] or "").strip()
                src_col = src_raw[4:].strip() if src_raw.lower().startswith("rec.") else (src_raw or f["name"])
                v = next((rv for rk, rv in row.items() if rk.lower() == src_col.lower()), row.get(f["name"], "—"))
                body_svg.append(f'<text x="{cx + 10}" y="{y + 19}" font-family="Segoe UI,system-ui,sans-serif" font-size="11.5" fill="#334155">{esc(al_format(v)[:20])}</text>')
            y += 30
        total_h = max(260, y + 36)
    else:
        y = body_y + 10
        sections = groups if groups else [{"name": "General", "properties": {}, "children": _walk_nodes(target["layout"], {"field"})}]
        first_row = sample_rows[0] if sample_rows else {}
        for grp in sections[:4]:
            gtitle = str(grp["properties"].get("caption") or grp["name"] or "General")
            flds = [c for c in grp["children"] if c["kind"] == "field"]
            if not flds:
                flds = _walk_nodes(grp["children"], {"field"})
            body_svg.append(f'<text x="24" y="{y + 14}" font-family="Segoe UI,system-ui,sans-serif" font-size="13" font-weight="700" fill="#0F766E">▾ {esc(gtitle)}</text>')
            body_svg.append(f'<line x1="24" y1="{y + 22}" x2="{width - 24}" y2="{y + 22}" stroke="#CBD5E1"/>')
            y += 34
            for fi, f in enumerate(flds[:10]):
                col_x = 24 if fi % 2 == 0 else 372
                if fi % 2 == 0 and fi > 0:
                    y += 50
                cap = str(f["properties"].get("caption") or f["name"])
                editable = f["properties"].get("editable", True) is not False
                src_raw = (f["source"] or "").strip()
                src_col = src_raw[4:].strip() if src_raw.lower().startswith("rec.") else (src_raw or f["name"])
                raw_v = next((rv for rk, rv in first_row.items() if rk.lower() == src_col.lower()), None)
                disp = al_format(raw_v) if raw_v is not None else (f["source"] or f["name"])
                fill = "#FFFFFF" if editable else "#F1F5F9"
                body_svg.append(f'<text x="{col_x}" y="{y + 10}" font-family="Segoe UI,system-ui,sans-serif" font-size="11" font-weight="600" fill="#334155">{esc(cap[:30])}{" (solo lectura)" if not editable else ""}</text>')
                body_svg.append(f'<rect x="{col_x}" y="{y + 15}" width="320" height="25" rx="4" fill="{fill}" stroke="#CBD5E1"/>')
                body_svg.append(f'<text x="{col_x + 9}" y="{y + 31}" font-family="Segoe UI,system-ui,sans-serif" font-size="11.5" fill="{ "#0F172A" if raw_v is not None else "#64748B" }">{esc(disp[:38])}</text>')
            if flds:
                y += 54
            else:
                body_svg.append(f'<text x="24" y="{y + 14}" font-family="Segoe UI,system-ui,sans-serif" font-size="11.5" fill="#94A3B8">(Grupo sin campos todavía)</text>')
                y += 30
        total_h = max(250, y + 22)

    # Cabecera Dynamics 365 Business Central
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{total_h}" viewBox="0 0 {width} {total_h}">')
    parts.append(f'<rect width="{width}" height="{total_h}" rx="10" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>')
    parts.append(f'<rect width="{width}" height="34" rx="10" fill="#0F4C5C"/>')
    parts.append(f'<rect y="22" width="{width}" height="12" fill="#0F4C5C"/>')
    parts.append('<text x="16" y="21" font-family="Segoe UI,system-ui,sans-serif" font-size="12" font-weight="700" fill="#FFFFFF">Dynamics 365 Business Central</text>')
    parts.append(f'<text x="{width - 16}" y="21" text-anchor="end" font-family="Consolas,monospace" font-size="10.5" fill="#99F6E4">{esc(target["kind"])} {esc(str(target.get("id") or ""))}</text>')

    # Título de página + badge PageType
    parts.append(f'<text x="24" y="64" font-family="Segoe UI,system-ui,sans-serif" font-size="19" font-weight="700" fill="#0F172A">{esc(title)}</text>')
    badge_txt = (f"{ptype} | {src_tbl}" if src_tbl else ptype)[:28]
    badge_w = max(86, min(230, int(len(badge_txt) * 6.8 + 24)))
    badge_x = width - 24 - badge_w
    parts.append(f'<rect x="{badge_x}" y="46" width="{badge_w}" height="22" rx="11" fill="#FEF3C7" stroke="#F59E0B"/>')
    parts.append(f'<text x="{badge_x + badge_w / 2:.1f}" y="61" text-anchor="middle" font-family="Consolas,monospace" font-size="10.5" font-weight="700" fill="#92400E">{esc(badge_txt)}</text>')

    # Cinta de acciones (Action Bar)
    parts.append(f'<rect x="0" y="76" width="{width}" height="32" fill="#F8FAFC"/>')
    parts.append(f'<line x1="0" y1="76" x2="{width}" y2="76" stroke="#E2E8F0"/>')
    parts.append(f'<line x1="0" y1="108" x2="{width}" y2="108" stroke="#CBD5E1"/>')
    ax = 24
    if actions:
        for act in actions[:6]:
            acap = str(act["properties"].get("caption") or act["name"])
            is_prom = act["properties"].get("promoted") is True
            w_btn = max(68, len(acap) * 6.8 + 26)
            if ax + w_btn > width - 20:
                break
            fill_b = "#0F766E" if is_prom else "#FFFFFF"
            txt_c = "#FFFFFF" if is_prom else "#0F172A"
            bd_c = "#0F766E" if is_prom else "#CBD5E1"
            if is_ext:
                fill_b = "#D97706"
                bd_c = "#B45309"
                txt_c = "#FFFFFF"
            parts.append(f'<rect x="{ax}" y="81" width="{w_btn:.0f}" height="22" rx="5" fill="{fill_b}" stroke="{bd_c}"/>')
            parts.append(f'<text x="{ax + w_btn / 2:.0f}" y="95.5" text-anchor="middle" font-family="Segoe UI,system-ui,sans-serif" font-size="11" font-weight="600" fill="{txt_c}">{esc(("+" + " " if is_ext else "") + acap[:18])}</text>')
            ax += int(w_btn) + 8
    else:
        parts.append('<text x="24" y="96" font-family="Segoe UI,system-ui,sans-serif" font-size="11" fill="#94A3B8">Sin acciones definidas en actions { ... }</text>')

    parts.extend(body_svg)
    parts.append("</svg>")
    svg_bytes = "".join(parts).encode("utf-8")
    return "data:image/svg+xml;base64," + base64.b64encode(svg_bytes).decode("ascii")


# =============================================================================
# Envoltura rápida para el Laboratorio y punto de entrada público
# =============================================================================

TOP_LEVEL_AL_RE = re.compile(
    r"^\s*(?:\[[^\]]+\]\s*)*(?:codeunit|table|tableextension|page|pageextension|enum|enumextension|report|query|permissionset)\b",
    re.IGNORECASE | re.MULTILINE,
)


def prepare_al_code(code: str, allow_top_level: bool = False) -> tuple[str, int]:
    cleaned = code.replace("\r\n", "\n").replace("\r", "\n")
    if not allow_top_level or TOP_LEVEL_AL_RE.search(cleaned):
        return cleaned, 0
    low = cleaned.lstrip().lower()
    if low.startswith("var") or low.startswith("begin"):
        wrapped = 'codeunit 50100 "Laboratorio"\n{\n    trigger OnRun()\n' + cleaned + "\n}\n"
        return wrapped, 3
    wrapped = 'codeunit 50100 "Laboratorio"\n{\n    trigger OnRun()\n    begin\n' + cleaned + "\n    end;\n}\n"
    return wrapped, 4


def execute_al_in_sandbox(
    sandbox_files: dict,
    code: str,
    mode: str,
    tests_code: str = "",
    sandbox_sqlite: dict | None = None,
    preload_al: str = "",
    allow_top_level: bool = False,
) -> dict:
    """Analiza y ejecuta código AL en un directorio temporal con SQLite real."""
    with tempfile.TemporaryDirectory(prefix="taller_al_") as tmpdir:
        tmp = Path(tmpdir)
        for fname, content in (sandbox_files or {}).items():
            target = tmp / fname
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

        initial_db_previews = seed_sqlite_files(tmp, sandbox_sqlite or {})
        db_name = next(iter((sandbox_sqlite or {}).keys()), "bc_sandbox.db")
        db_path = tmp / db_name

        initial_all = {**(sandbox_files or {}), **initial_db_previews}
        initial_statuses = {k: "unchanged" for k in initial_all}

        t0 = time.perf_counter()
        rt: ALRuntime | None = None
        error_info = None
        tests: list[dict] = []
        preview_image = None
        variables: list[dict] = []
        stdout_text = ""

        try:
            pre_objs = []
            if preload_al and preload_al.strip():
                pre_objs = ALParser(tokenize(preload_al, 0)).parse_file()
            src, offset = prepare_al_code(code, allow_top_level=allow_top_level)
            user_objs = ALParser(tokenize(src, offset)).parse_file()
            if not user_objs:
                raise ALError("SyntaxError", "No se encontró ningún objeto AL válido.", 1, "Declara una `codeunit`, `table`, `page` o `enum`.")

            rt = ALRuntime(pre_objs + user_objs, db_path)
            # Separar solo los objetos del alumno para inspección y preview
            user_rt_preview = copy.copy(rt)
            user_rt_preview.pages = {o["name"].lower(): o for o in user_objs if o["kind"] == "page"}
            user_rt_preview.page_extensions = [o for o in user_objs if o["kind"] == "pageextension"]
            rt.user_objects = user_objs  # type: ignore[attr-defined]

            try:
                rt.run_default_entrypoint()
            except ALError as exc:
                error_info = {
                    "type": exc.err_type,
                    "message": exc.message,
                    "line": exc.line,
                    "hint": exc.hint,
                }

            stdout_text = "\n".join(rt.stdout_lines) + ("\n" if rt.stdout_lines else "")
            preview_image = render_bc_page_svg(user_rt_preview)
            # Inspeccionar símbolos solo de los objetos escritos por el alumno
            saved_objs = rt.objects
            rt.objects = user_objs
            variables = rt.inspect_symbols()
            rt.objects = saved_objs

            if mode == "grade" and error_info is None and tests_code.strip():
                def check(name: str, cond: bool, detail: str = ""):
                    tests.append({"name": name, "passed": bool(cond), "detail": "" if cond else str(detail)})

                test_ns = {
                    "rt": rt,
                    "user_objs": user_objs,
                    "check": check,
                    "ALError": ALError,
                    "ALEnumVal": ALEnumVal,
                    "ALList": ALList,
                    "ALDictionary": ALDictionary,
                    "walk_nodes": _walk_nodes,
                    "preview_image": preview_image,
                    "tmp": tmp,
                }
                try:
                    exec(compile(tests_code, "<al_tests>", "exec"), test_ns, test_ns)
                except ALError as exc:
                    tests.append({
                        "name": "Ejecución de pruebas automáticas",
                        "passed": False,
                        "detail": f"Tu código AL lanzó {exc.err_type}: {exc.message}. {exc.hint}",
                    })
                except Exception as exc:
                    tests.append({
                        "name": "Ejecución de pruebas automáticas",
                        "passed": False,
                        "detail": f"Error al validar tu solución: {type(exc).__name__}: {exc}",
                    })
        except ALError as exc:
            error_info = {
                "type": exc.err_type,
                "message": exc.message,
                "line": exc.line,
                "hint": exc.hint,
            }
        finally:
            if rt is not None:
                rt.close()

        duration_ms = round((time.perf_counter() - t0) * 1000, 1)
        files, file_statuses = snapshot_sandbox(tmp, sandbox_files or {}, initial_db_previews)

        res: dict[str, Any] = {
            "stdout": stdout_text,
            "stderr": "",
            "duration_ms": duration_ms,
            "variables": variables,
            "error": error_info,
            "files": files,
            "file_statuses": file_statuses,
            "tests": tests,
            "all_passed": len(tests) > 0 and all(t["passed"] for t in tests) and error_info is None,
        }
        if preview_image:
            res["preview_image"] = preview_image
        return res


__all__ = [
    "execute_al_in_sandbox",
    "render_sqlite_preview",
    "render_sqlite_sql_preview",
    "ALError",
]
