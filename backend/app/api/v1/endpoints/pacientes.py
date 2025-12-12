"""
Endpoints de Pacientes
RF-2: Módulo de Pacientes (CRUD)
RNF-2: Rendimiento (Búsqueda < 2 segundos)
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user_from_token
from app.schemas import (
    PacienteCreate,
    PacienteUpdate,
    PacienteResponse,
    PacienteListResponse,
    ContactoCreate,
    DireccionCreate
)
from app.crud import (
    create_paciente,
    get_paciente_by_id,
    get_paciente_by_clave,
    search_pacientes,
    get_all_pacientes,
    count_pacientes,
    update_paciente,
    update_paciente_contacto,
    update_paciente_direccion,
    archive_paciente,
    unarchive_paciente,
    get_pacientes_stats
)
from app.models import Medico

router = APIRouter()


# ============================================
# CREAR PACIENTE
# ============================================

@router.post(
    "/",
    response_model=PacienteResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear nuevo paciente"
)
def crear_paciente(
    paciente: PacienteCreate,
    db: Session = Depends(get_db),
    current_user: Medico = Depends(get_current_user_from_token)
):
    """
    Crea un nuevo paciente en el sistema
    
    **Acceso:** Todos los usuarios autenticados (médicos y administrativos)
    
    **Ejemplo:**
    ```json
    {
        "nombres": "Juan Carlos",
        "a_paterno": "Pérez",
        "a_materno": "García",
        "fecha_nacimiento": "1990-05-15",
        "genero": "Masculino",
        "contacto": {
            "telefono_principal": "6461234567",
            "email": "juan@email.com"
        },
        "direccion": {
            "calle": "Av. Reforma",
            "numero_exterior": "123",
            "colonia": "Centro",
            "municipio": "Ensenada",
            "estado": "Baja California",
            "codigo_postal": "22800"
        }
    }
    ```
    
    **Respuesta:** Paciente creado con clave única generada automáticamente
    """
    nuevo_paciente = create_paciente(db, paciente)
    return nuevo_paciente


# ============================================
# BUSCAR PACIENTES
# ============================================

@router.get(
    "/search",
    response_model=List[PacienteListResponse],
    summary="Buscar pacientes"
)
def buscar_pacientes(
    q: str = Query(..., min_length=2, description="Texto a buscar (nombre o clave)"),
    activos_solo: bool = Query(True, description="Solo pacientes activos"),
    skip: int = Query(0, ge=0, description="Registros a saltar"),
    limit: int = Query(100, ge=1, le=1000, description="Límite de registros"),
    db: Session = Depends(get_db),
    current_user: Medico = Depends(get_current_user_from_token)
):
    """
    Búsqueda rápida de pacientes por nombre o clave
    
    **Acceso:** Todos los usuarios autenticados
    
    **RNF-2:** Debe completarse en menos de 2 segundos
    
    **Parámetros de consulta:**
    - `q`: Texto a buscar (mínimo 2 caracteres)
    - `activos_solo`: Si True, solo muestra pacientes activos
    - `skip`: Para paginación
    - `limit`: Máximo de resultados (1-1000)
    
    **Ejemplos:**
    ```
    GET /api/v1/pacientes/search?q=Juan
    GET /api/v1/pacientes/search?q=PAC-000123
    GET /api/v1/pacientes/search?q=Pérez&skip=0&limit=50
    ```
    """
    pacientes = search_pacientes(db, q, activos_solo, skip, limit)
    return pacientes


# ============================================
# LISTAR TODOS LOS PACIENTES
# ============================================

@router.get(
    "/",
    response_model=List[PacienteListResponse],
    summary="Listar todos los pacientes"
)
def listar_pacientes(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    activos_solo: bool = Query(True),
    db: Session = Depends(get_db),
    current_user: Medico = Depends(get_current_user_from_token)
):
    """
    Lista todos los pacientes del sistema (con paginación)
    
    **Acceso:** Todos los usuarios autenticados
    
    **Nota:** Para búsquedas específicas, usa `/search`
    """
    pacientes = get_all_pacientes(db, skip, limit, activos_solo)
    return pacientes


# ============================================
# OBTENER PACIENTE POR ID
# ============================================

@router.get(
    "/{paciente_id}",
    response_model=PacienteResponse,
    summary="Obtener paciente por ID"
)
def obtener_paciente(
    paciente_id: int,
    db: Session = Depends(get_db),
    current_user: Medico = Depends(get_current_user_from_token)
):
    """
    Obtiene el perfil completo de un paciente
    
    **Acceso:** Todos los usuarios autenticados
    
    **Incluye:**
    - Datos demográficos
    - Contacto
    - Dirección
    - Alergias
    - Padecimientos previos
    
    **Nota:** Los historiales clínicos se obtienen en otro endpoint
    """
    paciente = get_paciente_by_id(db, paciente_id)
    
    if not paciente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Paciente no encontrado"
        )
    
    return paciente


# ============================================
# OBTENER PACIENTE POR CLAVE
# ============================================

@router.get(
    "/clave/{clave}",
    response_model=PacienteResponse,
    summary="Obtener paciente por clave"
)
def obtener_paciente_por_clave(
    clave: str,
    db: Session = Depends(get_db),
    current_user: Medico = Depends(get_current_user_from_token)
):
    """
    Obtiene un paciente por su clave única
    
    **Ejemplo:** `/api/v1/pacientes/clave/PAC-000123`
    """
    paciente = get_paciente_by_clave(db, clave)
    
    if not paciente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Paciente con clave {clave} no encontrado"
        )
    
    return paciente


# ============================================
# ACTUALIZAR PACIENTE
# ============================================

@router.put(
    "/{paciente_id}",
    response_model=PacienteResponse,
    summary="Actualizar datos del paciente"
)
def actualizar_paciente(
    paciente_id: int,
    paciente_update: PacienteUpdate,
    db: Session = Depends(get_db),
    current_user: Medico = Depends(get_current_user_from_token)
):
    """
    Actualiza los datos demográficos de un paciente
    
    **Acceso:** Todos los usuarios autenticados
    
    **Ejemplo:**
    ```json
    {
        "nombres": "Juan Carlos",
        "genero": "Masculino"
    }
    ```
    
    **Nota:** Solo actualiza los campos proporcionados
    """
    paciente = update_paciente(db, paciente_id, paciente_update)
    
    if not paciente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Paciente no encontrado"
        )
    
    return paciente


# ============================================
# ACTUALIZAR CONTACTO
# ============================================

@router.put(
    "/{paciente_id}/contacto",
    response_model=PacienteResponse,
    summary="Actualizar contacto del paciente"
)
def actualizar_contacto(
    paciente_id: int,
    contacto: ContactoCreate,
    db: Session = Depends(get_db),
    current_user: Medico = Depends(get_current_user_from_token)
):
    """
    Actualiza la información de contacto de un paciente
    
    **Ejemplo:**
    ```json
    {
        "telefono_principal": "6461234567",
        "telefono_secundario": "6469876543",
        "email": "nuevo@email.com"
    }
    ```
    """
    paciente = update_paciente_contacto(db, paciente_id, contacto)
    
    if not paciente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Paciente no encontrado"
        )
    
    return paciente


# ============================================
# ACTUALIZAR DIRECCIÓN
# ============================================

@router.put(
    "/{paciente_id}/direccion",
    response_model=PacienteResponse,
    summary="Actualizar dirección del paciente"
)
def actualizar_direccion(
    paciente_id: int,
    direccion: DireccionCreate,
    db: Session = Depends(get_db),
    current_user: Medico = Depends(get_current_user_from_token)
):
    """
    Actualiza la dirección de un paciente
    
    **Ejemplo:**
    ```json
    {
        "calle": "Av. Nueva",
        "numero_exterior": "456",
        "colonia": "Moderna",
        "municipio": "Ensenada",
        "estado": "Baja California",
        "codigo_postal": "22830"
    }
    ```
    """
    paciente = update_paciente_direccion(db, paciente_id, direccion)
    
    if not paciente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Paciente no encontrado"
        )
    
    return paciente


# ============================================
# ARCHIVAR PACIENTE
# ============================================

@router.patch(
    "/{paciente_id}/archivar",
    response_model=PacienteResponse,
    summary="Archivar paciente"
)
def archivar_paciente(
    paciente_id: int,
    db: Session = Depends(get_db),
    current_user: Medico = Depends(get_current_user_from_token)
):
    """
    Marca un paciente como inactivo (archivado)
    
    **Acceso:** Todos los usuarios autenticados
    
    **Nota:** No elimina los datos, solo cambia el estado a inactivo.
    Útil para pacientes que ya no acuden a la clínica.
    """
    paciente = archive_paciente(db, paciente_id)
    
    if not paciente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Paciente no encontrado"
        )
    
    return paciente


# ============================================
# DESARCHIVAR PACIENTE
# ============================================

@router.patch(
    "/{paciente_id}/desarchivar",
    response_model=PacienteResponse,
    summary="Desarchivar paciente"
)
def desarchivar_paciente(
    paciente_id: int,
    db: Session = Depends(get_db),
    current_user: Medico = Depends(get_current_user_from_token)
):
    """
    Reactiva un paciente archivado
    """
    paciente = unarchive_paciente(db, paciente_id)
    
    if not paciente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Paciente no encontrado"
        )
    
    return paciente


# ============================================
# ESTADÍSTICAS
# ============================================

@router.get(
    "/stats/general",
    summary="Estadísticas de pacientes"
)
def obtener_estadisticas(
    db: Session = Depends(get_db),
    current_user: Medico = Depends(get_current_user_from_token)
):
    """
    Obtiene estadísticas generales de pacientes
    
    **Respuesta:**
    ```json
    {
        "total_pacientes": 150,
        "pacientes_activos": 145,
        "pacientes_inactivos": 5
    }
    ```
    """
    stats = get_pacientes_stats(db)
    return stats