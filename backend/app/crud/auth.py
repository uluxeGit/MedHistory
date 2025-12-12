"""
CRUD para Autenticación y Gestión de Usuarios
RF-1: Gestión de Usuarios y Roles
RNF-1: Seguridad (Autenticación y Autorización)
"""

from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
from app.models import Medico, Rol
from app.schemas import MedicoCreate, MedicoUpdate
from app.utils import hash_password, verify_password


# ============================================
# AUTENTICACIÓN
# ============================================

def authenticate_user(db: Session, email: str, password: str) -> Optional[Medico]:
    """
    Autentica un usuario (médico o administrativo)
    
    Args:
        db: Sesión de base de datos
        email: Email del usuario
        password: Contraseña en texto plano
        
    Returns:
        Objeto Medico si las credenciales son válidas, None si no
        
    Example:
        usuario = authenticate_user(db, "admin@clinica.com", "password123")
        if usuario:
            # Login exitoso
    """
    # Buscar usuario por email
    medico = db.query(Medico).filter(Medico.email == email).first()
    
    if not medico:
        return None
    
    # Verificar contraseña
    if not verify_password(password, medico.contra_hash):
        return None
    
    # Verificar que esté activo
    if not medico.estado:
        return None
    
    return medico


def get_user_by_email(db: Session, email: str) -> Optional[Medico]:
    """
    Obtiene un usuario por su email
    
    Args:
        db: Sesión de base de datos
        email: Email del usuario
        
    Returns:
        Objeto Medico o None
    """
    return db.query(Medico).filter(Medico.email == email).first()


def get_user_by_id(db: Session, user_id: int) -> Optional[Medico]:
    """
    Obtiene un usuario por su ID
    
    Args:
        db: Sesión de base de datos
        user_id: ID del usuario
        
    Returns:
        Objeto Medico o None
    """
    return db.query(Medico).filter(Medico.id_medico == user_id).first()


# ============================================
# CRUD DE USUARIOS (MÉDICOS/ADMINISTRATIVOS)
# ============================================

def create_user(db: Session, user: MedicoCreate) -> Medico:
    """
    Crea un nuevo usuario (médico o administrativo)
    
    Args:
        db: Sesión de base de datos
        user: Datos del usuario a crear
        
    Returns:
        Usuario creado
        
    Example:
        nuevo_usuario = create_user(db, MedicoCreate(
            nombres="Dr. Juan",
            ap_pat="Pérez",
            email="juan@clinica.com",
            password="Password123",
            id_rol=2  # Rol de Médico
        ))
    """
    # Hashear la contraseña
    hashed_password = hash_password(user.password)
    
    # Crear el objeto Medico
    db_user = Medico(
        nombres=user.nombres,
        ap_pat=user.ap_pat,
        ap_mat=user.ap_mat,
        ced_prof=user.ced_prof,
        especialidad=user.especialidad,
        email=user.email,
        contra_hash=hashed_password,
        id_rol=user.id_rol,
        estado=True
    )
    try:
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"El correo electrónico '{user.email}' ya está registrado."
            )
    return db_user


def get_users(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    activos_solo: bool = True
) -> list[Medico]:
    """
    Obtiene lista de usuarios
    
    Args:
        db: Sesión de base de datos
        skip: Registros a saltar (paginación)
        limit: Límite de registros
        activos_solo: Si True, solo usuarios activos
        
    Returns:
        Lista de usuarios
    """
    query = db.query(Medico)
    
    if activos_solo:
        query = query.filter(Medico.estado == True)
    
    return query.offset(skip).limit(limit).all()


def update_user(db: Session, user_id: int, user_update: MedicoUpdate) -> Optional[Medico]:
    """
    Actualiza los datos de un usuario
    
    Args:
        db: Sesión de base de datos
        user_id: ID del usuario
        user_update: Datos a actualizar
        
    Returns:
        Usuario actualizado o None si no existe
    """
    db_user = db.query(Medico).filter(Medico.id_medico == user_id).first()
    
    if not db_user:
        return None
    
    # Actualizar solo los campos proporcionados
    update_data = user_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_user, field, value)
    
    db.commit()
    db.refresh(db_user)
    
    return db_user


