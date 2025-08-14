from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class PedidoBase(BaseModel):
    """
    Esquema base para un pedido.
    """
    producto: str
    descripcion: Optional[str] = None
    cantidad: int
    precio_unitario: float
    precio_total: float
    modalidad_pago: str
    fecha_entrega: Optional[datetime] = None
    estado: str = "pendiente"
    cliente_id: int # Asumiendo que el cliente_id es un entero simple por ahora
    fecha_vencimiento: Optional[datetime] = None # Nuevo campo
    monto_pagado: float = 0.0 # Nuevo campo
    saldo_pendiente: float = 0.0 # Nuevo campo
    estado_pago: str = "pendiente" # Nuevo campo

class PedidoCreate(PedidoBase):
    """
    Esquema para la creación de un nuevo pedido.
    """
    pass

class Pedido(PedidoBase):
    """
    Esquema para representar un pedido obtenido de la base de datos.
    """
    id: int
    fecha_creacion: datetime

    class Config:
        from_attributes = True # Actualizado para Pydantic V2