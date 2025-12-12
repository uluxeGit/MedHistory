from sqlalchemy import Column, Integer, String, Text
from app.db.base import Base


class PadecimientoActual(Base):
    __tablename__ = "Padecimiento_actual"
    
    id_pad_act = Column(Integer, primary_key=True, autoincrement=True)
    padecimiento_actual = Column(Text, nullable=True)
    ponderacion = Column(Integer, nullable=True)


class InterrogatorioAparatos(Base):
    __tablename__ = "Interrogatorio_aparatos"
    
    id_int_aparat_sist = Column(Integer, primary_key=True, autoincrement=True)
    aparat_digestivo = Column(Text, nullable=True)
    aparat_cardiovascular = Column(Text, nullable=True)
    aparat_respiratorio = Column(Text, nullable=True)
    aparat_genitourinario = Column(Text, nullable=True)
    organo_sentidos = Column(Text, nullable=True)
    musculo_esqueletico = Column(Text, nullable=True)
    piel_anexos = Column(Text, nullable=True)
    sistema_endocrino = Column(Text, nullable=True)
    sistema_nervioso = Column(Text, nullable=True)
    esfera_psiquica = Column(Text, nullable=True)
    ponderacion = Column(Integer, nullable=True)


class ExploracionFisica(Base):
    __tablename__ = "Exploracion_fisica"
    
    id_exp_fisica = Column(Integer, primary_key=True, autoincrement=True)
    peso = Column(String(100), nullable=True)
    talla = Column(String(100), nullable=True)
    paralisis_cerebral = Column(String(100), nullable=True)
    frecuencia_cardiaca = Column(String(100), nullable=True)
    frecuencia_respiratoria = Column(String(100), nullable=True)
    inspec_general = Column(Text, nullable=True)
    piel_faneras = Column(Text, nullable=True)
    pelo = Column(Text, nullable=True)
    unas = Column(Text, nullable=True)
    otros = Column(Text, nullable=True)
    cabeza = Column(Text, nullable=True)
    cuello = Column(Text, nullable=True)
    torax = Column(Text, nullable=True)
    abdomen = Column(Text, nullable=True)
    genitales = Column(Text, nullable=True)
    ano_recto = Column(Text, nullable=True)
    extrem_sup = Column(Text, nullable=True)
    extrem_inf = Column(Text, nullable=True)
    colum_verteb = Column(Text, nullable=True)
    aparat_vasc_perif = Column(Text, nullable=True)
    esf_psico = Column(Text, nullable=True)
    fenom_auto = Column(Text, nullable=True)
    areas_resequedad = Column(Text, nullable=True)
    areas_hipersudoracion = Column(Text, nullable=True)
    temp_uniforme = Column(Text, nullable=True)
    ponderacion = Column(Integer, nullable=True)


class AnalisisCaso(Base):
    __tablename__ = "Analisis_caso"
    
    id_analisis_caso = Column(Integer, primary_key=True, autoincrement=True)
    analisis_caso = Column(Text, nullable=True)