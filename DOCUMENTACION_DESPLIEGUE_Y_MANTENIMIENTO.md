# 🚀 Documentación de Despliegue y Mantenimiento del Sistema de Gestión de Pedidos 🚀

Este documento proporciona una guía para el despliegue y el mantenimiento del Sistema de Gestión de Pedidos.

## 1. Requisitos del Sistema

### 1.1. Hardware

*   **CPU:** Mínimo 2 núcleos.
*   **RAM:** Mínimo 4 GB.
*   **Almacenamiento:** Mínimo 10 GB de espacio libre en disco.

### 1.2. Software

*   **Sistema Operativo:** Linux (preferiblemente Ubuntu/Debian), Windows, o macOS.
*   **Python:** Versión 3.9 o superior.
*   **Base de Datos:** SQLite (para entornos de desarrollo o pruebas) o PostgreSQL (para producción).
*   **Servidor Web ASGI:** Uvicorn.
*   **Servidor Proxy Inverso:** Nginx o Apache (recomendado para producción).

## 2. Despliegue

### 2.1. Preparación del Entorno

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

### 2.2. Configuración de la Base de Datos

Por defecto, el sistema utiliza SQLite (`data/pedidos.db`). Para producción, se recomienda PostgreSQL.

#### 2.2.1. PostgreSQL (Recomendado para Producción)

1.  **Instalar PostgreSQL:** Sigue las instrucciones oficiales para tu sistema operativo.
2.  **Crear una Base de Datos y un Usuario:**
    ```sql
    CREATE DATABASE pedidos_db;
    CREATE USER pedidos_user WITH PASSWORD 'tu_password_segura';
    GRANT ALL PRIVILEGES ON DATABASE pedidos_db TO pedidos_user;
    ```
3.  **Configurar la Conexión en el Código:**
    Modifica `src/db.py` para usar la cadena de conexión de PostgreSQL. Por ejemplo:
    ```python
    # src/db.py
    # ...
    # SQLALCHEMY_DATABASE_URL = "sqlite:///./data/pedidos.db"
    SQLALCHEMY_DATABASE_URL = "postgresql://pedidos_user:tu_password_segura@localhost/pedidos_db"
    # ...
    ```
4.  **Ejecutar Migraciones (si aplica) o Crear Tablas:**
    Asegúrate de que tus modelos de SQLAlchemy creen las tablas en PostgreSQL. Si usas `Base.metadata.create_all(engine)`, esto se encargará de ello.

### 2.3. Ejecución de la API

#### 2.3.1. Modo Desarrollo

Para ejecutar la API en modo desarrollo (con recarga automática):

```bash
uvicorn src.api:app --reload --host 0.0.0.0 --port 8000
```

#### 2.3.2. Modo Producción (con Gunicorn y Nginx/Apache)

Para un despliegue en producción, se recomienda usar Gunicorn como servidor ASGI y un servidor proxy inverso como Nginx o Apache.

1.  **Instalar Gunicorn:**
    ```bash
    pip install gunicorn
    ```
2.  **Ejecutar Gunicorn:**
    ```bash
    gunicorn -w 4 -k uvicorn.workers.UvicornWorker src.api:app -b 0.0.0.0:8000
    ```
    *   `-w 4`: Usa 4 workers (ajusta según la capacidad de tu CPU).
    *   `-k uvicorn.workers.UvicornWorker`: Especifica el tipo de worker para Uvicorn.
    *   `-b 0.0.0.0:8000`: Escucha en todas las interfaces en el puerto 8000.

3.  **Configurar Nginx (Ejemplo):**

    Crea un archivo de configuración para Nginx (ej. `/etc/nginx/sites-available/app-pedidos`):

    ```nginx
    server {
        listen 80;
        server_name your_domain.com; # Reemplaza con tu dominio o IP

        location / {
            proxy_pass http://127.0.0.1:8000;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }
    }
    ```
    Habilita el sitio:
    ```bash
    sudo ln -s /etc/nginx/sites-available/app-pedidos /etc/nginx/sites-enabled
    sudo nginx -t
    sudo systemctl restart nginx
    ```

## 3. Mantenimiento

### 3.1. Actualización de Dependencias

Para mantener las dependencias actualizadas:

```bash
pip install --upgrade -r requirements.txt
```

### 3.2. Copias de Seguridad de la Base de Datos

Realiza copias de seguridad regulares de tu base de datos.

#### 3.2.1. SQLite

Simplemente copia el archivo `data/pedidos.db`.

#### 3.2.2. PostgreSQL

```bash
pg_dump -U pedidos_user pedidos_db > pedidos_db_backup.sql
```

### 3.3. Monitoreo

*   **Logs:** Configura la rotación de logs para la aplicación y el servidor web.
*   **Rendimiento:** Utiliza herramientas de monitoreo para observar el uso de CPU, memoria y disco.

## 4. Resolución de Problemas Comunes

*   **Problemas de Conexión a la BD:** Verifica que la base de datos esté corriendo y que las credenciales en `src/db.py` sean correctas.
*   **Errores de Módulo:** Asegúrate de que todas las dependencias estén instaladas (`pip install -r requirements.txt`) y que el entorno virtual esté activado.
*   **API no Responde:** Verifica que Uvicorn/Gunicorn esté corriendo y que no haya errores en los logs. Asegúrate de que el puerto no esté en uso.
*   **Errores 500:** Revisa los logs de la aplicación para identificar la causa del error interno del servidor.