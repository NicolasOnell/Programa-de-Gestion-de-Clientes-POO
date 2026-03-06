import re
from src.excepciones import ValidacionError

class Validador:
    @staticmethod
    def validar_email(email: str) -> bool:
        patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(patron, email):
            raise ValidacionError(f"El email '{email}' no tiene un formato válido.")
        return True

    @staticmethod
    def validar_telefono(telefono: str) -> bool:
        # Permite formatos simples de 9 a 15 dígitos
        patron = r'^\+?\d{9,15}$'
        if not re.match(patron, telefono):
            raise ValidacionError(f"El teléfono '{telefono}' no es válido.")
        return True

    @staticmethod
    def validar_texto_no_vacio(texto: str, campo: str) -> bool:
        if not texto or len(texto.strip()) == 0:
            raise ValidacionError(f"El campo '{campo}' no puede estar vacío.")
        return True