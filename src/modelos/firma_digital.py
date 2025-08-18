from sqlalchemy import Column, Integer, DateTime, String, ForeignKey
from src.db import Base

class FirmaDigital(Base):
    __tablename__ = 'firmas_digitales'
    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey('clientes.id'))
    pedido_id = Column(Integer, ForeignKey('pedidos.id'))
    fecha = Column(DateTime, nullable=False)
    firma = Column(String)  # hash o ruta de imagen