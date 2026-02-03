# Generar la ruleta ritual
orden_ruleta = [
    32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23,
    10, 5, 24, 16, 33, 1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26,0
]

number_colors = {
    0: "green", 1: "red", 2: "black", 3: "red", 4: "black", 5: "red", 6: "black",
    7: "red", 8: "black", 9: "red", 10: "black", 11: "black", 12: "red", 13: "black",
    14: "red", 15: "black", 16: "red", 17: "black", 18: "red", 19: "red", 20: "black",
    21: "red", 22: "black", 23: "red", 24: "black", 25: "red", 26: "black", 27: "red",
    28: "black", 29: "black", 30: "red", 31: "black", 32: "red", 33: "black", 34: "red",
    35: "black", 36: "red"
}
caidas = [10, 27, 3, 0]  # puedes cambiar estos números
r_bola = 1.10  # más allá del borde externo, en la zona extendida

def obtener_color(numero):
    if numero == 0:
        return "green"
    elif numero in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
        return "red"
    else:
        return "black"

# Crear una matriz 3x8 (3 filas y 12 columnas) inicializada con ceros
matrix = [[0 for _ in range(12)] for _ in range(3)]


# Ahora puedes asignar valores a elementos individuales de la matriz
matrix[0][0] = 3
matrix[0][1] = 6
matrix[0][2] = 9
matrix[0][3] = 12
matrix[1][0] = 2
matrix[1][1] = 5
matrix[1][2] = 8
matrix[1][3] = 11
matrix[2][0] = 1
matrix[2][1] = 4
matrix[2][2] = 7
matrix[2][3] = 10

matrix[0][4] = 15
matrix[0][5] = 18
matrix[0][6] = 21
matrix[0][7] = 24
matrix[1][4] = 14
matrix[1][5] = 17
matrix[1][6] = 20
matrix[1][7] = 23
matrix[2][4] = 13
matrix[2][5] = 16
matrix[2][6] = 19
matrix[2][7] = 22

matrix[0][8] = 27
matrix[0][9] = 30
matrix[0][10] = 33
matrix[0][11] = 36
matrix[1][8] = 26
matrix[1][9] = 29
matrix[1][10] = 32
matrix[1][11] = 35
matrix[2][8] = 25
matrix[2][9] = 28
matrix[2][10] = 31
matrix[2][11] = 34

from dash import html

def generar_matriz_botones():
    return [
        html.Button(
            str(n),
            id={"type": "boton-numero", "index": n},
            n_clicks=0,
            style={"width": "40px", "height": "40px", "margin": "2px"}
        )
        for n in range(37)
    ]