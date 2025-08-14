# Utilidad para generación de PDF
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import datetime
import os
from reportlab.graphics.barcode import code128
from reportlab.graphics.shapes import Drawing
from reportlab.lib.units import mm

def generar_pdf_pedido(pedido, cliente, pagos, historial, entrega=None):
    """
    Genera un PDF completo para un pedido, incluyendo datos del cliente,
    resumen del pedido, código de barras, pagos e historial.
    """
    # Asegúrate de que el directorio 'pdfs' exista
    pdf_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'pdfs')
    os.makedirs(pdf_dir, exist_ok=True)

    filename = os.path.join(pdf_dir, f"pedido_{pedido.id}_{cliente.ci}.pdf")
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    # Título y datos generales
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, f"Recibo de Pedido N°: {pedido.id}")
    c.setFont("Helvetica", 10)
    c.drawString(50, height - 70, f"Fecha de Emisión: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    c.line(50, height - 80, width - 50, height - 80)

    # Datos del Cliente
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 100, "Datos del Cliente:")
    c.setFont("Helvetica", 10)
    c.drawString(70, height - 120, f"Nombre: {cliente.nombre} {cliente.apellido}")
    c.drawString(70, height - 135, f"C.I.: {cliente.ci}")
    c.drawString(70, height - 150, f"Email: {cliente.email}")
    c.drawString(70, height - 165, f"Teléfono: {cliente.telefono}")
    c.line(50, height - 175, width - 50, height - 175)

    # Detalles del Pedido
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 195, "Detalles del Pedido:")
    c.setFont("Helvetica", 10)
    c.drawString(70, height - 215, f"Producto: {pedido.producto}")
    c.drawString(70, height - 230, f"Descripción: {pedido.descripcion}")
    c.drawString(70, height - 245, f"Cantidad: {pedido.cantidad}")
    c.drawString(70, height - 260, f"Precio Unitario: ${pedido.precio_unitario:,.2f}")
    c.drawString(70, height - 275, f"Precio Total: ${pedido.precio_total:,.2f}")
    c.drawString(70, height - 290, f"Modalidad de Pago: {pedido.modalidad_pago}")
    c.drawString(70, height - 305, f"Fecha de Entrega Estimada: {pedido.fecha_entrega.strftime('%d/%m/%Y')}")
    c.drawString(70, height - 320, f"Estado Actual: {pedido.estado.capitalize()}")
    c.line(50, height - 330, width - 50, height - 330)

    # Resumen de Pagos
    y_pos = height - 350
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y_pos, "Resumen de Pagos:")
    c.setFont("Helvetica", 10)
    y_pos -= 20
    total_pagado = 0
    if pagos:
        for pago_item in pagos:
            c.drawString(70, y_pos, f" - {pago_item.fecha.strftime('%d/%m/%Y')}: ${pago_item.monto:,.2f} ({pago_item.metodo})")
            total_pagado += pago_item.monto
            y_pos -= 15
    else:
        c.drawString(70, y_pos, "No se han registrado pagos aún.")
        y_pos -= 15
    c.drawString(50, y_pos - 10, f"Total Pagado: ${total_pagado:,.2f}")
    c.drawString(50, y_pos - 25, f"Saldo Pendiente: ${pedido.precio_total - total_pagado:,.2f}")
    c.line(50, y_pos - 35, width - 50, y_pos - 35)
    y_pos -= 45

    # Historial de Estados
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y_pos, "Historial de Estados del Pedido:")
    c.setFont("Helvetica", 10)
    y_pos -= 20
    if historial:
        for h_item in historial:
            c.drawString(70, y_pos, f" - {h_item.fecha.strftime('%d/%m/%Y %H:%M')}: {h_item.estado.capitalize()} ({h_item.observacion})")
            y_pos -= 15
    else:
        c.drawString(70, y_pos, "No hay historial de estados registrado.")
        y_pos -= 15
    c.line(50, y_pos - 10, width - 50, y_pos - 10)
    y_pos -= 20

    # Código de Barras
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y_pos, "Código de Identificación:")
    barcode = code128.Code128(str(pedido.id), barHeight=10*mm, barWidth=0.8)
    barcode.drawOn(c, 50, y_pos - 50) # Ajustar posición
    y_pos -= 80 # Espacio para el código de barras

    # Comprobante de Entrega (si existe)
    if entrega:
        c.line(50, y_pos - 10, width - 50, y_pos - 10)
        y_pos -= 20
        c.setFont("Helvetica-Bold", 12)
        c.drawString(50, y_pos, "Comprobante de Entrega:")
        c.setFont("Helvetica", 10)
        y_pos -= 20
        c.drawString(70, y_pos, f"Fecha de Entrega: {entrega.fecha.strftime('%d/%m/%Y %H:%M')}")
        y_pos -= 15
        c.drawString(70, y_pos, f"Recibido por: {entrega.recibido_por}")
        y_pos -= 15
        # Aquí podrías añadir la firma digital si se almacena como imagen o ruta
        c.drawString(70, y_pos, f"Firma Digital: {'Registrada' if entrega.firma_digital else 'No Registrada'}")
        y_pos -= 15
        c.line(50, y_pos - 10, width - 50, y_pos - 10)

    c.save()
    return filename # Retorna la ruta del archivo generado

# Las funciones auxiliares anteriores no son necesarias con la nueva función unificada.
# def agregar_codigo_barra(canvas, pedido_id, x=100, y=620):
#     barcode = code128.Code128(str(pedido_id), barHeight=20*mm, barWidth=0.5)
#     barcode.drawOn(canvas, x, y)

# def agregar_comprobante_entrega(canvas, entrega, y=600):
#     canvas.drawString(100, y, f"Comprobante de entrega:")
#     canvas.drawString(120, y-20, f"Fecha: {entrega.fecha}")
#     canvas.drawString(120, y-40, f"Recibido por: {entrega.recibido_por}")
#     canvas.drawString(120, y-60, f"Firma digital: {entrega.firma_digital}")

# def agregar_resumen_pagos(canvas, pagos, y=540):
#     canvas.drawString(100, y, "Pagos realizados:")
#     offset = 20
#     total_pagado = 0
#     for pago in pagos:
#         canvas.drawString(120, y-offset, f"{pago.fecha}: ${pago.monto} ({pago.metodo})")
#         total_pagado += pago.monto
#         offset += 20
#     canvas.drawString(100, y-offset, f"Total pagado: ${total_pagado}")

# def agregar_historial(canvas, historial, y=480):
#     canvas.drawString(100, y, "Historial de estados:")
#     offset = 20
#     for h in historial:
#         canvas.drawString(120, y-offset, f"{h.fecha}: {h.estado} - {h.observacion}")
#         offset += 20

# MEJORAS PROPUESTAS PARA PDF:
# - Agregar código QR/barra con el número de pedido (usar reportlab.graphics.barcode o qrcode)
# - Incluir comprobante de entrega: fecha, recibido por, firma digital (imagen o hash)
# - Resumen de pagos: listar pagos realizados y saldo pendiente
# - Mostrar historial de estados del pedido
# - Ejemplo de función: def agregar_qr(canvas, pedido_id, x, y): ...
# - Ejemplo de función: def agregar_comprobante_entrega(canvas, entrega): ...
# - Ejemplo de función: def agregar_resumen_pagos(canvas, pagos): ...
# - Ejemplo de función: def agregar_historial(canvas, historial): ...
