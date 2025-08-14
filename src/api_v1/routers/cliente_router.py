from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ...db import get_session
from ...controladores import cliente_controller
from ..schemas import cliente_schemas
from .auth_router import RolesRequired, get_current_active_user # Importar RolesRequired y get_current_active_user

router = APIRouter(
    prefix="/clientes",
    tags=["Clientes"]
)

# Función de dependencia que FastAPI usará para obtener la sesión
def get_db():
    with get_session() as db:
        yield db

@router.post("/", response_model=cliente_schemas.Cliente, dependencies=[Depends(RolesRequired(["admin", "operador"]))])
def create_cliente(cliente: cliente_schemas.ClienteCreate, db: Session = Depends(get_db)):
    try:
        return cliente_controller.guardar_cliente(
            ci=cliente.ci,
            nombre=cliente.nombre,
            email=cliente.email,
            telefono=cliente.telefono,
            direccion=cliente.direccion,
            historial_crediticio_interno=cliente.historial_crediticio_interno,
            nivel_fidelizacion=cliente.nivel_fidelizacion,
            segmento_cliente=cliente.segmento_cliente,
            descuento_acumulado=cliente.descuento_acumulado,
            limite_credito=cliente.limite_credito,
            db_session=db
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[cliente_schemas.Cliente], dependencies=[Depends(RolesRequired(["admin", "operador", "usuario"]))])
def read_clientes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    clientes = cliente_controller.obtener_clientes(db_session=db, skip=skip, limit=limit)
    return clientes