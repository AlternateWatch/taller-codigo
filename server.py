"""Servidor local sin dependencias externas para Cuaderno Python.

Ejecuta código del alumno en un sandbox aislado con Python real, devuelve
inspección en vivo de variables y cambios en archivos, corrige los 20
ejercicios con pruebas deterministas (sin IA) y expone una API REST local.
"""

from __future__ import annotations

import ast
import json
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import webbrowser
from http import HTTPStatus
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from auth_db import AccountDB, SESSION_COOKIE_NAME, SESSION_TTL_SECONDS

from courses import (
    get_course,
    get_global_catalog_index,
    get_languages_catalog,
    serialize_language_meta,
)
from courses.adb_course import grade_nocode_exercise
from courses.al_runner import execute_al_in_sandbox
from courses.csharp_runner import execute_csharp_in_sandbox
from courses.kotlin_runner import discover_toolchain as discover_kotlin_toolchain
from courses.kotlin_runner import execute_kotlin_in_sandbox
from courses.sql_runner import execute_sql_in_sandbox
from courses.tutor_engine import (
    ask_tutor,
    get_public_tutor_status,
    save_tutor_config,
)
from courses.vb_runner import execute_vb_in_sandbox
from courses.wpf_runner import execute_wpf_in_sandbox
from curriculum import (
    PLAYGROUND_SANDBOX_FILES,
    get_lesson_by_id,
    get_public_curriculum,
)

HOST = os.environ.get("HOST", "127.0.0.1").strip() or "127.0.0.1"
PORT = int(os.environ.get("PORT", "8765") or "8765")
PUBLIC_MODE = os.environ.get("PUBLIC_MODE", "").strip().lower() in ("1", "true", "yes")
ALLOWED_HOSTS = {
    h.strip().lower().replace("https://", "").replace("http://", "").split("/")[0].split(":")[0]
    for h in os.environ.get("ALLOWED_ORIGINS", "").split(",")
    if h.strip()
}
ALLOWED_HOSTS.update({"127.0.0.1", "localhost"})

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
DATA_DIR = BASE_DIR / "data"
PROGRESS_FILE = DATA_DIR / "progreso.json"
CUSTOM_EX_FILE = DATA_DIR / "ejercicios_propios.json"
ACCOUNTS_DB = AccountDB(DATA_DIR / "taller_accounts.db")
DATA_LOCK = threading.Lock()
EXEC_SEMAPHORE = threading.Semaphore(3)
_RATE_LOCK = threading.Lock()
_RATE_BUCKETS: dict[tuple[str, str], list[float]] = {}
_HEALTH_CACHE: dict | None = None

_PY_BLOCKED_MODS = frozenset({
    "os", "subprocess", "shutil", "socket", "ctypes", "multiprocessing",
    "signal", "pty", "fcntl", "resource", "importlib", "sys", "pathlib",
    "http", "ftplib", "smtplib", "telnetlib", "webbrowser", "tempfile",
    "glob", "inspect", "builtins", "code", "runpy", "venv", "pip",
})
_PY_BLOCKED_CALLS = frozenset({"__import__", "eval", "exec", "compile", "breakpoint"})
_JVM_NET_BLOCKED_RE = re.compile(
    r"\b(Process\.Start|ProcessStartInfo|ProcessBuilder|Runtime\.getRuntime|"
    r"Environment\.Exit|System\.exit|Directory\.Delete|File\.Delete|"
    r"System\.Reflection|Assembly\.Load|DllImport|Shell\s*\()\b",
    re.IGNORECASE,
)


def _check_public_sandbox_code(lang_id: str, code: str) -> str | None:
    """Bloquea llamadas peligrosas de sistema cuando PUBLIC_MODE=1."""
    if not PUBLIC_MODE:
        return None
    if len(code) > 25_000:
        return "El código supera el límite de 25 KB en modo público."
    if lang_id == "python":
        try:
            tree = ast.parse(code)
        except SyntaxError:
            return None
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    root = alias.name.split(".")[0]
                    if root in _PY_BLOCKED_MODS:
                        return f"En modo público el módulo '{root}' está desactivado por seguridad."
            elif isinstance(node, ast.ImportFrom):
                root = (node.module or "").split(".")[0]
                if root in _PY_BLOCKED_MODS:
                    return f"En modo público el módulo '{root}' está desactivado por seguridad."
            elif isinstance(node, ast.Call):
                fn = node.func
                if isinstance(fn, ast.Name) and fn.id in _PY_BLOCKED_CALLS:
                    return f"En modo público '{fn.id}()' está desactivado por seguridad."
                if isinstance(fn, ast.Name) and fn.id == "open" and node.args:
                    arg0 = node.args[0]
                    if isinstance(arg0, ast.Constant) and isinstance(arg0.value, str):
                        if ".." in arg0.value or arg0.value.startswith(("/", "\\")) or ":" in arg0.value:
                            return "Solo puedes abrir archivos relativos dentro de la carpeta de práctica."
    elif lang_id in ("csharp", "vb", "kotlin"):
        m = _JVM_NET_BLOCKED_RE.search(code)
        if m:
            return f"En modo público '{m.group(0)}' está desactivado por seguridad."
    return None


def _allow_rate_limit(client_ip: str, bucket: str, limit: int, window_s: float = 60.0) -> bool:
    if not PUBLIC_MODE:
        return True
    now = time.monotonic()
    key = (client_ip, bucket)
    with _RATE_LOCK:
        hits = [t for t in _RATE_BUCKETS.get(key, []) if now - t < window_s]
        if len(hits) >= limit:
            _RATE_BUCKETS[key] = hits
            return False
        hits.append(now)
        _RATE_BUCKETS[key] = hits
        if len(_RATE_BUCKETS) > 1000:
            _RATE_BUCKETS.clear()
        return True


def _atomic_write_json(path: Path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, path)


def _read_disk_progress() -> dict | None:
    with DATA_LOCK:
        if not PROGRESS_FILE.exists():
            return None
        try:
            return json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
        except Exception:
            return None


