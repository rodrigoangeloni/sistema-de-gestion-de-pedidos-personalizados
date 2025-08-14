from pydantic import BaseModel
from typing import Optional

class ProductoBase(BaseModel):
    """
    Esquema base para un producto.
    """
    nombre: str
    descripcion: Optional[str] = None
    precio: float

class ProductoCreate(ProductoBase):
    """
    Esquema para la creación de un nuevo producto.
    """
    pass

class Producto(ProductoBase):
    """
    Esquema para representar un producto obtenido de la base de datos.
    """
    id: int

    class Config:
        orm_mode = True