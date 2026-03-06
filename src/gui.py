import tkinter as tk
from tkinter import ttk, messagebox
from src.modelos import ClienteRegular, ClientePremium, ClienteCorporativo
from src.persistencia import GestorBaseDatos
from src.excepciones import GICError
from src.api_service import ServicioExterno

class AplicacionGIC:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor Inteligente de Clientes (GIC)")
        self.root.geometry("900x600")
        
        self.db = GestorBaseDatos()
        
        self.crear_widgets()
        self.cargar_datos()

    def crear_widgets(self):
        # Frame Formulario
        frame_form = ttk.LabelFrame(self.root, text="Datos del Cliente")
        frame_form.pack(pady=10, padx=10, fill="x")

        ttk.Label(frame_form, text="DNI:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_dni = ttk.Entry(frame_form)
        self.entry_dni.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Nombre:").grid(row=0, column=2, padx=5, pady=5)
        self.entry_nombre = ttk.Entry(frame_form)
        self.entry_nombre.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(frame_form, text="Email:").grid(row=1, column=0, padx=5, pady=5)
        self.entry_email = ttk.Entry(frame_form)
        self.entry_email.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Teléfono:").grid(row=1, column=2, padx=5, pady=5)
        self.entry_tel = ttk.Entry(frame_form)
        self.entry_tel.grid(row=1, column=3, padx=5, pady=5)

        ttk.Label(frame_form, text="Tipo:").grid(row=2, column=0, padx=5, pady=5)
        self.combo_tipo = ttk.Combobox(frame_form, values=["Regular", "Premium", "Corporativo"])
        self.combo_tipo.current(0)
        self.combo_tipo.grid(row=2, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Extra (Nivel/Empresa):").grid(row=2, column=2, padx=5, pady=5)
        self.entry_extra = ttk.Entry(frame_form)
        self.entry_extra.grid(row=2, column=3, padx=5, pady=5)

        # Botones
        frame_botones = ttk.Frame(self.root)
        frame_botones.pack(pady=5)
        
        ttk.Button(frame_botones, text="Guardar Cliente", command=self.guardar).pack(side="left", padx=5)
        ttk.Button(frame_botones, text="Eliminar Seleccionado", command=self.eliminar).pack(side="left", padx=5)
        ttk.Button(frame_botones, text="Exportar JSON", command=self.exportar).pack(side="left", padx=5)

        # Tabla
        self.tree = ttk.Treeview(self.root, columns=("DNI", "Nombre", "Email", "Tipo", "Descuento"), show="headings")
        self.tree.heading("DNI", text="DNI")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Email", text="Email")
        self.tree.heading("Tipo", text="Tipo")
        self.tree.heading("Descuento", text="Descuento")
        self.tree.pack(pady=10, padx=10, fill="both", expand=True)

    def cargar_datos(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            clientes = self.db.obtener_todos()
            for c in clientes:
                self.tree.insert("", "end", values=(c.dni, c.nombre, c.email, c.obtener_tipo(), f"{c.calcular_descuento()*100}%"))
        except GICError as e:
            messagebox.showerror("Error", str(e))

    def guardar(self):
        dni = self.entry_dni.get()
        nombre = self.entry_nombre.get()
        email = self.entry_email.get()
        tel = self.entry_tel.get()
        tipo = self.combo_tipo.get()
        extra = self.entry_extra.get()

        try:
            # 1. Validación API Externa
            if not ServicioExterno.validar_identidad_api(dni):
                messagebox.showwarning("API Validación", "El DNI no pasó la validación externa (Simulación: DNI termina en 0).")
                return

            # 2. Creación del Objeto (Polimorfismo)
            if tipo == "Regular":
                cliente = ClienteRegular(dni, nombre, email, tel)
            elif tipo == "Premium":
                nivel = int(extra) if extra.isdigit() else 1
                cliente = ClientePremium(dni, nombre, email, tel, nivel)
            elif tipo == "Corporativo":
                cliente = ClienteCorporativo(dni, nombre, email, tel, extra)
            else:
                return

            # 3. Persistencia
            self.db.guardar_cliente(cliente)
            
            # 4. Notificación API
            ServicioExterno.enviar_email_bienvenida(email, nombre)
            
            messagebox.showinfo("Éxito", "Cliente guardado correctamente.")
            self.limpiar_form()
            self.cargar_datos()

        except GICError as e:
            messagebox.showerror("Error de Validación/BD", str(e))
        except ValueError:
            messagebox.showerror("Error", "Datos numéricos inválidos en campo Extra.")
        except Exception as e:
            messagebox.showerror("Error Crítico", f"Ocurrió un error inesperado: {e}")

    def eliminar(self):
        seleccion = self.tree.selection()
        if not seleccion:
            return
        item = self.tree.item(seleccion[0])
        dni = item['values'][0]
        self.db.eliminar_cliente(str(dni))
        self.cargar_datos()

    def exportar(self):
        self.db.exportar_json("d:/Clases Python/Modulo 4/Proyecto Módulo 4/data/export_clientes.json")
        messagebox.showinfo("Exportar", "Datos exportados a JSON en carpeta data/")

    def limpiar_form(self):
        self.entry_dni.delete(0, 'end')
        self.entry_nombre.delete(0, 'end')
        self.entry_email.delete(0, 'end')
        self.entry_tel.delete(0, 'end')
        self.entry_extra.delete(0, 'end')