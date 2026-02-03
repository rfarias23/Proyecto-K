from dash.dependencies import Input, Output, State
import random
from core.grafico import ruleta_completa
from core.ruleta import orden_ruleta
from dash import html
from dash.exceptions import PreventUpdate
from dash import callback_context, no_update
import mysql.connector

# ✅ Importar módulo de predicción
from modulo_prediccion import ModuloPrediccion
mod = ModuloPrediccion()

from dao_historial import DaoHistorial
dao_historial = DaoHistorial()


def register_callbacks_jugada(app):

    # 👉 Callback para activar/desactivar predicciones (flag ON/OFF)
    @app.callback(
        Output("predicciones-activadas", "data"),
        Input("boton-predicciones", "n_clicks"),
        prevent_initial_call=True
    )
    def toggle_predicciones(n):
        if n is None:
            raise PreventUpdate
        return n % 2 == 1

    # 👉 Callback principal de jugada
    @app.callback(
        [
            Output("grafico-ruleta", "figure"),
            Output("historial-caidas", "data"),
            Output("registro-jugadas", "data"),
            Output("resultado-comparacion", "children"),
            Output("numero-ganador", "data"),
            Output("panel-prediccion", "children", allow_duplicate=True),
            Output("resultado-prediccion", "data")
        ],
        [
            Input("boton-girar", "n_clicks"),
            Input("numeros-objetivo", "data")
        ],
        [
            State("historial-caidas", "data"),
            State("registro-jugadas", "data"),
            State("predicciones-activadas", "data")
        ],
        prevent_initial_call=True
    )
    def actualizar_jugada(n_clicks, seleccionados, historial, registro, predicciones_activadas):
        # Normalizar seleccionados
        if not isinstance(seleccionados, dict):
            seleccionados = {"manuales": [], "prediccion": []}

        # Construir seleccion_final
        seleccion_final = seleccionados["manuales"] + seleccionados["prediccion"]
        if 0 not in seleccion_final:
            seleccion_final.append(0)

        ctx = callback_context
        trigger = ctx.triggered_id

        registro = registro if isinstance(registro, dict) else {}

        if trigger == "numeros-objetivo":
            fila = dao_historial.ultima()
            jugada_actual = [fila["pos0"], fila["pos1"], fila["pos2"], fila["pos3"], fila["pos4"]]
            ganador = jugada_actual[0]
            caidas = jugada_actual[:5]

            fig = ruleta_completa(jugada_actual, ganador, caidas, seleccion_final, caidas)
            return fig, no_update, no_update, no_update, no_update, no_update, no_update

        if trigger == "boton-girar":
            nuevo_numero = random.choice(orden_ruleta)

            fila_prev = dao_historial.ultima()
            if fila_prev:
                jugada_actual_prev = [fila_prev["pos0"], fila_prev["pos1"], fila_prev["pos2"], fila_prev["pos3"], fila_prev["pos4"]]
            else:
                jugada_actual_prev = [None, None, None, None, None]

            dao_historial.insert_desde_jugada(nuevo_numero, jugada_actual_prev)

            fila = dao_historial.ultima()
            jugada_actual = [fila["pos0"], fila["pos1"], fila["pos2"], fila["pos3"], fila["pos4"]]

            ganador = jugada_actual[0]
            caidas = jugada_actual[:5]

            seleccion_final = seleccionados["manuales"] + seleccionados["prediccion"]
            if 0 not in seleccion_final:
                seleccion_final.append(0)

            registro[str(n_clicks)] = {
                "numero": nuevo_numero,
                "acierto": (nuevo_numero in seleccion_final)
            }

            fig = ruleta_completa(
                jugada_actual=jugada_actual,
                ganador=ganador,
                caidas=caidas,
                seleccionados=seleccion_final,
                numeros_mesa=caidas
            )

            resultado = (
                f"🎯 ¡Acertaste! El número {nuevo_numero} está en tu selección."
                if nuevo_numero in seleccion_final
                else f"❌ No acertaste. El número ganador fue {nuevo_numero}."
            )

            return fig, caidas, registro, resultado, nuevo_numero, "", None

        raise PreventUpdate

    # 👉 Callback para activar predicciones
    @app.callback(
        [
            Output("numeros-objetivo", "data"),
            Output("panel-prediccion", "children", allow_duplicate=True),
            Output("grafico-ruleta", "figure", allow_duplicate=True)
        ],
        Input("boton-predicciones", "n_clicks"),
        State("historial-caidas", "data"),
        State("numeros-objetivo", "data"),
        prevent_initial_call=True
    )
    def activar_predicciones(n_clicks, historial, seleccionados_):
        if n_clicks is None:
            raise PreventUpdate

        # Normalizar seleccionados
        if not isinstance(seleccionados_, dict):
            seleccionados_ = {"manuales": [], "prediccion": []}

        predicciones_activadas = (n_clicks % 2 == 1)

        # Construir seleccion_final
        seleccion_final = seleccionados_["manuales"] + seleccionados_["prediccion"]
        if 0 not in seleccion_final:
            seleccion_final.append(0)

        fila = dao_historial.ultima()
        jugada_actual = [fila["pos0"], fila["pos1"], fila["pos2"], fila["pos3"], fila["pos4"]]
        ganador = jugada_actual[0]
        caidas = jugada_actual[:4]

        fig = ruleta_completa(
            jugada_actual=jugada_actual,
            ganador=ganador,
            caidas=caidas,
            seleccionados=seleccion_final,
            numeros_mesa=caidas
        )

        ultimo_ganador = historial[0] if historial else None

        # 🔴 Botón apagado → limpiar automáticos, dejar manuales
        if not predicciones_activadas:
            seleccionados_["prediccion"] = []
            seleccion_final = seleccionados_["manuales"][:]
            if 0 not in seleccion_final:
                seleccion_final.append(0)
            return seleccionados_, "", fig

        # 🟢 Botón encendido → calcular Top9 si hay historial suficiente
        if len(historial) >= 4:
            jugada_real = historial[:4]
            resultado_prediccion = mod.predecir(jugada_real)
            mod.guardar_prediccion(jugada_real, resultado_prediccion)

            top9 = [n for n, f in resultado_prediccion["predicciones"][:9]]
            seleccionados_["prediccion"] = top9


            seleccion_final = seleccionados_["manuales"] + top9
            if 0 not in seleccion_final:
                seleccion_final.append(0)
            seleccion_final = seleccion_final[:29]

            panel = html.Div([
                html.Div(f"➡️ Top9: {top9}"),
                html.Div(f"Equivalentes encontrados: {resultado_prediccion['total_equivalentes']}"),
                html.Div(f"Jugada enviada: {jugada_real}")
            ])

            fila = dao_historial.ultima()
            jugada_actual = [fila["pos0"], fila["pos1"], fila["pos2"], fila["pos3"], fila["pos4"]]
            ganador = jugada_actual[0]
            caidas = jugada_actual[:4]

            fig = ruleta_completa(
                jugada_actual=jugada_actual,
                ganador=ganador,
                caidas=caidas,
                seleccionados=seleccion_final,
                numeros_mesa=caidas
            )
            return seleccionados_, panel, fig

        # 🟡 Historial insuficiente → solo mostrar manuales
        seleccion_final = seleccionados_["manuales"][:]
        if 0 not in seleccion_final:
            seleccion_final.append(0)

        panel = html.Div("Historial insuficiente para predicciones")

        fig = ruleta_completa(
            jugada_actual=jugada_actual,
            ganador=ganador,
            caidas=caidas,
            seleccionados=seleccion_final,
            numeros_mesa=caidas
        )
        return seleccionados_, panel, fig


        # 🟡 Historial insuficiente → solo mostrar manuales
        seleccion_final = seleccion_actual["manuales"][:]
        if 0 not in seleccion_final:
            seleccion_final.append(0)

        fig = ruleta_completa(
            numero_ganador=ultimo_ganador,  # 👈 nunca None
            caidas=historial,
            seleccionados=seleccion_final,
            numeros_mesa=historial
        )
        return seleccion_final, panel, fig

    # 👉 Callback del diccionario
    @app.callback(
        Output("diccionario-mostrado", "children"),
        Input("registro-jugadas", "data")
    )
    def mostrar_diccionario(registro):
        if not registro:
            return "Sin giros aún."

        giros_ordenados = sorted(registro.items(), key=lambda x: int(x[0]), reverse=True)

        elementos = []
        for k, v in giros_ordenados:
            numero = v["numero"]
            acierto = v["acierto"]

            estilo_chip = {
                "padding": "4px 8px",
                "margin": "2px",
                "borderRadius": "6px",
                "fontSize": "14px",
                "fontWeight": "bold",
                "display": "inline-block",
                "backgroundColor": "#FFD700" if acierto else "transparent"
            }

            elementos.append(html.Span(f"Giro {k}: {numero}", style=estilo_chip))

        return html.Div(
            elementos,
            style={
                "display": "flex",
                "flexWrap": "wrap",
                "gap": "6px",
                "justifyContent": "center",
                "marginTop": "10px"
            }
        )

    # 👉 Callback de selección manual
    @app.callback(
        [
            Output("numeros-objetivo", "data", allow_duplicate=True),
            Output("mensaje-guardado", "children")
        ],
        Input("grafico-ruleta", "clickData"),
        State("numeros-objetivo", "data"),
        prevent_initial_call=True
    )
    def actualizar_seleccion(clickData, seleccion_actual):
        # Normalizar seleccion_actual
        if not isinstance(seleccion_actual, dict):
            seleccion_actual = {"manuales": [], "prediccion": []}

        if clickData is None:
            raise PreventUpdate

        numero = int(clickData["points"][0]["text"])

        if numero == 0:
            return seleccion_actual, "⚠️ El 0 está siempre seleccionado automáticamente."

        # Agregar número manual si no está y hay espacio (<8)
        if numero not in seleccion_actual["manuales"] and len(seleccion_actual["manuales"]) < 20:
            seleccion_actual["manuales"].append(numero)

        # Asegurar que el 0 siempre esté
        if 0 not in seleccion_actual["manuales"]:
            seleccion_actual["manuales"].append(0)

        return seleccion_actual, f"✅ Selección actualizada: {seleccion_actual['manuales']}"


