from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from src.db import Base
from typing import Optional

class Usuario(Base):
    __tablename__ = 'usuarios'

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    password_hash: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    rol: Mapped[str] = mapped_column(String, default='usuario')