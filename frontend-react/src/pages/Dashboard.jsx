import { useNavigate } from 'react-router-dom'
import { dashboard_styles } from '../styles/dashboardStyles'

// Componentes de Iconos SVG para que se vea igual a la imagen
const IconPatients = () => (
    <svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="black" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
        <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
        <circle cx="12" cy="7" r="4"></circle>
    </svg>
)

const IconAdd = () => (
    <svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="black" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
        <path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
        <circle cx="8.5" cy="7" r="4"></circle>
        <line x1="20" y1="8" x2="20" y2="14"></line>
        <line x1="23" y1="11" x2="17" y2="11"></line>
    </svg>
)

const IconHistory = () => (
    <svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="black" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
        <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
        <polyline points="14 2 14 8 20 8"></polyline>
        <line x1="12" y1="18" x2="12" y2="12"></line>
        <line x1="9" y1="15" x2="15" y2="15"></line>
    </svg>
)

function Dashboard() {
    const navigate = useNavigate()

    // Función para navegar y animar un poco
    const handleNavigation = (path) => {
        navigate(path)
    }

    return (
        <div style={dashboard_styles.container}>
            {/* Botón Atrás */}
            <div style={dashboard_styles.header}>
                <button 
                    style={dashboard_styles.backButton}
                    onClick={() => navigate('/')} // Vuelve al Login
                >
                    &lt; {/* Símbolo de flecha izquierda */}
                </button>
            </div>

            {/* Contenido Principal */}
            <div style={dashboard_styles.content}>
                <h1 style={dashboard_styles.title}>BIENVENIDO</h1>

                <div style={dashboard_styles.grid}>
                    
                    {/* Tarjeta 1: Pacientes */}
                    <div style={dashboard_styles.card} onClick={() => handleNavigation('/pacientes')}>
                        <div style={dashboard_styles.iconBox}>
                            <IconPatients />
                        </div>
                        <span style={dashboard_styles.label}>Pacientes</span>
                    </div>

                    {/* Tarjeta 2: Agregar */}
                    <div style={dashboard_styles.card} onClick={() => handleNavigation('/agregar')}>
                        <div style={dashboard_styles.iconBox}>
                            <IconAdd />
                        </div>
                        <span style={dashboard_styles.label}>Agregar</span>
                    </div>

                    {/* Tarjeta 3: Historiales */}
                    <div style={dashboard_styles.card} onClick={() => handleNavigation('/historiales')}>
                        <div style={dashboard_styles.iconBox}>
                            <IconHistory />
                        </div>
                        <span style={dashboard_styles.label}>Historiales</span>
                    </div>

                </div>
            </div>

            {/* Decoración inferior */}
            <div style={dashboard_styles.bottomCurve}></div>
        </div>
    )
}

export default Dashboard