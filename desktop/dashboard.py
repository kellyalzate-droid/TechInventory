import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
from werkzeug.security import generate_password_hash
from db import consultar, ejecutar_transaccion

AZUL_OSCURO = "#10243e"
AZUL_MEDIO = "#193958"
AZUL = "#2878d0"
TURQUESA = "#22b8c7"
FONDO = "#f3f6fb"
BLANCO = "#ffffff"
GRIS = "#718096"
TEXTO = "#334155"
ESTADOS = ["Disponible", "Asignado", "En mantenimiento", "Dado de baja"]
ROLES = ["Administrador", "Tecnico", "Consulta"]


class Dashboard:
    def __init__(self, ventana, usuario, al_cerrar_sesion=None):
        self.ventana = ventana
        self.usuario = usuario
        self.al_cerrar_sesion = al_cerrar_sesion
        self.rol = usuario.get("rol", "Consulta")
        self.es_admin = self.rol == "Administrador"
        self.puede_operar = self.rol in ("Administrador", "Tecnico")
        self.ventana.title("TechInventory | Panel principal")
        self.ventana.geometry("1200x780")
        self.ventana.minsize(950, 650)
        self.ventana.configure(bg=FONDO)
        self.crear_interfaz()
        self.crear_inicio()
        self.ventana.protocol("WM_DELETE_WINDOW", self.salir_aplicacion)
        self.ventana.deiconify()

    def crear_interfaz(self):
        self.contenedor = tk.Frame(self.ventana, bg=FONDO)
        self.contenedor.pack(fill="both", expand=True)
        self.crear_menu_lateral()
        self.area = tk.Frame(self.contenedor, bg=FONDO)
        self.area.pack(side="left", fill="both", expand=True)
        self.barra = tk.Frame(self.area, bg=BLANCO, height=70)
        self.barra.pack(fill="x")
        self.barra.pack_propagate(False)
        self.titulo = tk.Label(
            self.barra, text="Panel principal", font=("Segoe UI", 17, "bold"),
            fg=AZUL_OSCURO, bg=BLANCO
        )
        self.titulo.pack(side="left", padx=30)
        tk.Label(
            self.barra, text=f"Hola, {self.usuario.get('nombre', 'Usuario')}",
            font=("Segoe UI", 10), fg=GRIS, bg=BLANCO
        ).pack(side="right", padx=30)
        self.contenido = tk.Frame(self.area, bg=FONDO)
        self.contenido.pack(fill="both", expand=True, padx=30, pady=25)

    def crear_menu_lateral(self):
        self.menu = tk.Frame(self.contenedor, bg=AZUL_OSCURO, width=235)
        self.menu.pack(side="left", fill="y")
        self.menu.pack_propagate(False)
        logo = tk.Frame(self.menu, bg=AZUL_OSCURO)
        logo.pack(fill="x", padx=22, pady=(30, 35))
        c = tk.Canvas(logo, width=48, height=48, bg=AZUL_OSCURO, highlightthickness=0)
        c.pack(side="left")
        c.create_oval(2, 2, 46, 46, fill=AZUL, outline=AZUL)
        c.create_text(24, 24, text="TI", fill=BLANCO, font=("Segoe UI", 15, "bold"))
        nombres = tk.Frame(logo, bg=AZUL_OSCURO)
        nombres.pack(side="left", padx=10)
        tk.Label(nombres, text="TechInventory", font=("Segoe UI", 13, "bold"),
                 fg=BLANCO, bg=AZUL_OSCURO).pack(anchor="w")
        tk.Label(nombres, text="GESTIÓN TECNOLÓGICA", font=("Segoe UI", 7, "bold"),
                 fg="#a8c5e0", bg=AZUL_OSCURO).pack(anchor="w", pady=(3, 0))
        tk.Frame(self.menu, bg="#29435f", height=1).pack(fill="x", padx=18, pady=(0, 22))
        tk.Label(self.menu, text="MENÚ PRINCIPAL", font=("Segoe UI", 8, "bold"),
                 fg="#91a8c0", bg=AZUL_OSCURO).pack(anchor="w", padx=24, pady=(0, 12))
        opciones = [
            ("▦", "Panel principal"), ("▣", "Equipos"), ("▤", "Categorías"),
            ("♙", "Usuarios"), ("⇄", "Préstamos"), ("⚙", "Mantenimientos"),
            ("▥", "Reportes")
        ]
        for icono, nombre in opciones:
            tk.Button(
                self.menu, text=f"  {icono}     {nombre}", font=("Segoe UI", 10),
                fg="#c4d2e1", bg=AZUL_OSCURO, activebackground="#214b76",
                activeforeground=BLANCO, anchor="w", relief="flat", bd=0,
                cursor="hand2", padx=18, pady=12,
                command=lambda n=nombre: self.seleccionar_opcion(n)
            ).pack(fill="x", padx=12, pady=2)
        tk.Frame(self.menu, bg="#29435f", height=1).pack(fill="x", padx=18, pady=(28, 15))
        tk.Label(self.menu, text="SESIÓN ACTUAL", font=("Segoe UI", 8, "bold"),
                 fg="#91a8c0", bg=AZUL_OSCURO).pack(anchor="w", padx=24)
        tk.Label(self.menu, text=self.usuario.get("nombre", "Usuario"),
                 font=("Segoe UI", 10, "bold"), fg=BLANCO, bg=AZUL_OSCURO,
                 wraplength=190, justify="left").pack(anchor="w", padx=24, pady=(9, 3))
        tk.Label(self.menu, text=self.rol, font=("Segoe UI", 9),
                 fg="#a8c5e0", bg=AZUL_OSCURO).pack(anchor="w", padx=24)
        tk.Button(
            self.menu, text="↪   Cerrar sesión", font=("Segoe UI", 9, "bold"),
            fg="#ffc7c7", bg=AZUL_OSCURO, activebackground="#29435f",
            activeforeground=BLANCO, relief="flat", cursor="hand2", anchor="w",
            command=self.cerrar_sesion
        ).pack(side="bottom", fill="x", padx=20, pady=25)

    def limpiar(self):
        for w in self.contenido.winfo_children():
            w.destroy()

    def titulo_pagina(self, titulo):
        self.titulo.config(text=titulo)
        self.limpiar()

    def boton(self, padre, texto, comando, color=AZUL):
        return tk.Button(
            padre, text=texto, command=comando, font=("Segoe UI", 9, "bold"),
            bg=color, fg=BLANCO, activebackground=AZUL_MEDIO,
            activeforeground=BLANCO, relief="flat", cursor="hand2",
            padx=14, pady=9
        )

    def tabla(self, padre, columnas, encabezados, anchos):
        marco = tk.Frame(padre, bg=BLANCO, highlightthickness=1,
                         highlightbackground="#e5eaf1")
        marco.pack(fill="both", expand=True, pady=(12, 0))
        tabla = ttk.Treeview(marco, columns=columnas, show="headings")
        for col in columnas:
            tabla.heading(col, text=encabezados.get(col, col))
            tabla.column(col, width=anchos.get(col, 120), minwidth=65, anchor="w")
        sy = ttk.Scrollbar(marco, orient="vertical", command=tabla.yview)
        sx = ttk.Scrollbar(marco, orient="horizontal", command=tabla.xview)
        tabla.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)
        tabla.grid(row=0, column=0, sticky="nsew")
        sy.grid(row=0, column=1, sticky="ns")
        sx.grid(row=1, column=0, sticky="ew")
        marco.rowconfigure(0, weight=1)
        marco.columnconfigure(0, weight=1)
        return tabla

    def seleccionar_opcion(self, opcion):
        acciones = {
            "Panel principal": self.crear_inicio,
            "Equipos": self.mostrar_equipos,
            "Categorías": self.mostrar_categorias,
            "Usuarios": self.mostrar_usuarios,
            "Préstamos": self.mostrar_prestamos,
            "Mantenimientos": self.mostrar_mantenimientos,
            "Reportes": self.mostrar_reportes
        }
        acciones[opcion]()

    # -------------------- INICIO --------------------
    def crear_inicio(self):
        self.titulo_pagina("Panel principal")
        tk.Label(self.contenido, text="Resumen general",
                 font=("Segoe UI", 21, "bold"), fg=AZUL_OSCURO,
                 bg=FONDO).pack(anchor="w")
        tk.Label(self.contenido, text="Consulta el estado actual de los activos tecnológicos.",
                 font=("Segoe UI", 10), fg=GRIS, bg=FONDO).pack(anchor="w", pady=(5, 20))
        tarjetas = tk.Frame(self.contenido, bg=FONDO)
        tarjetas.pack(fill="x")
        self.indicadores = {}
        for clave, titulo, color in [
            ("equipos", "Equipos registrados", AZUL),
            ("categorias", "Categorías", "#159e9a"),
            ("prestamos", "Préstamos activos", "#d58a32"),
            ("mantenimientos", "Mantenimientos abiertos", "#8b69c7")
        ]:
            card = tk.Frame(tarjetas, bg=BLANCO, highlightthickness=1,
                            highlightbackground="#e5eaf1")
            card.pack(side="left", fill="both", expand=True, padx=(0, 10), ipady=12)
            tk.Frame(card, bg=color, height=5).pack(fill="x")
            tk.Label(card, text=titulo, font=("Segoe UI", 9), fg=GRIS,
                     bg=BLANCO).pack(anchor="w", padx=14, pady=(13, 4))
            val = tk.Label(card, text="—", font=("Segoe UI", 24, "bold"),
                           fg=AZUL_OSCURO, bg=BLANCO)
            val.pack(anchor="w", padx=14, pady=(0, 10))
            self.indicadores[clave] = val
        tk.Label(self.contenido, text="Últimos equipos registrados",
                 font=("Segoe UI", 14, "bold"), fg=AZUL_OSCURO,
                 bg=FONDO).pack(anchor="w", pady=(25, 5))
        self.tabla_inicio = self.tabla(
            self.contenido,
            ("placa", "nombre", "marca", "categoria", "estado", "ubicacion"),
            {"placa":"Placa","nombre":"Equipo","marca":"Marca","categoria":"Categoría",
             "estado":"Estado","ubicacion":"Ubicación"},
            {"placa":100,"nombre":160,"marca":100,"categoria":120,"estado":130,"ubicacion":150}
        )
        self.actualizar_inicio()

    def actualizar_inicio(self):
        consultas = {
            "equipos": "SELECT COUNT(*) total FROM equipos",
            "categorias": "SELECT COUNT(*) total FROM categorias",
            "prestamos": "SELECT COUNT(*) total FROM prestamos WHERE fecha_devolucion IS NULL",
            "mantenimientos": "SELECT COUNT(*) total FROM mantenimientos WHERE estado='Abierto'"
        }
        try:
            for k, sql in consultas.items():
                r = consultar(sql, uno=True)
                self.indicadores[k].config(text=str(r["total"] if r else 0))
            rows = consultar(
                """SELECT e.placa,e.nombre,e.marca,c.nombre categoria,e.estado,e.ubicacion
                   FROM equipos e LEFT JOIN categorias c ON c.id=e.categoria_id
                   ORDER BY e.id DESC LIMIT 10""", todos=True
            )
            self.rellenar(self.tabla_inicio, rows, [
                "placa","nombre","marca","categoria","estado","ubicacion"
            ])
        except Exception as e:
            messagebox.showerror("Panel principal", str(e), parent=self.ventana)

    def rellenar(self, tabla, filas, campos):
        for item in tabla.get_children():
            tabla.delete(item)
        for fila in filas or []:
            tabla.insert("", "end", values=tuple(fila.get(c) or "" for c in campos))

    # -------------------- EQUIPOS --------------------
    def mostrar_equipos(self):
        self.titulo_pagina("Gestión de equipos")
        tk.Label(self.contenido, text="Equipos tecnológicos",
                 font=("Segoe UI", 21, "bold"), fg=AZUL_OSCURO, bg=FONDO).pack(anchor="w")
        acciones = tk.Frame(self.contenido, bg=FONDO); acciones.pack(fill="x", pady=15)
        if self.puede_operar:
            self.boton(acciones, "＋ Registrar equipo", lambda: self.form_equipo()).pack(side="left", padx=(0,8))
            self.boton(acciones, "✎ Editar", self.editar_equipo, AZUL_MEDIO).pack(side="left", padx=8)
            if self.es_admin:
                self.boton(acciones, "Eliminar", self.eliminar_equipo, "#c0392b").pack(side="left", padx=8)
        self.boton(acciones, "Actualizar", self.cargar_equipos, "#159e9a").pack(side="right")
        self.tabla_equipos = self.tabla(
            self.contenido, ("id","placa","serial","nombre","marca","modelo","categoria","estado","ubicacion"),
            {"id":"ID","placa":"Placa","serial":"Serial","nombre":"Equipo","marca":"Marca",
             "modelo":"Modelo","categoria":"Categoría","estado":"Estado","ubicacion":"Ubicación"},
            {"id":45,"placa":95,"serial":110,"nombre":145,"marca":90,"modelo":90,
             "categoria":110,"estado":125,"ubicacion":130}
        )
        self.cargar_equipos()

    def cargar_equipos(self):
        try:
            rows = consultar(
                """SELECT e.id,e.placa,e.serial,e.nombre,e.marca,e.modelo,
                          c.nombre categoria,e.estado,e.ubicacion
                   FROM equipos e LEFT JOIN categorias c ON c.id=e.categoria_id
                   ORDER BY e.id DESC""", todos=True
            )
            self.rellenar(self.tabla_equipos, rows,
                          ["id","placa","serial","nombre","marca","modelo","categoria","estado","ubicacion"])
        except Exception as e:
            messagebox.showerror("Equipos", str(e), parent=self.ventana)

    def seleccionado(self, tabla, nombre):
        sel = tabla.selection()
        if not sel:
            messagebox.showwarning("Selección requerida", f"Selecciona un registro de {nombre}.",
                                   parent=self.ventana)
            return None
        return tabla.item(sel[0], "values")

    def form_equipo(self, actual=None):
        cats = consultar("SELECT id,nombre FROM categorias ORDER BY nombre", todos=True) or []
        if not cats:
            messagebox.showwarning("Categorías", "Registra primero una categoría.", parent=self.ventana); return
        w = self.ventana_form("Editar equipo" if actual else "Registrar equipo", "520x650")
        campos = {}
        for label, key in [("Placa *","placa"),("Serial","serial"),("Nombre *","nombre"),
                           ("Marca","marca"),("Modelo","modelo"),("Ubicación","ubicacion")]:
            campos[key] = self.entrada_form(w, label, actual.get(key) if actual else "")
        cat = self.combo_form(w, "Categoría *", [x["nombre"] for x in cats])
        estado = self.combo_form(w, "Estado", ESTADOS)
        if actual:
            cat.set(actual["categoria"] or cats[0]["nombre"])
            estado.set(actual["estado"])
        else:
            cat.current(0); estado.set("Disponible")
        def guardar():
            placa, nombre = campos["placa"].get().strip(), campos["nombre"].get().strip()
            if not placa or not nombre or not cat.get():
                messagebox.showwarning("Datos", "Placa, nombre y categoría son obligatorios.", parent=w); return
            cat_id = next(x["id"] for x in cats if x["nombre"] == cat.get())
            vals = (placa, campos["serial"].get().strip() or None, nombre,
                    campos["marca"].get().strip() or None, campos["modelo"].get().strip() or None,
                    cat_id, estado.get(), campos["ubicacion"].get().strip() or None)
            try:
                if actual:
                    consultar("""UPDATE equipos SET placa=%s,serial=%s,nombre=%s,marca=%s,
                                 modelo=%s,categoria_id=%s,estado=%s,ubicacion=%s WHERE id=%s""",
                              vals+(actual["id"],), commit=True)
                else:
                    consultar("""INSERT INTO equipos(placa,serial,nombre,marca,modelo,categoria_id,estado,ubicacion)
                                 VALUES(%s,%s,%s,%s,%s,%s,%s,%s)""", vals, commit=True)
                w.destroy(); self.cargar_equipos()
                messagebox.showinfo("Correcto", "Equipo guardado correctamente.", parent=self.ventana)
            except Exception as e:
                messagebox.showerror("No fue posible guardar", f"Verifica placa/serial duplicados.\n\n{e}", parent=w)
        self.boton(w, "Guardar equipo", guardar).pack(fill="x", padx=30, pady=18)

    def editar_equipo(self):
        v = self.seleccionado(self.tabla_equipos, "equipos")
        if v:
            self.form_equipo(dict(zip(["id","placa","serial","nombre","marca","modelo","categoria","estado","ubicacion"],v)))

    def eliminar_equipo(self):
        v = self.seleccionado(self.tabla_equipos, "equipos")
        if not v: return
        if not messagebox.askyesno("Confirmar", f"¿Eliminar el equipo {v[1]}?", parent=self.ventana): return
        try:
            consultar("DELETE FROM equipos WHERE id=%s", (v[0],), commit=True)
            self.cargar_equipos()
        except Exception as e:
            messagebox.showerror("No se puede eliminar", f"Puede tener préstamos o mantenimientos asociados.\n\n{e}", parent=self.ventana)

    # -------------------- CATEGORÍAS --------------------
    def mostrar_categorias(self):
        self.titulo_pagina("Gestión de categorías")
        tk.Label(self.contenido, text="Categorías de equipos", font=("Segoe UI",21,"bold"),
                 fg=AZUL_OSCURO,bg=FONDO).pack(anchor="w")
        bar=tk.Frame(self.contenido,bg=FONDO); bar.pack(fill="x",pady=15)
        if self.es_admin:
            self.boton(bar,"＋ Nueva categoría",lambda:self.form_categoria()).pack(side="left",padx=(0,8))
            self.boton(bar,"Editar",self.editar_categoria,AZUL_MEDIO).pack(side="left",padx=8)
            self.boton(bar,"Eliminar",self.eliminar_categoria,"#c0392b").pack(side="left",padx=8)
        self.boton(bar,"Actualizar",self.cargar_categorias,"#159e9a").pack(side="right")
        self.tabla_categorias=self.tabla(self.contenido,("id","nombre","descripcion"),
            {"id":"ID","nombre":"Categoría","descripcion":"Descripción"},
            {"id":60,"nombre":220,"descripcion":520})
        self.cargar_categorias()

    def cargar_categorias(self):
        rows=consultar("SELECT id,nombre,descripcion FROM categorias ORDER BY nombre",todos=True)
        self.rellenar(self.tabla_categorias,rows,["id","nombre","descripcion"])

    def form_categoria(self, actual=None):
        w=self.ventana_form("Categoría","440x340")
        nombre=self.entrada_form(w,"Nombre *",actual["nombre"] if actual else "")
        desc=self.entrada_form(w,"Descripción",actual.get("descripcion") if actual else "")
        def guardar():
            n=nombre.get().strip()
            if not n:
                messagebox.showwarning("Dato requerido","Escribe el nombre.",parent=w); return
            try:
                if actual:
                    consultar("UPDATE categorias SET nombre=%s,descripcion=%s WHERE id=%s",
                              (n,desc.get().strip() or None,actual["id"]),commit=True)
                else:
                    consultar("INSERT INTO categorias(nombre,descripcion) VALUES(%s,%s)",
                              (n,desc.get().strip() or None),commit=True)
                w.destroy(); self.cargar_categorias()
            except Exception as e:
                messagebox.showerror("Categoría",f"El nombre puede estar repetido o en uso.\n\n{e}",parent=w)
        self.boton(w,"Guardar categoría",guardar).pack(fill="x",padx=30,pady=18)

    def editar_categoria(self):
        v=self.seleccionado(self.tabla_categorias,"categorías")
        if v:self.form_categoria({"id":int(v[0]),"nombre":v[1],"descripcion":v[2]})

    def eliminar_categoria(self):
        v=self.seleccionado(self.tabla_categorias,"categorías")
        if not v:return
        if not messagebox.askyesno("Confirmar",f"¿Eliminar {v[1]}?",parent=self.ventana):return
        try:
            consultar("DELETE FROM categorias WHERE id=%s",(v[0],),commit=True); self.cargar_categorias()
        except Exception as e:
            messagebox.showerror("No se puede eliminar",f"Hay equipos asociados a esta categoría.\n\n{e}",parent=self.ventana)

    # -------------------- USUARIOS --------------------
    def mostrar_usuarios(self):
        self.titulo_pagina("Gestión de usuarios")
        tk.Label(self.contenido,text="Usuarios del sistema",font=("Segoe UI",21,"bold"),
                 fg=AZUL_OSCURO,bg=FONDO).pack(anchor="w")
        bar=tk.Frame(self.contenido,bg=FONDO);bar.pack(fill="x",pady=15)
        if self.es_admin:
            self.boton(bar,"＋ Crear usuario",lambda:self.form_usuario()).pack(side="left",padx=(0,8))
            self.boton(bar,"Editar usuario",self.editar_usuario,AZUL_MEDIO).pack(side="left",padx=8)
            self.boton(bar,"Activar / desactivar",self.cambiar_estado_usuario,"#b7791f").pack(side="left",padx=8)
        self.boton(bar,"Actualizar",self.cargar_usuarios,"#159e9a").pack(side="right")
        self.tabla_usuarios=self.tabla(self.contenido,("id","nombre","correo","rol","estado"),
            {"id":"ID","nombre":"Nombre","correo":"Correo","rol":"Rol","estado":"Estado"},
            {"id":50,"nombre":180,"correo":250,"rol":140,"estado":100})
        self.cargar_usuarios()

    def cargar_usuarios(self):
        rows=consultar("SELECT id,nombre,correo,rol,estado FROM usuarios ORDER BY id DESC",todos=True)
        for r in rows or []: r["estado"]="Activo" if r["estado"] else "Inactivo"
        self.rellenar(self.tabla_usuarios,rows,["id","nombre","correo","rol","estado"])

    def form_usuario(self,actual=None):
        if not self.es_admin:return
        w=self.ventana_form("Editar usuario" if actual else "Crear usuario","480x560")
        nombre=self.entrada_form(w,"Nombre completo *",actual["nombre"] if actual else "")
        correo=self.entrada_form(w,"Correo electrónico *",actual["correo"] if actual else "")
        password=self.entrada_form(w,"Contraseña *" if not actual else "Nueva contraseña (dejar vacía para conservar)","",password=True)
        rol=self.combo_form(w,"Rol",ROLES);rol.set(actual["rol"] if actual else "Consulta")
        activo=tk.BooleanVar(value=bool(actual["activo"]) if actual else True)
        tk.Checkbutton(w,text="Usuario activo",variable=activo,bg=FONDO,
                       fg=TEXTO,activebackground=FONDO).pack(anchor="w",padx=30,pady=8)
        def guardar():
            n,c,p=nombre.get().strip(),correo.get().strip(),password.get()
            if not n or not c or (not actual and not p):
                messagebox.showwarning("Datos obligatorios","Completa nombre, correo y contraseña.",parent=w);return
            try:
                if actual:
                    if p:
                        consultar("""UPDATE usuarios SET nombre=%s,correo=%s,rol=%s,estado=%s,contrasena=%s WHERE id=%s""",
                                  (n,c,rol.get(),activo.get(),generate_password_hash(p),actual["id"]),commit=True)
                    else:
                        consultar("""UPDATE usuarios SET nombre=%s,correo=%s,rol=%s,estado=%s WHERE id=%s""",
                                  (n,c,rol.get(),activo.get(),actual["id"]),commit=True)
                else:
                    consultar("""INSERT INTO usuarios(nombre,correo,contrasena,rol,estado)
                                 VALUES(%s,%s,%s,%s,%s)""",
                              (n,c,generate_password_hash(p),rol.get(),activo.get()),commit=True)
                w.destroy();self.cargar_usuarios()
                messagebox.showinfo("Usuarios","Usuario guardado. La contraseña se almacenó mediante hash seguro.",parent=self.ventana)
            except Exception as e:
                messagebox.showerror("Usuarios",f"Verifica que el correo no esté registrado.\n\n{e}",parent=w)
        self.boton(w,"Guardar usuario",guardar).pack(fill="x",padx=30,pady=18)

    def editar_usuario(self):
        v=self.seleccionado(self.tabla_usuarios,"usuarios")
        if v:
            rows=consultar("SELECT id,nombre,correo,rol,estado FROM usuarios WHERE id=%s",(v[0],),uno=True)
            if rows:
                rows["activo"]=rows["estado"];self.form_usuario(rows)

    def cambiar_estado_usuario(self):
        v=self.seleccionado(self.tabla_usuarios,"usuarios")
        if not v:return
        if int(v[0])==int(self.usuario["id"]):
            messagebox.showwarning("Usuarios","No puedes desactivar tu propia cuenta mientras la usas.",parent=self.ventana);return
        nuevo=0 if v[4]=="Activo" else 1
        try:
            consultar("UPDATE usuarios SET estado=%s WHERE id=%s",(nuevo,v[0]),commit=True)
            self.cargar_usuarios()
        except Exception as e:messagebox.showerror("Usuarios",str(e),parent=self.ventana)

    # -------------------- PRÉSTAMOS --------------------
    def mostrar_prestamos(self):
        self.titulo_pagina("Gestión de préstamos")
        tk.Label(self.contenido,text="Préstamos de equipos",font=("Segoe UI",21,"bold"),
                 fg=AZUL_OSCURO,bg=FONDO).pack(anchor="w")
        bar=tk.Frame(self.contenido,bg=FONDO);bar.pack(fill="x",pady=15)
        if self.puede_operar:
            self.boton(bar,"＋ Registrar préstamo",self.form_prestamo).pack(side="left",padx=(0,8))
            self.boton(bar,"Registrar devolución",self.devolver_prestamo,AZUL_MEDIO).pack(side="left",padx=8)
        self.boton(bar,"Actualizar",self.cargar_prestamos,"#159e9a").pack(side="right")
        self.tabla_prestamos=self.tabla(self.contenido,
            ("id","placa","equipo","responsable","usuario","fecha","devolucion"),
            {"id":"ID","placa":"Placa","equipo":"Equipo","responsable":"Responsable",
             "usuario":"Registrado por","fecha":"Fecha préstamo","devolucion":"Fecha devolución"},
            {"id":45,"placa":100,"equipo":150,"responsable":170,"usuario":150,"fecha":160,"devolucion":160})
        self.cargar_prestamos()

    def cargar_prestamos(self):
        rows=consultar("""SELECT p.id,e.placa,e.nombre equipo,p.responsable,u.nombre usuario,
                          p.fecha_prestamo,p.fecha_devolucion
                          FROM prestamos p JOIN equipos e ON e.id=p.equipo_id
                          JOIN usuarios u ON u.id=p.usuario_id ORDER BY p.id DESC""",todos=True)
        for r in rows or []:
            r["fecha_prestamo"]=str(r["fecha_prestamo"])
            r["fecha_devolucion"]=str(r["fecha_devolucion"]) if r["fecha_devolucion"] else "Activo"
        self.rellenar(self.tabla_prestamos,rows,["id","placa","equipo","responsable","usuario","fecha_prestamo","fecha_devolucion"])

    def form_prestamo(self):
        equipos=consultar("SELECT id,placa,nombre FROM equipos WHERE estado='Disponible' ORDER BY placa",todos=True) or []
        usuarios=consultar("SELECT id,nombre FROM usuarios WHERE estado=1 ORDER BY nombre",todos=True) or []
        if not equipos:
            messagebox.showwarning("Préstamos","No hay equipos disponibles para prestar.",parent=self.ventana);return
        if not usuarios:
            messagebox.showwarning("Préstamos","No hay usuarios activos.",parent=self.ventana);return
        w=self.ventana_form("Registrar préstamo","500x470")
        eq=self.combo_form(w,"Equipo disponible",[f'{x["placa"]} - {x["nombre"]}' for x in equipos]);eq.current(0)
        usu=self.combo_form(w,"Usuario que registra",[f'{x["id"]} - {x["nombre"]}' for x in usuarios])
        default=next((i for i,x in enumerate(usuarios) if x["id"]==self.usuario["id"]),0);usu.current(default)
        resp=self.entrada_form(w,"Responsable que recibe *","")
        obs=self.entrada_form(w,"Observaciones","")
        def guardar():
            if not resp.get().strip():
                messagebox.showwarning("Dato requerido","Escribe el responsable que recibe el equipo.",parent=w);return
            e=equipos[eq.current()];u=usuarios[usu.current()]
            try:
                ejecutar_transaccion([
                    ("INSERT INTO prestamos(equipo_id,usuario_id,responsable,observaciones) VALUES(%s,%s,%s,%s)",
                     (e["id"],u["id"],resp.get().strip(),obs.get().strip() or None)),
                    ("UPDATE equipos SET estado='Asignado' WHERE id=%s AND estado='Disponible'",(e["id"],))
                ])
                w.destroy();self.cargar_prestamos()
                messagebox.showinfo("Préstamo","Préstamo registrado correctamente.",parent=self.ventana)
            except Exception as ex:messagebox.showerror("Préstamo",str(ex),parent=w)
        self.boton(w,"Guardar préstamo",guardar).pack(fill="x",padx=30,pady=18)

    def devolver_prestamo(self):
        v=self.seleccionado(self.tabla_prestamos,"préstamos")
        if not v:return
        if v[6]!="Activo":
            messagebox.showinfo("Devolución","Este préstamo ya figura como devuelto.",parent=self.ventana);return
        if not messagebox.askyesno("Confirmar devolución",f"¿Registrar la devolución de {v[1]}?",parent=self.ventana):return
        try:
            ejecutar_transaccion([
                ("UPDATE prestamos SET fecha_devolucion=NOW() WHERE id=%s AND fecha_devolucion IS NULL",(v[0],)),
                ("UPDATE equipos SET estado=CASE WHEN EXISTS(SELECT 1 FROM mantenimientos m WHERE m.equipo_id=equipos.id AND m.estado='Abierto') THEN 'En mantenimiento' ELSE 'Disponible' END WHERE id=(SELECT equipo_id FROM prestamos WHERE id=%s)",(v[0],))
            ])
            self.cargar_prestamos()
            messagebox.showinfo("Devolución","Devolución registrada.",parent=self.ventana)
        except Exception as e:messagebox.showerror("Devolución",str(e),parent=self.ventana)

    # -------------------- MANTENIMIENTOS --------------------
    def mostrar_mantenimientos(self):
        self.titulo_pagina("Gestión de mantenimientos")
        tk.Label(self.contenido,text="Mantenimientos de equipos",font=("Segoe UI",21,"bold"),
                 fg=AZUL_OSCURO,bg=FONDO).pack(anchor="w")
        bar=tk.Frame(self.contenido,bg=FONDO);bar.pack(fill="x",pady=15)
        if self.puede_operar:self.boton(bar,"＋ Abrir mantenimiento",self.form_mantenimiento).pack(side="left",padx=(0,8))
        if self.puede_operar:self.boton(bar,"Cerrar mantenimiento",self.cerrar_mantenimiento,AZUL_MEDIO).pack(side="left",padx=8)
        self.boton(bar,"Actualizar",self.cargar_mantenimientos,"#159e9a").pack(side="right")
        self.tabla_mantenimientos=self.tabla(self.contenido,
            ("id","placa","equipo","tecnico","descripcion","estado","inicio","fin"),
            {"id":"ID","placa":"Placa","equipo":"Equipo","tecnico":"Responsable",
             "descripcion":"Descripción","estado":"Estado","inicio":"Fecha inicio","fin":"Fecha fin"},
            {"id":45,"placa":90,"equipo":130,"tecnico":140,"descripcion":210,"estado":100,"inicio":150,"fin":150})
        self.cargar_mantenimientos()

    def cargar_mantenimientos(self):
        rows=consultar("""SELECT m.id,e.placa,e.nombre equipo,u.nombre tecnico,m.descripcion,m.estado,
                          m.fecha_inicio,m.fecha_fin FROM mantenimientos m
                          JOIN equipos e ON e.id=m.equipo_id JOIN usuarios u ON u.id=m.usuario_id
                          ORDER BY m.id DESC""",todos=True)
        for r in rows or []:
            r["fecha_inicio"]=str(r["fecha_inicio"])
            r["fecha_fin"]=str(r["fecha_fin"]) if r["fecha_fin"] else ""
        self.rellenar(self.tabla_mantenimientos,rows,["id","placa","equipo","tecnico","descripcion","estado","fecha_inicio","fecha_fin"])

    def form_mantenimiento(self):
        equipos=consultar("SELECT id,placa,nombre FROM equipos WHERE estado='Disponible' ORDER BY placa",todos=True) or []
        usuarios=consultar("SELECT id,nombre FROM usuarios WHERE estado=1 ORDER BY nombre",todos=True) or []
        if not equipos:
            messagebox.showwarning("Mantenimiento","Se requiere un equipo disponible.",parent=self.ventana);return
        if not usuarios:
            messagebox.showwarning("Mantenimiento","No hay usuarios activos.",parent=self.ventana);return
        w=self.ventana_form("Abrir mantenimiento","500x470")
        eq=self.combo_form(w,"Equipo disponible",[f'{x["placa"]} - {x["nombre"]}' for x in equipos]);eq.current(0)
        us=self.combo_form(w,"Responsable",[f'{x["id"]} - {x["nombre"]}' for x in usuarios])
        idx=next((i for i,x in enumerate(usuarios) if x["id"]==self.usuario["id"]),0);us.current(idx)
        desc=self.entrada_form(w,"Descripción del mantenimiento *","")
        def guardar():
            d=desc.get().strip()
            if not d:
                messagebox.showwarning("Dato requerido","Describe el mantenimiento.",parent=w);return
            e=equipos[eq.current()];u=usuarios[us.current()]
            try:
                ejecutar_transaccion([
                    ("INSERT INTO mantenimientos(equipo_id,usuario_id,descripcion,estado) VALUES(%s,%s,%s,'Abierto')",(e["id"],u["id"],d)),
                    ("UPDATE equipos SET estado='En mantenimiento' WHERE id=%s AND estado='Disponible'",(e["id"],))
                ])
                w.destroy();self.cargar_mantenimientos()
                messagebox.showinfo("Mantenimiento","Mantenimiento abierto correctamente.",parent=self.ventana)
            except Exception as ex:messagebox.showerror("Mantenimiento",str(ex),parent=w)
        self.boton(w,"Guardar mantenimiento",guardar).pack(fill="x",padx=30,pady=18)

    def cerrar_mantenimiento(self):
        v=self.seleccionado(self.tabla_mantenimientos,"mantenimientos")
        if not v:return
        if v[5]!="Abierto":
            messagebox.showinfo("Mantenimiento","Este mantenimiento ya está cerrado.",parent=self.ventana);return
        if not messagebox.askyesno("Confirmar","¿Cerrar este mantenimiento?",parent=self.ventana):return
        try:
            ejecutar_transaccion([
                ("UPDATE mantenimientos SET estado='Cerrado',fecha_fin=NOW() WHERE id=%s AND estado='Abierto'",(v[0],)),
                ("UPDATE equipos SET estado=CASE WHEN EXISTS(SELECT 1 FROM prestamos p WHERE p.equipo_id=equipos.id AND p.fecha_devolucion IS NULL) THEN 'Asignado' ELSE 'Disponible' END WHERE id=(SELECT equipo_id FROM mantenimientos WHERE id=%s)",(v[0],))
            ])
            self.cargar_mantenimientos()
            messagebox.showinfo("Mantenimiento","Mantenimiento cerrado.",parent=self.ventana)
        except Exception as e:messagebox.showerror("Mantenimiento",str(e),parent=self.ventana)

    # -------------------- REPORTES --------------------
    def mostrar_reportes(self):
        self.titulo_pagina("Reportes")
        tk.Label(self.contenido,text="Reportes del inventario",font=("Segoe UI",21,"bold"),
                 fg=AZUL_OSCURO,bg=FONDO).pack(anchor="w")
        bar=tk.Frame(self.contenido,bg=FONDO);bar.pack(fill="x",pady=15)
        self.tipo_reporte=ttk.Combobox(bar,state="readonly",width=32,
            values=["Inventario general","Equipos por estado","Equipos por categoría",
                    "Préstamos activos","Historial de préstamos","Mantenimientos abiertos",
                    "Historial de mantenimientos"])
        self.tipo_reporte.current(0);self.tipo_reporte.pack(side="left",padx=(0,10),ipady=5)
        self.boton(bar,"Generar reporte",self.generar_reporte).pack(side="left",padx=5)
        self.boton(bar,"Exportar CSV",self.exportar_reporte,"#159e9a").pack(side="left",padx=5)
        self.columnas_reporte=[]
        self.tabla_reporte=self.tabla(self.contenido,("mensaje",),{"mensaje":"Genera un reporte para visualizar los resultados."},{"mensaje":600})
        self.datos_reporte=[]

    def generar_reporte(self):
        tipo=self.tipo_reporte.get()
        consultas={
            "Inventario general":("""SELECT e.placa,e.serial,e.nombre equipo,e.marca,e.modelo,c.nombre categoria,
                                    e.estado,e.ubicacion,e.fecha_registro FROM equipos e
                                    LEFT JOIN categorias c ON c.id=e.categoria_id ORDER BY e.placa""",
                                  ["placa","serial","equipo","marca","modelo","categoria","estado","ubicacion","fecha_registro"]),
            "Equipos por estado":("""SELECT estado,COUNT(*) total FROM equipos GROUP BY estado ORDER BY estado""",["estado","total"]),
            "Equipos por categoría":("""SELECT c.nombre categoria,COUNT(e.id) total FROM categorias c
                                      LEFT JOIN equipos e ON e.categoria_id=c.id GROUP BY c.id,c.nombre ORDER BY c.nombre""",["categoria","total"]),
            "Préstamos activos":("""SELECT p.id,e.placa,e.nombre equipo,p.responsable,u.nombre usuario,
                                   p.fecha_prestamo,p.observaciones FROM prestamos p
                                   JOIN equipos e ON e.id=p.equipo_id JOIN usuarios u ON u.id=p.usuario_id
                                   WHERE p.fecha_devolucion IS NULL ORDER BY p.fecha_prestamo DESC""",
                                 ["id","placa","equipo","responsable","usuario","fecha_prestamo","observaciones"]),
            "Historial de préstamos":("""SELECT p.id,e.placa,e.nombre equipo,p.responsable,u.nombre usuario,
                                        p.fecha_prestamo,p.fecha_devolucion,p.observaciones FROM prestamos p
                                        JOIN equipos e ON e.id=p.equipo_id JOIN usuarios u ON u.id=p.usuario_id
                                        ORDER BY p.id DESC""",
                                      ["id","placa","equipo","responsable","usuario","fecha_prestamo","fecha_devolucion","observaciones"]),
            "Mantenimientos abiertos":("""SELECT m.id,e.placa,e.nombre equipo,u.nombre responsable,m.descripcion,
                                         m.estado,m.fecha_inicio FROM mantenimientos m
                                         JOIN equipos e ON e.id=m.equipo_id JOIN usuarios u ON u.id=m.usuario_id
                                         WHERE m.estado='Abierto' ORDER BY m.fecha_inicio DESC""",
                                       ["id","placa","equipo","responsable","descripcion","estado","fecha_inicio"]),
            "Historial de mantenimientos":("""SELECT m.id,e.placa,e.nombre equipo,u.nombre responsable,m.descripcion,
                                              m.estado,m.fecha_inicio,m.fecha_fin FROM mantenimientos m
                                              JOIN equipos e ON e.id=m.equipo_id JOIN usuarios u ON u.id=m.usuario_id
                                              ORDER BY m.id DESC""",
                                            ["id","placa","equipo","responsable","descripcion","estado","fecha_inicio","fecha_fin"])
        }
        try:
            sql,cols=consultas[tipo]
            rows=consultar(sql,todos=True) or []
            self.datos_reporte=rows
            self.columnas_reporte=cols
            for item in self.tabla_reporte.get_children():self.tabla_reporte.delete(item)
            self.tabla_reporte["columns"]=cols
            self.tabla_reporte["show"]="headings"
            for col in cols:
                self.tabla_reporte.heading(col,text=col.replace("_"," ").title())
                self.tabla_reporte.column(col,width=145,minwidth=70,anchor="w")
            for row in rows:
                vals=[]
                for col in cols:
                    val=row.get(col)
                    vals.append(str(val) if val is not None else "")
                self.tabla_reporte.insert("","end",values=vals)
            if not rows:messagebox.showinfo("Reporte","La consulta no devolvió registros.",parent=self.ventana)
        except Exception as e:messagebox.showerror("Reportes",str(e),parent=self.ventana)

    def exportar_reporte(self):
        if not self.datos_reporte or not self.columnas_reporte:
            messagebox.showwarning("Exportar","Primero genera un reporte con información.",parent=self.ventana);return
        ruta=filedialog.asksaveasfilename(
            parent=self.ventana,defaultextension=".csv",
            filetypes=[("Archivo CSV","*.csv")],initialfile="reporte_techinventory.csv")
        if not ruta:return
        try:
            with open(ruta,"w",newline="",encoding="utf-8-sig") as f:
                writer=csv.writer(f,delimiter=";")
                writer.writerow(self.columnas_reporte)
                for row in self.datos_reporte:
                    writer.writerow([row.get(c) if row.get(c) is not None else "" for c in self.columnas_reporte])
            messagebox.showinfo("Exportación",f"Reporte guardado correctamente:\n{ruta}",parent=self.ventana)
        except Exception as e:messagebox.showerror("Exportación",str(e),parent=self.ventana)

    # -------------------- FORMULARIOS COMPARTIDOS --------------------
    def ventana_form(self,titulo,geometria):
        w=tk.Toplevel(self.ventana);w.title(titulo);w.geometry(geometria)
        w.resizable(False,False);w.configure(bg=FONDO);w.transient(self.ventana);w.grab_set()
        tk.Label(w,text=titulo,font=("Segoe UI",18,"bold"),fg=AZUL_OSCURO,bg=FONDO).pack(pady=(20,12))
        return w

    def entrada_form(self,padre,etiqueta,valor="",password=False):
        tk.Label(padre,text=etiqueta,font=("Segoe UI",9,"bold"),fg=TEXTO,bg=FONDO).pack(anchor="w",padx=30,pady=(7,3))
        e=ttk.Entry(padre,font=("Segoe UI",10),show="*" if password else "")
        e.pack(fill="x",padx=30,ipady=5)
        if valor:e.insert(0,str(valor))
        return e

    def combo_form(self,padre,etiqueta,valores):
        tk.Label(padre,text=etiqueta,font=("Segoe UI",9,"bold"),fg=TEXTO,bg=FONDO).pack(anchor="w",padx=30,pady=(10,3))
        c=ttk.Combobox(padre,state="readonly",values=valores,font=("Segoe UI",10))
        c.pack(fill="x",padx=30,ipady=4)
        return c

    # -------------------- SESIÓN --------------------
    def cerrar_sesion(self):
        if not messagebox.askyesno("Cerrar sesión","¿Deseas cerrar tu sesión y volver al inicio?",parent=self.ventana):
            return
        # Se destruye únicamente el panel; el formulario de login permanece
        # oculto y puede volver a mostrarse mediante el callback.
        if hasattr(self, "contenedor") and self.contenedor.winfo_exists():
            self.contenedor.destroy()
        self.ventana.withdraw()
        if self.al_cerrar_sesion:
            self.al_cerrar_sesion()
        else:
            self.ventana.destroy()

    def salir_aplicacion(self):
        if messagebox.askyesno("Salir","¿Deseas cerrar TechInventory?",parent=self.ventana):
            self.ventana.destroy()
