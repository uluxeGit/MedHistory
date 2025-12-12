from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
from datetime import date


##------------------------------------------------##
#    Schemas para rol                              #
##------------------------------------------------## 

class RolBase(BaseModel):
    """Schema base para Rol"""
    nombre_rol: str = Field(..., max_length=100)
    descripcion: Optional[str] = None


class RolCreate(RolBase):
    """Schema para crear Rol"""
    pass


class RolResponse(RolBase):
    """Schema de respuesta para Rol"""
    id_rol: int
    
    class Config:
        from_attributes = True

##------------------------------------------------##
#    Schemas principales para medico               #
##------------------------------------------------## 

class MedicoBase(BaseModel):
    """Schema base para Médico"""
    nombres: str = Field(..., min_length=2, max_length=100)
    ap_pat: str = Field(..., min_length=2, max_length=100)
    ap_mat: Optional[str] = Field(None, max_length=100)
    ced_prof: str = Field(..., min_length=5, max_length=100)
    especialidad: Optional[str] = Field(None, max_length=100)
    email: EmailStr = Field(..., max_length=255)
    
    @field_validator('ced_prof')
    def validate_cedula(cls, v):
        """Valida que la cédula profesional no contenga espacios"""
        if v and ' ' in v:
            raise ValueError('La cédula profesional no debe contener espacios')
        return v.strip()


class MedicoCreate(MedicoBase):
    """
    Schema para crear un Médico (Registro)
    Incluye la contraseña en texto plano (se hasheará en el backend)
    """
    password: str = Field(..., min_length=8, max_length=100)
    id_rol: Optional[int] = None
    
    @field_validator('password')
    def validate_password(cls, v):
        """
        Valida que la contraseña tenga al menos:
        - 8 caracteres
        - 1 mayúscula
        - 1 número
        """
        if len(v) < 8:
            raise ValueError('La contraseña debe tener al menos 8 caracteres')
        if not any(c.isupper() for c in v):
            raise ValueError('La contraseña debe contener al menos una mayúscula')
        if not any(c.isdigit() for c in v):
            raise ValueError('La contraseña debe contener al menos un número')
        return v


class MedicoUpdate(BaseModel):
    """
    Schema para actualizar Médico
    Todos los campos son opcionales
    """
    nombres: Optional[str] = Field(None, min_length=2, max_length=100)
    ap_pat: Optional[str] = Field(None, min_length=2, max_length=100)
    ap_mat: Optional[str] = Field(None, max_length=100)
    especialidad: Optional[str] = Field(None, max_length=100)
    email: Optional[EmailStr] = None
    estado: Optional[bool] = None


class MedicoChangePassword(BaseModel):
    """Schema para cambiar contraseña"""
    password_actual: str = Field(..., min_length=8)
    password_nueva: str = Field(..., min_length=8, max_length=100)
    password_confirmacion: str = Field(..., min_length=8, max_length=100)
    
    @field_validator('password_confirmacion')
    def passwords_match(cls, v, values):
        """Valida que las contraseñas coincidan"""
        if 'password_nueva' in values and v != values['password_nueva']:
            raise ValueError('Las contraseñas no coinciden')
        return v
    
    @field_validator('password_nueva')
    def validate_new_password(cls, v, values):
        """Valida la nueva contraseña"""
        if 'password_actual' in values and v == values['password_actual']:
            raise ValueError('La nueva contraseña debe ser diferente a la actual')
        if len(v) < 8:
            raise ValueError('La contraseña debe tener al menos 8 caracteres')
        if not any(c.isupper() for c in v):
            raise ValueError('La contraseña debe contener al menos una mayúscula')
        if not any(c.isdigit() for c in v):
            raise ValueError('La contraseña debe contener al menos un número')
        return v


class MedicoResponse(MedicoBase):
    """
    Schema de respuesta para Médico
    NO incluye la contraseña hasheada por seguridad
    """
    id_medico: int
    fecha_registro: Optional[date] = None
    estado: bool
    
    # Relación con Rol (opcional)
    rol: Optional[RolResponse] = None
    
    class Config:
        from_attributes = True


class MedicoListResponse(BaseModel):
    """
    Schema simplificado para listar médicos
    Sin incluir relaciones (más rápido)
    """
    id_medico: int
    nombres: str
    ap_pat: str
    ap_mat: Optional[str] = None
    especialidad: Optional[str] = None
    email: str
    estado: bool
    
    class Config:
        from_attributes = True

##------------------------------------------------##
#    Schemas para autentificacion en login         #
##------------------------------------------------## 

class MedicoLogin(BaseModel):
    """Schema para login (autenticación)"""
    email: EmailStr
    password: str = Field(..., min_length=8)


class MedicoLoginResponse(BaseModel):
    """Schema de respuesta después del login exitoso"""
    access_token: str
    token_type: str = "bearer"
    medico: MedicoResponse


class Token(BaseModel):
    """Schema para el token de autenticación"""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Datos contenidos en el token JWT"""
    email: Optional[str] = None
    id_medico: Optional[int] = None

##------------------------------------------------##
#    Schemas de utilidad para medico               #
##------------------------------------------------## 

class MedicoSearchParams(BaseModel):
    """Parámetros de búsqueda de médicos"""
    nombres: Optional[str] = None
    ap_pat: Optional[str] = None
    especialidad: Optional[str] = None
    email: Optional[str] = None
    estado: Optional[bool] = True
    skip: int = Field(default=0, ge=0)
    limit: int = Field(default=100, ge=1, le=1000)


class MedicoStats(BaseModel):
    """Estadísticas de médicos"""
    total_medicos: int
    medicos_activos: int
    medicos_inactivos: int
    medicos_por_especialidad: dict


class MedicoProfileUpdate(BaseModel):
    """Schema para que el médico actualice su propio perfil"""
    nombres: Optional[str] = Field(None, min_length=2, max_length=100)
    ap_pat: Optional[str] = Field(None, min_length=2, max_length=100)
    ap_mat: Optional[str] = Field(None, max_length=100)
    especialidad: Optional[str] = Field(None, max_length=100)
    email: Optional[EmailStr] = None