def change_user_password(
    db: Session,
    user_id: int,
    current_password: str,
    new_password: str
) -> tuple[bool, str]:
    """
    Cambia la contraseña de un usuario
    
    Args:
        db: Sesión de base de datos
        user_id: ID del usuario
        current_password: Contraseña actual
        new_password: Nueva contraseña
        
    Returns:
        Tupla (éxito, mensaje)
    """
    db_user = db.query(Medico).filter(Medico.id_medico == user_id).with_for_update().first()
    
    if not db_user:
        db.rollback()
        return False, "Usuario no encontrado"
    
    # Verificar contraseña actual
    if not verify_password(current_password, db_user.contra_hash):
        db.rollback()
        return False, "Contraseña actual incorrecta"
    
    # Actualizar contraseña
    db_user.contra_hash = hash_password(new_password)
    db.commit()
    
    return True, "Contraseña actualizada exitosamente"


def deactivate_user(db: Session, user_id: int) -> Optional[Medico]:
    """
    Desactiva un usuario (no lo elimina)
    
    Args:
        db: Sesión de base de datos
        user_id: ID del usuario
        
    Returns:
        Usuario desactivado o None
    """
    db_user = db.query(Medico).filter(Medico.id_medico == user_id).first()
    
    if not db_user:
        return None
    
    db_user.estado = False
    db.commit()
    db.refresh(db_user)
    
    return db_user


def reactivate_user(db: Session, user_id: int) -> Optional[Medico]:
    """
    Reactiva un usuario desactivado
    
    Args:
        db: Sesión de base de datos
        user_id: ID del usuario
        
    Returns:
        Usuario reactivado o None
    """
    db_user = db.query(Medico).filter(Medico.id_medico == user_id).first()
    
    if not db_user:
        return None
    
    db_user.estado = True
    db.commit()
    db.refresh(db_user)
    
    return db_user


# ============================================
# GESTIÓN DE ROLES
# ============================================

def get_rol_by_id(db: Session, rol_id: int) -> Optional[Rol]:
    """Obtiene un rol por su ID"""
    return db.query(Rol).filter(Rol.id_rol == rol_id).first()


def get_rol_by_nombre(db: Session, nombre_rol: str) -> Optional[Rol]:
    """Obtiene un rol por su nombre"""
    return db.query(Rol).filter(Rol.nombre_rol == nombre_rol).first()


def get_all_roles(db: Session) -> list[Rol]:
    """Obtiene todos los roles disponibles"""
    return db.query(Rol).all()


def create_rol(db: Session, nombre_rol: str, descripcion: str = None) -> Rol:
    """
    Crea un nuevo rol
    
    Args:
        db: Sesión de base de datos
        nombre_rol: Nombre del rol (ej: "Administrativo", "Médico")
        descripcion: Descripción del rol
        
    Returns:
        Rol creado
    """
    db_rol = Rol(
        nombre_rol=nombre_rol,
        descripcion=descripcion
    )
    
    db.add(db_rol)
    db.commit()
    db.refresh(db_rol)
    
    return db_rol


# ============================================
# VERIFICACIÓN DE PERMISOS
# ============================================

def user_has_role(db: Session, user_id: int, role_name: str) -> bool:
    """
    Verifica si un usuario tiene un rol específico
    
    Args:
        db: Sesión de base de datos
        user_id: ID del usuario
        role_name: Nombre del rol a verificar
        
    Returns:
        True si tiene el rol, False si no
        
    Example:
        if user_has_role(db, 1, "Médico"):
            # Permitir acceso al historial clínico
    """
    user = db.query(Medico).filter(Medico.id_medico == user_id).first()
    
    if not user or not user.rol:
        return False
    
    return user.rol.nombre_rol == role_name


def user_can_access_clinical_data(db: Session, user_id: int) -> bool:
    """
    Verifica si un usuario puede acceder a datos clínicos
    Solo los médicos pueden acceder
    
    Args:
        db: Sesión de base de datos
        user_id: ID del usuario
        
    Returns:
        True si puede acceder, False si no
    """
    return user_has_role(db, user_id, "Médico")


def user_is_admin(db: Session, user_id: int) -> bool:
    """
    Verifica si un usuario es administrativo
    
    Args:
        db: Sesión de base de datos
        user_id: ID del usuario
        
    Returns:
        True si es administrativo, False si no
    """
    return user_has_role(db, user_id, "Administrativo")