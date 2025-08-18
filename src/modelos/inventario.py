from sqlalchemy import Column, Integer, String, ForeignKey
from src.db import Base # Importar Base desde el archivo base
from sqlalchemy.orm import relationship # Importar relationship

class Inventario(Base):
    __tablename__ = 'inventario'
    id = Column(Integer, primary_key=True)
    producto_id = Column(Integer, ForeignKey('productos.id'), nullable=False)
    cantidad_disponible = Column(Integer, nullable=False)
    ubicacion = Column(String)

    producto = relationship("Producto") # Relación con el modelo Producto