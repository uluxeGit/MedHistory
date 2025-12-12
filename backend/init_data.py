# backend/init_data.py
"""
Script de inicialización de datos
Crea los roles y usuarios iniciales del sistema
"""

from app.db.database import SessionLocal
from app.models import Rol, Medico
from app.utils import hash_password
from datetime import date

def init_database():
    """
    Inicializa la base de datos con datos mínimos necesarios
    """
    db = SessionLocal()
    
    try:
        print("  Inicializando base de datos...")
        print("-" * 50)
        
        # ============================================
        # 1. CREAR ROLES
        # ============================================
        print("\n Creando roles...")
        
        # Verificar si los roles ya existen
        rol_admin = db.query(Rol).filter(Rol.nombre_rol == "Administrativo").first()
        if not rol_admin:
            rol_admin = Rol(
                nombre_rol="Administrativo",
                descripcion="Puede gestionar pacientes (datos demográficos) pero NO puede ver historiales clínicos"
            )
            db.add(rol_admin)
            print("     Rol 'Administrativo' creado")
        else:
            print("     Rol 'Administrativo' ya existe")
        
        rol_medico = db.query(Rol).filter(Rol.nombre_rol == "Médico").first()
        if not rol_medico:
            rol_medico = Rol(
                nombre_rol="Médico",
                descripcion="Acceso completo: puede gestionar pacientes Y ver/crear historiales clínicos"
            )
            db.add(rol_medico)
            print("      Rol 'Médico' creado")
        else:
            print("      Rol 'Médico' ya existe")
        
        db.commit()
        db.refresh(rol_admin)
        db.refresh(rol_medico)
        
        # ============================================
        # 2. CREAR USUARIO ADMINISTRATIVO
        # ============================================
        print("\n Creando usuario Administrativo...")
        
        admin_email = "admin@clinica.com"
        admin_exists = db.query(Medico).filter(Medico.email == admin_email).first()
        
        if not admin_exists:
            admin_user = Medico(
                nombres="Administrador",
                ap_pat="Sistema",
                ap_mat="Clínica",
                ced_prof="ADMIN001",
                especialidad="Administración",
                email=admin_email,
                contra_hash=hash_password("admin123"),
                id_rol=rol_admin.id_rol,
                estado=True,
                fecha_registro=date.today()
            )
            db.add(admin_user)
            db.commit()
            print(f"     Usuario Administrativo creado")
            print(f"     Email: {admin_email}")
            print(f"     Contraseña: admin123")
        else:
            print(f"     Usuario {admin_email} ya existe")
        
        # ============================================
        # 3. CREAR USUARIO MÉDICO
        # ============================================
        print("\n‍⚕️ Creando usuario Médico...")
        
        medico_email = "medico@clinica.com"
        medico_exists = db.query(Medico).filter(Medico.email == medico_email).first()
        
        if not medico_exists:
            medico_user = Medico(
                nombres="Dr. Juan",
                ap_pat="Pérez",
                ap_mat="García",
                ced_prof="MED12345678",
                especialidad="Medicina General",
                email=medico_email,
                contra_hash=hash_password("medico123"),
                id_rol=rol_medico.id_rol,
                estado=True,
                fecha_registro=date.today()
            )
            db.add(medico_user)
            db.commit()
            print(f"     Usuario Médico creado")
            print(f"     Email: {medico_email}")
            print(f"     Contraseña: medico123")
        else:
            print(f"Usuario {medico_email} ya existe")
        
        # ============================================
        # RESUMEN
        # ============================================
        print("\n" + "=" * 50)
        print("Inicialización completada exitosamente")
        print("=" * 50)
        print("\n CREDENCIALES DE ACCESO:")
        print("\n Usuario Administrativo:")
        print(f"   Email: admin@clinica.com")
        print(f"   Contraseña: admin123")
        print(f"   Permisos: Gestionar pacientes (NO puede ver historiales)")
        
        print("\nUsuario Médico:")
        print(f"   Email: medico@clinica.com")
        print(f"   Contraseña: medico123")
        print(f"   Permisos: Acceso completo (pacientes + historiales)")
        
        print("\nAPI corriendo en: http://127.0.0.1:8000")
        print("Documentación: http://127.0.0.1:8000/docs")
        print("\n IMPORTANTE: Cambia estas contraseñas en producción")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n Error durante la inicialización: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_database()
