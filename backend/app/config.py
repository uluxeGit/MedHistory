"""
Configuración de la aplicación
Lee las variables de entorno del archivo .env
"""
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Configuracion para la aplicación
    APP_NAME: str = "Historiales Medicos API"
    DEBUG: bool = False
    API_V1_PREFIX: str = "/api/v1"
    
    # Configuracion para la base de datos MariaDB/MySQL
    DB_USER: str
    DB_PASSWORD: str
    DB_HOST: str = "localhost"
    DB_PORT: int = 3306
    DB_NAME: str
    
    # Configuracion para seguridad y JWT
    SECRET_KEY: str  # Para firmar tokens JWT
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Configuracion para el frontend
    BACKEND_CORS_ORIGINS: list = [
        "http://localhost:3000",      # React
        "http://localhost:5173",      # Vite
        "http://localhost:8080"       # Vue
    ]
    
    # Construcción de la URL de la base de datos
    @property
    def DATABASE_URL(self) -> str:
        """
        Construye la URL de conexión a MariaDB/MySQL
        Formato: mysql://usuario:contraseña@host:puerto/nombre_bd
        """
        return f"mysql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
    
    # Configuracion de Pydantic
    class Config:
        env_file = ".env"           
        case_sensitive = True       
        env_file_encoding = 'utf-8' 
# Instancia única de configuración (Singleton)
settings = Settings()