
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


def crear_sesion(cliente, usuario_id=999, rol="Administrador"):
    """Crea una sesión simulada para probar permisos."""
    with cliente.session_transaction() as sesion:
        sesion["usuario_id"] = usuario_id
        sesion["nombre"] = "Usuario de prueba"
        sesion["rol"] = rol


def test_gestion_usuarios_sin_sesion_redirige():
    cliente = app.test_client()

    respuesta = cliente.get("/usuarios")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/")


def test_tecnico_no_puede_gestionar_usuarios(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Tecnico")

    def consulta_simulada(*args, **kwargs):
        raise AssertionError("No debería consultar la base de datos")

    monkeypatch.setattr(modulo_app, "consulta_db", consulta_simulada)

    respuesta = cliente.get("/usuarios")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/dashboard")


def test_consulta_no_puede_gestionar_categorias(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Consulta")

    def consulta_simulada(*args, **kwargs):
        raise AssertionError("No debería consultar la base de datos")

    monkeypatch.setattr(modulo_app, "consulta_db", consulta_simulada)

    respuesta = cliente.get("/categorias")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/dashboard")


def test_tecnico_puede_consultar_categorias(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Tecnico")

    monkeypatch.setattr(
        modulo_app,
        "consulta_db",
        lambda *args, **kwargs: []
    )

    respuesta = cliente.get("/categorias")

    assert respuesta.status_code == 200


def test_administrador_no_puede_desactivar_su_cuenta(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, usuario_id=999, rol="Administrador")

    def consulta_simulada(*args, **kwargs):
        raise AssertionError("No debería modificar la base de datos")

    monkeypatch.setattr(modulo_app, "consulta_db", consulta_simulada)

    respuesta = cliente.post("/usuarios/999/estado")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/usuarios")


# ==========================================
# PRUEBAS ADICIONALES DE PRÉSTAMOS Y MANTENIMIENTOS
# ==========================================

def test_prestamos_sin_sesion_redirige():
    cliente = app.test_client()

    respuesta = cliente.get("/prestamos")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/")


def test_mantenimientos_sin_sesion_redirige():
    cliente = app.test_client()

    respuesta = cliente.get("/mantenimientos")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/")


def test_reportes_sin_sesion_redirige():
    cliente = app.test_client()

    respuesta = cliente.get("/reportes")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/")


def test_prestamo_con_equipo_invalido_no_conecta_db(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    def no_debe_conectar():
        raise AssertionError("No debe conectarse a la base de datos")

    monkeypatch.setattr(modulo_app, "conectar_db", no_debe_conectar)

    respuesta = cliente.post(
        "/prestamos",
        data={
            "equipo_id": "abc",
            "responsable": "Usuario de prueba",
            "observaciones": ""
        }
    )

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/prestamos")


def test_prestamo_sin_responsable_no_conecta_db(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    def no_debe_conectar():
        raise AssertionError("No debe conectarse a la base de datos")

    monkeypatch.setattr(modulo_app, "conectar_db", no_debe_conectar)

    respuesta = cliente.post(
        "/prestamos",
        data={
            "equipo_id": "1",
            "responsable": "",
            "observaciones": ""
        }
    )

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/prestamos")


def test_mantenimiento_con_equipo_invalido_no_conecta_db(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    def no_debe_conectar():
        raise AssertionError("No debe conectarse a la base de datos")

    monkeypatch.setattr(modulo_app, "conectar_db", no_debe_conectar)

    respuesta = cliente.post(
        "/mantenimientos",
        data={
            "equipo_id": "abc",
            "descripcion": "Revisión técnica"
        }
    )

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/mantenimientos")


def test_mantenimiento_sin_descripcion_no_conecta_db(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    def no_debe_conectar():
        raise AssertionError("No debe conectarse a la base de datos")

    monkeypatch.setattr(modulo_app, "conectar_db", no_debe_conectar)

    respuesta = cliente.post(
        "/mantenimientos",
        data={
            "equipo_id": "1",
            "descripcion": ""
        }
    )

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/mantenimientos")


# ==========================================
# SIMULACIÓN DE BASE DE DATOS PARA PRUEBAS
# ==========================================

class CursorSimulado:
    def __init__(self, respuestas):
        self.respuestas = iter(respuestas)
        self.rowcount = 1
        self.consultas = []

    def execute(self, sql, params=()):
        self.consultas.append(sql)

    def fetchone(self):
        return next(self.respuestas)

    def close(self):
        pass


class ConexionSimulada:
    def __init__(self, respuestas):
        self.cur = CursorSimulado(respuestas)
        self.confirmada = False
        self.revertida = False

    def cursor(self, dictionary=True):
        return self.cur

    def commit(self):
        self.confirmada = True

    def rollback(self):
        self.revertida = True

    def is_connected(self):
        return True

    def close(self):
        pass


def test_devolucion_exitosa(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    conexion = ConexionSimulada([
        {"equipo_id": 10},
        {"id": 10},
        {"equipo_id": 10, "fecha_devolucion": None}
    ])

    monkeypatch.setattr(
        modulo_app, "conectar_db", lambda: conexion
    )

    respuesta = cliente.post("/prestamos/5/devolver")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/prestamos")
    assert conexion.confirmada is True
    assert conexion.revertida is False
    assert len(conexion.cur.consultas) == 5


def test_devolucion_prestamo_inexistente(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente)

    conexion = ConexionSimulada([None])

    monkeypatch.setattr(
        modulo_app, "conectar_db", lambda: conexion
    )

    respuesta = cliente.post("/prestamos/999/devolver")

    assert respuesta.status_code == 302
    assert conexion.confirmada is False
    assert conexion.revertida is False
    assert len(conexion.cur.consultas) == 1


def test_devolucion_ya_realizada(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente)

    conexion = ConexionSimulada([
        {"equipo_id": 10},
        {"id": 10},
        {"equipo_id": 10, "fecha_devolucion": "2026-12-27"}
    ])

    monkeypatch.setattr(
        modulo_app, "conectar_db", lambda: conexion
    )

    respuesta = cliente.post("/prestamos/5/devolver")

    assert respuesta.status_code == 302
    assert conexion.confirmada is False
    assert len(conexion.cur.consultas) == 3


def test_crear_prestamo_exitoso(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    conexion = ConexionSimulada([
        {"id": 10, "estado": "Disponible"},
        None,
        None
    ])

    monkeypatch.setattr(
        modulo_app, "conectar_db", lambda: conexion
    )

    respuesta = cliente.post("/prestamos", data={
        "equipo_id": "10",
        "responsable": "Usuario de prueba",
        "observaciones": "Prueba automatizada"
    })

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/prestamos")
    assert conexion.confirmada is True
    assert conexion.revertida is False
    assert len(conexion.cur.consultas) == 5


def test_prestamo_equipo_no_disponible(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    conexion = ConexionSimulada([
        {"id": 10, "estado": "Asignado"}
    ])

    monkeypatch.setattr(
        modulo_app, "conectar_db", lambda: conexion
    )

    respuesta = cliente.post("/prestamos", data={
        "equipo_id": "10",
        "responsable": "Usuario de prueba",
        "observaciones": "Prueba"
    })

    assert respuesta.status_code == 302
    assert conexion.confirmada is False
    assert conexion.revertida is True
    assert len(conexion.cur.consultas) == 1


def test_crear_mantenimiento_exitoso(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    conexion = ConexionSimulada([
        {"id": 10, "estado": "Disponible"},
        None,
        None
    ])

    monkeypatch.setattr(
        modulo_app, "conectar_db", lambda: conexion
    )

    respuesta = cliente.post("/mantenimientos", data={
        "equipo_id": "10",
        "descripcion": "Mantenimiento preventivo de prueba"
    })

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/mantenimientos")
    assert conexion.confirmada is True
    assert conexion.revertida is False
    assert len(conexion.cur.consultas) == 5


def test_mantenimiento_equipo_no_disponible(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    conexion = ConexionSimulada([
        {"id": 10, "estado": "Asignado"}
    ])

    monkeypatch.setattr(
        modulo_app, "conectar_db", lambda: conexion
    )

    respuesta = cliente.post("/mantenimientos", data={
        "equipo_id": "10",
        "descripcion": "Prueba de mantenimiento"
    })

    assert respuesta.status_code == 302
    assert conexion.confirmada is False
    assert conexion.revertida is True
    assert len(conexion.cur.consultas) == 1


def test_cerrar_mantenimiento_exitoso(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    conexion = ConexionSimulada([
        {"equipo_id": 10},
        {"id": 10},
        {"equipo_id": 10, "estado": "Abierto"}
    ])

    monkeypatch.setattr(
        modulo_app, "conectar_db", lambda: conexion
    )

    respuesta = cliente.post("/mantenimientos/5/cerrar")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/mantenimientos")
    assert conexion.confirmada is True
    assert conexion.revertida is False
    assert len(conexion.cur.consultas) == 5


def test_cerrar_mantenimiento_ya_cerrado(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    conexion = ConexionSimulada([
        {"equipo_id": 10},
        {"id": 10},
        {"equipo_id": 10, "estado": "Cerrado"}
    ])

    monkeypatch.setattr(
        modulo_app, "conectar_db", lambda: conexion
    )

    respuesta = cliente.post("/mantenimientos/5/cerrar")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/mantenimientos")
    assert conexion.confirmada is False
    assert conexion.revertida is False
    assert len(conexion.cur.consultas) == 3


def test_crear_categoria_exitosamente(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    llamadas = []

    def consulta_simulada(sql, params=None, **kwargs):
        llamadas.append((sql, params, kwargs))
        return None

    monkeypatch.setattr(
        modulo_app, "consulta_db", consulta_simulada
    )

    respuesta = cliente.post("/categorias", data={
        "nombre": "Portátiles de prueba",
        "descripcion": "Categoría para pruebas"
    })

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/categorias")
    assert len(llamadas) == 1
    assert "INSERT INTO categorias" in llamadas[0][0]
    assert llamadas[0][2].get("commit") is True


def test_categoria_sin_nombre_no_se_guarda(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    llamadas = []

    monkeypatch.setattr(
        modulo_app,
        "consulta_db",
        lambda *args, **kwargs: llamadas.append(args)
    )

    respuesta = cliente.post("/categorias", data={
        "nombre": "   ",
        "descripcion": "Sin nombre"
    })

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/categorias")
    assert len(llamadas) == 0


def test_crear_usuario_con_datos_validos(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    llamadas = []

    def consulta_simulada(sql, params=None, **kwargs):
        llamadas.append((sql, params, kwargs))
        return None

    monkeypatch.setattr(
        modulo_app, "consulta_db", consulta_simulada
    )

    respuesta = cliente.post("/usuarios", data={
        "nombre": "Usuario de prueba",
        "correo": "PRUEBA@CORREO.COM",
        "contrasena": "ClaveSegura123",
        "rol": "Tecnico"
    })

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/usuarios")
    assert len(llamadas) == 1
    assert "INSERT INTO usuarios" in llamadas[0][0]
    assert llamadas[0][2].get("commit") is True
    assert llamadas[0][1][1] == "prueba@correo.com"


def test_usuario_con_contrasena_corta_no_se_guarda(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    llamadas = []

    monkeypatch.setattr(
        modulo_app,
        "consulta_db",
        lambda *args, **kwargs: llamadas.append(args)
    )

    respuesta = cliente.post("/usuarios", data={
        "nombre": "Usuario de prueba",
        "correo": "prueba@correo.com",
        "contrasena": "123",
        "rol": "Tecnico"
    })

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/usuarios")
    assert len(llamadas) == 0


def test_eliminar_categoria_exitosamente(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    llamadas = []

    def consulta_simulada(sql, params=None, **kwargs):
        llamadas.append((sql, params, kwargs))
        return None

    monkeypatch.setattr(
        modulo_app, "consulta_db", consulta_simulada
    )

    respuesta = cliente.post("/categorias/5/eliminar")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/categorias")
    assert len(llamadas) == 1
    assert "DELETE FROM categorias" in llamadas[0][0]
    assert llamadas[0][1] == (5,)
    assert llamadas[0][2].get("commit") is True


def test_usuario_con_rol_invalido_no_se_guarda(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    llamadas = []

    monkeypatch.setattr(
        modulo_app,
        "consulta_db",
        lambda *args, **kwargs: llamadas.append(args)
    )

    respuesta = cliente.post("/usuarios", data={
        "nombre": "Usuario de prueba",
        "correo": "prueba@correo.com",
        "contrasena": "ClaveSegura123",
        "rol": "Superusuario"
    })

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/usuarios")
    assert len(llamadas) == 0

def test_consultar_equipos(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente)

    monkeypatch.setattr(
        modulo_app,
        "consulta_db",
        lambda *args, **kwargs: []
    )

    respuesta = cliente.get("/equipos")

    assert respuesta.status_code == 200


def test_registrar_equipo_exitoso(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    consultas = []

    def consulta_falsa(sql, params=None, uno=False, todos=False, commit=False):
        consultas.append({
            "sql": sql,
            "commit": commit
        })
        return [] if todos else None

    monkeypatch.setattr(modulo_app, "consulta_db", consulta_falsa)

    respuesta = cliente.post("/equipos/nuevo", data={
        "placa": "PRUEBA-001",
        "serial": "SERIAL-001",
        "nombre": "Computador de prueba",
        "marca": "HP",
        "modelo": "ProBook",
        "categoria_id": "1",
        "estado": "Disponible",
        "ubicacion": "Bogotá"
    })

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/equipos")
    assert any("INSERT INTO equipos" in c["sql"] for c in consultas)
    assert consultas[-1]["commit"] is True


def test_editar_equipo_inexistente(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente)

    monkeypatch.setattr(
        modulo_app,
        "consulta_db",
        lambda *args, **kwargs: None
    )

    respuesta = cliente.get("/equipos/999/editar")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/equipos")


def test_editar_equipo_con_estado_invalido(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    consultas = []

    def consulta_falsa(sql, params=None, uno=False, todos=False, commit=False):
        consultas.append(sql)

        if uno:
            return {"id": 1, "nombre": "Equipo de prueba"}

        if todos:
            return []

        return None

    monkeypatch.setattr(modulo_app, "consulta_db", consulta_falsa)

    respuesta = cliente.post("/equipos/1/editar", data={
        "placa": "PRUEBA-001",
        "nombre": "Equipo de prueba",
        "categoria_id": "1",
        "estado": "Estado incorrecto"
    })

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/equipos/1/editar")
    assert not any("UPDATE equipos" in sql for sql in consultas)


def test_eliminar_equipo_exitosamente(monkeypatch):
    cliente = app.test_client()
    crear_sesion(cliente, rol="Administrador")

    consultas = []

    def consulta_falsa(sql, params=None, uno=False, todos=False, commit=False):
        consultas.append({
            "sql": sql,
            "commit": commit
        })
        return None

    monkeypatch.setattr(modulo_app, "consulta_db", consulta_falsa)

    respuesta = cliente.post("/equipos/1/eliminar")

    assert respuesta.status_code == 302
    assert respuesta.location.endswith("/equipos")
    assert "DELETE FROM equipos" in consultas[0]["sql"]
    assert consultas[0]["commit"] is True