def _write_disk_progress(data: dict) -> dict:
    with DATA_LOCK:
        data = dict(data)
        data["_saved_at"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        _atomic_write_json(PROGRESS_FILE, data)
        return {"ok": True, "saved_at": data["_saved_at"], "path": str(PROGRESS_FILE.name)}


def _read_custom_exercises() -> list[dict]:
    with DATA_LOCK:
        if not CUSTOM_EX_FILE.exists():
            return []
        try:
            items = json.loads(CUSTOM_EX_FILE.read_text(encoding="utf-8"))
            return items if isinstance(items, list) else []
        except Exception:
            return []


def _write_custom_exercises(items: list[dict]):
    with DATA_LOCK:
        _atomic_write_json(CUSTOM_EX_FILE, items)


def compute_environment_health(force: bool = False) -> dict:
    global _HEALTH_CACHE
    if _HEALTH_CACHE is not None and not force:
        info = dict(_HEALTH_CACHE)
        info["checks"] = list(_HEALTH_CACHE["checks"]) + [ACCOUNTS_DB.health_check()]
        info["ok"] = all(c["ok"] for c in info["checks"])
        info["accounts_backend"] = ACCOUNTS_DB.backend
        info["progress_saved"] = PROGRESS_FILE.exists()
        info["custom_exercises"] = len(_read_custom_exercises())
        return info

    checks = [
        {
            "id": "python",
            "name": "Python 3",
            "ok": True,
            "version": sys.version.split()[0],
            "detail": "Python 3 listo" if PUBLIC_MODE else sys.executable,
        },
        {
            "id": "sqlite",
            "name": "SQLite 3",
            "ok": True,
            "version": sqlite3.sqlite_version,
            "detail": "Integrado en Python + Microsoft.Data.Sqlite 10.0.0",
        },
    ]
    try:
        p = subprocess.run(["dotnet", "--version"], capture_output=True, text=True, timeout=6)
        ver = (p.stdout or "").strip()
        ok_net = p.returncode == 0 and bool(ver)
        checks.append({
            "id": "dotnet",
            "name": ".NET SDK (C#, WPF, VB)",
            "ok": ok_net,
            "version": ver or "No detectado",
            "detail": "Caché SHA-256 activa para C#, WPF y Visual Basic" if ok_net else "Instala .NET 10 SDK",
        })
    except Exception as exc:
        checks.append({"id": "dotnet", "name": ".NET SDK (C#, WPF, VB)", "ok": False, "version": "Error", "detail": str(exc)})

    try:
        tc = discover_kotlin_toolchain()
        checks.append({
            "id": "kotlin",
            "name": "Kotlin JVM + Coroutines",
            "ok": True,
            "version": tc.get("kotlin_version", "2.2"),
            "detail": f"JDK: {Path(tc['java']).parent.parent.name} (caché JAR SHA-256 activa)",
        })
    except Exception as exc:
        checks.append({"id": "kotlin", "name": "Kotlin JVM + Coroutines", "ok": False, "version": "No disponible", "detail": str(exc)})

    checks.append({
        "id": "al",
        "name": "AL (Business Central)",
        "ok": True,
        "version": "Intérprete local",
        "detail": "Motor determinista + SQLite + vista previa SVG BC",
    })

    catalog = get_languages_catalog()
    total_lessons = sum(c.get("lesson_count", 0) for c in catalog)
    _HEALTH_CACHE = {
        "ok": all(c["ok"] for c in checks),
        "courses": len(catalog),
        "lessons": total_lessons,
        "checks": checks,
        "progress_file": "Cuenta en la nube / localStorage" if PUBLIC_MODE else str(PROGRESS_FILE),
        "progress_saved": False if PUBLIC_MODE else PROGRESS_FILE.exists(),
        "custom_exercises": 0 if PUBLIC_MODE else len(_read_custom_exercises()),
    }
    info = dict(_HEALTH_CACHE)
    info["checks"] = list(checks) + [ACCOUNTS_DB.health_check()]
    info["ok"] = all(c["ok"] for c in info["checks"])
    info["accounts_backend"] = ACCOUNTS_DB.backend
    return info

# Estado en memoria de la API REST local
MOCK_LOCK = threading.Lock()
MOCK_LIBROS = [
    {"id": 1, "titulo": "Python Fluido", "autor": "Luciano Ramalho", "categoria": "python", "disponible": True},
    {"id": 2, "titulo": "Código Limpio", "autor": "Robert C. Martin", "categoria": "arquitectura", "disponible": True},
    {"id": 3, "titulo": "Patrones de Diseño", "autor": "Erich Gamma", "categoria": "arquitectura", "disponible": False},
    {"id": 4, "titulo": "Diseñar Datos", "autor": "Martin Kleppmann", "categoria": "sistemas", "disponible": True},
    {"id": 5, "titulo": "Redes desde Cero", "autor": "Kurose & Ross", "categoria": "redes", "disponible": False},
]
MOCK_CLIMA = {
    "madrid": {"ciudad": "Madrid", "temp_c": 22, "estado": "Despejado", "humedad": 38},
    "bilbao": {"ciudad": "Bilbao", "temp_c": 16, "estado": "Nublado", "humedad": 74},
    "valencia": {"ciudad": "Valencia", "temp_c": 25, "estado": "Soleado", "humedad": 55},
    "sevilla": {"ciudad": "Sevilla", "temp_c": 29, "estado": "Caluroso", "humedad": 31},
    "málaga": {"ciudad": "Málaga", "temp_c": 26, "estado": "Brisa marina", "humedad": 58},
}
INITIAL_NOTAS = [
    {"id": 1, "titulo": "Bienvenida", "texto": "Esta API guarda tus notas en memoria durante la sesión."}
]
MOCK_NOTAS = [dict(n) for n in INITIAL_NOTAS]

# Base SQLite interactiva en memoria para la consola SQL integrada
SQL_SANDBOX_LOCK = threading.Lock()
SQL_SANDBOX_CONN: sqlite3.Connection | None = None
SQL_SANDBOX_SEED = """
CREATE TABLE libros (
    id INTEGER PRIMARY KEY,
    titulo TEXT NOT NULL,
    autor TEXT NOT NULL,
    categoria TEXT NOT NULL,
    paginas INTEGER NOT NULL,
    disponible INTEGER NOT NULL
);
INSERT INTO libros VALUES
    (1, 'Python Fluido', 'Luciano Ramalho', 'python', 792, 1),
    (2, 'Código Limpio', 'Robert C. Martin', 'arquitectura', 464, 1),
    (3, 'Patrones de Diseño', 'Erich Gamma', 'arquitectura', 395, 0),
    (4, 'Diseñar Datos', 'Martin Kleppmann', 'sistemas', 616, 1),
    (5, 'SQL en 10 minutos', 'Ben Forta', 'sql', 240, 1);

CREATE TABLE clientes (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    ciudad TEXT NOT NULL,
    vip INTEGER NOT NULL DEFAULT 0
);
INSERT INTO clientes VALUES
    (1, 'Elena Ruiz', 'Madrid', 1),
    (2, 'Carlos Vega', 'Sevilla', 0),
    (3, 'Marta Soler', 'Valencia', 1),
    (4, 'David Gil', 'Madrid', 0);

CREATE TABLE pedidos (
    id INTEGER PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES clientes(id),
    fecha TEXT NOT NULL,
    total REAL NOT NULL,
    pagado INTEGER NOT NULL
);
INSERT INTO pedidos VALUES
    (101, 1, '2026-11-10', 149.50, 1),
    (102, 2, '2026-11-12', 64.00, 1),
    (103, 1, '2026-11-20', 220.00, 1),
    (104, 3, '2026-11-25', 89.90, 0),
    (105, 4, '2026-12-01', 42.00, 1);

CREATE TABLE "Customer" (
    "No." TEXT PRIMARY KEY,
    "Name" TEXT NOT NULL,
    "City" TEXT NOT NULL,
    "Credit Limit" REAL NOT NULL,
    "Blocked" INTEGER NOT NULL DEFAULT 0
);
INSERT INTO "Customer" VALUES
    ('C0010', 'Talleres Norte S.L.', 'Madrid', 15000.0, 0),
    ('C0020', 'Distribuciones Sur', 'Sevilla', 8000.0, 0),
    ('C0030', 'Almacenes Morosos', 'Madrid', 2000.0, 1),
    ('C0040', 'Logística Iberia', 'Valencia', 25000.0, 0);
"""


def _sql_authorizer(action, arg1, arg2, dbname, source):
    if action in (sqlite3.SQLITE_ATTACH, sqlite3.SQLITE_DETACH):
        return sqlite3.SQLITE_DENY
    if action == sqlite3.SQLITE_PRAGMA and str(arg1 or "").lower() in ("writable_schema", "journal_mode"):
        return sqlite3.SQLITE_DENY
    return sqlite3.SQLITE_OK


def _get_sql_sandbox(reset: bool = False) -> sqlite3.Connection:
    global SQL_SANDBOX_CONN
    if reset and SQL_SANDBOX_CONN is not None:
        SQL_SANDBOX_CONN.close()
        SQL_SANDBOX_CONN = None
    if SQL_SANDBOX_CONN is None:
        conn = sqlite3.connect(":memory:", check_same_thread=False)
        conn.executescript(SQL_SANDBOX_SEED)
        conn.commit()
        conn.set_authorizer(_sql_authorizer)
        SQL_SANDBOX_CONN = conn
    return SQL_SANDBOX_CONN


def _sql_list_tables(conn: sqlite3.Connection) -> list[dict]:
    out = []
    for (tname,) in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
    ).fetchall():
        cols = [r[1] for r in conn.execute(f'PRAGMA table_info("{tname}")').fetchall()]
        cnt = conn.execute(f'SELECT COUNT(*) FROM "{tname}"').fetchone()[0]
        out.append({"name": tname, "columns": cols, "count": cnt})
    return out


