import sys
from pathlib import Path
from werkzeug.security import check_password_hash, generate_password_hash

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from conexion import conectar_db


def consultar(sql, params=(), uno=False, todos=False, commit=False):
    conexion = conectar_db()
    if conexion is None:
        raise RuntimeError("No fue posible conectar con la base de datos.")
    cursor = conexion.cursor(dictionary=True)
    try:
        cursor.execute(sql, params)
        if commit:
            conexion.commit()
            return cursor.lastrowid
        if uno:
            return cursor.fetchone()
        if todos:
            return cursor.fetchall()
        return cursor.rowcount
    except Exception:
        if commit:
            conexion.rollback()
        raise
    finally:
        cursor.close()
        conexion.close()


def ejecutar_transaccion(operaciones):
    """Ejecuta varias instrucciones SQL en una sola transacción."""
    conexion = conectar_db()
    if conexion is None:
        raise RuntimeError("No fue posible conectar con la base de datos.")
    cursor = conexion.cursor()
    try:
        for sql, params in operaciones:
            cursor.execute(sql, params)
        conexion.commit()
        return True
    except Exception:
        conexion.rollback()
        raise
    finally:
        cursor.close()
        conexion.close()


def validar_usuario(correo, contrasena):
    usuario = consultar(
        """
        SELECT id, nombre, correo, contrasena, rol, estado
        FROM usuarios
        WHERE correo = %s
        LIMIT 1
        """,
        (correo,), uno=True
    )
    if not usuario or not usuario.get("estado"):
        return None

    almacenada = usuario.get("contrasena") or ""
    try:
        valida = check_password_hash(almacenada, contrasena)
    except (ValueError, TypeError):
        valida = False

    # Compatibilidad opcional con registros antiguos en texto plano:
    # al iniciar sesión correctamente se convierten inmediatamente a hash.
    if not valida and almacenada == contrasena:
        consultar(
            "UPDATE usuarios SET contrasena=%s WHERE id=%s",
            (generate_password_hash(contrasena), usuario["id"]),
            commit=True
        )
        valida = True

    if valida:
        usuario.pop("contrasena", None)
        return usuario
    return None
