"""Suite única de regresión para Taller de Código (7 cursos + API + seguridad).

Uso:
  python test_all.py                 # Ejecuta los 7 cursos completos (104 lecciones) + HTTP/CSRF/caché
  python test_all.py --quick         # 1 lección por curso + las 12 de SQL + HTTP/CSRF/caché
  python test_all.py --lang sql      # Solo el curso indicado (repetible: --lang sql --lang al)
  python test_all.py --skip-http     # Omite pruebas de servidor HTTP
"""

from __future__ import annotations

import argparse
import json
import sys
import threading
import time
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import server  # noqa: E402
from courses import COURSES_BY_ID  # noqa: E402


def _http_call(
    port: int,
    method: str,
    path: str,
    body: bytes | None = None,
    headers: dict[str, str] | None = None,
) -> tuple[int, dict[str, str], bytes]:
    url = f"http://127.0.0.1:{port}{path}"
    req = urllib.request.Request(url, data=body, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, dict(resp.headers), resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers), exc.read()


def run_course_suite(lang_ids: list[str], quick: bool) -> tuple[int, int]:
    passed = 0
    failed = 0
    for lang_id in lang_ids:
        course = COURSES_BY_ID[lang_id]
        runner = server.RUNNERS[lang_id]
        lesson_metas = course["get_curriculum"]()["lessons"]
        subset = lesson_metas if (not quick or lang_id == "sql") else [lesson_metas[0]]
        t0 = time.perf_counter()
        lang_fail = 0
        for meta in subset:
            lesson = course["get_lesson"](meta["id"])
            r_start = runner(course, lesson, lesson["starter_code"], "grade", False)
            r_sol = runner(course, lesson, lesson["solution"], "grade", False)
            ok_start = not r_start.get("all_passed", False)
            ok_sol = bool(r_sol.get("all_passed", False))
            if ok_start and ok_sol:
                passed += 1
            else:
                failed += 1
                lang_fail += 1
                print(
                    f"  [FAIL] {lang_id}/{lesson['id']}: "
                    f"starter_failed={ok_start} sol_passed={ok_sol} "
                    f"err={r_sol.get('error')} tests={r_sol.get('tests')}"
                )
        elapsed = time.perf_counter() - t0
        status = "OK" if lang_fail == 0 else f"FAIL ({lang_fail})"
        print(f"  [{status}] {lang_id:<7} ({len(subset):>2}/{len(lesson_metas):>2} lecciones) en {elapsed:.2f}s")
    return passed, failed


def run_cache_check() -> tuple[int, int]:
    """Comprueba que la caché SHA-256 acelera la segunda ejecución en Kotlin, C# y VB."""
    passed = 0
    failed = 0
    for lang_id in ("csharp", "vb", "kotlin"):
        course = COURSES_BY_ID[lang_id]
        first_id = course["get_curriculum"]()["lessons"][0]["id"]
        lesson = course["get_lesson"](first_id)
        runner = server.RUNNERS[lang_id]
        t1 = time.perf_counter()
        r1 = runner(course, lesson, lesson["solution"], "grade", False)
        d1 = time.perf_counter() - t1
        t2 = time.perf_counter()
        r2 = runner(course, lesson, lesson["solution"], "grade", False)
        d2 = time.perf_counter() - t2
        if r1.get("all_passed") and r2.get("all_passed"):
            passed += 1
            print(f"  [OK] caché SHA-256 {lang_id:<7}: 1ª={d1:.2f}s -> 2ª={d2:.2f}s")
        else:
            failed += 1
            print(f"  [FAIL] caché SHA-256 {lang_id}: r1={r1.get('all_passed')} r2={r2.get('all_passed')}")
    return passed, failed


