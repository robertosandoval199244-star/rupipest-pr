"""Base de datos local para Rupipest Móvil.

Usa SQLite dentro del almacenamiento privado de la app cuando corre en Android.
En escritorio usa la carpeta local data/.
"""
from __future__ import annotations

import hashlib
import os
import secrets
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    from kivy.app import App
except Exception:  # Permite importar este módulo en pruebas sin Kivy.
    App = None  # type: ignore


DB_NAME = "rupipest_mobile.db"


def _base_dir() -> Path:
    """Obtiene una carpeta persistente adecuada para escritorio o Android."""
    if App is not None:
        try:
            app = App.get_running_app()
            if app and getattr(app, "user_data_dir", None):
                return Path(app.user_data_dir)
        except Exception:
            pass
    return Path(__file__).resolve().parent / "data"


def db_path() -> str:
    base = _base_dir()
    base.mkdir(parents=True, exist_ok=True)
    return str(base / DB_NAME)


def conectar() -> sqlite3.Connection:
    conn = sqlite3.connect(db_path())
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def hash_password(password: str, salt: Optional[str] = None) -> Tuple[str, str]:
    """Genera hash PBKDF2 para no guardar contraseñas en texto plano."""
    if salt is None:
        salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        120_000,
    )
    return salt, digest.hex()


def verificar_password(password: str, salt: str, stored_hash: str) -> bool:
    _, new_hash = hash_password(password, salt)
    return secrets.compare_digest(new_hash, stored_hash)


def inicializar_db() -> None:
    with conectar() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario TEXT NOT NULL UNIQUE,
                nombre TEXT NOT NULL,
                password_salt TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                rol TEXT NOT NULL DEFAULT 'Administrador',
                activo INTEGER NOT NULL DEFAULT 1,
                creado_en TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                responsable TEXT,
                telefono TEXT,
                direccion TEXT,
                giro TEXT,
                activo INTEGER NOT NULL DEFAULT 1,
                creado_en TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS inspecciones (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cliente_id INTEGER NOT NULL,
                fecha TEXT NOT NULL,
                tipo_servicio TEXT NOT NULL,
                plaga_detectada TEXT,
                observaciones TEXT,
                estado TEXT NOT NULL DEFAULT 'Pendiente',
                creado_en TEXT NOT NULL,
                FOREIGN KEY (cliente_id) REFERENCES clientes(id) ON DELETE CASCADE
            );
            """
        )
        _crear_admin_si_no_existe(conn)


def _crear_admin_si_no_existe(conn: sqlite3.Connection) -> None:
    existe = conn.execute("SELECT id FROM usuarios WHERE usuario = ?", ("admin",)).fetchone()
    if existe:
        return
    salt, hashed = hash_password("1234")
    conn.execute(
        """
        INSERT INTO usuarios (usuario, nombre, password_salt, password_hash, rol, creado_en)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        ("admin", "Administrador", salt, hashed, "Administrador", datetime.now().isoformat(timespec="seconds")),
    )


def validar_usuario(usuario: str, password: str) -> Optional[Dict[str, Any]]:
    with conectar() as conn:
        row = conn.execute(
            "SELECT * FROM usuarios WHERE usuario = ? AND activo = 1",
            (usuario.strip(),),
        ).fetchone()
        if not row:
            return None
        if not verificar_password(password, row["password_salt"], row["password_hash"]):
            return None
        return dict(row)


def crear_cliente(nombre: str, responsable: str, telefono: str, direccion: str, giro: str) -> int:
    nombre = nombre.strip()
    if not nombre:
        raise ValueError("El nombre del cliente es obligatorio.")
    with conectar() as conn:
        cur = conn.execute(
            """
            INSERT INTO clientes (nombre, responsable, telefono, direccion, giro, creado_en)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                nombre,
                responsable.strip(),
                telefono.strip(),
                direccion.strip(),
                giro.strip(),
                datetime.now().isoformat(timespec="seconds"),
            ),
        )
        return int(cur.lastrowid)


def listar_clientes() -> List[Dict[str, Any]]:
    with conectar() as conn:
        rows = conn.execute(
            "SELECT * FROM clientes WHERE activo = 1 ORDER BY nombre COLLATE NOCASE"
        ).fetchall()
        return [dict(row) for row in rows]


def crear_inspeccion(
    cliente_id: int,
    tipo_servicio: str,
    plaga_detectada: str,
    observaciones: str,
    estado: str = "Pendiente",
) -> int:
    if not cliente_id:
        raise ValueError("Seleccione un cliente.")
    tipo_servicio = tipo_servicio.strip()
    if not tipo_servicio:
        raise ValueError("El tipo de servicio es obligatorio.")
    with conectar() as conn:
        cur = conn.execute(
            """
            INSERT INTO inspecciones
            (cliente_id, fecha, tipo_servicio, plaga_detectada, observaciones, estado, creado_en)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                cliente_id,
                datetime.now().strftime("%Y-%m-%d %H:%M"),
                tipo_servicio,
                plaga_detectada.strip(),
                observaciones.strip(),
                estado,
                datetime.now().isoformat(timespec="seconds"),
            ),
        )
        return int(cur.lastrowid)


def listar_inspecciones() -> List[Dict[str, Any]]:
    with conectar() as conn:
        rows = conn.execute(
            """
            SELECT i.*, c.nombre AS cliente_nombre
            FROM inspecciones i
            JOIN clientes c ON c.id = i.cliente_id
            ORDER BY i.id DESC
            """
        ).fetchall()
        return [dict(row) for row in rows]
