# import dash
# from dash import dcc, html, dash_table
# from dash.dependencies import Input, Output, State
# import mysql.connector
#
# import json
# import mysql.connector
# from dash import Dash, dash_table, Input, Output, State
# from dash.exceptions import PreventUpdate
#
#
#
#
#
# # --- Conexión a MySQL ---
# def get_connection():
#     return mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="admin",   # ajusta según tu configuración
#         database="mayor",
#         charset="utf8mb4"
#     )
#
#
#
#
#
# # --- Función para sanear valores ---
# def safe_int(value):
#     if value is None:
#         return None
#     if isinstance(value, str):
#         value = value.strip()
#         if value == "":
#             return None
#         try:
#             return int(value)
#         except ValueError:
#             return None
#     return value
#
# # --- Funciones auxiliares ---
# def get_historial():
#     conn = get_connection()
#     cursor = conn.cursor(dictionary=True)
#     cursor.execute("SELECT id, pos0, pos1, pos2, pos3, pos4, fecha FROM historial ORDER BY id DESC LIMIT 10")
#     data = cursor.fetchall()
#     cursor.close()
#     conn.close()
#     return data
# import itertools
#
# def detectar_patrones(nums, limite=4):
#     progresiones = []
#     pares = []
#
#     # Buscar progresiones de 3 con diferencia <= 4
#     for comb in itertools.combinations(nums, 3):
#         a, b, c = sorted(comb)
#         if (b - a) == (c - b) and (b - a) <= 4:
#             progresiones.append(comb)
#             if len(progresiones) >= limite:
#                 break
#
#     # Buscar pares con misma diferencia
#     for comb in itertools.combinations(nums, 2):
#         a, b = sorted(comb)
#         d = b - a
#         if d <= 4:  # solo diferencias <= 4
#             pares.append((a, b, d))
#
#     # Agrupar pares por diferencia
#     diferencias = {}
#     for a, b, d in pares:
#         diferencias.setdefault(d, []).append((a, b))
#
#     pares_repetidos = {}
#     for d, v in diferencias.items():
#         if len(v) > 1:
#             pares_repetidos[d] = v[:limite]
#
#     return progresiones, pares_repetidos
#
#
# def sugerir_observacion(nums):
#     progresiones, pares_repetidos = detectar_patrones(nums)
#
#     texto = []
#     if progresiones:
#         texto.append("Progresión de 3: " + " | ".join([f"{a}-{b}-{c}" for (a, b, c) in progresiones]))
#     if pares_repetidos:
#         for d, pares in pares_repetidos.items():
#             pares_txt = " | ".join([f"{a}-{b}" for (a, b) in pares])
#             texto.append(f"Pares con diferencia {d}: {pares_txt}")
#
#     return " ; ".join(texto) if texto else "Sin progresión"
# import itertools
# from dash import callback_context
# from dash.exceptions import PreventUpdate
#
# # Diccionario número → índice (ruleta europea)
# numero_a_indice = {
#     0: 0, 32: 1, 15: 2, 19: 3, 4: 4, 21: 5, 2: 6, 25: 7, 17: 8,
#     34: 9, 6: 10, 27: 11, 13: 12, 36: 13, 11: 14, 30: 15, 8: 16,
#     23: 17, 10: 18, 5: 19, 24: 20, 16: 21, 33: 22, 1: 23, 20: 24,
#     14: 25, 31: 26, 9: 27, 22: 28, 18: 29, 29: 30, 7: 31, 28: 32,
#     12: 33, 35: 34, 3: 35, 26: 36
# }
#
# # Índice → número
# indice_a_numero = {v: k for k, v in numero_a_indice.items()}
#
# # --- Funciones de detección ---
# def detectar_progresiones(nums, limite=4):
#     progresiones = []
#     pares = []
#
#     # Progresiones de 3 con diferencia <= 4
#     for comb in itertools.combinations(nums, 3):
#         a, b, c = sorted(comb)
#         if (b - a) == (c - b) and (b - a) <= 4:
#             progresiones.append(comb)
#             if len(progresiones) >= limite:
#                 break
#
#     # Pares con misma diferencia <= 4
#     for comb in itertools.combinations(nums, 2):
#         a, b = sorted(comb)
#         d = b - a
#         if d <= 4:
#             pares.append((a, b, d))
#
#     # Agrupar pares
#     diferencias = {}
#     for a, b, d in pares:
#         diferencias.setdefault(d, []).append((a, b))
#
#     pares_repetidos = {}
#     for d, v in diferencias.items():
#         if len(v) > 1:
#             pares_repetidos[d] = v[:limite]
#
#     return progresiones, pares_repetidos
#
#
# def sugerir_observacion(nums):
#     progresiones, pares_repetidos = detectar_progresiones(nums)
#     texto = []
#     if progresiones:
#         texto.append("Progresión: " + " | ".join([f"{a}-{b}-{c}" for (a, b, c) in progresiones]))
#     if pares_repetidos:
#         for d, pares in pares_repetidos.items():
#             pares_txt = " | ".join([f"{a}-{b}" for (a, b) in pares])
#             texto.append(f"Pares (dif {d}): {pares_txt}")
#     return " ; ".join(texto) if texto else "Sin progresión"
#
#
# def sugerir_observacion_rueda(nums):
#     indices = [numero_a_indice[n] for n in nums if n in numero_a_indice]
#     progresiones, pares_repetidos = detectar_progresiones(indices)
#
#     texto = []
#     if progresiones:
#         texto.append("Progresión: " + " | ".join(
#             ["-".join(str(indice_a_numero[i]) for i in prog) for prog in progresiones]
#         ))
#     if pares_repetidos:
#         for d, pares in pares_repetidos.items():
#             pares_txt = " | ".join([f"{indice_a_numero[a]}-{indice_a_numero[b]}" for (a, b) in pares])
#             texto.append(f"Pares (dif {d}): {pares_txt}")
#     return " ; ".join(texto) if texto else "Sin progresión"
#
#
# def get_observaciones():
#     conn = get_connection()
#     cursor = conn.cursor(dictionary=True)
#     cursor.execute("""
#         SELECT o.jugada_id,
#                o.pos0p, o.pos1p, o.pos2p, o.pos3p, o.pos4p,
#                o.pos0a, o.pos1a, o.pos2a,
#                o.pos3a, o.pos4a,
#                o.observaciones_p, o.observaciones_a,
#                o.fecha
#         FROM observaciones o
#         ORDER BY jugada_id DESC LIMIT 10
#     """)
#     data = cursor.fetchall()
#     cursor.close()
#     conn.close()
#
#     # 🔎 Normalizamos valores para que Dash los detecte como editables
#     for row in data:
#         if row["observaciones_p"] is None:
#             row["observaciones_p"] = ""   # Dash detecta cambios mejor con string vacío
#         else:
#             row["observaciones_p"] = str(row["observaciones_p"])
#
#         if row["observaciones_a"] is None:
#             row["observaciones_a"] = ""
#         else:
#             row["observaciones_a"] = str(row["observaciones_a"])
#
#     return data
#
# def actualizar_observacion(jugada_id,
#                            pos0p, pos1p, pos2p, pos3p, pos4p,
#                            pos0a, pos1a, pos2a, pos3a, pos4a,
#                            observaciones_p, observaciones_a,
#                            rueda, mesa, mixto):
#     conn = get_connection()
#     cursor = conn.cursor()
#     cursor.execute("""
#         UPDATE observaciones
#         SET pos0p = %s, pos1p = %s, pos2p = %s, pos3p = %s, pos4p = %s,
#             pos0a = %s, pos1a = %s, pos2a = %s, pos3a = %s, pos4a = %s,
#             observaciones_p = %s, observaciones_a = %s,
#             rueda = %s, mesa = %s, mixto = %s
#         WHERE jugada_id = %s
#     """, (
#         safe_int(pos0p), safe_int(pos1p), safe_int(pos2p), safe_int(pos3p), safe_int(pos4p),
#         safe_int(pos0a), safe_int(pos1a), safe_int(pos2a), safe_int(pos3a), safe_int(pos4a),
#         observaciones_p, observaciones_a,
#         safe_int(rueda), safe_int(mesa), safe_int(mixto),
#         jugada_id
#     ))
#     conn.commit()
#     cursor.close()
#     conn.close()
#
#
#
#
# # --- Inicializar Dash ---
# app = dash.Dash(__name__)
#
# app.layout = html.Div([
#     html.H1("Historial de Jugadas y Observaciones"),
#
#     dcc.Interval(id="interval-refresh", interval=5*1000, n_intervals=0),
#
#     dash_table.DataTable(
#         id="tabla-historial",
#         columns=[{"name": c, "id": c} for c in ["id", "pos0", "pos1", "pos2", "pos3", "pos4", "fecha"]],
#         data=[],
#         row_selectable="single",
#         style_table={"overflowX": "auto"},
#         style_cell={"textAlign": "center"}
#     ),
#
#     html.Br(),
#
#     dash_table.DataTable(
#         id="tabla-observaciones",
#         columns=[
#             {"name": "jugada_id", "id": "jugada_id"},
#             {"name": "rueda", "id": "rueda", "editable": True, "presentation": "dropdown"},
#             {"name": "mesa", "id": "mesa", "editable": True, "presentation": "dropdown"},
#             {"name": "mixto", "id": "mixto", "editable": True, "presentation": "dropdown"},
#             {"name": "pos0p", "id": "pos0p", "editable": True},
#             {"name": "pos1p", "id": "pos1p", "editable": True},
#             {"name": "pos2p", "id": "pos2p", "editable": True},
#             {"name": "pos3p", "id": "pos3p", "editable": True},
#             {"name": "pos4p", "id": "pos4p", "editable": True},
#             {"name": "pos0a", "id": "pos0a", "editable": True},
#             {"name": "pos1a", "id": "pos1a", "editable": True},
#             {"name": "pos2a", "id": "pos2a", "editable": True},
#             {"name": "pos3a", "id": "pos3a", "editable": True},
#             {"name": "pos4a", "id": "pos4a", "editable": True},
#             {"name": "observaciones_p", "id": "observaciones_p", "editable": True},
#             {"name": "observaciones_a", "id": "observaciones_a", "editable": True},
#             {"name": "fecha", "id": "fecha"}
#         ],
#         data=[],
#         editable=True,
#         dropdown={
#             'rueda': {
#                 'options': [
#                     {'label': '✔', 'value': 1},
#                     {'label': '✖', 'value': 0}
#                 ]
#             },
#             'mesa': {
#                 'options': [
#                     {'label': '✔', 'value': 1},
#                     {'label': '✖', 'value': 0}
#                 ]
#             },
#             'mixto': {
#                 'options': [
#                     {'label': '✔', 'value': 1},
#                     {'label': '✖', 'value': 0}
#                 ]
#             }
#         },
#         style_table={"overflowX": "auto"},
#         style_cell={"textAlign": "center"}
#     ),
#     html.Br(),
#     html.Button("Guardar cambios", id="btn-guardar", n_clicks=0)
# ])
#
# # --- Callback 1: refrescar historial ---
# @app.callback(
#     Output("tabla-historial", "data"),
#     Input("interval-refresh", "n_intervals")
# )
# def actualizar_historial(n):
#     return get_historial()
#
# # --- Callback 2: manejar observaciones ---
#
# # --- Callback principal ---
# @app.callback(
#     Output('tabla-observaciones', 'data', allow_duplicate=True),
#     [Input("btn-guardar", "n_clicks"),
#      Input("tabla-historial", "selected_rows")],
#     [State("tabla-observaciones", "data"),
#      State("tabla-historial", "data")],
#     prevent_initial_call=True
# )
# def manejar_observaciones(n_clicks, selected_rows, data_obs, historial_data):
#     ctx = callback_context
#     if not ctx.triggered:
#         raise PreventUpdate
#
#     trigger = ctx.triggered[0]["prop_id"].split(".")[0]
#
#     # Guardar cambios
#     if trigger == "btn-guardar" and data_obs:
#         for row in data_obs:
#             actualizar_observacion(
#                 row["jugada_id"],
#                 row.get("pos0p"), row.get("pos1p"), row.get("pos2p"), row.get("pos3p"), row.get("pos4p"),
#                 row.get("pos0a"), row.get("pos1a"), row.get("pos2a"), row.get("pos3a"), row.get("pos4a"),
#                 row.get("observaciones_p"), row.get("observaciones_a"),
#                 row.get("rueda"), row.get("mesa"), row.get("mixto")
#             )
#         return get_observaciones()
#
#     # Selección en historial
#     if trigger == "tabla-historial" and selected_rows:
#         jugada = historial_data[selected_rows[0]]
#         jugada_id = jugada["id"]
#
#         conn = get_connection()
#         cursor = conn.cursor(dictionary=True)
#         cursor.execute("SELECT * FROM observaciones WHERE jugada_id = %s", (jugada_id,))
#         data = cursor.fetchall()
#
#         if not data:
#             cursor.close()
#             cursor = conn.cursor()
#             cursor.execute("INSERT INTO observaciones (jugada_id) VALUES (%s)", (jugada_id,))
#             conn.commit()
#             cursor.close()
#             cursor = conn.cursor(dictionary=True)
#             cursor.execute("SELECT * FROM observaciones WHERE jugada_id = %s", (jugada_id,))
#             data = cursor.fetchall()
#
#         # Números de mesa
#         nums_mesa = [jugada.get("pos0"), jugada.get("pos1"), jugada.get("pos2"),
#                      jugada.get("pos3"), jugada.get("pos4")]
#         nums_mesa = [int(n) for n in nums_mesa if n not in (None, "", "null")]
#         if nums_mesa:
#             data[0]["observaciones_p"] = sugerir_observacion(nums_mesa)
#             data[0]["observaciones_a"] = sugerir_observacion_rueda(nums_mesa)
#
#         cursor.close()
#         conn.close()
#         return data
#
#     raise PreventUpdate
#
#
#
#
#
#
#
# @app.callback(
#     Output('tabla-observaciones', 'data', allow_duplicate=True),
#     Input('tabla-observaciones', 'data_previous'),
#     State('tabla-observaciones', 'data'),
#     prevent_initial_call=True
# )
# def update_observaciones(rows_prev, rows):
#     if rows_prev is None:
#         raise PreventUpdate
#
#     for i, row in enumerate(rows):
#         if row != rows_prev[i]:
#             jugada_id = row['jugada_id']
#
#             # Normalizamos observaciones_p y observaciones_a al formato "[x,y,z]"
#             obs_p = row.get('observaciones_p')
#             obs_a = row.get('observaciones_a')
#
#             def normalize(value):
#                 if value is None or value == "":
#                     return None
#                 if str(value).startswith("[") and str(value).endswith("]"):
#                     return str(value)
#                 try:
#                     lista = [int(x.strip()) for x in str(value).split(",")]
#                     return json.dumps(lista)
#                 except:
#                     return str(value)
#
#             obs_p_norm = normalize(obs_p)
#             obs_a_norm = normalize(obs_a)
#
#             # --- Aquí abrimos conexión y cursor ---
#             conn = get_connection()
#             cursor = conn.cursor()
#
#             cursor.execute(
#                 """
#                 UPDATE observaciones
#                 SET observaciones_p = %s,
#                     observaciones_a = %s
#                 WHERE jugada_id = %s
#                 """,
#                 (obs_p_norm, obs_a_norm, jugada_id)
#             )
#             conn.commit()
#             cursor.close()
#             conn.close()
#
#     return rows
#
#
# # --- Run ---
# if __name__ == "__main__":
#     app.run(debug=True, port=8053)

