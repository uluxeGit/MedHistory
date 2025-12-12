"""
Funciones de seguridad
Manejo de contraseñas y tokens JWT
"""

from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from app.config import settings

# Contexto para hashing de contraseñas con bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ============================================
# FUNCIONES PARA CONTRASEÑAS
# ============================================

def hash_password(password: str) -> str:
    """
    Hashea una contraseña usando bcrypt
    
    Args:
        password: Contraseña en texto plano
        
    Returns:
        Contraseña hasheada
        
    Example:
        >>> hash_password("MiPassword123")
        '$2b$12$...'
    """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifica si una contraseña coincide con su hash
    
    Args:
        plain_password: Contraseña en texto plano
        hashed_password: Hash almacenado en la BD
        
    Returns:
        True si coinciden, False si no
        
    Example:
        >>> verify_password("MiPassword123", hashed)
        True
    """
    return pwd_context.verify(plain_password, hashed_password)


# ============================================
# FUNCIONES PARA JWT (JSON Web Tokens)
# ============================================

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Crea un token JWT de acceso
    
    Args:
        data: Datos a codificar en el token (ej: {"sub": email, "id": id_medico})
        expires_delta: Tiempo de expiración personalizado (opcional)
        
    Returns:
        Token JWT codificado
        
    Example:
        >>> token = create_access_token({"sub": "medico@hospital.com", "id": 1})
        'eyJhbGciOiJIUzI1NiIs...'
    """
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    
    return encoded_jwt


def decode_access_token(token: str) -> Optional[dict]:
    """
    Decodifica y valida un token JWT
    
    Args:
        token: Token JWT a decodificar
        
    Returns:
        Datos decodificados del token o None si es inválido
        
    Example:
        >>> decode_access_token(token)
        {'sub': 'medico@hospital.com', 'id': 1, 'exp': 1234567890}
    """
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except JWTError:
        return None


def create_refresh_token(data: dict) -> str:
    """
    Crea un token de refresco (refresh token) con mayor duración
    
    Args:
        data: Datos a codificar
        
    Returns:
        Token JWT de refresco
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(days=7)  # 7 días
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


# ============================================
# FUNCIONES DE VALIDACIÓN
# ============================================

def validate_password_strength(password: str) -> tuple[bool, str]:
    """
    Valida la fortaleza de una contraseña
    
    Args:
        password: Contraseña a validar
        
    Returns:
        Tupla (es_valida, mensaje)
        
    Example:
        >>> validate_password_strength("abc123")
        (False, "La contraseña debe tener al menos 8 caracteres")
    """
    if len(password) < 8:
        return False, "La contraseña debe tener al menos 8 caracteres"
    
    if not any(c.isupper() for c in password):
        return False, "La contraseña debe contener al menos una mayúscula"
    
    if not any(c.islower() for c in password):
        return False, "La contraseña debe contener al menos una minúscula"
    
    if not any(c.isdigit() for c in password):
        return False, "La contraseña debe contener al menos un número"
    
    # Opcional: verificar caracteres especiales
    # special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    # if not any(c in special_chars for c in password):
    #     return False, "La contraseña debe contener al menos un carácter especial"
    
    return True, "Contraseña válida"

get_password_hash = hash_password