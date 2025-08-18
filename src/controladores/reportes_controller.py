from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func, case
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
    Genera un reporte de ventas totales y número de pedidos dentro de un período específico,
    optimizando la consulta para que se realice en la base de datos.
    """
    query_result = db.query(
        func.sum(Pedido.precio_total).label("total_ventas"),
        func.count(Pedido.id).label("numero_pedidos")
    ).filter(
        Pedido.fecha_creacion >= fecha_inicio,
        Pedido.fecha_creacion <= fecha_fin
    ).first()

    if query_result:
        total_ventas = query_result.total_ventas or 0
        numero_pedidos = query_result.numero_pedidos or 0
    else:
        total_ventas = 0
        numero_pedidos = 0

    return [{
        "fecha_inicio": fecha_inicio.isoformat(),
        "fecha_fin": fecha_fin.isoformat(),
        "total_ventas": total_ventas,
        "numero_pedidos": numero_pedidos
    }]

def generar_reporte_pedidos_por_estado(db: Session) -> Dict[str, int]:
    """
    Genera un reporte del número de pedidos por cada estado, utilizando una consulta de agregación.
    """
    query_result = db.query(
        Pedido.estado,
        func.count(Pedido.id)
    ).group_by(Pedido.estado).all()

    return {estado: count for estado, count in query_result}

def generar_reporte_pagos_pendientes(db: Session) -> List[Dict[str, Any]]:
    """
    Genera un reporte de pedidos con pagos pendientes, utilizando joinedload para evitar consultas N+1.
    """
    pedidos_pendientes = db.query(Pedido).options(
        joinedload(Pedido.cliente)
    ).filter(Pedido.estado_pago != 'pagado').all()
    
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
    Genera un reporte de los productos más vendidos por cantidad, utilizando una consulta de agregación.
    """
    query_result = db.query(
        Pedido.producto,
        func.sum(Pedido.cantidad).label("cantidad_vendida")
    ).group_by(Pedido.producto).order_by(func.sum(Pedido.cantidad).desc()).limit(limit).all()

    return [{"producto": producto, "cantidad_vendida": cantidad} for producto, cantidad in query_result]

def generar_reporte_clientes_morosos(db: Session) -> List[Dict[str, Any]]:
    """
    Genera un reporte de clientes con pedidos vencidos y saldo pendiente, optimizado en una sola consulta.
    """
    now = datetime.now()
    
    subquery = db.query(
        Pedido.cliente_id,
        func.sum(Pedido.saldo_pendiente).label("total_saldo_pendiente_vencido"),
        func.count(Pedido.id).label("numero_pedidos_morosos")
    ).filter(
        Pedido.estado_pago != 'pagado',
        Pedido.fecha_vencimiento != None,
        Pedido.fecha_vencimiento < now
    ).group_by(Pedido.cliente_id).subquery()

    clientes_morosos = db.query(
        Cliente.id,
        Cliente.nombre,
        Cliente.email,
        subquery.c.total_saldo_pendiente_vencido,
        subquery.c.numero_pedidos_morosos
    ).join(subquery, Cliente.id == subquery.c.cliente_id).all()

    reporte = []
    for cliente in clientes_morosos:
        reporte.append({
            "cliente_id": cliente.id,
            "nombre_cliente": cliente.nombre,
            "email_cliente": cliente.email,
            "total_saldo_pendiente_vencido": cliente.total_saldo_pendiente_vencido,
            "numero_pedidos_morosos": cliente.numero_pedidos_morosos
        })
    return reporte

def enviar_recordatorios_pago(db: Session):
    """
    Identifica pedidos con saldo pendiente y fecha de vencimiento próxima o pasada
    y simula el envío de recordatorios, usando joinedload.
    """
    now = datetime.now()
    pedidos_con_recordatorio = db.query(Pedido).options(
        joinedload(Pedido.cliente)
    ).filter(
        Pedido.estado_pago.in_(['pendiente', 'parcial']),
        Pedido.fecha_vencimiento != None,
        Pedido.fecha_vencimiento <= now + timedelta(days=7)
    ).all()

    if not pedidos_con_recordatorio:
        return {"mensaje": "No hay pedidos que requieran recordatorio de pago."}

    recordatorios_enviados = []
    for pedido in pedidos_con_recordatorio:
        cliente_email = pedido.cliente.email if pedido.cliente and pedido.cliente.email else "N/A"
        fecha_vencimiento_str = pedido.fecha_vencimiento.strftime('%Y-%m-%d') if pedido.fecha_vencimiento else "N/A"
        mensaje = (f"RECORDATORIO DE PAGO: Pedido ID {pedido.id}, Cliente: {pedido.cliente.nombre if pedido.cliente else 'N/A'} ({cliente_email}). "
                   f"Saldo Pendiente: {pedido.saldo_pendiente:.2f}. Fecha de Vencimiento: {fecha_vencimiento_str}.")
        print(mensaje)
        recordatorios_enviados.append({
            "pedido_id": pedido.id,
            "cliente_id": pedido.cliente_id,
            "mensaje": mensaje
        })
    
    return {"mensaje": f"Se simularon {len(recordatorios_enviados)} recordatorios de pago.", "recordatorios": recordatorios_enviados}

def generar_reporte_pedidos_csv(db: Session) -> Any:
    """
    Genera un reporte de todos los pedidos en formato CSV, usando joinedload.
    """
    pedidos = db.query(Pedido).options(joinedload(Pedido.cliente)).all()
    
    output = io.StringIO()
    writer = csv.writer(output)
    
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