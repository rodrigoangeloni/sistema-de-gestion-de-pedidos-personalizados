from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import Mapped, mapped_column
from src.db import Base
from typing import Optional

class Producto(Base):
    __tablename__ = 'productos'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nombre: Mapped[str] = mapped_column(String, nullable=False)
    descripcion: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    precio: Mapped[float] = mapped_column(Float, nullable=False)