from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional, List
from datetime import date

##------------------------------------------------##
#    Schemas para datos del paciente               #
##------------------------------------------------## 

class FichaIndentificacionBase(BaseModel):
    """Esquema base para la ficha de identificación del paciente."""
    nacionalidad: Optional[str] = None
    religion: Optional[str] = None
    escolaridad: Optional[str] = None
    estado_civil: Optional[str] = None
    lugar_origen: Optional[str] = None
    lugar_residencia: Optional[str] = None
    ponderacion: Optional[int] = None

class FichaIndentificacionCreate(FichaIndentificacionBase):
    """Esquema para crear una ficha de identificación del paciente."""
    pass

class FichaIdentificacionResponse(FichaIndentificacionBase):
    """Esquema de respuesta para la ficha de identificación del paciente."""
    id_ficha_ident: int

    class Config:
        from_attributes = True

class ContactoBase(BaseModel):
    """Esquema base para los datos de contacto del paciente."""
    telefono_principal: str = Field(..., min_length=10, max_length=20)
    telefono_secundario: Optional[str] = Field(None, min_length=10, max_length=20)
    email: Optional[str] = Field(None, max_length=255)

    @field_validator('email')
    def validate_email(cls, v):
        if v and '@' not in v:
            raise ValueError('El correo electrónico no es válido')
        return v
    
class ContactoCreate(ContactoBase):
    """Esquema para crear datos de contacto del paciente."""
    pass

class ContactoResponse(ContactoBase):
    """Esquema de respuesta para los datos de contacto del paciente."""
    id_contacto: int

    class Config:
        from_attributes = True

class DireccionBase(BaseModel):
    """Schema base para Dirección"""
    calle: str = Field(..., max_length=255)
    numero_exterior: str = Field(..., max_length=50)
    numero_interior: Optional[str] = Field(None, max_length=50)
    colonia: str = Field(..., max_length=150)
    municipio: str = Field(..., max_length=150)
    estado: str = Field(..., max_length=100)
    codigo_postal: str = Field(..., min_length=5, max_length=10)
    pais: str = Field(default="México", max_length=100)

class DireccionCreate(DireccionBase):
    """Schema para crear Dirección"""
    pass

class DireccionResponse(DireccionBase):
    """Schema de respuesta para Dirección"""
    id_direccion: int

    class Config:
        from_attributes = True

class PacienteAlergiaBase(BaseModel):
    """Esquema base para alergias del paciente."""
    alergia: str = Field(..., max_length=255)
    reaccion: Optional[str] = Field(None, max_length=255)

class PacienteAlergiaCreate(PacienteAlergiaBase):
    """Esquema para crear una alergia del paciente."""
    pass

class PacienteAlergiaResponse(PacienteAlergiaBase):
    """Esquema de respuesta para alergias del paciente."""
    id_pac_alergia: int
    id_paciente: int
    
    class Config:
        from_attributes = True

class PacientePadecimientoPrevioBase(BaseModel):
    """Schema base para Padecimientos Previos"""
    padecimiento: str = Field(..., max_length=255)
    fecha_aprox: Optional[date] = None

class PacientePadecimientoPrevioCreate(PacientePadecimientoPrevioBase):
    """Schema para crear Padecimiento Previo"""
    pass

class PacientePadecimientoPrevioResponse(PacientePadecimientoPrevioBase):
    """Schema de respuesta para Padecimiento Previo"""
    id_pac_padec: int
    id_paciente: int
    
    class Config:
        from_attributes = True


##------------------------------------------------##
#    Schemas principles del paciente               #
##------------------------------------------------## 

class PacienteBase(BaseModel):
    """Schema base para Paciente"""
    nombres: str = Field(..., min_length=2, max_length=100)
    a_paterno: str = Field(..., min_length=2, max_length=100)
    a_materno: Optional[str] = Field(None, max_length=100)
    fecha_nacimiento: Optional[date] = None
    genero: Optional[str] = Field(None, max_length=50)
    
    @field_validator('genero')
    def validate_genero(cls, v):
        if v and v not in ['Masculino', 'Femenino', 'Otro']:
            raise ValueError('Género debe ser: Masculino, Femenino u Otro')
        return v

class PacienteCreate(PacienteBase):
    """
    Schema para crear un Paciente
    Incluye datos opcionales relacionados
    """
    # Datos opcionales 1-a-1
    contacto: Optional[ContactoCreate] = None
    direccion: Optional[DireccionCreate] = None
    ficha_identificacion: Optional[FichaIndentificacionCreate] = None
    
    # Datos opcionales 1-a-N
    alergias: Optional[List[PacienteAlergiaCreate]] = []
    padecimientos_previos: Optional[List[PacientePadecimientoPrevioCreate]] = []

class PacienteUpdate(BaseModel):
    """Schema para actualizar Paciente (todos los campos opcionales)"""
    nombres: Optional[str] = Field(None, min_length=2, max_length=100)
    a_paterno: Optional[str] = Field(None, min_length=2, max_length=100)
    a_materno: Optional[str] = Field(None, max_length=100)
    fecha_nacimiento: Optional[date] = None
    genero: Optional[str] = Field(None, max_length=50)
    estado: Optional[bool] = None

class PacienteResponse(PacienteBase):
    """
    Schema de respuesta para Paciente
    Incluye todos los datos relacionados
    """
    id_paciente: int
    clave: Optional[str] = None
    estado: bool
    f_creacion: Optional[date] = None
    f_actualizacion: Optional[date] = None
    
    # Relaciones 1-a-1 (opcional)
    contacto: Optional[ContactoResponse] = None
    direccion: Optional[DireccionResponse] = None
    ficha_identificacion: Optional[FichaIdentificacionResponse] = None
    
    # Relaciones 1-a-N (opcional)
    alergias: List[PacienteAlergiaResponse] = []
    padecimientos_previos: List[PacientePadecimientoPrevioResponse] = []
    
    class Config:
        from_attributes = True

class PacienteListResponse(PacienteBase):
    """
    Schema simplificado para listar pacientes
    Sin incluir todas las relaciones (más rápido)
    """
    id_paciente: int
    clave: Optional[str] = None
    estado: bool
    
    # Solo incluir contacto básico
    contacto: Optional[ContactoResponse] = None
    
    class Config:
        from_attributes = True


##------------------------------------------------##
#    Schemas de utilidad                           #
##------------------------------------------------## 

class PacienteSearchParams(BaseModel):
    """Parámetros de búsqueda de pacientes"""
    nombres: Optional[str] = None
    a_paterno: Optional[str] = None
    clave: Optional[str] = None
    estado: Optional[bool] = True
    skip: int = Field(default=0, ge=0)
    limit: int = Field(default=100, ge=1, le=1000)

class PacienteStats(BaseModel):
    """Estadísticas de pacientes"""
    total_pacientes: int
    pacientes_activos: int
    pacientes_inactivos: int
    pacientes_hombres: int
    pacientes_mujeres: int
