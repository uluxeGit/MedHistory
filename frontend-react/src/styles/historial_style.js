export const historial_styles = {
    modalOverlay: { 
        position: "fixed", 
        top: 0, 
        left: 0, 
        right: 0, 
        bottom: 0, 
        backgroundColor: "rgba(0, 0, 0, 0.6)", 
        display: "flex", 
        justifyContent: "center", 
        alignItems: "center", 
        zIndex: 1000, 
        padding: "20px" 
    },
    modalContainer: { 
        backgroundColor: "#ffffff", 
        borderRadius: "25px", 
        // boxShadow: "20px 20px 40px #a3b1c6, -20px -20px 40px #ffffff", 
        maxWidth: "1000px", 
        width: "100%", 
        maxHeight: "90vh", 
        display: "flex", 
        flexDirection: "column", 
        position: "relative" 
    },
    modalHeader: { 
        padding: "25px 40px", 
        borderBottom: "2px solid #d0d5dd", 
        display: "flex", 
        justifyContent: "space-between", 
        alignItems: "center", 
        flexShrink: 0 
    },
    modalTitle: { 
        fontSize: "1.4rem", 
        fontWeight: "700", 
        color: "#2c2c2c", 
        fontFamily: "monospace" 
    },
    closeButton: { 
        width: "40px", 
        height: "40px", 
        borderRadius: "50%", 
        backgroundColor: "#ffffff", 
        border: "1px solid #939396ff", 
        cursor: "pointer", 
        display: "flex", 
        justifyContent: "center", 
        alignItems: "center",
    },
    stepIndicator: {
        width: "calc(100% - 80px)",
        display: "flex", 
        justifyContent: "space-between", 
        padding: "20px 40px", 
        borderBottom: "1px solid #d0d5dd", 
        gap: "10px", overflowX: "auto" 
    },
    stepItem: (active, completed) => ({
        width: "calc(100% - 80px)",
        flex: 1, 
        minWidth: "100px", 
        padding: "12px 8px",
        // border: "1px solid #939396ff",
        textAlign: "center", 
        background: completed ? "#059669" : active ? "#4f46e5" : "#e5e7eb", 
        color: (active || completed) ? "white" : "#6b7280", 
        borderRadius: "10px", 
        fontWeight: active ? "bold" : "normal", fontSize: "13px", 
        cursor: "pointer" 
    }),
    modalBody: { 
        padding: "30px 40px", 
        flex: 1, 
        overflowY: "auto" 
    },
    formGrid: { 
        display: "grid", 
        gridTemplateColumns: "repeat(auto-fit, minmax(300px, 1fr))", 
        gap: "20px" 
    },
    formGroup: { 
        display: "flex", 
        flexDirection: "column", 
        gap: "8px" 
    },
    label: { 
        fontWeight: "600", 
        color: "#2c2c2c", 
        fontSize: "0.9rem" },
    input: { 
        padding: "12px 16px", 
        borderRadius: "10px", 
        border: "1px solid #939396ff", 
        backgroundColor: "#ffffff", 
        fontSize: "14px", 
        // boxShadow: "inset 4px 4px 8px #b8bec8, inset -4px -4px 8px #d0d5dd", 
        outline: "none" 
    },
    textarea: { 
        padding: "12px 16px", 
        borderRadius: "10px", 
        border: "1px solid #939396ff", 
        backgroundColor: "#ffffff", 
        fontSize: "14px", 
        // boxShadow: "inset 4px 4px 8px #b8bec8, inset -4px -4px 8px #d0d5dd", 
        minHeight: "80px", 
        resize: "vertical", 
        outline: "none" 
    },
    modalFooter: { 
        padding: "20px 40px", 
        display: "flex", 
        justifyContent: "space-between", 
        borderTop: "1px solid #d0d5dd" 
    },
    button: (variant = 'default') => {
        const colors = { 
            primary: "#059669", 
            secondary: "#4f46e5", 
            danger: "#dc2626", 
            default: "#6b7280" 
        };
        return { 
            padding: "12px 30px", 
            borderRadius: "12px", 
            border: "1px solid #939396ff", 
            backgroundColor: "#ffffff", 
            cursor: "pointer", 
            // boxShadow: "6px 6px 12px #a3b1c6, -6px -6px 12px #d0d5dd", 
            color: colors[variant], 
            fontWeight: "700" 
        };
    }
};