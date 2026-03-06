# Paradigma de Orientación a Objetos (POO)

## Importancia en Sistemas Escalables
La Programación Orientada a Objetos (POO) es un paradigma fundamental para el desarrollo de software moderno, especialmente en sistemas que se espera que crezcan (escalabilidad) como el "Gestor Inteligente de Clientes".

Sus beneficios principales incluyen:
1.  **Modularidad:** Permite dividir el problema en partes más pequeñas (clases/objetos), facilitando el mantenimiento.
2.  **Reutilización:** A través de la herencia, podemos usar código existente para crear nuevas funcionalidades sin reescribir lógica.
3.  **Seguridad:** El encapsulamiento protege los datos sensibles del cliente, impidiendo modificaciones no autorizadas desde fuera de la clase.
4.  **Flexibilidad:** El polimorfismo permite que el sistema trate a diferentes tipos de clientes (Regular, Premium, Corporativo) de manera uniforme, pero que cada uno se comporte según su naturaleza específica.

## Conceptos Clave Aplicados

### Encapsulamiento
Ocultamos el estado interno del objeto. En Python, usamos atributos "privados" (convención `_atributo`) y los exponemos mediante `@property` (getters y setters) para validar los datos antes de asignarlos.

### Herencia
Creamos una clase base `Cliente` y clases hijas `ClientePremium` o `ClienteCorporativo` que heredan sus características pero añaden o modifican comportamientos.

### Polimorfismo
Capacidad de diferentes clases de responder al mismo mensaje (método) de formas distintas. Por ejemplo, el método `calcular_descuento()` puede comportarse diferente si el cliente es Premium o Regular.

### Abstracción
Modelamos solo los atributos relevantes para el negocio (Nombre, Email, RUT), ignorando detalles innecesarios de la realidad.