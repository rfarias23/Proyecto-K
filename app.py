# app-py opertiva hasta sonido actual
from dash import Dash
from layout.estructura import layout
from callbacks.jugada import register_callbacks_jugada
from callbacks.mesa import register_callbacks_mesa
import webbrowser
from threading import Timer
from dash import Dash
from dash import callback_context
from dash.dependencies import Input, Output, State   # 👈 importa Output, Input y State


app = Dash(__name__, suppress_callback_exceptions=True)
app.layout = layout

# Registrar callbacks
register_callbacks_mesa(app)
register_callbacks_jugada(app)

# Clientside callback para sonido (separado, no toca el tablero)
app.clientside_callback(
    """
function(numero_ganador, seleccionados) {
    var ganador = parseInt(numero_ganador, 10);
    var objetivos = [];

    if (seleccionados) {
        if (Array.isArray(seleccionados)) {
            // caso antiguo (lista)
            objetivos = seleccionados.map(x => parseInt(x, 10));
        } else if (typeof seleccionados === "object") {
            // caso robusto (diccionario)
            var manuales = seleccionados.manuales || [];
            var prediccion = seleccionados.prediccion || [];
            objetivos = manuales.concat(prediccion).map(x => parseInt(x, 10));
        }
    }

    if (!isNaN(ganador) && objetivos.includes(ganador)) {
        var audio = document.getElementById('sonido-acierto');
        if (audio) {
            audio.currentTime = 0;
            audio.play();
        }
    }
    return ganador;
}
    """,
    Output("trigger-sonido", "data"),
    Input("numero-ganador", "data"),
    State("numeros-objetivo", "data")   # 👈 ahora usamos directamente la mesa
)
def abrir_navegador():
    webbrowser.open_new("http://127.0.0.1:8050")

if __name__ == "__main__":

    # Abre el navegador automáticamente 2 segundo después de iniciar
    Timer(2, abrir_navegador).start()
    app.run(debug=True, port=8050)
