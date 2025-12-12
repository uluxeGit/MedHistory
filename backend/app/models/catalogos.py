from sqlalchemy import Column, Integer, String, Text
from app.db.base import Base


class Rol(Base):
    __tablename__ = "Roles"
    
    id_rol = Column(Integer, primary_key=True, autoincrement=True)
    nombre_rol = Column(String(100), nullable=False, unique=True, index=True)
    descripcion = Column(Text, nullable=True)


class CatDiagnostico(Base):
    __tablename__ = "cat_Diagnosticos"
    
    id_diagnostico_cat = Column(Integer, primary_key=True, autoincrement=True)
    codigo_cie = Column(String(20), nullable=True, index=True)
    nombre_diagnostico = Column(String(255), nullable=False, index=True)
    prob_clinicos = Column(String(255), nullable=True)
    ponderacion = Column(Integer, nullable=True)


class CatTratamiento(Base):
    __tablename__ = "cat_Tratamientos"
    
    id_tratamiento_cat = Column(Integer, primary_key=True, autoincrement=True)
    nombre_tratamiento = Column(String(255), nullable=False, index=True)
    descripcion = Column(Text, nullable=True)


class CatExamenLab(Base):
    __tablename__ = "cat_Examenes_lab"
    
    id_examen_cat = Column(Integer, primary_key=True, autoincrement=True)
    nombre_examen = Column(String(255), nullable=False, index=True)
    ponderacion_base = Column(Integer, nullable=True)


class CatTerapeutica(Base):
    __tablename__ = "cat_Terapeuticas"
    
    id_terapeutica_cat = Column(Integer, primary_key=True, autoincrement=True)
    terap_empleada = Column(String(255), nullable=False, index=True)