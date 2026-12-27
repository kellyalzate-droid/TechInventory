import tkinter as tk
from tkinter import messagebox
from db import validar_usuario

AZUL_OSCURO = "#10243e"
AZUL_MEDIO = "#193958"
AZUL = "#2878d0"
TURQUESA = "#22b8c7"
GRIS = "#718096"
BLANCO = "#ffffff"


class TechInventoryApp:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("TechInventory | Iniciar sesión")
        self.ventana.geometry("1000x760")
        self.ventana.minsize(800, 680)
        self.ventana.configure(bg=AZUL_OSCURO)
        self.mostrar_password = False
        self.dashboard_abierto = False
        self.dashboard = None
        self.crear_interfaz()
        self.ventana.bind("<Return>", lambda event: self.iniciar_sesion())

    def color_degradado(self, inicio, fin, pasos):
        a = tuple(int(inicio[i:i+2], 16) for i in (1, 3, 5))
        b = tuple(int(fin[i:i+2], 16) for i in (1, 3, 5))
        colores = []
        for paso in range(pasos):
            p = paso / max(pasos - 1, 1)
            rgb = tuple(int(a[i] + (b[i] - a[i]) * p) for i in range(3))
            colores.append("#{0:02x}{1:02x}{2:02x}".format(*rgb))
        return colores

    def rectangulo_redondeado(self, canvas, x1, y1, x2, y2, radio, color):
        puntos = [
            x1+radio,y1, x2-radio,y1, x2,y1, x2,y1+radio,
            x2,y2-radio, x2,y2, x2-radio,y2, x1+radio,y2,
            x1,y2, x1,y2-radio, x1,y1+radio, x1,y1
        ]
        return canvas.create_polygon(
            puntos, smooth=True, splinesteps=36, fill=color, outline=color
        )

    def crear_interfaz(self):
        self.canvas = tk.Canvas(self.ventana, highlightthickness=0, bd=0)
        self.canvas.pack(fill="both", expand=True)
        self.colores = self.color_degradado("#10243e", "#2878d0", 300)
        self.dibujar_fondo()
        self.canvas.create_oval(-130, 70, 250, 450, outline="#244b70", width=2)
        self.canvas.create_oval(780, 400, 1150, 780, outline="#3979ad", width=2)
        self.canvas.create_oval(820, -130, 1100, 150, outline="#244b70", width=2)
        self.rectangulo_redondeado(self.canvas, 275, 92, 735, 692, 24, "#102c4a")
        self.tarjeta = tk.Frame(self.canvas, bg=BLANCO, width=440, height=580)
        self.tarjeta.pack_propagate(False)
        self.tarjeta_id = self.canvas.create_window(
            500, 380, window=self.tarjeta, width=440, height=580
        )
        self.crear_contenido()
        self.canvas.bind("<Configure>", self.ajustar_tarjeta)

    def dibujar_fondo(self):
        self.canvas.delete("fondo")
        ancho = max(self.ventana.winfo_width(), 800)
        alto = max(self.ventana.winfo_height(), 680)
        for y in range(alto):
            indice = int(y / alto * (len(self.colores) - 1))
            self.canvas.create_line(0, y, ancho, y, fill=self.colores[indice], tags="fondo")
        self.canvas.tag_lower("fondo")

    def ajustar_tarjeta(self, evento):
        self.canvas.coords(self.tarjeta_id, evento.width/2, evento.height/2)
        self.canvas.itemconfigure(
            self.tarjeta_id, width=min(440, evento.width-50), height=580
        )

    def crear_contenido(self):
        logo = tk.Canvas(self.tarjeta, width=76, height=76, bg=BLANCO, highlightthickness=0)
        logo.pack(pady=(25, 10))
        logo.create_oval(4, 4, 72, 72, fill=AZUL, outline=AZUL)
        logo.create_text(38, 38, text="TI", fill=BLANCO, font=("Segoe UI", 23, "bold"))
        tk.Label(self.tarjeta, text="TechInventory", font=("Segoe UI", 27, "bold"),
                 fg=AZUL_OSCURO, bg=BLANCO).pack()
        tk.Label(self.tarjeta, text="GESTIÓN TECNOLÓGICA", font=("Segoe UI", 9, "bold"),
                 fg=GRIS, bg=BLANCO).pack(pady=(3, 23))
        tk.Label(self.tarjeta, text="¡Bienvenido!", font=("Segoe UI", 17, "bold"),
                 fg=AZUL_MEDIO, bg=BLANCO).pack(anchor="w", padx=48)
        tk.Label(self.tarjeta, text="Ingresa tus credenciales para continuar.",
                 font=("Segoe UI", 10), fg=GRIS, bg=BLANCO).pack(
                     anchor="w", padx=48, pady=(5, 23))
        tk.Label(self.tarjeta, text="Correo electrónico", font=("Segoe UI", 10, "bold"),
                 fg="#43556b", bg=BLANCO).pack(anchor="w", padx=48, pady=(0, 7))
        self.correo = tk.Entry(
            self.tarjeta, font=("Segoe UI", 11), bg="#f8fafc", fg=AZUL_OSCURO,
            relief="flat", insertbackground=AZUL, highlightthickness=1,
            highlightbackground="#dce4ed", highlightcolor=AZUL
        )
        self.correo.pack(fill="x", padx=48, ipady=12)
        tk.Label(self.tarjeta, text="Contraseña", font=("Segoe UI", 10, "bold"),
                 fg="#43556b", bg=BLANCO).pack(anchor="w", padx=48, pady=(19, 7))
        cont = tk.Frame(self.tarjeta, bg="#f8fafc", highlightthickness=1,
                        highlightbackground="#dce4ed")
        cont.pack(fill="x", padx=48)
        self.contrasena = tk.Entry(
            cont, font=("Segoe UI", 11), bg="#f8fafc", fg=AZUL_OSCURO,
            relief="flat", show="•", insertbackground=AZUL
        )
        self.contrasena.pack(side="left", fill="x", expand=True, padx=(12, 4), ipady=12)
        self.boton_ver = tk.Button(
            cont, text="Ver", font=("Segoe UI", 9, "bold"), bg="#f8fafc",
            fg=AZUL, relief="flat", cursor="hand2", command=self.alternar_password
        )
        self.boton_ver.pack(side="right", padx=10)
        self.boton_ingresar = tk.Button(
            self.tarjeta, text="INICIAR SESIÓN", font=("Segoe UI", 11, "bold"),
            bg=AZUL, fg=BLANCO, activebackground=TURQUESA,
            activeforeground=BLANCO, relief="flat", cursor="hand2",
            command=self.iniciar_sesion
        )
        self.boton_ingresar.pack(fill="x", padx=48, pady=(30, 0), ipady=13)
        self.boton_ingresar.bind("<Enter>", lambda e: self.boton_ingresar.config(bg="#2069b5"))
        self.boton_ingresar.bind("<Leave>", lambda e: self.boton_ingresar.config(bg=AZUL))
        tk.Label(self.tarjeta, text="TechInventory © 2026",
                 font=("Segoe UI", 9, "bold"), fg="#94a3b8", bg=BLANCO).pack(pady=(26, 3))
        tk.Label(self.tarjeta, text="Sistema de gestión de activos tecnológicos",
                 font=("Segoe UI", 8), fg="#94a3b8", bg=BLANCO).pack()

    def alternar_password(self):
        self.mostrar_password = not self.mostrar_password
        self.contrasena.config(show="" if self.mostrar_password else "•")
        self.boton_ver.config(text="Ocultar" if self.mostrar_password else "Ver")

    def iniciar_sesion(self):
        if self.dashboard_abierto:
            return
        correo = self.correo.get().strip()
        contrasena = self.contrasena.get()
        if not correo or not contrasena:
            messagebox.showwarning(
                "Datos incompletos", "Por favor, ingresa tu correo y contraseña.",
                parent=self.ventana
            )
            return
        self.boton_ingresar.config(state="disabled", text="VALIDANDO...")
        self.ventana.update_idletasks()
        try:
            usuario = validar_usuario(correo, contrasena)
            if not usuario:
                messagebox.showerror(
                    "Acceso denegado",
                    "Correo o contraseña incorrectos, o el usuario está inactivo.",
                    parent=self.ventana
                )
                return
            from dashboard import Dashboard
            self.canvas.pack_forget()
            self.dashboard_abierto = True
            self.ventana.withdraw()
            self.dashboard = Dashboard(
                self.ventana, usuario, al_cerrar_sesion=self.volver_login
            )
        except Exception as error:
            self.dashboard_abierto = False
            self.dashboard = None
            messagebox.showerror(
                "Error de inicio de sesión",
                f"No fue posible abrir el sistema:\n\n{error}",
                parent=self.ventana
            )
            self.ventana.deiconify()
            self.canvas.pack(fill="both", expand=True)
        finally:
            if not self.dashboard_abierto:
                self.boton_ingresar.config(state="normal", text="INICIAR SESIÓN")

    def volver_login(self):
        self.dashboard_abierto = False
        self.dashboard = None
        self.contrasena.delete(0, tk.END)
        self.mostrar_password = False
        self.contrasena.config(show="•")
        self.boton_ver.config(text="Ver")
        self.boton_ingresar.config(state="normal", text="INICIAR SESIÓN")
        self.canvas.pack(fill="both", expand=True)
        self.ventana.title("TechInventory | Iniciar sesión")
        self.ventana.geometry("1000x760")
        self.ventana.deiconify()
        self.correo.focus_set()


if __name__ == "__main__":
    ventana = tk.Tk()
    aplicacion = TechInventoryApp(ventana)
    ventana.mainloop()
