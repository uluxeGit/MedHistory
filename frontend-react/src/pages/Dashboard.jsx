import { useNavigate } from 'react-router-dom'
import { dashboard_styles } from '../styles/dashboardStyles'
import { IconPatients, IconAdd, IconHistory } from '../assets/Icons'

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