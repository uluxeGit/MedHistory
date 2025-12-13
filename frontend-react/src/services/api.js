const API_BASE_URL = "http://127.0.0.1:8000/api/v1"

// Función para obtener el token del localStorage
const getToken = () => localStorage.getItem("access_token")

// Función auxiliar para hacer requests
const apiRequest = async (endpoint, options = {}) => {
  const headers = {
    "Content-Type": "application/json",
    ...options.headers,
  }

  const token = getToken()
  if (token) {
    headers["Authorization"] = `Bearer ${token}`
  }

  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers,
  })

  if (!response.ok) {
    if (response.status === 401) {
      localStorage.removeItem("access_token")
      window.location.href = "/"
    }
    
    let errorDetail = "Error en la solicitud"
    try {
      const errorData = await response.json()
      console.error("Error response:", errorData)
      
      if (response.status === 422 && errorData.detail) {
        if (Array.isArray(errorData.detail)) {
          errorDetail = errorData.detail.map(err => `${err.loc?.join('.')}: ${err.msg}`).join(", ")
        } else {
          errorDetail = errorData.detail
        }
      }
    } catch (e) {
      console.error("No se pudo parsear error:", e)
    }
    
    throw new Error(errorDetail)
  }

  return response.json()
}

// ============================================
// AUTENTICACIÓN
// ============================================
export const authService = {
  login: async (email, password) => {
    
    
    const data = await apiRequest("/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    })
    
    localStorage.setItem("access_token", data.access_token)
    return data
  },

  logout: () => {
    localStorage.removeItem("access_token")
  },

  getCurrentUser: async () => {
    return apiRequest("/auth/me")
  },

  changePassword: async (password_actual, password_nueva, password_confirmacion) => {
    return apiRequest("/auth/change-password", {
      method: "PUT",
      body: JSON.stringify({
        password_actual,
        password_nueva,
        password_confirmacion,
      }),
    })
  },
}

// ============================================
// PACIENTES
// ============================================
export const pacientesService = {
  getAll: async (skip = 0, limit = 100, activos_solo = false) => {
    return apiRequest(
      `/pacientes/?skip=${skip}&limit=${limit}&activos_solo=${activos_solo}`
    )
  },

  search: async (query, skip = 0, limit = 100, activos_solo = true) => {
    return apiRequest(
      `/pacientes/search?q=${query}&skip=${skip}&limit=${limit}&activos_solo=${activos_solo}`
    )
  },

  getById: async (pacienteId) => {
    return apiRequest(`/pacientes/${pacienteId}`)
  },

  getByClave: async (clave) => {
    return apiRequest(`/pacientes/clave/${clave}`)
  },

  create: async (pacienteData) => {
    return apiRequest("/pacientes/", {
      method: "POST",
      body: JSON.stringify(pacienteData),
    })
  },

  update: async (id, data) => {
    // CAMBIO: Usamos apiRequest para que envíe el token y use PUT
    return apiRequest(`/pacientes/${id}`, {
      method: "PUT",
      body: JSON.stringify(data),
    });
  },

  updateContacto: async (pacienteId, contactoData) => {
    return apiRequest(`/pacientes/${pacienteId}/contacto`, {
      method: "PUT",
      body: JSON.stringify(contactoData),
    })
  },

  updateDireccion: async (pacienteId, direccionData) => {
    return apiRequest(`/pacientes/${pacienteId}/direccion`, {
      method: "PUT",
      body: JSON.stringify(direccionData),
    })
  },

  archive: async (pacienteId) => {
    return apiRequest(`/pacientes/${pacienteId}/archivar`, {
      method: "PATCH",
    })
  },

  unarchive: async (pacienteId) => {
    return apiRequest(`/pacientes/${pacienteId}/desarchivar`, {
      method: "PATCH",
    })
  },

  getStats: async () => {
    return apiRequest("/pacientes/stats/general")
  },
}

// ============================================
// HISTORIALES CLÍNICOS
// ============================================
export const historialesService = {
  // Obtener todos los historiales (Si tu backend no tiene un GET / general, esto dará 404)
  // Según tu código de Python, NO tienes un endpoint para "traer todo", solo por paciente.
  getAll: async (limit = 50) => {
    return apiRequest(`/historiales/stats/recientes?limit=${limit}`) 
  },

  // Obtener historiales de un paciente -> RUTA: /historiales/paciente/{id}
  getByPacienteId: async (pacienteId, skip = 0, limit = 50) => {
    return apiRequest(
      `/historiales/paciente/${pacienteId}?skip=${skip}&limit=${limit}`
    )
  },

  // Obtener última consulta -> RUTA: /historiales/paciente/{id}/ultima
  getUltimaConsulta: async (pacienteId) => {
    return apiRequest(`/historiales/paciente/${pacienteId}/ultima`)
  },

  // Obtener historial específico -> RUTA: /historiales/{id}
  getById: async (historialId) => {
    return apiRequest(`/historiales/${historialId}`)
  },

  // Crear historial -> RUTA: /historiales/paciente/{id} (POST)
  create: async (pacienteId, historialData) => {
    return apiRequest(`/historiales/paciente/${pacienteId}`, {
      method: "POST",
      body: JSON.stringify(historialData),
    })
  },

  // Actualizar historial -> RUTA: /historiales/{id}
  update: async (historialId, historialData) => {
    return apiRequest(`/historiales/${historialId}`, {
      method: "PUT",
      body: JSON.stringify(historialData),
    })
  }
}

// ============================================
// EXPORTACIÓN POR DEFECTO
// ============================================
export default {
  authService,
  pacientesService,
  historialesService,
}