import { useState } from 'react';
import { historialesService } from '../services/api';
import { historial_styles } from '../styles/historial_style';

// --- Iconos y Estilos (Se mantienen para no romper el diseño) ---
const CloseIcon = () => (
    <svg 
        width="24" 
        height="24" 
        viewBox="0 0 24 24" 
        fill="none" 
        stroke="#dc2626" // Color Rojo
        strokeWidth="3"  // Un poco más grueso para que resalte
        strokeLinecap="round" 
        strokeLinejoin="round"
    >
        <line x1="18" y1="6" x2="6" y2="18"></line>
        <line x1="6" y1="6" x2="18" y2="18"></line>
    </svg>
);

function HistorialModal({ paciente, onCerrar, onHistorialCreado }) {
    const [step, setStep] = useState(1);
    const [loading, setLoading] = useState(false);
    const totalpasos = 5;

    // Estado plano para facilitar el manejo de inputs en React
    const [formData, setFormData] = useState({
        // Datos Visita
        tipo_servicio: "Consulta Externa",
        tipo_interrogatorio: "",
        // Padecimiento
        padecimiento_actual: "", ponderacion_pad: 0,
        // Interrogatorio
        aparat_digestivo: "", aparat_cardiovascular: "", aparat_respiratorio: "", aparat_genitourinario: "",
        organo_sentidos: "", musculo_esqueletico: "", piel_anexos: "", sistema_endocrino: "",
        sistema_nervioso: "", esfera_psiquica: "", ponderacion_int: 0,
        // Exploración
        peso: "", talla: "", paralisis_cerebral: "", frecuencia_cardiaca: "", frecuencia_respiratoria: "",
        inspec_general: "", piel_faneras: "", pelo: "", unas: "", otros: "", cabeza: "", cuello: "",
        torax: "", abdomen: "", genitales: "", ano_recto: "", extrem_sup: "", extrem_inf: "",
        colum_verteb: "", aparat_vasc_perif: "", esf_psico: "", fenom_auto: "", areas_resequedad: "",
        areas_hipersudoracion: "", temp_uniforme: "", ponderacion_exp: 0,
        // Análisis
        analisis_caso: ""
    });

    const handleInputChange = (e) => {
        const { name, value } = e.target;
        setFormData(prev => ({ ...prev, [name]: value }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        //Si no es el último paso, avanza y no guarda
        if (step < totalpasos) {
            setStep(prev => prev + 1);
            return;
        }
        setLoading(true);

        try {
            // CONSTRUCCIÓN DEL OBJETO SEGÚN TU SCHEMA HistorialClinicoCreate
            const payload = {
                id_paciente: paciente.id_paciente,
                tipo_servicio: formData.tipo_servicio,
                tipo_interrogatorio: formData.tipo_interrogatorio || null,
                
                // Mapeo 1-a-1: PadecimientoActualCreate
                padecimiento_actual: {
                    padecimiento_actual: formData.padecimiento_actual || null,
                    ponderacion: parseInt(formData.ponderacion_pad) || 0
                },
                
                // Mapeo 1-a-1: InterrogatorioAparatosCreate
                interrogatorio_aparatos: {
                    aparat_digestivo: formData.aparat_digestivo || null,
                    aparat_cardiovascular: formData.aparat_cardiovascular || null,
                    aparat_respiratorio: formData.aparat_respiratorio || null,
                    aparat_genitourinario: formData.aparat_genitourinario || null,
                    organo_sentidos: formData.organo_sentidos || null,
                    musculo_esqueletico: formData.musculo_esqueletico || null,
                    piel_anexos: formData.piel_anexos || null,
                    sistema_endocrino: formData.sistema_endocrino || null,
                    sistema_nervioso: formData.sistema_nervioso || null,
                    esfera_psiquica: formData.esfera_psiquica || null,
                    ponderacion: parseInt(formData.ponderacion_int) || 0
                },

                // Mapeo 1-a-1: ExploracionFisicaCreate
                exploracion_fisica: {
                    peso: formData.peso || null,
                    talla: formData.talla || null,
                    paralisis_cerebral: formData.paralisis_cerebral || null,
                    frecuencia_cardiaca: formData.frecuencia_cardiaca || null,
                    frecuencia_respiratoria: formData.frecuencia_respiratoria || null,
                    inspec_general: formData.inspec_general || null,
                    piel_faneras: formData.piel_faneras || null,
                    pelo: formData.pelo || null,
                    unas: formData.unas || null,
                    otros: formData.otros || null,
                    cabeza: formData.cabeza || null,
                    cuello: formData.cuello || null,
                    torax: formData.torax || null,
                    abdomen: formData.abdomen || null,
                    genitales: formData.genitales || null,
                    ano_recto: formData.ano_recto || null,
                    extrem_sup: formData.extrem_sup || null,
                    extrem_inf: formData.extrem_inf || null,
                    colum_verteb: formData.colum_verteb || null,
                    aparat_vasc_perif: formData.aparat_vasc_perif || null,
                    esf_psico: formData.esf_psico || null,
                    fenom_auto: formData.fenom_auto || null,
                    areas_resequedad: formData.areas_resequedad || null,
                    areas_hipersudoracion: formData.areas_hipersudoracion || null,
                    temp_uniforme: formData.temp_uniforme || null,
                    ponderacion: parseInt(formData.ponderacion_exp) || 0
                },

                // Mapeo 1-a-1: AnalisisCasoCreate
                analisis_caso: {
                    analisis_caso: formData.analisis_caso || null
                },

                // Listas N-N inicializadas vacías como pide el schema
                diagnosticos: [],
                tratamientos: [],
                laboratorios: [],
                terapeuticas: []
            };

            const response = await historialesService.create(paciente.id_paciente, payload);
            onHistorialCreado?.(response);
            alert("¡Historial clínico guardado exitosamente!");
            onCerrar();
        } catch (error) {
            alert(`Error al guardar: ${error.response?.data?.detail || error.message}`);
        } finally {
            setLoading(false);
        }
    };

    // --- Renders de Secciones (Ordenado por pasos) ---
    const renderStep = () => {
        switch(step) {
            case 1: return (
                <div style={historial_styles.formGrid}>
                    <div style={historial_styles.formGroup}>
                        <label style={historial_styles.label}>Tipo de Servicio *</label>
                        <select name="tipo_servicio" value={formData.tipo_servicio} onChange={handleInputChange} style={historial_styles.input}>
                            <option value="Consulta Externa">Consulta Externa</option>
                            <option value="Urgencias">Urgencias</option>
                            <option value="Hospitalización">Hospitalización</option>
                            <option value="Cirugía">Cirugía</option>
                        </select>
                    </div>
                    <div style={historial_styles.formGroup}>
                        <label style={historial_styles.label}>Tipo de Interrogatorio</label>
                        <input name="tipo_interrogatorio" value={formData.tipo_interrogatorio} onChange={handleInputChange} style={historial_styles.input} placeholder="Directo/Mixto" />
                    </div>
                </div>
            );
            case 2: return (
                <div style={{display: 'flex', flexDirection: 'column', gap: '20px'}}>
                    <div style={historial_styles.formGroup}>
                        <label style={historial_styles.label}>Descripción del Padecimiento Actual</label>
                        <textarea name="padecimiento_actual" value={formData.padecimiento_actual} onChange={handleInputChange} style={{...historial_styles.textarea, minHeight: '150px'}} />
                    </div>
                    <div style={{width: '200px'}}><label style={historial_styles.label}>Ponderación (0-100)</label>
                        <input type="number" name="ponderacion_pad" value={formData.ponderacion_pad} onChange={handleInputChange} style={historial_styles.input} />
                    </div>
                </div>
            );
            case 3: return (
                <div style={historial_styles.formGrid}>
                    {['aparat_digestivo', 'aparat_cardiovascular', 'aparat_respiratorio', 'aparat_genitourinario', 'organo_sentidos', 'musculo_esqueletico', 'piel_anexos', 'sistema_endocrino', 'sistema_nervioso', 'esfera_psiquica'].map(field => (
                        <div key={field} style={historial_styles.formGroup}>
                            <label style={historial_styles.label}>{field.replace('_', ' ').toUpperCase()}</label>
                            <textarea name={field} value={formData[field]} onChange={handleInputChange} style={historial_styles.textarea} />
                        </div>
                    ))}
                    <div style={historial_styles.formGroup}><label style={historial_styles.label}>Ponderación Interrogatorio</label>
                        <input type="number" name="ponderacion_int" value={formData.ponderacion_int} onChange={handleInputChange} style={historial_styles.input} />
                    </div>
                </div>
            );
            case 4: return (
                <div>
                    <h4 style={{color: '#4f46e5', marginBottom: '15px'}}>Signos Vitales y Regiones</h4>
                    <div style={historial_styles.formGrid}>
                        {['peso', 'talla', 'frecuencia_cardiaca', 'frecuencia_respiratoria', 'inspec_general', 'cabeza', 'cuello', 'torax', 'abdomen', 'extrem_sup', 'extrem_inf'].map(field => (
                            <div key={field} style={historial_styles.formGroup}>
                                <label style={historial_styles.label}>{field.replace('_', ' ').toUpperCase()}</label>
                                <input name={field} value={formData[field]} onChange={handleInputChange} style={historial_styles.input} />
                            </div>
                        ))}
                    </div>
                </div>
            );
            case 5: return (
                <div style={historial_styles.formGroup}>
                    <label style={historial_styles.label}>Análisis y Conclusiones del Caso</label>
                    <textarea name="analisis_caso" value={formData.analisis_caso} onChange={handleInputChange} style={{...historial_styles.textarea, minHeight: '250px'}} />
                </div>
            );
            default: return null;
        }
    };

    return (
        <div style={historial_styles.modalOverlay} onClick={onCerrar}>
            <div style={historial_styles.modalContainer} onClick={e => e.stopPropagation()}>
                <div style={historial_styles.modalHeader}>
                    <h2 style={historial_styles.modalTitle}>Nuevo Historial: {paciente?.nombres}</h2>
                    <button style={historial_styles.closeButton} onClick={onCerrar}><CloseIcon /></button>
                </div>

                <div style={historial_styles.stepIndicator}>
                    {['General', 'Padecimiento', 'Aparatos', 'Exploración', 'Análisis'].map((label, i) => (
                        <div key={i} style={historial_styles.stepItem(step === i+1, i+1 < step)} onClick={() => setStep(i+1)}>
                            {i+1}. {label}
                        </div>
                    ))}
                </div>

                <form onSubmit={handleSubmit} style={{display: 'flex', flexDirection: 'column', flex: 1, overflow: 'hidden'}}>
                    <div style={historial_styles.modalBody}>{renderStep()}</div>
                    
                    <div style={historial_styles.modalFooter}>
                        <button type="button" onClick={() => setStep(s => s - 1)} disabled={step === 1} style={historial_styles.button()}>Anterior</button>
                        <div style={{display: 'flex', gap: '10px'}}>
                            <button type="button" onClick={onCerrar} style={historial_styles.button('danger')}>Cancelar</button>
                            {step < 5 ? (
                                <button type="button" onClick={() => setStep(s => s + 1)} style={historial_styles.button('secondary')}>Siguiente</button>
                            ) : (
                                <button type="submit" disabled={loading} style={historial_styles.button('primary')}>
                                    {loading ? "Guardando..." : "Finalizar y Guardar"}
                                </button>
                            )}
                        </div>
                    </div>
                </form>
            </div>
        </div>
    );
}

export default HistorialModal;