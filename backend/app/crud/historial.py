# backend/app/crud/historial.py
"""
CRUD para Historial Clínico
RF-3: Módulo de Historial Clínico
RNF-2: Rendimiento (Apertura de historial casi instantánea)
"""

from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import desc
from datetime import datetime
from app.models import (
    HistorialClinico,
    PadecimientoActual,
    Medico,
    Paciente
)


# ============================================
# CREAR ENTRADA DE HISTORIAL
# ============================================

def create_historial_entrada(
    db: Session,
    paciente_id: int,
    medico_id: int,
    motivo_consulta: str,
    notas_medico: str,
    prescripcion: Optional[str] = None,
    tipo_servicio: str = "Consulta Externa"
) -> HistorialClinico:
    """
    Crea una nueva entrada en el historial clínico de un paciente
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        medico_id: ID del médico que atiende
        motivo_consulta: Motivo de la consulta
        notas_medico: Notas y diagnóstico del médico
        prescripcion: Tratamiento/medicamentos prescritos
        tipo_servicio: Tipo de servicio (ej: "Consulta Externa")
        
    Returns:
        Entrada de historial creada
        
    Example:
        nueva_entrada = create_historial_entrada(
            db,
            paciente_id=1,
            medico_id=2,
            motivo_consulta="Dolor de cabeza intenso",
            notas_medico="Paciente refiere dolor pulsátil...",
            prescripcion="Paracetamol 500mg cada 8 horas"
        )
    """
    # Crear el padecimiento actual
    db_padecimiento = PadecimientoActual(
        padecimiento_actual=motivo_consulta
    )
    db.add(db_padecimiento)
    db.flush()  # Para obtener el ID
    
    # Crear la entrada del historial
    db_historial = HistorialClinico(
        id_paciente=paciente_id,
        id_medico=medico_id,
        fecha_hora=datetime.now(),
        tipo_servicio=tipo_servicio,
        id_pad_act=db_padecimiento.id_pad_act
    )
    
    db.add(db_historial)
    db.flush()
    
    # Aquí podrías agregar las notas y prescripción en campos adicionales
    # Por ahora, se pueden agregar en el padecimiento_actual o crear
    # un modelo separado para notas médicas si lo prefieres
    
    db.commit()
    db.refresh(db_historial)
    
    return db_historial


def create_historial_completo(
    db: Session,
    paciente_id: int,
    medico_id: int,
    entrada_data: dict
) -> HistorialClinico:
    """
    Crea una entrada completa de historial con todos sus datos
    Versión simplificada para el MVP
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        medico_id: ID del médico
        entrada_data: Diccionario con los datos de la entrada
            - motivo: Motivo de la consulta
            - notas: Notas del médico (síntomas, diagnóstico, etc.)
            - tratamiento: Prescripción/tratamiento a seguir
            
    Returns:
        Historial creado
    """
    # Crear padecimiento actual (motivo + notas combinados)
    texto_completo = f"MOTIVO: {entrada_data.get('motivo', '')}\n\n"
    texto_completo += f"NOTAS DEL MÉDICO:\n{entrada_data.get('notas', '')}\n\n"
    texto_completo += f"TRATAMIENTO:\n{entrada_data.get('tratamiento', '')}"
    
    db_padecimiento = PadecimientoActual(
        padecimiento_actual=texto_completo
    )
    db.add(db_padecimiento)
    db.flush()
    
    # Crear historial
    db_historial = HistorialClinico(
        id_paciente=paciente_id,
        id_medico=medico_id,
        fecha_hora=datetime.now(),
        tipo_servicio=entrada_data.get('tipo_servicio', 'Consulta Externa'),
        id_pad_act=db_padecimiento.id_pad_act
    )
    
    db.add(db_historial)
    db.commit()
    db.refresh(db_historial)
    
    return db_historial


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


def get_historial_con_detalles(
    db: Session,
    paciente_id: int
) -> List[dict]:
    """
    Obtiene el historial con información del médico y detalles
    Optimizado para mostrar en la interfaz
    
    Args:
        db: Sesión de base de datos
        paciente_id: ID del paciente
        
    Returns:
        Lista de diccionarios con información completa
    """
    historiales = db.query(HistorialClinico)\
        .filter(HistorialClinico.id_paciente == paciente_id)\
        .order_by(desc(HistorialClinico.fecha_hora))\
        .all()
    
    resultado = []
    for hist in historiales:
        # Obtener información del médico
        medico_nombre = "Médico no disponible"
        if hist.medico:
            medico_nombre = f"Dr. {hist.medico.nombres} {hist.medico.ap_pat}"
        
        # Obtener el motivo/notas
        motivo = ""
        notas = ""
        tratamiento = ""
        
        if hist.padecimiento_actual:
            texto = hist.padecimiento_actual.padecimiento_actual or ""
            
            # Intentar extraer las partes (si se guardó con el formato)
            if "MOTIVO:" in texto:
                partes = texto.split("NOTAS DEL MÉDICO:")
                motivo = partes[0].replace("MOTIVO:", "").strip()
                
                if len(partes) > 1:
                    resto = partes[1].split("TRATAMIENTO:")
                    notas = resto[0].strip()
                    
                    if len(resto) > 1:
                        tratamiento = resto[1].strip()
            else:
                # Formato antiguo o sin estructura
                motivo = texto
        
        resultado.append({
            "id_historial_clinico": hist.id_historial_clinico,
            "fecha_hora": hist.fecha_hora,
            "medico_nombre": medico_nombre,
            "tipo_servicio": hist.tipo_servicio,
            "motivo": motivo,
            "notas": notas,
            "tratamiento": tratamiento
        })
    
    return resultado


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


def get_consultas_recientes(db: Session, limit: int = 10) -> List[dict]:
    """
    Obtiene las consultas más recientes del sistema
    Útil para dashboard
    
    Args:
        db: Sesión de base de datos
        limit: Número de consultas a retornar
        
    Returns:
        Lista de consultas recientes con información básica
    """
    consultas = db.query(HistorialClinico)\
        .order_by(desc(HistorialClinico.fecha_hora))\
        .limit(limit)\
        .all()
    
    resultado = []
    for consulta in consultas:
        paciente_nombre = "Paciente no disponible"
        if consulta.paciente:
            paciente_nombre = f"{consulta.paciente.nombres} {consulta.paciente.a_paterno}"
        
        medico_nombre = "Médico no disponible"
        if consulta.medico:
            medico_nombre = f"Dr. {consulta.medico.nombres} {consulta.medico.ap_pat}"
        
        resultado.append({
            "id_historial_clinico": consulta.id_historial_clinico,
            "fecha_hora": consulta.fecha_hora,
            "paciente_nombre": paciente_nombre,
            "medico_nombre": medico_nombre,
            "tipo_servicio": consulta.tipo_servicio
        })
    
    return resultado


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