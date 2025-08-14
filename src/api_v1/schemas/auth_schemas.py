from pydantic import BaseModel, EmailStr
from typing import Optional

class Token(BaseModel):
    """
    Esquema para la respuesta del token de acceso.
    """
    access_token: str
    token_type: str

class TokenData(BaseModel):
    """
    Esquema para los datos contenidos dentro del token JWT.
    """
    email: EmailStr | None = None
    rol: Optional[str] = None # Nuevo campo para el rol

class UserBase(BaseModel):
    """
    Esquema base para un usuario.
    """
    email: EmailStr
    nombre: str

class UserCreate(UserBase):
    """
    Esquema para la creación de un nuevo usuario.
    """
    password: str

class UserInDB(UserBase):
    """
    Esquema para representar un usuario obtenido de la base de datos.
    """
    id: int

    class Config:
        from_attributes = True # Actualizado para Pydantic V2