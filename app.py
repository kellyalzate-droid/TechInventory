import os
from dotenv import load_dotenv

load_dotenv()
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, flash, session
from openpyxl import load_workbook
import re
from werkzeug.security import check_password_hash, generate_password_hash
from conexion import conectar_db

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]

def consulta_db(sql, params=(), uno=False, todos=False, commit=False):
    conn = conectar_db()

    if conn is None:
        raise RuntimeError("No fue posible conectar con MySQL.")

    cur = conn.cursor(dictionary=True)

    try:
        cur.execute(sql, params)

        if commit:
            conn.commit()
            return cur.lastrowid

        if uno:
            return cur.fetchone()

        if todos:
            return cur.fetchall()

        return cur.rowcount

    except Exception:
        if commit:
            conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()


def login_requerido(f):
    @wraps(f)
    def decorada(*args, **kwargs):
        if "usuario_id" not in session:
            flash("Inicia sesión para continuar.", "warning")
            return redirect(url_for("inicio"))

        return f(*args, **kwargs)

    return decorada


def rol_requerido(*roles):
    def decorador(f):
        @wraps(f)
        def decorada(*args, **kwargs):
            if session.get("rol") not in roles:
                flash("No tienes permisos para realizar esta acción.", "danger")
                return redirect(url_for("dashboard"))

            return f(*args, **kwargs)

        return decorada

    return decorador


# =========================
# INICIO DE SESIÓN
# =========================

@app.route("/", methods=["GET", "POST"])
def inicio():

    if "usuario_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        correo = request.form.get("correo", "").strip().lower()
        contrasena = request.form.get("contrasena", "")

        try:
            usuario = consulta_db(
                """SELECT id, nombre, correo, contrasena, rol, estado
                   FROM usuarios WHERE correo=%s""",
                (correo,),
                uno=True
            )

            if (
                usuario
                and usuario["estado"]
                and check_password_hash(usuario["contrasena"], contrasena)
            ):
                session.clear()
                session["usuario_id"] = usuario["id"]
                session["nombre"] = usuario["nombre"]
                session["rol"] = usuario["rol"]

                return redirect(url_for("dashboard"))

            flash(
                "Correo o contraseña incorrectos, o usuario inactivo.",
                "danger"
            )

        except Exception as e:
            app.logger.exception(e)
            flash(
                "No fue posible validar el ingreso. Revisa MySQL.",
                "danger"
            )

    return render_template("login.html")


# =========================
# PANEL PRINCIPAL
# =========================

@app.route("/dashboard")
@login_requerido
def dashboard():

    try:
        total = consulta_db(
            "SELECT COUNT(*) AS n FROM equipos",
            uno=True
        )["n"]

        disponibles = consulta_db(
            "SELECT COUNT(*) AS n FROM equipos WHERE estado='Disponible'",
            uno=True
        )["n"]

        asignados = consulta_db(
            "SELECT COUNT(*) AS n FROM equipos WHERE estado='Asignado'",
            uno=True
        )["n"]

        mantenimiento = consulta_db(
            "SELECT COUNT(*) AS n FROM equipos WHERE estado='En mantenimiento'",
            uno=True
        )["n"]

        categorias = consulta_db("""
            SELECT c.nombre, COUNT(e.id) AS cantidad
            FROM categorias c
            LEFT JOIN equipos e ON e.categoria_id = c.id
            GROUP BY c.id, c.nombre
            ORDER BY cantidad DESC, c.nombre
        """, todos=True)

        estados = consulta_db("""
            SELECT estado, COUNT(*) AS cantidad
            FROM equipos
            GROUP BY estado
            ORDER BY cantidad DESC
        """, todos=True)

        prestamos_activos = consulta_db("""
            SELECT COUNT(*) AS n
            FROM prestamos
            WHERE fecha_devolucion IS NULL
        """, uno=True)["n"]

        prestamos_devueltos = consulta_db("""
            SELECT COUNT(*) AS n
            FROM prestamos
            WHERE fecha_devolucion IS NOT NULL
        """, uno=True)["n"]

        mantenimientos_abiertos = consulta_db("""
            SELECT COUNT(*) AS n
            FROM mantenimientos
            WHERE estado = 'Abierto'
        """, uno=True)["n"]

        mantenimientos_cerrados = consulta_db("""
            SELECT COUNT(*) AS n
            FROM mantenimientos
            WHERE estado = 'Cerrado'
        """, uno=True)["n"]

        return render_template(
            "dashboard.html",
            total=total,
            disponibles=disponibles,
            asignados=asignados,
            mantenimiento=mantenimiento,
            categorias=categorias,
            estados=estados,
            prestamos_activos=prestamos_activos,
            prestamos_devueltos=prestamos_devueltos,
            mantenimientos_abiertos=mantenimientos_abiertos,
            mantenimientos_cerrados=mantenimientos_cerrados
        )

    except Exception as e:
        app.logger.exception(e)

        flash(
            "No se pudieron cargar los indicadores. Revisa MySQL.",
            "danger"
        )

        return render_template(
            "dashboard.html",
            total=0,
            disponibles=0,
            asignados=0,
            mantenimiento=0,
            categorias=[],
            estados=[],
            prestamos_activos=0,
            prestamos_devueltos=0,
            mantenimientos_abiertos=0,
            mantenimientos_cerrados=0
        )


