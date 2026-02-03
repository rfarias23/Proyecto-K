# # layout/estructura.py
# from dash import html, dcc
# from core.ruleta import matrix
# from core.mesa import generar_tabla_botones
# from core.grafico import ruleta_completa
#
# # 👇 Contenedor principal con dos columnas lado a lado
# layout = html.Div([
#     # 👇 Stores invisibles
#     dcc.Store(id='numero-ganador', data=None, storage_type='session'),
#     dcc.Store(id='registro-jugadas', data={}, storage_type='session'),
#     dcc.Store(id="historial-caidas", data=[]),
#     dcc.Store(id="trigger-sonido", data=0),
#     dcc.Store(id="numeros-objetivo", data=[]),   # 👈 store clave para la selección
#
#     # 👇 Contenedor principal con dos columnas lado a lado
#     html.Div([
#
#         # ------------------ Columna izquierda ------------------
#         html.Div([
#             html.H3("RADAR CENTRAL DE MONITOREO", style={
#                 "textAlign": "center",
#                 "color": "black",
#                 "fontSize": "30px",
#                 "marginBottom": "10px"
#             }),
#
#             dcc.Graph(
#                 id="grafico-ruleta",
#                 figure=ruleta_completa(
#                     numero_ganador=0,
#                     caidas=[],
#                     seleccionados=[],
#                     numeros_mesa=[]
#                 ),
#                 config={
#                     "displayModeBar": False,
#                     "displaylogo": False
#                 },
#                 style={"height": "600px"}
#             ),
#         ], style={
#             "flex": "1",              # 👈 ocupa espacio proporcional
#             "padding": "10px",
#             "boxSizing": "border-box"
#         }),
#
#         # ------------------ Columna derecha ------------------
#         html.Div([
#             html.H4("MESA DE SELECCION", style={
#                 "textAlign": "center",
#                 "color": "black",
#                 "fontSize": "30px"
#             }),
#
#             # 👇 Aquí se renderiza la mesa de botones
#             html.Div(
#                 id="matriz-seleccion",
#                 style={
#                     "textAlign": "center",
#                     "marginTop": "20px",
#                     "display": "flex",
#                     "justifyContent": "flex-start",
#                     "alignItems": "center",
#                     "width": "100%",
#                     "minWidth": "900px",
#                     "overflowX": "auto"
#                 }
#             ),
#
#             html.Div(id="resultado-comparacion", style={
#                 "marginTop": "10px",
#                 "color": "black",
#                 "textAlign": "center"
#             }),
#
#             html.Div(id="resultado-final", style={"marginTop": "20px"}),
#
#             # Botón Girar
#             html.Div([
#                 html.Button(
#                     "Girar",
#                     id="boton-girar",
#                     style={
#                         "marginBottom": "10px",
#                         "width": "100%",
#                         "height": "50px",
#                         "fontSize": "18px"
#                     }
#                 ),
#             ], style={
#
#                 "flex": "1",                 # 👈 ocupa el doble que la izquierda
#                 "padding": "10px",
#                 "boxSizing": "border-box",
#                 "display": "flex",
#                 "flexDirection": "column"    # 👈 mantiene los elementos en columna
#
#             }),
#
#             # Diccionario
#             html.Div(id="diccionario-mostrado", style={
#                 "marginTop": "20px",
#                 "padding": "5px",
#                 "border": "1px solid #ccc",
#                 "borderRadius": "6px",
#                 "backgroundColor": "#f9f9f9"
#             }),
#         ], style={
#             "width": "100%",
#             "padding": "10px",
#             "boxSizing": "border-box"
#         })
#     ], style={"display": "flex", "flexDirection": "row", "width": "100%"}),
#
#     # ------------------ Audio separado ------------------
#     html.Audio(
#         id="sonido-acierto",
#         src="/assets/acierto.mp3",
#         controls=False
#     ),
#
#
#     # ------------------ Indicaciones de uso ------------------
#     html.Div([
#         html.H4("Indicaciones de uso", style={
#             "textAlign": "center",
#             "color": "black",
#             "marginTop": "20px"
#         }),
#         html.Ul([
#             html.Li("Introduccion :   "),
#             html.Li("El 'RADAR DE MONITOREO' esta compuesto por :   "
#                     "1.- Los numeros de la rueda y color.   "
#                     "2.- Lapiz giratorio, simula la posicion del numero aleatorio en la rueda.   "
#                     "3.- Bolas blancas, solo se muestran en la posicion de coincidencia del numero aleatorio con el de rueda.   "
#                     "4.- Numeros de 'MESA DE SELECCION', solo se muestra la coincidencia con el numero aleatorio. "),
#             html.Li("La 'MESA DE SELECCION'esta compuesta por :   "
#                     "1.- 36 numeros con sus colores  y el 0.   "
#                     "2.- Es donde se predice, que numero aleatorio sera el siguiente en salir.   "
#                     "3.- Con un click sobre el numero, se selecciona la prediccion y cambia de color a dorado.   "
#                     "4.- El '0' siempre esta seleccionado y solo se pueden seleccionar 9 numeros mas."
#                     "5.- El numero seleccionado , tambien muestra una franja dorada en los numeros de rueda.   "),
#             html.Li("Inicio :   "
#                     "1.-El juego siempre se inicia en el 0.   "
#                     "2.-El botón 'Girar' simula una jugada y muestra el nuevo numero ganador en el 'RADAR CENTRAL MONITOREO.  ")
#
#         ], style={
#             "textAlign": "left",
#             "color": "black",
#             "fontSize": "16px",
#             "lineHeight": "1.6",
#             "margin": "0 auto",
#             "width": "80%"
#         })
#     ], style={
#         "paddingBottom": "30px"
#     })
# ])
#


