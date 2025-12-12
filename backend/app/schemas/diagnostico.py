from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from datetime import datetime
from enum import Enum


# ============================================
# ENUMS
# ============================================

class TipoDiagnostico(str, Enum):
    """Tipos de diagnóstico según su certeza"""
    DEFINITIVO = "Definitivo"
    PRESUNTIVO = "Presuntivo"
    DIFERENCIAL = "Diferencial"
    PROVISIONAL = "Provisional"


class CategoriaCIE(str, Enum):
    """Categorías principales del CIE-10"""
    INFECCIOSAS = "A00-B99: Enfermedades infecciosas y parasitarias"
    NEOPLASIAS = "C00-D48: Neoplasias"
    SANGRE = "D50-D89: Enfermedades de la sangre"
    ENDOCRINAS = "E00-E90: Enfermedades endocrinas"
    MENTALES = "F00-F99: Trastornos mentales"
    NERVIOSAS = "G00-G99: Enfermedades del sistema nervioso"
    OJO = "H00-H59: Enfermedades del ojo"
    OIDO = "H60-H95: Enfermedades del oído"
    CIRCULATORIAS = "I00-I99: Enfermedades del sistema circulatorio"
    RESPIRATORIAS = "J00-J99: Enfermedades del sistema respiratorio"
    DIGESTIVAS = "K00-K93: Enfermedades del sistema digestivo"
    PIEL = "L00-L99: Enfermedades de la piel"
    MUSCULOESQUELETICAS = "M00-M99: Enfermedades musculoesqueléticas"
    GENITOURINARIAS = "N00-N99: Enfermedades genitourinarias"
    EMBARAZO = "O00-O99: Embarazo, parto y puerperio"
    PERINATALES = "P00-P96: Afecciones perinatales"
    CONGENITAS = "Q00-Q99: Malformaciones congénitas"
    SINTOMAS = "R00-R99: Síntomas y hallazgos anormales"
    LESIONES = "S00-T98: Traumatismos y envenenamientos"
    EXTERNAS = "V01-Y98: Causas externas"
    FACTORES = "Z00-Z99: Factores que influyen en el estado de salud"


class GravedadDiagnostico(str, Enum):
    """Gravedad del diagnóstico"""
    LEVE = "Leve"
    MODERADO = "Moderado"
    GRAVE = "Grave"
    CRITICO = "Crítico"


# ============================================
# SCHEMAS BASE PARA CATÁLOGO DE DIAGNÓSTICOS
# ============================================

class DiagnosticoBase(BaseModel):
    """Schema base para Diagnóstico del Catálogo"""
    codigo_cie: str = Field(..., min_length=3, max_length=20)
    nombre_diagnostico: str = Field(..., min_length=3, max_length=255)
    prob_clinicos: Optional[str] = Field(None, max_length=255)
    ponderacion: Optional[int] = Field(None, ge=0, le=100)
    
    @field_validator('codigo_cie')
    def validate_codigo_cie(cls, v):
        """
        Valida formato de código CIE-10
        Formato: Letra + 2 dígitos + opcional (.dígito)
        Ejemplos: K29, K29.0, I10, E11.9
        """
        if not v:
            raise ValueError('El código CIE es obligatorio')
        
        v = v.strip().upper()
        
        # Debe empezar con letra
        if not v[0].isalpha():
            raise ValueError('El código CIE debe comenzar con una letra (A-Z)')
        
        # Validar formato básico con regex
        import re
        pattern = r'^[A-Z]\d{2}(\.\d{1,2})?$'
        if not re.match(pattern, v):
            raise ValueError(
                'Formato inválido. Debe ser: Letra + 2 dígitos + opcional (.dígito). '
                'Ejemplos: K29, K29.0, I10'
            )
        
        return v
    
    @field_validator('nombre_diagnostico')
    def capitalize_nombre(cls, v):
        """Capitaliza la primera letra"""
        return v.strip().capitalize() if v else v


