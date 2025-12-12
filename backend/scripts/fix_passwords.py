import sys
from pathlib import Path

# Agregar el directorio backend al path
backend_dir = Path(__file__).parent.parent
sys.path.insert(0, str(backend_dir))

# Cargar variables de entorno desde el .env
from dotenv import load_dotenv
load_dotenv(backend_dir / '.env')

from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.models import Medico
from app.utils.security import hash_password as get_password_hash

def fix_passwords():
    """
    Hashea todas las contraseñas en texto plano de la BD
    """
    db: Session = SessionLocal()
    
    try:
        # Obtener todos los médicos
        medicos = db.query(Medico).all()
        
        print(f"Encontrados {len(medicos)} médicos en la base de datos\n")
        
        for medico in medicos:
            # Si la contraseña NO empieza con $2b$ (bcrypt) o $argon2, está en texto plano
            if not (medico.contra_hash.startswith('$2b$') or 
                    medico.contra_hash.startswith('$argon2') or
                    medico.contra_hash.startswith('$pbkdf2')):
                
                print(f"📧 Email: {medico.email}")
                print(f"   Contraseña actual (texto plano): {medico.contra_hash}")
                
                # Guardar la contraseña en texto plano temporalmente
                plain_password = medico.contra_hash
                
                # Hashear la contraseña
                medico.contra_hash = get_password_hash(plain_password)
                
                print(f"   Nueva contraseña (hasheada): {medico.contra_hash[:50]}...")
                print(f"   ✓ Contraseña hasheada correctamente\n")
            else:
                print(f"✓ {medico.email} - Ya tiene contraseña hasheada\n")
        
        # Guardar cambios
        db.commit()
        print("=" * 70)
        print("✅ Todas las contraseñas han sido hasheadas correctamente")
        print("=" * 70)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("=" * 70)
    print("🔐 Iniciando proceso de hasheo de contraseñas...")
    print("=" * 70)
    print()
    fix_passwords()