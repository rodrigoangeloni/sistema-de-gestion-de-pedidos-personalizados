# Sistema de Gestión de Pedidos Personalizados 🚀

## 1. Descripción

Este proyecto es un sistema de gestión de pedidos robusto y modular que funciona de manera dual: como una **aplicación de escritorio** tradicional y como un **servicio web a través de una API RESTful**. La arquitectura es un **monolito modular**, lo que permite tener una base de código unificada y organizada en componentes funcionales (clientes, productos, pedidos) que se exponen a través de una API moderna construida con FastAPI.

El sistema permite registrar, gestionar y controlar pedidos personalizados, clientes, pagos, entregas, y mucho más, generando documentos PDF detallados y asegurando la trazabilidad completa del ciclo de vida de un pedido.

## 2. Arquitectura del Sistema: Un Enfoque Híbrido 🏗️

-   **Capa API (FastAPI):** Es el núcleo del sistema. Una API RESTful que expone toda la lógica de negocio y gestiona la interacción con la base de datos. Actúa como el "cerebro" que procesa todas las solicitudes.
-   **Base de Datos (SQLAlchemy + Alembic):** Se utiliza una base de datos relacional con SQLAlchemy como ORM. Las migraciones de la base de datos se gestionan con **Alembic**, permitiendo un control de versiones del esquema de la base de datos. Se recomienda PostgreSQL para producción.
-   **Modelos y Controladores:** La lógica está organizada en modelos de SQLAlchemy (definen las tablas de la BD) y controladores (encapsulan la lógica de negocio).
-   **Seguridad:** La autenticación se basa en **JWT (JSON Web Tokens)** y las contraseñas se almacenan de forma segura utilizando hashing con **Passlib**. Las claves secretas se gestionan a través de variables de entorno.
-   **Interfaz de Usuario:** El sistema puede ser consumido tanto por la aplicación de escritorio original como por cualquier cliente web/móvil que se conecte a la API.

## 3. Características Principales ✨

-   **Gestión Completa de Pedidos:** 📝 Registro detallado de pedidos, productos, clientes y pagos.
-   **Administración de Clientes:** 👤 Gestión integral de la información de clientes con validaciones robustas.
-   **Control de Pagos:** 💰 Soporte para pagos al contado y fraccionados, con cálculo automático de saldos.
-   **Generación de Documentos PDF:** 📄 Creación automática de recibos de pedido en formato PDF.
-   **Búsqueda y Trazabilidad:** 🔍 Búsqueda avanzada y visualización del historial de cambios de estado para cada pedido.
-   **Seguridad y Roles:** 🔒 Gestión de usuarios y control de acceso (la implementación de roles es una mejora futura).
-   **Firma Digital en Entregas:** ✍️ Soporte para capturar firmas digitales en el proceso de entrega.

## 4. Tecnologías Utilizadas 🛠️

-   **Backend:** Python, FastAPI, SQLAlchemy, Alembic, Uvicorn.
-   **Seguridad:** Passlib (para hashing), Python-Jose (para JWT), python-dotenv (para variables de entorno).
-   **CLI:** Typer para la creación de la interfaz de línea de comandos en `run.py`.
-   **Base de Datos:** SQLite (desarrollo), compatible con PostgreSQL (producción).

## 5. Instalación y Configuración ⚙️

1.  **Clona el repositorio**
    ```bash
    git clone https://github.com/tu-usuario/app-pedidos.git
    cd app-pedidos
    ```
2.  **Crea y activa un entorno virtual** (recomendado):
    ```bash
    python -m venv venv
    # En Windows: venv\Scripts\activate
    # En Linux/Mac: source venv/bin/activate
    ```
3.  **Instala las dependencias**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Configura las variables de entorno**:
    -   Crea un archivo llamado `.env` en la raíz del proyecto.
    -   Copia el contenido de `.env.example` (si existe) o añade las siguientes claves:
        ```
        SECRET_KEY="una-clave-secreta-muy-segura-y-aleatoria"
        DATABASE_URL="sqlite:///./data/pedidos.db"
        ```
    > ⚠️ **Importante:** El archivo `.env` no debe ser subido al repositorio de Git. Asegúrate de que `.gitignore` lo contenga.

## 6. Ejecución y Uso 🚀

Este proyecto utiliza un script centralizado `run.py` para todas las operaciones principales.

1.  **Aplica las migraciones de la base de datos**:
    Este comando creará la base de datos y las tablas según los modelos definidos.
    ```bash
    python run.py db-upgrade
    ```
    > **Nota:** Si realizas cambios en los modelos (`src/modelos/*.py`), debes generar una nueva migración con `python run.py db-migrate "descripcion del cambio"`.

2.  **Inicia la API**:
    ```bash
    python run.py run-api
    ```
    El servidor se ejecutará en `http://127.0.0.1:8000` y se recargará automáticamente con los cambios.

3.  **Accede a la documentación de la API**:
    Una vez que la API esté en funcionamiento, puedes explorar y probar los endpoints desde tu navegador:
    -   **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
    -   **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## 7. Contribuciones 🤝

¡Las contribuciones son bienvenidas! Si deseas mejorar este proyecto, por favor:
1.  Haz un fork del repositorio.
2.  Crea una nueva rama (`git checkout -b feature/nueva-funcionalidad`).
3.  Realiza tus cambios y asegúrate de que todo funcione correctamente.
4.  Envía una Pull Request.

## 8. Licencia 📄

Este proyecto está bajo la Licencia MIT.