def execute_sql_sandbox(sql: str, reset: bool = False) -> dict:
    with SQL_SANDBOX_LOCK:
        conn = _get_sql_sandbox(reset=reset)
        if reset and not (sql or "").strip():
            return {
                "ok": True,
                "columns": [],
                "rows": [],
                "rowcount": 0,
                "truncated": False,
                "message": "Base SQLite en memoria restaurada con los datos iniciales.",
                "tables": _sql_list_tables(conn),
                "duration_ms": 0.0,
                "error": None,
            }
        query = (sql or "").strip()
        if not query:
            return {
                "ok": True,
                "columns": [],
                "rows": [],
                "rowcount": 0,
                "truncated": False,
                "message": "Escribe una consulta SQL para ejecutarla.",
                "tables": _sql_list_tables(conn),
                "duration_ms": 0.0,
                "error": None,
            }
        ops = {"n": 0}

        def _guard():
            ops["n"] += 1
            return 1 if ops["n"] > 200 else 0

        conn.set_progress_handler(_guard, 1000)
        t0 = time.perf_counter()
        try:
            cur = conn.cursor()
            cur.execute(query)
            if cur.description:
                cols = [d[0] for d in cur.description]
                fetched = cur.fetchmany(201)
                truncated = len(fetched) > 200
                rows = [list(r) for r in fetched[:200]]
                msg = f"{len(rows)} fila(s) devuelta(s)" + (" (limitado a 200)" if truncated else "")
                res = {
                    "ok": True,
                    "columns": cols,
                    "rows": rows,
                    "rowcount": len(rows),
                    "truncated": truncated,
                    "message": msg,
                    "error": None,
                }
            else:
                conn.commit()
                rc = cur.rowcount if cur.rowcount is not None and cur.rowcount >= 0 else 0
                res = {
                    "ok": True,
                    "columns": [],
                    "rows": [],
                    "rowcount": rc,
                    "truncated": False,
                    "message": f"Sentencia ejecutada correctamente ({rc} fila(s) afectada(s)).",
                    "error": None,
                }
        except sqlite3.OperationalError as exc:
            err_txt = "La consulta tardó demasiadas operaciones y se detuvo." if "interrupted" in str(exc).lower() else str(exc)
            res = {"ok": False, "columns": [], "rows": [], "rowcount": 0, "truncated": False, "message": "", "error": err_txt}
        except sqlite3.Error as exc:
            res = {"ok": False, "columns": [], "rows": [], "rowcount": 0, "truncated": False, "message": "", "error": str(exc)}
        finally:
            conn.set_progress_handler(None, 0)
        res["duration_ms"] = round((time.perf_counter() - t0) * 1000, 2)
        res["tables"] = _sql_list_tables(conn)
        return res


RUNNER_SCRIPT = r'''
import inspect
import io
import json
import os
import time
import traceback
import types
from contextlib import redirect_stdout, redirect_stderr

def friendly_error(exc):
    etype = type(exc).__name__
    msg = str(exc)
    line = None
    if isinstance(exc, SyntaxError):
        line = exc.lineno
    else:
        tb = traceback.extract_tb(exc.__traceback__)
        for frame in reversed(tb):
            if frame.filename == "codigo.py":
                line = frame.lineno
                break

    guides = {
        "SyntaxError": "Error de sintaxis: revisa paréntesis, comillas y los dos puntos (:) al final de if, for, while, def o with.",
        "IndentationError": "La sangría no coincide. Usa siempre 4 espacios dentro de cada bloque.",
        "NameError": "Estás usando una variable o función que no existe todavía (o tiene una errata en el nombre).",
        "UnboundLocalError": "Intentas leer una variable local antes de asignarle un valor dentro de la función.",
        "TypeError": "Operación entre tipos incompatibles o llamada a función con argumentos incorrectos.",
        "ValueError": "El tipo es correcto, pero el valor no se puede procesar (por ejemplo, int('abc') o una validación propia).",
        "KeyError": "Esa clave no existe en el diccionario. Usa .get(clave, defecto) si puede faltar.",
        "IndexError": "Has intentado acceder a una posición fuera del rango de la lista o cadena.",
        "FileNotFoundError": "No se encontró el archivo indicado. Comprueba el nombre exacto en la pestaña Archivos y API.",
        "ZeroDivisionError": "No se puede dividir entre cero.",
        "AttributeError": "Ese objeto no tiene el método o atributo que intentas usar.",
        "ModuleNotFoundError": "Ese módulo no está instalado. En este curso todo se resuelve con la biblioteca estándar de Python.",
        "JSONDecodeError": "El texto no es un JSON válido. Revisa comillas dobles, comas sobrantes o si la respuesta está vacía.",
        "HTTPError": "El servidor respondió con un código de error HTTP (como 400 o 404). Captúralo con except urllib.error.HTTPError.",
        "URLError": "No se pudo conectar a la URL indicada. Verifica que la dirección empiece por http://127.0.0.1:8765.",
        "RecursionError": "Una función se llamó a sí misma demasiadas veces sin alcanzar su caso base.",
    }
    return {
        "type": etype,
        "message": msg,
        "line": line,
        "hint": guides.get(etype, "Revisa la línea señalada e imprime valores intermedios con print()."),
    }

def snapshot_files(ignore_names):
    files = {}
    for entry in sorted(os.listdir(".")):
        if entry in ignore_names or os.path.isdir(entry):
            continue
        try:
            with open(entry, "r", encoding="utf-8", errors="replace") as f:
                files[entry] = f.read(16000)
        except OSError:
            pass
    return files

def inspect_variables(ns):
    items = []
    for name, val in ns.items():
        if name.startswith("_") or isinstance(val, types.ModuleType):
            continue
        tname = type(val).__name__
        if inspect.isfunction(val):
            try:
                sig = str(inspect.signature(val))
            except Exception:
                sig = "(...)"
            preview = f"def {name}{sig}"
            tname = "function"
        elif inspect.isclass(val):
            preview = f"class {name}"
            tname = "class"
        else:
            try:
                r = repr(val)
            except Exception:
                r = f"<{tname}>"
            if len(r) > 140:
                r = r[:137] + "..."
            preview = r
        items.append({"name": name, "type": tname, "preview": preview})
        if len(items) >= 28:
            break
    return items

def main():
    with open("_payload.json", "r", encoding="utf-8") as f:
        payload = json.load(f)

    user_code = payload["code"]
    mode = payload["mode"]
    tests_code = payload.get("tests_code", "")
    initial_files = payload.get("initial_files", {})

    ignore = {"_runner.py", "_payload.json", "_result.json"}
    stdout_buf = io.StringIO()
    stderr_buf = io.StringIO()
    ns = {"__name__": "__main__"}
    error_info = None
    tests = []

    t0 = time.perf_counter()
    try:
        compiled = compile(user_code, "codigo.py", "exec")
        with redirect_stdout(stdout_buf), redirect_stderr(stderr_buf):
            exec(compiled, ns)
    except Exception as exc:
        error_info = friendly_error(exc)
    duration_ms = round((time.perf_counter() - t0) * 1000, 1)

    user_files = snapshot_files(ignore)
    file_statuses = {}
    for fname, content in user_files.items():
        if fname not in initial_files:
            file_statuses[fname] = "created"
        elif initial_files[fname] != content:
            file_statuses[fname] = "modified"
        else:
            file_statuses[fname] = "unchanged"

    variables = inspect_variables(ns)

    if mode == "grade" and error_info is None and tests_code.strip():
        results = []
        def check(name, cond, detail=""):
            results.append({"name": name, "passed": bool(cond), "detail": "" if cond else detail})

        test_env = {"ns": ns, "check": check, "results": results}
        try:
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                exec(compile(tests_code, "pruebas.py", "exec"), test_env)
            tests = results
        except Exception as exc:
            fe = friendly_error(exc)
            tests = results + [{
                "name": "Ejecución de las pruebas automáticas",
                "passed": False,
                "detail": f"Tu código lanzó {fe['type']}: {fe['message']}. {fe['hint']}",
            }]

    out = {
        "stdout": stdout_buf.getvalue(),
        "stderr": stderr_buf.getvalue(),
        "error": error_info,
        "duration_ms": duration_ms,
        "variables": variables,
        "files": user_files,
        "file_statuses": file_statuses,
        "tests": tests,
        "all_passed": bool(tests) and all(t["passed"] for t in tests) and error_info is None,
    }
    with open("_result.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)

if __name__ == "__main__":
    main()
'''


