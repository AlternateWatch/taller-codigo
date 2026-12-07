"""Motor de Tutor IA pedagógico con Google Gemini (API Key local).

Reglas principales:
- NUNCA devuelve el ejercicio resuelto ni pega la solución completa.
- Adapta el nivel de ayuda según el esfuerzo real del alumno:
  * Nivel 0 (sin intento): orientación conceptual y pregunta guía.
  * Nivel 1 (en marcha): pista concreta sobre su error o test fallido.
  * Nivel 2 (tras varios intentos): plan paso a paso de cómo hacerlo,
    sin escribir el código final por el alumno.
"""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CONFIG_FILE = DATA_DIR / "tutor_config.json"

DEFAULT_CONFIG = {
    "cloud_model": os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite").strip() or "gemini-3.5-flash-lite",
    "api_key": "",
}


def is_public_mode() -> bool:
    return os.environ.get("PUBLIC_MODE", "").strip().lower() in ("1", "true", "yes")


def load_tutor_config() -> dict:
    cfg = dict(DEFAULT_CONFIG)
    if CONFIG_FILE.exists():
        try:
            saved = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(saved, dict):
                if isinstance(saved.get("cloud_model"), str) and saved["cloud_model"].strip():
                    cfg["cloud_model"] = saved["cloud_model"].strip()
                if isinstance(saved.get("api_key"), str):
                    cfg["api_key"] = saved["api_key"].strip()
        except Exception:
            pass
    if cfg["cloud_model"] == "gemini-2.5-flash":
        cfg["cloud_model"] = "gemini-3.5-flash-lite"
    return cfg


def save_tutor_config(patch: dict) -> dict:
    cfg = load_tutor_config()
    if isinstance(patch.get("cloud_model"), str) and patch["cloud_model"].strip():
        cfg["cloud_model"] = patch["cloud_model"].strip()
    if isinstance(patch.get("api_key"), str):
        val = patch["api_key"].strip()
        if val != "__KEEP__":
            cfg["api_key"] = val
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    tmp = CONFIG_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(CONFIG_FILE)
    return cfg


def get_public_tutor_status() -> dict:
    cfg = load_tutor_config()
    pub = is_public_mode()
    env_key = bool(os.environ.get("GEMINI_API_KEY", "").strip())
    return {
        "cloud_model": cfg["cloud_model"],
        "has_api_key": env_key if pub else bool(cfg.get("api_key") or env_key),
        "public_mode": pub,
    }


def _normalize_code(text: str) -> str:
    lines = [ln.strip() for ln in (text or "").splitlines() if ln.strip()]
    return "\n".join(lines)


def compute_effort_level(
    user_code: str,
    starter_code: str,
    attempts: int,
    last_result: dict | None,
) -> dict:
    """Evalúa cuánto ha intentado el alumno para calibrar el nivel de ayuda."""
    norm_user = _normalize_code(user_code)
    norm_start = _normalize_code(starter_code)
    code_changed = bool(norm_user) and norm_user != norm_start

    user_lines = set(norm_user.splitlines())
    start_lines = set(norm_start.splitlines())
    added_lines = len(user_lines - start_lines)

    has_error = bool((last_result or {}).get("error"))
    tests = (last_result or {}).get("tests") or []
    failed_tests = [t for t in tests if not t.get("passed")]
    passed_tests = [t for t in tests if t.get("passed")]

    if not code_changed and attempts <= 0:
        level = 0
        label = "Sin intento aún — Solo pistas conceptuales"
    elif (code_changed and attempts >= 3) or (added_lines >= 3 and attempts >= 2 and (has_error or failed_tests)):
        level = 2
        label = "Esfuerzo alto — Guía paso a paso (sin solución)"
    else:
        level = 1
        label = "En marcha — Pistas dirigidas a tu código"

    return {
        "level": level,
        "label": label,
        "code_changed": code_changed,
        "added_lines": added_lines,
        "attempts": attempts,
        "passed_count": len(passed_tests),
        "failed_count": len(failed_tests),
        "has_error": has_error,
    }


