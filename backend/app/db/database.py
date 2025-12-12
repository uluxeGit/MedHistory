"""
Configuración de la conexión a la base de datos MariaDB
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.config import settings

# Crear el engine de la base de datos
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600,
    echo=False #settings.DEBUG
)

# Crear la sesion local
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    """
    Dependencia para obtener una sesión de base de datos.
    Nota: Esta funcion se usa con Depends() en FastAPI
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
