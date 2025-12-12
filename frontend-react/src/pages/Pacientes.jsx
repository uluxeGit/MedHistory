import { useState, useEffect, useCallback, useMemo } from 'react'
import { useNavigate } from 'react-router-dom'
import { pacientes_styles } from '../styles/pacientesStyles'
import { pacientesService} from '../services/api'
import HistorialModal from '../components/HistorialModal'

// Iconos SVG (Lupa y Acción)
const SearchIcon = () => (
    <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="black" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
        <circle cx="11" cy="11" r="8"></circle>
        <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
    </svg>
)

const ActionIcon = () => (
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#4f46e5" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
        <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path>
        <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path>
    </svg>
)

const HistorialIcon = () => (
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#4f46e5" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
        <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
        <polyline points="14 2 14 8 20 8"></polyline>
        <line x1="16" y1="13" x2="8" y2="13"></line>
        <line x1="16" y1="17" x2="8" y2="17"></line>
        <polyline points="10 9 9 9 8 9"></polyline>
    </svg>
)
// Datos de prueba (Luego esto vendrá de tu Python Backend)

function Pacientes() {
    const navigate = useNavigate()
    const [pacientes, setPacientes] = useState([])
    const [busqueda, setBusqueda] = useState("")
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState("")

    // Estados de modal para crear un historial
    const [modalAbierto, setModalAbierto] = useState(false)
    const [pacienteSeleccionado, setPacienteSeleccionado] = useState(null)

    // Cargar pacientes al montar el componente
    useEffect(() => {
        cargarPacientes()
    }, [])

    const cargarPacientes = useCallback(async () => {
        try {
            setLoading(true)
            const data = await pacientesService.getAll()
            setPacientes(data)
            setError("")
        } catch (err) {
            setError(err.message)
        } finally {
            setLoading(false)
        }
    }, [])

    // Debounce para la búsqueda (evita hacer request en cada tecla)
    useEffect(() => {
        if (busqueda.length === 0) {
            cargarPacientes()
            return
        }

        if (busqueda.length < 2) return

        const timer = setTimeout(async () => {
            try {
                const data = await pacientesService.search(busqueda)
                setPacientes(data)
                setError("")
            } catch (err) {
                setError(err.message)
            }
        }, 500) // Espera 500ms después de que el usuario deje de escribir

        return () => clearTimeout(timer)
    }, [busqueda, cargarPacientes])

    const pacientesFiltrados = useMemo(() => {
        if (!busqueda) return pacientes
        
        const query = busqueda.toLowerCase()
        return pacientes.filter(paciente => 
            `${paciente.nombres} ${paciente.a_paterno}`.toLowerCase().includes(query)
        )
    }, [pacientes, busqueda])

    const handleBusquedaChange = useCallback((e) => {
        setBusqueda(e.target.value)
    }, []);

    const handleCrearHistorial = (paciente) => {
        setPacienteSeleccionado(paciente);
        setModalAbierto(true);
    }

    const handleCerrarModal = () => {
        setModalAbierto(false);
        setPacienteSeleccionado(null);
    }

    const handleHistorialCreado = async () => {
        alert("Historial clínico creado exitosamente.");
        handleCerrarModal();
    }

    return (
        <div style={pacientes_styles.container}>
            <div style={pacientes_styles.header}>
                <div style={pacientes_styles.title}>
                    <button 
                        style={pacientes_styles.backButton} 
                        onClick={() => navigate('/dashboard')}
                    >
                        &lt;
                    </button>
                    Pacientes
                </div>

                <div style={pacientes_styles.searchContainer}>
                    <input
                        type="text"
                        placeholder="Nombre del paciente..."
                        style={pacientes_styles.searchInput}
                        value={busqueda}
                        onChange={handleBusquedaChange}
                    />
                    <div style={pacientes_styles.searchIcon}>
                        <SearchIcon />
                    </div>
                </div>
            </div>

            {error && <p style={{ color: 'red', padding: '1rem' }}>{error}</p>}
            {loading && <p style={{ padding: '1rem' }}>Cargando pacientes...</p>}

            {!loading && !error && (
                <div style={pacientes_styles.tableContainer}>
                    <table style={pacientes_styles.table}>
                        <thead>
                            <tr>
                                <th style={pacientes_styles.th}>#</th>
                                <th style={pacientes_styles.th}>Nombre Completo</th>
                                <th style={pacientes_styles.th}>Clave</th>
                                <th style={pacientes_styles.th}>Teléfono</th>
                                <th style={pacientes_styles.th}>Estado</th>
                                <th style={pacientes_styles.th}>Acciones</th>
                            </tr>
                        </thead>
                        <tbody>
                            {pacientesFiltrados.length === 0 ? (
                                <tr>
                                    <td colSpan="6" style={{ ...pacientes_styles.td, textAlign: 'center', padding: '2rem' }}>
                                        No se encontraron pacientes
                                    </td>
                                </tr>
                            ) : (
                                pacientesFiltrados.map((paciente) => (
                                    <tr key={paciente.id_paciente}>
                                        <td style={pacientes_styles.td}><b>{paciente.id_paciente}</b></td>
                                        <td style={pacientes_styles.td}>
                                            {paciente.nombres} {paciente.a_paterno}
                                        </td>
                                        <td style={pacientes_styles.td}>{paciente.clave}</td>
                                        <td style={pacientes_styles.td}>
                                            {paciente.contacto?.telefono_principal || "N/A"}
                                        </td>
                                        <td style={pacientes_styles.td}>
                                            {paciente.estado ? "Activo" : "Inactivo"}
                                        </td>
                                        <td style={pacientes_styles.td}>
                                            <button
                                                onClick={() => handleCrearHistorial(paciente)}
                                                style={{
                                                    background: 'none',
                                                    border: 'none',
                                                    cursor: 'pointer',
                                                    padding: '5px',
                                                    display: 'flex',
                                                    alignItems: 'center',
                                                    gap: '5px'
                                                }}
                                                title="Crear historial clínico"
                                            >
                                                <HistorialIcon />
                                                <span style={{ color: '#4f46e5', fontSize: '14px' }}>
                                                    Crear Historial
                                                </span>
                                            </button>
                                        </td>
                                    </tr>
                                ))
                            )}
                        </tbody>
                    </table>
                </div>
            )}
            {/* Modal de crear Historial */}
            {
                modalAbierto && pacienteSeleccionado && (
                    <HistorialModal
                        paciente={pacienteSeleccionado}
                        onCerrar={handleCerrarModal}
                        onHistorialCreado={handleHistorialCreado}
                    />
                )
            }
        </div>
    )
}

export default Pacientes
