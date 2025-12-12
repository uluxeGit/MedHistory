import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { historiales_styles } from '../styles/historialesStyles'
import { historialesService } from '../services/api'

// Icono de Reporte Médico (Clipboard)
const ReportIcon = () => (
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#333" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
        <path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"></path>
        <rect x="8" y="2" width="8" height="4" rx="1" ry="1"></rect>
        <path d="M9 14h6"></path>
        <path d="M9 18h6"></path>
        <path d="M9 10h6"></path>
    </svg>
)

const SearchIcon = () => (
    <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="black" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
        <circle cx="11" cy="11" r="8"></circle>
        <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
    </svg>
)



function Historiales() {
    const navigate = useNavigate();
    const [busqueda, setBusqueda] = useState("");
    const [historiales, setHistoriales] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    useEffect (() => {
        cargarHistoriales();
    }, []);

    const cargarHistoriales = async () => {
        try {
            setLoading(true);
            setError("");

            const data = await historialesService.getAll();
            console.log("Historiales cargados:", data);

            setHistoriales(data);
        } catch (err) {
            console.error("Error al cargar historiales:", err);
            setError(err.message || "Error al cargar los historiales");
        } finally {
            setLoading(false);
        }
    }

    const historialesFiltrados = historiales.filter(h => {
        const nombrePaciente = h.paciente?.nombres ? `${h.paciente.nombres} ${h.paciente.ap_pat}` : "";
        const diagnostico = h.diagnostico_principal || h.diagnostico || "";

        return (
            nombrePaciente.toLowerCase().includes(busqueda.toLowerCase()) ||
            diagnostico.toLowerCase().includes(busqueda.toLowerCase())
        );
    })

    const getBadgeStyle = (tipo) => {
        const base = historiales_styles.badge
        if (tipo === 'Urgencia') return { ...base, backgroundColor: '#fee2e2', color: '#dc2626' } // Rojo
        if (tipo === 'Control') return { ...base, backgroundColor: '#d1fae5', color: '#059669' } // Verde
        return { ...base, backgroundColor: '#e0f2fe', color: '#0284c7' } // Azul (Default)
    }

    // Formatear fecha
    const formatearFecha = (fecha) => {
        if (!fecha) return "N/A"
        try {
            return new Date(fecha).toLocaleDateString('es-ES')
        } catch {
            return fecha
        }
    }

    return (
        <div style={historiales_styles.container}>
            
            <div style={historiales_styles.header}>
                <div style={historiales_styles.title}>
                    <button style={historiales_styles.backButton} onClick={() => navigate('/dashboard')}>
                        &lt;
                    </button>
                    Historiales
                </div>

                <div style={historiales_styles.searchContainer}>
                    <input 
                        type="text" 
                        placeholder="Buscar paciente o diagnóstico..." 
                        style={historiales_styles.searchInput}
                        value={busqueda}
                        onChange={(e) => setBusqueda(e.target.value)}
                    />
                    <div style={historiales_styles.searchIcon}>
                        <SearchIcon />
                    </div>
                </div>
            </div>
            {/* MENSAJES DE ESTADO */}
            {error && (
                <div style={{
                    backgroundColor: '#fee2e2',
                    color: '#dc2626',
                    padding: '12px',
                    borderRadius: '4px',
                    marginBottom: '16px',
                    textAlign: 'center'
                }}>
                    {error}
                </div>
            )}

            {loading && (
                <div style={{
                    textAlign: 'center',
                    padding: '40px',
                    color: '#666'
                }}>
                    Cargando historiales...
                </div>
            )}

            {/* TABLA */}
            {!loading && !error && (
                <div style={historiales_styles.tableContainer}>
                    <table style={historiales_styles.table}>
                        <thead>
                            <tr>
                                <th style={historiales_styles.th}>#</th>
                                <th style={historiales_styles.th}>Fecha</th>
                                <th style={historiales_styles.th}>Paciente</th>
                                <th style={historiales_styles.th}>Diagnóstico Principal</th>
                                <th style={historiales_styles.th}>Doctor</th>
                                <th style={historiales_styles.th}>Tipo</th>
                                <th style={historiales_styles.th}>Ver</th>
                            </tr>
                        </thead>
                        <tbody>
                            {historialesFiltrados.length > 0 ? (
                                historialesFiltrados.map((item) => (
                                    <tr key={item.id_historial || item.id}>
                                        <td style={historiales_styles.td}>
                                            <b>{item.id_historial || item.id}</b>
                                        </td>
                                        <td style={historiales_styles.td}>
                                            {formatearFecha(item.fecha_visita || item.fecha)}
                                        </td>
                                        <td style={{...historiales_styles.td, fontWeight: '600', color: '#334155'}}>
                                            {item.paciente ? `${item.paciente.nombres} ${item.paciente.ap_pat}` : "N/A"}
                                        </td>
                                        <td style={historiales_styles.td}>
                                            {item.diagnostico_principal || item.diagnostico || "N/A"}
                                        </td>
                                        <td style={historiales_styles.td}>
                                            {item.medico ? `Dr/Dra. ${item.medico.nombres}` : "N/A"}
                                        </td>
                                        <td style={historiales_styles.td}>
                                            <span style={getBadgeStyle(item.tipo_consulta || "Consulta")}>
                                                {item.tipo_consulta || "Consulta"}
                                            </span>
                                        </td>
                                        <td style={historiales_styles.td}>
                                            <button 
                                                style={historiales_styles.actionButton}
                                                onClick={() => navigate(`/historiales/${item.id_historial || item.id}`)}
                                                title="Ver Reporte Completo"
                                            >
                                                <ReportIcon />
                                            </button>
                                        </td>
                                    </tr>
                                ))
                            ) : (
                                <tr>
                                    <td colSpan="7" style={{textAlign: 'center', padding: '20px', color: '#999'}}>
                                        No se encontraron historiales.
                                    </td>
                                </tr>
                            )}
                        </tbody>
                    </table>
                </div>
            )}
        </div>
    )
}

export default Historiales