# =========================
# CERRAR SESIÓN
# =========================

@app.route("/logout")
@login_requerido
def logout():

    session.clear()
    flash("Sesión cerrada correctamente.", "success")

    return redirect(url_for("inicio"))


# =========================
# INVENTARIO
# =========================

@app.route("/equipos")
@login_requerido
def equipos():

    q = request.args.get("q", "").strip()

    sql = """
        SELECT e.*, c.nombre AS categoria
        FROM equipos e
        JOIN categorias c ON c.id=e.categoria_id
        WHERE e.placa LIKE %s
        OR e.nombre LIKE %s
        OR COALESCE(e.serial,'') LIKE %s
        ORDER BY e.id DESC
    """

    like = f"%{q}%"

    filas = consulta_db(
        sql,
        (like, like, like),
        todos=True
    )

    return render_template(
        "equipos.html",
        equipos=filas,
        q=q
    )


@app.route("/equipos/nuevo", methods=["GET", "POST"])
@login_requerido
@rol_requerido("Administrador", "Tecnico")
def equipo_nuevo():

    categorias = consulta_db(
        "SELECT * FROM categorias ORDER BY nombre",
        todos=True
    )

    if request.method == "POST":

        datos = (
            request.form["placa"].strip(),
            request.form.get("serial", "").strip() or None,
            request.form["nombre"].strip(),
            request.form.get("marca", "").strip(),
            request.form.get("modelo", "").strip(),
            request.form["categoria_id"],
            request.form.get("estado", "Disponible"),
            request.form.get("ubicacion", "").strip()
        )

        try:
            consulta_db("""
                INSERT INTO equipos
                (placa, serial, nombre, marca, modelo,
                 categoria_id, estado, ubicacion)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """, datos, commit=True)

            flash("Equipo registrado correctamente.", "success")
            return redirect(url_for("equipos"))

        except Exception as e:
            app.logger.exception(e)
            flash(
                "No se pudo registrar. Verifica placa y serial.",
                "danger"
            )

    return render_template(
        "equipo_form.html",
        equipo=None,
        categorias=categorias
    )


@app.route("/equipos/<int:id>/editar", methods=["GET", "POST"])
@login_requerido
@rol_requerido("Administrador", "Tecnico")
def equipo_editar(id):

    equipo = consulta_db(
        "SELECT * FROM equipos WHERE id=%s",
        (id,),
        uno=True
    )

    if not equipo:
        flash("Equipo no encontrado.", "warning")
        return redirect(url_for("equipos"))

    categorias = consulta_db(
        "SELECT * FROM categorias ORDER BY nombre",
        todos=True
    )

    if request.method == "POST":

        datos = (
            request.form["placa"].strip(),
            request.form.get("serial", "").strip() or None,
            request.form["nombre"].strip(),
            request.form.get("marca", "").strip(),
            request.form.get("modelo", "").strip(),
            request.form["categoria_id"],
            request.form.get("estado", "Disponible"),
            request.form.get("ubicacion", "").strip(),
            id
        )

        try:
            consulta_db("""
                UPDATE equipos SET
                placa=%s, serial=%s, nombre=%s,
                marca=%s, modelo=%s, categoria_id=%s,
                estado=%s, ubicacion=%s
                WHERE id=%s
            """, datos, commit=True)

            flash("Equipo actualizado correctamente.", "success")
            return redirect(url_for("equipos"))

        except Exception as e:
            app.logger.exception(e)
            flash("No se pudo actualizar el equipo.", "danger")

    return render_template(
        "equipo_form.html",
        equipo=equipo,
        categorias=categorias
    )


