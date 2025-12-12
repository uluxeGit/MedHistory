from pydantic import BaseModel, Field, field_validator
from typing import Optional


##------------------------------------------------##
#    Schemas para catálgo de diagnosticos          #
##------------------------------------------------## 

class CatDiagnosticoBase(BaseModel):
    """Schema base para Catálogo de Diagnósticos"""
    codigo_cie: Optional[str] = Field(None, max_length=20)
    nombre_diagnostico: str = Field(..., min_length=3, max_length=255)
    prob_clinicos: Optional[str] = Field(None, max_length=255)
    ponderacion: Optional[int] = Field(None, ge=0, le=100)
    
    @field_validator('codigo_cie')
    def validate_codigo_cie(cls, v):
        """Valida el formato del código CIE-10"""
        if v:
            v = v.strip().upper()
            # Formato básico: Letra + número (ej: K29, I10, E11.9)
            if not v[0].isalpha():
                raise ValueError('El código CIE-10 debe comenzar con una letra')
        return v


class CatDiagnosticoCreate(CatDiagnosticoBase):
    """Schema para crear un Diagnóstico en el catálogo"""
    pass


class CatDiagnosticoUpdate(BaseModel):
    """Schema para actualizar un Diagnóstico (todos opcionales)"""
    codigo_cie: Optional[str] = Field(None, max_length=20)
    nombre_diagnostico: Optional[str] = Field(None, min_length=3, max_length=255)
    prob_clinicos: Optional[str] = Field(None, max_length=255)
    ponderacion: Optional[int] = Field(None, ge=0, le=100)


class CatDiagnosticoResponse(CatDiagnosticoBase):
    """Schema de respuesta para Diagnóstico"""
    id_diagnostico_cat: int
    
    class Config:
        from_attributes = True


##------------------------------------------------##
#    Schemas para catalogo de tratamientos         #
##------------------------------------------------## 

class CatTratamientoBase(BaseModel):
    """Schema base para Catálogo de Tratamientos"""
    nombre_tratamiento: str = Field(..., min_length=3, max_length=255)
    descripcion: Optional[str] = None
    
    @field_validator('nombre_tratamiento')
    def capitalize_nombre(cls, v):
        """Capitaliza la primera letra del nombre"""
        return v.strip().capitalize() if v else v


class CatTratamientoCreate(CatTratamientoBase):
    """Schema para crear un Tratamiento en el catálogo"""
    pass


class CatTratamientoUpdate(BaseModel):
    """Schema para actualizar un Tratamiento (todos opcionales)"""
    nombre_tratamiento: Optional[str] = Field(None, min_length=3, max_length=255)
    descripcion: Optional[str] = None


class CatTratamientoResponse(CatTratamientoBase):
    """Schema de respuesta para Tratamiento"""
    id_tratamiento_cat: int
    
    class Config:
        from_attributes = True


##------------------------------------------------##
#    Schemas para examenes de laboratorio          #
##------------------------------------------------## 

class CatExamenLabBase(BaseModel):
    """Schema base para Catálogo de Exámenes de Laboratorio"""
    nombre_examen: str = Field(..., min_length=3, max_length=255)
    ponderacion_base: Optional[int] = Field(None, ge=0, le=100)
    
    @field_validator('nombre_examen')
    def capitalize_nombre(cls, v):
        """Capitaliza la primera letra del nombre"""
        return v.strip().capitalize() if v else v


class CatExamenLabCreate(CatExamenLabBase):
    """Schema para crear un Examen de Laboratorio en el catálogo"""
    pass


class CatExamenLabUpdate(BaseModel):
    """Schema para actualizar un Examen de Laboratorio (todos opcionales)"""
    nombre_examen: Optional[str] = Field(None, min_length=3, max_length=255)
    ponderacion_base: Optional[int] = Field(None, ge=0, le=100)


class CatExamenLabResponse(CatExamenLabBase):
    """Schema de respuesta para Examen de Laboratorio"""
    id_examen_cat: int
    
    class Config:
        from_attributes = True


##------------------------------------------------##
#    Schemas para catalogo de terapeuticas         #
##------------------------------------------------## 

