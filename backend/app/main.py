# python3 -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

import os
import sys
from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
import uvicorn

# Agregar la carpeta padre al path de Python
sys.path.insert(0, str(Path(__file__).parent.parent))

# Importar routers
from app.api.v1.router import api_router
from app.db.database import engine
from app.models import Base

# Cargar variables de entorno
load_dotenv()

# Crear tablas si no existen
Base.metadata.create_all(bind=engine)

# Crear aplicación FastAPI
app = FastAPI(
    title="Historiales Clínicos API",
    description="API para gestionar historiales clínicos de pacientes",
    version="1.0.0"
)

# ============================================
# CONFIGURACIÓN DE CORS
# ============================================
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:8080",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    max_age=3600,
)

# ============================================
# INCLUIR ROUTERS
# ============================================
app.include_router(api_router, prefix="/api/v1")

# ============================================
# HEALTH CHECK
# ============================================
@app.get("/health")
def health_check():
    """Verificar que el servidor está funcionando"""
    return {"status": "ok", "message": "Backend funcionando correctamente"}

@app.get("/")
def root():
    """Endpoint raíz"""
    return {
        "message": "Bienvenido a la API de Historiales Clínicos",
        "docs": "/docs",
        "redoc": "/redoc"
    }

# ============================================
# MANEJO DE ERRORES GLOBAL
# ============================================
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Manejador global de excepciones"""
    import traceback
    print(f"Error no manejado: {exc}")
    traceback.print_exc()
    
    return JSONResponse(
        status_code=500,
        content={
            "detail": str(exc),
            "type": type(exc).__name__
        }
    )

if __name__ == "__main__":
    print("Iniciando servidor en http://127.0.0.1:8000")
    print("Documentación en http://127.0.0.1:8000/docs")
    print("CORS habilitado para:", origins)
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)