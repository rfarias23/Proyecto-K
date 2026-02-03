# layout/estilos.py

# Paleta de colores
COLORES = {
    "fondo": "#0B3D0B",        # verde oscuro
    "mesa": "#228B22",         # verde mesa
    "texto": "white",
    "resaltado": "gold",
    "boton_fondo": "black",
    "boton_borde": "white"
}

# Estilos generales
ESTILOS = {
    "titulo": {
        "textAlign": "center",
        "color": COLORES["texto"],
        "fontWeight": "bold",
        "fontSize": "24px",
        "marginBottom": "10px"
    },
    "subtitulo": {
        "textAlign": "center",
        "color": COLORES["resaltado"],
        "fontSize": "18px",
        "marginTop": "10px"
    },
    "contenedor_resultados": {
        "color": COLORES["texto"],
        "marginTop": "10px",
        "textAlign": "center"
    },
    "boton": {
        "position": "absolute",
        "bottom": "0",
        "left": "0",
        "zIndex": "10",
        "width": "80px", "height": "80px",
        "borderRadius": "50%",
        "backgroundColor": COLORES["boton_fondo"],
        "color": COLORES["texto"],
        "border": f"3px solid {COLORES['boton_borde']}",
        "fontWeight": "bold"
    },
    "mesa": {
        "backgroundColor": COLORES["mesa"],
        "padding": "20px",
        "borderRadius": "10px",
        "margin": "20px auto",
        "width": "fit-content"
    }
}

