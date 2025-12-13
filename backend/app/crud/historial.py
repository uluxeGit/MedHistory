# backend/app/crud/historial.py
"""
CRUD para Historial Clínico
RF-3: Módulo de Historial Clínico
RNF-2: Rendimiento (Apertura de historial casi instantánea)
"""

from typing import Optional, List
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import desc
from datetime import datetime
from app import models, schemas
from app.models import HistorialClinico


# ============================================
# CREAR ENTRADA DE HISTORIAL
# ============================================

def create_historial_completo(db: Session, paciente_id: int, medico_id: int, entrada_data: dict):
    try:
        # A) Crear Padecimiento_actual
        pad_data = entrada_data.get("padecimiento_actual", {})
        db_pad = models.PadecimientoActual(
            padecimiento_actual=pad_data.get("padecimiento_actual"),
            ponderacion=pad_data.get("ponderacion", 0)
        )
        db.add(db_pad)
        db.flush() # Obtenemos id_pad_act

        # B) Crear Interrogatorio_aparatos
        int_data = entrada_data.get("interrogatorio_aparatos", {})
        db_int = models.InterrogatorioAparatos(**int_data) # Mapea todos los campos TEXT
        db.add(db_int)
        db.flush() # Obtenemos id_int_aparat_sist

        # C) Crear Exploracion_fisica
        exp_data = entrada_data.get("exploracion_fisica", {})
        db_exp = models.ExploracionFisica(**exp_data)
        db.add(db_exp)
        db.flush() # Obtenemos id_exp_fisica

        # D) Crear Analisis_caso
        ana_data = entrada_data.get("analisis_caso", {})
        db_ana = models.AnalisisCaso(analisis_caso=ana_data.get("analisis_caso"))
        db.add(db_ana)
        db.flush() # Obtenemos id_analisis_caso

        # E) Crear Historiales_clinicos vinculando todo
        db_historial = models.HistorialClinico(
            id_paciente=paciente_id,
            id_medico=medico_id,
            fecha_hora=datetime.now(),
            tipo_servicio=entrada_data.get("tipo_servicio"),
            tipo_interrogatorio=entrada_data.get("tipo_interrogatorio"),
            id_pad_act=db_pad.id_pad_act,
            id_int_aparat_sist=db_int.id_int_aparat_sist,
            id_exp_fisica=db_exp.id_exp_fisica,
            id_analisis_caso=db_ana.id_analisis_caso
        )
        
        db.add(db_historial)
        db.commit() # Guarda las 5 tablas de una sola vez
        db.refresh(db_historial)
        return db_historial

    except Exception as e:
        db.rollback()
        raise e

# ============================================
# LEER/VISUALIZAR HISTORIAL
# ============================================

def get_historial_by_id(db: Session, historial_id: int) -> Optional[HistorialClinico]:
    """
    Obtiene una entrada específica del historial
    
    Args:
        db: Sesión de base de datos
        historial_id: ID de la entrada del historial
        
    Returns:
        Entrada del historial o None
    """
    return db.query(HistorialClinico).filter(
        HistorialClinico.id_historial_clinico == historial_id
    ).first()


def get_historial_paciente(
    db: Session,
    paciente_id: int,
    skip: int = 0,
    limit: int = 100
) -> List[HistorialClinico]:
    """
    Obtiene el historial completo de un paciente
    Ordenado cronológicamente (más reciente primero)
    RNF-2: Debe ser casi instantáneo
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        skip: Registros a saltar (paginación)
        limit: Límite de registros
        
    Returns:
        Lista de entradas del historial ordenadas por fecha (más reciente primero)
        
    Example:
        # Obtener historial completo de un paciente
        historial = get_historial_paciente(db, paciente_id=1)
        
        # La entrada más reciente
        ultima_consulta = historial[0] if historial else None
    """
    return db.query(HistorialClinico)\
        .filter(HistorialClinico.id_paciente == paciente_id)\
        .order_by(desc(HistorialClinico.fecha_hora))\
        .offset(skip)\
        .limit(limit)\
        .all()


def get_ultima_consulta(db: Session, paciente_id: int) -> Optional[HistorialClinico]:
    """
    Obtiene la última consulta de un paciente
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        
    Returns:
        Última entrada del historial o None
    """
    return db.query(HistorialClinico)\
        .filter(HistorialClinico.id_paciente == paciente_id)\
        .order_by(desc(HistorialClinico.fecha_hora))\
        .first()


