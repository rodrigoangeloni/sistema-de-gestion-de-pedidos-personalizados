# Sistema de Gestión de Pedidos Personalizados 🚀

## Descripción

Aplicación de escritorio robusta y eficiente para registrar, gestionar y controlar pedidos personalizados (ejemplo: prendas deportivas), clientes, pagos y entregas. Esta aplicación ha sido refactorizada para seguir un patrón arquitectónico MVC (Modelo-Vista-Controlador) claro, lo que mejora su mantenibilidad, escalabilidad y rendimiento. Genera documentos PDF detallados, permite el seguimiento completo del ciclo de pedido y está preparada para futuras expansiones.

## Características principales ✨

-   **Registro y Gestión de Pedidos:** 📝 Permite registrar pedidos con detalles completos, incluyendo producto, descripción, cantidad, precio, modalidad de pago, fecha de entrega estimada y estado.
-   **Administración de Clientes:** 👤 Gestión integral de datos de clientes (C.I., nombre, email, teléfono, dirección) con **validaciones de entrada robustas** para asegurar la calidad de los datos.
-   **Gestión de Pagos:** 💰 Soporte para pagos al contado y fraccionados. Permite registrar pagos parciales y totales, y **calcula automáticamente el saldo pendiente** para cada pedido.
-   **Generación de Documentos PDF:** 📄 Generación automática de recibos de pedido en PDF al guardar, incluyendo un número único, detalles del cliente y pedido, resumen de pagos, historial de estados y un código de barras para identificación rápida.
-   **Búsqueda y Visualización de Pedidos:** 🔍 Funcionalidad de búsqueda avanzada de pedidos por C.I. del cliente, nombre del producto o estado, con resultados mostrados en una tabla interactiva.
-   **Historial de Pedidos:** 📜 Permite visualizar un **historial detallado de cambios de estado** para cada pedido, proporcionando trazabilidad y transparencia.
-   **Notificaciones:** 🔔 Capacidad para enviar notificaciones (actualmente por email, configurable).
-   **Inventario Básico:** 📦 Módulo para la gestión básica de productos en inventario.
-   **Control de Usuarios:** 🔒 Gestión de usuarios con diferentes niveles de acceso para asegurar la seguridad.
-   **Firma Digital en Entregas:** ✍️ Soporte para el registro de firmas digitales en el proceso de entrega.
-   **Arquitectura Mejorada:** 🏗️ Implementación de un patrón MVC con **desacoplamiento de la vista y el modelo**, y **gestión centralizada y eficiente de sesiones de base de datos** utilizando SQLAlchemy.

## Requisitos previos

-   Python 3.8 o superior

## Instalación

1.  **Crea un entorno virtual** (recomendado):
    ```bash
    python -m venv venv
    ```
2.  **Activa el entorno virtual**:
    -   En Windows:
        ```bash
        venv\Scripts\activate
        ```
    -   En Linux/Mac:
        ```bash
        source venv/bin/activate
        ```
3.  **Instala las dependencias usando requirements.txt**:
    ```bash
    pip install -r requirements.txt
    ```

## Ejecución

1.  **Inicializa la base de datos**:
    ```bash
    python src/db.py
    ```
2.  **Ejecuta la aplicación**:
    ```bash
    python src/main.py
    ```

## Compilación (opcional)

Para generar un ejecutable (Windows):

```bash
pip install pyinstaller
pyinstaller --onefile src/main.py
```

El ejecutable estará en la carpeta `dist/`.

## Ejemplo de uso

-   **Registrar un nuevo cliente** en la pestaña "Registro de Cliente" con validaciones en tiempo real.
-   **Crear un pedido** en la pestaña "Pedidos", seleccionando un cliente existente y especificando los detalles del producto y pago. Se generará automáticamente un PDF del recibo.
-   **Registrar pagos parciales o totales** en la pestaña "Pagos", donde se mostrará el saldo pendiente.
-   **Buscar pedidos** por C.I. del cliente, producto o estado en la pestaña "Pedidos".
-   **Ver el historial de cambios** de cualquier pedido directamente desde la tabla de pedidos.
-   Consultar reportes y gestionar el inventario desde sus respectivas pestañas.

## Configuración y dependencias

-   Configura la ruta de la base de datos en [`src/db.py`](src/db.py:1).
-   Modifica parámetros de email en [`src/utils/notificaciones.py`](src/utils/notificaciones.py:1) para envío automático.
-   Todas las dependencias están en `requirements.txt`.

## Contribuciones 🤝

¡Las contribuciones son bienvenidas! Si deseas mejorar este proyecto, por favor:
1.  Haz un fork del repositorio.
2.  Crea una nueva rama (`git checkout -b feature/nueva-funcionalidad`).
3.  Realiza tus cambios y asegúrate de que pasen las pruebas.
4.  Envía una Pull Request.

## Licencia 📄

Este proyecto está bajo la Licencia MIT.

## Información adicional

-   Arquitectura modular y escalable.
-   Documentación ampliada de requisitos en [`DESCRIPCION.md`](DESCRIPCION.md:1).
-   Soporte para integración de pagos digitales y backup automático (ver roadmap para futuras mejoras).
