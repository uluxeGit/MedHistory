export const login_styles = {
    container: {
      display: "flex",
      height: "100vh",
      width: "100vw",
      fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
      margin: 0,
      backgroundColor: "white"
    },
    leftPanel: {
      width: "50%",
      backgroundColor: "#f1f5f9",
      display: "flex",
      justifyContent: "center",
      alignItems: "center",
      backgroundImage: "url('/login_image.webp')",
      backgroundSize: "cover",
      backgroundPosition: "center",
      position: "relative"
    },
    logoPlaceholder: {
        fontSize: "4rem",
        fontWeight: "700",
        color: "#64748b",
        letterSpacing: "-2px"
    },
    rightPanel: {
      width: "50%",
      display: "flex",
      justifyContent: "center",
      alignItems: "center",
      backgroundColor: "white"
    },
    formBox: {
      width: "100%",
      maxWidth: "420px",
      padding: "48px",
      display: "flex",
      flexDirection: "column",
      gap: "24px",
      boxShadow: "0 20px 25px -5px rgba(0, 0, 0, 0.05), 0 8px 10px -6px rgba(0, 0, 0, 0.02)",
      borderRadius: "16px",
      backgroundColor: "white",
      border: "1px solid #f1f5f9"
    },
    title: {
        textAlign: 'center',
        color: '#0f172a',
        fontSize: '1.75rem',
        fontWeight: '700',
        margin: '0 0 10px 0'
    },
    input: {
        width: "100%",
        padding: "16px",
        borderRadius: "10px",
        border: "1px solid #f1f5f9",
        fontSize: "16px",
        color: "#334155",
        outline: "none",
        boxSizing: "border-box"
    },
    button: {
      width: "100%",
      padding: "16px",
      backgroundColor: "#4f46e5",
      color: "white",
      border: "none",
      borderRadius: "10px",
      cursor: "pointer",
      fontWeight: "600",
      fontSize: "16px",
      marginTop: "10px",
      transition: "background-color 0.2s"
    },
    signupWrapper: {
        textAlign: "center",
        fontSize: "14px",
        color: "#64748b",
        marginTop: "8px"
    },
    signupLink: {
        color: "#4f46e5",
        fontWeight: "600",
        textDecoration: "none",
        marginLeft: "5px",
        cursor: "pointer"
    }
};