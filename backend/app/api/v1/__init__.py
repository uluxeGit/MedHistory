"""
API versión 1
"""

from app.api.v1.router import api_router

__all__ = ["api_router"]


# backend/app/api/v1/endpoints/__init__.py
"""
Endpoints de la API
"""

from app.api.v1.endpoints import auth, pacientes, historiales

__all__ = ["auth", "pacientes", "historiales"]