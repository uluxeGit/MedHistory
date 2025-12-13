from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from datetime import datetime, date


##------------------------------------------------##
#    Schemas relaciones de la visita               #
##------------------------------------------------## 

class PadecimientoActualBase(BaseModel):
    """Schema base para Padecimiento Actual"""
    padecimiento_actual: Optional[str] = None
    ponderacion: Optional[int] = Field(None, ge=0, le=100)


class PadecimientoActualCreate(PadecimientoActualBase):
    """Schema para crear Padecimiento Actual"""
    pass


class PadecimientoActualResponse(PadecimientoActualBase):
    """Schema de respuesta para Padecimiento Actual"""
    id_pad_act: int
    
    class Config:
        from_attributes = True


class InterrogatorioAparatosBase(BaseModel):
    """Schema base para Interrogatorio por Aparatos y Sistemas"""
    aparat_digestivo: Optional[str] = None
    aparat_cardiovascular: Optional[str] = None
    aparat_respiratorio: Optional[str] = None
    aparat_genitourinario: Optional[str] = None
    organo_sentidos: Optional[str] = None
    musculo_esqueletico: Optional[str] = None
    piel_anexos: Optional[str] = None
    sistema_endocrino: Optional[str] = None
    sistema_nervioso: Optional[str] = None
    esfera_psiquica: Optional[str] = None
    ponderacion: Optional[int] = Field(None, ge=0, le=100)


class InterrogatorioAparatosCreate(InterrogatorioAparatosBase):
    """Schema para crear Interrogatorio por Aparatos"""
    pass


class InterrogatorioAparatosResponse(InterrogatorioAparatosBase):
    """Schema de respuesta para Interrogatorio por Aparatos"""
    id_int_aparat_sist: int
    
    class Config:
        from_attributes = True


class ExploracionFisicaBase(BaseModel):
    """Schema base para Exploración Física"""
    peso: Optional[str] = Field(None, max_length=100)
    talla: Optional[str] = Field(None, max_length=100)
    paralisis_cerebral: Optional[str] = Field(None, max_length=100)
    frecuencia_cardiaca: Optional[str] = Field(None, max_length=100)
    frecuencia_respiratoria: Optional[str] = Field(None, max_length=100)
    inspec_general: Optional[str] = None
    piel_faneras: Optional[str] = None
    pelo: Optional[str] = None
    unas: Optional[str] = None
    otros: Optional[str] = None
    cabeza: Optional[str] = None
    cuello: Optional[str] = None
    torax: Optional[str] = None
    abdomen: Optional[str] = None
    genitales: Optional[str] = None
    ano_recto: Optional[str] = None
    extrem_sup: Optional[str] = None
    extrem_inf: Optional[str] = None
    colum_verteb: Optional[str] = None
    aparat_vasc_perif: Optional[str] = None
    esf_psico: Optional[str] = None
    fenom_auto: Optional[str] = None
    areas_resequedad: Optional[str] = None
    areas_hipersudoracion: Optional[str] = None
    temp_uniforme: Optional[str] = None
    ponderacion: Optional[int] = Field(None, ge=0, le=100)


class ExploracionFisicaCreate(ExploracionFisicaBase):
    """Schema para crear Exploración Física"""
    pass


class ExploracionFisicaResponse(ExploracionFisicaBase):
    """Schema de respuesta para Exploración Física"""
    id_exp_fisica: int
    
    class Config:
        from_attributes = True


class AnalisisCasoBase(BaseModel):
    """Schema base para Análisis del Caso"""
    analisis_caso: Optional[str] = None


class AnalisisCasoCreate(AnalisisCasoBase):
    """Schema para crear Análisis del Caso"""
    pass


class AnalisisCasoResponse(AnalisisCasoBase):
    """Schema de respuesta para Análisis del Caso"""
    id_analisis_caso: int
    
    class Config:
        from_attributes = True


class HistorialDiagnosticoBase(BaseModel):
    """Schema base para Diagnóstico de la Visita"""
    id_diagnostico_cat: int
    notas: Optional[str] = None