# import dash
# from dash import Dash, html, dcc, dash_table
# from dash.dependencies import Input, Output, State
# import mysql.connector
#
# app = Dash(__name__)
#
# # Función de conexión
# def get_connection():
#     return mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="admin",
#         database="mayor"
#     )
#
# # Layout principal
# app.layout = html.Div([
#     html.H3("Observaciones Test"),
#     dash_table.DataTable(
#         id='tabla-observaciones-test',
#         columns=[
#             {"name": "id", "id": "id"},
#             {"name": "jugada_id", "id": "jugada_id"},
#             {"name": "numeros_jugada", "id": "numeros_jugada"},
#             {"name": "dif1", "id": "dif1"},
#             {"name": "dif2", "id": "dif2"},
#             {"name": "dif3", "id": "dif3"},
#             {"name": "dif4", "id": "dif4"},
#             {"name": "progresiones", "id": "progresiones"},
#             {"name": "ampliaciones", "id": "ampliaciones", "editable": True}
#         ],
#         data=[],
#         editable=True,
#         style_table={'overflowX': 'auto'},
#         style_cell={'textAlign': 'center'}
#     ),
#     dcc.Interval(
#         id='interval-update',
#         interval=5000,  # refresca cada 5 segundos
#         n_intervals=0
#     )
# ])
#
# # Callback para cargar datos desde observaciones_test
# @app.callback(
#     Output('tabla-observaciones-test', 'data'),
#     Input('interval-update', 'n_intervals')
# )
# def actualizar_tabla(n):
#     conn = get_connection()
#     cursor = conn.cursor(dictionary=True)
#     cursor.execute("SELECT * FROM observaciones_test ORDER BY id DESC LIMIT 50")
#     datos = cursor.fetchall()
#     cursor.close()
#     conn.close()
#     return datos
#
# # Callback para actualizar campo ampliaciones cuando el usuario edite
# @app.callback(
#     Output('tabla-observaciones-test', 'data', allow_duplicate=True),
#     Input('tabla-observaciones-test', 'data'),
#     State('tabla-observaciones-test', 'data_previous'),
#     prevent_initial_call=True
# )
# def actualizar_ampliaciones(data, data_previous):
#     if data_previous is None:
#         return data
#     conn = get_connection()
#     cursor = conn.cursor()
#     for fila_nueva, fila_vieja in zip(data, data_previous):
#         if fila_nueva['ampliaciones'] != fila_vieja['ampliaciones']:
#             cursor.execute(
#                 "UPDATE observaciones_test SET ampliaciones=%s WHERE id=%s",
#                 (fila_nueva['ampliaciones'], fila_nueva['id'])
#             )
#     conn.commit()
#     cursor.close()
#     conn.close()
#     return data
#
# if __name__ == '__main__':
#     app.run(debug=True, port=8053)
import dash
from dash import Dash, html, dcc, dash_table
from dash.dependencies import Input, Output
import mysql.connector
import itertools

