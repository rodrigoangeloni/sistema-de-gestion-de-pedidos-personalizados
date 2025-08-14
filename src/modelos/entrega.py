from sqlalchemy import Column, Integer, DateTime, String, ForeignKey
from .base import Base

class Entrega(Base):
    __tablename__ = 'entregas'
    id = Column(Integer, primary_key=True)
    pedido_id = Column(Integer, ForeignKey('pedidos.id'))
    fecha = Column(DateTime, nullable=False)
    recibido_por = Column(String, nullable=False)
    firma_digital = Column(String)  # hash o ruta de imagen