class HistorialDiagnosticoCreate(HistorialDiagnosticoBase):
    """Schema para agregar Diagnóstico a la Visita"""
    pass


class HistorialDiagnosticoResponse(BaseModel):
    """Schema de respuesta para Diagnóstico de la Visita"""
    id_hist_diag: int
    id_historial_clinico: int
    id_diagnostico_cat: Optional[int] = None
    notas: Optional[str] = None
    # Incluir datos del diagnóstico del catálogo
    diagnostico: Optional[dict] = None  # Se puede expandir con CatDiagnosticoResponse
    
    class Config:
        from_attributes = True


class HistorialTratamientoBase(BaseModel):
    """Schema base para Tratamiento de la Visita"""
    id_tratamiento_cat: int
    indicaciones: Optional[str] = None


class HistorialTratamientoCreate(HistorialTratamientoBase):
    """Schema para agregar Tratamiento a la Visita"""
    pass


class HistorialTratamientoResponse(BaseModel):
    """Schema de respuesta para Tratamiento de la Visita"""
    id_hist_trat: int
    id_historial_clinico: int
    id_tratamiento_cat: Optional[int] = None
    indicaciones: Optional[str] = None
    # Incluir datos del tratamiento del catálogo
    tratamiento: Optional[dict] = None
    
    class Config:
        from_attributes = True


class HistorialLaboratorioBase(BaseModel):
    """Schema base para Examen de Laboratorio de la Visita"""
    id_examen_cat: int
    resultado: Optional[str] = Field(None, max_length=255)


class HistorialLaboratorioCreate(HistorialLaboratorioBase):
    """Schema para agregar Examen de Laboratorio a la Visita"""
    pass


class HistorialLaboratorioResponse(BaseModel):
    """Schema de respuesta para Examen de Laboratorio de la Visita"""
    id_hist_lab: int
    id_historial_clinico: int
    id_examen_cat: Optional[int] = None
    resultado: Optional[str] = None
    # Incluir datos del examen del catálogo
    examen: Optional[dict] = None
    
    class Config:
        from_attributes = True


class HistorialTerapeuticaBase(BaseModel):
    """Schema base para Terapéutica de la Visita"""
    id_terapeutica_cat: int
    resultados: Optional[str] = None


class HistorialTerapeuticaCreate(HistorialTerapeuticaBase):
    """Schema para agregar Terapéutica a la Visita"""
    pass


class HistorialTerapeuticaResponse(BaseModel):
    """Schema de respuesta para Terapéutica de la Visita"""
    id_hist_terap: int
    id_historial_clinico: int
    id_terapeutica_cat: Optional[int] = None
    resultados: Optional[str] = None
    # Incluir datos de la terapéutica del catálogo
    terapeutica: Optional[dict] = None
    
    class Config:
        from_attributes = True

##------------------------------------------------##
#    Schemas principales para historil clinico     #
##------------------------------------------------## 

class HistorialClinicoBase(BaseModel):
    """Schema base para Historial Clínico"""
    id_paciente: int
    tipo_servicio: Optional[str] = Field(None, max_length=100)
    tipo_interrogatorio: Optional[str] = Field(None, max_length=100)
    
    @field_validator('tipo_servicio')
    def validate_tipo_servicio(cls, v):
        """Valida el tipo de servicio"""
        tipos_validos = [
            'Consulta Externa',
            'Urgencias',
            'Hospitalización',
            'Cirugía',
            'Otro'
        ]
        if v and v not in tipos_validos:
            raise ValueError(f'Tipo de servicio debe ser uno de: {", ".join(tipos_validos)}')
        return v


