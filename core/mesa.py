# core/mesa operativo hasta sonido actual
from dash.dependencies import Input, Output
from core.ruleta import matrix
from dash import html
from core.ruleta import obtener_color


def generar_tabla_botones(matrix, seleccionados=[], ganadores=[]):
    filas = []
    for fila_idx, fila in enumerate(matrix):
        celdas = []
        if fila_idx == 0:
            base_color = "#FFD700"
            color_0 = "#FFD700" if 0 in seleccionados else base_color
            text_0 = "black"

            # 👇 borde especial si es ganador
            border_0 = "5px solid white" if 0 in ganadores else "none"

            celdas.append(html.Td(
                html.Button("0",
                    id={"type": "boton-numero", "index": 0},
                    n_clicks=0,
                    style={
                        "width": "70px",
                        "height": "190px",
                        "fontSize": "30px",
                        "backgroundColor": color_0,
                        "color": text_0,
                        "border": border_0,
                        "fontWeight": "bold",
                        "borderRadius": "8px"
                    }
                ),
                rowSpan=3
            ))

        for numero in fila:
            base_color = obtener_color(numero)

            if numero in seleccionados:
                color = "#FFD700"
                text_color = "black"
            else:
                color = base_color
                text_color = "white"

            # 👇 AQUÍ insertas tu bloque de borde/sombra
            if numero in ganadores:
                border = "8px solid white"  # borde más grueso
                shadow = "0 0 12px 6px white"  # resplandor extra
            else:
                border = "none"
                shadow = "none"

            celdas.append(html.Td(
                html.Button(str(numero),
                    id={"type": "boton-numero", "index": numero},
                    n_clicks=0,
                            style={
                                "width": "60px",
                                "height": "60px",
                                "fontSize": "26px",
                                "backgroundColor": color,
                                "color": text_color,
                                "border": border,
                                "fontWeight": "bold",
                                "borderRadius": "8px",
                                "margin": "1px"  # 👈 mismo margen en los 4 lados (t, r, b, l)
                            }
                )
            ))
        filas.append(html.Tr(celdas))

    return html.Table(filas, style={
        "borderCollapse": "collapse",
        "backgroundColor": "#006400",
        "width": "100%",
        "minWidth": "800px",
        "padding": "10px"
    })