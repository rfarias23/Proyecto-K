import plotly.graph_objects as go
import math
from core.ruleta import *
from core.ruleta import orden_ruleta, number_colors

# Variable global para el radio de la bolita que señala el numero ganador
RADIO_BOLA = 0.40

# def ruleta_completa(jugada_actual,numero_ganador=None, caidas=None, seleccionados=None, numeros_mesa=None):
def ruleta_completa(jugada_actual, ganador, caidas, seleccionados, numeros_mesa):
    # usar jugada_actual dentro
    titulo = f"Jugada actual : {ganador}, " + ",".join(map(str, jugada_actual[1:5]))





    fig = go.Figure()
    desfase_global = math.radians(85)

    # --- Base ritual ---
    radios = [1.0, 0.80, 0.5]
    colores = ["white", "white", "black"]
    for r, color in zip(radios, colores):
        fig.add_shape(
            type="circle", xref="x", yref="y",
            x0=-r, y0=-r, x1=r, y1=r,
            line=dict(color=color, width=2),
            fillcolor="rgba(0,0,0,0)" if color != "black" else "black"
        )

    # Rayos
    num_slices = len(orden_ruleta)
    r_extendido = 1.25
    for i in range(num_slices):
        angle = -2 * math.pi * i / num_slices + desfase_global
        x = r_extendido * math.cos(angle)
        y = r_extendido * math.sin(angle)
        fig.add_shape(type="line", x0=0, y0=0, x1=x, y1=y, line=dict(color="white", width=1))

    #Círculos rituales
    # Círculos rituales con coordenadas referenciales
    fig.add_shape(
        type="circle",
        xref="x", yref="y",
        x0=-1.25, y0=-1.25, x1=1.25, y1=1.25,
        line=dict(color="white", width=2),
        fillcolor="rgba(0,0,0,0)"
    )


    fig.add_shape(
        type="circle",
        xref="x", yref="y",
        x0=-0.5, y0=-0.5, x1=0.5, y1=0.5,
        line=dict(color="black", width=2),
        fillcolor="black"
    )
    # Segmentos coloreados
    r_outer, r_inner = 1.25, 1.0
    for i, numero in enumerate(orden_ruleta):
        color = number_colors.get(numero, "white")
        angle_start = -2 * math.pi * i / num_slices + desfase_global
        angle_end = -2 * math.pi * (i + 1) / num_slices + desfase_global
        x0, y0 = r_outer * math.cos(angle_start), r_outer * math.sin(angle_start)
        x1, y1 = r_outer * math.cos(angle_end), r_outer * math.sin(angle_end)
        x2, y2 = r_inner * math.cos(angle_end), r_inner * math.sin(angle_end)
        x3, y3 = r_inner * math.cos(angle_start), r_inner * math.sin(angle_start)
        fig.add_trace(go.Scatter(
            x=[x0, x1, x2, x3, x0], y=[y0, y1, y2, y3, y0],
            fill='toself', mode='lines',
            line=dict(color=color, width=0.5), fillcolor=color,
            hoverinfo='skip', showlegend=False
        ))

    # Números rituales
    for i, numero in enumerate(orden_ruleta):
        r_texto = 1.13
        angle = -2 * math.pi * (i + 0.5) / num_slices + desfase_global
        x, y = r_texto * math.cos(angle), r_texto * math.sin(angle)
        fig.add_trace(go.Scatter(
            x=[x], y=[y], mode='text',
            text=[str(numero)], textfont=dict(color='white', size=16),
            showlegend=False
        ))

    # --- Anotaciones dinámicas ---

    # Bolita del número ganador girando en radio externo
    if ganador is not None and ganador in orden_ruleta:
        index = orden_ruleta.index(ganador)

        # Ángulo dinámico: puedes usar un contador de frames o len(caidas) para simular movimiento
        angle = -2 * math.pi * (index + 0.5) / num_slices + desfase_global

        # Radio externo
        r_bola = RADIO_BOLA
        x, y = r_bola * math.cos(angle), r_bola * math.sin(angle)

        # --- Rayo del número ganador ---
        if ganador is not None and ganador in orden_ruleta:
            index = orden_ruleta.index(ganador)

            # Ángulo hacia el número ganador
            angle = -2 * math.pi * (index + 0.5) / num_slices + desfase_global

            # --- Primer tramo: desde el centro hasta radio 0.5 ---
            x1, y1 = 0.5 * math.cos(angle), 0.5 * math.sin(angle)
            fig.add_shape(
                type="line",
                x0=0, y0=0,  # centro
                x1=x1, y1=y1,  # extremo en radio 0.5
                line=dict(color="white", width=3)
            )

            # --- Segundo tramo: desde radio 1.20 hasta radio 1.30 ---
            r_start, r_end = 1.25, 1.40
            x2, y2 = r_start * math.cos(angle), r_start * math.sin(angle)
            x3, y3 = r_end * math.cos(angle), r_end * math.sin(angle)
            fig.add_shape(
                type="line",
                x0=x2, y0=y2,  # inicio en radio 1.25
                x1=x3, y1=y3,  # fin en radio 1.40
                line=dict(color="white", width=18)
            )
    # Bolitas en circunferencia exterior (historial)
    if caidas:
        for numero in caidas:
            if numero in orden_ruleta:
                index = orden_ruleta.index(numero)
                angle = -2 * math.pi * (index + 0.5) / num_slices + desfase_global
                x, y = 0.92 * math.cos(angle), 0.92 * math.sin(angle)
                fig.add_shape(
                    type="circle",
                    x0=x - 0.06, y0=y - 0.06, x1=x + 0.06, y1=y + 0.06,
                    line=dict(color="WHITE", width=1),  # borde BLANCO
                    fillcolor="white"  # relleno blanco
                )




    # Números mesa
    if numeros_mesa:
        for numero in numeros_mesa:
            if numero in orden_ruleta:
                index = numero
                angle = -2 * math.pi * (index - 0.5) / num_slices + desfase_global
                x, y = 0.66 * math.cos(angle), 0.66 * math.sin(angle)
                fig.add_trace(go.Scatter(
                    x=[x], y=[y], mode="text",
                    text=[str(numero)],
                    textfont=dict(color="white", size=12, family="Arial Black"),
                    showlegend=False
                ))

    # --- Layout final ---
    # Jugada actual completa: ganador + 4 previos


    # Ganador siempre es pos0
    ganador = jugada_actual[0]

    # Los 4 previos son pos1..pos4
    ultimos = jugada_actual[1:5]

    # Construir título con los 5 números
    titulo = f"Jugada actual : {ganador}," + ",".join(map(str, ultimos))

    # Números seleccionados → segmento dorado
    if seleccionados:
        for numero in seleccionados:
            if numero in orden_ruleta:
                index = orden_ruleta.index(numero)
                angle_start = -2 * math.pi * index / num_slices + desfase_global
                angle_end = -2 * math.pi * (index + 1) / num_slices + desfase_global

                # Coordenadas del segmento entre radios 1.00 y 0.80
                r_outer, r_inner = 1.05, 1.00
                x0, y0 = r_outer * math.cos(angle_start), r_outer * math.sin(angle_start)
                x1, y1 = r_outer * math.cos(angle_end), r_outer * math.sin(angle_end)
                x2, y2 = r_inner * math.cos(angle_end), r_inner * math.sin(angle_end)
                x3, y3 = r_inner * math.cos(angle_start), r_inner * math.sin(angle_start)

                # Segmento dorado
                fig.add_trace(go.Scatter(
                    x=[x0, x1, x2, x3, x0],
                    y=[y0, y1, y2, y3, y0],
                    fill='toself', mode='lines',
                    line=dict(color="#FFD700", width=0.1),
                    fillcolor="#FFD700",
                    hoverinfo='skip', showlegend=False
                ))




    fig.update_layout(
        xaxis=dict(range=[-1.5, 1.5], visible=False),
        yaxis=dict(range=[-1.5, 1.5], visible=False),
        width=650, height=650,
        plot_bgcolor="green",
        paper_bgcolor="green",
        margin=dict(t=0, b=50, l=0, r=20),
        annotations=[
            dict(
                text=titulo,  # 👈 aquí usas tu variable
                x=0.5, y=-0.02,  # 👈 centrado y debajo del gráfico
                xref="paper", yref="paper",
                showarrow=False,
                font=dict(size=22, color="white")
            )
        ]
    )

    fig.update_yaxes(scaleanchor="x", scaleratio=1)

    return fig