"""Registro extensible de lenguajes de programación para Taller de Código.

Para añadir un lenguaje nuevo en el futuro:
1. Crea `courses/<lenguaje>_course.py` siguiendo la estructura de `python_course.py`.
2. Regístralo en `COURSES` con `status: "available"`.
3. Conecta su función de ejecución en `server.py` dentro de `RUNNERS`.
"""

from __future__ import annotations

from courses.adb_course import COURSE as ADB_COURSE
from courses.al_course import COURSE as AL_COURSE
from courses.csharp_course import COURSE as CSHARP_COURSE
from courses.kotlin_course import COURSE as KOTLIN_COURSE
from courses.python_course import COURSE as PYTHON_COURSE
from courses.sql_course import COURSE as SQL_COURSE
from courses.vb_course import COURSE as VB_COURSE
from courses.wpf_course import COURSE as WPF_COURSE

COURSES = [PYTHON_COURSE, CSHARP_COURSE, WPF_COURSE, KOTLIN_COURSE, VB_COURSE, AL_COURSE, SQL_COURSE, ADB_COURSE]
COURSES_BY_ID = {c["id"]: c for c in COURSES}


def serialize_language_meta(course: dict) -> dict:
    """Devuelve solo metadatos serializables a JSON para el menú y catálogo."""
    excluded = {"get_curriculum", "get_lesson", "playground_files", "playground_sqlite"}
    return {k: v for k, v in course.items() if k not in excluded}


def get_languages_catalog() -> list[dict]:
    return [serialize_language_meta(c) for c in COURSES]


def get_course(lang_id: str) -> dict | None:
    return COURSES_BY_ID.get((lang_id or "").strip().lower())


def get_global_catalog_index() -> list[dict]:
    """Índice ligero de todas las lecciones y quizzes activos (sin `solution` ni `tests_code`)."""
    items: list[dict] = []
    for c in COURSES:
        if c.get("status") != "available":
            continue
        cur = c["get_curriculum"]()
        theme = c.get("theme", {})
        for lesson in cur.get("lessons", []):
            entry = {
                "lang_id": c["id"],
                "lang_name": c["name"],
                "lang_short": c["short"],
                "color": theme.get("primary", "#2058EC"),
                "badge_bg": theme.get("badgeBg", theme.get("primary", "#2058EC")),
                "badge_fg": theme.get("badgeSub", theme.get("badgeFg", "#FFFFFF")),
                "id": lesson["id"],
                "index": lesson["index"],
                "module": lesson["module"],
                "level": lesson["level"],
                "duration": lesson.get("duration", "7 min"),
                "title": lesson["title"],
                "summary": lesson.get("summary", ""),
            }
            if lesson.get("quiz"):
                entry["quiz"] = lesson["quiz"]
            items.append(entry)
    return items
