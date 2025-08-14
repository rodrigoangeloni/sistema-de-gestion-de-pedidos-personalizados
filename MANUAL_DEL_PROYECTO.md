# 📘 Manual del Proyecto: Sistema de Gestión de Pedidos 📘

¡Bienvenido al manual del Sistema de Gestión de Pedidos! Este documento está diseñado para guiarte a través de la arquitectura, tecnologías, lógica y componentes del proyecto, con un enfoque educativo para que puedas comprender cada parte del sistema.

## 1. Introducción y Visión General

### 1.1. Propósito del Proyecto

El objetivo principal de este proyecto es construir un sistema de gestión de pedidos robusto y modular que pueda evolucionar con el tiempo. Partiendo de una aplicación de escritorio existente, hemos desarrollado una capa de API RESTful que expone las funcionalidades del sistema, permitiendo la interacción con clientes, productos, pedidos y más.

### 1.2. Arquitectura del Sistema: Un Enfoque Híbrido

El sistema de gestión de pedidos adopta una arquitectura **monolítica modular con una capa API**, lo que le permite funcionar de manera dual: como una **aplicación de escritorio** y como un **servicio web (API RESTful)**. Esto significa que el código está unificado en un solo proyecto, pero sus componentes están organizados modularmente para gestionar funcionalidades específicas (clientes, productos, pedidos, etc.). Este diseño busca equilibrar la simplicidad de un monolito con la flexibilidad y escalabilidad de una API.

Los componentes clave son:

*   **Aplicación de Escritorio (`.exe`):** Inicialmente, el sistema fue concebido como una aplicación de escritorio construida con Python y un patrón Model-View-Controller (MVC). Esta aplicación, que se puede ejecutar directamente (por ejemplo, a través de un archivo `.exe` generado con PyInstaller), ofrece una interfaz gráfica de usuario local para la interacción con el sistema.
*   **Capa API (FastAPI):** Esta es la columna vertebral del sistema. Es una API RESTful desarrollada con FastAPI que expone la lógica de negocio central y gestiona la interacción con la base de datos. La API actúa como el "cerebro" que procesa todas las solicitudes, independientemente de dónde provengan.
*   **Frontend Web (MVP):** Una interfaz de usuario web simple construida con HTML, CSS y JavaScript. Este frontend consume la API de FastAPI para interactuar con el sistema a través de un navegador web. Es importante destacar que este frontend es **opcional**; la funcionalidad principal reside en la API.
*   **Base de Datos (SQLite):** Una base de datos relacional ligera y eficiente, utilizada para almacenar toda la información del sistema (usuarios, clientes, productos, pedidos, etc.). Para entornos de desarrollo y pruebas, SQLite es ideal. Para producción, se recomienda una base de datos más robusta como PostgreSQL.
*   **Modelos SQLAlchemy:** Representan las tablas de la base de datos como objetos de Python, lo que facilita la interacción con la base de datos de manera orientada a objetos.
*   **Controladores:** Módulos que encapsulan la lógica de negocio específica para cada entidad del sistema (ej., `cliente_controller.py` maneja la lógica relacionada con clientes).
*   **Esquemas Pydantic:** Clases utilizadas para definir la estructura y validar los datos que se envían a la API (entrada) y los que la API devuelve (salida), asegurando la integridad y coherencia de los datos.

En resumen, puedes interactuar con el sistema de dos maneras principales:
1.  **Ejecutando la aplicación de escritorio (`.exe`):** Esto te dará una interfaz gráfica local.
2.  **Iniciando la API y accediendo al frontend web:** Esto te permitirá interactuar con el sistema a través de un navegador web.

Ambas interfaces se comunican con la misma lógica de negocio central expuesta por la API de FastAPI.

## 2. Tecnologías Utilizadas

### 2.1. Backend