class DiagnosticoCreate(DiagnosticoBase):
    """Schema para crear un Diagnóstico en el catálogo"""
    pass


class DiagnosticoUpdate(BaseModel):
    """Schema para actualizar un Diagnóstico (todos opcionales)"""
    codigo_cie: Optional[str] = Field(None, min_length=3, max_length=20)
    nombre_diagnostico: Optional[str] = Field(None, min_length=3, max_length=255)
    prob_clinicos: Optional[str] = Field(None, max_length=255)
    ponderacion: Optional[int] = Field(None, ge=0, le=100)


class DiagnosticoResponse(DiagnosticoBase):
    """Schema de respuesta para Diagnóstico del Catálogo"""
    id_diagnostico_cat: int
    categoria: Optional[str] = None  # Calculado según el código CIE
    
    class Config:
        from_attributes = True


# ============================================
# SCHEMAS PARA DIAGNÓSTICO EN HISTORIAL
# ============================================

class HistorialDiagnosticoBase(BaseModel):
    """Schema base para Diagnóstico aplicado en una Visita"""
    id_diagnostico_cat: int = Field(..., description="ID del diagnóstico del catálogo")
    tipo_diagnostico: TipoDiagnostico = Field(
        default=TipoDiagnostico.DEFINITIVO,
        description="Tipo de diagnóstico según certeza"
    )
    gravedad: Optional[GravedadDiagnostico] = Field(
        None,
        description="Gravedad del diagnóstico"
    )
    notas: Optional[str] = Field(
        None,
        description="Notas adicionales, observaciones o detalles del diagnóstico"
    )
    principal: bool = Field(
        default=False,
        description="Si es el diagnóstico principal de la visita"
    )


class HistorialDiagnosticoCreate(HistorialDiagnosticoBase):
    """Schema para agregar un Diagnóstico a un Historial"""
    pass


class HistorialDiagnosticoUpdate(BaseModel):
    """Schema para actualizar un Diagnóstico en un Historial"""
    tipo_diagnostico: Optional[TipoDiagnostico] = None
    gravedad: Optional[GravedadDiagnostico] = None
    notas: Optional[str] = None
    principal: Optional[bool] = None


class HistorialDiagnosticoResponse(HistorialDiagnosticoBase):
    """Schema de respuesta completo para Diagnóstico en Historial"""
    id_hist_diag: int
    id_historial_clinico: int
    
    # Información del diagnóstico del catálogo
    diagnostico: Optional[DiagnosticoResponse] = None
    
    class Config:
        from_attributes = True


class HistorialDiagnosticoDetallado(HistorialDiagnosticoResponse):
    """Schema con información detallada del diagnóstico en el historial"""
    fecha_diagnostico: Optional[datetime] = None
    medico_nombre: Optional[str] = None
    paciente_nombre: Optional[str] = None


# ============================================
# SCHEMAS DE BÚSQUEDA Y FILTRADO
# ============================================

class DiagnosticoSearchParams(BaseModel):
    """Parámetros de búsqueda de diagnósticos en el catálogo"""
    query: Optional[str] = Field(
        None,
        description="Búsqueda general por código o nombre"
    )
    codigo_cie: Optional[str] = Field(
        None,
        description="Buscar por código CIE específico"
    )
    nombre_diagnostico: Optional[str] = Field(
        None,
        description="Buscar por nombre del diagnóstico"
    )
    categoria: Optional[str] = Field(
        None,
        description="Filtrar por categoría CIE (ej: K00-K93)"
    )
    ponderacion_min: Optional[int] = Field(
        None,
        ge=0,
        le=100,
        description="Ponderación mínima"
    )
    ponderacion_max: Optional[int] = Field(
        None,
        ge=0,
        le=100,
        description="Ponderación máxima"
    )
    skip: int = Field(default=0, ge=0)
    limit: int = Field(default=100, ge=1, le=1000)


