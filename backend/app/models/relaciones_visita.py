from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base


class HistorialDiagnostico(Base):
    __tablename__ = "Historial_Diagnosticos"
    
    id_hist_diag = Column(Integer, primary_key=True, autoincrement=True)
    id_historial_clinico = Column(
        Integer, 
        ForeignKey("Historiales_clinicos.id_historial_clinico", ondelete="CASCADE"), 
        nullable=False,
        index=True
    )
    id_diagnostico_cat = Column(
        Integer, 
        ForeignKey("cat_Diagnosticos.id_diagnostico_cat", ondelete="SET NULL"), 
        nullable=True,
        index=True
    )
    notas = Column(Text, nullable=True)
    
    # Relaciones
    historial = relationship("HistorialClinico", back_populates="diagnosticos")
    diagnostico = relationship("CatDiagnostico")


class HistorialTratamiento(Base):
    __tablename__ = "Historial_Tratamientos"
    
    id_hist_trat = Column(Integer, primary_key=True, autoincrement=True)
    id_historial_clinico = Column(
        Integer, 
        ForeignKey("Historiales_clinicos.id_historial_clinico", ondelete="CASCADE"), 
        nullable=False,
        index=True
    )
    id_tratamiento_cat = Column(
        Integer, 
        ForeignKey("cat_Tratamientos.id_tratamiento_cat", ondelete="SET NULL"), 
        nullable=True,
        index=True
    )
    indicaciones = Column(Text, nullable=True)
    
    # Relaciones
    historial = relationship("HistorialClinico", back_populates="tratamientos")
    tratamiento = relationship("CatTratamiento")


class HistorialLaboratorio(Base):
    __tablename__ = "Historial_Laboratorio"
    
    id_hist_lab = Column(Integer, primary_key=True, autoincrement=True)
    id_historial_clinico = Column(
        Integer, 
        ForeignKey("Historiales_clinicos.id_historial_clinico", ondelete="CASCADE"), 
        nullable=False,
        index=True
    )
    id_examen_cat = Column(
        Integer, 
        ForeignKey("cat_Examenes_lab.id_examen_cat", ondelete="SET NULL"), 
        nullable=True,
        index=True
    )
    resultado = Column(String(255), nullable=True)
    
    # Relaciones
    historial = relationship("HistorialClinico", back_populates="laboratorios")
    examen = relationship("CatExamenLab")


class HistorialTerapeutica(Base):
    __tablename__ = "Historial_Terapeuticas"
    
    id_hist_terap = Column(Integer, primary_key=True, autoincrement=True)
    id_historial_clinico = Column(
        Integer, 
        ForeignKey("Historiales_clinicos.id_historial_clinico", ondelete="CASCADE"), 
        nullable=False,
        index=True
    )
    id_terapeutica_cat = Column(
        Integer, 
        ForeignKey("cat_Terapeuticas.id_terapeutica_cat", ondelete="SET NULL"), 
        nullable=True,
        index=True
    )
    resultados = Column(Text, nullable=True)
    
    # Relaciones
    historial = relationship("HistorialClinico", back_populates="terapeuticas")
    terapeutica = relationship("CatTerapeutica")
