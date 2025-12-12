export const historiales_styles = {
    container: {
        padding: "0px",
        margin: "0px",
        fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif",
        backgroundColor: "#ffffff",
        minHeight: "100vh",
        height: "100vh",
        width:"100vw",
        display: "flex",
        flexDirection: "column",
        overflow: "auto"
    },
    header: {
        width: "calc(100% - 80px)",
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        gap:"20px",
        marginBottom: "40px",
        backgroundColor: "#ffffff",
        padding: "40px 40px 20px 40px"
    },
    title: {
        display: "flex",
        fontSize: "2rem",
        fontWeight: "bold",
        color: "#2c2c2c",
        // alignItems: "center",
        fontFamily: "monospace",
        gap: "20px"
    },
    backButton: {
        width: "50px",
        height: "50px",
        borderRadius: "50%",
        backgroundColor: "#ffffff",
        border: "1px solid #939396ff",
        fontSize: "20px",
        cursor: "pointer",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        color: "#333",
        transition: "all 0.3s ease"
    },
    searchContainer: {
        display: "flex",
        alignItems: "center",
        gap: "10px",
        position: "relative"
    },
    // En la imagen de historiales, el buscador se ve un poco más "verde menta"
    searchInput: {
        padding: "12px 50px 12px 20px",
        borderRadius: "20px",
        border: "1px solid #939396ff",
        backgroundColor: "#ffffff",
        fontSize: "16px",
        color: "#333",
        width: "300px",
        fontWeight: "500",
        outline: "none",
    },
    searchIcon: {
        position: "absolute",
        right: "15px",
        fontSize: "24px",
        cursor: "pointer",
        pointerEvents: "none",
        color: "#666"
    },
    tableContainer: {
        width: "calc(100% - 80px",
        overflowX: "auto",
        padding: "0 40px 40px 40px"
    },
    table: {
        width: "100%",
        borderCollapse: "collapse",
        marginTop: "10px"
    },
    th: {
        textAlign: "left",
        padding: "16px",
        borderBottom: "2px solid #f1f5f9",
        color: "#1e1e1e",
        fontWeight: "700",
        fontSize: "1.1rem"
    },
    td: {
        padding: "16px",
        borderBottom: "1px solid #f1f5f9",
        color: "#475569",
        fontSize: "1rem"
    },
    // Estilo para etiquetas de estado (Ej: Urgencia/Consulta)
    badge: {
        padding: "4px 12px",
        borderRadius: "12px",
        fontSize: "0.85rem",
        fontWeight: "600",
        display: "inline-block"
    },
    actionButton: {
        background: "none",
        border: "none",
        cursor: "pointer",
        padding: "5px",
        transition: "transform 0.2s"
    }
};