app = Dash(__name__)

# --- Conexión a la base ---
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin",
        database="mayor"
    )

# --- Diccionario número → índice ---
numero_a_indice = {
    0: 0, 32: 1, 15: 2, 19: 3, 4: 4, 21: 5, 2: 6, 25: 7, 17: 8,
    34: 9, 6: 10, 27: 11, 13: 12, 36: 13, 11: 14, 30: 15, 8: 16,
    23: 17, 10: 18, 5: 19, 24: 20, 16: 21, 33: 22, 1: 23, 20: 24,
    14: 25, 31: 26, 9: 27, 22: 28, 18: 29, 29: 30, 7: 31, 28: 32,
    12: 33, 35: 34, 3: 35, 26: 36
}
indice_a_numero = {v: k for k, v in numero_a_indice.items()}

# --- Funciones auxiliares ---
def detectar_progresiones(nums, limite=4):
    progresiones = []
    pares = []
    for comb in itertools.combinations(nums, 3):
        a, b, c = sorted(comb)
        if (b - a) == (c - b) and (b - a) <= 4:
            progresiones.append(comb)
            if len(progresiones) >= limite:
                break
    for comb in itertools.combinations(nums, 2):
        a, b = sorted(comb)
        d = b - a
        if d <= 4:
            pares.append((a, b, d))
    diferencias = {}
    for a, b, d in pares:
        diferencias.setdefault(d, []).append((a, b))
    pares_repetidos = {}
    for d, v in diferencias.items():
        if len(v) > 1:
            pares_repetidos[d] = v[:limite]
    return progresiones, pares_repetidos

