# import dash
# from dash import Dash, html, dcc, dash_table
# from dash.dependencies import Input, Output, State
# from db import get_connection
# from logic import procesar_jugada
# import json
#
# # Leer configuración
# with open("config.json") as f:
#     cfg = json.load(f)
#
# app_a = Dash(__name__)
#
# app_a.layout = html.Div([
#     html.H3("Observaciones Test"),
#     dash_table.DataTable(
#         id='tabla-observaciones-test',
#         columns=[
#             {"name": "jugada_id", "id": "jugada_id"},
#             {"name": "numeros_jugada", "id": "numeros_jugada"},
#             {"name": "dif1", "id": "dif1", "editable": True},
#             {"name": "dif2", "id": "dif2", "editable": True},
#             {"name": "dif3", "id": "dif3", "editable": True},
#             {"name": "dif4", "id": "dif4", "editable": True},
#             {"name": "progresiones", "id": "progresiones"},
#             {"name": "ampliaciones", "id": "ampliaciones", "editable": True}
#         ],
#         data=[],
#         editable=True
#     ),
#     # dcc.Interval(id='interval-update', interval=cfg["refresh_interval"], n_intervals=0)
#     html.Button("Actualizar tabla", id="btn-update", n_clicks=0)
# ])
#
# # Callback 1: refrescar datos y completar jugadas pendientes
# # @app_a.callback(
# #     Output('tabla-observaciones-test', 'data', allow_duplicate=True),
# #     Input('interval-update', 'n_intervals'),
# #     prevent_initial_call=True   # <-- añadir aquí
# #
# # )
# # def actualizar_tabla(n):
# #     conn = get_connection()
# #     cursor = conn.cursor(dictionary=True)
# #
# #     # Buscar jugadas en observaciones_test con campos vacíos
# #     cursor.execute("""
# #         SELECT o.*, h.pos0, h.pos1, h.pos2, h.pos3, h.pos4
# #         FROM observaciones_test o
# #         JOIN historial h ON o.jugada_id = h.id
# #         WHERE o.dif1 IS NULL OR o.dif2 IS NULL OR o.dif3 IS NULL
# #               OR o.dif4 IS NULL OR o.progresiones IS NULL
# #     """)
# #     pendientes = cursor.fetchall()
# #
# #     for jugada in pendientes:
# #         try:
# #             valores = procesar_jugada(jugada)
# #             sql_update = """
# #                 UPDATE observaciones_test
# #                 SET numeros_jugada=%s, dif1=%s, dif2=%s, dif3=%s, dif4=%s,
# #                     progresiones=%s, ampliaciones=%s
# #                 WHERE jugada_id=%s
# #             """
# #             cursor.execute(sql_update, (
# #                 valores[1], valores[2], valores[3], valores[4],
# #                 valores[5], valores[6], valores[7], valores[0]
# #             ))
# #         except Exception as e:
# #             jugada_id = jugada.get("jugada_id", "desconocido")
# #             print(f"⚠️ Error procesando jugada {jugada_id}: {e}")
# #
# #     # Un solo commit al final
# #     conn.commit()
# #
# #     # Devolver últimos registros
# #     cursor.execute("SELECT * FROM observaciones_test ORDER BY id DESC LIMIT 50")
# #     datos = cursor.fetchall()
# #     cursor.close()
# #     conn.close()
# #     return datos
# @app_a.callback(
#     Output('tabla-observaciones-test', 'data', allow_duplicate=True),
#     Input('btn-update', 'n_clicks'),
#     prevent_initial_call=True
# )
# def actualizar_tabla(n_clicks):
#     conn = get_connection()
#     cursor = conn.cursor(dictionary=True)
#
#     # Buscar jugadas pendientes
#     cursor.execute("""
#         SELECT o.*, h.pos0, h.pos1, h.pos2, h.pos3, h.pos4
#         FROM observaciones_test o
#         JOIN historial h ON o.jugada_id = h.id
#         WHERE o.dif1 IS NULL OR o.dif2 IS NULL OR o.dif3 IS NULL
#               OR o.dif4 IS NULL OR o.progresiones IS NULL
#     """)
#     pendientes = cursor.fetchall()
#
#     for jugada in pendientes:
#         try:
#             valores = procesar_jugada(jugada)
#             sql_update = """
#                 UPDATE observaciones_test
#                 SET numeros_jugada=%s, dif1=%s, dif2=%s, dif3=%s, dif4=%s,
#                     progresiones=%s, ampliaciones=%s
#                 WHERE jugada_id=%s
#             """
#             cursor.execute(sql_update, (
#                 valores[1], valores[2], valores[3], valores[4],
#                 valores[5], valores[6], valores[7], valores[0]
#             ))
#         except Exception as e:
#             print(f"⚠️ Error procesando jugada {jugada.get('jugada_id','?')}: {e}")
#
#     conn.commit()
#
#     # Devolver últimos registros
#     cursor.execute("SELECT * FROM observaciones_test ORDER BY id DESC LIMIT 50")
#     datos = cursor.fetchall()
#     cursor.close()
#     conn.close()
#     return datos
# # Callback 2: guardar ediciones manuales
# # @app_a.callback(
# #     Output('tabla-observaciones-test', 'data', allow_duplicate=True),
# #     Input('tabla-observaciones-test', 'data'),
# #     prevent_initial_call=True
# # )
# # def guardar_ediciones(rows):
# #     if rows is None:
# #         return []
# #
# #     conn = get_connection()
# #     cursor = conn.cursor()
# #
# #     try:
# #         for row in rows:
# #             sql_update = """
# #                 UPDATE observaciones_test
# #                 SET dif1=%s, dif2=%s, dif3=%s, dif4=%s, ampliaciones=%s
# #                 WHERE jugada_id=%s
# #             """
# #             cursor.execute(sql_update, (
# #                 row.get("dif1"),
# #                 row.get("dif2"),
# #                 row.get("dif3"),
# #                 row.get("dif4"),
# #                 row.get("ampliaciones"),
# #                 row.get("jugada_id")
# #             ))
# #         conn.commit()
# #     except Exception as e:
# #         print(f"⚠️ Error guardando ediciones: {e}")
# #     finally:
# #         cursor.close()
# #         conn.close()
# #
# #     return rows
# from dash.exceptions import PreventUpdate
#
# @app_a.callback(
#     Output('tabla-observaciones-test', 'data', allow_duplicate=True),
#     Input('tabla-observaciones-test', 'data'),
#     State('tabla-observaciones-test', 'data_previous'),
#     prevent_initial_call=True
# )
# def guardar_ediciones(current_rows, previous_rows):
#     if current_rows is None or previous_rows is None:
#         raise PreventUpdate
#
#     conn = get_connection()
#     cursor = conn.cursor()
#
#     try:
#         for i, row in enumerate(current_rows):
#             # Solo actualizamos si la fila cambió respecto a la anterior
#             if row != previous_rows[i]:
#                 sql_update = """
#                     UPDATE observaciones_test
#                     SET dif1=%s, dif2=%s, dif3=%s, dif4=%s, ampliaciones=%s
#                     WHERE jugada_id=%s
#                 """
#                 cursor.execute(sql_update, (
#                     row.get("dif1"),
#                     row.get("dif2"),
#                     row.get("dif3"),
#                     row.get("dif4"),
#                     row.get("ampliaciones"),
#                     row.get("jugada_id")
#                 ))
#         conn.commit()
#     except Exception as e:
#         print(f"⚠️ Error guardando ediciones: {e}")
#     finally:
#         cursor.close()
#         conn.close()
#
#     return current_rows
# if __name__ == '__main__':
#     app_a.run(debug=True, port=8053)

