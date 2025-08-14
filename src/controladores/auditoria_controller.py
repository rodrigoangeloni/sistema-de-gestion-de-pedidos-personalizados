from sqlalchemy.orm import Session
from ..modelos.auditoria import Auditoria
from typing import Optional

def registrar_auditoria(
    db: Session, 
    usuario_id: Optional[int], 
    accion: str, 
    entidad_afectada: Optional[str] = None, 
    entidad_id: Optional[int] = None, 
    detalles: Optional[str] = None
):
    """
    Registra una acción de auditoría en la base de datos.
    """
    registro_auditoria = Auditoria(
        usuario_id=usuario_id,
        accion=accion,
        entidad_afectada=entidad_afectada,
        entidad_id=entidad_id,
        detalles=detalles
    )
    db.add(registro_auditoria)
    db.commit()
    db.refresh(registro_auditoria)
    return registro_auditoria

def obtener_registros_auditoria(db: Session, skip: int = 0, limit: int = 100):
    """
    Obtiene todos los registros de auditoría de la base de datos, con paginación.
    """
    return db.query(Auditoria).offset(skip).limit(limit).all()