def traducir_valor(n, mesa, rueda_indices):
    if n in rueda_indices:
        return indice_a_numero[n]
    return n

# def filtrar_pares_por_ganador(pares, mesa, rueda_indices, ganador):
#     resultado = []
#     for (a, b) in pares:
#         traducido_a = traducir_valor(a, mesa, rueda_indices)
#         traducido_b = traducir_valor(b, mesa, rueda_indices)
#         if ganador in [traducido_a, traducido_b]:
#             resultado.append(f"{traducido_a}-{traducido_b}")
#     return resultado

def procesar_jugada(jugada):
    mesa = [int(jugada.get("pos0")), int(jugada.get("pos1")),
            int(jugada.get("pos2")), int(jugada.get("pos3")),
            int(jugada.get("pos4"))]

    rueda_indices = [numero_a_indice[n] for n in mesa]
    jugada_total = mesa + rueda_indices

    progresiones, pares_repetidos = detectar_progresiones(jugada_total)
    numero_ganador = mesa[0]

    progresiones_txt = []
    if progresiones:
        for prog in progresiones:
            traducido = [traducir_valor(x, mesa, rueda_indices) for x in prog]
            if numero_ganador in traducido:
                progresiones_txt.append("-".join(map(str, traducido)))

    pares_dif1 = filtrar_pares_por_ganador(pares_repetidos.get(1, []), mesa, rueda_indices, numero_ganador)
    pares_dif2 = filtrar_pares_por_ganador(pares_repetidos.get(2, []), mesa, rueda_indices, numero_ganador)
    pares_dif3 = filtrar_pares_por_ganador(pares_repetidos.get(3, []), mesa, rueda_indices, numero_ganador)
    pares_dif4 = filtrar_pares_por_ganador(pares_repetidos.get(4, []), mesa, rueda_indices, numero_ganador)

    conn = get_connection()
    cursor = conn.cursor()
    sql = """
    INSERT INTO observaciones_test (jugada_id, numeros_jugada, dif1, dif2, dif3, dif4, progresiones, ampliaciones)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """
    valores = (
        jugada["id"],
        ",".join(map(str, mesa)),
        " | ".join(pares_dif1) if pares_dif1 else None,
        " | ".join(pares_dif2) if pares_dif2 else None,
        " | ".join(pares_dif3) if pares_dif3 else None,
        " | ".join(pares_dif4) if pares_dif4 else None,
        " | ".join(progresiones_txt) if progresiones_txt else None,
        None
    )
    cursor.execute(sql, valores)
    conn.commit()
    cursor.close()
    conn.close()
    print(f"✅ Jugada {jugada['id']} registrada en observaciones_test")