*   **Python:** El lenguaje de programación principal del proyecto, conocido por su simplicidad y versatilidad.
*   **FastAPI:** Un framework web moderno y de alto rendimiento para construir APIs con Python.
*   **SQLAlchemy:** Una librería ORM (Object-Relational Mapping) que nos permite interactuar con la base de datos utilizando objetos de Python en lugar de SQL.
*   **Uvicorn:** Un servidor ASGI (Asynchronous Server Gateway Interface) que ejecuta nuestra API de FastAPI.
*   **Passlib:** Una librería para el hashing de contraseñas, esencial para la seguridad de los usuarios.
*   **Python-Jose:** Una librería para la creación y validación de JSON Web Tokens (JWT), utilizados para la autenticación en la API.
*   **Pydantic:** Una librería para la validación de datos y la creación de esquemas, que nos ayuda a garantizar que los datos que manejamos son correctos.
*   **SQLite:** Una base de datos relacional ligera y sin servidor, perfecta para el desarrollo y prototipado.

### 2.2. Frontend (MVP)

*   **HTML, CSS, JavaScript:** Las tecnologías estándar para la creación de interfaces web.

## 3. Estructura del Proyecto

El proyecto está organizado de la siguiente manera:

*   `src/`: Contiene todo el código fuente del proyecto.
    *   `api_v1/`: La versión 1 de nuestra API.
        *   `routers/`: Los routers de FastAPI, que definen los endpoints de la API.
        *   `schemas/`: Los esquemas de Pydantic, que definen la estructura de los datos.
    *   `controladores/`: Los controladores, que contienen la lógica de negocio.
    *   `modelos/`: Los modelos de SQLAlchemy, que definen la estructura de la base de datos.
    *   `vistas/`: (No implementado en detalle) Las vistas de la aplicación de escritorio.
    *   `db.py`: La configuración de la base de datos.
    *   `main.py`: El punto de entrada de la aplicación de escritorio.
    *   `security.py`: La lógica de seguridad, incluyendo el hashing de contraseñas y la gestión de JWT.
*   `data/`: Contiene el archivo de la base de datos SQLite.
*   `static/`: Contiene los archivos estáticos del frontend (HTML, CSS, JS).
*   `DOCUMENTACION_PROYECTO.md`: La documentación general del proyecto.
*   `MANUAL_DEL_PROYECTO.md`: Este manual.
*   `requirements.txt`: La lista de dependencias de Python del proyecto.

## 4. Implementaciones Detalladas

### 4.1. Fase 1: MVP y Núcleo del Sistema

En esta fase, sentamos las bases del sistema y creamos las funcionalidades mínimas viables.

*   **Configuración del Entorno:** Se configuró FastAPI para que funcionara con Uvicorn, se estableció la conexión a la base de datos SQLite utilizando SQLAlchemy y se organizó el proyecto en módulos.
*   **Autenticación y Usuarios:** Se implementó un sistema de autenticación basado en JWT, que permite a los usuarios registrarse y obtener un token de acceso para interactuar con la API.
*   **CRUD de Clientes, Productos y Pedidos:** Se crearon los endpoints de la API para crear, leer, actualizar y eliminar clientes, productos y pedidos.

### 4.2. Fase 2: Módulo Financiero y de Clientes

En esta fase, añadimos funcionalidades financieras y de gestión avanzada de clientes.

*   **Ampliación de Modelos:** Se ampliaron los modelos `Cliente` y `Pedido` para incluir campos como `limite_credito`, `saldo_pendiente`, etc.
*   **Lógica de Negocio Avanzada:** Se implementó la lógica para manejar el límite de crédito de los clientes, el control del flujo de caja y las proyecciones.
*   **Análisis de Rentabilidad:** Se crearon endpoints para analizar la rentabilidad por producto y cliente.

### 4.3. Fase 3: Automatización y Analytics

En esta fase, añadimos funcionalidades de automatización y análisis de datos.

*   **Reportes Avanzados:** Se crearon endpoints para generar reportes de ventas, pedidos por estado, pagos pendientes, etc.
*   **Automatización de Tareas:** Se implementó una función para enviar recordatorios de pago a los clientes con saldo pendiente.
*   **Exportación de Datos:** Se añadió un endpoint para exportar los datos de pedidos a un archivo CSV.

