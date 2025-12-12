"""
Funciones auxiliares y utilidades generales
"""

from datetime import datetime, date
from typing import Optional, Any
import re
import random
import string


# ============================================
# GENERADORES
# ============================================

def generar_clave_paciente(prefix: str = "PAC") -> str:
    """
    Genera una clave única para un paciente
    
    Args:
        prefix: Prefijo de la clave
        
    Returns:
        Clave en formato: PAC-000001
        
    Example:
        >>> generar_clave_paciente()
        'PAC-000123'
    """
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    random_num = random.randint(100, 999)
    return f"{prefix}-{timestamp[-6:]}{random_num}"


def generar_password_temporal(length: int = 12) -> str:
    """
    Genera una contraseña temporal segura
    
    Args:
        length: Longitud de la contraseña
        
    Returns:
        Contraseña temporal
        
    Example:
        >>> generar_password_temporal()
        'Kp9mL2xQ4vR1'
    """
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    
    # Asegurar al menos 1 de cada tipo
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
    ]
    
    # Completar el resto
    all_chars = lowercase + uppercase + digits
    password += [random.choice(all_chars) for _ in range(length - 3)]
    
    # Mezclar
    random.shuffle(password)
    
    return ''.join(password)


# ============================================
# FORMATEO DE DATOS
# ============================================

def formatear_telefono_mexico(telefono: str) -> str:
    """
    Formatea un número telefónico mexicano
    
    Args:
        telefono: Número sin formatear
        
    Returns:
        Número formateado: 646-123-4567
        
    Example:
        >>> formatear_telefono_mexico("6461234567")
        '646-123-4567'
    """
    # Limpiar
    telefono_limpio = re.sub(r'\D', '', telefono)
    
    # Remover código de país si existe
    if telefono_limpio.startswith('52') and len(telefono_limpio) == 12:
        telefono_limpio = telefono_limpio[2:]
    
    # Formatear
    if len(telefono_limpio) == 10:
        return f"{telefono_limpio[:3]}-{telefono_limpio[3:6]}-{telefono_limpio[6:]}"
    
    return telefono


def formatear_nombre_completo(nombres: str, a_paterno: str, a_materno: Optional[str] = None) -> str:
    """
    Formatea un nombre completo
    
    Args:
        nombres: Nombres
        a_paterno: Apellido paterno
        a_materno: Apellido materno (opcional)
        
    Returns:
        Nombre completo formateado
        
    Example:
        >>> formatear_nombre_completo("Juan Carlos", "Pérez", "García")
        'Juan Carlos Pérez García'
    """
    if a_materno:
        return f"{nombres} {a_paterno} {a_materno}"
    return f"{nombres} {a_paterno}"


def calcular_edad(fecha_nacimiento: date) -> int:
    """
    Calcula la edad a partir de la fecha de nacimiento
    
    Args:
        fecha_nacimiento: Fecha de nacimiento
        
    Returns:
        Edad en años
        
    Example:
        >>> calcular_edad(date(1990, 5, 15))
        34
    """
    hoy = date.today()
    edad = hoy.year - fecha_nacimiento.year
    
    # Ajustar si aún no ha cumplido años este año
    if (hoy.month, hoy.day) < (fecha_nacimiento.month, fecha_nacimiento.day):
        edad -= 1
    
    return edad


# ============================================
# VALIDACIONES
# ============================================

def validar_curp(curp: str) -> bool:
    """
    Valida formato de CURP mexicana
    
    Args:
        curp: CURP a validar
        
    Returns:
        True si es válida
        
    Example:
        >>> validar_curp("PERJ900515HBCRRL09")
        True
    """
    if not curp or len(curp) != 18:
        return False
    
    # Patrón básico de CURP
    pattern = r'^[A-Z]{4}\d{6}[HM][A-Z]{5}[0-9A-Z]\d$'
    return bool(re.match(pattern, curp.upper()))