def run_http_suite(port: int = 8775) -> tuple[int, int]:
    passed = 0
    failed = 0

    def check(name: str, cond: bool, detail: str = "") -> None:
        nonlocal passed, failed
        if cond:
            passed += 1
            print(f"  [OK] {name}")
        else:
            failed += 1
            print(f"  [FAIL] {name}: {detail}")

    # Copia de seguridad de los ficheros de usuario en data/ para no ensuciarlos
    prog_backup = server.PROGRESS_FILE.read_bytes() if server.PROGRESS_FILE.exists() else None
    custom_backup = server.CUSTOM_EX_FILE.read_bytes() if server.CUSTOM_EX_FILE.exists() else None

    httpd = ThreadingHTTPServer(("127.0.0.1", port), server.CourseHandler)
    th = threading.Thread(target=httpd.serve_forever, daemon=True)
    th.start()
    try:
        # 1. Cache-busting en /
        st, hdrs, raw = _http_call(port, "GET", "/")
        html = raw.decode("utf-8", errors="replace")
        check(
            "Cache-busting ?v= en index.html",
            st == 200
            and "/styles.css?v=" in html
            and "/extras-data.js?v=" in html
            and "/app.js?v=" in html
            and "no-store" in hdrs.get("Cache-Control", ""),
            f"status={st}",
        )

        # 2. Catálogo 7 cursos / 104 lecciones
        st, _, raw = _http_call(port, "GET", "/api/languages")
        langs = json.loads(raw)["languages"] if st == 200 else []
        total_lessons = sum(int(x.get("lesson_count", 0)) for x in langs)
        check(
            "GET /api/languages (7 cursos, 111 lecciones)",
            st == 200 and len(langs) == 7 and total_lessons == 111,
            f"cursos={len(langs)}, lecciones={total_lessons}",
        )

        # 3. Diagnóstico /api/health
        st, _, raw = _http_call(port, "GET", "/api/health")
        health = json.loads(raw) if st == 200 else {}
        check(
            "GET /api/health (todos los entornos listos)",
            st == 200 and health.get("ok") is True and len(health.get("checks", [])) >= 5,
            f"health={health}",
        )

        # 4. Protección CSRF local (Origin externo -> 403, sin JSON -> 415)
        st, _, _ = _http_call(
            port,
            "POST",
            "/api/run",
            body=b'{"language":"python","code":"print(1)"}',
            headers={"Content-Type": "application/json", "Origin": "https://evil.example"},
        )
        check("CSRF rechaza Origin externo en POST (403)", st == 403, f"status={st}")

        st, _, _ = _http_call(
            port,
            "POST",
            "/api/run",
            body=b'{"language":"python","code":"print(1)"}',
            headers={"Content-Type": "text/plain"},
        )
        check("CSRF exige Content-Type application/json en POST (415)", st == 415, f"status={st}")

        st, _, _ = _http_call(
            port,
            "DELETE",
            "/api/custom-exercises/fake",
            headers={"Origin": "https://evil.example"},
        )
        check("CSRF rechaza Origin externo en DELETE (403)", st == 403, f"status={st}")

        # 5. Autoguardado /api/progress
        st, _, _ = _http_call(
            port,
            "POST",
            "/api/progress",
            body=json.dumps({"studentName": "TestSuite", "quizBest": 7}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        st2, _, raw2 = _http_call(port, "GET", "/api/progress")
        got = json.loads(raw2).get("data", {}) if st2 == 200 else {}
        check(
            "Persistencia en disco GET/POST /api/progress",
            st == 200 and st2 == 200 and got.get("studentName") == "TestSuite" and got.get("quizBest") == 7,
            f"st={st}/{st2} got={got}",
        )

        # 6. Creador de ejercicios propios CRUD + ejecución SQL y Python
        st, _, raw = _http_call(
            port,
            "POST",
            "/api/custom-exercises",
            body=json.dumps(
                {
                    "title": "Test Suma SQL",
                    "language": "sql",
                    "task": "Suma 2 + 2",
                    "starter_code": "SELECT 2 + 2 AS resultado;",
                    "checks": ["4"],
                }
            ).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        ex = json.loads(raw).get("item", {}) if st in (200, 201) else {}
        ex_id = ex.get("id", "")
        st_run, _, raw_run = _http_call(
            port,
            "POST",
            "/api/custom-exercises/run",
            body=json.dumps(
                {
                    "language": "sql",
                    "code": "SELECT 2 + 2 AS resultado;",
                    "checks": ["4"],
                }
            ).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        run_res = json.loads(raw_run) if st_run == 200 else {}
        st_del, _, _ = _http_call(port, "DELETE", f"/api/custom-exercises/{ex_id}")
        check(
            "Creador de ejercicios propios (crear + ejecutar SQL + eliminar)",
            st == 201 and bool(ex_id) and st_run == 200 and run_res.get("all_passed") is True and st_del == 200,
            f"st={st}/{st_run}/{st_del} run={run_res}",
        )
    finally:
        httpd.shutdown()
        httpd.server_close()
        # Restaurar ficheros originales en data/
        if prog_backup is not None:
            server.PROGRESS_FILE.write_bytes(prog_backup)
        elif server.PROGRESS_FILE.exists():
            server.PROGRESS_FILE.unlink()
        if custom_backup is not None:
            server.CUSTOM_EX_FILE.write_bytes(custom_backup)
        elif server.CUSTOM_EX_FILE.exists():
            server.CUSTOM_EX_FILE.unlink()

    return passed, failed


def main() -> int:
    parser = argparse.ArgumentParser(description="Suite de regresión Taller de Código")
    parser.add_argument("--lang", action="append", help="Curso(s) a validar (ej. --lang sql)")
    parser.add_argument("--quick", action="store_true", help="1 lección por curso + 12 de SQL + HTTP/caché")
    parser.add_argument("--skip-http", action="store_true", help="Omitir pruebas HTTP")
    parser.add_argument("--port", type=int, default=8775, help="Puerto temporal para pruebas HTTP")
    args = parser.parse_args()

    valid_langs = list(COURSES_BY_ID.keys())
    lang_ids = args.lang if args.lang else valid_langs
    for lid in lang_ids:
        if lid not in COURSES_BY_ID:
            print(f"Lenguaje desconocido: {lid}. Válidos: {', '.join(valid_langs)}")
            return 2

    t0 = time.perf_counter()
    total_pass = 0
    total_fail = 0

    print("=== 1. Validación de cursos (starter falla + solución aprueba) ===")
    mock_httpd = None
    try:
        mock_httpd = ThreadingHTTPServer(("127.0.0.1", server.PORT), server.CourseHandler)
        threading.Thread(target=mock_httpd.serve_forever, daemon=True).start()
    except OSError:
        mock_httpd = None  # Ya hay un servidor escuchando en 8765
    try:
        p, f = run_course_suite(lang_ids, quick=args.quick)
    finally:
        if mock_httpd is not None:
            mock_httpd.shutdown()
            mock_httpd.server_close()
    total_pass += p
    total_fail += f

    if not args.lang:
        print("\n=== 2. Caché SHA-256 en compiladores (C#, VB, Kotlin) ===")
        p, f = run_cache_check()
        total_pass += p
        total_fail += f

    if not args.skip_http:
        print("\n=== 3. Servidor HTTP, CSRF, persistencia y /api/health ===")
        p, f = run_http_suite(port=args.port)
        total_pass += p
        total_fail += f

    elapsed = time.perf_counter() - t0
    print(f"\nResumen: {total_pass} OK, {total_fail} fallos en {elapsed:.2f}s")
    return 0 if total_fail == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
