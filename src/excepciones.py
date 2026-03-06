class GICError(Exception):
    """Clase base para excepciones del Gestor Inteligente de Clientes."""
    pass

class ValidacionError(GICError):
    """Se lanza cuando falla una validación de datos (email, rut, etc)."""
    pass

class BaseDeDatosError(GICError):
    """Se lanza cuando hay problemas con la persistencia de datos."""
    pass

class ClienteNoEncontradoError(GICError):
    """Se lanza cuando se intenta acceder a un cliente inexistente."""
    pass