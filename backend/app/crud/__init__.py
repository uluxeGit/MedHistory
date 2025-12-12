"""
CRUDs del sistema
Operaciones de base de datos organizadas por módulo
"""

# ============================================
# CRUD DE AUTENTICACIÓN Y USUARIOS
# ============================================
from app.crud.auth import (
    # Autenticación
    authenticate_user,
    get_user_by_email,
    get_user_by_id,
    
    # CRUD Usuarios
    create_user,
    get_users,
    update_user,
    change_user_password,
    deactivate_user,
    reactivate_user,
    
    # Roles
    get_rol_by_id,
    get_rol_by_nombre,
    get_all_roles,
    create_rol,
    
    # Permisos
    user_has_role,
    user_can_access_clinical_data,
    user_is_admin,
)

# ============================================
# CRUD DE PACIENTES
# ============================================
from app.crud.paciente import (
    # Crear
    create_paciente,
    
    # Leer/Buscar
    get_paciente_by_id,
    get_paciente_by_clave,
    search_pacientes,
    get_all_pacientes,
    count_pacientes,
    
    # Actualizar
    update_paciente,
    update_paciente_contacto,
    update_paciente_direccion,
    
    # Archivar
    archive_paciente,
    unarchive_paciente,
    
    # Alergias
    add_alergia_paciente,
    remove_alergia_paciente,
    
    # Estadísticas
    get_pacientes_stats,
)

# ============================================
# CRUD DE HISTORIAL CLÍNICO
# ============================================
from app.crud.historial import (
    # Crear
    create_historial_entrada,
    create_historial_completo,
    
    # Leer
    get_historial_by_id,
    get_historial_paciente,
    get_ultima_consulta,
    count_consultas_paciente,
    get_historial_con_detalles,
    
    # Actualizar
    update_historial_entrada,
    
    # Estadísticas
    get_estadisticas_medico,
    get_consultas_recientes,
    
    # Verificaciones
    paciente_tiene_historial,
)


# ============================================
# EXPORTAR TODO
# ============================================
__all__ = [
    # Autenticación
    "authenticate_user",
    "get_user_by_email",
    "get_user_by_id",
    
    # CRUD Usuarios
    "create_user",
    "get_users",
    "update_user",
    "change_user_password",
    "deactivate_user",
    "reactivate_user",
    
    # Roles
    "get_rol_by_id",
    "get_rol_by_nombre",
    "get_all_roles",
    "create_rol",
    
    # Permisos
    "user_has_role",
    "user_can_access_clinical_data",
    "user_is_admin",
    
    # CRUD Pacientes
    "create_paciente",
    "get_paciente_by_id",
    "get_paciente_by_clave",
    "search_pacientes",
    "get_all_pacientes",
    "count_pacientes",
    "update_paciente",
    "update_paciente_contacto",
    "update_paciente_direccion",
    "archive_paciente",
    "unarchive_paciente",
    "add_alergia_paciente",
    "remove_alergia_paciente",
    "get_pacientes_stats",
    
    # CRUD Historial
    "create_historial_entrada",
    "create_historial_completo",
    "get_historial_by_id",
    "get_historial_paciente",
    "get_ultima_consulta",
    "count_consultas_paciente",
    "get_historial_con_detalles",
    "update_historial_entrada",
    "get_estadisticas_medico",
    "get_consultas_recientes",
    "paciente_tiene_historial",
]