class HistorialClinicoCreate(HistorialClinicoBase):
    """
    Schema para crear un Historial Clínico (Visita)
    Incluye todos los componentes opcionales de la visita
    """
    # Datos 1-a-1 de la visita (opcionales)
    padecimiento_actual: Optional[PadecimientoActualCreate] = None
    interrogatorio_aparatos: Optional[InterrogatorioAparatosCreate] = None
    exploracion_fisica: Optional[ExploracionFisicaCreate] = None
    analisis_caso: Optional[AnalisisCasoCreate] = None
    
    # Datos N-N de la visita (opcionales)
    diagnosticos: Optional[List[HistorialDiagnosticoCreate]] = []
    tratamientos: Optional[List[HistorialTratamientoCreate]] = []
    laboratorios: Optional[List[HistorialLaboratorioCreate]] = []
    terapeuticas: Optional[List[HistorialTerapeuticaCreate]] = []


class HistorialClinicoUpdate(BaseModel):
    """
    Schema para actualizar un Historial Clínico
    Todos los campos son opcionales
    """
    tipo_servicio: Optional[str] = Field(None, max_length=100)
    tipo_interrogatorio: Optional[str] = Field(None, max_length=100)


class MedicoBasic(BaseModel):
    id_medico: int
    nombres: str
    a_paterno: Optional[str] = None
    a_materno: Optional[str] = None
    especialidad: Optional[str] = None

    class Config:
        from_attributes = True

class PacienteBasic(BaseModel):
    id_paciente: int
    nombres: str
    a_paterno: str
    a_materno: Optional[str] = None
    
    class Config:
        from_attributes = True


class HistorialClinicoResponse(HistorialClinicoBase):
    """
    Schema de respuesta completo para Historial Clínico
    Incluye todas las relaciones
    """
    id_historial_clinico: int
    id_medico: Optional[int] = None
    fecha_hora: datetime
    
    # Datos 1-a-1 de la visita
    padecimiento_actual: Optional[PadecimientoActualResponse] = None
    interrogatorio_aparatos: Optional[InterrogatorioAparatosResponse] = None
    exploracion_fisica: Optional[ExploracionFisicaResponse] = None
    analisis_caso: Optional[AnalisisCasoResponse] = None
    
    # Datos N-N de la visita
    diagnosticos: List[HistorialDiagnosticoResponse] = []
    tratamientos: List[HistorialTratamientoResponse] = []
    laboratorios: List[HistorialLaboratorioResponse] = []
    terapeuticas: List[HistorialTerapeuticaResponse] = []
    
    # Información básica del médico y paciente (opcional)
    medico: Optional[MedicoBasic] = None
    paciente: Optional[PacienteBasic] = None
    
    class Config:
        from_attributes = True


class HistorialClinicoListResponse(BaseModel):
    """
    Schema simplificado para listar historiales
    Sin incluir todas las relaciones (más rápido)
    """
    id_historial_clinico: int
    id_paciente: int
    id_medico: Optional[int] = None
    fecha_hora: datetime
    tipo_servicio: Optional[str] = None
    
    # Solo información básica del médico y paciente
    medico_nombre: Optional[str] = None
    paciente_nombre: Optional[str] = None
    
    class Config:
        from_attributes = True

##------------------------------------------------##
#    Schemas para utilidad                         #
##------------------------------------------------## 

class HistorialClinicoSearchParams(BaseModel):
    """Parámetros de búsqueda de historiales clínicos"""
    id_paciente: Optional[int] = None
    id_medico: Optional[int] = None
    fecha_inicio: Optional[date] = None
    fecha_fin: Optional[date] = None
    tipo_servicio: Optional[str] = None
    skip: int = Field(default=0, ge=0)
    limit: int = Field(default=100, ge=1, le=1000)


class HistorialClinicoStats(BaseModel):
    """Estadísticas de historiales clínicos"""
    total_historiales: int
    historiales_por_tipo_servicio: dict
    promedio_por_paciente: float
    ultimo_mes: int


class HistorialClinicoResumen(BaseModel):
    """Resumen ejecutivo de un historial clínico"""
    id_historial_clinico: int
    fecha_hora: datetime
    paciente_nombre: str
    medico_nombre: str
    tipo_servicio: str
    num_diagnosticos: int
    num_tratamientos: int
    padecimiento_principal: Optional[str] = None