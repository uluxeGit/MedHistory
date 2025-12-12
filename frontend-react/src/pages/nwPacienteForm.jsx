import { useState, useCallback, memo } from 'react'
import { useNavigate } from 'react-router-dom'
import { nuevo_paciente_styles } from '../styles/nuevo_paciente_form'
import { pacientesService } from '../services/api'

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

function PacienteForm() {
    const navigate = useNavigate()
    
    const [formData, setFormData] = useState({
        // Datos personales
        nombre: "",
        apellidoPaterno: "",
        apellidoMaterno: "",
        fechaNacimiento: "",
        sexo: "",
        
        // Contacto
        telefono: "",
        telefonoSecundario: "",
        email: "",
        
        // Dirección
        calle: "",
        numeroExterior: "",
        numeroInterior: "",
        colonia: "",
        municipio: "",
        estado: "",
        codigoPostal: "",
        
        // Ficha de identificación
        nacionalidad: "Mexicana",
        religion: "",
        escolaridad: "",
        estadoCivil: "",
        lugarOrigen: "México",
        lugarResidencia: "México",
        
        // Sistema
        fechaRegistro: new Date().toISOString().split('T')[0],
        status: "Activo"
    })

    const handleChange = useCallback((e) => {
        const { name, value } = e.target
        setFormData(prev => ({ ...prev, [name]: value }))
    }, [])

    const handleSubmit = useCallback(async (e) => {
        e.preventDefault()
        
        try {
            // Mapear los datos del formulario al formato del backend
            const pacienteData = {
                nombres: formData.nombre,
                a_paterno: formData.apellidoPaterno,
                a_materno: formData.apellidoMaterno || "",
                fecha_nacimiento: formData.fechaNacimiento,
                genero: formData.sexo === 'M' ? 'Masculino' : 'Femenino',
                contacto: {
                    telefono_principal: formData.telefono,
                    telefono_secundario: formData.telefonoSecundario || "",
                    email: formData.email || ""
                },
                direccion: {
                    calle: formData.calle || "",
                    numero_exterior: formData.numeroExterior || "",
                    numero_interior: formData.numeroInterior || "",
                    colonia: formData.colonia || "",
                    municipio: formData.municipio || "",
                    estado: formData.estado || "",
                    codigo_postal: formData.codigoPostal || "",
                    pais: "México"
                },
                ficha_identificacion: {
                    nacionalidad: formData.nacionalidad || "Mexicana",
                    religion: formData.religion || "",
                    escolaridad: formData.escolaridad || "",
                    estado_civil: formData.estadoCivil || "",
                    lugar_origen: formData.lugarOrigen || "México",
                    lugar_residencia: formData.lugarResidencia || "México",
                    ponderacion: 0
                },
                alergias: [],
                padecimientos_previos: []
            }
            
            console.log("Datos a enviar al backend:", pacienteData)
            
            // Enviar al backend
            const nuevoPaciente = await pacientesService.create(pacienteData)
            
            console.log("✅ Paciente creado exitosamente:", nuevoPaciente)
            alert(`Paciente creado exitosamente con clave: ${nuevoPaciente.clave}`)
            navigate('/pacientes')
            
        } catch (error) {
            console.error("❌ Error al crear paciente:", error)
            
            // Mostrar el error específico del backend
            const errorMessage = error.message || "Error desconocido"
            alert(`Error al crear paciente: ${errorMessage}`)
        }
    }, [formData, navigate])

    return (
        <div style={nuevo_paciente_styles.container}>
            
            <div style={nuevo_paciente_styles.header}>
                <button 
                    style={nuevo_paciente_styles.backButton} 
                    onClick={() => navigate('/dashboard')}
                >
                    &lt;
                </button>
                <h1 style={nuevo_paciente_styles.title}>Agregar nuevo paciente</h1>
            </div>

            <form style={nuevo_paciente_styles.formContainer} onSubmit={handleSubmit}>
                
                {/* ===== DATOS PERSONALES ===== */}
                <InputField 
                    label="Nombre(s)" 
                    name="nombre"
                    value={formData.nombre}
                    onChange={handleChange}
                    placeholder="Ej: Juan Carlos"
                />
                <InputField 
                    label="Apellido Paterno" 
                    name="apellidoPaterno"
                    value={formData.apellidoPaterno}
                    onChange={handleChange}
                    placeholder="Ej: Pérez"
                />

                <InputField 
                    label="Apellido Materno" 
                    name="apellidoMaterno"
                    value={formData.apellidoMaterno}
                    onChange={handleChange}
                    placeholder="Ej: García"
                    required={false}
                />
                <InputField 
                    label="Fecha de Nacimiento" 
                    name="fechaNacimiento" 
                    type="date"
                    value={formData.fechaNacimiento}
                    onChange={handleChange}
                />

                <div style={nuevo_paciente_styles.rowLayout}>
                    <label style={nuevo_paciente_styles.label}>Sexo:</label>
                    <select 
                        name="sexo" 
                        value={formData.sexo} 
                        onChange={handleChange}
                        style={nuevo_paciente_styles.select}
                        required
                    >
                        <option value="">Seleccionar...</option>
                        <option value="M">Masculino</option>
                        <option value="F">Femenino</option>
                    </select>
                </div>

                {/* ===== CONTACTO ===== */}
                <InputField 
                    label="Teléfono Principal" 
                    name="telefono" 
                    type="tel"
                    value={formData.telefono}
                    onChange={handleChange}
                    placeholder="Ej: 6461234567"
                />
                <InputField 
                    label="Teléfono Secundario" 
                    name="telefonoSecundario" 
                    type="tel"
                    value={formData.telefonoSecundario}
                    onChange={handleChange}
                    placeholder="Opcional"
                    required={false}
                />

                <InputField 
                    label="Email" 
                    name="email" 
                    type="email"
                    value={formData.email}
                    onChange={handleChange}
                    placeholder="correo@ejemplo.com"
                    required={false}
                />

                {/* ===== DIRECCIÓN ===== */}
                <InputField 
                    label="Calle" 
                    name="calle"
                    value={formData.calle}
                    onChange={handleChange}
                    placeholder="Ej: Av. Reforma"
                    required={false}
                />
                <InputField 
                    label="Número Exterior" 
                    name="numeroExterior"
                    value={formData.numeroExterior}
                    onChange={handleChange}
                    placeholder="Ej: 123"
                    required={false}
                />

                <InputField 
                    label="Número Interior" 
                    name="numeroInterior"
                    value={formData.numeroInterior}
                    onChange={handleChange}
                    placeholder="Opcional"
                    required={false}
                />
                <InputField 
                    label="Colonia" 
                    name="colonia"
                    value={formData.colonia}
                    onChange={handleChange}
                    placeholder="Ej: Centro"
                    required={false}
                />

                <InputField 
                    label="Municipio" 
                    name="municipio"
                    value={formData.municipio}
                    onChange={handleChange}
                    placeholder="Ej: Ensenada"
                    required={false}
                />
                <InputField 
                    label="Estado" 
                    name="estado"
                    value={formData.estado}
                    onChange={handleChange}
                    placeholder="Ej: Baja California"
                    required={false}
                />

                <InputField 
                    label="Código Postal" 
                    name="codigoPostal"
                    value={formData.codigoPostal}
                    onChange={handleChange}
                    placeholder="Ej: 22800"
                    required={false}
                />

                {/* ===== FICHA DE IDENTIFICACIÓN ===== */}
                <InputField 
                    label="Nacionalidad" 
                    name="nacionalidad"
                    value={formData.nacionalidad}
                    onChange={handleChange}
                    required={false}
                />

                <InputField 
                    label="Religión" 
                    name="religion"
                    value={formData.religion}
                    onChange={handleChange}
                    placeholder="Opcional"
                    required={false}
                />
                <InputField 
                    label="Escolaridad" 
                    name="escolaridad"
                    value={formData.escolaridad}
                    onChange={handleChange}
                    placeholder="Ej: Preparatoria"
                    required={false}
                />

                <div style={nuevo_paciente_styles.rowLayout}>
                    <label style={nuevo_paciente_styles.label}>Estado Civil:</label>
                    <select 
                        name="estadoCivil" 
                        value={formData.estadoCivil} 
                        onChange={handleChange}
                        style={nuevo_paciente_styles.select}
                    >
                        <option value="">Seleccionar...</option>
                        <option value="Soltero">Soltero(a)</option>
                        <option value="Casado">Casado(a)</option>
                        <option value="Divorciado">Divorciado(a)</option>
                        <option value="Viudo">Viudo(a)</option>
                        <option value="Union Libre">Unión Libre</option>
                    </select>
                </div>

                <InputField 
                    label="Lugar de Origen" 
                    name="lugarOrigen"
                    value={formData.lugarOrigen}
                    onChange={handleChange}
                    required={false}
                />
                <InputField 
                    label="Lugar de Residencia" 
                    name="lugarResidencia"
                    value={formData.lugarResidencia}
                    onChange={handleChange}
                    required={false}
                />

                {/* ===== SISTEMA ===== */}
                <div style={nuevo_paciente_styles.rowLayout}>
                    <label style={nuevo_paciente_styles.label}>Status:</label>
                    <select 
                        name="status" 
                        value={formData.status} 
                        onChange={handleChange}
                        style={nuevo_paciente_styles.select}
                    >
                        <option value="Activo">Activo</option>
                        <option value="Inactivo">Inactivo</option>
                    </select>
                </div>

                <div style={nuevo_paciente_styles.rowLayout}>
                     <label style={nuevo_paciente_styles.label}>Fecha de Registro:</label>
                     <input 
                        type="date" 
                        value={formData.fechaRegistro} 
                        readOnly 
                        style={{...nuevo_paciente_styles.input, backgroundColor: '#f0f0f0', color: '#888'}} 
                     />
                </div>

                <button type="submit" style={nuevo_paciente_styles.submitButton}>
                    GUARDAR PACIENTE
                </button>

            </form>
        </div>
    )
}

export default PacienteForm