# import dash
# from dash import Dash, html, dcc, dash_table
# from dash.dependencies import Input, Output, State
# from db import get_connection
# from logic import procesar_jugada
# import json
# from dash.exceptions import PreventUpdate
#
# # Leer configuración
# with open("config.json") as f:
#     cfg = json.load(f)
#
# app_a = Dash(__name__)
#
# app_a.layout = html.Div([
#     html.H3("Observaciones Test"),
#     dash_table.DataTable(
#         id='tabla-observaciones-test',
#         columns=[
#             {"name": "jugada_id", "id": "jugada_id"},
#             {"name": "numeros_jugada", "id": "numeros_jugada"},
#             {"name": "dif1", "id": "dif1", "editable": True},
#             {"name": "dif2", "id": "dif2", "editable": True},
#             {"name": "dif3", "id": "dif3", "editable": True},
#             {"name": "dif4", "id": "dif4", "editable": True},
#             {"name": "progresiones", "id": "progresiones"},
#             {"name": "ampliaciones", "id": "ampliaciones", "editable": True}
#         ],
#         data=[],
#         editable=True
#     ),
#     html.Button("Actualizar tabla", id="btn-update", n_clicks=0)  # 👈 botón manual
# ])
#
# # Callback 1: refrescar datos y completar jugadas pendientes
# @app_a.callback(
#     Output('tabla-observaciones-test', 'data', allow_duplicate=True),
#     Input('btn-update', 'n_clicks'),
#     prevent_initial_call=True
# )
# def actualizar_tabla(n_clicks):
#     if n_clicks == 0:
#         raise PreventUpdate
#
#     conn = get_connection()
#     cursor = conn.cursor(dictionary=True)
#
#     # Buscar jugadas pendientes
#     cursor.execute("""
#         SELECT o.*, h.pos0, h.pos1, h.pos2, h.pos3, h.pos4
#         FROM observaciones_test o
#         JOIN historial h ON o.jugada_id = h.id
#         WHERE o.dif1 IS NULL OR o.dif2 IS NULL OR o.dif3 IS NULL
#               OR o.dif4 IS NULL OR o.progresiones IS NULL
#     """)
#     pendientes = cursor.fetchall()
#
#     for jugada in pendientes:
#         try:
#             valores = procesar_jugada(jugada)
#             sql_update = """
#                 UPDATE observaciones_test
#                 SET numeros_jugada=%s, dif1=%s, dif2=%s, dif3=%s, dif4=%s,
#                     progresiones=%s, ampliaciones=%s
#                 WHERE jugada_id=%s
#             """
#             cursor.execute(sql_update, (
#                 valores[1], valores[2], valores[3], valores[4],
#                 valores[5], valores[6], valores[7], valores[0]
#             ))
#         except Exception as e:
#             print(f"⚠️ Error procesando jugada {jugada.get('jugada_id','?')}: {e}")
#
#     conn.commit()
#
#     # Devolver últimos registros
#     cursor.execute("SELECT * FROM observaciones_test ORDER BY id DESC LIMIT 50")
#     datos = cursor.fetchall()
#     cursor.close()
#     conn.close()
#     return datos
#
# # Callback 2: guardar ediciones manuales
# @app_a.callback(
#     Output('tabla-observaciones-test', 'data', allow_duplicate=True),
#     Input('tabla-observaciones-test', 'data'),
#     State('tabla-observaciones-test', 'data_previous'),
#     prevent_initial_call=True
# )
# def guardar_ediciones(current_rows, previous_rows):
#     if current_rows is None or previous_rows is None:
#         raise PreventUpdate
#
#     conn = get_connection()
#     cursor = conn.cursor()
#
#     try:
#         for i, row in enumerate(current_rows):
#             if row != previous_rows[i]:  # 👈 solo actualiza si cambió
#                 sql_update = """
#                     UPDATE observaciones_test
#                     SET dif1=%s, dif2=%s, dif3=%s, dif4=%s, ampliaciones=%s
#                     WHERE jugada_id=%s
#                 """
#                 cursor.execute(sql_update, (
#                     row.get("dif1"),
#                     row.get("dif2"),
#                     row.get("dif3"),
#                     row.get("dif4"),
#                     row.get("ampliaciones"),
#                     row.get("jugada_id")
#                 ))
#         conn.commit()
#     except Exception as e:
#         print(f"⚠️ Error guardando ediciones: {e}")
#     finally:
#         cursor.close()
#         conn.close()
#
#     return current_rows
#
# if __name__ == '__main__':
#     app_a.run(debug=True, port=8053)

