"""
Endpoints de Historiales Clínicos
RF-3: Módulo de Historial Clínico
RNF-1: Seguridad (Solo médicos pueden acceder)
RNF-2: Rendimiento (Apertura casi instantánea)
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query, Body
from sqlalchemy.orm import Session
from app.api.deps import get_db, require_medico_role
from app.schemas import HistorialClinicoResponse
from app.crud import (
    create_historial_completo,
    get_historial_by_id,
    get_historial_paciente,
    get_ultima_consulta,
    count_consultas_paciente,
    get_historial_con_detalles,
    update_historial_entrada,
    get_estadisticas_medico,
    get_consultas_recientes,
    paciente_tiene_historial,
    get_paciente_by_id
)
from app.models import Medico

router = APIRouter()


# ============================================
# CREAR ENTRADA DE HISTORIAL
# ============================================

@router.post(
    "/paciente/{paciente_id}",
    response_model=HistorialClinicoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear nueva entrada en historial clínico"
)
def crear_entrada_historial(
    paciente_id: int,
    entrada_data: dict = Body(
        ...,
        example={
            "motivo": "Dolor de cabeza intenso de 3 días de evolución",
            "notas": "Paciente refiere dolor pulsátil en región temporal bilateral.\nDiagnóstico: Cefalea tensional",
            "tratamiento": "1. Paracetamol 500mg c/8hrs x 3 días\n2. Reposo",
            "tipo_servicio": "Consulta Externa"
        }
    ),
    db: Session = Depends(get_db),
    current_user: Medico = Depends(require_medico_role)
):
    """
    Crea una nueva entrada en el historial clínico de un paciente
    
    **Acceso:** SOLO MÉDICOS (RF-1)
    
    **Proceso:**
    1. Verifica que el paciente existe
    2. Genera fecha y hora automáticamente
    3. Guarda motivo, notas del médico y tratamiento
    4. Asocia la entrada con el médico que la creó
    
    **Campos requeridos:**
    - `motivo`: Motivo de la consulta
    - `notas`: Notas del médico (síntomas, diagnóstico, observaciones)
    - `tratamiento`: Prescripción/tratamiento a seguir
    
    **Campos opcionales:**
    - `tipo_servicio`: Tipo de consulta (default: "Consulta Externa")
    
    **Ejemplo completo:**
    ```json
    {
        "motivo": "Dolor abdominal agudo",
        "notas": "Paciente refiere dolor en cuadrante superior derecho.\nInició hace 6 horas.\nNo náuseas ni vómito.\n\nExploración física:\n- Abdomen blando\n- Doloroso a la palpación profunda\n- Murphy negativo\n\nDiagnóstico: Gastritis aguda",
        "tratamiento": "1. Omeprazol 20mg cada 12 horas por 14 días\n2. Dieta blanda\n3. Evitar irritantes\n4. Regresar si síntomas empeoran",
        "tipo_servicio": "Consulta de Urgencias"
    }
    ```
    """
    # Verificar que el paciente existe
    paciente = get_paciente_by_id(db, paciente_id)
    if not paciente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Paciente no encontrado"
        )
    
    # Verificar que el paciente esté activo
    if not paciente.estado:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No se puede agregar historial a un paciente inactivo"
        )
    
    # Crear entrada
    historial = create_historial_completo(
        db,
        paciente_id=paciente_id,
        medico_id=current_user.id_medico,
        entrada_data=entrada_data
    )
    
    return historial


# ============================================
# OBTENER HISTORIAL DE UN PACIENTE
# ============================================

@router.get(
    "/paciente/{paciente_id}",
    response_model=List[dict],
    summary="Obtener historial completo de un paciente"
)
def obtener_historial_paciente(
    paciente_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    current_user: Medico = Depends(require_medico_role)
):
    """
    Obtiene el historial clínico completo de un paciente
    
    **Acceso:** SOLO MÉDICOS (RF-1, RNF-1)
    
    **RNF-2:** Debe ser casi instantánea
    
    **Ordenamiento:** Cronológico descendente (más reciente primero)
    
    **Incluye por cada consulta:**
    - ID de la consulta
    - Fecha y hora
    - Nombre del médico que atendió
    - Tipo de servicio
    - Motivo de la consulta
    - Notas del médico
    - Tratamiento prescrito
    
    **Ejemplo de respuesta:**
    ```json
    [
        {
            "id_historial_clinico": 1,
            "fecha_hora": "2024-11-27T10:30:00",
            "medico_nombre": "Dr. Juan Pérez",
            "tipo_servicio": "Consulta Externa",
            "motivo": "Dolor de cabeza",
            "notas": "Paciente refiere...",
            "tratamiento": "Paracetamol 500mg..."
        }
    ]
    ```
    """
    # Verificar que el paciente existe
    paciente = get_paciente_by_id(db, paciente_id)
    if not paciente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Paciente no encontrado"
        )
    
    # Obtener historial con detalles
    historial = get_historial_con_detalles(db, paciente_id)
    
    # Aplicar paginación
    return historial[skip:skip+limit]


# ============================================
# OBTENER UNA ENTRADA ESPECÍFICA
# ============================================

@router.get(
    "/{historial_id}",
    response_model=HistorialClinicoResponse,
    summary="Obtener una entrada específica del historial"
)
def obtener_entrada_historial(
    historial_id: int,
    db: Session = Depends(get_db),
    current_user: Medico = Depends(require_medico_role)
):
    """
    Obtiene los detalles de una entrada específica del historial
    
    **Acceso:** SOLO MÉDICOS
    """
    historial = get_historial_by_id(db, historial_id)
    
    if not historial:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Entrada de historial no encontrada"
        )
    
    return historial


# ============================================
# ÚLTIMA CONSULTA DE UN PACIENTE
# ============================================

@router.get(
    "/paciente/{paciente_id}/ultima",
    summary="Obtener última consulta de un paciente"
)
def obtener_ultima_consulta_paciente(
    paciente_id: int,
    db: Session = Depends(get_db),
    current_user: Medico = Depends(require_medico_role)
):
    """
    Obtiene la última consulta registrada de un paciente
    
    **Acceso:** SOLO MÉDICOS
    
    **Útil para:**
    - Ver rápidamente la última atención
    - Dashboard/resumen del paciente
    """
    ultima = get_ultima_consulta(db, paciente_id)
    
    if not ultima:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Este paciente no tiene consultas registradas"
        )
    
    return ultima


# ============================================
# ACTUALIZAR ENTRADA DE HISTORIAL
# ============================================

@router.put(
    "/{historial_id}",
    response_model=HistorialClinicoResponse,
    summary="Actualizar una entrada del historial"
)
def actualizar_entrada_historial(
    historial_id: int,
    entrada_data: dict = Body(...),
    db: Session = Depends(get_db),
    current_user: Medico = Depends(require_medico_role)
):
    """
    Actualiza una entrada existente del historial clínico
    
    **Acceso:** SOLO MÉDICOS
    
    **IMPORTANTE:** 
    - Esta acción queda registrada (se agrega nota de edición)
    - Se guarda el ID del médico que hizo la modificación
    - Se registra fecha y hora de la edición
    
    **Ejemplo:**
    ```json
    {
        "motivo": "Dolor de cabeza (actualizado)",
        "notas": "Notas actualizadas...",
        "tratamiento": "Tratamiento modificado..."
    }
    ```
    
    **Nota para producción:** 
    Considera implementar un sistema de auditoría más robusto
    que mantenga un log completo de cambios.
    """
    historial = update_historial_entrada(
        db,
        historial_id,
        entrada_data,
        current_user.id_medico
    )
    
    if not historial:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Entrada de historial no encontrada"
        )
    
    return historial


# ============================================
# CONTAR CONSULTAS DE UN PACIENTE
# ============================================

@router.get(
    "/paciente/{paciente_id}/count",
    summary="Contar consultas de un paciente"
)
def contar_consultas(
    paciente_id: int,
    db: Session = Depends(get_db),
    current_user: Medico = Depends(require_medico_role)
):
    """
    Cuenta el total de consultas de un paciente
    
    **Acceso:** SOLO MÉDICOS
    
    **Respuesta:**
    ```json
    {
        "paciente_id": 1,
        "total_consultas": 15
    }
    ```
    """
    total = count_consultas_paciente(db, paciente_id)
    
    return {
        "paciente_id": paciente_id,
        "total_consultas": total
    }


# ============================================
# VERIFICAR SI PACIENTE TIENE HISTORIAL
# ============================================

@router.get(
    "/paciente/{paciente_id}/existe",
    summary="Verificar si paciente tiene historial"
)
def verificar_historial_existe(
    paciente_id: int,
    db: Session = Depends(get_db),
    current_user: Medico = Depends(require_medico_role)
):
    """
    Verifica si un paciente tiene al menos una consulta registrada
    
    **Acceso:** SOLO MÉDICOS
    
    **Útil para:**
    - Mostrar diferentes opciones en la UI
    - Validaciones antes de ciertas acciones
    """
    tiene_historial = paciente_tiene_historial(db, paciente_id)
    
    return {
        "paciente_id": paciente_id,
        "tiene_historial": tiene_historial
    }


# ============================================
# ESTADÍSTICAS Y REPORTES
# ============================================

@router.get(
    "/stats/medico/me",
    summary="Estadísticas del médico actual"
)
def obtener_mis_estadisticas(
    db: Session = Depends(get_db),
    current_user: Medico = Depends(require_medico_role)
):
    """
    Obtiene estadísticas del médico autenticado
    
    **Acceso:** SOLO MÉDICOS
    
    **Incluye:**
    - Total de consultas realizadas
    - Número de pacientes atendidos
    
    **Respuesta:**
    ```json
    {
        "total_consultas": 150,
        "pacientes_atendidos": 45
    }
    ```
    """
    stats = get_estadisticas_medico(db, current_user.id_medico)
    return stats


@router.get(
    "/stats/recientes",
    summary="Consultas recientes del sistema"
)
def obtener_consultas_recientes(
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db),
    current_user: Medico = Depends(require_medico_role)
):
    """
    Obtiene las consultas más recientes del sistema
    
    **Acceso:** SOLO MÉDICOS
    
    **Útil para:** Dashboard general de la clínica
    """
    consultas = get_consultas_recientes(db, limit)
    return consultas