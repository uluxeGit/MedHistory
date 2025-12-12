from sqlalchemy import Boolean, Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from app.db.base import Base


# backend/app/models/datos_paciente_multiples.py
"""
GRUPO 4: Datos Múltiples del Paciente (1-a-N)
Un paciente puede tener múltiples alergias, padecimientos previos, etc.
Estas tablas reemplazan la antigua tabla Ants_patologicos
"""

from sqlalchemy import Column, Integer, String, Text, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base


class PacienteAlergia(Base):
    __tablename__ = "Paciente_Alergias"
    
    id_pac_alergia = Column(Integer, primary_key=True, autoincrement=True)
    id_paciente = Column(
        Integer, 
        ForeignKey("Pacientes.id_paciente", ondelete="CASCADE"), 
        nullable=False,
        index=True  # Índice para búsquedas por paciente
    )
    alergia = Column(String(255), nullable=False)
    reaccion = Column(String(255), nullable=True)
    
    # Relación con Paciente
    paciente = relationship("Paciente", back_populates="alergias")


class PacientePadecimientoPrevio(Base):
    __tablename__ = "Paciente_Padecimientos_Previos"
    
    id_pac_padec = Column(Integer, primary_key=True, autoincrement=True)
    id_paciente = Column(
        Integer, 
        ForeignKey("Pacientes.id_paciente", ondelete="CASCADE"), 
        nullable=False,
        index=True
    )
    padecimiento = Column(String(255), nullable=False)
    fecha_aprox = Column(Date, nullable=True)
    
    # Relación con Paciente
    paciente = relationship("Paciente", back_populates="padecimientos_previos")


class PacienteTraumatico(Base):
    __tablename__ = "Paciente_Traumaticos"
    
    id_pac_trauma = Column(Integer, primary_key=True, autoincrement=True)
    id_paciente = Column(
        Integer, 
        ForeignKey("Pacientes.id_paciente", ondelete="CASCADE"), 
        nullable=False,
        index=True
    )
    descripcion = Column(Text, nullable=False)
    fecha_aprox = Column(Date, nullable=True)
    
    # Relación con Paciente
    paciente = relationship("Paciente", back_populates="traumaticos")


class PacienteTransfusion(Base):
    __tablename__ = "Paciente_Transfusiones"
    
    id_pac_transf = Column(Integer, primary_key=True, autoincrement=True)
    id_paciente = Column(
        Integer, 
        ForeignKey("Pacientes.id_paciente", ondelete="CASCADE"), 
        nullable=False,
        index=True
    )
    motivo = Column(String(255), nullable=True)
    fecha_aprox = Column(Date, nullable=True)
    
    # Relación con Paciente
    paciente = relationship("Paciente", back_populates="transfusiones")