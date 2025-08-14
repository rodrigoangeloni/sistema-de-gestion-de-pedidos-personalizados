# Controlador para la lógica de negocio de Pago

from sqlalchemy.orm import Session
from ..modelos.pago import Pago
from ..modelos.pedido import Pedido # Necesario para actualizar el estado del pedido
from ..db import get_session # Importar get_session
from ..api_v1.schemas.pago_schemas import PagoCreate # Importar esquema Pydantic
from .pedido_controller import actualizar_estado_pago_pedido # Importar la nueva función

def obtener_pagos(db: Session, skip: int = 0, limit: int = 100):
    """
    Obtiene todos los pagos de la base de datos, con paginación.
    """
    return db.query(Pago).offset(skip).limit(limit).all()

def registrar_pago(db: Session, pago_data: PagoCreate):
    """
    Registra un nuevo pago en la base de datos y actualiza el estado del pedido asociado.
    """
    pago = Pago(**pago_data.dict())
    db.add(pago)
    db.commit()
    db.refresh(pago)

    # Actualizar el estado de pago del pedido utilizando la nueva función
    actualizar_estado_pago_pedido(db, pago.pedido_id, pago.monto)
        
    return pago

def obtener_pagos_por_pedido(db: Session, pedido_id: int):
    """Obtiene todos los pagos asociados a un pedido."""
    return db.query(Pago).filter_by(pedido_id=pedido_id).all()

def calcular_saldo_pendiente(db: Session, pedido_id: int):
    """Calcula el saldo pendiente para un pedido."""
    pedido = db.query(Pedido).get(pedido_id)
    if not pedido:
        return None, None # Pedido no encontrado

    # Ahora el saldo pendiente se gestiona directamente en el pedido
    return pedido.saldo_pendiente, pedido.precio_total