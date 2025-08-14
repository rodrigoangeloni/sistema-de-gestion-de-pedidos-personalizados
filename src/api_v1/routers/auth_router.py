from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from sqlalchemy.orm import Session
from typing import List, Any
from ...db import get_session
from ...security import create_access_token, verify_password, decode_access_token
from ...controladores.usuario_controller import get_user_by_email
from ...controladores.auditoria_controller import registrar_auditoria # Importar registrar_auditoria
from ..schemas.auth_schemas import Token, TokenData
from jose import JWTError
from pydantic import ValidationError

router = APIRouter(
    prefix="/auth",
    tags=["Autenticación"]
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/auth/token")

# Función de dependencia que FastAPI usará para obtener la sesión
def get_db():
    with get_session() as db:
        yield db

async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudieron validar las credenciales",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = decode_access_token(token)
        if payload is None:
            raise credentials_exception
        
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
        
        token_data = TokenData(email=email, rol=payload.get("rol")) # Asumiendo que el rol está en el payload
    except (JWTError, ValidationError):
        raise credentials_exception
    
    user = get_user_by_email(db, email=token_data.email)
    if user is None:
        raise credentials_exception
    return user

async def get_current_active_user(current_user: Any = Depends(get_current_user)):
    if not current_user:
        raise HTTPException(status_code=400, detail="Usuario inactivo")
    return current_user

class RolesRequired:
    def __init__(self, roles: List[str]):
        self.roles = roles

    def __call__(self, current_user: Any = Depends(get_current_active_user)):
        if current_user.rol not in self.roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="No tienes permiso para realizar esta acción"
            )
        return current_user

@router.post("/token", response_model=Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """
    Endpoint para obtener un token de acceso JWT.
    """
    user = get_user_by_email(db, email=form_data.username)
    if not user or not user.password_hash or not verify_password(form_data.password, user.password_hash):
        # Registrar intento de login fallido
        registrar_auditoria(
            db=db, 
            usuario_id=None, 
            accion="Intento de Login Fallido", 
            detalles=f"Email: {form_data.username}, Contraseña incorrecta o usuario no encontrado."
        )
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(
        data={"sub": user.email, "rol": user.rol} # Incluir el rol en el token
    )
    
    # Registrar login exitoso
    registrar_auditoria(
        db=db, 
        usuario_id=user.id, 
        accion="Login Exitoso", 
        detalles=f"Usuario {user.email} ha iniciado sesión."
    )
    
    return {"access_token": access_token, "token_type": "bearer"}