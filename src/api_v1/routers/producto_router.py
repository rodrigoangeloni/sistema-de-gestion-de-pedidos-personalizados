from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ...db import get_session
from ...controladores import producto_controller
from ..schemas import producto_schemas

router = APIRouter(
    prefix="/productos",
    tags=["Productos"]
)

# Función de dependencia que FastAPI usará para obtener la sesión
def get_db():
    with get_session() as db:
        yield db

@router.post("/", response_model=producto_schemas.Producto)
def create_producto(producto: producto_schemas.ProductoCreate, db: Session = Depends(get_db)):
    return producto_controller.guardar_producto(db=db, producto=producto)

@router.get("/", response_model=List[producto_schemas.Producto])
def read_productos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    productos = producto_controller.obtener_productos(db=db, skip=skip, limit=limit)
    return productos