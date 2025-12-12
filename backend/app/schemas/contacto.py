from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
import re


##------------------------------------------------##
#    Schemas de contacto                           #
##------------------------------------------------## 

class ContactoBase(BaseModel):
    """Schema base para Contacto"""
    telefono_principal: str = Field(..., min_length=10, max_length=20)
    telefono_secundario: Optional[str] = Field(None, min_length=10, max_length=20)
    email: Optional[EmailStr] = Field(None, max_length=255)
    
    @field_validator('telefono_principal', 'telefono_secundario')
    def validate_telefono_mexico(cls, v):
        """
        Valida formato de teléfono mexicano
        Acepta: 6461234567, 646-123-4567, (646) 123-4567, +52 646 123 4567
        """
        if not v:
            return v
        
        # Remover espacios, guiones y paréntesis
        telefono_limpio = re.sub(r'[\s\-\(\)\+]', '', v)
        
        # Verificar que solo contenga dígitos
        if not telefono_limpio.isdigit():
            raise ValueError('El teléfono debe contener solo números')
        
        # Remover código de país si existe (+52)
        if telefono_limpio.startswith('52') and len(telefono_limpio) == 12:
            telefono_limpio = telefono_limpio[2:]
        
        # Validar longitud (10 dígitos en México)
        if len(telefono_limpio) != 10:
            raise ValueError('El teléfono debe tener 10 dígitos')
        
        # Formatear: 646-123-4567
        return f"{telefono_limpio[:3]}-{telefono_limpio[3:6]}-{telefono_limpio[6:]}"


class ContactoCreate(ContactoBase):
    """Schema para crear Contacto"""
    pass


class ContactoUpdate(BaseModel):
    """Schema para actualizar Contacto (todos opcionales)"""
    telefono_principal: Optional[str] = Field(None, min_length=10, max_length=20)
    telefono_secundario: Optional[str] = Field(None, min_length=10, max_length=20)
    email: Optional[EmailStr] = None
    
    @field_validator('telefono_principal', 'telefono_secundario')
    def validate_telefono_mexico(cls, v):
        """Validación de teléfono para actualización"""
        if not v:
            return v
        
        telefono_limpio = re.sub(r'[\s\-\(\)\+]', '', v)
        
        if not telefono_limpio.isdigit():
            raise ValueError('El teléfono debe contener solo números')
        
        if telefono_limpio.startswith('52') and len(telefono_limpio) == 12:
            telefono_limpio = telefono_limpio[2:]
        
        if len(telefono_limpio) != 10:
            raise ValueError('El teléfono debe tener 10 dígitos')
        
        return f"{telefono_limpio[:3]}-{telefono_limpio[3:6]}-{telefono_limpio[6:]}"


class ContactoResponse(ContactoBase):
    """Schema de respuesta para Contacto"""
    id_contacto: int
    
    class Config:
        from_attributes = True


##------------------------------------------------##
#    Schemas de direccion                          #
##------------------------------------------------## 
class DireccionBase(BaseModel):
    """Schema base para Dirección"""
    calle: str = Field(..., min_length=3, max_length=255)
    numero_exterior: str = Field(..., max_length=50)
    numero_interior: Optional[str] = Field(None, max_length=50)
    colonia: str = Field(..., min_length=3, max_length=150)
    municipio: str = Field(..., min_length=3, max_length=150)
    estado: str = Field(..., min_length=4, max_length=100)
    codigo_postal: str = Field(..., min_length=5, max_length=10)
    pais: str = Field(default="México", max_length=100)
    
    @field_validator('codigo_postal')
    def validate_codigo_postal_mexico(cls, v):
        """
        Valida código postal mexicano (5 dígitos)
        """
        if not v:
            return v
        
        # Remover espacios y guiones
        cp_limpio = v.strip().replace('-', '').replace(' ', '')
        
        # Verificar que solo contenga dígitos
        if not cp_limpio.isdigit():
            raise ValueError('El código postal debe contener solo números')
        
        # Verificar longitud (5 dígitos en México)
        if len(cp_limpio) != 5:
            raise ValueError('El código postal debe tener 5 dígitos')
        
        return cp_limpio
    
    @field_validator('estado')
    def validate_estado_mexico(cls, v):
        """Valida que el estado sea válido en México"""
        estados_mexico = [
            'Aguascalientes', 'Baja California', 'Baja California Sur',
            'Campeche', 'Chiapas', 'Chihuahua', 'Ciudad de México',
            'Coahuila', 'Colima', 'Durango', 'Guanajuato', 'Guerrero',
            'Hidalgo', 'Jalisco', 'México', 'Michoacán', 'Morelos',
            'Nayarit', 'Nuevo León', 'Oaxaca', 'Puebla', 'Querétaro',
            'Quintana Roo', 'San Luis Potosí', 'Sinaloa', 'Sonora',
            'Tabasco', 'Tamaulipas', 'Tlaxcala', 'Veracruz',
            'Yucatán', 'Zacatecas'
        ]
        
        if v and v not in estados_mexico:
            raise ValueError(
                f'Estado inválido. Debe ser uno de: {", ".join(estados_mexico)}'
            )
        
        return v
    
    @field_validator('calle', 'colonia', 'municipio')
    def capitalize_fields(cls, v):
        """Capitaliza la primera letra de cada palabra"""
        if v:
            return v.strip().title()
        return v


