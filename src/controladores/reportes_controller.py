from sqlalchemy.orm import Session
from ..modelos.pedido import Pedido
from ..modelos.cliente import Cliente
from ..modelos.producto import Producto
from ..modelos.pago import Pago
from typing import List, Dict, Any
from datetime import datetime, timedelta
import io
import csv

def generar_reporte_ventas_por_periodo(db: Session, fecha_inicio: datetime, fecha_fin: datetime) -> List[Dict[str, Any]]:
    """
    Genera un reporte de ventas totales y número de pedidos dentro de un período específico.
    """
    pedidos = db.query(Pedido).filter(Pedido.fecha_creacion >= fecha_inicio, Pedido.fecha_creacion <= fecha_fin).all()
    
    total_ventas = sum(pedido.precio_total for pedido in pedidos)
    numero_pedidos = len(pedidos)
    
    return [{
        "fecha_inicio": fecha_inicio.isoformat(),
        "fecha_fin": fecha_fin.isoformat(),
        "total_ventas": total_ventas,
        "numero_pedidos": numero_pedidos
    }]

def generar_reporte_pedidos_por_estado(db: Session) -> Dict[str, int]:
    """
    Genera un reporte del número de pedidos por cada estado (pendiente, completado, cancelado, etc.).
    """
    estados = {}
    pedidos = db.query(Pedido).all()
    for pedido in pedidos:
        estado = pedido.estado
        estados[estado] = estados.get(estado, 0) + 1
    return estados

def generar_reporte_pagos_pendientes(db: Session) -> List[Dict[str, Any]]:
    """
    Genera un reporte de pedidos con pagos pendientes.
    """
    pedidos_pendientes = db.query(Pedido).filter(Pedido.estado_pago != 'pagado').all()
    
    reporte = []
    for pedido in pedidos_pendientes:
        reporte.append({
            "pedido_id": pedido.id,
            "cliente_nombre": pedido.cliente.nombre if pedido.cliente else "N/A",
            "precio_total": pedido.precio_total,
            "monto_pagado": pedido.monto_pagado,
            "saldo_pendiente": pedido.saldo_pendiente,
            "estado_pago": pedido.estado_pago,
            "fecha_creacion": pedido.fecha_creacion.isoformat(),
            "fecha_vencimiento": pedido.fecha_vencimiento.isoformat() if pedido.fecha_vencimiento else "N/A"
        })
    return reporte

def generar_reporte_productos_mas_vendidos(db: Session, limit: int = 10) -> List[Dict[str, Any]]:
    """
    Genera un reporte de los productos más vendidos por cantidad.
    """
    productos_vendidos = {}
    pedidos = db.query(Pedido).all()
    for pedido in pedidos:
        productos_vendidos[pedido.producto] = productos_vendidos.get(pedido.producto, 0) + pedido.cantidad
    
    reporte_ordenado = sorted(productos_vendidos.items(), key=lambda item: item[1], reverse=True)
    
    return [{"producto": producto, "cantidad_vendida": cantidad} for producto, cantidad in reporte_ordenado[:limit]]

def generar_reporte_clientes_morosos(db: Session) -> List[Dict[str, Any]]:
    """
    Genera un reporte de clientes con pedidos vencidos y saldo pendiente.
    """
    now = datetime.now()
    clientes_morosos = db.query(Cliente).join(Pedido).filter(
        Pedido.estado_pago != 'pagado',
        Pedido.fecha_vencimiento != None,
        Pedido.fecha_vencimiento < now
    ).distinct(Cliente.id).all() # Usar distinct para evitar duplicados de clientes

    reporte = []
    for cliente in clientes_morosos:
        pedidos_morosos_cliente = db.query(Pedido).filter(
            Pedido.cliente_id == cliente.id,
            Pedido.estado_pago != 'pagado',
            Pedido.fecha_vencimiento != None,
            Pedido.fecha_vencimiento < now
        ).all()
        
        saldo_pendiente_cliente = sum(p.saldo_pendiente for p in pedidos_morosos_cliente)
        
        reporte.append({
            "cliente_id": cliente.id,
            "nombre_cliente": cliente.nombre,
            "email_cliente": cliente.email,
            "total_saldo_pendiente_vencido": saldo_pendiente_cliente,
            "numero_pedidos_morosos": len(pedidos_morosos_cliente)
        })
    return reporte

