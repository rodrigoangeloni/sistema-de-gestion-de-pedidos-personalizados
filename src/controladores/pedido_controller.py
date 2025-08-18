from sqlalchemy.orm import Session
from sqlalchemy.orm import joinedload
from ..modelos.pedido import Pedido
from ..modelos.cliente import Cliente # Importar el modelo Cliente
from ..api_v1.schemas.pedido_schemas import PedidoCreate
from typing import Optional

def obtener_pedidos(db: Session, cliente_ci: Optional[str] = None, producto: Optional[str] = None, estado: Optional[str] = None, skip: int = 0, limit: int = 100):
    """
    Obtiene todos los pedidos de la base de datos, con paginación y filtros opcionales.
    """
    query = db.query(Pedido).join(Cliente).options(joinedload(Pedido.cliente))
    if cliente_ci:
        query = query.join(Cliente).filter(Cliente.ci == cliente_ci)
    if producto:
        query = query.filter(Pedido.producto.ilike(f"%{producto}%"))
    if estado:
        query = query.filter(Pedido.estado == estado)
    return query.offset(skip).limit(limit).all()

def guardar_pedido(db: Session, pedido: PedidoCreate):
    """
    Guarda un nuevo pedido en la base de datos o actualiza uno existente.
    """
    # Obtener el cliente para verificar el límite de crédito
    cliente = db.query(Cliente).filter(Cliente.id == pedido.cliente_id).first()
    if not cliente:
        # En un entorno real, esto debería ser manejado por un HTTPException en el router
        raise ValueError("Cliente no encontrado") 

    # Verificar límite de crédito si la modalidad de pago es "crédito"
    if pedido.modalidad_pago.lower() == "crédito":
        if pedido.precio_total > cliente.limite_credito:
            # En un entorno real, esto debería ser manejado por un HTTPException en el router
            raise ValueError(f"El pedido excede el límite de crédito del cliente. Límite: {cliente.limite_credito}, Pedido: {pedido.precio_total}")

    # Crear nuevo pedido
    nuevo_pedido = Pedido(
        producto=pedido.producto,
        descripcion=pedido.descripcion,
        cantidad=pedido.cantidad,
        precio_unitario=pedido.precio_unitario,
        precio_total=pedido.precio_total,
        modalidad_pago=pedido.modalidad_pago,
        fecha_entrega=pedido.fecha_entrega,
        estado=pedido.estado,
        cliente_id=pedido.cliente_id,
        fecha_vencimiento=pedido.fecha_vencimiento,
        monto_pagado=pedido.monto_pagado,
        saldo_pendiente=pedido.precio_total - pedido.monto_pagado,
        estado_pago=pedido.estado_pago
    )
    db.add(nuevo_pedido)
    db.commit()
    db.refresh(nuevo_pedido)
    return nuevo_pedido

def actualizar_estado_pago_pedido(db: Session, pedido_id: int, monto_pagado_adicional: float):
    """
    Actualiza el monto pagado y el estado de pago de un pedido.
    """
    pedido = db.query(Pedido).filter(Pedido.id == pedido_id).first()
    if not pedido:
        return None

    pedido.monto_pagado += monto_pagado_adicional
    pedido.saldo_pendiente = pedido.precio_total - pedido.monto_pagado

    if pedido.saldo_pendiente <= 0:
        pedido.estado_pago = "pagado"
    elif pedido.monto_pagado > 0:
        pedido.estado_pago = "parcial"
    else:
        pedido.estado_pago = "pendiente"

    db.commit()
    db.refresh(pedido)
    return pedido