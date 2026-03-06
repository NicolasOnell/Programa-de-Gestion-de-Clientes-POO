import time
import random

class ServicioExterno:
    """
    Simula la integración con APIs externas para validación y notificaciones.
    """
    
    @staticmethod
    def validar_identidad_api(dni: str) -> bool:
        """Simula una llamada a una API gubernamental o de crédito."""
        print(f"[API] Conectando con servicio de identidad para DNI {dni}...")
        time.sleep(0.5) # Simular latencia de red
        # Simulación: DNI que termina en 0 es inválido
        es_valido = not dni.endswith("0")
        print(f"[API] Resultado validación: {'Aprobado' if es_valido else 'Rechazado'}")
        return es_valido

    @staticmethod
    def enviar_email_bienvenida(email: str, nombre: str):
        """Simula el envío de un correo transaccional (ej. SendGrid)."""
        print(f"[API EMAIL] Enviando correo de bienvenida a {nombre} <{email}>... ENVIADO OK.")