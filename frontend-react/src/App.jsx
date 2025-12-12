import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Login from './pages/Login'
import Dashboard from './pages/Dashboard'
import Pacientes from './pages/Pacientes'
import Historiales from './pages/Historiales'
import PacienteForm from './pages/nwPacienteForm'
// Creamos componentes "vacíos" temporales para que no de error al importar

function App() {
  return (
    // 1. BrowserRouter: Habilita la navegación en toda la app
    <BrowserRouter>
      
      {/* 2. Routes: Es como un "Switch". Busca la URL actual y elige UNA opción */}
      <Routes>
        
        {/* Si la URL es "/" (la raíz), muestra el Login */}
        <Route path="/" element={<Login />} />
        
        {/* Si la URL es "/dashboard", muestra el Dashboard */}
        <Route path="/dashboard" element={<Dashboard />} />

        {/* Las otras rutas de los botones del dashboard */}
        <Route path="/pacientes" element={<Pacientes />} />
        <Route path="/agregar" element={<PacienteForm />} />
        <Route path="/historiales" element={<Historiales />} />

      </Routes>
    </BrowserRouter>
  )
}

export default App