### 4.4. Fase 4: Seguridad Avanzada y Optimizaciones

En esta fase, mejoramos la seguridad y el rendimiento del sistema.

*   **Control de Acceso Basado en Roles (RBAC):** Se implementó un sistema de roles y permisos para restringir el acceso a ciertas funcionalidades de la API.
*   **Auditoría de Acciones de Usuario:** Se creó un sistema para registrar eventos importantes, como los intentos de login.
*   **Optimización de Consultas:** Se optimizaron las consultas a la base de datos para mejorar el rendimiento.
*   **Caché en Memoria:** Se implementó un sistema de caché para reducir la carga en la base de datos.

## 5. Cómo Empezar a Usar el Sistema

Para una persona nueva, seguir estos pasos es crucial para empezar a usar el sistema:

### 5.1. Requisitos Previos

Asegúrate de tener instalado:
*   **Python 3.9+**: Descargable desde [python.org](https://www.python.org/).
*   **Git**: Para clonar el repositorio.

### 5.2. Configuración Inicial y Ejecución

1.  **Clonar el Repositorio:**
    ```bash
    git clone https://github.com/tu-usuario/app-pedidos.git
    cd app-pedidos
    ```
2.  **Crear y Activar un Entorno Virtual:**
    ```bash
    python -m venv .venv
    # En Windows
    .venv\Scripts\activate
    # En Linux/macOS
    source .venv/bin/activate
    ```
3.  **Instalar Dependencias:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Iniciar la API (Servidor Backend):**
    ```bash
    uvicorn src.api:app --reload --host 0.0.0.0 --port 8000
    ```
    Esto iniciará el servidor FastAPI. Verás mensajes en la consola indicando que el servidor está funcionando.

### 5.3. Acceso al Frontend (Interfaz Web)

Una vez que la API esté corriendo, puedes acceder a la interfaz web abriendo tu navegador y navegando a:
*   [http://localhost:8000](http://localhost:8000)

### 5.4. Primeros Pasos en la Aplicación

1.  **Registro de Usuario:** Si es tu primera vez, necesitarás registrarte. Busca la opción de "Registrarse" o "Crear Cuenta" en la interfaz web. Puedes usar las siguientes credenciales de prueba para iniciar rápidamente:
    *   **Email:** `test@example.com`
    *   **Contraseña:** `testpassword`
    Utiliza estas credenciales o crea las tuyas propias para registrarte.
2.  **Inicio de Sesión:** Una vez registrado, inicia sesión con tu email y contraseña.
3.  **Explorar Funcionalidades:**
    *   **Gestión de Clientes:** Añade nuevos clientes, edita información existente, y consulta su historial.
    *   **Gestión de Productos:** Crea nuevos productos con sus detalles (nombre, precio, descripción).
    *   **Gestión de Pedidos:** Crea pedidos, añade productos a ellos, y gestiona su estado (pendiente, completado, cancelado).
    *   **Reportes:** Explora los reportes de ventas, pagos pendientes, y análisis de rentabilidad para obtener una visión del negocio.

### 5.5. Acceso a la Documentación de la API

Para desarrolladores o aquellos interesados en interactuar directamente con la API, FastAPI genera automáticamente interfaces interactivas de documentación.

*   **Swagger UI:** Puedes intentar acceder a ella en [http://localhost:8000/docs](http://localhost:8000/docs). Si la página no carga correctamente o aparece en blanco, puede deberse a problemas de caché del navegador. Intenta limpiar la caché de tu navegador o usar la documentación de ReDoc.
*   **ReDoc:** Una alternativa robusta y a menudo más rápida para visualizar la documentación de la API está disponible en [http://localhost:8000/redoc](http://localhost:8000/redoc).

Ambas interfaces te permitirán ver todos los endpoints disponibles, sus parámetros, y probar las solicitudes directamente desde el navegador.