def count_consultas_paciente(db: Session, paciente_id: int) -> int:
    """
    Cuenta el total de consultas de un paciente
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        
    Returns:
        Número total de consultas
    """
    return db.query(HistorialClinico)\
        .filter(HistorialClinico.id_paciente == paciente_id)\
        .count()


def get_historial_con_detalles(db: Session, paciente_id: int) -> List[HistorialClinico]:
    """
    CORREGIDO: Carga las relaciones de forma eficiente
    """
    return db.query(HistorialClinico)\
        .filter(HistorialClinico.id_paciente == paciente_id)\
        .options(
            joinedload(HistorialClinico.paciente),
            joinedload(HistorialClinico.medico),
            joinedload(HistorialClinico.padecimiento_actual),
            joinedload(HistorialClinico.analisis_caso)
        )\
        .order_by(desc(HistorialClinico.fecha_hora))\
        .all()


# ============================================
# ACTUALIZAR ENTRADA DE HISTORIAL
# ============================================

def update_historial_entrada(
    db: Session,
    historial_id: int,
    entrada_data: dict,
    medico_id: int
) -> Optional[HistorialClinico]:
    """
    Actualiza una entrada del historial
    IMPORTANTE: Registra quién hizo la modificación
    
    Args:
        db: Sesión de base de datos
        historial_id: ID de la entrada a actualizar
        entrada_data: Nuevos datos
        medico_id: ID del médico que hace la modificación
        
    Returns:
        Entrada actualizada o None
        
    Note:
        Para el MVP, permite editar. En producción, considera:
        - Agregar un campo de "editado_por" y "fecha_edicion"
        - Mantener un log de cambios
        - Agregar nota de auditoría
    """
    db_historial = db.query(HistorialClinico).filter(
        HistorialClinico.id_historial_clinico == historial_id
    ).with_for_update().first()
    
    if not db_historial:
        db.rollback()
        return None
    
    # Verificar que el médico actual puede editar
    # (podría ser el mismo que creó la entrada o un administrador)
    
    # Actualizar el padecimiento actual
    if db_historial.padecimiento_actual:
        texto_completo = f"MOTIVO: {entrada_data.get('motivo', '')}\n\n"
        texto_completo += f"NOTAS DEL MÉDICO:\n{entrada_data.get('notas', '')}\n\n"
        texto_completo += f"TRATAMIENTO:\n{entrada_data.get('tratamiento', '')}\n\n"
        texto_completo += f"[EDITADO por médico ID: {medico_id} el {datetime.now().strftime('%Y-%m-%d %H:%M')}]"
        
        db_historial.padecimiento_actual.padecimiento_actual = texto_completo
    
    # Actualizar tipo de servicio si se proporciona
    if 'tipo_servicio' in entrada_data:
        db_historial.tipo_servicio = entrada_data['tipo_servicio']
    
    db.commit()
    db.refresh(db_historial)
    
    return db_historial


# ============================================
# ESTADÍSTICAS Y REPORTES
# ============================================

def get_estadisticas_medico(db: Session, medico_id: int) -> dict:
    """
    Obtiene estadísticas de un médico
    
    Args:
        db: Sesión de base de datos
        medico_id: ID del médico
        
    Returns:
        Diccionario con estadísticas
    """
    total_consultas = db.query(HistorialClinico)\
        .filter(HistorialClinico.id_medico == medico_id)\
        .count()
    
    pacientes_atendidos = db.query(HistorialClinico.id_paciente)\
        .filter(HistorialClinico.id_medico == medico_id)\
        .distinct()\
        .count()
    
    return {
        "total_consultas": total_consultas,
        "pacientes_atendidos": pacientes_atendidos
    }


def get_consultas_recientes(db: Session, limit: int = 10) -> List[HistorialClinico]:
    """
    CORREGIDO: Devuelve objetos completos para que Pydantic los procese
    """
    return db.query(HistorialClinico)\
        .options(
            joinedload(HistorialClinico.paciente),
            joinedload(HistorialClinico.medico),
            joinedload(HistorialClinico.analisis_caso)
        )\
        .order_by(desc(HistorialClinico.fecha_hora))\
        .limit(limit)\
        .all()


# ============================================
# VERIFICACIONES
# ============================================

def paciente_tiene_historial(db: Session, paciente_id: int) -> bool:
    """
    Verifica si un paciente tiene al menos una consulta registrada
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        
    Returns:
        True si tiene historial, False si no
    """
    count = db.query(HistorialClinico)\
        .filter(HistorialClinico.id_paciente == paciente_id)\
        .count()
    
    return count > 0