@app.route("/equipos/<int:id>/eliminar", methods=["POST"])
@login_requerido
@rol_requerido("Administrador")
def equipo_eliminar(id):

    try:
        consulta_db(
            "DELETE FROM equipos WHERE id=%s",
            (id,),
            commit=True
        )

        flash("Equipo eliminado.", "success")

    except Exception as e:
        app.logger.exception(e)
        flash(
            "No se puede eliminar: puede tener préstamos o "
            "mantenimientos asociados.",
            "warning"
        )

    return redirect(url_for("equipos"))


# =========================
# CATEGORÍAS
# =========================

@app.route("/categorias", methods=["GET", "POST"])
@login_requerido
@rol_requerido("Administrador", "Tecnico")
def categorias():

    if request.method == "POST":

        nombre = request.form.get("nombre", "").strip()
        descripcion = request.form.get("descripcion", "").strip()

        if nombre:
            try:
                consulta_db(
                    """INSERT INTO categorias (nombre, descripcion)
                       VALUES (%s,%s)""",
                    (nombre, descripcion),
                    commit=True
                )

                flash("Categoría creada.", "success")

            except Exception as e:
                app.logger.exception(e)
                flash(
                    "No se pudo crear la categoría.",
                    "danger"
                )

        return redirect(url_for("categorias"))

    filas = consulta_db(
        "SELECT * FROM categorias ORDER BY nombre",
        todos=True
    )

    return render_template(
        "categorias.html",
        categorias=filas
    )


@app.route("/categorias/<int:id>/eliminar", methods=["POST"])
@login_requerido
@rol_requerido("Administrador")
def categoria_eliminar(id):

    try:
        consulta_db(
            "DELETE FROM categorias WHERE id=%s",
            (id,),
            commit=True
        )

        flash("Categoría eliminada.", "success")

    except Exception as e:
        app.logger.exception(e)
        flash(
            "No se puede eliminar una categoría que tenga equipos asociados.",
            "warning"
        )

    return redirect(url_for("categorias"))


# =========================
# USUARIOS
# =========================

@app.route("/usuarios", methods=["GET", "POST"])
@login_requerido
@rol_requerido("Administrador")
def usuarios():

    if request.method == "POST":

        nombre = request.form.get("nombre", "").strip()
        correo = request.form.get("correo", "").strip().lower()
        clave = request.form.get("contrasena", "")
        rol = request.form.get("rol", "Consulta")

        if not nombre or not correo or len(clave) < 8:
            flash(
                "Completa los campos. La contraseña debe tener al menos 8 caracteres.",
                "warning"
            )

        elif rol not in ("Administrador", "Tecnico", "Consulta"):
            flash("Rol no válido.", "danger")

        else:
            try:
                consulta_db("""
                    INSERT INTO usuarios
                    (nombre, correo, contrasena, rol, estado)
                    VALUES (%s,%s,%s,%s,TRUE)
                """, (
                    nombre,
                    correo,
                    generate_password_hash(clave),
                    rol
                ), commit=True)

                flash("Usuario creado correctamente.", "success")

            except Exception as e:
                app.logger.exception(e)
                flash("No se pudo crear el usuario.", "danger")

        return redirect(url_for("usuarios"))

    filas = consulta_db("""
        SELECT id,nombre,correo,rol,estado,fecha_creacion
        FROM usuarios ORDER BY id DESC
    """, todos=True)

    return render_template(
        "usuarios.html",
        usuarios=filas
    )