import dash
from dash import Dash, html, dcc, dash_table
from dash.dependencies import Input, Output, State
from db import get_connection
from logic import procesar_jugada
import json
from dash.exceptions import PreventUpdate

# Leer configuración
with open("config.json") as f:
    cfg = json.load(f)

app_a = Dash(__name__)

app_a.layout = html.Div([
    html.H3("Observaciones Test"),
    dash_table.DataTable(
        id='tabla-observaciones-test',
        columns=[
            {"name": "jugada_id", "id": "jugada_id"},
            {"name": "numeros_jugada", "id": "numeros_jugada"},
            {"name": "dif1", "id": "dif1", "editable": True},
            {"name": "dif2", "id": "dif2", "editable": True},
            {"name": "dif3", "id": "dif3", "editable": True},
            {"name": "dif4", "id": "dif4", "editable": True},
            {"name": "progresiones", "id": "progresiones"},
            {"name": "geom_progresiones", "id": "geom_progresiones"},
            {"name": "mod_progresiones", "id": "mod_progresiones"},
            {"name": "ampliaciones", "id": "ampliaciones", "editable": True}
        ],
        data=[],
        editable=True
    ),
    html.Button("Actualizar tabla", id="btn-update", n_clicks=0)  # 👈 botón manual
])


# Callback 1: refrescar datos y completar jugadas pendientes
@app_a.callback(
    Output('tabla-observaciones-test', 'data', allow_duplicate=True),
    Input('btn-update', 'n_clicks'),
    prevent_initial_call=True
)
def actualizar_tabla(n_clicks):
    if n_clicks == 0:
        raise PreventUpdate

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    # Buscar jugadas pendientes
    cursor.execute("""
        SELECT o.*, h.pos0, h.pos1, h.pos2, h.pos3, h.pos4
        FROM observaciones_test o
        JOIN historial h ON o.jugada_id = h.id
        WHERE o.dif1 IS NULL OR o.dif2 IS NULL OR o.dif3 IS NULL 
              OR o.dif4 IS NULL OR o.progresiones IS NULL
              OR o.geom_progresiones IS NULL OR o.mod_progresiones IS NULL
    """)
    pendientes = cursor.fetchall()

    for jugada in pendientes:
        try:
            valores = procesar_jugada(jugada)
            # 👇 DEBUG: mostrar en consola lo que devuelve procesar_jugada
            print(f"👉 Jugada {jugada['jugada_id']} procesada: {valores}")

            sql_update = """
                UPDATE observaciones_test
                SET numeros_jugada=%s, dif1=%s, dif2=%s, dif3=%s, dif4=%s,
                    progresiones=%s, geom_progresiones=%s, mod_progresiones=%s,
                    ampliaciones=%s
                WHERE jugada_id=%s
            """
            cursor.execute(sql_update, (
                valores[1], valores[2], valores[3], valores[4],
                valores[5], valores[6], valores[7], valores[8],
                valores[9], valores[0]
            ))
        except Exception as e:
            print(f"⚠️ Error procesando jugada {jugada.get('jugada_id', '?')}: {e}")

    conn.commit()

    # Devolver últimos registros
    cursor.execute("SELECT * FROM observaciones_test ORDER BY id DESC LIMIT 50")
    datos = cursor.fetchall()
    cursor.close()
    conn.close()
    return datos


