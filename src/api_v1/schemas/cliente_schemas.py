from pydantic import BaseModel, EmailStr, BeforeValidator
from typing import Optional, Annotated

def validate_string_length(v: str, min_length: int = 1, max_length: Optional[int] = None) -> str:
    if not isinstance(v, str):
        raise TypeError("Debe ser una cadena de texto")
    if len(v) < min_length:
        raise ValueError(f"Debe tener al menos {min_length} caracteres")
    if max_length is not None and len(v) > max_length:
        raise ValueError(f"Debe tener como máximo {max_length} caracteres")
    return v

class ClienteBase(BaseModel):
    """
    Esquema base para un cliente.
    """
    nombre: Annotated[str, BeforeValidator(lambda v: validate_string_length(v, min_length=1))]
    ci: Annotated[str, BeforeValidator(lambda v: validate_string_length(v, min_length=5, max_length=15))]
    email: Optional[EmailStr] = None
    telefono: Optional[Annotated[str, BeforeValidator(lambda v: validate_string_length(v, min_length=7))]] = None
    direccion: Optional[str] = None
    historial_crediticio_interno: Optional[str] = "normal"
    nivel_fidelizacion: Optional[str] = "bronce"
    segmento_cliente: Optional[str] = "ocasional"
    descuento_acumulado: float = 0.0
    limite_credito: float = 0.0

class ClienteCreate(ClienteBase):
    """
    Esquema para la creación de un nuevo cliente.
    """
    pass

class Cliente(ClienteBase):
    """
    Esquema para representar un cliente obtenido de la base de datos.
    """
    id: int

    class Config:
        orm_mode = True