"""
Utilidades del sistema
Exporta funciones de seguridad, dependencias y helpers
"""

# ============================================
# SEGURIDAD (Passwords y JWT)
# ============================================
from app.utils.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token,
    create_refresh_token,
    validate_password_strength,
)

# ============================================
# DEPENDENCIAS (FastAPI)
# ============================================
from app.utils.dependencies import (
    oauth2_scheme,
    get_current_user,
    get_current_active_user,
    get_current_user_optional,
    require_role,
    is_admin,
    PaginationParams,
    SearchParams,
)

# ============================================
# HELPERS (Funciones auxiliares)
# ============================================
from app.utils.helpers import (
    # Generadores
    generar_clave_paciente,
    generar_password_temporal,
    
    # Formateo
    formatear_telefono_mexico,
    formatear_nombre_completo,
    calcular_edad,
    
    # Validaciones
    validar_curp,
    validar_rfc,
    es_email_valido,
    
    # Conversiones
    convertir_a_dict_limpio,
    
    # Texto
    sanitizar_texto,
    truncar_texto,
    
    # Fechas
    fecha_es_valida,
    dias_entre_fechas,
    
    # CIE-10
    normalizar_codigo_cie,
)


# ============================================
# EXPORTAR TODO
# ============================================
__all__ = [
    # Seguridad
    "hash_password",
    "verify_password",
    "create_access_token",
    "decode_access_token",
    "create_refresh_token",
    "validate_password_strength",
    
    # Dependencias
    "oauth2_scheme",
    "get_current_user",
    "get_current_active_user",
    "get_current_user_optional",
    "require_role",
    "is_admin",
    "PaginationParams",
    "SearchParams",
    
    # Helpers
    "generar_clave_paciente",
    "generar_password_temporal",
    "formatear_telefono_mexico",
    "formatear_nombre_completo",
    "calcular_edad",
    "validar_curp",
    "validar_rfc",
    "es_email_valido",
    "convertir_a_dict_limpio",
    "sanitizar_texto",
    "truncar_texto",
    "fecha_es_valida",
    "dias_entre_fechas",
    "normalizar_codigo_cie",
]