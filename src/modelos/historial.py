from sqlalchemy import Column, Integer, DateTime, String, ForeignKey
from src.db import Base

class HistorialPedido(Base):
    __tablename__ = 'historial_pedidos'
    id = Column(Integer, primary_key=True)
    pedido_id = Column(Integer, ForeignKey('pedidos.id'))
    fecha = Column(DateTime, nullable=False)
    estado = Column(String, nullable=False)
    observacion = Column(String)