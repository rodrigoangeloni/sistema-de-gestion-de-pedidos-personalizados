from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ...db import get_session
from ...controladores import pedido_controller
from ..schemas import pedido_schemas

router = APIRouter(
    prefix="/pedidos",
    tags=["Pedidos"]
)

# Función de dependencia que FastAPI usará para obtener la sesión
def get_db():
    with get_session() as db:
        yield db

@router.post("/", response_model=pedido_schemas.Pedido)
def create_pedido(pedido: pedido_schemas.PedidoCreate, db: Session = Depends(get_db)):
    try:
        return pedido_controller.guardar_pedido(db=db, pedido=pedido)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/", response_model=List[pedido_schemas.Pedido])
def read_pedidos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    pedidos = pedido_controller.obtener_pedidos(db=db, skip=skip, limit=limit)
    return pedidos