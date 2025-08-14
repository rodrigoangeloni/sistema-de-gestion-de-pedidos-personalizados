# Configuración de conexión y base de datos usando SQLAlchemy y SQLite
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os
import shutil
import time
from contextlib import contextmanager

# Importar Base desde su ubicación centralizada para asegurar que todos los modelos se registren con la misma
from .modelos.base import Base

# No es necesario importar los modelos aquí si solo se usan para Base.metadata.create_all.
# Los modelos se importan en otros lugares y eso los registra con la Base compartida.

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'pedidos.db')
engine = create_engine(f'sqlite:///{DB_PATH}', echo=True) #, echo=True para ver las queries SQL generadas
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@contextmanager
def get_session():
    """Proporciona una sesión de SQLAlchemy con un contexto."""
    session = SessionLocal()
    try:
        yield session
        session.commit() # Realiza commit si no hay errores
    except Exception:
        session.rollback() # Realiza rollback en caso de error
        raise
    finally:
        session.close() # Asegura que la sesión se cierre

def backup_db(destino=None):
    if destino is None:
        destino = os.path.join(os.path.dirname(__file__), '..', 'data', 'backup_pedidos.db')
    shutil.copyfile(DB_PATH, destino)

# Ejemplo de uso automático (cada 24 horas)
# def backup_periodico():
#     while True:
#         backup_db()
#         time.sleep(86400)

if __name__ == "__main__":
    print(f"Ruta de la base de datos: {DB_PATH}") # Imprimir la ruta para depuración
    # Para asegurar que todos los modelos sean registrados con Base.metadata,
    # debemos importar sus módulos antes de llamar a create_all().
    # No es necesario importar las clases directamente, solo los módulos.
    from .modelos import cliente, pedido, pago, historial, usuario, entrega, firma_digital, inventario, producto
    
    print("Tablas registradas con Base.metadata:", Base.metadata.tables.keys()) # Diagnóstico
    print("Intentando crear las tablas en la base de datos...")
    try:
        Base.metadata.create_all(engine)
        print("Tablas creadas exitosamente.")
    except Exception as e:
        print("Error al crear las tablas:", e)
        # En caso de error, intenta crear de nuevo para depuración
        Base.metadata.create_all(engine)
        print("Tablas creadas exitosamente después de un intento de recuperación.")