@app.route("/usuarios/<int:id>/estado", methods=["POST"])
@login_requerido
@rol_requerido("Administrador")
def usuario_estado(id):

    if id == session["usuario_id"]:
        flash("No puedes desactivar tu propia cuenta.", "warning")

    else:
        consulta_db(
            "UPDATE usuarios SET estado=NOT estado WHERE id=%s",
            (id,),
            commit=True
        )

        flash("Estado del usuario actualizado.", "success")

    return redirect(url_for("usuarios"))


# =========================
# PRÉSTAMOS
# =========================

@app.route("/prestamos", methods=["GET", "POST"])
@login_requerido
def prestamos():

    if request.method == "POST":

        equipo_id = request.form.get("equipo_id")
        responsable = request.form.get("responsable", "").strip()
        observaciones = request.form.get("observaciones", "").strip()

        conn = None
        cur = None

        try:
            conn = conectar_db()
            cur = conn.cursor()

            cur.execute(
                "SELECT estado FROM equipos WHERE id=%s",
                (equipo_id,)
            )

            estado = cur.fetchone()

            if not estado or estado[0] != "Disponible":

                flash(
                    "El equipo no existe o no está disponible.",
                    "warning"
                )

            else:

                cur.execute("""
                    INSERT INTO prestamos
                    (equipo_id, usuario_id, responsable, observaciones)
                    VALUES (%s,%s,%s,%s)
                """, (
                    equipo_id,
                    session["usuario_id"],
                    responsable,
                    observaciones
                ))

                cur.execute(
                    "UPDATE equipos SET estado='Asignado' WHERE id=%s",
                    (equipo_id,)
                )

                conn.commit()

                flash("Préstamo registrado.", "success")

        except Exception as e:

            if conn:
                conn.rollback()

            app.logger.exception(e)
            flash("No se pudo registrar el préstamo.", "danger")

        finally:

            if cur:
                cur.close()

            if conn and conn.is_connected():
                conn.close()

        return redirect(url_for("prestamos"))

    filas = consulta_db("""
        SELECT p.*, e.placa, e.nombre AS equipo
        FROM prestamos p
        JOIN equipos e ON e.id=p.equipo_id
        ORDER BY p.id DESC
    """, todos=True)

    disponibles = consulta_db("""
        SELECT id,placa,nombre
        FROM equipos
        WHERE estado='Disponible'
        ORDER BY placa
    """, todos=True)

    return render_template(
        "prestamos.html",
        prestamos=filas,
        disponibles=disponibles
    )


@app.route("/prestamos/<int:id>/devolver", methods=["POST"])
@login_requerido
def devolver(id):

    try:
        p = consulta_db(
            """SELECT equipo_id, fecha_devolucion
               FROM prestamos WHERE id=%s""",
            (id,),
            uno=True
        )

        if p and not p["fecha_devolucion"]:

            conn = conectar_db()
            cur = conn.cursor()

            cur.execute(
                "UPDATE prestamos SET fecha_devolucion=NOW() WHERE id=%s",
                (id,)
            )

            cur.execute(
                "UPDATE equipos SET estado='Disponible' WHERE id=%s",
                (p["equipo_id"],)
            )

            conn.commit()
            cur.close()
            conn.close()

            flash("Devolución registrada.", "success")

    except Exception as e:

        app.logger.exception(e)
        flash("No se pudo registrar la devolución.", "danger")

    return redirect(url_for("prestamos"))


# =========================
# MANTENIMIENTOS
# =========================

@app.route("/mantenimientos", methods=["GET", "POST"])
@login_requerido
def mantenimientos():

    if request.method == "POST":

        try:
            equipo_id = request.form["equipo_id"]
            descripcion = request.form["descripcion"].strip()

            consulta_db("""
                INSERT INTO mantenimientos
                (equipo_id, usuario_id, descripcion, estado)
                VALUES (%s,%s,%s,'Abierto')
            """, (
                equipo_id,
                session["usuario_id"],
                descripcion
            ), commit=True)

            consulta_db(
                "UPDATE equipos SET estado='En mantenimiento' WHERE id=%s",
                (equipo_id,),
                commit=True
            )

            flash("Mantenimiento registrado.", "success")

        except Exception as e:

            app.logger.exception(e)
            flash("No se pudo registrar el mantenimiento.", "danger")

        return redirect(url_for("mantenimientos"))

    filas = consulta_db("""
        SELECT m.*, e.placa, e.nombre AS equipo
        FROM mantenimientos m
        JOIN equipos e ON e.id=m.equipo_id
        ORDER BY m.id DESC
    """, todos=True)

    equipos_lista = consulta_db("""
        SELECT id,placa,nombre
        FROM equipos
        WHERE estado<>'Dado de baja'
        ORDER BY placa
    """, todos=True)

    return render_template(
        "mantenimientos.html",
        mantenimientos=filas,
        equipos=equipos_lista
    )


