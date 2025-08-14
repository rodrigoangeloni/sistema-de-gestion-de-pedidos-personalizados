# 📚 Documentación del Proyecto: Sistema de Gestión de Pedidos 📚

## 🎯 Propósito del Proyecto

El objetivo principal de este proyecto es desarrollar un sistema integral de gestión de pedidos, evolucionando desde una aplicación de escritorio existente hacia una solución más robusta y modular. La meta es proporcionar una plataforma eficiente para la administración de usuarios, clientes, productos, pedidos, pagos y, en futuras fases, incorporar funcionalidades avanzadas como automatización, análisis y seguridad.

## 🏛️ Arquitectura del Sistema

El sistema ha evolucionado hacia una **arquitectura monolítica modular con una capa API**. Inicialmente concebido como microservicios, se adaptó a las restricciones del entorno del usuario (no uso de Docker y preferencia por SQLite).

### Componentes Clave:

*   **Aplicación de Escritorio (Existente):** Basada en Python y MVC. Se reutilizan sus modelos de datos y, en parte, la lógica.
*   **Capa API (FastAPI):** Una API RESTful construida con FastAPI que expone las funcionalidades del sistema, interactuando con los modelos de SQLAlchemy y la base de datos SQLite.
*   **Base de Datos (SQLite):** Utilizada como base de datos persistente para almacenar toda la información del sistema.
*   **Modelos SQLAlchemy:** Definición de los esquemas de la base de datos y sus relaciones utilizando el ORM de SQLAlchemy 2.0.
*   **Controladores:** Módulos Python que encapsulan la lógica de negocio para cada entidad (usuarios, clientes, productos, pedidos, pagos, análisis).
*   **Esquemas Pydantic:** Utilizados para la validación y serialización de datos de entrada y salida de la API.
*   **Frontend (MVP):** Un portal de administración básico implementado con HTML, CSS y JavaScript, servido estáticamente por FastAPI.

## 🛠️ Tecnologías Utilizadas

*   **Backend:**
    *   Python 🐍
    *   FastAPI (framework web)
    *   SQLAlchemy 2.0 (ORM para base de datos)
    *   Uvicorn (Servidor ASGI para FastAPI)
    *   Passlib (para hashing de contraseñas)
    *   Python-Jose (para JSON Web Tokens - JWT)
    *   Pydantic (para validación de datos y esquemas)
    *   SQLite (base de datos relacional)
*   **Frontend (MVP):**
    *   HTML, CSS, JavaScript (puro)
*   **Herramientas de Desarrollo:**
    *   VS Code (entorno de desarrollo)
    *   `pip` (gestor de paquetes de Python)

## ⏳ Fases de Implementación y Funcionalidades

El proyecto se ha estructurado en fases para un desarrollo incremental y modular.

### Fase 1: Definición de la Arquitectura y MVP del Núcleo de Pedidos (Completada ✅)

Esta fase se centró en establecer la base del sistema y las funcionalidades mínimas viables.

*   **1.1: Definición de Arquitectura:** Se pivoteó de microservicios a un monolito modular con FastAPI, manteniendo SQLite.
*   **1.2: Diseño de Esquema de DB:** Adaptación del esquema de la base de datos existente para ser compatible con SQLAlchemy 2.0 y los nuevos requisitos.
*   **1.3: Contratos de API:** Definición implícita a través de los esquemas Pydantic y los routers de FastAPI.
*   **1.4: Configuración del Entorno:** Configuración de FastAPI con Uvicorn, integración con SQLAlchemy y SQLite.
*   **1.5: MVP Autenticación y Usuarios:**
    *   Implementación de modelos `Usuario`.
    *   Hashing de contraseñas con `Passlib`.
    *   Generación y validación de JWT para autenticación.
    *   Endpoints de API para registro y login de usuarios.
*   **1.6: MVP Servicio de Clientes:**
    *   Implementación de modelos `Cliente`.
    *   Endpoints CRUD básicos para la gestión de clientes.
    *   Validación de datos de entrada con Pydantic.
*   **1.7: MVP Servicio de Productos:**
    *   Implementación de modelos `Producto`.
    *   Endpoints CRUD básicos para la gestión del catálogo de productos.
*   **1.8: MVP Servicio de Pedidos:**
    *   Implementación de modelos `Pedido`.
    *   Endpoints para la creación y seguimiento básico de pedidos.
*   **1.9: Portal de Administración Básico (MVP Frontend):**
    *   Interfaz web simple para interactuar con la API (HTML, CSS, JS).

### Fase 2: Implementación del Módulo Financiero y de Clientes (Completada ✅)

Esta fase se enfocó en añadir funcionalidades financieras y de gestión avanzada de clientes.

