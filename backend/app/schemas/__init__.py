"""
Schemas de Pydantic para validación de datos
Exporta todos los schemas para facilitar las importaciones
"""

#-------------------------------------------#
# Schemas de paciente                       #
#-------------------------------------------#
from app.schemas.paciente import (
    FichaIndentificacionBase,
    FichaIndentificacionCreate,
    FichaIdentificacionResponse,
    ContactoBase,
    ContactoCreate,
    ContactoResponse,
    DireccionBase,
    DireccionCreate,
    DireccionResponse,
    PacienteAlergiaBase,
    PacienteAlergiaCreate,
    PacienteAlergiaResponse,
    PacientePadecimientoPrevioBase,
    PacientePadecimientoPrevioCreate,
    PacientePadecimientoPrevioResponse,
    PacienteBase,
    PacienteCreate,
    PacienteUpdate,
    PacienteResponse,
    PacienteListResponse,
    PacienteSearchParams,
    PacienteStats,
)

#-------------------------------------------#
# Schemas de medico                         #
#-------------------------------------------#

from app.schemas.medico import (
    RolBase,
    RolCreate,
    RolResponse,
    MedicoBase,
    MedicoCreate,
    MedicoUpdate,
    MedicoChangePassword,
    MedicoResponse,
    MedicoListResponse,
    MedicoLogin,
    MedicoLoginResponse,
    Token,
    TokenData,
    MedicoSearchParams,
    MedicoStats,
    MedicoProfileUpdate
)

#-------------------------------------------#
# Schemas de historial clinico              #
#-------------------------------------------#

from app.schemas.historial import (
    PadecimientoActualBase,
    PadecimientoActualCreate,
    PadecimientoActualResponse,
    InterrogatorioAparatosBase,
    InterrogatorioAparatosCreate,
    InterrogatorioAparatosResponse,
    ExploracionFisicaBase,
    ExploracionFisicaCreate,
    ExploracionFisicaResponse,
    AnalisisCasoBase,
    AnalisisCasoCreate,
    AnalisisCasoResponse,
    HistorialDiagnosticoBase as HistorialDiagnosticoBaseHistorial,
    HistorialDiagnosticoCreate as HistorialDiagnosticoCreateHistorial,
    HistorialDiagnosticoResponse as HistorialDiagnosticoResponseHistorial,
    HistorialTratamientoBase,
    HistorialTratamientoCreate,
    HistorialTratamientoResponse,
    HistorialLaboratorioBase,
    HistorialLaboratorioCreate,
    HistorialLaboratorioResponse,
    HistorialTerapeuticaBase,
    HistorialTerapeuticaCreate,
    HistorialTerapeuticaResponse,
    HistorialClinicoBase,
    HistorialClinicoCreate,
    HistorialClinicoUpdate,
    MedicoBasic,
    PacienteBasic,
    HistorialClinicoResponse,
    HistorialClinicoSearchParams,
    HistorialClinicoStats,
    HistorialClinicoResumen
)

#-------------------------------------------#
# Schemas de catálogos                      #
#-------------------------------------------#

from app.schemas.catalogos import (
    CatDiagnosticoBase,
    CatDiagnosticoCreate,
    CatDiagnosticoResponse,
    CatTratamientoBase,
    CatTratamientoCreate,
    CatTratamientoResponse,
    CatExamenLabBase,
    CatExamenLabCreate,
    CatExamenLabResponse,
    CatTerapeuticaBase,
    CatTerapeuticaCreate,
    CatTerapeuticaResponse,
    CatalogoSearchParams,
    CatDiagnosticoSearchParams,
    CatTratamientoSearchParams,
    CatExamenLabSearchParams,
    CatTerapeuticaSearchParams,
    CatalogoStats, 
    CatalogosGeneralStats,
    CatDiagnosticoBulkCreate,
    CatTratamientoBulkCreate,
    CatExamenLabBulkCreate,
    CatTerapeuticaBulkCreate,
    BulkCreateResponse
)
#-------------------------------------------#
# Schemas de contacto                       #
#-------------------------------------------#

from app.schemas.contacto import (
    ContactoBase,
    ContactoCreate,
    ContactoUpdate,
    ContactoResponse,
    DireccionBase,
    DireccionCreate,
    DireccionUpdate,
    DireccionResponse,
    ContactoYDireccionCreate,
    ContactoYDireccionResponse,
    ValidarTelefonoRequest,
    ValidarTelefonoResponse,
    ValidarCodigoPostalRequest,
    ValidarCodigoPostalResponse,
    InfoCodigoPostalResponse,
    ContactoStats,
    DireccionStats
)


#-------------------------------------------#
# Schemas de diagnostico                    #
#-------------------------------------------#

from app.schemas.diagnostico import (
    TipoDiagnostico,
    CategoriaCIE,
    GravedadDiagnostico,
    DiagnosticoBase,
    DiagnosticoCreate,
    DiagnosticoUpdate,
    DiagnosticoResponse,
    HistorialDiagnosticoBase,
    HistorialDiagnosticoCreate,
    HistorialDiagnosticoUpdate,
    HistorialDiagnosticoResponse,
    HistorialDiagnosticoDetallado,
    DiagnosticoSearchParams,
    HistorialDiagnosticoSearchParams,
    DiagnosticoStats,
    DiagnosticosPacienteStats,
    DiagnosticosTendencias,
    DiagnosticoComorbilidad,
    DiagnosticoPronostico,
    DiagnosticoBulkCreate,
    DiagnosticoExportParams,
    ValidarCodigoCIERequest,
    ValidarCodigoCIEResponse,
    SugerenciasDiagnostico
)

