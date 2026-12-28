
import os

# Clave exclusiva para ejecutar las pruebas.
os.environ.setdefault("SECRET_KEY", "clave-temporal-para-pruebas")

from werkzeug.security import generate_password_hash
from app import app
import app as modulo_app


app.config["TESTING"] = True


def test_pagina_inicio_carga():
    """Comprueba que la página de inicio se muestra correctamente."""
    cliente = app.test_client()

    respuesta = cliente.get("/")

    assert respuesta.status_code == 200


def test_dashboard_sin_autenticacion_redirige():
    """Comprueba que un usuario sin sesión no accede al dashboard."""
    cliente = app.test_client()

    respuesta = cliente.get("/dashboard")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/")


def test_login_con_credenciales_incorrectas():
    """Comprueba el comportamiento cuando el usuario no existe."""
    cliente = app.test_client()

    modulo_app.consulta_db = lambda *args, **kwargs: None

    respuesta = cliente.post(
        "/",
        data={
            "correo": "usuario_inexistente@prueba.com",
            "contrasena": "clave_incorrecta"
        }
    )

    assert respuesta.status_code == 200


def test_login_correcto():
    """Comprueba que un usuario válido inicia sesión."""
    cliente = app.test_client()

    usuario_prueba = {
        "id": 999,
        "nombre": "Usuario de prueba",
        "correo": "prueba@techinventory.com",
        "contrasena": generate_password_hash("ClavePrueba123"),
        "rol": "Administrador",
        "estado": True
    }

    modulo_app.consulta_db = lambda *args, **kwargs: usuario_prueba

    respuesta = cliente.post(
        "/",
        data={
            "correo": "prueba@techinventory.com",
            "contrasena": "ClavePrueba123"
        }
    )

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/dashboard")

    with cliente.session_transaction() as sesion:
        assert sesion["usuario_id"] == 999
        assert sesion["rol"] == "Administrador"


def test_login_usuario_inactivo():
    """Comprueba que un usuario inactivo no puede iniciar sesión."""
    cliente = app.test_client()

    usuario_inactivo = {
        "id": 998,
        "nombre": "Usuario inactivo",
        "correo": "inactivo@techinventory.com",
        "contrasena": generate_password_hash("ClavePrueba123"),
        "rol": "Consulta",
        "estado": False
    }

    modulo_app.consulta_db = lambda *args, **kwargs: usuario_inactivo

    respuesta = cliente.post(
        "/",
        data={
            "correo": "inactivo@techinventory.com",
            "contrasena": "ClavePrueba123"
        }
    )

    assert respuesta.status_code == 200

    with cliente.session_transaction() as sesion:
        assert "usuario_id" not in sesion
