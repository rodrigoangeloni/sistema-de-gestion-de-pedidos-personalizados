# Importar todos los modelos para que SQLAlchemy los registre
from src.db import Base
from .cliente import Cliente
from .entrega import Entrega
from .firma_digital import FirmaDigital
from .historial import HistorialPedido # Corregido
from .inventario import Inventario
from .pago import Pago
from .pedido import Pedido
from .producto import Producto
from .usuario import Usuario