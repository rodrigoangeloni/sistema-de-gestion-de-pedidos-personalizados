# src/db.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os

# --- Configuración de la Base de Datos ---
# Se recomienda externalizar esta configuración (p. ej., usando variables de entorno)
# Por ahora, la mantenemos aquí para simplicidad.
DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'pedidos.db')
SQLALCHEMY_DATABASE_URL = f'sqlite:///{DB_PATH}'

# --- Motor y Sesión de SQLAlchemy ---
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    # El argumento connect_args es necesario solo para SQLite para permitir el uso de la misma sesión en diferentes hilos.
    # No es necesario para otras bases de datos como PostgreSQL.
    connect_args={"check_same_thread": False},
    echo=True # Útil para depuración, muestra las consultas SQL generadas
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# --- Base Declarativa ---
# Base para que los modelos de SQLAlchemy hereden de ella.
Base = declarative_base()


# --- Dependencia de FastAPI para la Sesión de la Base de Datos ---
def get_db():
    """
    Dependencia de FastAPI que crea y gestiona una sesión de SQLAlchemy por cada solicitud.
    Asegura que la sesión se cierre siempre, incluso si ocurren errores.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