class CatTerapeuticaBase(BaseModel):
    """Schema base para Catálogo de Terapéuticas"""
    terap_empleada: str = Field(..., min_length=3, max_length=255)
    
    @field_validator('terap_empleada')
    def capitalize_nombre(cls, v):
        """Capitaliza la primera letra del nombre"""
        return v.strip().capitalize() if v else v


class CatTerapeuticaCreate(CatTerapeuticaBase):
    """Schema para crear una Terapéutica en el catálogo"""
    pass


class CatTerapeuticaUpdate(BaseModel):
    """Schema para actualizar una Terapéutica (todos opcionales)"""
    terap_empleada: Optional[str] = Field(None, min_length=3, max_length=255)


class CatTerapeuticaResponse(CatTerapeuticaBase):
    """Schema de respuesta para Terapéutica"""
    id_terapeutica_cat: int
    
    class Config:
        from_attributes = True


##------------------------------------------------##
#    Schemas para búsqueda y utilidad              #
##------------------------------------------------## 

class CatalogoSearchParams(BaseModel):
    """Parámetros generales de búsqueda para catálogos"""
    query: Optional[str] = Field(None, max_length=255)
    skip: int = Field(default=0, ge=0)
    limit: int = Field(default=100, ge=1, le=1000)


class CatDiagnosticoSearchParams(CatalogoSearchParams):
    """Parámetros específicos de búsqueda para Diagnósticos"""
    codigo_cie: Optional[str] = None
    nombre_diagnostico: Optional[str] = None


class CatTratamientoSearchParams(CatalogoSearchParams):
    """Parámetros específicos de búsqueda para Tratamientos"""
    nombre_tratamiento: Optional[str] = None


class CatExamenLabSearchParams(CatalogoSearchParams):
    """Parámetros específicos de búsqueda para Exámenes"""
    nombre_examen: Optional[str] = None


class CatTerapeuticaSearchParams(CatalogoSearchParams):
    """Parámetros específicos de búsqueda para Terapéuticas"""
    terap_empleada: Optional[str] = None


##------------------------------------------------##
#    Schemas para estadisticas                     #
##------------------------------------------------## 

class CatalogoStats(BaseModel):
    """Estadísticas generales de un catálogo"""
    total_registros: int
    registros_activos: int
    ultimo_agregado: Optional[str] = None


class CatalogosGeneralStats(BaseModel):
    """Estadísticas de todos los catálogos del sistema"""
    total_diagnosticos: int
    total_tratamientos: int
    total_examenes: int
    total_terapeuticas: int
    diagnosticos_mas_usados: list
    tratamientos_mas_usados: list


##------------------------------------------------##
#    Schemas en caso de importacion masiva         #
##------------------------------------------------## 

class CatDiagnosticoBulkCreate(BaseModel):
    """Schema para importación masiva de diagnósticos"""
    diagnosticos: list[CatDiagnosticoCreate] = Field(..., min_items=1, max_items=1000)


class CatTratamientoBulkCreate(BaseModel):
    """Schema para importación masiva de tratamientos"""
    tratamientos: list[CatTratamientoCreate] = Field(..., min_items=1, max_items=1000)


class CatExamenLabBulkCreate(BaseModel):
    """Schema para importación masiva de exámenes"""
    examenes: list[CatExamenLabCreate] = Field(..., min_items=1, max_items=1000)


class CatTerapeuticaBulkCreate(BaseModel):
    """Schema para importación masiva de terapéuticas"""
    terapeuticas: list[CatTerapeuticaCreate] = Field(..., min_items=1, max_items=1000)


##------------------------------------------------##
#    Schemas para respuestas masivas               #
##------------------------------------------------## 

class BulkCreateResponse(BaseModel):
    """Respuesta de importación masiva"""
    total_procesados: int
    total_exitosos: int
    total_errores: int
    errores: list[dict] = []
    
    class Config:
        schema_extra = {
            "example": {
                "total_procesados": 100,
                "total_exitosos": 95,
                "total_errores": 5,
                "errores": [
                    {"linea": 10, "error": "Código CIE duplicado: K29"},
                    {"linea": 25, "error": "Nombre muy corto"}
                ]
            }
        }