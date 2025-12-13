import { useState, useEffect, useCallback, useMemo } from 'react'
import { useNavigate } from 'react-router-dom'
import { pacientes_styles } from '../styles/pacientesStyles'
import { pacientesService} from '../services/api'
import { SearchIcon, HistorialIcon, EditIcon } from '../assets/Icons'
import HistorialModal from '../components/HistorialModal'
import PacienteModal from '../components/PacienteModal'

function Pacientes() {
    const navigate = useNavigate();
    const [pacientes, setPacientes] = useState([]);
    const [busqueda, setBusqueda] = useState("");
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");
    const [modalPacienteAbierto, setModalPacienteAbierto] = useState(false);
    const [pacienteAEditar, setPacienteAEditar] = useState(null);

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
    };

    const handleCerrarModal = () => {
        setModalAbierto(false);
        setPacienteSeleccionado(null);
    };

    const handleHistorialCreado = async () => {
        alert("Historial clínico creado exitosamente.");
        handleCerrarModal();
    };

    const handleEditarPaciente = async (paciente) => {
        try {
        setLoading(true);
        
        const pacienteCompleto = await pacientesService.getById(paciente.id_paciente);
        
        setPacienteAEditar(pacienteCompleto);
        setModalPacienteAbierto(true);
    } catch (err) {
        alert("Error al cargar los datos detallados: " + err.message);
    } finally {
        setLoading(false);
    }
    };

    const handlePacienteActualizado = () => {
        cargarPacientes(); // Refrescamos la tabla
        setModalPacienteAbierto(false);
        setPacienteAEditar(null);
    };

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
                                            <button
                                                onClick={() => handleEditarPaciente(paciente)}
                                                style={{
                                                    background: 'none',
                                                    border: 'none',
                                                    cursor: 'pointer',
                                                    padding: '5px',
                                                    display: 'flex',
                                                    alignItems: 'center',
                                                    gap: '5px'
                                                }}
                                                title="Actualizar datos del paciente"
                                            >
                                                <EditIcon />
                                                <span style={{ color: '#000000ff', fontSize: '14px' }}>
                                                    Act. Paciente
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
            };
            {modalPacienteAbierto && (
                <PacienteModal 
                    paciente={pacienteAEditar} 
                    onCerrar={() => setModalPacienteAbierto(false)} 
                    onActualizado={handlePacienteActualizado}
                />
            )};
        </div>
    )
}

export default Pacientes
