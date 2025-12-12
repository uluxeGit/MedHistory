"""
Router principal de la API v1
Agrupa todos los endpoints
"""

from fastapi import APIRouter
from app.api.v1.endpoints import auth, pacientes, historiales

# Router principal de la API v1
api_router = APIRouter()

# Incluir todos los routers de endpoints
api_router.include_router(
    auth.router,
    prefix="/auth",
    tags=["Autenticación"]
)

api_router.include_router(
    pacientes.router,
    prefix="/pacientes",
    tags=["Pacientes"]
)

api_router.include_router(
    historiales.router,
    prefix="/historiales",
    tags=["Historiales Clínicos"]
)