def enviar_recordatorios_pago(db: Session):
    """
    Identifica pedidos con saldo pendiente y fecha de vencimiento próxima o pasada
    y simula el envío de recordatorios.
    """
    now = datetime.now()
    pedidos_con_recordatorio = db.query(Pedido).filter(
        Pedido.estado_pago.in_(['pendiente', 'parcial']),
        Pedido.fecha_vencimiento != None, # Asegurarse de que fecha_vencimiento no es None
        Pedido.fecha_vencimiento <= now + timedelta(days=7) # Vencidos o por vencer en 7 días
    ).all()

    if not pedidos_con_recordatorio:
        print("No hay pedidos que requieran recordatorio de pago en este momento.")
        return {"mensaje": "No hay pedidos que requieran recordatorio de pago."}

    recordatorios_enviados = []
    for pedido in pedidos_con_recordatorio:
        cliente_email = pedido.cliente.email if pedido.cliente and pedido.cliente.email else "N/A"
        # Comprobar si fecha_vencimiento no es None antes de formatear
        fecha_vencimiento_str = pedido.fecha_vencimiento.strftime('%Y-%m-%d') if pedido.fecha_vencimiento else "N/A"
        mensaje = (f"RECORDATORIO DE PAGO: Pedido ID {pedido.id}, Cliente: {pedido.cliente.nombre if pedido.cliente else 'N/A'} ({cliente_email}). "
                   f"Saldo Pendiente: {pedido.saldo_pendiente:.2f}. Fecha de Vencimiento: {fecha_vencimiento_str}.")
        print(mensaje) # Simula el envío de correo electrónico o notificación
        recordatorios_enviados.append({
            "pedido_id": pedido.id,
            "cliente_id": pedido.cliente_id,
            "mensaje": mensaje
        })
    
    return {"mensaje": f"Se simularon {len(recordatorios_enviados)} recordatorios de pago.", "recordatorios": recordatorios_enviados}

def generar_reporte_pedidos_csv(db: Session) -> Any:
    """
    Genera un reporte de todos los pedidos en formato CSV.
    """
    pedidos = db.query(Pedido).all()
    
    output = io.StringIO()
    writer = csv.writer(output)
    
    # Encabezados CSV
    headers = [
        "ID Pedido", "Producto", "Descripcion", "Cantidad", "Precio Unitario", 
        "Precio Total", "Modalidad Pago", "Fecha Entrega", "Estado Pedido", 
        "ID Cliente", "Fecha Creacion", "Fecha Vencimiento", "Monto Pagado", 
        "Saldo Pendiente", "Estado Pago", "Nombre Cliente", "Email Cliente"
    ]
    writer.writerow(headers)
    
    for pedido in pedidos:
        cliente_nombre = pedido.cliente.nombre if pedido.cliente else "N/A"
        cliente_email = pedido.cliente.email if pedido.cliente else "N/A"
        fecha_entrega_str = pedido.fecha_entrega.isoformat() if pedido.fecha_entrega else ""
        fecha_vencimiento_str = pedido.fecha_vencimiento.isoformat() if pedido.fecha_vencimiento else ""

        row = [
            pedido.id, pedido.producto, pedido.descripcion, pedido.cantidad, 
            pedido.precio_unitario, pedido.precio_total, pedido.modalidad_pago, 
            fecha_entrega_str, pedido.estado, pedido.cliente_id, 
            pedido.fecha_creacion.isoformat(), fecha_vencimiento_str, 
            pedido.monto_pagado, pedido.saldo_pendiente, pedido.estado_pago,
            cliente_nombre, cliente_email
        ]
        writer.writerow(row)
        
    output.seek(0)
    return output.getvalue()