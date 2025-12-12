from sqlalchemy import Boolean, Column, Integer, String
from app.db.base import Base

class FichaIdentificacion(Base):
    __tablename__ = "Ficha_identificacion"
    
    id_ficha_ident = Column(Integer, primary_key=True, autoincrement=True)
    nacionalidad = Column(String(100))
    religion = Column(String(100))
    escolaridad = Column(String(100))
    estado_civil = Column(String(100))
    lugar_origen = Column(String(100))
    lugar_residencia = Column(String(100))
    ponderacion = Column(Integer)

class AntHeredoFam(Base):
    __tablename__ = "Ant_heredo_fam"
    
    id_ants_here_fam = Column(Integer, primary_key=True, autoincrement=True)
    ant_madre = Column(String(255))
    ant_padre = Column(String(255))
    ant_abuelos_pat = Column(String(255))
    ant_abuelos_mat = Column(String(255))
    ponderacion = Column(Integer)


class AntPersNoPat(Base):
    __tablename__ = "Ant_pers_no_pat"
    
    id_ants_per_nopat = Column(Integer, primary_key=True, autoincrement=True)
    vivienda = Column(String(255))
    habitos_higienicos = Column(String(255))
    habitos_dieteticos = Column(String(255))
    ants_andrologicos = Column(String(255))
    alcoholismo = Column(String(100))
    tabaquismo = Column(String(100))
    otras_toxicomanias = Column(String(100))
    ponderacion = Column(Integer)


class AntGinecoObstetrico(Base):
    __tablename__ = "Ant_gineco_obstetrico"
    
    id_ants_gineco_obstetrico = Column(Integer, primary_key=True, autoincrement=True)
    menarca = Column(String(100))
    rit_menstrual = Column(String(100))
    in_vida_sexual_act = Column(String(100))
    num_parejas = Column(Integer)
    metodo_anticonceptivo = Column(String(100))
    infecciones_trans_sexual = Column(String(255))
    fum = Column(String(100))
    menopausia = Column(String(100))
    partos = Column(Integer)
    cesareas = Column(Integer)
    abortos = Column(Integer)
    cirugias_enferm_gineco = Column(String(255))


class Contacto(Base):
    __tablename__ = "Contacto"
    
    id_contacto = Column(Integer, primary_key=True, autoincrement=True)
    telefono_principal = Column(String(20), nullable=False)
    telefono_secundario = Column(String(20))
    email = Column(String(255), unique=True)


class Direccion(Base):
    __tablename__ = "Direccion"
    
    id_direccion = Column(Integer, primary_key=True, autoincrement=True)
    calle = Column(String(255), nullable=False)
    numero_exterior = Column(String(50), nullable=False)
    numero_interior = Column(String(50))
    colonia = Column(String(150), nullable=False)
    municipio = Column(String(150), nullable=False)
    estado = Column(String(100), nullable=False)
    codigo_postal = Column(String(10), nullable=False)
    pais = Column(String(100), default='México')