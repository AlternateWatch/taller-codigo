"""Motor de ejecución y corrección sandbox para el curso de SQL (SQLite 3 real).

Ejecuta consultas y scripts SQL en una base SQLite temporal aislada, formatea
las tablas de salida de forma legible, inspecciona esquemas y corrige con
pruebas deterministas (sin IA).
"""

from __future__ import annotations

import sqlite3
import tempfile
import time
from pathlib import Path
from typing import Any

from courses.csharp_runner import (
    render_sqlite_preview,
    render_sqlite_sql_preview,
    seed_sqlite_files,
    snapshot_sandbox,
)


def _sql_authorizer(action, arg1, arg2, dbname, source):
    if action in (sqlite3.SQLITE_ATTACH, sqlite3.SQLITE_DETACH):
        return sqlite3.SQLITE_DENY
    if action == sqlite3.SQLITE_PRAGMA and str(arg1 or "").lower() in ("writable_schema", "journal_mode"):
        return sqlite3.SQLITE_DENY
    return sqlite3.SQLITE_OK


def _split_sql_statements(script: str) -> list[str]:
    """Divide un script SQL en sentencias respetando comillas y comentarios."""
    stmts: list[str] = []
    buf: list[str] = []
    i = 0
    n = len(script)
    in_sq = False
    in_dq = False
    while i < n:
        ch = script[i]
        if not in_sq and not in_dq and ch == "-" and i + 1 < n and script[i + 1] == "-":
            while i < n and script[i] != "\n":
                i += 1
            continue
        if not in_sq and not in_dq and ch == "/" and i + 1 < n and script[i + 1] == "*":
            i += 2
            while i + 1 < n and not (script[i] == "*" and script[i + 1] == "/"):
                i += 1
            i += 2
            continue
        if ch == "'" and not in_dq:
            in_sq = not in_sq
            buf.append(ch)
            i += 1
            continue
        if ch == '"' and not in_sq:
            in_dq = not in_dq
            buf.append(ch)
            i += 1
            continue
        if ch == ";" and not in_sq and not in_dq:
            s = "".join(buf).strip()
            if s:
                stmts.append(s)
            buf = []
            i += 1
            continue
        buf.append(ch)
        i += 1
    rem = "".join(buf).strip()
    if rem:
        stmts.append(rem)
    return stmts


def _format_table(cols: list[str], rows: list[tuple]) -> str:
    str_rows = [[("NULL" if v is None else str(v)) for v in r] for r in rows[:60]]
    widths = [len(c) for c in cols]
    for r in str_rows:
        for i, cell in enumerate(r):
            if len(cell) > 36:
                r[i] = cell[:33] + "..."
            if len(r[i]) > widths[i]:
                widths[i] = len(r[i])
    head = " | ".join(c.ljust(widths[i]) for i, c in enumerate(cols))
    sep = "-+-".join("-" * w for w in widths)
    body = [" | ".join(r[i].ljust(widths[i]) for i in range(len(cols))) for r in str_rows]
    tail = [f"({len(rows)} fila{'s' if len(rows) != 1 else ''})"]
    return "\n".join([head, sep] + (body if body else ["(sin filas)"]) + tail)


def _friendly_sql_error(msg: str) -> dict:
    low = msg.lower()
    hint = "Revisa la sintaxis SQL, nombres de tablas/columnas y paréntesis."
    if "no such table" in low:
        hint = "Esa tabla no existe. Consulta la pestaña «Tablas SQL» o «Archivos y API» para ver los nombres exactos."
    elif "no such column" in low:
        hint = "Esa columna no existe en la tabla o falta un alias válido en el JOIN."
    elif "ambiguous column" in low:
        hint = "Esa columna existe en varias tablas del JOIN: prefíjala con el alias (por ejemplo `c.id`)."
    elif "syntax error" in low:
        hint = "Error de sintaxis SQL: revisa comas, palabras clave (`SELECT`, `FROM`, `WHERE`, `GROUP BY`, `ORDER BY`) y comillas simples para texto."
    elif "unique constraint" in low or "primary key" in low:
        hint = "Se violó una restricción UNIQUE o PRIMARY KEY: el valor ya existe."
    elif "not null constraint" in low:
        hint = "Falta un valor obligatorio en una columna NOT NULL."
    elif "check constraint" in low:
        hint = "El valor no cumple una restricción CHECK definida en la tabla."
    elif "interrupted" in low:
        hint = "La consulta superó el límite de operaciones. Revisa si falta una condición ON en un JOIN."
    return {"type": "SqliteError", "message": msg, "line": None, "hint": hint}


