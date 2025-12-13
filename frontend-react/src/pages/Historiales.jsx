import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { historiales_styles } from '../styles/historialesStyles'
import { historialesService } from '../services/api'
import { SearchIcon, EditIcon, ReportIcon } from '../assets/Icons'
import HistorialModal from '../components/HistorialModal'
import VerHistorialModal from '../components/VerHistorialModal'

function Historiales() {
    const navigate = useNavigate();
    
    const [busqueda, setBusqueda] = useState("");
    const [historiales, setHistoriales] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");
    const [modalAbierto, setModalAbierto] = useState(false);
    const [historialParaEditar, setHistorialParaEditar] = useState(null);
    const [modalVistaAbierto, setModalVistaAbierto] = useState(false);
    const [historialSeleccionado, setHistorialSeleccionado] = useState(null);

    useEffect(() => {
        cargarHistoriales();
    }, []);

    const cargarHistoriales = async () => {
        try {
            setLoading(true);
            const data = await historialesService.getAll();
            setHistoriales(data);
        } catch (err) {
            console.error("Error al cargar historiales:", err);
            setError(err.message || "Error al cargar historiales");
        } finally {
            setLoading(false);
        }
    }
    const abrirVista = async (historial) => {
        try {
            setLoading(true);
            // Traemos el historial completo con todos sus objetos anidados
            const completo = await historialesService.getById(historial.id_historial_clinico);
            setHistorialSeleccionado(completo);
            setModalVistaAbierto(true);
        } catch (err) {
            alert("Error al cargar el detalle: " + err.message);
        } finally {
            setLoading(false);
        }
    };
    const abrirEdicion = async (historial) => {
        try {
            // 1. Llamamos a la API para obtener el detalle completo por ID
            // Asumiendo que tu service tiene un método 'getById'
            const historialCompleto = await historialesService.getById(historial.id_historial_clinico);
            
            // 2. Ahora sí, pasamos el historial completo al estado
            setHistorialParaEditar(historialCompleto);
            setModalAbierto(true);
        } catch (err) {
            alert("Error al obtener el detalle del historial: " + err.message);
        }
    };


    const historialesFiltrados = historiales.filter(h => {
        const nombrePaciente = h.paciente ? `${h.paciente.nombres} ${h.paciente.a_paterno}`.toLowerCase() : "";
        const servicio = (h.tipo_servicio || "").toLowerCase();
        return nombrePaciente.includes(busqueda.toLowerCase()) || servicio.includes(busqueda.toLowerCase());
    });

    const getBadgeStyle = (tipo) => {
        const base = historiales_styles.badge;
        if (tipo === 'Urgencias') return { ...base, backgroundColor: '#fee2e2', color: '#dc2626' };
        return { ...base, backgroundColor: '#e0f2fe', color: '#0284c7' };
    }

    const formatearFecha = (fecha) => {
        if (!fecha) return "N/A";
        return new Date(fecha).toLocaleDateString('es-ES');
    }

    return (
        <div style={historiales_styles.container}>
            <div style={historiales_styles.header}>
                <div style={historiales_styles.title}>
                    <button style={historiales_styles.backButton} onClick={() => navigate('/dashboard')}> &lt; </button>
                    Historiales Clínicos
                </div>

                <div style={{ display: 'flex', gap: '15px', alignItems: 'center' }}>

                    <div style={historiales_styles.searchContainer}>
                        <input 
                            type="text" 
                            placeholder="Buscar paciente..." 
                            style={historiales_styles.searchInput}
                            value={busqueda}
                            onChange={(e) => setBusqueda(e.target.value)}
                        />
                        <div style={historiales_styles.searchIcon}><SearchIcon /></div>
                    </div>
                </div>
            </div>

            {/* Mensaje de Error */}
            {error && <div style={historiales_styles.errorMsg}>{error}</div>}
            <div style={historiales_styles.tableContainer}>
                {loading ? (
                    <p>Cargando...</p>
                ) : (
                    <table style={historiales_styles.table}>
                        <thead>
                            <tr>
                                <th style={historiales_styles.th}>ID</th>
                                <th style={historiales_styles.th}>Fecha</th>
                                <th style={historiales_styles.th}>Paciente</th>
                                <th style={historiales_styles.th}>Análisis</th>
                                <th style={historiales_styles.th}>Médico</th>
                                <th style={historiales_styles.th}>Servicio</th>
                                <th style={historiales_styles.th}>Acciones</th>
                            </tr>
                        </thead>
                        <tbody>
                            {historialesFiltrados.map((item) => (
                                <tr key={item.id_historial_clinico}>
                                    <td style={historiales_styles.td}>#{item.id_historial_clinico}</td>
                                    <td style={historiales_styles.td}>{formatearFecha(item.fecha_hora)}</td>
                                    <td style={historiales_styles.td}>{item.paciente?.nombres} {item.paciente?.a_paterno}</td>
                                    <td style={historiales_styles.td}>{item.analisis_caso?.analisis_caso?.substring(0,20)}...</td>
                                    <td style={historiales_styles.td}>{item.medico?.nombres}</td>
                                    <td style={historiales_styles.td}>
                                        <span style={getBadgeStyle(item.tipo_servicio)}>{item.tipo_servicio}</span>
                                    </td>
                                    <td style={historiales_styles.td}>
                                        <div style={{display: 'flex', gap: '10px'}}>
                                            <button 
                                                style={historiales_styles.actionButton} 
                                                onClick={() => abrirVista(item)}>
                                                    <ReportIcon />
                                            </button>
                                            <button
                                                style={{...historiales_styles.actionButton, color: '#4f46e5'}} 
                                                onClick={() => abrirEdicion(item)}>
                                                    <EditIcon />
                                            </button>
                                        </div>
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                )}
            </div>

            {modalAbierto && (
                <HistorialModal 
                    // SOLUCIÓN AL ERROR: El paciente se saca del historial que estamos editando
                    paciente={historialParaEditar ? historialParaEditar.paciente : null} 
                    historialAEditar={historialParaEditar} 
                    onCerrar={() => setModalAbierto(false)}
                    onHistorialCreado={cargarHistoriales} 
                />
            )}
            {modalVistaAbierto && historialSeleccionado && (
                <VerHistorialModal 
                    historial={historialSeleccionado} 
                    onCerrar={() => setModalVistaAbierto(false)} 
                />
            )}
        </div>
    )
}

export default Historiales