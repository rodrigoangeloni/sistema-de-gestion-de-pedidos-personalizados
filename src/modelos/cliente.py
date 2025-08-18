from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import Mapped, mapped_column # Importar Mapped y mapped_column
from src.db import Base
from typing import Optional

class Cliente(Base):
    __tablename__ = 'clientes'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    ci: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    nombre: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    telefono: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    direccion: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    # Nuevos campos para gestión avanzada de clientes
    historial_crediticio_interno: Mapped[Optional[str]] = mapped_column(String, nullable=True, default="normal") # Ej: "normal", "riesgo_bajo", "riesgo_alto"
    nivel_fidelizacion: Mapped[Optional[str]] = mapped_column(String, nullable=True, default="bronce") # Ej: "bronce", "plata", "oro", "platino"
    segmento_cliente: Mapped[Optional[str]] = mapped_column(String, nullable=True, default="ocasional") # Ej: "VIP", "mayorista", "ocasional"
    descuento_acumulado: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    limite_credito: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)