def _inspect_db_tables(conn: sqlite3.Connection) -> list[dict]:
    items = []
    for (tname,) in conn.execute(
        "SELECT name FROM sqlite_master WHERE type IN ('table','view') AND name NOT LIKE 'sqlite_%' ORDER BY type, name"
    ).fetchall():
        cols = [r[1] for r in conn.execute(f'PRAGMA table_info("{tname}")').fetchall()]
        cnt = conn.execute(f'SELECT COUNT(*) FROM "{tname}"').fetchone()[0]
        kind = conn.execute("SELECT type FROM sqlite_master WHERE name=?", (tname,)).fetchone()[0]
        items.append({"name": tname, "type": kind, "preview": f"{cnt} filas | {', '.join(cols)}"})
    return items


def execute_sql_in_sandbox(
    sandbox_sqlite: dict[str, str],
    code: str,
    mode: str,
    tests_code: str = "",
) -> dict:
    """Ejecuta un script SQL sobre una base SQLite temporal y corrige el resultado."""
    with tempfile.TemporaryDirectory(prefix="taller_sql_") as tmpdir:
        tmp = Path(tmpdir)
        initial_db_previews = seed_sqlite_files(tmp, sandbox_sqlite or {})
        db_name = next(iter((sandbox_sqlite or {}).keys()), "tienda.db")
        db_path = tmp / db_name

        t0 = time.perf_counter()
        conn = sqlite3.connect(str(db_path))
        conn.set_authorizer(_sql_authorizer)

        ops = {"n": 0}
        def _guard():
            ops["n"] += 1
            return 1 if ops["n"] > 200 else 0

        conn.set_progress_handler(_guard, 1000)

        stdout_blocks: list[str] = []
        last_cols: list[str] = []
        last_rows: list[tuple] = []
        all_results: list[tuple[list[str], list[tuple]]] = []
        error_info = None
        tests: list[dict] = []

        try:
            stmts = _split_sql_statements(code)
            if not stmts:
                raise sqlite3.OperationalError("No hay ninguna sentencia SQL para ejecutar.")
            cur = conn.cursor()
            for stmt in stmts:
                cur.execute(stmt)
                if cur.description:
                    cols = [d[0] for d in cur.description]
                    rows = cur.fetchall()
                    last_cols = cols
                    last_rows = rows
                    all_results.append((cols, rows))
                    stdout_blocks.append(_format_table(cols, rows))
                else:
                    conn.commit()
                    rc = cur.rowcount if cur.rowcount is not None and cur.rowcount >= 0 else 0
                    stdout_blocks.append(f"OK ({rc} fila{'s' if rc != 1 else ''} afectada{'s' if rc != 1 else ''})")
        except sqlite3.Error as exc:
            error_info = _friendly_sql_error(str(exc))

        conn.set_progress_handler(None, 0)
        variables = _inspect_db_tables(conn)

        if mode == "grade" and error_info is None and tests_code.strip():
            def check(name: str, cond: bool, detail: str = ""):
                tests.append({"name": name, "passed": bool(cond), "detail": "" if cond else str(detail)})

            def query(sql: str, params: tuple = ()) -> list[tuple]:
                return conn.execute(sql, params).fetchall()

            ns = {
                "conn": conn,
                "cols": last_cols,
                "rows": last_rows,
                "results": all_results,
                "query": query,
                "check": check,
                "code": code,
            }
            try:
                exec(compile(tests_code, "<sql_tests>", "exec"), ns, ns)
            except Exception as exc:
                tests.append({
                    "name": "Ejecución de pruebas automáticas",
                    "passed": False,
                    "detail": f"Error al validar tu consulta: {type(exc).__name__}: {exc}",
                })

        conn.close()
        duration_ms = round((time.perf_counter() - t0) * 1000, 1)
        files, file_statuses = snapshot_sandbox(tmp, {}, initial_db_previews)

        return {
            "stdout": "\n\n".join(stdout_blocks) + ("\n" if stdout_blocks else ""),
            "stderr": "",
            "duration_ms": duration_ms,
            "variables": variables,
            "error": error_info,
            "files": files,
            "file_statuses": file_statuses,
            "tests": tests,
            "all_passed": len(tests) > 0 and all(t["passed"] for t in tests) and error_info is None,
        }


__all__ = [
    "execute_sql_in_sandbox",
    "render_sqlite_preview",
    "render_sqlite_sql_preview",
]