def validar_rfc(rfc: str) -> bool:
    """
    Valida formato de RFC mexicano
    
    Args:
        rfc: RFC a validar
        
    Returns:
        True si es válido
        
    Example:
        >>> validar_rfc("PERJ900515ABC")
        True
    """
    if not rfc:
        return False
    
    rfc = rfc.upper().strip()
    
    # RFC persona física: 13 caracteres
    if len(rfc) == 13:
        pattern = r'^[A-Z]{4}\d{6}[0-9A-Z]{3}$'
        return bool(re.match(pattern, rfc))
    
    # RFC persona moral: 12 caracteres
    if len(rfc) == 12:
        pattern = r'^[A-Z]{3}\d{6}[0-9A-Z]{3}$'
        return bool(re.match(pattern, rfc))
    
    return False


# ============================================
# CONVERSIONES
# ============================================

def convertir_a_dict_limpio(obj: Any, excluir: list = None) -> dict:
    """
    Convierte un objeto SQLAlchemy a diccionario limpio
    
    Args:
        obj: Objeto a convertir
        excluir: Lista de campos a excluir
        
    Returns:
        Diccionario sin campos internos de SQLAlchemy
    """
    if excluir is None:
        excluir = []
    
    result = {}
    for key in obj.__mapper__.c.keys():
        if key not in excluir:
            value = getattr(obj, key)
            # Convertir datetime a string
            if isinstance(value, (datetime, date)):
                value = value.isoformat()
            result[key] = value
    
    return result


# ============================================
# UTILIDADES DE TEXTO
# ============================================

def sanitizar_texto(texto: str) -> str:
    """
    Limpia y sanitiza un texto
    
    Args:
        texto: Texto a sanitizar
        
    Returns:
        Texto limpio
    """
    if not texto:
        return ""
    
    # Remover espacios extra
    texto = re.sub(r'\s+', ' ', texto)
    
    # Trim
    texto = texto.strip()
    
    return texto


def truncar_texto(texto: str, max_length: int = 100, sufijo: str = "...") -> str:
    """
    Trunca un texto a una longitud máxima
    
    Args:
        texto: Texto a truncar
        max_length: Longitud máxima
        sufijo: Sufijo a agregar si se trunca
        
    Returns:
        Texto truncado
        
    Example:
        >>> truncar_texto("Este es un texto muy largo", 10)
        'Este es...'
    """
    if not texto or len(texto) <= max_length:
        return texto
    
    return texto[:max_length - len(sufijo)] + sufijo


# ============================================
# UTILIDADES DE FECHAS
# ============================================

def fecha_es_valida(fecha_str: str, formato: str = "%Y-%m-%d") -> bool:
    """
    Valida si una cadena es una fecha válida
    
    Args:
        fecha_str: Fecha en formato string
        formato: Formato esperado
        
    Returns:
        True si es válida
        
    Example:
        >>> fecha_es_valida("2024-01-15")
        True
    """
    try:
        datetime.strptime(fecha_str, formato)
        return True
    except ValueError:
        return False


def dias_entre_fechas(fecha1: date, fecha2: date) -> int:
    """
    Calcula los días entre dos fechas
    
    Args:
        fecha1: Primera fecha
        fecha2: Segunda fecha
        
    Returns:
        Número de días
    """
    return abs((fecha2 - fecha1).days)


# ============================================
# UTILIDADES VARIAS
# ============================================

def es_email_valido(email: str) -> bool:
    """
    Valida formato de email
    
    Args:
        email: Email a validar
        
    Returns:
        True si es válido
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def normalizar_codigo_cie(codigo: str) -> str:
    """
    Normaliza un código CIE-10
    
    Args:
        codigo: Código CIE
        
    Returns:
        Código normalizado (mayúsculas, sin espacios)
        
    Example:
        >>> normalizar_codigo_cie("k29.0")
        'K29.0'
    """
    return codigo.strip().upper()
