from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ...db import get_session
from ...controladores import pago_controller
from ..schemas import pago_schemas

router = APIRouter(
    prefix="/pagos",
    tags=["Pagos"]
)

# Función de dependencia que FastAPI usará para obtener la sesión
def get_db():
    with get_session() as db:
        yield db

@router.post("/", response_model=pago_schemas.Pago)
def create_pago(pago: pago_schemas.PagoCreate, db: Session = Depends(get_db)):
    return pago_controller.registrar_pago(db=db, pago_data=pago)

@router.get("/", response_model=List[pago_schemas.Pago])
def read_pagos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    pagos = pago_controller.obtener_pagos(db=db, skip=skip, limit=limit)
    return pagos