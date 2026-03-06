# Gestor Inteligente de Clientes (GIC)

Este proyecto es una solución de software desarrollada en Python para la gestión de clientes de la empresa ficticia "SolutionTech". La aplicación implementa los principios de la Programación Orientada a Objetos (POO) para crear un sistema modular, escalable y seguro.

## Características Principales

*   **Gestión de Clientes:** Permite crear, visualizar y eliminar clientes.
*   **Tipos de Clientes:** Maneja diferentes categorías de clientes (Regular, Premium, Corporativo) con lógica de negocio específica para cada uno (polimorfismo).
*   **Persistencia de Datos:** Almacena la información de los clientes de forma segura en una base de datos SQLite.
*   **Exportación de Datos:** Permite exportar la lista de clientes a un archivo formato JSON.
*   **Interfaz Gráfica:** Provee una interfaz de usuario de escritorio construida con Tkinter.
*   **Validaciones y Seguridad:** Incluye validaciones de datos de entrada y un manejo de errores estructurado.
*   **Integración (Simulada):** Simula la conexión con APIs externas para validación de identidad y envío de correos de bienvenida.

## Estructura del Proyecto

El proyecto está organizado de la siguiente manera:

```
.
├── data/
│   └── clientes.db         # Base de datos SQLite.
├── docs/
│   ├── diagrama_clases.puml  # Diagrama de clases en PlantUML.
│   └── teoria_poo.md       # Documento explicativo sobre POO.
├── src/
│   ├── __init__.py
│   ├── api_service.py      # Simulación de servicios API externos.
│   ├── excepciones.py      # Excepciones personalizadas.
│   ├── gui.py              # Lógica de la interfaz gráfica (Tkinter).
│   ├── modelos.py          # Clases del modelo (Cliente, ClienteRegular, etc.).
│   ├── persistencia.py     # Gestor de la base de datos.
│   └── validaciones.py     # Funciones de validación de datos.
├── main.py                 # Punto de entrada para ejecutar la aplicación.
└── README.md               # Este archivo.
```

## Cómo Ejecutar la Aplicación

1.  **Requisitos Previos:** Asegúrate de tener instalado Python 3.
2.  **Ejecución:** Abre una terminal, navega hasta el directorio raíz del proyecto y ejecuta el siguiente comando:

    ```bash
    python main.py
    ```
    Esto iniciará la interfaz gráfica del Gestor Inteligente de Clientes.