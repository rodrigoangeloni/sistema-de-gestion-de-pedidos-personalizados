from sqlalchemy import create_engine, inspect
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'pedidos.db')
engine = create_engine(f'sqlite:///{DB_PATH}')

try:
    print("Conectando a la base de datos...")
    connection = engine.connect()
    print("Conexión exitosa.")
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print("Tablas en la base de datos:")
    for table in tables:
        print(table)
except Exception as e:
    print("Error al conectar a la base de datos:", e)
finally:
    connection.close()