# layout/estructura.py
from dash import html, dcc
from core.ruleta import matrix
from core.mesa import generar_tabla_botones
from core.grafico import ruleta_completa

layout = html.Div([
    # Stores invisibles
    dcc.Store(id='numero-ganador', data=None, storage_type='session'),
    dcc.Store(id='registro-jugadas', data={}, storage_type='session'),
    dcc.Store(id="historial-caidas", data=[]),
    dcc.Store(id="trigger-sonido", data=0),
    dcc.Store(id="numeros-objetivo", data={"manuales": [], "prediccion": []}),


    dcc.Store(id="predicciones-activadas", data=False),
    dcc.Store(id="resultado-prediccion"),

    # dcc.Input(id="input-numero", type="number"),
    html.Div([

        # ------------------ Columna izquierda ------------------
        html.Div([
            html.H3("RADAR CENTRAL DE MONITOREO", style={
                "textAlign": "center",
                "color": "black",
                "fontSize": "30px",
                "marginBottom": "10px"
            }),

            dcc.Graph(
                id="grafico-ruleta",
                figure=ruleta_completa(
                    jugada_actual=[0, None, None, None, None],  # lista completa
                    ganador=0,  # ✅ usa 'ganador'
                    caidas=[],
                    seleccionados=[],
                    numeros_mesa=[]
                ),
                config={
                    "displayModeBar": False,
                    "displaylogo": False
                },
                style={"height": "600px"}
            ),
        ], style={
            "flex": "1",
            "padding": "10px",
            "boxSizing": "border-box"
        }),

        # ------------------ Columna derecha ------------------
        html.Div([
            html.H4("MESA DE SELECCION", style={
                "textAlign": "center",
                "color": "black",
                "fontSize": "30px"
            }),

            html.Div(
                id="matriz-seleccion",
                style={
                    "textAlign": "center",
                    "marginTop": "20px",
                    "display": "flex",
                    "justifyContent": "flex-start",
                    "alignItems": "center",
                    "width": "100%",
                    "minWidth": "900px",
                    "overflowX": "auto"
                }
            ),

            html.Div(id="resultado-comparacion", style={
                "marginTop": "10px",
                "color": "black",
                "textAlign": "center"
            }),

            html.Div(id="resultado-final", style={"marginTop": "20px"}),

            # Botón Girar
            html.Div([
                html.Button(
                    "Girar",
                    id="boton-girar",
                    style={
                        "marginBottom": "10px",
                        "width": "100%",
                        "height": "50px",
                        "fontSize": "18px"
                    }
                ),
            ], style={
                "flex": "1",
                "padding": "10px",
                "boxSizing": "border-box",
                "display": "flex",
                "flexDirection": "column"
            }),
            # ✅ BOTON PANEL DE PREDICCIÓN (NUEVO)
            html.Button(
                "Predicciones",
                id="boton-predicciones",
                n_clicks=0,
                className="boton-pred"
            ),
            # html.Button("Agregar jugada", id="btn-agregar"),

            # ✅ PANEL DE PREDICCIÓN (NUEVO)
            html.Div(id="panel-prediccion", style={
                "marginTop": "20px",
                "padding": "10px",
                "border": "2px solid #FFD700",
                "borderRadius": "8px",
                "backgroundColor": "#FFF8DC",
                "fontSize": "20px",
                "fontWeight": "bold",
                "textAlign": "center",
                "color": "#000"
            }),

            # Diccionario
            html.Div(id="diccionario-mostrado", style={
                "marginTop": "20px",
                "padding": "5px",
                "border": "1px solid #ccc",
                "borderRadius": "6px",
                "backgroundColor": "#f9f9f9"
            }),
        ], style={
            "width": "100%",
            "padding": "10px",
            "boxSizing": "border-box"
        })
    ], style={"display": "flex", "flexDirection": "row", "width": "100%"}),

    # Audio
    html.Audio(
        id="sonido-acierto",
        src="/assets/acierto.mp3",
        controls=False
    )
])
