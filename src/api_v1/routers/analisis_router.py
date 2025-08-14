from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Dict, Any
from ...db import get_session
from ...controladores import analisis_controller

router = APIRouter(
    prefix="/analisis",
    tags=["Análisis Financiero"]
)

# Función de dependencia que FastAPI usará para obtener la sesión
def get_db():
    with get_session() as db:
        yield db

@router.get("/rentabilidad/producto/{producto_id}", response_model=Dict[str, Any])
def get_rentabilidad_producto(
    producto_id: int, 
    costo_fijo_por_unidad: float = 0.0, 
    db: Session = Depends(get_db)
):
    """
    Obtiene la rentabilidad de un producto específico.
    """
    resultado = analisis_controller.calcular_rentabilidad_producto(db, producto_id, costo_fijo_por_unidad)
    if "error" in resultado:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=resultado["error"])
    return resultado

@router.get("/rentabilidad/cliente/{cliente_id}", response_model=Dict[str, Any])
def get_rentabilidad_cliente(
    cliente_id: int, 
    costo_fijo_por_pedido: float = 0.0, 
    db: Session = Depends(get_db)
):
    """
    Obtiene la rentabilidad de un cliente específico.
    """
    resultado = analisis_controller.calcular_rentabilidad_cliente(db, cliente_id, costo_fijo_por_pedido)
    if "error" in resultado:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=resultado["error"])
    return resultado

@router.get("/rentabilidad/general", response_model=Dict[str, Any])
def get_rentabilidad_general(
    costo_fijo_por_unidad: float = 0.0, 
    costo_fijo_por_pedido: float = 0.0, 
    db: Session = Depends(get_db)
):
    """
    Obtiene un resumen de la rentabilidad general del negocio.
    """
    resultado = analisis_controller.obtener_resumen_rentabilidad_general(db, costo_fijo_por_unidad, costo_fijo_por_pedido)
    return resultado