@app.route("/mantenimientos/<int:id>/cerrar", methods=["POST"])
@login_requerido
@rol_requerido("Administrador", "Tecnico")
def mantenimiento_cerrar(id):

    try:
        m = consulta_db(
            "SELECT equipo_id FROM mantenimientos WHERE id=%s",
            (id,),
            uno=True
        )

        if m:

            consulta_db("""
                UPDATE mantenimientos
                SET estado='Cerrado', fecha_fin=NOW()
                WHERE id=%s
            """, (id,), commit=True)

            consulta_db(
                "UPDATE equipos SET estado='Disponible' WHERE id=%s",
                (m["equipo_id"],),
                commit=True
            )

            flash(
                "Mantenimiento cerrado y equipo disponible.",
                "success"
            )

    except Exception as e:

        app.logger.exception(e)
        flash("No se pudo cerrar el mantenimiento.", "danger")

    return redirect(url_for("mantenimientos"))


# =========================
# REPORTES
# =========================

@app.route("/reportes")
@login_requerido
def reportes():

    por_estado = consulta_db("""
        SELECT estado, COUNT(*) AS cantidad
        FROM equipos
        GROUP BY estado
    """, todos=True)

    por_categoria = consulta_db("""
        SELECT c.nombre, COUNT(e.id) AS cantidad
        FROM categorias c
        LEFT JOIN equipos e ON e.categoria_id=c.id
        GROUP BY c.id,c.nombre
        ORDER BY c.nombre
    """, todos=True)

    return render_template(
        "reportes.html",
        por_estado=por_estado,
        por_categoria=por_categoria
    )


# =========================
# CARGA MASIVA DESDE EXCEL
# =========================

