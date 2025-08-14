from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class PagoBase(BaseModel):
    """
    Esquema base para un pago.
    """
    pedido_id: int
    monto: float
    fecha: datetime
    metodo: str
    estado: Optional[str] = "realizado"

class PagoCreate(PagoBase):
    """
    Esquema para la creación de un nuevo pago.
    """
    pass

class Pago(PagoBase):
    """
    Esquema para representar un pago obtenido de la base de datos.
    """
    id: int

    class Config:
        from_attributes = True