class HistorialDiagnosticoSearchParams(BaseModel):
    """Parámetros de búsqueda de diagnósticos en historiales"""
    id_historial_clinico: Optional[int] = None
    id_paciente: Optional[int] = None
    id_diagnostico_cat: Optional[int] = None
    tipo_diagnostico: Optional[TipoDiagnostico] = None
    gravedad: Optional[GravedadDiagnostico] = None
    principal: Optional[bool] = None
    fecha_inicio: Optional[datetime] = None
    fecha_fin: Optional[datetime] = None
    skip: int = Field(default=0, ge=0)
    limit: int = Field(default=100, ge=1, le=1000)


# ============================================
# SCHEMAS DE ESTADÍSTICAS
# ============================================

class DiagnosticoStats(BaseModel):
    """Estadísticas del catálogo de diagnósticos"""
    total_diagnosticos: int
    por_categoria: dict
    ponderacion_promedio: float
    top_10_mas_usados: List[dict]


class DiagnosticosPacienteStats(BaseModel):
    """Estadísticas de diagnósticos de un paciente"""
    id_paciente: int
    total_diagnosticos: int
    diagnosticos_activos: int
    diagnosticos_resueltos: int
    ultimo_diagnostico: Optional[dict] = None
    diagnosticos_frecuentes: List[dict]


class DiagnosticosTendencias(BaseModel):
    """Tendencias de diagnósticos en el tiempo"""
    periodo: str
    diagnosticos_nuevos: int
    por_categoria: dict
    comparacion_periodo_anterior: dict


# ============================================
# SCHEMAS DE ANÁLISIS Y REPORTES
# ============================================

class DiagnosticoComorbilidad(BaseModel):
    """Comorbilidades asociadas a un diagnóstico"""
    diagnostico_principal: DiagnosticoResponse
    comorbilidades_frecuentes: List[dict]
    porcentaje_comorbilidad: float


class DiagnosticoPronostico(BaseModel):
    """Información de pronóstico de un diagnóstico"""
    id_diagnostico_cat: int
    nombre_diagnostico: str
    gravedad_promedio: str
    tiempo_resolucion_promedio: Optional[int] = Field(
        None,
        description="Días promedio de resolución"
    )
    tasa_complicaciones: Optional[float] = None
    tratamientos_mas_efectivos: List[str]


# ============================================
# SCHEMAS DE IMPORTACIÓN Y EXPORTACIÓN
# ============================================

class DiagnosticoBulkCreate(BaseModel):
    """Schema para importación masiva de diagnósticos"""
    diagnosticos: List[DiagnosticoCreate] = Field(
        ...,
        min_items=1,
        max_items=1000
    )


class DiagnosticoExportParams(BaseModel):
    """Parámetros para exportar diagnósticos"""
    formato: str = Field(
        default="csv",
        description="Formato de exportación: csv, excel, json"
    )
    incluir_estadisticas: bool = Field(
        default=False,
        description="Incluir estadísticas de uso"
    )
    filtros: Optional[DiagnosticoSearchParams] = None


# ============================================
# SCHEMAS DE VALIDACIÓN
# ============================================

class ValidarCodigoCIERequest(BaseModel):
    """Request para validar un código CIE-10"""
    codigo_cie: str


class ValidarCodigoCIEResponse(BaseModel):
    """Response de validación de código CIE-10"""
    valido: bool
    codigo_normalizado: Optional[str] = None
    categoria: Optional[str] = None
    mensaje: str
    
    class Config:
        schema_extra = {
            "example": {
                "valido": True,
                "codigo_normalizado": "K29.0",
                "categoria": "K00-K93: Enfermedades del sistema digestivo",
                "mensaje": "Código CIE-10 válido"
            }
        }


class SugerenciasDiagnostico(BaseModel):
    """Sugerencias de diagnósticos basadas en síntomas"""
    sintomas: List[str]
    diagnosticos_sugeridos: List[DiagnosticoResponse]
    nivel_confianza: float = Field(ge=0, le=1)
