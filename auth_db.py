"""Gestión de cuentas de usuario, sesiones y progreso en la nube (MySQL / SQLite).

Si se configuran las variables de entorno de MySQL (MYSQL_HOST o DATABASE_URL),
conecta a MySQL con PyMySQL y crea las tablas automáticamente al arrancar.
Si no hay MySQL configurado (por ejemplo en desarrollo local o tests),
usa SQLite en `data/taller_accounts.db` de forma transparente.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
import secrets
import sqlite3
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlparse

try:
    import pymysql
    import pymysql.cursors
except ImportError:
    pymysql = None

SESSION_COOKIE_NAME = "taller_session"
SESSION_TTL_SECONDS = 30 * 24 * 3600  # 30 días

USERNAME_RE = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9._-]{2,29}$")
EMAIL_RE = re.compile(r"^[^@\s]{1,64}@[^@\s]{1,120}\.[^@\s]{2,}$")


def _utc_now_str() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")


def _utc_future_str(seconds: int) -> str:
    return datetime.fromtimestamp(time.time() + seconds, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S")


def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    n, r, p = 16384, 8, 1
    dk = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=n, r=r, p=p, dklen=32)
    return f"scrypt${n}${r}${p}${salt.hex()}${dk.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        parts = stored_hash.split("$")
        if len(parts) != 6 or parts[0] != "scrypt":
            return False
        n, r, p = int(parts[1]), int(parts[2]), int(parts[3])
        salt = bytes.fromhex(parts[4])
        expected = bytes.fromhex(parts[5])
        actual = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=n, r=r, p=p, dklen=len(expected))
        return hmac.compare_digest(actual, expected)
    except Exception:
        return False


def hash_token(raw_token: str) -> str:
    return hashlib.sha256(raw_token.encode("utf-8")).hexdigest()


def _parse_mysql_config() -> dict | None:
    db_url = os.environ.get("DATABASE_URL", "").strip()
    if db_url.startswith(("mysql://", "mysql+pymysql://", "mariadb://")):
        parsed = urlparse(db_url)
        return {
            "host": parsed.hostname or "127.0.0.1",
            "port": parsed.port or 3306,
            "user": unquote(parsed.username or ""),
            "password": unquote(parsed.password or ""),
            "database": (parsed.path or "").lstrip("/"),
        }

    host = os.environ.get("MYSQL_HOST", "").strip()
    if not host:
        return None
    return {
        "host": host,
        "port": int(os.environ.get("MYSQL_PORT", "3306") or "3306"),
        "user": os.environ.get("MYSQL_USER", "").strip(),
        "password": os.environ.get("MYSQL_PASSWORD", ""),
        "database": os.environ.get("MYSQL_DATABASE", "taller_codigo").strip() or "taller_codigo",
    }


class AccountDB:
    """Capa de persistencia para usuarios, sesiones y progreso (MySQL o SQLite)."""

    def __init__(self, sqlite_path: Path):
        self.sqlite_path = Path(sqlite_path)
        self.mysql_cfg = _parse_mysql_config()
        self.backend = "mysql" if self.mysql_cfg else "sqlite"
        self._init_lock = threading.Lock()
        self._sqlite_lock = threading.Lock()
        self._initialized = False
        self._last_error: str | None = None

    def _connect_mysql(self):
        if pymysql is None:
            raise RuntimeError(
                "PyMySQL no está instalado. Instala 'python3-pymysql' o 'pip install pymysql'."
            )
        assert self.mysql_cfg is not None
        return pymysql.connect(
            host=self.mysql_cfg["host"],
            port=self.mysql_cfg["port"],
            user=self.mysql_cfg["user"],
            password=self.mysql_cfg["password"],
            database=self.mysql_cfg["database"],
            charset="utf8mb4",
            connect_timeout=6,
            read_timeout=10,
            write_timeout=10,
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=False,
        )

    def _connect_sqlite(self):
        self.sqlite_path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(self.sqlite_path), timeout=10)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def ensure_schema(self) -> tuple[bool, str | None]:
        if self._initialized:
            return True, None
        with self._init_lock:
            if self._initialized:
                return True, None
            try:
                if self.backend == "mysql":
                    conn = self._connect_mysql()
                    try:
                        with conn.cursor() as cur:
                            cur.execute(
                                """
                                CREATE TABLE IF NOT EXISTS users (
                                    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
                                    username VARCHAR(40) NOT NULL,
                                    email VARCHAR(190) NULL,
                                    display_name VARCHAR(80) NOT NULL,
                                    password_hash VARCHAR(255) NOT NULL,
                                    created_at DATETIME NOT NULL,
                                    last_login_at DATETIME NULL,
                                    PRIMARY KEY (id),
                                    UNIQUE KEY uq_users_username (username),
                                    UNIQUE KEY uq_users_email (email)
                                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
                                """
                            )
                            cur.execute(
                                """
                                CREATE TABLE IF NOT EXISTS user_sessions (
                                    token_hash CHAR(64) NOT NULL,
                                    user_id BIGINT UNSIGNED NOT NULL,
                                    created_at DATETIME NOT NULL,
                                    expires_at DATETIME NOT NULL,
                                    PRIMARY KEY (token_hash),
                                    KEY idx_sessions_user (user_id),
                                    KEY idx_sessions_expires (expires_at),
                                    CONSTRAINT fk_sessions_user
                                        FOREIGN KEY (user_id) REFERENCES users(id)
                                        ON DELETE CASCADE
                                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
                                """
                            )
                            cur.execute(
                                """
                                CREATE TABLE IF NOT EXISTS user_progress (
                                    user_id BIGINT UNSIGNED NOT NULL,
                                    data_json LONGTEXT NOT NULL,
                                    updated_at DATETIME NOT NULL,
                                    PRIMARY KEY (user_id),
                                    CONSTRAINT fk_progress_user
                                        FOREIGN KEY (user_id) REFERENCES users(id)
                                        ON DELETE CASCADE
                                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
                                """
                            )
                        conn.commit()
                    finally:
                        conn.close()
                else:
                    with self._sqlite_lock:
                        conn = self._connect_sqlite()
                        try:
                            conn.executescript(
                                """
                                CREATE TABLE IF NOT EXISTS users (
                                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                                    username TEXT NOT NULL UNIQUE,
                                    email TEXT UNIQUE,
                                    display_name TEXT NOT NULL,
                                    password_hash TEXT NOT NULL,
                                    created_at TEXT NOT NULL,
                                    last_login_at TEXT
                                );
                                CREATE TABLE IF NOT EXISTS user_sessions (
                                    token_hash TEXT PRIMARY KEY,
                                    user_id INTEGER NOT NULL,
                                    created_at TEXT NOT NULL,
                                    expires_at TEXT NOT NULL,
                                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                                );
                                CREATE INDEX IF NOT EXISTS idx_sessions_user ON user_sessions(user_id);
                                CREATE INDEX IF NOT EXISTS idx_sessions_expires ON user_sessions(expires_at);
                                CREATE TABLE IF NOT EXISTS user_progress (
                                    user_id INTEGER PRIMARY KEY,
                                    data_json TEXT NOT NULL,
                                    updated_at TEXT NOT NULL,
                                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                                );
                                """
                            )
                            conn.commit()
                        finally:
                            conn.close()
                self._initialized = True
                self._last_error = None
                return True, None
            except Exception as exc:
                self._last_error = str(exc)
                return False, self._last_error

    def health_check(self) -> dict:
        ok, err = self.ensure_schema()
        if not ok:
            return {
                "id": "accounts_db",
                "name": f"Cuentas y progreso ({self.backend.upper()})",
                "ok": False,
                "version": "Sin conexión",
                "detail": err or "No se pudo conectar a la base de datos",
            }
        try:
            if self.backend == "mysql":
                conn = self._connect_mysql()
                try:
                    with conn.cursor() as cur:
                        cur.execute("SELECT VERSION() AS ver")
                        row = cur.fetchone() or {}
                        ver = str(row.get("ver") or "MySQL")
                finally:
                    conn.close()
                assert self.mysql_cfg is not None
                return {
                    "id": "accounts_db",
                    "name": "Cuentas y progreso (MySQL)",
                    "ok": True,
                    "version": ver.split("-")[0],
                    "detail": f"Conectado a {self.mysql_cfg['host']}/{self.mysql_cfg['database']}",
                }
            return {
                "id": "accounts_db",
                "name": "Cuentas y progreso (SQLite local)",
                "ok": True,
                "version": sqlite3.sqlite_version,
                "detail": "Modo local (configura MYSQL_HOST para usar MySQL)",
            }
        except Exception as exc:
            return {
                "id": "accounts_db",
                "name": f"Cuentas y progreso ({self.backend.upper()})",
                "ok": False,
                "version": "Error",
                "detail": str(exc),
            }

    def _run_query(self, sql: str, params: tuple = (), fetch: str = "none"):
        ok, err = self.ensure_schema()
        if not ok:
            raise RuntimeError(f"Base de datos no disponible: {err}")

        if self.backend == "mysql":
            conn = self._connect_mysql()
            try:
                with conn.cursor() as cur:
                    cur.execute(sql, params)
                    if fetch == "one":
                        row = cur.fetchone()
                        conn.commit()
                        return dict(row) if row else None
                    if fetch == "all":
                        rows = cur.fetchall()
                        conn.commit()
                        return [dict(r) for r in rows]
                    last_id = cur.lastrowid
                    conn.commit()
                    return last_id
            except Exception:
                conn.rollback()
                raise
            finally:
                conn.close()
        else:
            q = sql.replace("%s", "?")
            with self._sqlite_lock:
                conn = self._connect_sqlite()
                try:
                    cur = conn.execute(q, params)
                    if fetch == "one":
                        row = cur.fetchone()
                        conn.commit()
                        return dict(row) if row else None
                    if fetch == "all":
                        rows = cur.fetchall()
                        conn.commit()
                        return [dict(r) for r in rows]
                    last_id = cur.lastrowid
                    conn.commit()
                    return last_id
                except Exception:
                    conn.rollback()
                    raise
                finally:
                    conn.close()

    @staticmethod
    def _public_user(row: dict) -> dict:
        return {
            "id": int(row["id"]),
            "username": row["username"],
            "email": row.get("email") or "",
            "display_name": row.get("display_name") or row["username"],
            "created_at": str(row.get("created_at") or ""),
        }

    def register_user(
        self,
        username: str,
        password: str,
        email: str = "",
        display_name: str = "",
    ) -> tuple[dict | None, str | None]:
        uname = (username or "").strip().lower()
        mail = (email or "").strip().lower() or None
        dname = (display_name or "").strip()[:80] or uname

        if not USERNAME_RE.match(uname):
            return None, "El usuario debe tener 3-30 caracteres (letras, números, '.', '_' o '-')."
        if mail is not None and not EMAIL_RE.match(mail):
            return None, "El formato del correo electrónico no es válido."
        if len(password or "") < 6:
            return None, "La contraseña debe tener al menos 6 caracteres."
        if len(password or "") > 128:
            return None, "La contraseña es demasiado larga."

        existing = self._run_query(
            "SELECT id FROM users WHERE username = %s",
            (uname,),
            fetch="one",
        )
        if existing:
            return None, "Ese nombre de usuario ya está registrado."

        if mail is not None:
            existing_mail = self._run_query(
                "SELECT id FROM users WHERE email = %s",
                (mail,),
                fetch="one",
            )
            if existing_mail:
                return None, "Ese correo electrónico ya tiene una cuenta."

        now = _utc_now_str()
        pw_hash = hash_password(password)
        user_id = self._run_query(
            """
            INSERT INTO users (username, email, display_name, password_hash, created_at, last_login_at)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (uname, mail, dname, pw_hash, now, now),
        )
        user_row = self._run_query(
            "SELECT id, username, email, display_name, created_at FROM users WHERE id = %s",
            (user_id,),
            fetch="one",
        )
        return self._public_user(user_row), None

    def authenticate_user(self, identifier: str, password: str) -> tuple[dict | None, str | None]:
        ident = (identifier or "").strip().lower()
        if not ident or not password:
            return None, "Introduce tu usuario (o email) y contraseña."

        row = self._run_query(
            """
            SELECT id, username, email, display_name, password_hash, created_at
            FROM users
            WHERE username = %s OR email = %s
            LIMIT 1
            """,
            (ident, ident),
            fetch="one",
        )
        if not row or not verify_password(password, row["password_hash"]):
            return None, "Usuario/email o contraseña incorrectos."

        self._run_query(
            "UPDATE users SET last_login_at = %s WHERE id = %s",
            (_utc_now_str(), row["id"]),
        )
        return self._public_user(row), None

    def create_session(self, user_id: int) -> str:
        raw_token = secrets.token_urlsafe(32)
        tok_hash = hash_token(raw_token)
        now = _utc_now_str()
        expires = _utc_future_str(SESSION_TTL_SECONDS)
        # Limpiar sesiones caducadas de este usuario ocasionalmente
        self._run_query(
            "DELETE FROM user_sessions WHERE user_id = %s AND expires_at < %s",
            (user_id, now),
        )
        self._run_query(
            """
            INSERT INTO user_sessions (token_hash, user_id, created_at, expires_at)
            VALUES (%s, %s, %s, %s)
            """,
            (tok_hash, user_id, now, expires),
        )
        return raw_token

    def get_user_by_session(self, raw_token: str) -> dict | None:
        if not raw_token or len(raw_token) < 16:
            return None
        tok_hash = hash_token(raw_token)
        now = _utc_now_str()
        row = self._run_query(
            """
            SELECT u.id, u.username, u.email, u.display_name, u.created_at, s.expires_at
            FROM user_sessions s
            JOIN users u ON u.id = s.user_id
            WHERE s.token_hash = %s AND s.expires_at > %s
            LIMIT 1
            """,
            (tok_hash, now),
            fetch="one",
        )
        if not row:
            return None
        return self._public_user(row)

    def delete_session(self, raw_token: str) -> None:
        if not raw_token:
            return
        self._run_query(
            "DELETE FROM user_sessions WHERE token_hash = %s",
            (hash_token(raw_token),),
        )

    def update_profile(
        self,
        user_id: int,
        display_name: str | None = None,
        email: str | None = None,
        current_password: str = "",
        new_password: str = "",
    ) -> tuple[dict | None, str | None]:
        row = self._run_query(
            "SELECT id, username, email, display_name, password_hash, created_at FROM users WHERE id = %s",
            (user_id,),
            fetch="one",
        )
        if not row:
            return None, "Usuario no encontrado."

        new_dname = row["display_name"]
        if display_name is not None:
            cleaned = display_name.strip()[:80]
            if cleaned:
                new_dname = cleaned

        new_mail = row["email"]
        if email is not None:
            cleaned_mail = email.strip().lower() or None
            if cleaned_mail is not None and not EMAIL_RE.match(cleaned_mail):
                return None, "El formato del correo electrónico no es válido."
            if cleaned_mail != row["email"] and cleaned_mail is not None:
                taken = self._run_query(
                    "SELECT id FROM users WHERE email = %s AND id <> %s",
                    (cleaned_mail, user_id),
                    fetch="one",
                )
                if taken:
                    return None, "Ese correo electrónico ya está en uso."
            new_mail = cleaned_mail

        new_pw_hash = row["password_hash"]
        if new_password:
            if not current_password or not verify_password(current_password, row["password_hash"]):
                return None, "La contraseña actual no es correcta."
            if len(new_password) < 6:
                return None, "La nueva contraseña debe tener al menos 6 caracteres."
            if len(new_password) > 128:
                return None, "La nueva contraseña es demasiado larga."
            new_pw_hash = hash_password(new_password)

        self._run_query(
            "UPDATE users SET display_name = %s, email = %s, password_hash = %s WHERE id = %s",
            (new_dname, new_mail, new_pw_hash, user_id),
        )
        updated = self._run_query(
            "SELECT id, username, email, display_name, created_at FROM users WHERE id = %s",
            (user_id,),
            fetch="one",
        )
        return self._public_user(updated), None

    def get_progress(self, user_id: int) -> tuple[dict | None, str | None]:
        row = self._run_query(
            "SELECT data_json, updated_at FROM user_progress WHERE user_id = %s",
            (user_id,),
            fetch="one",
        )
        if not row:
            return None, None
        try:
            data = json.loads(row["data_json"])
            return data if isinstance(data, dict) else None, str(row["updated_at"])
        except Exception:
            return None, str(row.get("updated_at") or "")

    def save_progress(self, user_id: int, data: dict) -> dict:
        payload = dict(data)
        now = _utc_now_str()
        payload["_saved_at"] = now
        raw = json.dumps(payload, ensure_ascii=False)
        if len(raw.encode("utf-8")) > 2_000_000:
            raise ValueError("El archivo de progreso supera el tamaño máximo permitido (2 MB).")

        if self.backend == "mysql":
            self._run_query(
                """
                INSERT INTO user_progress (user_id, data_json, updated_at)
                VALUES (%s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    data_json = VALUES(data_json),
                    updated_at = VALUES(updated_at)
                """,
                (user_id, raw, now),
            )
        else:
            self._run_query(
                """
                INSERT INTO user_progress (user_id, data_json, updated_at)
                VALUES (%s, %s, %s)
                ON CONFLICT(user_id) DO UPDATE SET
                    data_json = excluded.data_json,
                    updated_at = excluded.updated_at
                """,
                (user_id, raw, now),
            )
        return {"ok": True, "saved_at": now, "source": "account"}