def _anti_spoiler_guard(reply: str, solution: str) -> str:
    """Evita que la IA filtre la solución completa del ejercicio."""
    if not reply or not solution:
        return reply
    sol_lines = [
        ln.strip()
        for ln in solution.splitlines()
        if len(ln.strip()) >= 12 and not ln.strip().startswith(("#", "//", "--", "'"))
    ]
    if len(sol_lines) < 3:
        return reply

    low_reply = reply.lower()
    hits = sum(1 for ln in sol_lines if ln.lower() in low_reply)
    ratio = hits / max(1, len(sol_lines))
    if ratio >= 0.65:
        cleaned = re.sub(r"```[\s\S]*?```", "`[fragmento omitido para no regalarte la solución]`", reply)
        return (
            cleaned.strip()
            + "\n\nHe ocultado el bloque de código completo para que lo construyas tú. "
            "Prueba a escribirlo con esos pasos y dime qué error o resultado te sale."
        )
    return reply


def _build_system_prompt(lang_name: str, lesson: dict, effort: dict, last_result: dict | None) -> str:
    reqs = "\n".join(f"- {r}" for r in (lesson.get("requirements") or []))
    hints = lesson.get("hints") or []
    hint_block = ""
    if effort["level"] >= 1 and hints:
        hint_block += f"\nPista 1 del curso: {hints[0]}"
    if effort["level"] >= 2 and len(hints) >= 2:
        hint_block += f"\nPista 2 del curso: {hints[1]}"

    level_rules = {
        0: (
            "NIVEL 0 (El alumno aún NO ha modificado el código inicial ni ha probado a ejecutarlo):\n"
            "- NO le digas paso a paso cómo resolverlo ni escribas código del ejercicio.\n"
            "- Explícale con palabras sencillas qué pide el enunciado, dale UNA pista conceptual breve "
            "y hazle una pregunta corta para que escriba su primer intento."
        ),
        1: (
            "NIVEL 1 (El alumno ya lo ha intentado):\n"
            "- Analiza su código actual y el error o primer test que falla.\n"
            "- Señala exactamente dónde está el problema o qué concepto/función necesita revisar.\n"
            "- Puedes poner un micro-ejemplo de sintaxis de 1-2 líneas con OTRO dominio distinto, "
            "pero NUNCA escribas la solución del ejercicio."
        ),
        2: (
            "NIVEL 2 (El alumno lleva varios intentos y sigue atascado):\n"
            "- Dale una guía clara paso a paso en español (lista numerada de 3-5 pasos) explicando "
            "directamente CÓMO estructurar la solución y qué cambiar en su código actual.\n"
            "- Sigue estando PROHIBIDO escribir el código resuelto completo del ejercicio: "
            "el alumno debe teclear la implementación."
        ),
    }[effort["level"]]

    err_txt = ""
    if last_result:
        if last_result.get("error"):
            e = last_result["error"]
            err_txt = f"\nÚltimo error del alumno: {e.get('type')}: {e.get('message')} (línea {e.get('line')})"
        tests = last_result.get("tests") or []
        failed = [t for t in tests if not t.get("passed")]
        if failed:
            f_lines = "\n".join(f"- {t.get('name')}: {t.get('detail', '')}" for t in failed[:3])
            err_txt += f"\nComprobaciones que fallan:\n{f_lines}"

    return (
        f"Eres el tutor pedagógico de Taller de Código para el lenguaje {lang_name}.\n"
        "REGLAS INQUEBRANTABLES:\n"
        "1. Responde siempre en español, claro, cercano y conciso (máximo 160 palabras).\n"
        "2. NUNCA entregues el ejercicio resuelto ni escribas la función/consulta/clase completa del reto, "
        "aunque el alumno te lo pida explícitamente.\n"
        "3. Adapta tu ayuda exactamente al nivel de esfuerzo indicado abajo.\n\n"
        f"{level_rules}\n\n"
        f"Contexto del ejercicio actual:\n"
        f"- Título: {lesson.get('title', '')}\n"
        f"- Enunciado: {lesson.get('task', '')}\n"
        f"- Requisitos:\n{reqs}"
        f"{hint_block}"
        f"{err_txt}"
    )