class DireccionCreate(DireccionBase):
    """Schema para crear Dirección"""
    pass


class DireccionUpdate(BaseModel):
    """Schema para actualizar Dirección (todos opcionales)"""
    calle: Optional[str] = Field(None, min_length=3, max_length=255)
    numero_exterior: Optional[str] = Field(None, max_length=50)
    numero_interior: Optional[str] = Field(None, max_length=50)
    colonia: Optional[str] = Field(None, min_length=3, max_length=150)
    municipio: Optional[str] = Field(None, min_length=3, max_length=150)
    estado: Optional[str] = Field(None, min_length=4, max_length=100)
    codigo_postal: Optional[str] = Field(None, min_length=5, max_length=10)
    pais: Optional[str] = Field(None, max_length=100)
    
    @field_validator('codigo_postal')
    def validate_codigo_postal_mexico(cls, v):
        if not v:
            return v
        
        cp_limpio = v.strip().replace('-', '').replace(' ', '')
        
        if not cp_limpio.isdigit():
            raise ValueError('El código postal debe contener solo números')
        
        if len(cp_limpio) != 5:
            raise ValueError('El código postal debe tener 5 dígitos')
        
        return cp_limpio
    
    @field_validator('calle', 'colonia', 'municipio')
    def capitalize_fields(cls, v):
        if v:
            return v.strip().title()
        return v


class DireccionResponse(DireccionBase):
    """Schema de respuesta para Dirección"""
    id_direccion: int
    
    class Config:
        from_attributes = True


##------------------------------------------------##
#    Schemas combinados                            #
##------------------------------------------------## 

class ContactoYDireccionCreate(BaseModel):
    """Schema para crear Contacto y Dirección juntos"""
    contacto: ContactoCreate
    direccion: DireccionCreate


class ContactoYDireccionResponse(BaseModel):
    """Schema de respuesta para Contacto y Dirección juntos"""
    contacto: ContactoResponse
    direccion: DireccionResponse


##------------------------------------------------##
#    Schemas de validacion y utilidad              #
##------------------------------------------------## 

class ValidarTelefonoRequest(BaseModel):
    """Request para validar un teléfono"""
    telefono: str


class ValidarTelefonoResponse(BaseModel):
    """Response de validación de teléfono"""
    valido: bool
    telefono_formateado: Optional[str] = None
    mensaje: str


class ValidarCodigoPostalRequest(BaseModel):
    """Request para validar código postal"""
    codigo_postal: str


class ValidarCodigoPostalResponse(BaseModel):
    """Response de validación de código postal"""
    valido: bool
    codigo_postal_formateado: Optional[str] = None
    estado: Optional[str] = None
    municipio: Optional[str] = None
    mensaje: str


class BuscarDireccionPorCP(BaseModel):
    """Schema para buscar información por código postal"""
    codigo_postal: str
    
    class Config:
        schema_extra = {
            "example": {
                "codigo_postal": "22800"
            }
        }


class InfoCodigoPostalResponse(BaseModel):
    """Información de un código postal"""
    codigo_postal: str
    estado: str
    municipio: str
    colonias: list[str]
    
    class Config:
        schema_extra = {
            "example": {
                "codigo_postal": "22800",
                "estado": "Baja California",
                "municipio": "Ensenada",
                "colonias": ["Centro", "Zona Centro", "Obrera"]
            }
        }


##------------------------------------------------##
#    Schemas de estadistica                        #
##------------------------------------------------## 

class ContactoStats(BaseModel):
    """Estadísticas de contactos"""
    total_contactos: int
    con_email: int
    sin_email: int
    con_telefono_secundario: int


class DireccionStats(BaseModel):
    """Estadísticas de direcciones"""
    total_direcciones: int
    por_estado: dict
    por_municipio: dict
    codigos_postales_mas_comunes: list
