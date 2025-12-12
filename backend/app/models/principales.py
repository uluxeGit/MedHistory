from sqlalchemy import Column, Integer, String, Date, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base


class Medico(Base):
    __tablename__ = "Medicos"
    
    id_medico = Column(Integer, primary_key=True, autoincrement=True)
    nombres = Column(String(100), nullable=False)
    ap_pat = Column(String(100), nullable=False)
    ap_mat = Column(String(100), nullable=True)
    ced_prof = Column(String(100), nullable=False)
    especialidad = Column(String(100), nullable=True)
    fecha_registro = Column(Date, nullable=True)
    estado = Column(Boolean, default=True)
    email = Column(String(255), nullable=False, unique=True, index=True)
    contra_hash = Column(String(255), nullable=False)
    id_rol = Column(Integer, ForeignKey("Roles.id_rol"), nullable=True)
    
    # Relaciones
    rol = relationship("Rol")
    historiales = relationship("HistorialClinico", back_populates="medico")


class Paciente(Base):
    __tablename__ = "Pacientes"
    
    # Datos básicos
    id_paciente = Column(Integer, primary_key=True, autoincrement=True)
    nombres = Column(String(100), nullable=False)
    a_paterno = Column(String(100), nullable=False)
    a_materno = Column(String(100), nullable=True)
    fecha_nacimiento = Column(Date, nullable=True)
    genero = Column(String(50), nullable=True)
    clave = Column(String(100), unique=True, index=True)
    estado = Column(Boolean, default=True)
    f_creacion = Column(Date, nullable=True)
    f_actualizacion = Column(Date, nullable=True)
    
    # Llaves foráneas a datos del paciente
    id_ficha_ident = Column(
        Integer, 
        ForeignKey("Ficha_identificacion.id_ficha_ident", ondelete="SET NULL"), 
        unique=True, 
        nullable=True
    )
    id_ants_here_fam = Column(
        Integer, 
        ForeignKey("Ant_heredo_fam.id_ants_here_fam", ondelete="SET NULL"), 
        unique=True, 
        nullable=True
    )
    id_ants_per_nopat = Column(
        Integer, 
        ForeignKey("Ant_pers_no_pat.id_ants_per_nopat", ondelete="SET NULL"), 
        unique=True, 
        nullable=True
    )
    id_ants_gineco_obstetrico = Column(
        Integer, 
        ForeignKey("Ant_gineco_obstetrico.id_ants_gineco_obstetrico", ondelete="SET NULL"), 
        unique=True, 
        nullable=True
    )
    id_contacto = Column(
        Integer, 
        ForeignKey("Contacto.id_contacto", ondelete="SET NULL"), 
        unique=True, 
        nullable=True
    )
    id_direccion = Column(
        Integer, 
        ForeignKey("Direccion.id_direccion", ondelete="SET NULL"), 
        unique=True, 
        nullable=True
    )
    
    # Relaciones con datos del paciente
    ficha_identificacion = relationship("FichaIdentificacion", uselist=False)
    antecedentes_heredo_fam = relationship("AntHeredoFam", uselist=False)
    antecedentes_pers_no_pat = relationship("AntPersNoPat", uselist=False)
    antecedentes_gineco_obstetrico = relationship("AntGinecoObstetrico", uselist=False)
    contacto = relationship("Contacto", uselist=False)
    direccion = relationship("Direccion", uselist=False)
    
    # Relaciones (datos múltiples del paciente)
    alergias = relationship(
        "PacienteAlergia", 
        back_populates="paciente", 
        cascade="all, delete-orphan"
    )
    padecimientos_previos = relationship(
        "PacientePadecimientoPrevio", 
        back_populates="paciente", 
        cascade="all, delete-orphan"
    )
    traumaticos = relationship(
        "PacienteTraumatico", 
        back_populates="paciente", 
        cascade="all, delete-orphan"
    )
    transfusiones = relationship(
        "PacienteTransfusion", 
        back_populates="paciente", 
        cascade="all, delete-orphan"
    )
    
    # Relación con historiales clínicos
    historiales = relationship(
        "HistorialClinico", 
        back_populates="paciente", 
        cascade="all, delete-orphan"
    )


class HistorialClinico(Base):
    __tablename__ = "Historiales_clinicos"
    
    # Datos básicos de la visita
    id_historial_clinico = Column(Integer, primary_key=True, autoincrement=True)
    id_paciente = Column(
        Integer, 
        ForeignKey("Pacientes.id_paciente", ondelete="CASCADE"), 
        nullable=False,
        index=True
    )
    id_medico = Column(
        Integer, 
        ForeignKey("Medicos.id_medico", ondelete="SET NULL"), 
        nullable=True,
        index=True
    )
    fecha_hora = Column(DateTime, nullable=False, index=True)
    tipo_servicio = Column(String(100), nullable=True)
    tipo_interrogatorio = Column(String(100), nullable=True)
    
    # Llaves foráneas a datos de esta visita
    id_pad_act = Column(
        Integer, 
        ForeignKey("Padecimiento_actual.id_pad_act", ondelete="SET NULL"), 
        unique=True, 
        nullable=True
    )
    id_int_aparat_sist = Column(
        Integer, 
        ForeignKey("Interrogatorio_aparatos.id_int_aparat_sist", ondelete="SET NULL"), 
        unique=True, 
        nullable=True
    )
    id_exp_fisica = Column(
        Integer, 
        ForeignKey("Exploracion_fisica.id_exp_fisica", ondelete="SET NULL"), 
        unique=True, 
        nullable=True
    )
    id_analisis_caso = Column(
        Integer, 
        ForeignKey("Analisis_caso.id_analisis_caso", ondelete="SET NULL"), 
        unique=True, 
        nullable=True
    )
    
    # Relaciones con Paciente y Médico
    paciente = relationship("Paciente", back_populates="historiales")
    medico = relationship("Medico", back_populates="historiales")
    
    # Relaciones con datos de la visita
    padecimiento_actual = relationship("PadecimientoActual", uselist=False)
    interrogatorio_aparatos = relationship("InterrogatorioAparatos", uselist=False)
    exploracion_fisica = relationship("ExploracionFisica", uselist=False)
    analisis_caso = relationship("AnalisisCaso", uselist=False)
    
    # Relaciones con catálogos
    diagnosticos = relationship(
        "HistorialDiagnostico", 
        back_populates="historial", 
        cascade="all, delete-orphan"
    )
    tratamientos = relationship(
        "HistorialTratamiento", 
        back_populates="historial", 
        cascade="all, delete-orphan"
    )
    laboratorios = relationship(
        "HistorialLaboratorio", 
        back_populates="historial", 
        cascade="all, delete-orphan"
    )
    terapeuticas = relationship(
        "HistorialTerapeutica", 
        back_populates="historial", 
        cascade="all, delete-orphan"
    )