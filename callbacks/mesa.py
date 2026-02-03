from dash.dependencies import Input, Output, State, ALL
from dash import callback_context
from core.ruleta import matrix
from core.mesa import generar_tabla_botones
from dash.exceptions import PreventUpdate

def register_callbacks_mesa(app):

    # 👉 Renderizar la mesa con seleccionados y ganadores
    @app.callback(
        Output("matriz-seleccion", "children"),
        Input("numeros-objetivo", "data"),   # ahora es un dict {"manuales":[],"prediccion":[]}
        Input("historial-caidas", "data")
    )
    def actualizar_selector(seleccionados, ganadores):
        seleccionados = seleccionados or {"manuales": [], "prediccion": []}
        ganadores = ganadores or []
        # unión de manuales + predicción
        seleccion_final = seleccionados["manuales"] + seleccionados["prediccion"]
        return generar_tabla_botones(matrix, seleccion_final, ganadores)

    # 👉 Actualizar seleccionados al hacer click en la mesa
    @app.callback(
        Output("numeros-objetivo", "data", allow_duplicate=True),
        Input({"type": "boton-numero", "index": ALL}, "n_clicks"),
        State("numeros-objetivo", "data"),
        prevent_initial_call=True
    )
    def actualizar_seleccion(clicks, seleccion_actual):
        seleccion_actual = seleccion_actual or {"manuales": [], "prediccion": []}
        ctx = callback_context

        if not ctx.triggered_id:
            return seleccion_actual

        triggered_id = ctx.triggered_id  # dict {"type":"boton-numero","index":X}
        numero = triggered_id["index"]

        # Alternar selección manual
        if numero in seleccion_actual["manuales"]:
            seleccion_actual["manuales"].remove(numero)
        elif len(seleccion_actual["manuales"]) < 20:
            seleccion_actual["manuales"].append(numero)

        # asegurar que el 0 siempre esté
        if 0 not in seleccion_actual["manuales"]:
            seleccion_actual["manuales"].append(0)

        return seleccion_actual

    # 👉 Seleccionar Top9 automático desde predicción
    @app.callback(
        Output("numeros-objetivo", "data", allow_duplicate=True),
        Input("resultado-prediccion", "data"),
        State("numeros-objetivo", "data"),
        prevent_initial_call=True
    )
    def seleccionar_top9_automatico(resultado, seleccion_actual):
        if not resultado:
            raise PreventUpdate

        seleccion_actual = seleccion_actual or {"manuales": [], "prediccion": []}

        # Extraer top 9 desde la predicción SQL
        top9 = resultado.get("predicciones", [])[:9]
        numeros_top9 = [n for n, f in top9]

        if 0 not in numeros_top9:
            numeros_top9.append(0)

        # 👉 reemplazar predicción anterior
        seleccion_actual["prediccion"] = numeros_top9

        return seleccion_actual