@app.route("/equipos/importar", methods=["GET", "POST"])
@login_requerido
@rol_requerido("Administrador", "Tecnico")
def equipos_importar():

    if request.method == "POST":
        archivo = request.files.get("archivo")

        if not archivo or not archivo.filename:
            flash("Selecciona un archivo Excel para continuar.", "warning")
            return redirect(url_for("equipos_importar"))

        if not archivo.filename.lower().endswith(".xlsx"):
            flash("El archivo debe estar en formato .xlsx.", "danger")
            return redirect(url_for("equipos_importar"))

        try:
            libro = load_workbook(archivo, data_only=True, read_only=True)
            hoja = libro.active

            filas = list(hoja.iter_rows(values_only=True))
            if len(filas) < 2:
                flash("El archivo no contiene equipos para importar.", "warning")
                return redirect(url_for("equipos_importar"))

            def normalizar(valor):
                return re.sub(r"\s+", " ", str(valor or "").strip().lower())

            encabezados = [normalizar(x) for x in filas[0]]

            def columna(*nombres):
                opciones = {normalizar(n) for n in nombres}
                for indice, encabezado in enumerate(encabezados):
                    if encabezado in opciones:
                        return indice
                return None

            idx_serial = columna("serial", "numero de serie", "número de serie")
            idx_nombre = columna("nombre del equipo", "nombre", "equipo", "tipo de equipo")
            idx_marca = columna("marca")
            idx_modelo = columna("modelo")
            idx_categoria = columna("categoria", "categoría")
            idx_estado = columna("estado")
            idx_ubicacion = columna("ubicacion", "ubicación", "sede")

            if idx_nombre is None or idx_categoria is None:
                flash(
                    "No encuentro las columnas obligatorias 'Nombre del equipo' y 'Categoría'. "
                    "Verifica que uses la plantilla de TechInventory.",
                    "danger"
                )
                return redirect(url_for("equipos_importar"))

            conn = conectar_db()
            if conn is None:
                raise RuntimeError("No fue posible conectar con MySQL.")

            cur = conn.cursor(dictionary=True)
            cargados = 0
            errores = []

            try:
                cur.execute("SELECT id, nombre FROM categorias")
                categorias_db = {
                    normalizar(c["nombre"]): c["id"] for c in cur.fetchall()
                }

                cur.execute("SELECT placa FROM equipos WHERE placa LIKE 'TECH%'")
                placas_existentes = [r["placa"] for r in cur.fetchall()]

                consecutivo = 1
                for placa in placas_existentes:
                    coincidencia = re.fullmatch(r"TECH(\d+)", str(placa).strip().upper())
                    if coincidencia:
                        consecutivo = max(consecutivo, int(coincidencia.group(1)) + 1)

                seriales_vistos = set()
                placas_generadas = set()

                for numero_fila, fila in enumerate(filas[1:], start=2):
                    if not fila or all(valor is None or str(valor).strip() == "" for valor in fila):
                        continue

                    def obtener(indice):
                        if indice is None or indice >= len(fila):
                            return ""
                        return str(fila[indice]).strip() if fila[indice] is not None else ""

                    nombre = obtener(idx_nombre)
                    categoria_nombre = obtener(idx_categoria)
                    serial = obtener(idx_serial) or None
                    marca = obtener(idx_marca)
                    modelo = obtener(idx_modelo)
                    estado = obtener(idx_estado) or "Disponible"
                    ubicacion = obtener(idx_ubicacion)

                    if not nombre:
                        errores.append(f"Fila {numero_fila}: falta el nombre del equipo.")
                        continue

                    categoria_id = categorias_db.get(normalizar(categoria_nombre))
                    if not categoria_id:
                        errores.append(
                            f"Fila {numero_fila}: la categoría '{categoria_nombre}' no existe en TechInventory."
                        )
                        continue

                    if estado not in ("Disponible", "Asignado", "En mantenimiento", "Dado de baja"):
                        errores.append(
                            f"Fila {numero_fila}: estado '{estado}' no válido. Se esperaba 'Disponible', "
                            "'Asignado', 'En mantenimiento' o 'Dado de baja'."
                        )
                        continue

                    if serial and normalizar(serial) in seriales_vistos:
                        errores.append(f"Fila {numero_fila}: serial repetido dentro del archivo ({serial}).")
                        continue

                    if serial:
                        cur.execute("SELECT id FROM equipos WHERE serial=%s LIMIT 1", (serial,))
                        if cur.fetchone():
                            errores.append(f"Fila {numero_fila}: el serial {serial} ya existe en el inventario.")
                            continue

                    placa = f"TECH{consecutivo:03d}"
                    while placa in placas_generadas:
                        consecutivo += 1
                        placa = f"TECH{consecutivo:03d}"

                    try:
                        cur.execute("""
                            INSERT INTO equipos
                            (placa, serial, nombre, marca, modelo, categoria_id, estado, ubicacion)
                            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
                        """, (
                            placa, serial, nombre, marca, modelo,
                            categoria_id, estado, ubicacion
                        ))
                        conn.commit()
                        cargados += 1
                        placas_generadas.add(placa)
                        if serial:
                            seriales_vistos.add(normalizar(serial))
                        consecutivo += 1
                    except Exception as error_fila:
                        conn.rollback()
                        errores.append(
                            f"Fila {numero_fila}: no se pudo guardar ({str(error_fila)})."
                        )
                        # Si la placa no se insertó, el siguiente registro puede reutilizarla.

            finally:
                cur.close()
                conn.close()
                libro.close()

            if cargados:
                flash(f"Importación terminada: {cargados} equipo(s) cargado(s).", "success")
            if errores:
                resumen = " | ".join(errores[:8])
                if len(errores) > 8:
                    resumen += f" | Y {len(errores) - 8} error(es) más."
                flash(f"Registros no importados: {resumen}", "warning")
            if not cargados and not errores:
                flash("No se encontraron filas con información para importar.", "warning")

            return redirect(url_for("equipos"))

        except Exception as e:
            app.logger.exception(e)
            flash(
                "No se pudo procesar el Excel. Verifica que esté cerrado y que tenga el formato .xlsx.",
                "danger"
            )
            return redirect(url_for("equipos_importar"))

    return render_template("importacion.html")


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
