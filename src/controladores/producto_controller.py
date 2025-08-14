from sqlalchemy.orm import Session
from ..modelos.producto import Producto
from ..api_v1.schemas.producto_schemas import ProductoCreate
from functools import lru_cache # Importar lru_cache

@lru_cache(maxsize=128) # Cachear los resultados de la función
def obtener_productos(db: Session, skip: int = 0, limit: int = 100):
    """
    Obtiene todos los productos de la base de datos, con paginación.
    Los resultados se cachean para mejorar el rendimiento.
    """
    return db.query(Producto).offset(skip).limit(limit).all()

def guardar_producto(db: Session, producto: ProductoCreate):
    """
    Guarda un nuevo producto en la base de datos o actualiza uno existente.
    """
    # Invalidar la caché después de modificar los productos
    obtener_productos.cache_clear() 

    producto_existente = db.query(Producto).filter_by(nombre=producto.nombre).first()

    if producto_existente:
        # Actualizar producto existente
        producto_existente.descripcion = producto.descripcion
        producto_existente.precio = producto.precio
        db.add(producto_existente)
        db.commit()
        db.refresh(producto_existente)
        return producto_existente
    else:
        # Crear nuevo producto
        nuevo_producto = Producto(
            nombre=producto.nombre,
            descripcion=producto.descripcion,
            precio=producto.precio
        )
        db.add(nuevo_producto)
        db.commit()
        db.refresh(nuevo_producto)
        return nuevo_producto