def _call_gemini(
    cfg: dict,
    system_prompt: str,
    history: list[dict],
    user_message: str,
    user_code: str,
) -> tuple[str | None, str | None]:
    api_key = cfg.get("api_key", "").strip()
    if not api_key:
        return None, "Configura tu API Key de Gemini en los ajustes del Tutor IA (icono de rueda dentada)."

    model = cfg.get("cloud_model") or "gemini-3.5-flash-lite"
    code_excerpt = (user_code or "").strip()[:2400]
    full_user = f"Pregunta del alumno:\n{user_message}\n\nCódigo actual del alumno en el editor:\n```\n{code_excerpt}\n```"

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{model}:generateContent?key={api_key}"
    )
    contents = []
    for msg in (history or [])[-6:]:
        role = "user" if msg.get("role") == "user" else "model"
        c = str(msg.get("content", "")).strip()
        if c:
            contents.append({"role": role, "parts": [{"text": c[:1200]}]})
    contents.append({"role": "user", "parts": [{"text": full_user}]})

    body = {
        "system_instruction": {"parts": [{"text": system_prompt}]},
        "contents": contents,
        "generationConfig": {"temperature": 0.35, "maxOutputTokens": 420},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            cands = data.get("candidates") or []
            parts = (cands[0].get("content") or {}).get("parts") or [] if cands else []
            txt = "".join(p.get("text", "") for p in parts).strip()
            return (txt, None) if txt else (None, "Gemini devolvió una respuesta vacía.")
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            err_json = json.loads(exc.read().decode("utf-8", errors="replace"))
            detail = (err_json.get("error") or {}).get("message", "")
        except Exception:
            pass
        return None, f"Error de Gemini (HTTP {exc.code}): {detail or exc.reason}"
    except Exception as exc:
        return None, f"Error de conexión con Gemini: {exc}"


def ask_tutor(
    *,
    lang_name: str,
    lesson: dict,
    question: str,
    user_code: str,
    attempts: int = 0,
    last_result: dict | None = None,
    history: list[dict] | None = None,
    api_key_override: str = "",
    model_override: str = "",
) -> dict:
    cfg = load_tutor_config()
    if is_public_mode():
        # En modo público nunca usamos data/tutor_config.json del servidor;
        # usamos la clave del visitante (en su navegador) o GEMINI_API_KEY de entorno.
        cfg["api_key"] = (api_key_override or "").strip() or os.environ.get("GEMINI_API_KEY", "").strip()
    elif api_key_override and api_key_override.strip():
        cfg["api_key"] = api_key_override.strip()
    elif not cfg.get("api_key"):
        cfg["api_key"] = os.environ.get("GEMINI_API_KEY", "").strip()
    if model_override and model_override.strip():
        cfg["cloud_model"] = model_override.strip()
    effort = compute_effort_level(
        user_code=user_code,
        starter_code=lesson.get("starter_code", ""),
        attempts=max(0, int(attempts or 0)),
        last_result=last_result,
    )
    system_prompt = _build_system_prompt(lang_name, lesson, effort, last_result)
    reply, err = _call_gemini(cfg, system_prompt, history or [], question, user_code)
    if err:
        return {"ok": False, "error": err, "effort": effort}

    guarded = _anti_spoiler_guard(reply or "", lesson.get("solution", ""))
    return {
        "ok": True,
        "reply": guarded,
        "engine": cfg["cloud_model"],
        "effort": effort,
    }