*   **2.1: Ampliación del Modelo Cliente:** El modelo `Cliente` (`src/modelos/cliente.py`) se extendió con campos como `historial_crediticio_interno`, `nivel_fidelizacion`, `segmento_cliente`, `descuento_acumulado` y `limite_credito`.
*   **2.2: Lógica de Negocio Avanzada de Clientes:** Adaptación del controlador de clientes para manejar los nuevos campos y la lógica asociada.
*   **2.3: Actualización de Endpoints de Clientes:** Los endpoints de la API de clientes (`src/api_v1/routers/cliente_router.py`) se actualizaron para soportar las nuevas propiedades.
*   **2.4: Ampliación de Modelos Pedido y Pago:**
    *   El modelo `Pedido` (`src/modelos/pedido.py`) se amplió con `fecha_vencimiento`, `monto_pagado`, `saldo_pendiente` y `estado_pago`.
    *   Los esquemas Pydantic (`src/api_v1/schemas/pedido_schemas.py` y `src/api_v1/schemas/pago_schemas.py`) se actualizaron para reflejar estos cambios y la compatibilidad con Pydantic V2 (`from_attributes = True`).
*   **2.5: Lógica de Negocio para Control de Flujo de Caja y Proyecciones:**
    *   Se modificó `src/controladores/pedido_controller.py` para inicializar y actualizar `monto_pagado`, `saldo_pendiente` y `estado_pago` al crear o modificar un pedido.
    *   Se añadió la función `actualizar_estado_pago_pedido` en `pedido_controller` para centralizar la lógica de actualización del estado de pago de un pedido.
    *   Se modificó `src/controladores/pago_controller.py` para utilizar `actualizar_estado_pago_pedido` al registrar un nuevo pago, asegurando la sincronización del estado financiero del pedido.
*   **2.6: Implementación de Sistema de Créditos y Límites por Cliente:**
    *   Se integró la validación del `limite_credito` del cliente en la función `guardar_pedido` de `src/controladores/pedido_controller.py`. Si un pedido con modalidad "crédito" excede el límite del cliente, se lanza una `ValueError`.
    *   El router de pedidos (`src/api_v1/routers/pedido_router.py`) se actualizó para capturar esta `ValueError` y devolver una `HTTPException` con un estado 400 (Bad Request) al cliente de la API.
*   **2.7: Desarrollo de Análisis de Rentabilidad por Producto y Cliente:**
    *   Se creó un nuevo controlador `src/controladores/analisis_controller.py` con funciones para calcular:
        *   `calcular_rentabilidad_producto`: Rentabilidad total para un producto, considerando un costo fijo por unidad (simplificado).
        *   `calcular_rentabilidad_cliente`: Rentabilidad total para un cliente, considerando un costo fijo por pedido (simplificado).
        *   `obtener_resumen_rentabilidad_general`: Resumen de la rentabilidad general del negocio.
    *   Se creó un nuevo router `src/api_v1/routers/analisis_router.py` para exponer estas funcionalidades a través de la API.
    *   El router de análisis se incluyó en la aplicación principal de FastAPI (`src/api.py`).

## 🗄️ Modelos de Base de Datos

Los modelos de la base de datos están definidos en el directorio `src/modelos/` y se gestionan con SQLAlchemy.

*   `Usuario`: Gestión de usuarios del sistema.
*   `Cliente`: Información de los clientes, incluyendo datos de contacto, historial crediticio, nivel de fidelización, segmento y límite de crédito.
*   `Producto`: Catálogo de productos con nombre, descripción y precio.
*   `Pedido`: Detalle de los pedidos, incluyendo productos, cantidades, precios, modalidad de pago, fechas de entrega y creación, estado, cliente asociado, fecha de vencimiento, monto pagado, saldo pendiente y estado de pago.
*   `Pago`: Registros de pagos realizados para los pedidos, con monto, fecha, método y estado.
*   `HistorialPedido`: (No implementado en detalle, pero considerado para seguimiento de estados del pedido).
*   `Inventario`: (No implementado en detalle, pero considerado para gestión de stock).
*   `Entrega`: (No implementado en detalle, pero considerado para seguimiento de entregas).
*   `FirmaDigital`: (No implementado en detalle, pero considerado para firmas de entrega).

## 🎛️ Controladores (Lógica de Negocio)

Los controladores (`src/controladores/`) encapsulan la lógica de negocio y la interacción con la base de datos.

