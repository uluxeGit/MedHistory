"""
Endpoints de Autenticación
RF-1: Gestión de Usuarios y Roles
RNF-1: Seguridad (Login seguro)
"""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user_from_token
from app.schemas import (
    MedicoLogin,
    MedicoLoginResponse,
    MedicoCreate,
    MedicoResponse,
    MedicoChangePassword,
    Token
)
from app.crud.auth import (
    authenticate_user,
    create_user,
    change_user_password,
    get_user_by_email
)
from app.utils.security import create_access_token
from app.models import Medico

router = APIRouter()


# ============================================
# LOGIN
# ============================================

@router.post("/login", response_model=MedicoLoginResponse, summary="Login de usuarios")
def login(
    credentials: MedicoLogin,
    db: Session = Depends(get_db)
):
    """
    Endpoint de login para médicos y administrativos
    """
    print(f"DEBUG: Intentando login con email: {credentials.email}")
    
    # Autenticar usuario
    user = authenticate_user(db, credentials.email, credentials.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Crear token de acceso
    access_token = create_access_token(
        data={"sub": user.email, "id": user.id_medico}
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "medico": user  # FastAPI convertirá automáticamente el modelo a dict
    }


@router.post("/login/form", response_model=Token, summary="Login con formulario OAuth2")
def login_form(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """
    Endpoint de login alternativo usando formulario OAuth2
    """
    user = authenticate_user(db, form_data.username, form_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(
        data={"sub": user.email, "id": user.id_medico}
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# ============================================
# INFORMACIÓN DEL USUARIO ACTUAL
# ============================================

@router.get("/me", response_model=MedicoResponse, summary="Obtener información del usuario actual")
def get_current_user_info(
    current_user: Medico = Depends(get_current_user_from_token)
):
    """
    Obtiene la información del usuario autenticado
    """
    return {
        "id": current_user.id_medico,
        "nombres": current_user.nombres,
        "ap_pat": current_user.ap_pat,
        "ap_mat": current_user.ap_mat if hasattr(current_user, 'ap_mat') else None,
        "email": current_user.email,
        "ced_prof": current_user.ced_prof if hasattr(current_user, 'ced_prof') else None,
        "especialidad": current_user.especialidad if hasattr(current_user, 'especialidad') else None,
        "rol": current_user.rol.nombre_rol if hasattr(current_user, 'rol') and current_user.rol else None,
        "estado": current_user.estado if hasattr(current_user, 'estado') else True
    }


# ============================================
# REGISTRO DE USUARIOS
# ============================================

@router.post("/register", response_model=MedicoResponse, summary="Registrar nuevo usuario", status_code=status.HTTP_201_CREATED)
def register_user(
    user_data: MedicoCreate,
    db: Session = Depends(get_db)
):
    """
    Registra un nuevo usuario (médico o administrativo)
    """
    # Verificar si el usuario ya existe
    existing_user = get_user_by_email(db, user_data.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El email ya está registrado"
        )
    
    # Crear nuevo usuario
    new_user = create_user(db, user_data)
    
    return {
        "id": new_user.id_medico,
        "nombres": new_user.nombres,
        "ap_pat": new_user.ap_pat,
        "ap_mat": new_user.ap_mat if hasattr(new_user, 'ap_mat') else None,
        "email": new_user.email,
        "ced_prof": new_user.ced_prof if hasattr(new_user, 'ced_prof') else None,
        "especialidad": new_user.especialidad if hasattr(new_user, 'especialidad') else None,
        "rol": new_user.rol.nombre_rol if hasattr(new_user, 'rol') and new_user.rol else None,
        "estado": new_user.estado if hasattr(new_user, 'estado') else True
    }


# ============================================
# CAMBIAR CONTRASEÑA
# ============================================

@router.put("/change-password", summary="Cambiar contraseña")
def change_password(
    password_data: MedicoChangePassword,
    current_user: Medico = Depends(get_current_user_from_token),
    db: Session = Depends(get_db)
):
    """
    Cambia la contraseña del usuario autenticado
    """
    success, message = change_user_password(
        db,
        current_user.id_medico,
        password_data.current_password,
        password_data.new_password
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=message
        )
    
    return {"message": message}


# ============================================
# LOGOUT
# ============================================

@router.post("/logout", summary="Cerrar sesión")
def logout(current_user: Medico = Depends(get_current_user_from_token)):
    """
    Endpoint de logout
    El cliente debe eliminar el token del localStorage
    """
    return {
        "message": f"Sesión cerrada correctamente para {current_user.email}",
        "user": current_user.nombres
    }