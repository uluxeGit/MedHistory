# backend/app/utils/dependencies.py
"""
Dependencias de FastAPI
Funciones que se usan con Depends() en los endpoints
"""

from typing import Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import JWTError
from app.db.database import get_db
from app.models import Medico
from app.utils.security import decode_access_token
from app.schemas import TokenData

# OAuth2 scheme para autenticación con Bearer token
# tokenUrl es la ruta donde se obtiene el token (endpoint de login)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


# ============================================
# DEPENDENCIAS DE AUTENTICACIÓN
# ============================================

async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> Medico:
    """
    Obtiene el usuario actual desde el token JWT
    Se usa como dependencia en endpoints protegidos
    
    Args:
        token: Token JWT del header Authorization
        db: Sesión de base de datos
        
    Returns:
        Objeto Medico del usuario autenticado
        
    Raises:
        HTTPException 401: Si el token es inválido o el usuario no existe
        
    Example:
        @router.get("/me")
        def get_me(current_user: Medico = Depends(get_current_user)):
            return current_user
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudieron validar las credenciales",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    # Decodificar el token
    payload = decode_access_token(token)
    if payload is None:
        raise credentials_exception
    
    # Extraer el email del token
    email: str = payload.get("sub")
    if email is None:
        raise credentials_exception
    
    # Buscar el médico en la base de datos
    medico = db.query(Medico).filter(Medico.email == email).first()
    if medico is None:
        raise credentials_exception
    
    return medico


async def get_current_active_user(
    current_user: Medico = Depends(get_current_user)
) -> Medico:
    """
    Verifica que el usuario actual esté activo
    
    Args:
        current_user: Usuario obtenido del token
        
    Returns:
        Usuario activo
        
    Raises:
        HTTPException 400: Si el usuario está inactivo
        
    Example:
        @router.get("/protected")
        def protected_route(user: Medico = Depends(get_current_active_user)):
            return {"message": "Usuario activo"}
    """
    if not current_user.estado:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Usuario inactivo"
        )
    return current_user


# ============================================
# DEPENDENCIAS DE PERMISOS/ROLES
# ============================================

def require_role(required_role: str):
    """
    Factory de dependencias para requerir un rol específico
    
    Args:
        required_role: Nombre del rol requerido
        
    Returns:
        Función de dependencia
        
    Example:
        @router.post("/admin-only")
        def admin_route(user: Medico = Depends(require_role("Administrador"))):
            return {"message": "Solo administradores"}
    """
    async def role_checker(current_user: Medico = Depends(get_current_active_user)):
        if not current_user.rol or current_user.rol.nombre_rol != required_role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Permiso denegado. Se requiere rol: {required_role}"
            )
        return current_user
    
    return role_checker


async def is_admin(current_user: Medico = Depends(get_current_active_user)) -> Medico:
    """
    Verifica que el usuario sea administrador
    
    Example:
        @router.delete("/usuarios/{id}")
        def delete_user(id: int, user: Medico = Depends(is_admin)):
            # Solo administradores pueden ejecutar esto
            pass
    """
    if not current_user.rol or current_user.rol.nombre_rol != "Administrador":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Permiso denegado. Se requiere rol de Administrador"
        )
    return current_user


# ============================================
# DEPENDENCIAS OPCIONALES
# ============================================

async def get_current_user_optional(
    token: Optional[str] = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> Optional[Medico]:
    """
    Obtiene el usuario actual si hay token, None si no
    Útil para endpoints públicos que cambian comportamiento si hay usuario
    
    Example:
        @router.get("/public")
        def public_route(user: Optional[Medico] = Depends(get_current_user_optional)):
            if user:
                return {"message": f"Hola {user.nombres}"}
            return {"message": "Hola invitado"}
    """
    if not token:
        return None
    
    try:
        payload = decode_access_token(token)
        if payload is None:
            return None
        
        email: str = payload.get("sub")
        if email is None:
            return None
        
        medico = db.query(Medico).filter(Medico.email == email).first()
        return medico
    except Exception:
        return None


# ============================================
# DEPENDENCIAS DE PAGINACIÓN
# ============================================

class PaginationParams:
    """
    Parámetros de paginación reutilizables
    
    Example:
        @router.get("/items")
        def get_items(
            pagination: PaginationParams = Depends(),
            db: Session = Depends(get_db)
        ):
            items = db.query(Item).offset(pagination.skip).limit(pagination.limit).all()
            return items
    """
    def __init__(
        self,
        skip: int = 0,
        limit: int = 100
    ):
        self.skip = max(0, skip)  # No permitir valores negativos
        self.limit = min(max(1, limit), 1000)  # Entre 1 y 1000


# ============================================
# DEPENDENCIAS DE BÚSQUEDA
# ============================================

class SearchParams:
    """
    Parámetros de búsqueda comunes
    
    Example:
        @router.get("/search")
        def search(
            search: SearchParams = Depends(),
            db: Session = Depends(get_db)
        ):
            query = db.query(Item)
            if search.q:
                query = query.filter(Item.name.ilike(f"%{search.q}%"))
            return query.all()
    """
    def __init__(
        self,
        q: Optional[str] = None,  # Query de búsqueda
        skip: int = 0,
        limit: int = 100
    ):
        self.q = q
        self.skip = max(0, skip)
        self.limit = min(max(1, limit), 1000)