import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { login_styles } from '../styles/loginStyles'
import { authService } from '../services/api'


function Login() {
  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")
  const [error, setError] = useState("")
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()

  const handleLogin = async (e) => {
    e.preventDefault()
    setError("")
    setLoading(true)

    try {
      // Petición REAL a tu backend Python
      const data = await authService.login(email, password)
      console.log("Login exitoso:", data)

      navigate('/dashboard')
    } catch (err) {
      setError(err.message || "Error en el inicio de sesión")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={login_styles.container}>
      <div style={login_styles.leftPanel}>
        <h1 style={login_styles.logoPlaceholder}></h1>
      </div>

      <div style={login_styles.rightPanel}>
        <div style={login_styles.formBox}>
          <h2 style={login_styles.title}>Bienvenido</h2>

          {error && <p style={{ color: 'red', textAlign: 'center' }}>{error}</p>}

          <form onSubmit={handleLogin}>
            <input
              type="text"
              placeholder="Email"
              style={login_styles.input}
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              disabled={loading}
            />

            <input
              type="password"
              placeholder="Contraseña"
              style={login_styles.input}
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              disabled={loading}
            />

            <button
              type="submit"
              style={login_styles.button}
              disabled={loading}
            >
              {loading ? "Iniciando..." : "Iniciar Sesión"}
            </button>
          </form>
        </div>
      </div>
    </div>
  )
}

export default Login