def execute_in_sandbox(sandbox_files: dict, code: str, mode: str, tests_code: str = "") -> dict:
    """Ejecuta el código del usuario en una carpeta temporal aislada."""
    with tempfile.TemporaryDirectory(prefix="cuaderno_py_") as tmpdir:
        tmp = Path(tmpdir)
        for filename, content in sandbox_files.items():
            target = tmp / filename
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

        (tmp / "_runner.py").write_text(RUNNER_SCRIPT, encoding="utf-8")
        (tmp / "_payload.json").write_text(
            json.dumps(
                {
                    "code": code,
                    "mode": mode,
                    "tests_code": tests_code if mode == "grade" else "",
                    "initial_files": sandbox_files,
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        env["PYTHONUTF8"] = "1"

        try:
            proc = subprocess.run(
                [sys.executable, "_runner.py"],
                cwd=str(tmp),
                capture_output=True,
                text=True,
                timeout=6,
                env=env,
            )
        except subprocess.TimeoutExpired:
            return {
                "stdout": "",
                "stderr": "",
                "duration_ms": 6000.0,
                "variables": [],
                "error": {
                    "type": "TimeoutError",
                    "message": "El código tardó más de 6 segundos y se detuvo automáticamente.",
                    "line": None,
                    "hint": "Revisa si tienes un bucle while infinito o una petición a una URL externa lenta.",
                },
                "files": sandbox_files,
                "file_statuses": {k: "unchanged" for k in sandbox_files},
                "tests": [],
                "all_passed": False,
            }

        result_path = tmp / "_result.json"
        if not result_path.exists():
            return {
                "stdout": proc.stdout,
                "stderr": proc.stderr,
                "duration_ms": 0.0,
                "variables": [],
                "error": {
                    "type": "RuntimeError",
                    "message": proc.stderr.strip() or "No se pudo completar la ejecución.",
                    "line": None,
                    "hint": "Vuelve a intentarlo o revisa si el proceso terminó antes de tiempo (por ejemplo, sys.exit()).",
                },
                "files": sandbox_files,
                "file_statuses": {k: "unchanged" for k in sandbox_files},
                "tests": [],
                "all_passed": False,
            }

        return json.loads(result_path.read_text(encoding="utf-8"))


def _run_python(course, lesson, code: str, mode: str, is_sandbox: bool) -> dict:
    if is_sandbox:
        return execute_in_sandbox(course.get("playground_files", PLAYGROUND_SANDBOX_FILES), code, "run")
    return execute_in_sandbox(lesson.get("sandbox_files", {}), code, mode, lesson.get("tests_code", ""))


def _run_csharp(course, lesson, code: str, mode: str, is_sandbox: bool) -> dict:
    if is_sandbox:
        return execute_csharp_in_sandbox(
            course.get("playground_files", {}),
            code,
            "run",
            sandbox_sqlite=course.get("playground_sqlite", {}),
            allow_top_level=True,
        )
    return execute_csharp_in_sandbox(
        lesson.get("sandbox_files", {}),
        code,
        mode,
        tests_code=lesson.get("tests_code", ""),
        sandbox_sqlite=lesson.get("sandbox_sqlite", {}),
        allow_top_level=False,
    )


def _run_wpf(course, lesson, code: str, mode: str, is_sandbox: bool) -> dict:
    if is_sandbox:
        return execute_wpf_in_sandbox(kind="xaml", code=code, mode="run")
    return execute_wpf_in_sandbox(
        kind=lesson.get("kind", "xaml"),
        code=code,
        mode=mode,
        sandbox_files=lesson.get("sandbox_files", {}),
        sandbox_sqlite=lesson.get("sandbox_sqlite", {}),
        tests_code=lesson.get("tests_code", ""),
        datacontext_code=lesson.get("datacontext_code", ""),
        preview_code=lesson.get("preview_code", ""),
        lesson_id=lesson.get("id", ""),
    )


def _run_kotlin(course, lesson, code: str, mode: str, is_sandbox: bool) -> dict:
    if is_sandbox:
        return execute_kotlin_in_sandbox(
            course.get("playground_files", {}),
            code,
            "run",
            allow_top_level=True,
        )
    return execute_kotlin_in_sandbox(
        lesson.get("sandbox_files", {}),
        code,
        mode,
        tests_code=lesson.get("tests_code", ""),
        allow_top_level=False,
    )


def _run_vb(course, lesson, code: str, mode: str, is_sandbox: bool) -> dict:
    if is_sandbox:
        return execute_vb_in_sandbox(
            course.get("playground_files", {}),
            code,
            "run",
            sandbox_sqlite=course.get("playground_sqlite", {}),
            allow_top_level=True,
        )
    return execute_vb_in_sandbox(
        lesson.get("sandbox_files", {}),
        code,
        mode,
        tests_code=lesson.get("tests_code", ""),
        sandbox_sqlite=lesson.get("sandbox_sqlite", {}),
        allow_top_level=False,
    )


def _run_al(course, lesson, code: str, mode: str, is_sandbox: bool) -> dict:
    if is_sandbox:
        return execute_al_in_sandbox(
            course.get("playground_files", {}),
            code,
            "run",
            sandbox_sqlite=course.get("playground_sqlite", {}),
            allow_top_level=True,
        )
    return execute_al_in_sandbox(
        lesson.get("sandbox_files", {}),
        code,
        mode,
        tests_code=lesson.get("tests_code", ""),
        sandbox_sqlite=lesson.get("sandbox_sqlite", {}),
        preload_al=lesson.get("preload_al", ""),
        allow_top_level=False,
    )


def _run_sql(course, lesson, code: str, mode: str, is_sandbox: bool) -> dict:
    sq = course.get("playground_sqlite", {}) if is_sandbox else lesson.get("sandbox_sqlite", {})
    return execute_sql_in_sandbox(sq, code, "run" if is_sandbox else mode, "" if is_sandbox else lesson.get("tests_code", ""))


def _run_nocode(course, lesson, code: str, mode: str, is_sandbox: bool) -> dict:
    if is_sandbox or not lesson:
        return {
            "stdout": (course.get("demo_code") or "Curso teórico sin código.") + "\n",
            "stderr": "",
            "duration_ms": 1.0,
            "variables": [],
            "error": None,
            "files": {},
            "file_statuses": {},
            "tests": [],
            "all_passed": False,
        }
    return grade_nocode_exercise(lesson, code)


# Registro de motores de ejecución por lenguaje
RUNNERS = {
    "python": _run_python,
    "csharp": _run_csharp,
    "wpf": _run_wpf,
    "kotlin": _run_kotlin,
    "vb": _run_vb,
    "al": _run_al,
    "sql": _run_sql,
    "adb": _run_nocode,
}

MIME_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".svg": "image/svg+xml",
    ".ico": "image/x-icon",
}


class CourseHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_json(self, data, status=HTTPStatus.OK, extra_headers: list[tuple[str, str]] | None = None):
        raw = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        if extra_headers:
            for k, v in extra_headers:
                self.send_header(k, v)
        self.end_headers()
        self.wfile.write(raw)

    def _read_json_body(self):
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0 or length > 2_000_000:
            return None
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def _get_session_token(self) -> str:
        raw_cookie = self.headers.get("Cookie", "")
        if not raw_cookie:
            return ""
        c = SimpleCookie()
        try:
            c.load(raw_cookie)
        except Exception:
            return ""
        morsel = c.get(SESSION_COOKIE_NAME)
        return morsel.value if morsel else ""

    def _get_current_user(self) -> dict | None:
        token = self._get_session_token()
        if not token:
            return None
        try:
            return ACCOUNTS_DB.get_user_by_session(token)
        except Exception:
            return None

    def _build_session_cookie(self, token: str, clear: bool = False) -> str:
        is_https = (
            (self.headers.get("X-Forwarded-Proto") or "").strip().lower() == "https"
            or (self.headers.get("CF-Visitor") or "").find('"https"') != -1
        )
        parts = [f"{SESSION_COOKIE_NAME}={'' if clear else token}", "Path=/", "HttpOnly", "SameSite=Lax"]
        parts.append("Max-Age=0" if clear else f"Max-Age={SESSION_TTL_SECONDS}")
        if is_https:
            parts.append("Secure")
        return "; ".join(parts)

    def _client_ip(self) -> str:
        cf_ip = (self.headers.get("CF-Connecting-IP") or "").strip()
        if cf_ip:
            return cf_ip
        xff = (self.headers.get("X-Forwarded-For") or "").split(",")[0].strip()
        return xff or (self.client_address[0] if self.client_address else "unknown")

    def _is_allowed_host(self, raw_host: str) -> bool:
        h = (raw_host or "").strip().lower()
        if not h:
            return True
        if "://" in h:
            h = urlparse(h).hostname or ""
        else:
            h = h.split(":")[0]
        return h in ALLOWED_HOSTS

    def _check_local_csrf(self, require_json: bool = True) -> bool:
        """Protege contra CSRF desde sitios externos hacia 127.0.0.1 o dominios autorizados."""
        host = (self.headers.get("Host") or "").strip().lower()
        if host and not self._is_allowed_host(host):
            self._send_json({"error": "Host no autorizado"}, status=HTTPStatus.FORBIDDEN)
            return False
        sfs = (self.headers.get("Sec-Fetch-Site") or "").strip().lower()
        if sfs and sfs not in ("same-origin", "none"):
            self._send_json({"error": "Petición cross-site bloqueada"}, status=HTTPStatus.FORBIDDEN)
            return False
        origin = (self.headers.get("Origin") or "").strip().lower()
        if origin and not self._is_allowed_host(origin):
            self._send_json({"error": "Origen no autorizado"}, status=HTTPStatus.FORBIDDEN)
            return False
        if require_json:
            length = int(self.headers.get("Content-Length", "0") or "0")
            if length > 0:
                ctype = (self.headers.get("Content-Type") or "").lower()
                if "application/json" not in ctype:
                    self._send_json(
                        {"error": "Se requiere Content-Type: application/json"},
                        status=HTTPStatus.UNSUPPORTED_MEDIA_TYPE,
                    )
                    return False
        return True

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/languages":
            return self._send_json({"languages": get_languages_catalog()})

        if path == "/api/search-index":
            return self._send_json({"items": get_global_catalog_index()})

        if path == "/api/health":
            params = parse_qs(parsed.query)
            force = params.get("refresh", ["0"])[0] == "1"
            return self._send_json(compute_environment_health(force=force))

        if path == "/api/auth/me":
            user = self._get_current_user()
            return self._send_json({
                "authenticated": user is not None,
                "user": user,
                "backend": ACCOUNTS_DB.backend,
            })

        if path == "/api/progress":
            user = self._get_current_user()
            if user is not None:
                try:
                    saved, updated_at = ACCOUNTS_DB.get_progress(user["id"])
                    return self._send_json({
                        "found": saved is not None,
                        "data": saved,
                        "updated_at": updated_at,
                        "source": "account",
                        "user": user,
                    })
                except Exception as exc:
                    return self._send_json(
                        {"error": f"No se pudo leer el progreso de tu cuenta: {exc}"},
                        status=HTTPStatus.SERVICE_UNAVAILABLE,
                    )
            if PUBLIC_MODE:
                return self._send_json({"found": False, "data": None, "public_mode": True, "source": "local"})
            saved = _read_disk_progress()
            return self._send_json({"found": saved is not None, "data": saved, "source": "disk"})

        if path == "/api/custom-exercises":
            if PUBLIC_MODE:
                return self._send_json({"items": [], "public_mode": True})
            return self._send_json({"items": _read_custom_exercises()})

        if path == "/api/tutor/status":
            return self._send_json(get_public_tutor_status())

        if path.startswith("/api/courses/"):
            lang_id = path.split("/api/courses/", 1)[1].strip("/")
            course = get_course(lang_id)
            if not course:
                return self._send_json({"error": "Lenguaje no encontrado"}, status=HTTPStatus.NOT_FOUND)
            if course["status"] != "available":
                return self._send_json(
                    {
                        "language": serialize_language_meta(course),
                        "available": False,
                        "message": f"El curso de {course['name']} aún está en preparación.",
                    },
                    status=HTTPStatus.NOT_FOUND,
                )
            data = dict(course["get_curriculum"]())
            data["language"] = serialize_language_meta(course)
            return self._send_json(data)

        if path == "/api/curriculum":
            course = get_course("python")
            data = dict(get_public_curriculum())
            data["language"] = serialize_language_meta(course)
            return self._send_json(data)

        if path == "/api/mock/libros":
            params = parse_qs(parsed.query)
            cat = params.get("categoria", [None])[0]
            disp = params.get("disponible", [None])[0]
            datos = MOCK_LIBROS
            if cat:
                datos = [b for b in datos if b["categoria"].lower() == cat.lower()]
            if disp in ("true", "false"):
                flag = disp == "true"
                datos = [b for b in datos if b["disponible"] is flag]
            return self._send_json(datos)

        if path == "/api/mock/clima":
            params = parse_qs(parsed.query)
            ciudad = (params.get("ciudad", [""])[0] or "").strip().lower()
            if ciudad in MOCK_CLIMA:
                return self._send_json(MOCK_CLIMA[ciudad])
            return self._send_json(
                {
                    "error": f"Ciudad '{ciudad}' no encontrada",
                    "disponibles": [v["ciudad"] for v in MOCK_CLIMA.values()],
                },
                status=HTTPStatus.NOT_FOUND,
            )

        if path == "/api/mock/notas":
            with MOCK_LOCK:
                return self._send_json(list(MOCK_NOTAS))

        # Archivos estáticos
        rel = "index.html" if path == "/" else path.lstrip("/")
        file_path = (STATIC_DIR / rel).resolve()
        if not str(file_path).startswith(str(STATIC_DIR.resolve())) or not file_path.is_file():
            self.send_error(HTTPStatus.NOT_FOUND, "Recurso no encontrado")
            return

        content = file_path.read_bytes()
        ctype = MIME_TYPES.get(file_path.suffix.lower(), "application/octet-stream")
        if rel == "index.html":
            html_txt = content.decode("utf-8")
            for asset in ("styles.css", "extras-data.js", "app.js"):
                ap = STATIC_DIR / asset
                if ap.exists():
                    v = int(ap.stat().st_mtime)
                    html_txt = html_txt.replace(f'/{asset}"', f'/{asset}?v={v}"')
            content = html_txt.encode("utf-8")
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store" if rel == "index.html" else "no-cache")
        self.end_headers()
        self.wfile.write(content)

    def do_POST(self):
        if not self._check_local_csrf(require_json=True):
            return
        parsed = urlparse(self.path)
        path = parsed.path

        if path in ("/api/run", "/api/grade"):
            try:
                body = self._read_json_body()
            except Exception:
                return self._send_json({"error": "JSON inválido"}, status=HTTPStatus.BAD_REQUEST)

            if not isinstance(body, dict):
                return self._send_json({"error": "Cuerpo vacío"}, status=HTTPStatus.BAD_REQUEST)

            lang_id = body.get("language", "python")
            lesson_id = body.get("lesson_id", "")
            code = body.get("code", "")

            course = get_course(lang_id)
            runner = RUNNERS.get(lang_id)
            if not course or course["status"] != "available" or not runner:
                return self._send_json(
                    {"error": f"El motor de ejecución para '{lang_id}' aún no está disponible."},
                    status=HTTPStatus.NOT_IMPLEMENTED,
                )

            if not _allow_rate_limit(self._client_ip(), "exec", limit=25, window_s=60.0):
                return self._send_json(
                    {"error": "Demasiadas ejecuciones seguidas. Espera unos segundos."},
                    status=HTTPStatus.TOO_MANY_REQUESTS,
                )

            blocked_msg = _check_public_sandbox_code(lang_id, code)
            if blocked_msg:
                return self._send_json({
                    "stdout": "",
                    "stderr": "",
                    "duration_ms": 0,
                    "variables": [],
                    "error": {"type": "SeguridadSandbox", "message": blocked_msg, "line": None, "hint": "Usa solo las bibliotecas de práctica permitidas en este curso."},
                    "files": {},
                    "file_statuses": {},
                    "tests": [],
                    "all_passed": False,
                })

            if lesson_id == "__sandbox__":
                try:
                    with EXEC_SEMAPHORE:
                        result = runner(course, None, code, "run", True)
                except Exception as exc:
                    result = {
                        "stdout": "",
                        "stderr": "",
                        "duration_ms": 0,
                        "variables": [],
                        "error": {"type": type(exc).__name__, "message": str(exc), "line": None, "hint": "Error interno al ejecutar el sandbox."},
                        "files": {},
                        "file_statuses": {},
                        "tests": [],
                        "all_passed": False,
                    }
                return self._send_json(result)

            lesson = course["get_lesson"](lesson_id)
            if not lesson:
                return self._send_json({"error": "Lección no encontrada"}, status=HTTPStatus.NOT_FOUND)

            mode = "grade" if path == "/api/grade" else "run"
            try:
                with EXEC_SEMAPHORE:
                    result = runner(course, lesson, code, mode, False)
            except Exception as exc:
                result = {
                    "stdout": "",
                    "stderr": "",
                    "duration_ms": 0,
                    "variables": [],
                    "error": {"type": type(exc).__name__, "message": str(exc), "line": None, "hint": "Error interno al ejecutar el ejercicio."},
                    "files": {},
                    "file_statuses": {},
                    "tests": [],
                    "all_passed": False,
                }
            return self._send_json(result)

        if path == "/api/mock/notas":
            if not _allow_rate_limit(self._client_ip(), "mock", limit=40, window_s=60.0):
                return self._send_json({"error": "Demasiadas peticiones. Espera unos segundos."}, status=HTTPStatus.TOO_MANY_REQUESTS)
            try:
                body = self._read_json_body()
            except Exception:
                return self._send_json({"error": "El cuerpo debe ser JSON válido"}, status=HTTPStatus.BAD_REQUEST)

            if not isinstance(body, dict) or not str(body.get("titulo", "")).strip() or not str(body.get("texto", "")).strip():
                return self._send_json(
                    {"error": "Se requieren los campos no vacíos 'titulo' y 'texto'"},
                    status=HTTPStatus.BAD_REQUEST,
                )

            with MOCK_LOCK:
                nuevo_id = (MOCK_NOTAS[-1]["id"] + 1) if MOCK_NOTAS else 1
                nota = {
                    "id": nuevo_id,
                    "titulo": str(body["titulo"]).strip()[:120],
                    "texto": str(body["texto"]).strip()[:1000],
                }
                MOCK_NOTAS.append(nota)
                if len(MOCK_NOTAS) > 50:
                    del MOCK_NOTAS[1:-40]
            return self._send_json(nota, status=HTTPStatus.CREATED)

        if path == "/api/mock/reset":
            with MOCK_LOCK:
                MOCK_NOTAS.clear()
                MOCK_NOTAS.extend(dict(n) for n in INITIAL_NOTAS)
            return self._send_json({"ok": True, "notas": list(MOCK_NOTAS)})

        if path == "/api/sql-sandbox":
            if not _allow_rate_limit(self._client_ip(), "sql", limit=40, window_s=60.0):
                return self._send_json({"ok": False, "error": "Demasiadas consultas SQL. Espera unos segundos."}, status=HTTPStatus.TOO_MANY_REQUESTS)
            try:
                body = self._read_json_body() or {}
            except Exception:
                return self._send_json({"ok": False, "error": "JSON inválido"}, status=HTTPStatus.BAD_REQUEST)
            sql = str(body.get("sql", ""))
            if len(sql) > 20_000:
                return self._send_json({"ok": False, "error": "Consulta demasiado larga"}, status=HTTPStatus.BAD_REQUEST)
            return self._send_json(execute_sql_sandbox(sql, reset=bool(body.get("reset", False))))

        if path == "/api/auth/register":
            if not _allow_rate_limit(self._client_ip(), "auth", limit=10, window_s=60.0):
                return self._send_json(
                    {"error": "Demasiados intentos seguidos. Espera un minuto."},
                    status=HTTPStatus.TOO_MANY_REQUESTS,
                )
            try:
                body = self._read_json_body()
            except Exception:
                return self._send_json({"error": "JSON inválido"}, status=HTTPStatus.BAD_REQUEST)
            if not isinstance(body, dict):
                return self._send_json({"error": "Datos incompletos"}, status=HTTPStatus.BAD_REQUEST)
            try:
                user, err = ACCOUNTS_DB.register_user(
                    username=str(body.get("username", "")),
                    password=str(body.get("password", "")),
                    email=str(body.get("email", "")),
                    display_name=str(body.get("display_name", "")),
                )
            except Exception as exc:
                return self._send_json(
                    {"error": f"Error al conectar con la base de datos: {exc}"},
                    status=HTTPStatus.SERVICE_UNAVAILABLE,
                )
            if err or not user:
                return self._send_json({"error": err or "No se pudo crear la cuenta"}, status=HTTPStatus.BAD_REQUEST)

            token = ACCOUNTS_DB.create_session(user["id"])
            local_prog = body.get("local_progress")
            saved_prog = None
            if isinstance(local_prog, dict):
                try:
                    ACCOUNTS_DB.save_progress(user["id"], local_prog)
                    saved_prog = local_prog
                except Exception:
                    pass
            return self._send_json(
                {"ok": True, "user": user, "progress": saved_prog},
                status=HTTPStatus.CREATED,
                extra_headers=[("Set-Cookie", self._build_session_cookie(token))],
            )

        if path == "/api/auth/login":
            if not _allow_rate_limit(self._client_ip(), "auth", limit=15, window_s=60.0):
                return self._send_json(
                    {"error": "Demasiados intentos de inicio de sesión. Espera un minuto."},
                    status=HTTPStatus.TOO_MANY_REQUESTS,
                )
            try:
                body = self._read_json_body()
            except Exception:
                return self._send_json({"error": "JSON inválido"}, status=HTTPStatus.BAD_REQUEST)
            if not isinstance(body, dict):
                return self._send_json({"error": "Datos incompletos"}, status=HTTPStatus.BAD_REQUEST)
            try:
                user, err = ACCOUNTS_DB.authenticate_user(
                    identifier=str(body.get("identifier") or body.get("username") or body.get("email") or ""),
                    password=str(body.get("password", "")),
                )
            except Exception as exc:
                return self._send_json(
                    {"error": f"Error al conectar con la base de datos: {exc}"},
                    status=HTTPStatus.SERVICE_UNAVAILABLE,
                )
            if err or not user:
                return self._send_json({"error": err or "Credenciales inválidas"}, status=HTTPStatus.UNAUTHORIZED)

            token = ACCOUNTS_DB.create_session(user["id"])
            saved_prog, updated_at = ACCOUNTS_DB.get_progress(user["id"])
            return self._send_json(
                {"ok": True, "user": user, "progress": saved_prog, "updated_at": updated_at},
                extra_headers=[("Set-Cookie", self._build_session_cookie(token))],
            )

        if path == "/api/auth/logout":
            token = self._get_session_token()
            if token:
                try:
                    ACCOUNTS_DB.delete_session(token)
                except Exception:
                    pass
            return self._send_json(
                {"ok": True},
                extra_headers=[("Set-Cookie", self._build_session_cookie("", clear=True))],
            )

        if path == "/api/auth/profile":
            user = self._get_current_user()
            if not user:
                return self._send_json({"error": "Debes iniciar sesión primero."}, status=HTTPStatus.UNAUTHORIZED)
            try:
                body = self._read_json_body()
            except Exception:
                return self._send_json({"error": "JSON inválido"}, status=HTTPStatus.BAD_REQUEST)
            if not isinstance(body, dict):
                return self._send_json({"error": "Datos incompletos"}, status=HTTPStatus.BAD_REQUEST)
            try:
                updated, err = ACCOUNTS_DB.update_profile(
                    user_id=user["id"],
                    display_name=body.get("display_name") if "display_name" in body else None,
                    email=body.get("email") if "email" in body else None,
                    current_password=str(body.get("current_password", "")),
                    new_password=str(body.get("new_password", "")),
                )
            except Exception as exc:
                return self._send_json(
                    {"error": f"Error al actualizar el perfil: {exc}"},
                    status=HTTPStatus.SERVICE_UNAVAILABLE,
                )
            if err or not updated:
                return self._send_json({"error": err or "No se pudo actualizar el perfil"}, status=HTTPStatus.BAD_REQUEST)
            return self._send_json({"ok": True, "user": updated})

        if path == "/api/progress":
            try:
                body = self._read_json_body()
            except Exception:
                return self._send_json({"error": "JSON inválido"}, status=HTTPStatus.BAD_REQUEST)
            if not isinstance(body, dict):
                return self._send_json({"error": "Se esperaba un objeto JSON"}, status=HTTPStatus.BAD_REQUEST)
            user = self._get_current_user()
            if user is not None:
                try:
                    return self._send_json(ACCOUNTS_DB.save_progress(user["id"], body))
                except ValueError as exc:
                    return self._send_json({"error": str(exc)}, status=HTTPStatus.BAD_REQUEST)
                except Exception as exc:
                    return self._send_json(
                        {"error": f"No se pudo guardar el progreso en la nube: {exc}"},
                        status=HTTPStatus.SERVICE_UNAVAILABLE,
                    )
            if PUBLIC_MODE:
                return self._send_json({"ok": True, "public_mode": True, "source": "local"})
            return self._send_json(_write_disk_progress(body))

        if path == "/api/custom-exercises":
            if PUBLIC_MODE:
                return self._send_json(
                    {"error": "En el servidor público los ejercicios propios no se guardan en disco."},
                    status=HTTPStatus.FORBIDDEN,
                )
            try:
                body = self._read_json_body()
            except Exception:
                return self._send_json({"error": "JSON inválido"}, status=HTTPStatus.BAD_REQUEST)
            if not isinstance(body, dict) or not str(body.get("title", "")).strip():
                return self._send_json({"error": "El ejercicio necesita un título"}, status=HTTPStatus.BAD_REQUEST)
            lang = str(body.get("language", "python")).strip().lower()
            if lang not in RUNNERS:
                return self._send_json({"error": f"Lenguaje no soportado: {lang}"}, status=HTTPStatus.BAD_REQUEST)
            items = _read_custom_exercises()
            ex_id = str(body.get("id") or f"custom-{int(time.time() * 1000)}")
            checks = [str(c).strip() for c in (body.get("checks") or []) if str(c).strip()][:8]
            entry = {
                "id": ex_id,
                "title": str(body["title"]).strip()[:80],
                "language": lang,
                "level": str(body.get("level", "Personalizado")).strip()[:24],
                "task": str(body.get("task", "")).strip()[:600],
                "starter_code": str(body.get("starter_code", ""))[:12000],
                "checks": checks,
                "updated_at": time.strftime("%Y-%m-%d %H:%M"),
            }
            items = [x for x in items if x.get("id") != ex_id]
            items.insert(0, entry)
            _write_custom_exercises(items[:60])
            return self._send_json({"ok": True, "item": entry, "items": items[:60]}, status=HTTPStatus.CREATED)

        if path == "/api/custom-exercises/run":
            if not _allow_rate_limit(self._client_ip(), "exec", limit=25, window_s=60.0):
                return self._send_json(
                    {"error": "Demasiadas ejecuciones seguidas. Espera unos segundos."},
                    status=HTTPStatus.TOO_MANY_REQUESTS,
                )
            try:
                body = self._read_json_body()
            except Exception:
                return self._send_json({"error": "JSON inválido"}, status=HTTPStatus.BAD_REQUEST)
            if not isinstance(body, dict):
                return self._send_json({"error": "Cuerpo vacío"}, status=HTTPStatus.BAD_REQUEST)
            lang = str(body.get("language", "python")).strip().lower()
            code = str(body.get("code", ""))
            checks = [str(c) for c in (body.get("checks") or []) if str(c).strip()][:8]
            course = get_course(lang)
            runner = RUNNERS.get(lang)
            if not course or not runner:
                return self._send_json({"error": "Lenguaje no soportado"}, status=HTTPStatus.BAD_REQUEST)
            blocked_msg = _check_public_sandbox_code(lang, code)
            if blocked_msg:
                return self._send_json({
                    "stdout": "",
                    "stderr": "",
                    "duration_ms": 0,
                    "variables": [],
                    "error": {"type": "SeguridadSandbox", "message": blocked_msg, "line": None, "hint": "Usa solo las bibliotecas permitidas."},
                    "files": {},
                    "file_statuses": {},
                    "tests": [],
                    "all_passed": False,
                })
            with EXEC_SEMAPHORE:
                res = runner(course, None, code, "run", True)
            out_txt = res.get("stdout") or ""
            test_rows = []
            if res.get("error") is None and checks:
                for expected in checks:
                    ok_c = expected in out_txt
                    test_rows.append({
                        "name": f"La salida contiene «{expected}»",
                        "passed": ok_c,
                        "detail": "" if ok_c else f"Salida actual: {out_txt.strip()[:140] or '(vacía)'}",
                    })
            res["tests"] = test_rows
            res["all_passed"] = len(test_rows) > 0 and all(t["passed"] for t in test_rows) and res.get("error") is None
            return self._send_json(res)

        if path == "/api/tutor/config":
            if PUBLIC_MODE:
                return self._send_json(
                    {"error": "En modo público tu API Key de Gemini se guarda solo en tu navegador."},
                    status=HTTPStatus.FORBIDDEN,
                )
            try:
                body = self._read_json_body()
            except Exception:
                return self._send_json({"error": "JSON inválido"}, status=HTTPStatus.BAD_REQUEST)
            if not isinstance(body, dict):
                return self._send_json({"error": "Se esperaba objeto JSON"}, status=HTTPStatus.BAD_REQUEST)
            save_tutor_config(body)
            return self._send_json({"ok": True, "status": get_public_tutor_status()})

        if path == "/api/tutor/ask":
            if not _allow_rate_limit(self._client_ip(), "tutor", limit=15, window_s=60.0):
                return self._send_json(
                    {"error": "Demasiadas consultas al Tutor IA. Espera un minuto."},
                    status=HTTPStatus.TOO_MANY_REQUESTS,
                )
            try:
                body = self._read_json_body()
            except Exception:
                return self._send_json({"error": "JSON inválido"}, status=HTTPStatus.BAD_REQUEST)
            if not isinstance(body, dict):
                return self._send_json({"error": "Cuerpo vacío"}, status=HTTPStatus.BAD_REQUEST)
            lang_id = str(body.get("language", "python")).strip().lower()
            lesson_id = str(body.get("lesson_id", "")).strip()
            question = str(body.get("question", "")).strip()
            if not question:
                return self._send_json({"error": "Escribe tu pregunta para el tutor"}, status=HTTPStatus.BAD_REQUEST)
            course = get_course(lang_id)
            if not course:
                return self._send_json({"error": "Lenguaje no encontrado"}, status=HTTPStatus.NOT_FOUND)
            lesson = course["get_lesson"](lesson_id) if lesson_id else None
            if not lesson:
                lesson = {
                    "title": f"Laboratorio libre de {course['name']}",
                    "task": "Práctica libre en el laboratorio.",
                    "requirements": [],
                    "hints": [],
                    "starter_code": "",
                    "solution": "",
                }
            res = ask_tutor(
                lang_name=course["name"],
                lesson=lesson,
                question=question[:1200],
                user_code=str(body.get("code", ""))[:12000],
                attempts=int(body.get("attempts", 0) or 0),
                last_result=body.get("last_result") if isinstance(body.get("last_result"), dict) else None,
                history=body.get("history") if isinstance(body.get("history"), list) else [],
                api_key_override=str(body.get("api_key", ""))[:200],
                model_override=str(body.get("cloud_model", ""))[:80],
            )
            return self._send_json(res)

        self.send_error(HTTPStatus.NOT_FOUND, "Endpoint no encontrado")

    def do_DELETE(self):
        if not self._check_local_csrf(require_json=False):
            return
        parsed = urlparse(self.path)
        path = parsed.path
        if path.startswith("/api/custom-exercises/"):
            if PUBLIC_MODE:
                return self._send_json(
                    {"error": "En el servidor público no se pueden borrar ejercicios del disco."},
                    status=HTTPStatus.FORBIDDEN,
                )
            ex_id = path.split("/api/custom-exercises/", 1)[1].strip("/")
            items = _read_custom_exercises()
            new_items = [x for x in items if x.get("id") != ex_id]
            if len(new_items) == len(items):
                return self._send_json({"error": "Ejercicio no encontrado"}, status=HTTPStatus.NOT_FOUND)
            _write_custom_exercises(new_items)
            return self._send_json({"ok": True, "items": new_items})
        if path.startswith("/api/mock/notas/"):
            id_str = path.rsplit("/", 1)[-1]
            if not id_str.isdigit():
                return self._send_json({"error": "ID inválido"}, status=HTTPStatus.BAD_REQUEST)
            target_id = int(id_str)
            with MOCK_LOCK:
                idx = next((i for i, n in enumerate(MOCK_NOTAS) if n["id"] == target_id), None)
                if idx is None:
                    return self._send_json({"error": "Nota no encontrada"}, status=HTTPStatus.NOT_FOUND)
                removed = MOCK_NOTAS.pop(idx)
            return self._send_json({"eliminada": removed})

        self.send_error(HTTPStatus.NOT_FOUND, "Endpoint no encontrado")


def main():
    try:
        server = ThreadingHTTPServer((HOST, PORT), CourseHandler)
    except OSError as exc:
        print(f"No se pudo iniciar en http://{HOST}:{PORT} ({exc}). ¿Ya está abierto el curso?")
        sys.exit(1)

    ok_db, err_db = ACCOUNTS_DB.ensure_schema()
    if ok_db:
        print(f"Base de datos de cuentas lista ({ACCOUNTS_DB.backend.upper()}).")
    else:
        print(f"[AVISO] Base de datos de cuentas ({ACCOUNTS_DB.backend.upper()}) no disponible al arrancar: {err_db}")

    url = f"http://{HOST}:{PORT}"
    print(f"Taller de Código activo en {url}")
    print("Pulsa Ctrl+C para detener el servidor.")
    if "--no-browser" not in sys.argv:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
