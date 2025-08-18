from sqlalchemy import Column, Integer, Float, DateTime, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column # Importar Mapped y mapped_column
from src.db import Base
from datetime import datetime # Importar datetime
from typing import Optional

class Pago(Base):
    __tablename__ = 'pagos'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    pedido_id: Mapped[int] = mapped_column(Integer, ForeignKey('pedidos.id'))
    monto: Mapped[float] = mapped_column(Float, nullable=False)
    fecha: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    metodo: Mapped[str] = mapped_column(String, nullable=False)  # Efectivo, transferencia, etc.
    estado: Mapped[str] = mapped_column(String, default='realizado')