__all__ = [
    # Paciente
    "FichaIdentificacionBase",
    "FichaIdentificacionCreate",
    "FichaIdentificacionResponse",
    "ContactoBase",
    "ContactoCreate",
    "ContactoResponse",
    "DireccionBase",
    "DireccionCreate",
    "DireccionResponse",
    "PacienteAlergiaBase",
    "PacienteAlergiaCreate",
    "PacienteAlergiaResponse",
    "PacientePadecimientoPrevioBase",
    "PacientePadecimientoPrevioCreate",
    "PacientePadecimientoPrevioResponse",
    "PacienteBase",
    "PacienteCreate",
    "PacienteUpdate",
    "PacienteResponse",
    "PacienteListResponse",
    "PacienteSearchParams",
    "PacienteStats",
    
    # Medico
    "RolBase",
    "RolCreate",
    "RolResponse",
    "MedicoBase",
    "MedicoCreate",
    "MedicoUpdate",
    "MedicoChangePassword",
    "MedicoResponse",
    "MedicoListResponse",
    "MedicoLogin",
    "MedicoLoginResponse",
    "Token",
    "TokenData"
    "MedicoSearchParams",
    "MedicoStats",
    "MedicoProfileUpdate"
    
    # Historial Clínico
    "PadecimientoActualBase",
    "PadecimientoActualCreate",
    "PadecimientoActualResponse",
    "InterrogatorioAparatosBase",
    "InterrogatorioAparatosCreate",
    "InterrogatorioAparatosResponse",
    "ExploracionFisicaBase",
    "ExploracionFisicaCreate",
    "ExploracionFisicaResponse",
    "AnalisisCasoBase",
    "AnalisisCasoCreate",
    "AnalisisCasoResponse",
    "HistorialDiagnosticoBase",
    "HistorialDiagnosticoCreate",
    "HistorialDiagnosticoResponse",
    "HistorialTratamientoBase",
    "HistorialTratamientoCreate",
    "HistorialTratamientoResponse",
    "HistorialLaboratorioBase",
    "HistorialLaboratorioCreate",
    "HistorialLaboratorioResponse",
    "HistorialTerapeuticaBase",
    "HistorialTerapeuticaCreate",
    "HistorialTerapeuticaResponse",
    "HistorialClinicoBase",
    "HistorialClinicoCreate",
    "HistorialClinicoUpdate",
    "MedicoBasic",
    "PacienteBasic",
    "HistorialClinicoResponse",
    "HistorialClinicoSearchParams",
    "HistorialClinicoStats",
    "HistorialClinicoResumen"
    
    # Catálogos
    "CatDiagnosticoBase",
    "CatDiagnosticoCreate",
    "CatDiagnosticoResponse",
    "CatTratamientoBase",
    "CatTratamientoCreate",
    "CatTratamientoResponse",
    "CatExamenLabBase",
    "CatExamenLabCreate",
    "CatExamenLabResponse",
    "CatTerapeuticaBase",
    "CatTerapeuticaCreate",
    "CatTerapeuticaResponse",
    "CatalogoSearchParams",
    "CatDiagnosticoSearchParams",
    "CatTratamientoSearchParams",
    "CatExamenLabSearchParams",
    "CatTerapeuticaSearchParams",
    "CatalogoStats", 
    "CatalogosGeneralStats",
    "CatDiagnosticoBulkCreate",
    "CatTratamientoBulkCreate",
    "CatExamenLabBulkCreate",
    "CatTerapeuticaBulkCreate",
    "BulkCreateResponse"

    # Contacto
    "ContactoBase",
    "ContactoCreate",
    "ContactoUpdate",
    "ContactoResponse",
    "DireccionBase",
    "DireccionCreate",
    "DireccionUpdate",
    "DireccionResponse",
    "ContactoYDireccionCreate",
    "ContactoYDireccionResponse",
    "ValidarTelefonoRequest",
    "ValidarTelefonoResponse",
    "ValidarCodigoPostalRequest",
    "ValidarCodigoPostalResponse",
    "InfoCodigoPostalResponse",
    "ContactoStats",
    "DireccionStats"

    # Diagnóstico
    "TipoDiagnostico",
    "CategoriaCIE",
    "GravedadDiagnostico",
    "DiagnosticoBase",
    "DiagnosticoCreate",
    "DiagnosticoUpdate",
    "DiagnosticoResponse",
    "HistorialDiagnosticoBase",
    "HistorialDiagnosticoCreate",
    "HistorialDiagnosticoUpdate",
    "HistorialDiagnosticoResponse",
    "HistorialDiagnosticoDetallado",
    "DiagnosticoSearchParams",
    "HistorialDiagnosticoSearchParams",
    "DiagnosticoStats",
    "DiagnosticosPacienteStats",
    "DiagnosticosTendencias",
    "DiagnosticoComorbilidad",
    "DiagnosticoPronostico",
    "DiagnosticoBulkCreate",
    "DiagnosticoExportParams",
    "ValidarCodigoCIERequest",
    "ValidarCodigoCIEResponse",
    "SugerenciasDiagnostico"
]