# --- Layout Dash ---
app.layout = html.Div([
    html.H3("Observaciones Test"),
    dash_table.DataTable(
        id='tabla-observaciones-test',
        columns=[
            {"name": "id", "id": "id"},
            {"name": "jugada_id", "id": "jugada_id"},
            {"name": "numeros_jugada", "id": "numeros_jugada"},
            {"name": "dif1", "id": "dif1"},
            {"name": "dif2", "id": "dif2"},
            {"name": "dif3", "id": "dif3"},
            {"name": "dif4", "id": "dif4"},
            {"name": "progresiones", "id": "progresiones"},
            {"name": "ampliaciones", "id": "ampliaciones", "editable": True}
        ],
        data=[],
        editable=True,
        style_table={'overflowX': 'auto'},
        style_cell={'textAlign': 'center'}
    ),
    dcc.Interval(
        id='interval-update',
        interval=5000,  # refresca cada 5 segundos
        n_intervals=0
    )
])

# --- Callback integrado ---
@app.callback(
    Output('tabla-observaciones-test', 'data'),
    Input('interval-update', 'n_intervals')
)
def actualizar_tabla(n):
    # Obtener última jugada de historial
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM historial ORDER BY fecha DESC LIMIT 1")
    jugada = cursor.fetchone()
    cursor.close()
    conn.close()

    if jugada:
        # Verificar si ya existe en observaciones_test
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM observaciones_test WHERE jugada_id = %s", (jugada["id"],))
        existe = cursor.fetchone()[0]
        cursor.close()
        conn.close()

        if existe == 0:
            try:
                procesar_jugada(jugada)
            except Exception as e:
                print(f"❌ Error al insertar jugada {jugada['id']}: {e}")

    # Devolver últimos registros
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM observaciones_test ORDER BY id DESC LIMIT 50")
    datos = cursor.fetchall()
    cursor.close()
    conn.close()
    return datos

if __name__ == '__main__':
    app.run(debug=True, port=8053)