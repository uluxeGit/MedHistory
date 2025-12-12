# backend/app/crud/paciente.py
"""
CRUD para Gestión de Pacientes
RF-2: Módulo de Pacientes (CRUD)
RNF-2: Rendimiento (Búsqueda < 2 segundos)
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import or_, func
from datetime import date
from app.models import (
    Paciente,
    Contacto,
    Direccion,
    PacienteAlergia,
    PacientePadecimientoPrevio
)
from app.schemas import (
    PacienteCreate,
    PacienteUpdate,
    ContactoCreate,
    DireccionCreate
)
from app.utils import generar_clave_paciente


# ============================================
# CREAR PACIENTE
# ============================================

def create_paciente(db: Session, paciente: PacienteCreate) -> Paciente:
    """
    Crea un nuevo paciente con todos sus datos relacionados
    
    Args:
        db: Sesión de base de datos
        paciente: Datos del paciente a crear
        
    Returns:
        Paciente creado
        
    Example:
        nuevo_paciente = create_paciente(db, PacienteCreate(
            nombres="Juan",
            a_paterno="Pérez",
            fecha_nacimiento="1990-05-15",
            genero="Masculino",
            contacto=ContactoCreate(...),
            direccion=DireccionCreate(...)
        ))
    """
    # Generar clave única para el paciente
    clave = generar_clave_paciente()
    
    # Crear contacto si se proporciona
    contacto_id = None
    if paciente.contacto:
        db_contacto = Contacto(**paciente.contacto.dict())
        db.add(db_contacto)
        db.flush()  # Para obtener el ID
        contacto_id = db_contacto.id_contacto
    
    # Crear dirección si se proporciona
    direccion_id = None
    if paciente.direccion:
        db_direccion = Direccion(**paciente.direccion.dict())
        db.add(db_direccion)
        db.flush()
        direccion_id = db_direccion.id_direccion
    
    # Crear el paciente
    db_paciente = Paciente(
        nombres=paciente.nombres,
        a_paterno=paciente.a_paterno,
        a_materno=paciente.a_materno,
        fecha_nacimiento=paciente.fecha_nacimiento,
        genero=paciente.genero,
        clave=clave,
        estado=True,
        f_creacion=date.today(),
        f_actualizacion=date.today(),
        id_contacto=contacto_id,
        id_direccion=direccion_id
    )
    
    db.add(db_paciente)
    db.flush()
    
    # Agregar alergias si se proporcionan
    if paciente.alergias:
        for alergia_data in paciente.alergias:
            db_alergia = PacienteAlergia(
                id_paciente=db_paciente.id_paciente,
                **alergia_data.dict()
            )
            db.add(db_alergia)
    
    # Agregar padecimientos previos si se proporcionan
    if paciente.padecimientos_previos:
        for padecimiento_data in paciente.padecimientos_previos:
            db_padecimiento = PacientePadecimientoPrevio(
                id_paciente=db_paciente.id_paciente,
                **padecimiento_data.dict()
            )
            db.add(db_padecimiento)
    
    db.commit()
    db.refresh(db_paciente)
    
    return db_paciente


# ============================================
# LEER/BUSCAR PACIENTES
# ============================================

def get_paciente_by_id(db: Session, paciente_id: int) -> Optional[Paciente]:
    """
    Obtiene un paciente por su ID con todos sus datos relacionados
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        
    Returns:
        Paciente con todas sus relaciones o None
    """
    return db.query(Paciente).filter(Paciente.id_paciente == paciente_id).first()


def get_paciente_by_clave(db: Session, clave: str) -> Optional[Paciente]:
    """
    Obtiene un paciente por su clave única
    
    Args:
        db: Sesión de base de datos
        clave: Clave del paciente (ej: PAC-000123)
        
    Returns:
        Paciente o None
    """
    return db.query(Paciente).filter(Paciente.clave == clave).first()


def search_pacientes(
    db: Session,
    query: str,
    activos_solo: bool = True,
    skip: int = 0,
    limit: int = 100
) -> List[Paciente]:
    """
    Búsqueda rápida de pacientes por nombre o clave
    RNF-2: Debe tardar menos de 2 segundos
    
    Args:
        db: Sesión de base de datos
        query: Texto a buscar (nombre o clave)
        activos_solo: Si True, solo pacientes activos
        skip: Registros a saltar (paginación)
        limit: Límite de registros
        
    Returns:
        Lista de pacientes que coinciden con la búsqueda
        
    Example:
        # Buscar "Juan"
        pacientes = search_pacientes(db, "Juan")
        
        # Buscar por clave
        pacientes = search_pacientes(db, "PAC-000123")
    """
    db_query = db.query(Paciente)
    
    # Filtrar por activos
    if activos_solo:
        db_query = db_query.filter(Paciente.estado == True)
    
    # Búsqueda por nombre o clave
    if query:
        search_filter = or_(
            Paciente.nombres.ilike(f"%{query}%"),
            Paciente.a_paterno.ilike(f"%{query}%"),
            Paciente.a_materno.ilike(f"%{query}%"),
            Paciente.clave.ilike(f"%{query}%")
        )
        db_query = db_query.filter(search_filter)
    
    # Ordenar por nombre
    db_query = db_query.order_by(Paciente.nombres, Paciente.a_paterno)
    
    return db_query.offset(skip).limit(limit).all()


def get_all_pacientes(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    activos_solo: bool = True
) -> List[Paciente]:
    """
    Obtiene todos los pacientes (con paginación)
    
    Args:
        db: Sesión de base de datos
        skip: Registros a saltar
        limit: Límite de registros
        activos_solo: Si True, solo pacientes activos
        
    Returns:
        Lista de pacientes
    """
    query = db.query(Paciente)
    
    if activos_solo:
        query = query.filter(Paciente.estado == True)
    
    return query.order_by(Paciente.f_creacion.desc()).offset(skip).limit(limit).all()


def count_pacientes(db: Session, activos_solo: bool = True) -> int:
    """
    Cuenta el total de pacientes
    
    Args:
        db: Sesión de base de datos
        activos_solo: Si True, solo pacientes activos
        
    Returns:
        Número total de pacientes
    """
    query = db.query(func.count(Paciente.id_paciente))
    
    if activos_solo:
        query = query.filter(Paciente.estado == True)
    
    return query.scalar()


# ============================================
# ACTUALIZAR PACIENTE
# ============================================

def update_paciente(
    db: Session,
    paciente_id: int,
    paciente_update: PacienteUpdate
) -> Optional[Paciente]:
    """
    Actualiza los datos demográficos de un paciente
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        paciente_update: Datos a actualizar
        
    Returns:
        Paciente actualizado o None si no existe
        
    Example:
        paciente_actualizado = update_paciente(
            db,
            1,
            PacienteUpdate(nombres="Juan Carlos")
        )
    """
    db_paciente = db.query(Paciente).filter(Paciente.id_paciente == paciente_id).with_for_update().first()
    
    if not db_paciente:
        return None
    
    # Actualizar solo los campos proporcionados
    update_data = paciente_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_paciente, field, value)
    
    # Actualizar fecha de modificación
    db_paciente.f_actualizacion = date.today()
    
    db.commit()
    db.refresh(db_paciente)
    
    return db_paciente


def update_paciente_contacto(
    db: Session,
    paciente_id: int,
    contacto_data: ContactoCreate
) -> Optional[Paciente]:
    """
    Actualiza o crea el contacto de un paciente
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        contacto_data: Datos del contacto
        
    Returns:
        Paciente actualizado
    """
    db_paciente = db.query(Paciente).filter(Paciente.id_paciente == paciente_id).with_for_update().first()
    
    if not db_paciente:
        return None
    
    # Si ya tiene contacto, actualizarlo
    if db_paciente.id_contacto:
        db_contacto = db.query(Contacto).filter(Contacto.id_contacto == db_paciente.id_contacto).first()
        if db_contacto:
            for field, value in contacto_data.dict().items():
                setattr(db_contacto, field, value)
    else:
        # Crear nuevo contacto
        db_contacto = Contacto(**contacto_data.dict())
        db.add(db_contacto)
        db.flush()
        db_paciente.id_contacto = db_contacto.id_contacto
    
    db_paciente.f_actualizacion = date.today()
    db.commit()
    db.refresh(db_paciente)
    
    return db_paciente


def update_paciente_direccion(
    db: Session,
    paciente_id: int,
    direccion_data: DireccionCreate
) -> Optional[Paciente]:
    """
    Actualiza o crea la dirección de un paciente
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        direccion_data: Datos de la dirección
        
    Returns:
        Paciente actualizado
    """
    db_paciente = db.query(Paciente).filter(Paciente.id_paciente == paciente_id).first()
    
    if not db_paciente:
        return None
    
    # Si ya tiene dirección, actualizarla
    if db_paciente.id_direccion:
        db_direccion = db.query(Direccion).filter(Direccion.id_direccion == db_paciente.id_direccion).first()
        if db_direccion:
            for field, value in direccion_data.dict().items():
                setattr(db_direccion, field, value)
    else:
        # Crear nueva dirección
        db_direccion = Direccion(**direccion_data.dict())
        db.add(db_direccion)
        db.flush()
        db_paciente.id_direccion = db_direccion.id_direccion
    
    db_paciente.f_actualizacion = date.today()
    db.commit()
    db.refresh(db_paciente)
    
    return db_paciente


# ============================================
# ARCHIVAR/DESACTIVAR PACIENTE
# ============================================

def archive_paciente(db: Session, paciente_id: int) -> Optional[Paciente]:
    """
    Marca un paciente como inactivo (archivado)
    No elimina los datos, solo cambia el estado
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        
    Returns:
        Paciente archivado o None
        
    Example:
        # Archivar paciente que ya no acude a la clínica
        paciente_archivado = archive_paciente(db, 1)
    """
    db_paciente = db.query(Paciente).filter(Paciente.id_paciente == paciente_id).first()
    
    if not db_paciente:
        return None
    
    db_paciente.estado = False
    db_paciente.f_actualizacion = date.today()
    
    db.commit()
    db.refresh(db_paciente)
    
    return db_paciente


def unarchive_paciente(db: Session, paciente_id: int) -> Optional[Paciente]:
    """
    Reactiva un paciente archivado
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        
    Returns:
        Paciente reactivado o None
    """
    db_paciente = db.query(Paciente).filter(Paciente.id_paciente == paciente_id).first()
    
    if not db_paciente:
        return None
    
    db_paciente.estado = True
    db_paciente.f_actualizacion = date.today()
    
    db.commit()
    db.refresh(db_paciente)
    
    return db_paciente


# ============================================
# GESTIÓN DE ALERGIAS Y PADECIMIENTOS
# ============================================

def add_alergia_paciente(
    db: Session,
    paciente_id: int,
    alergia: str,
    reaccion: Optional[str] = None
) -> PacienteAlergia:
    """
    Agrega una alergia a un paciente
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        alergia: Nombre de la alergia
        reaccion: Descripción de la reacción
        
    Returns:
        Alergia creada
    """
    db_alergia = PacienteAlergia(
        id_paciente=paciente_id,
        alergia=alergia,
        reaccion=reaccion
    )
    
    db.add(db_alergia)
    db.commit()
    db.refresh(db_alergia)
    
    return db_alergia


def remove_alergia_paciente(db: Session, alergia_id: int) -> bool:
    """
    Elimina una alergia de un paciente
    
    Args:
        db: Sesión de base de datos
        alergia_id: ID de la alergia
        
    Returns:
        True si se eliminó, False si no existía
    """
    db_alergia = db.query(PacienteAlergia).filter(PacienteAlergia.id_pac_alergia == alergia_id).first()
    
    if not db_alergia:
        return False
    
    db.delete(db_alergia)
    db.commit()
    
    return True


# ============================================
# ESTADÍSTICAS
# ============================================

def get_pacientes_stats(db: Session) -> dict:
    """
    Obtiene estadísticas de pacientes
    
    Returns:
        Diccionario con estadísticas
    """
    total = db.query(func.count(Paciente.id_paciente)).scalar()
    activos = db.query(func.count(Paciente.id_paciente)).filter(Paciente.estado == True).scalar()
    inactivos = total - activos
    
    return {
        "total_pacientes": total,
        "pacientes_activos": activos,
        "pacientes_inactivos": inactivos
    }