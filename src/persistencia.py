import sqlite3
import json
import csv
import os
from src.modelos import Cliente, ClienteRegular, ClientePremium, ClienteCorporativo
from src.excepciones import BaseDeDatosError

class GestorBaseDatos:
    def __init__(self, db_path="d:/Clases Python/Modulo 4/Proyecto Módulo 4/data/clientes.db"):
        self.db_path = db_path
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        self._inicializar_db()

    def _inicializar_db(self):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS clientes (
                    dni TEXT PRIMARY KEY,
                    nombre TEXT NOT NULL,
                    email TEXT NOT NULL,
                    telefono TEXT,
                    tipo TEXT NOT NULL,
                    extra TEXT,
                    fecha_registro TEXT
                )
            ''')
            conn.commit()
            conn.close()
        except sqlite3.Error as e:
            raise BaseDeDatosError(f"Error inicializando DB: {e}")

    def guardar_cliente(self, cliente: Cliente):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            extra = ""
            if isinstance(cliente, ClientePremium):
                extra = str(cliente.nivel_fidelidad)
            elif isinstance(cliente, ClienteCorporativo):
                extra = cliente.empresa_asociada

            cursor.execute('''
                INSERT OR REPLACE INTO clientes (dni, nombre, email, telefono, tipo, extra, fecha_registro)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (cliente.dni, cliente.nombre, cliente.email, cliente.telefono, cliente.obtener_tipo(), extra, cliente._fecha_registro))
            
            conn.commit()
            conn.close()
        except sqlite3.Error as e:
            raise BaseDeDatosError(f"Error guardando cliente: {e}")

    def obtener_todos(self):
        clientes = []
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM clientes")
            filas = cursor.fetchall()
            conn.close()

            for fila in filas:
                dni, nombre, email, tel, tipo, extra, fecha = fila
                if tipo == "Regular":
                    c = ClienteRegular(dni, nombre, email, tel)
                elif tipo == "Premium":
                    c = ClientePremium(dni, nombre, email, tel, int(extra) if extra else 1)
                elif tipo == "Corporativo":
                    c = ClienteCorporativo(dni, nombre, email, tel, extra)
                else:
                    c = ClienteRegular(dni, nombre, email, tel) # Fallback
                
                c._fecha_registro = fecha
                clientes.append(c)
        except sqlite3.Error as e:
            raise BaseDeDatosError(f"Error leyendo clientes: {e}")
        return clientes

    def exportar_json(self, ruta_archivo):
        clientes = self.obtener_todos()
        datos = [c.to_dict() for c in clientes]
        with open(ruta_archivo, 'w', encoding='utf-8') as f:
            json.dump(datos, f, indent=4)

    def eliminar_cliente(self, dni):
        try:
            conn = sqlite3.connect(self.db_path)
            conn.execute("DELETE FROM clientes WHERE dni = ?", (dni,))
            conn.commit()
            conn.close()
        except sqlite3.Error as e:
            raise BaseDeDatosError(f"Error eliminando cliente: {e}")