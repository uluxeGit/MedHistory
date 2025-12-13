import { useState, useEffect, useCallback, memo } from 'react'
import { nuevo_paciente_styles } from '../styles/nuevo_paciente_form'
import { historial_styles } from '../styles/historial_style' // Para el overlay del modal
import { pacientesService } from '../services/api'
import { CloseIcon } from '../assets/Icons'

const InputField = memo(({ label, name, value, onChange, type = "text", placeholder = "", required = true }) => (
    <div style={nuevo_paciente_styles.rowLayout}>
        <label style={nuevo_paciente_styles.label}>{label}:</label>
        <input 
            type={type}
            name={name}
            value={value}
            onChange={onChange}
            style={nuevo_paciente_styles.input}
            placeholder={placeholder}
            required={required}
        />
    </div>
))

function PacienteModal({ paciente, onCerrar, onActualizado }) {
    const [loading, setLoading] = useState(false)
    const [formData, setFormData] = useState({
        nombre: "",
        apellidoPaterno: "",
        apellidoMaterno: "",
        fechaNacimiento: "",
        sexo: "",
        telefono: "",
        telefonoSecundario: "",
        email: "",
        calle: "",
        numeroExterior: "",
        numeroInterior: "",
        colonia: "",
        municipio: "",
        estado: "",
        codigoPostal: "",
        nacionalidad: "Mexicana",
        religion: "",
        escolaridad: "",
        estadoCivil: "",
        lugarOrigen: "México",
        lugarResidencia: "México",
        status: "Activo"
    })

    // Cargar datos del paciente al abrir el modal
    useEffect(() => {
        if (paciente) {
            setFormData({
                nombre: paciente.nombres || "",
                apellidoPaterno: paciente.a_paterno || "",
                apellidoMaterno: paciente.a_materno || "",
                fechaNacimiento: paciente.fecha_nacimiento ? paciente.fecha_nacimiento.split('T')[0] : "",
                sexo: paciente.genero === 'Masculino' ? 'M' : 'F',
                
                // Datos anidados de Contacto
                telefono: paciente.contacto?.telefono_principal || "",
                telefonoSecundario: paciente.contacto?.telefono_secundario || "",
                email: paciente.contacto?.email || "",
                
                // Datos anidados de Dirección
                calle: paciente.direccion?.calle || "",
                numeroExterior: paciente.direccion?.numero_exterior || "",
                numeroInterior: paciente.direccion?.numero_interior || "",
                colonia: paciente.direccion?.colonia || "",
                municipio: paciente.direccion?.municipio || "",
                estado: paciente.direccion?.estado || "",
                codigoPostal: paciente.direccion?.codigo_postal || "",
                
                // Datos anidados de Ficha
                nacionalidad: paciente.ficha_identificacion?.nacionalidad || "Mexicana",
                religion: paciente.ficha_identificacion?.religion || "",
                escolaridad: paciente.ficha_identificacion?.escolaridad || "",
                estadoCivil: paciente.ficha_identificacion?.estado_civil || "",
                lugarOrigen: paciente.ficha_identificacion?.lugar_origen || "México",
                lugarResidencia: paciente.ficha_identificacion?.lugar_residencia || "México",
                
                status: paciente.estado ? "Activo" : "Inactivo"
            })
        }
    }, [paciente])

    const handleChange = useCallback((e) => {
        const { name, value } = e.target
        setFormData(prev => ({ ...prev, [name]: value }))
    }, [])

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        
        try {
            const id = paciente.id_paciente;

            // 1. Actualizar datos básicos (Nombres, apellidos, género)
            const datosBasicos = {
                nombres: formData.nombre,
                a_paterno: formData.apellidoPaterno,
                a_materno: formData.apellidoMaterno,
                fecha_nacimiento: formData.fechaNacimiento,
                genero: formData.sexo === 'M' ? 'Masculino' : 'Femenino',
                estado: formData.status === "Activo"
            };
            await pacientesService.update(id, datosBasicos);

            // 2. Actualizar contacto (Usando la ruta específica de tu api.js)
            const datosContacto = {
                telefono_principal: formData.telefono,
                telefono_secundario: formData.telefonoSecundario,
                email: formData.email
            };
            await pacientesService.updateContacto(id, datosContacto);

            // 3. Actualizar dirección (Usando la ruta específica de tu api.js)
            const datosDireccion = {
                calle: formData.calle,
                numero_exterior: formData.numeroExterior,
                numero_interior: formData.numeroInterior,
                colonia: formData.colonia,
                municipio: formData.municipio,
                estado: formData.estado,
                codigo_postal: formData.codigoPostal,
                pais: "México"
            };
            await pacientesService.updateDireccion(id, datosDireccion);

            alert("¡Paciente actualizado completamente!");
            onActualizado();
        } catch (error) {
            alert(`Error: ${error.message}`);
        } finally {
            setLoading(false);
        }
    }

    return (
        <div style={historial_styles.modalOverlay}>
            <div style={{...historial_styles.modalContainer, maxWidth: '800px', height: '90vh'}}>
                <div style={historial_styles.modalHeader}>
                    <h2 style={historial_styles.modalTitle}>Editar Paciente: {paciente?.clave}</h2>
                    <button onClick={onCerrar} style={historial_styles.closeButton}><CloseIcon /></button>
                </div>

                <div style={{ overflowY: 'auto', padding: '20px' }}>
                    <form onSubmit={handleSubmit}>
                        <h3 style={{ borderBottom: '1px solid #eee', paddingBottom: '5px', marginBottom: '15px' }}>Datos Personales</h3>
                        <InputField label="Nombre(s)" name="nombre" value={formData.nombre} onChange={handleChange} />
                        <InputField label="Apellido Paterno" name="apellidoPaterno" value={formData.apellidoPaterno} onChange={handleChange} />
                        <InputField label="Apellido Materno" name="apellidoMaterno" value={formData.apellidoMaterno} onChange={handleChange} required={false} />
                        <InputField label="Fecha de Nacimiento" name="fechaNacimiento" type="date" value={formData.fechaNacimiento} onChange={handleChange} />

                        <div style={nuevo_paciente_styles.rowLayout}>
                            <label style={nuevo_paciente_styles.label}>Sexo:</label>
                            <select name="sexo" value={formData.sexo} onChange={handleChange} style={nuevo_paciente_styles.select} required>
                                <option value="M">Masculino</option>
                                <option value="F">Femenino</option>
                            </select>
                        </div>

                        <h3 style={{ borderBottom: '1px solid #eee', paddingBottom: '5px', marginTop: '25px', marginBottom: '15px' }}>Contacto</h3>
                        <InputField label="Teléfono Principal" name="telefono" type="tel" value={formData.telefono} onChange={handleChange} />
                        <InputField label="Email" name="email" type="email" value={formData.email} onChange={handleChange} required={false} />

                        <h3 style={{ borderBottom: '1px solid #eee', paddingBottom: '5px', marginTop: '25px', marginBottom: '15px' }}>Dirección</h3>
                        <InputField label="Calle" name="calle" value={formData.calle} onChange={handleChange} required={false} />
                        <InputField label="Colonia" name="colonia" value={formData.colonia} onChange={handleChange} required={false} />
                        <InputField label="Municipio" name="municipio" value={formData.municipio} onChange={handleChange} required={false} />

                        <h3 style={{ borderBottom: '1px solid #eee', paddingBottom: '5px', marginTop: '25px', marginBottom: '15px' }}>Sistema</h3>
                        <div style={nuevo_paciente_styles.rowLayout}>
                            <label style={nuevo_paciente_styles.label}>Status:</label>
                            <select name="status" value={formData.status} onChange={handleChange} style={nuevo_paciente_styles.select}>
                                <option value="Activo">Activo</option>
                                <option value="Inactivo">Inactivo</option>
                            </select>
                        </div>

                        <div style={{ display: 'flex', gap: '10px', marginTop: '30px', justifyContent: 'flex-end' }}>
                            <button type="button" onClick={onCerrar} style={historial_styles.button('danger')}>Cancelar</button>
                            <button type="submit" disabled={loading} style={historial_styles.button('primary')}>
                                {loading ? "Guardando..." : "ACTUALIZAR DATOS"}
                            </button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    )
}

export default PacienteModal