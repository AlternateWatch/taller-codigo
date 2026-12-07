"""Definición del curso de Python para el registro multi-lenguaje."""

from curriculum import (
    LESSONS,
    MODULES,
    PLAYGROUND_SANDBOX_FILES,
    get_lesson_by_id,
    get_public_curriculum,
)

PYTHON_DEMO_CODE = '''import platform

ruta = ["Fundamentos", "Archivos", "APIs REST"]
version = platform.python_version()

print(f"Python {version} listo en tu equipo")
for paso, tema in enumerate(ruta, start=1):
    print(f"  {paso}. {tema}")'''

COURSE = {
    "id": "python",
    "name": "Python",
    "short": "py",
    "syntax": "python",
    "extension": ".py",
    "default_filename": "codigo.py",
    "playground_filename": "laboratorio.py",
    "status": "available",
    "runtime": "Python 3 local",
    "level_range": "De cero a práctico",
    "tagline": "De tu primera variable a archivos CSV, JSON y APIs REST",
    "description": (
        "Ideal como primer lenguaje y para automatizar tareas, analizar datos y crear servicios. "
        "Ejecutas Python real en tu equipo con corrección instantánea y sin IA."
    ),
    "lesson_count": len(LESSONS),
    "module_count": len(MODULES),
    "estimated_minutes": sum(int("".join(ch for ch in l["duration"] if ch.isdigit()) or 6) for l in LESSONS),
    "highlights": ["Fundamentos", "Estructuras", "Clases y errores", "Archivos CSV/JSON", "APIs REST"],
    "theme": {
        "primary": "#2058EC",
        "primaryDeep": "#153FB5",
        "accent": "#F59E0B",
        "accentInk": "#111A2E",
        "heroStart": "#14359E",
        "heroMid": "#1D4ED8",
        "heroEnd": "#0F769E",
        "badgeBg": "#162A5A",
        "badgeFg": "#7CC4FF",
        "badgeSub": "#FCD34D",
        "cardTint": "#EAF1FF",
        "cardBorder": "#B9D0FD",
    },
    "demo_filename": "hola_python.py",
    "demo_code": PYTHON_DEMO_CODE,
    "playground_files": PLAYGROUND_SANDBOX_FILES,
    "get_curriculum": get_public_curriculum,
    "get_lesson": get_lesson_by_id,
}