*   `usuario_controller.py`: Lógica para autenticación y gestión de usuarios.
*   `cliente_controller.py`: Lógica para la gestión de clientes, incluyendo validaciones y el manejo de los campos extendidos.
*   `producto_controller.py`: Lógica para la gestión del catálogo de productos.
*   `pedido_controller.py`: Lógica para la creación, actualización y gestión de pedidos, incluyendo la validación del límite de crédito y la actualización del estado de pago.
*   `pago_controller.py`: Lógica para el registro de pagos y la actualización del estado del pedido asociado.
*   `analisis_controller.py`: Lógica para el cálculo de la rentabilidad por producto y cliente, y el resumen general.

## 🌐 API Endpoints

La API se expone bajo el prefijo `/api/v1` y está organizada por routers:

*   `/api/v1/auth`: Autenticación de usuarios (login, generación de tokens).
*   `/api/v1/clientes`: Gestión CRUD de clientes.
*   `/api/v1/productos`: Gestión CRUD de productos.
*   `/api/v1/pedidos`: Gestión CRUD de pedidos, incluyendo validación de límite de crédito.
*   `/api/v1/pagos`: Gestión CRUD de pagos, con actualización automática del estado de los pedidos.
*   `/api/v1/analisis`: Endpoints para el análisis de rentabilidad.
    *   `/api/v1/analisis/rentabilidad/producto/{producto_id}`
    *   `/api/v1/analisis/rentabilidad/cliente/{cliente_id}`
    *   `/api/v1/analisis/rentabilidad/general`

## 🖥️ Frontend (MVP)

Se ha desarrollado un frontend básico en `static/index.html`, `static/style.css` y `static/script.js`. Este portal permite la interacción básica con la API para la gestión de entidades y sirve como punto de partida para futuras mejoras en la interfaz de usuario.

## 🔒 Consideraciones de Seguridad

*   **Autenticación JWT:** Se utiliza JSON Web Tokens para asegurar los endpoints de la API, requiriendo que los usuarios estén autenticados para acceder a ciertas funcionalidades.
*   **Hashing de Contraseñas:** Las contraseñas de los usuarios se almacenan de forma segura utilizando bcrypt a través de la librería `passlib`.

## 🐛 Problemas Resueltos Durante el Desarrollo

Durante el proceso, se abordaron y resolvieron varios desafíos técnicos:

*   **Cambio de Arquitectura:** Adaptación de una propuesta de microservicios a un monolito modular debido a limitaciones de infraestructura.
*   **Problemas de Importación de Python:** Resolución de `ModuleNotFoundError` y `ImportError` mediante la estandarización de las rutas de importación y el uso correcto de `python -m`.
*   **Sincronización del Esquema de Base de Datos:** Gestión de `sqlite3.OperationalError: no such column` al modificar modelos, lo que requirió la eliminación y recreación de la base de datos para aplicar los cambios de esquema.
*   **Bloqueo del Archivo de Base de Datos:** Implementación de comandos para terminar procesos de Python que mantenían bloqueado el archivo `pedidos.db`.
*   **Inyección de Dependencias en FastAPI:** Corrección de la inyección de dependencias de la sesión de SQLAlchemy (`Depends(get_db)`) en los routers de FastAPI.
*   **Validación de Esquemas Pydantic:** Resolución de errores de tipado y argumentos inesperados en Pydantic V2, utilizando `Annotated` y `BeforeValidator` para validaciones personalizadas, y migrando de `orm_mode` a `from_attributes`.
*   **Manejo de Excepciones:** Implementación de un manejo adecuado de excepciones en los controladores y routers para proporcionar respuestas de error claras a los clientes de la API (ej. `HTTPException` para límites de crédito excedidos).
*   **Tipado de Modelos SQLAlchemy:** Ajustes en el tipado de los modelos con `Mapped` y `mapped_column` para compatibilidad con SQLAlchemy 2.0.

## 🚀 Próximos Pasos (Fases Pendientes)

El proyecto continuará desarrollándose en las siguientes fases:

### Fase 3: Desarrollo de Módulos de Automatización y Analytics

*   Implementación de reportes avanzados y paneles de control.
*   Automatización de tareas recurrentes (ej. recordatorios de pago).
*   Integración con herramientas de análisis de datos.

### Fase 4: Implementación de Seguridad Avanzada y Optimizaciones Operativas

*   Control de acceso basado en roles (RBAC).
*   Auditoría de acciones de usuario.
*   Optimización de consultas a la base de datos.
*   Implementación de caché para mejorar el rendimiento.

### Fase 5: Despliegue, Pruebas End-to-End y Puesta en Marcha

*   Preparación para el despliegue en un entorno de producción.
*   Ejecución de pruebas exhaustivas de integración y end-to-end.
*   Documentación de despliegue y mantenimiento.

---

Este documento proporciona una visión general completa del estado actual del proyecto, las decisiones de diseño y las funcionalidades implementadas hasta la fecha.