from abc import ABC, abstractmethod
from datetime import datetime
from src.validaciones import Validador

class Cliente(ABC):
    """
    Clase base abstracta que representa un cliente genérico.
    Aplica encapsulamiento y validaciones.
    """
    def __init__(self, dni: str, nombre: str, email: str, telefono: str):
        self._dni = dni
        self._nombre = nombre
        self._email = email
        self._telefono = telefono
        self._fecha_registro = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Validar al instanciar
        self.validar_datos()

    @property
    def dni(self):
        return self._dni

    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, valor):
        Validador.validar_texto_no_vacio(valor, "Nombre")
        self._nombre = valor

    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, valor):
        Validador.validar_email(valor)
        self._email = valor

    @property
    def telefono(self):
        return self._telefono

    def validar_datos(self):
        Validador.validar_texto_no_vacio(self._dni, "DNI")
        Validador.validar_texto_no_vacio(self._nombre, "Nombre")
        Validador.validar_email(self._email)
        Validador.validar_telefono(self._telefono)

    @abstractmethod
    def obtener_tipo(self) -> str:
        pass

    @abstractmethod
    def calcular_descuento(self) -> float:
        pass

    def __str__(self):
        return f"[{self.obtener_tipo()}] {self._nombre} ({self._email})"

    def __eq__(self, otro):
        if isinstance(otro, Cliente):
            return self._dni == otro.dni
        return False

    def to_dict(self):
        return {
            "dni": self._dni,
            "nombre": self._nombre,
            "email": self._email,
            "telefono": self._telefono,
            "tipo": self.obtener_tipo(),
            "fecha_registro": self._fecha_registro
        }

class ClienteRegular(Cliente):
    def obtener_tipo(self) -> str:
        return "Regular"

    def calcular_descuento(self) -> float:
        return 0.0

class ClientePremium(Cliente):
    def __init__(self, dni, nombre, email, telefono, nivel_fidelidad=1):
        super().__init__(dni, nombre, email, telefono)
        self.nivel_fidelidad = nivel_fidelidad

    def obtener_tipo(self) -> str:
        return "Premium"

    def calcular_descuento(self) -> float:
        # 5% base + 1% por nivel de fidelidad
        return 0.05 + (0.01 * self.nivel_fidelidad)

class ClienteCorporativo(Cliente):
    def __init__(self, dni, nombre, email, telefono, empresa_asociada):
        super().__init__(dni, nombre, email, telefono)
        self.empresa_asociada = empresa_asociada

    def obtener_tipo(self) -> str:
        return "Corporativo"

    def calcular_descuento(self) -> float:
        return 0.15
    
    def __str__(self):
        return super().__str__() + f" - Empresa: {self.empresa_asociada}"