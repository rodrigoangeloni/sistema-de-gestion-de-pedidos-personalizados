# Copilot Instructions for AI Agents

## Visión General
Este proyecto es una aplicación de gestión de pedidos personalizados (prendas deportivas, etc.) con arquitectura modular basada en MVC:

## Flujos de trabajo críticos

## Convenciones y patrones
- **Configuración de base de datos**: Edita la ruta en `src/db.py`.
- **Email**: Configura parámetros SMTP en `src/utils/notificaciones.py`.
1. Registrar cliente y pedido desde la interfaz.
2. Definir pago (contado/fraccionado) y generar PDF.
3. Realizar entrega con firma digital.
4. Consultar historial y reportes.
5. Recibir notificación automática.

## Archivos clave
- `src/main.py`: Entrada principal.
- `src/db.py`: Inicialización BD.
¿Falta algún flujo, integración o convención importante? Indica detalles específicos para mejorar estas instrucciones.
- **Firma digital**: Implementada en `modelos/firma_digital.py` y utilizada en el flujo de entrega.
