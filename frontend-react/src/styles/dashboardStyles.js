export const dashboard_styles = {
    container: {
        height: "100vh",
        width: "100vw",
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        backgroundColor: "#ffffff", // Fondo blanco general
        fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif",
        position: "relative"
    },
    // El fondo cyan suave en la parte inferior como en la imagen
    bottomCurve: {
        position: "absolute",
        bottom: 0,
        left: 0,
        border: "1px solid #939396ff",
        width: "100%",
        height: "15%",
        backgroundColor: "#e0fbfd",
        zIndex: 0,
        borderTopLeftRadius: "50% 100%",
        borderTopRightRadius: "50% 100%"
    },
    header: {
        width: "calc(100% - 80px)",
        padding: "40px 40px 0 40px",
        display: "flex",
        alignItems: "center",
    },
    backButton: {
        width: "50px",
        height: "50px",
        borderRadius: "50%",
        backgroundColor: "#ffffffff",
        border: "1px solid #939396ff",
        fontSize: "20px",
        cursor: "pointer",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        color: "#333",
        transition: "all 0.3s ease",
    },
    content: {
        // zIndex: 1,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        marginTop: "60px",
        width: "100%"
    },
    title: {
        fontSize: "2.5rem",
        fontWeight: "700",
        color: "#1e1e1e",
        marginBottom: "60px",
        letterSpacing: "1px"
    },
    grid: {
        display: "flex",
        gap: "40px",
        flexWrap: "wrap",
        justifyContent: "center"
    },
    // ESTILOS DE LA TARJETA
    card: {
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: "15px",
        cursor: "pointer",
        transition: "transform 0.2s"
    },
    iconBox: {
        width: "120px",
        height: "120px",
        border: "1px solid #939396ff",
        borderRadius: "12px",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        backgroundColor: "white",
        boxShadow: "0 4px 6px rgba(0,0,0,0.05)"
    },
    label: {
        fontSize: "1.2rem",
        fontWeight: "500",
        color: "#333",
        fontFamily: "monospace" // Fuente estilo "máquina de escribir" de la imagen
    }
};