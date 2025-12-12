# backend/app/api/deps.py
"""
Dependencias compartidas para la API
Se reutilizan en todos los endpoints
"""

from typing import Generator
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.models import Medico
from app.utils import get_current_active_user
from app.crud import user_can_access_clinical_data


# ============================================
# DEPENDENCIA DE BASE DE DATOS
# ============================================

def get_db() -> Generator:
    """
    Dependencia para obtener la sesión de base de datos
    Se cierra automáticamente después de cada request
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ============================================
# DEPENDENCIAS DE AUTENTICACIÓN
# ============================================

async def get_current_user_from_token(
    current_user: Medico = Depends(get_current_active_user)
) -> Medico:
    """
    Obtiene el usuario actual desde el token JWT
    Se usa en todos los endpoints protegidos
    """
    return current_user


# ============================================
# DEPENDENCIAS DE AUTORIZACIÓN
# ============================================

async def require_medico_role(
    current_user: Medico = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Medico:
    """
    Verifica que el usuario sea médico
    Solo los médicos pueden acceder a datos clínicos
    
    Raises:
        HTTPException 403: Si no es médico
    """
    if not user_can_access_clinical_data(db, current_user.id_medico):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acceso denegado. Solo médicos pueden acceder a esta información."
        )
    return current_user


async def require_admin_role(
    current_user: Medico = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Medico:
    """
    Verifica que el usuario sea administrativo
    
    Raises:
        HTTPException 403: Si no es administrativo
    """
    from app.crud import user_is_admin
    
    if not user_is_admin(db, current_user.id_medico):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acceso denegado. Se requiere rol administrativo."
        )
    return current_user