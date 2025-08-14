from sqlalchemy import create_engine
from modelos.cliente import Base, Cliente
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'pedidos.db')
engine = create_engine(f'sqlite:///{DB_PATH}')

print("Verificando metadata...")
print("Tablas registradas en Base.metadata:")
for table in Base.metadata.tables.keys():
    print(table)

print("Intentando crear las tablas...")
Base.metadata.create_all(engine)
print("Tablas creadas exitosamente.")