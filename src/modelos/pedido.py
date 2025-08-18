from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
import datetime as dt # Importar datetime como dt
from typing import Optional
from src.db import Base

class Pedido(Base):
    __tablename__ = 'pedidos'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    producto: Mapped[str] = mapped_column(String, nullable=False)
    descripcion: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    cantidad: Mapped[int] = mapped_column(Integer, nullable=False)
    precio_unitario: Mapped[float] = mapped_column(Float, nullable=False)
    precio_total: Mapped[float] = mapped_column(Float, nullable=False)
    modalidad_pago: Mapped[str] = mapped_column(String, nullable=False)
    fecha_entrega: Mapped[Optional[dt.datetime]] = mapped_column(DateTime, nullable=True) # Usar dt.datetime
    estado: Mapped[str] = mapped_column(String, default='pendiente')
    cliente_id: Mapped[int] = mapped_column(Integer, ForeignKey('clientes.id'))
    fecha_creacion: Mapped[dt.datetime] = mapped_column(DateTime, default=dt.datetime.now) # Usar dt.datetime

    # Nuevos campos para control de flujo de caja y proyecciones
    fecha_vencimiento: Mapped[Optional[dt.datetime]] = mapped_column(DateTime, nullable=True) # Usar dt.datetime
    monto_pagado: Mapped[float] = mapped_column(Float, default=0.0)
    saldo_pendiente: Mapped[float] = mapped_column(Float, default=0.0)
    estado_pago: Mapped[str] = mapped_column(String, default='pendiente') # 'pendiente', 'parcial', 'pagado', 'vencido'

    # Relación con Cliente
    cliente = relationship("Cliente", backref="pedidos")

    # Relación con Pago
    pagos = relationship("Pago", backref="pedido", cascade="all, delete-orphan")

    # Relación con HistorialPedido
    historial_eventos = relationship("HistorialPedido", backref="pedido", cascade="all, delete-orphan")