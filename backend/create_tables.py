"""
Script para crear todas las tablas en la base de datos
Ejecutar con: python create_tables.py
"""

from app.db.database import engine
from app.db.base import Base

# Importar todos los modelos
from app.models import *

def create_tables():
    """Crea todas las tablas definidas en los modelos"""
    print("Creando tablas en la base de datos...")
    
    try:
        Base.metadata.create_all(bind=engine)
        print("Tablas creadas exitosamente!")
        
        # Mostrar las tablas creadas
        print("\nTablas creadas:")
        for table in Base.metadata.sorted_tables:
            print(f"  - {table.name}")
            
    except Exception as e:
        print(f"Error al crear las tablas: {e}")


if __name__ == "__main__":
    create_tables()
