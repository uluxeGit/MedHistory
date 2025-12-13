import { useState, useEffect } from 'react';
import { historialesService } from '../services/api';
import { historial_styles } from '../styles/historial_style';
import { CloseIcon } from '../assets/Icons';


function HistorialModal({ paciente, onCerrar, onHistorialCreado, historialAEditar}) {
    const [step, setStep] = useState(1);
    const [loading, setLoading] = useState(false);
    const isEditMode = !!historialAEditar;
    const totalSteps = 5;

    // ESTADO COMPLETO CON TODOS LOS CAMPOS DE TU SCHEMA
    const [formData, setFormData] = useState({
        // Paso 1: Datos Básicos
        tipo_servicio: "Consulta Externa",
        tipo_interrogatorio: "",
        
        // Paso 2: Padecimiento
        padecimiento_actual: "", 
        ponderacion_pad: 0,
        
        // Paso 3: Interrogatorio por Aparatos
        aparat_digestivo: "", aparat_cardiovascular: "", aparat_respiratorio: "", 
        aparat_genitourinario: "", organo_sentidos: "", musculo_esqueletico: "", 
        piel_anexos: "", sistema_endocrino: "", sistema_nervioso: "", 
        esfera_psiquica: "", ponderacion_int: 0,
        
        // Paso 4: Exploración Física
        peso: "", talla: "", paralisis_cerebral: "", frecuencia_cardiaca: "", 
        frecuencia_respiratoria: "", inspec_general: "", piel_faneras: "", 
        pelo: "", unas: "", otros: "", cabeza: "", cuello: "", torax: "", 
        abdomen: "", genitales: "", ano_recto: "", extrem_sup: "", extrem_inf: "", 
        colum_verteb: "", aparat_vasc_perif: "", esf_psico: "", fenom_auto: "", 
        areas_resequedad: "", areas_hipersudoracion: "", temp_uniforme: "", 
        ponderacion_exp: 0,
        
        // Paso 5: Análisis
        analisis_caso: ""
    });

    useEffect(() => {
        if (isEditMode && historialAEditar) {
            console.log("DATOS RAW DE LA API:", historialAEditar); // Revisa esto en la consola
            setFormData({
                // Datos básicos (Nivel superior)
                tipo_servicio: historialAEditar.tipo_servicio || "Consulta Externa",
                tipo_interrogatorio: historialAEditar.tipo_interrogatorio || "",

                // Paso 2: Padecimiento (Accediendo al objeto anidado)
                padecimiento_actual: historialAEditar.padecimiento_actual?.padecimiento_actual || "",
                ponderacion_pad: historialAEditar.padecimiento_actual?.ponderacion || 0,

                // Paso 3: Interrogatorio (Mapeo uno por uno para evitar errores de nombres)
                aparat_digestivo: historialAEditar.interrogatorio_aparatos?.aparat_digestivo || "",
                aparat_cardiovascular: historialAEditar.interrogatorio_aparatos?.aparat_cardiovascular || "",
                aparat_respiratorio: historialAEditar.interrogatorio_aparatos?.aparat_respiratorio || "",
                aparat_genitourinario: historialAEditar.interrogatorio_aparatos?.aparat_genitourinario || "",
                organo_sentidos: historialAEditar.interrogatorio_aparatos?.organo_sentidos || "",
                musculo_esqueletico: historialAEditar.interrogatorio_aparatos?.musculo_esqueletico || "",
                piel_anexos: historialAEditar.interrogatorio_aparatos?.piel_anexos || "",
                sistema_endocrino: historialAEditar.interrogatorio_aparatos?.sistema_endocrino || "",
                sistema_nervioso: historialAEditar.interrogatorio_aparatos?.sistema_nervioso || "",
                esfera_psiquica: historialAEditar.interrogatorio_aparatos?.esfera_psiquica || "",
                ponderacion_int: historialAEditar.interrogatorio_aparatos?.ponderacion || 0,

                // Paso 4: Exploración Física
                peso: historialAEditar.exploracion_fisica?.peso || "",
                talla: historialAEditar.exploracion_fisica?.talla || "",
                paralisis_cerebral: historialAEditar.exploracion_fisica?.paralisis_cerebral || "",
                frecuencia_cardiaca: historialAEditar.exploracion_fisica?.frecuencia_cardiaca || "",
                frecuencia_respiratoria: historialAEditar.exploracion_fisica?.frecuencia_respiratoria || "",
                inspec_general: historialAEditar.exploracion_fisica?.inspec_general || "",
                piel_faneras: historialAEditar.exploracion_fisica?.piel_faneras || "",
                pelo: historialAEditar.exploracion_fisica?.pelo || "",
                unas: historialAEditar.exploracion_fisica?.unas || "",
                otros: historialAEditar.exploracion_fisica?.otros || "",
                cabeza: historialAEditar.exploracion_fisica?.cabeza || "",
                cuello: historialAEditar.exploracion_fisica?.cuello || "",
                torax: historialAEditar.exploracion_fisica?.torax || "",
                abdomen: historialAEditar.exploracion_fisica?.abdomen || "",
                genitales: historialAEditar.exploracion_fisica?.genitales || "",
                ano_recto: historialAEditar.exploracion_fisica?.ano_recto || "",
                extrem_sup: historialAEditar.exploracion_fisica?.extrem_sup || "",
                extrem_inf: historialAEditar.exploracion_fisica?.extrem_inf || "",
                colum_verteb: historialAEditar.exploracion_fisica?.colum_verteb || "",
                aparat_vasc_perif: historialAEditar.exploracion_fisica?.aparat_vasc_perif || "",
                esf_psico: historialAEditar.exploracion_fisica?.esf_psico || "",
                fenom_auto: historialAEditar.exploracion_fisica?.fenom_auto || "",
                areas_resequedad: historialAEditar.exploracion_fisica?.areas_resequedad || "",
                areas_hipersudoracion: historialAEditar.exploracion_fisica?.areas_hipersudoracion || "",
                temp_uniforme: historialAEditar.exploracion_fisica?.temp_uniforme || "",
                ponderacion_exp: historialAEditar.exploracion_fisica?.ponderacion || 0,

                // Paso 5: Análisis
                analisis_caso: historialAEditar.analisis_caso?.analisis_caso || ""
            });
        }
    }, [historialAEditar, isEditMode]);

    const handleInputChange = (e) => {
        const { name, value } = e.target;
        setFormData(prev => ({ ...prev, [name]: value }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        //Verificar si TODO está vacío antes de enviar
        const camposIgnorar = ['tipo_servicio', 'ponderacion_pad', 'ponderacion_int', 'ponderacion_exp'];
        
        const tieneContenido = Object.keys(formData).some(key => {
            // Si el campo no está en la lista de ignorar y tiene texto...
            if (!camposIgnorar.includes(key)) {
                const valor = formData[key];
                return valor && valor.toString().trim() !== "";
            }
            return false;
        });

        if (!tieneContenido) {
            alert("No puedes guardar un historial completamente vacío. Por favor, completa al menos un campo clínico.");
            return;
        }    
        
        if (step < totalSteps) {
            setStep(prev => prev + 1);
            return;
        }

        setLoading(true);
        try {
            const payload = {
                id_paciente: paciente?.id_paciente || historialAEditar?.id_paciente,
                tipo_servicio: formData.tipo_servicio,
                tipo_interrogatorio: formData.tipo_interrogatorio || null,
                padecimiento_actual: {
                    padecimiento_actual: formData.padecimiento_actual || null,
                    ponderacion: parseInt(formData.ponderacion_pad) || 0
                },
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
                exploracion_fisica: {
                    peso: formData.peso || null, talla: formData.talla || null,
                    paralisis_cerebral: formData.paralisis_cerebral || null,
                    frecuencia_cardiaca: formData.frecuencia_cardiaca || null,
                    frecuencia_respiratoria: formData.frecuencia_respiratoria || null,
                    inspec_general: formData.inspec_general || null,
                    piel_faneras: formData.piel_faneras || null, pelo: formData.pelo || null, 
                    unas: formData.unas || null, otros: formData.otros || null, 
                    cabeza: formData.cabeza || null, cuello: formData.cuello || null,
                    torax: formData.torax || null, abdomen: formData.abdomen || null, 
                    genitales: formData.genitales || null, ano_recto: formData.ano_recto || null, 
                    extrem_sup: formData.extrem_sup || null, extrem_inf: formData.extrem_inf || null,
                    colum_verteb: formData.colum_verteb || null, aparat_vasc_perif: formData.aparat_vasc_perif || null,
                    esf_psico: formData.esf_psico || null, fenom_auto: formData.fenom_auto || null,
                    areas_resequedad: formData.areas_resequedad || null, areas_hipersudoracion: formData.areas_hipersudoracion || null,
                    temp_uniforme: formData.temp_uniforme || null, ponderacion: parseInt(formData.ponderacion_exp) || 0
                },
                analisis_caso: { analisis_caso: formData.analisis_caso || null },
                diagnosticos: [], tratamientos: [], laboratorios: [], terapeuticas: []
            };

            if (isEditMode) {
                await historialesService.update(historialAEditar.id_historial_clinico, payload);
                alert("¡Historial actualizado correctamente!");
            } else {
                await historialesService.create(paciente.id_paciente, payload);
                alert("¡Historial clínico guardado!");
            }
            onHistorialCreado?.();
            onCerrar();
        } catch (error) {
            alert(`Error: ${error.message}`);
        } finally {
            setLoading(false);
        }
    };

    const renderStepContent = () => {
        switch (step) {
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
                        <input name="tipo_interrogatorio" value={formData.tipo_interrogatorio} onChange={handleInputChange} style={historial_styles.input} placeholder="Directo / Indirecto" />
                    </div>
                </div>
            );
            case 2: return (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
                    <div style={historial_styles.formGroup}>
                        <label style={historial_styles.label}>Descripción del Padecimiento Actual</label>
                        <textarea name="padecimiento_actual" value={formData.padecimiento_actual} onChange={handleInputChange} style={{ ...historial_styles.textarea, minHeight: '180px' }} />
                    </div>
                    <div style={{ width: '200px' }}>
                        <label style={historial_styles.label}>Ponderación (0-100)</label>
                        <input type="number" name="ponderacion_pad" value={formData.ponderacion_pad} onChange={handleInputChange} style={historial_styles.input} />
                    </div>
                </div>
            );
            case 3: return (
                <div style={historial_styles.formGrid}>
                    {['aparat_digestivo', 'aparat_cardiovascular', 'aparat_respiratorio', 'aparat_genitourinario', 'organo_sentidos', 'musculo_esqueletico', 'piel_anexos', 'sistema_endocrino', 'sistema_nervioso', 'esfera_psiquica'].map(f => (
                        <div key={f} style={historial_styles.formGroup}>
                            <label style={historial_styles.label}>{f.replace(/_/g, ' ').toUpperCase()}</label>
                            <textarea name={f} value={formData[f]} onChange={handleInputChange} style={historial_styles.textarea} />
                        </div>
                    ))}
                    <div style={historial_styles.formGroup}>
                        <label style={historial_styles.label}>Ponderación Interrogatorio</label>
                        <input type="number" name="ponderacion_int" value={formData.ponderacion_int} onChange={handleInputChange} style={historial_styles.input} />
                    </div>
                </div>
            );
            case 4: return (
                <div style={historial_styles.formGrid}>
                    {['peso', 'talla', 'paralisis_cerebral', 'frecuencia_cardiaca', 'frecuencia_respiratoria', 'inspec_general', 'piel_faneras', 'pelo', 'unas', 'otros', 'cabeza', 'cuello', 'torax', 'abdomen', 'genitales', 'ano_recto', 'extrem_sup', 'extrem_inf', 'colum_verteb', 'aparat_vasc_perif', 'esf_psico', 'fenom_auto', 'areas_resequedad', 'areas_hipersudoracion', 'temp_uniforme'].map(f => (
                        <div key={f} style={historial_styles.formGroup}>
                            <label style={historial_styles.label}>{f.replace(/_/g, ' ').toUpperCase()}</label>
                            <input name={f} value={formData[f]} onChange={handleInputChange} style={historial_styles.input} />
                        </div>
                    ))}
                    <div style={historial_styles.formGroup}>
                        <label style={historial_styles.label}>Ponderación Exploración</label>
                        <input type="number" name="ponderacion_exp" value={formData.ponderacion_exp} onChange={handleInputChange} style={historial_styles.input} />
                    </div>
                </div>
            );
            case 5: return (
                <div style={historial_styles.formGroup}>
                    <label style={historial_styles.label}>Análisis Final del Caso</label>
                    <textarea name="analisis_caso" value={formData.analisis_caso} onChange={handleInputChange} style={{ ...historial_styles.textarea, minHeight: '300px' }} />
                </div>
            );
            default: return null;
        }
    };

    return (
        <div style={historial_styles.modalOverlay} onClick={onCerrar}>
            <div style={historial_styles.modalContainer} onClick={e => e.stopPropagation()}>
                <div style={historial_styles.modalHeader}>
                    <h2 style={historial_styles.modalTitle}>{isEditMode ? `Actualizando Historial #${historialAEditar.id_historial_clinico}` : `Nuevo Historial: ${paciente?.nombres}`}</h2>
                    <button style={historial_styles.closeButton} onClick={onCerrar}><CloseIcon /></button>
                </div>
                <div style={historial_styles.stepIndicator}>
                    {['Datos', 'Padecimiento', 'Aparatos', 'Exploración', 'Análisis'].map((label, i) => (
                        <div key={i} style={historial_styles.stepItem(step === i + 1, i + 1 < step)} onClick={() => step > i && setStep(i + 1)}>
                            {i + 1}. {label}
                        </div>
                    ))}
                </div>
                <form 
                    onSubmit={handleSubmit}
                    onKeyDown={(e) => {
                        // Si presiona Enter...
                        if (e.key === 'Enter') {
                            // ...y está en un textarea, NO enviamos el formulario (permitimos el salto de línea)
                            if (e.target.tagName === 'TEXTAREA') {
                                return; 
                            }
                            
                            // ...y NO está en el último paso, pasamos al siguiente
                            if (step < totalSteps) {
                                e.preventDefault();
                                setStep(s => s + 1);
                            }
                        }
                    }}
                    style={{ display: 'flex', flexDirection: 'column', flex: 1, overflow: 'hidden'}
                    }>
                    <div style={historial_styles.modalBody}>
                        {renderStepContent()}
                    </div>
                    <div style={historial_styles.modalFooter}>
                        <button 
                            type="button"
                            onClick={() => setStep(s => s - 1)} 
                            disabled={step === 1 || loading} 
                            style={historial_styles.button()}>Anterior
                        </button>
                        <div style={{ display: 'flex', gap: '10px' }}>
                            <button
                                type="button" 
                                onClick={onCerrar} 
                                style={historial_styles.button('danger')}>Cancelar
                            </button>

                            {step < totalSteps ? (
                                <button 
                                    type="button" 
                                    onClick={() => setStep(s => s + 1)} 
                                    style={historial_styles.button('secondary')}>Siguiente →
                                </button>
                            ) : (
                                <button 
                                    type="button" 
                                    disabled={loading}
                                    onClick={handleSubmit}
                                    style={historial_styles.button('primary')}>
                                    {loading ? "Guardando..." : isEditMode ? "Actualizar Cambios" : "Guardar Historial"}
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