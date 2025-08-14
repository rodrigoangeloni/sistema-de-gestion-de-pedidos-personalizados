from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from datetime import datetime
from ...db import get_session
from ...controladores import reportes_controller
from starlette.responses import StreamingResponse # Importar StreamingResponse
import io # Importar io

router = APIRouter(
    prefix="/reportes",
    tags=["Reportes y Analíticas"]
)

def get_db():
    with get_session() as db:
        yield db

@router.get("/ventas_por_periodo", response_model=List[Dict[str, Any]])
def get_ventas_por_periodo(
    fecha_inicio: datetime, 
    fecha_fin: datetime, 
    db: Session = Depends(get_db)
):
    """
    Obtiene un reporte de ventas totales y número de pedidos dentro de un período específico.
    """
    return reportes_controller.generar_reporte_ventas_por_periodo(db, fecha_inicio, fecha_fin)

@router.get("/pedidos_por_estado", response_model=Dict[str, int])
def get_pedidos_por_estado(db: Session = Depends(get_db)):
    """
    Obtiene un reporte del número de pedidos por cada estado.
    """
    return reportes_controller.generar_reporte_pedidos_por_estado(db)

@router.get("/pagos_pendientes", response_model=List[Dict[str, Any]])
def get_pagos_pendientes(db: Session = Depends(get_db)):
    """
    Obtiene un reporte de pedidos con pagos pendientes.
    """
    return reportes_controller.generar_reporte_pagos_pendientes(db)

@router.get("/productos_mas_vendidos", response_model=List[Dict[str, Any]])
def get_productos_mas_vendidos(limit: int = 10, db: Session = Depends(get_db)):
    """
    Obtiene un reporte de los productos más vendidos por cantidad.
    """
    return reportes_controller.generar_reporte_productos_mas_vendidos(db, limit)

@router.get("/clientes_morosos", response_model=List[Dict[str, Any]])
def get_clientes_morosos(db: Session = Depends(get_db)):
    """
    Genera un reporte de clientes con pedidos vencidos y saldo pendiente.
    """
    return reportes_controller.generar_reporte_clientes_morosos(db)

@router.post("/enviar_recordatorios_pago", response_model=Dict[str, Any])
def post_enviar_recordatorios_pago(db: Session = Depends(get_db)):
    """
    Envía recordatorios de pago para pedidos con saldo pendiente y fecha de vencimiento próxima o pasada.
    """
    return reportes_controller.enviar_recordatorios_pago(db)

@router.get("/exportar_pedidos_csv", summary="Exportar todos los pedidos a CSV")
async def exportar_pedidos_csv(db: Session = Depends(get_db)):
    """
    Exporta todos los pedidos del sistema a un archivo CSV.
    """
    csv_data = reportes_controller.generar_reporte_pedidos_csv(db)
    response = StreamingResponse(io.StringIO(csv_data), media_type="text/csv")
    response.headers["Content-Disposition"] = "attachment; filename=pedidos.csv"
    return response