from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column
from src.db import Base
from datetime import datetime
from typing import Optional

class Auditoria(Base):
    __tablename__ = 'auditoria'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    usuario_id: Mapped[Optional[int]] = mapped_column(Integer, ForeignKey('usuarios.id'), nullable=True)
    accion: Mapped[str] = mapped_column(String, nullable=False)
    entidad_afectada: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    entidad_id: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    fecha_hora: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    detalles: Mapped[Optional[str]] = mapped_column(Text, nullable=True) # Detalles adicionales en formato JSON o texto