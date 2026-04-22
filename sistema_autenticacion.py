import tkinter as tk
from tkinter import ttk


class GestorAutenticacion:

    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Sistema de Autenticación")
        self.ventana.geometry("700x600")
        self.construir_interfaz()

    # ---------------------------
    # PESTAÑAS (Login / Registro)
    # ---------------------------
    def construir_interfaz(self):
        self.tabs = ttk.Notebook(self.ventana)

        self.pagina_login = tk.Frame(self.tabs)
        self.pagina_registro = tk.Frame(self.tabs)

        self.tabs.add(self.pagina_login, text="Inicio de Sesión")
        self.tabs.add(self.pagina_registro, text="Registro Cliente")
        self.tabs.pack(expand=True, fill="both")

        self.crear_login()
        self.crear_registro()

    # ---------------------------
    # LOGIN
    # ---------------------------
    def crear_login(self):
        tk.Label(self.pagina_login, text="Usuario o correo:").pack()
        self.campo_usuario = tk.Entry(self.pagina_login)
        self.campo_usuario.pack()

        tk.Label(self.pagina_login, text="Contraseña:").pack()
        self.campo_password = tk.Entry(self.pagina_login, show="*")
        self.campo_password.pack()

        self.chk_recordar = tk.BooleanVar()
        tk.Checkbutton(self.pagina_login, text="Recordar sesión",
                       variable=self.chk_recordar).pack()

        tk.Button(self.pagina_login, text="Ingresar",
                  command=self.btn_ingresar).pack(pady=5)
        tk.Button(self.pagina_login, text="Limpiar",
                  command=self.btn_limpiar_login).pack(pady=5)

        self.msg_login = tk.Label(self.pagina_login, text="")
        self.msg_login.pack()

    def btn_ingresar(self):
        nombre = self.campo_usuario.get()
        self.msg_login.config(text=f"Bienvenido {nombre} ✅")

    def btn_limpiar_login(self):
        self.campo_usuario.delete(0, tk.END)
        self.campo_password.delete(0, tk.END)
        self.msg_login.config(text="")

    # ---------------------------
    # REGISTRO
    # ---------------------------
    def crear_registro(self):
        seccion = tk.LabelFrame(self.pagina_registro, text="Datos del Cliente")
        seccion.pack(padx=10, pady=10, fill="both")

        # Nombre
        tk.Label(seccion, text="Nombre completo:").pack()
        self.inp_nombre = tk.Entry(seccion)
        self.inp_nombre.pack()

        # Tipo documento
        tk.Label(seccion, text="Tipo de documento:").pack()
        self.inp_tipo_doc = ttk.Combobox(seccion, values=["CC", "TI", "Pasaporte"])
        self.inp_tipo_doc.pack()

        # Número documento
        tk.Label(seccion, text="Número de documento:").pack()
        self.inp_num_doc = tk.Entry(seccion)
        self.inp_num_doc.pack()

        # Fecha nacimiento
        tk.Label(seccion, text="Fecha de nacimiento:").pack()
        self.inp_fecha = tk.Entry(seccion)
        self.inp_fecha.pack()

        # Género
        tk.Label(seccion, text="Género:").pack()
        self.var_genero = tk.StringVar()
        tk.Radiobutton(seccion, text="Masculino",
                       variable=self.var_genero, value="M").pack()
        tk.Radiobutton(seccion, text="Femenino",
                       variable=self.var_genero, value="F").pack()

        # Intereses
        tk.Label(seccion, text="Intereses:").pack()
        self.var_ropa = tk.BooleanVar()
        self.var_tecnologia = tk.BooleanVar()
        tk.Checkbutton(seccion, text="Ropa",
                       variable=self.var_ropa).pack()
        tk.Checkbutton(seccion, text="Tecnología",
                       variable=self.var_tecnologia).pack()

        # Ciudad
        tk.Label(seccion, text="Ciudad:").pack()
        self.inp_ciudad = ttk.Combobox(seccion,
                                       values=["Cúcuta", "Bogotá", "Medellín"])
        self.inp_ciudad.pack()

        # Dirección
        tk.Label(seccion, text="Dirección:").pack()
        self.inp_direccion = tk.Entry(seccion)
        self.inp_direccion.pack()

        # Observaciones
        tk.Label(seccion, text="Observaciones:").pack()
        self.inp_obs = tk.Text(seccion, height=3)
        self.inp_obs.pack()

        # Satisfacción
        tk.Label(seccion, text="Nivel de satisfacción:").pack()
        self.inp_escala = tk.Scale(seccion, from_=0, to=10, orient="horizontal")
        self.inp_escala.pack()

        # Botones
        tk.Button(seccion, text="Registrar",
                  command=self.btn_registrar).pack(pady=5)
        tk.Button(seccion, text="Limpiar",
                  command=self.btn_limpiar_registro).pack(pady=5)

        self.msg_registro = tk.Label(seccion, text="")
        self.msg_registro.pack()

    def btn_registrar(self):
        nombre = self.inp_nombre.get()
        self.msg_registro.config(text=f"Cliente {nombre} registrado ✅")

    def btn_limpiar_registro(self):
        self.inp_nombre.delete(0, tk.END)
        self.inp_num_doc.delete(0, tk.END)
        self.inp_fecha.delete(0, tk.END)
        self.inp_direccion.delete(0, tk.END)
        self.inp_obs.delete("1.0", tk.END)
        self.msg_registro.config(text="")

    # ---------------------------
    # EJECUTAR
    # ---------------------------
    def ejecutar(self):
        self.ventana.mainloop()


# ---------------------------
# MAIN
# ---------------------------
if __name__ == "__main__":
    app = GestorAutenticacion()
    app.ejecutar()