# Callback 2: guardar ediciones manuales
@app_a.callback(
    Output('tabla-observaciones-test', 'data', allow_duplicate=True),
    Input('tabla-observaciones-test', 'data'),
    State('tabla-observaciones-test', 'data_previous'),
    prevent_initial_call=True
)
def guardar_ediciones(current_rows, previous_rows):
    if current_rows is None or previous_rows is None:
        raise PreventUpdate

    conn = get_connection()
    cursor = conn.cursor()

    try:
        for i, row in enumerate(current_rows):
            if row != previous_rows[i]:  # 👈 solo actualiza si cambió
                sql_update = """
                    UPDATE observaciones_test
                    SET dif1=%s, dif2=%s, dif3=%s, dif4=%s,
                        ampliaciones=%s, geom_progresiones=%s, mod_progresiones=%s
                    WHERE jugada_id=%s
                """
                cursor.execute(sql_update, (
                    row.get("dif1"),
                    row.get("dif2"),
                    row.get("dif3"),
                    row.get("dif4"),
                    row.get("ampliaciones"),
                    row.get("geom_progresiones"),
                    row.get("mod_progresiones"),
                    row.get("jugada_id")
                ))
        conn.commit()
    except Exception as e:
        print(f"⚠️ Error guardando ediciones: {e}")
    finally:
        cursor.close()
        conn.close()

    return current_rows


if __name__ == '__main__':
    app_a.run(debug=True, port=8053)
