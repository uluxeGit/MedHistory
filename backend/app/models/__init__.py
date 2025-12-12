"""
Importar todos los modelos para que SQLAlchemy los reconozca
"""

from app.db.base import Base

from app.models.catalogos import (
    Rol,
    CatDiagnostico,
    CatTratamiento,
    CatExamenLab,
    CatTerapeutica
)

from app.models.datos_paciente import (
    FichaIdentificacion,
    AntHeredoFam,
    AntPersNoPat,
    AntGinecoObstetrico,
    Contacto,
    Direccion
)

from app.models.datos_paciente_multiples import (
    PacienteAlergia,
    PacientePadecimientoPrevio,
    PacienteTraumatico,
    PacienteTransfusion
)

from app.models.datos_visita import (
    PadecimientoActual,
    InterrogatorioAparatos,
    ExploracionFisica,
    AnalisisCaso
)

from app.models.principales import (
    Medico,
    Paciente,
    HistorialClinico
)

from app.models.relaciones_visita import (
    HistorialDiagnostico,
    HistorialTratamiento,
    HistorialLaboratorio,
    HistorialTerapeutica
)

__all__ = [
    "Base",

    
    # Catálogos
    "Rol",
    "CatDiagnostico",
    "CatTratamiento",
    "CatExamenLab",
    "CatTerapeutica",
    
    # Datos del paciente (1-a-1)
    "FichaIdentificacion",
    "AntHeredoFam",
    "AntPersNoPat",
    "AntGinecoObstetrico",
    "Contacto",
    "Direccion",
    
    # Datos del paciente (1-a-N)
    "PacienteAlergia",
    "PacientePadecimientoPrevio",
    "PacienteTraumatico",
    "PacienteTransfusion",
    
    # Datos de la visita (1-a-1)
    "PadecimientoActual",
    "InterrogatorioAparatos",
    "ExploracionFisica",
    "AnalisisCaso",
    
    # Entidades principales
    "Medico",
    "Paciente",
    "HistorialClinico",
    
    # Relaciones de la visita (N-N)
    "HistorialDiagnostico",
    "HistorialTratamiento",
    "HistorialLaboratorio",
    "HistorialTerapeutica",
]