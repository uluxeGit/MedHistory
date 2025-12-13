import { historial_styles } from '../styles/historial_style';
import { CloseIcon } from '../assets/Icons';

// Componente pequeño para mostrar etiquetas de datos fijos
const DataField = ({ label, value }) => (
    <div style={{ marginBottom: '10px', display: 'flex', borderBottom: '1px solid #f0f0f0', padding: '5px 0' }}>
        <strong style={{ width: '200px', color: '#4b5563' }}>{label}:</strong>
        <span style={{ color: '#1f2937' }}>{value || "No registrado"}</span>
    </div>
);

function VerHistorialModal({ historial, onCerrar }) {
    return (
        <div style={historial_styles.modalOverlay}>
            <div style={{ ...historial_styles.modalContainer, maxWidth: '900px', height: '90vh' }}>
                <div style={historial_styles.modalHeader}>
                    <h2 style={historial_styles.modalTitle}>
                        Resumen Clínico #{historial.id_historial_clinico} - {historial.paciente?.nombres}
                    </h2>
                    <button onClick={onCerrar} style={historial_styles.closeButton}><CloseIcon /></button>
                </div>

                <div style={{ overflowY: 'auto', padding: '30px', backgroundColor: '#fff' }}>
                    
                    {/* SECCIÓN 1: DATOS GENERALES */}
                    <h3 style={{ color: '#4f46e5', borderBottom: '2px solid #4f46e5', marginBottom: '15px' }}>1. Información General</h3>
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '10px' }}>
                        <DataField label="Fecha y Hora" value={new Date(historial.fecha_hora).toLocaleString()} />
                        <DataField label="Servicio" value={historial.tipo_servicio} />
                        <DataField label="Médico" value={`${historial.medico?.nombres} ${historial.medico?.a_paterno}`} />
                        <DataField label="Interrogatorio" value={historial.tipo_interrogatorio} />
                    </div>

                    {/* SECCIÓN 2: PADECIMIENTO ACTUAL */}
                    <h3 style={{ color: '#4f46e5', borderBottom: '2px solid #4f46e5', marginTop: '30px', marginBottom: '15px' }}>2. Padecimiento Actual</h3>
                    <div style={{ padding: '15px', backgroundColor: '#f9fafb', borderRadius: '8px', whiteSpace: 'pre-wrap' }}>
                        {historial.padecimiento_actual?.padecimiento_actual || "Sin descripción"}
                    </div>
                    <p style={{ marginTop: '5px', fontSize: '12px' }}>Ponderación: {historial.padecimiento_actual?.ponderacion}%</p>

                    {/* SECCIÓN 3: INTERROGATORIO POR APARATOS */}
                    <h3 style={{ color: '#4f46e5', borderBottom: '2px solid #4f46e5', marginTop: '30px', marginBottom: '15px' }}>3. Interrogatorio por Aparatos</h3>
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
                        {Object.entries(historial.interrogatorio_aparatos || {}).map(([key, value]) => (
                            key !== 'id_int_aparat_sist' && key !== 'ponderacion' && value && (
                                <div key={key}>
                                    <label style={{ fontWeight: 'bold', textTransform: 'capitalize', fontSize: '13px' }}>{key.replace(/_/g, ' ')}</label>
                                    <p style={{ margin: '2px 0', fontSize: '14px' }}>{value}</p>
                                </div>
                            )
                        ))}
                    </div>

                    {/* SECCIÓN 4: EXPLORACIÓN FÍSICA */}
                    <h3 style={{ color: '#4f46e5', borderBottom: '2px solid #4f46e5', marginTop: '30px', marginBottom: '15px' }}>4. Exploración Física</h3>
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: '15px', backgroundColor: '#f3f4f6', padding: '15px', borderRadius: '8px' }}>
                        <DataField label="Peso" value={`${historial.exploracion_fisica?.peso} kg`} />
                        <DataField label="Talla" value={`${historial.exploracion_fisica?.talla} cm`} />
                        <DataField label="FC" value={historial.exploracion_fisica?.frecuencia_cardiaca} />
                        <DataField label="FR" value={historial.exploracion_fisica?.frecuencia_respiratoria} />
                    </div>

                    {/* SECCIÓN 5: ANÁLISIS DEL CASO */}
                    <h3 style={{ color: '#4f46e5', borderBottom: '2px solid #4f46e5', marginTop: '30px', marginBottom: '15px' }}>5. Análisis y Diagnóstico</h3>
                    <div style={{ padding: '15px', borderLeft: '4px solid #4f46e5', backgroundColor: '#eff6ff', fontStyle: 'italic' }}>
                        {historial.analisis_caso?.analisis_caso || "No se registró análisis final."}
                    </div>

                    <div style={{ marginTop: '40px', textAlign: 'right' }}>
                        <button onClick={onCerrar} style={historial_styles.button('primary')}>Cerrar Vista</button>
                    </div>
                </div>
            </div>
        </div>
    );
}

export default VerHistorialModal;