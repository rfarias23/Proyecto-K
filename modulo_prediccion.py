from collections import Counter
import mysql.connector
import json


# ✅ RUEDA
RUEDA = [
    0,
    32, 15, 19, 4, 21, 2, 25, 17, 34, 6,
    27, 13, 36, 11, 30, 8, 23, 10, 5, 24,
    16, 33, 1, 20, 14, 31, 9, 22, 18, 29,
    7, 28, 12, 35, 3, 26
]

# ✅ INDICE
INDICE = {num: i for i, num in enumerate(RUEDA)}

# ✅ REFLEJOS
def reflejos(n):
    if n == 0:
        return set()

    idx = INDICE[n]
    resultados = set()

    if 1 <= idx <= 18:
        r19 = 19 - idx
        if 1 <= r19 <= 36:
            resultados.add(RUEDA[r19])

    if 19 <= idx <= 36:
        r55 = 55 - idx
        if 1 <= r55 <= 36:
            resultados.add(RUEDA[r55])

    r37 = 37 - idx
    if 1 <= r37 <= 36:
        resultados.add(RUEDA[r37])

    resultados.discard(0)
    return resultados

# ✅ GRUPOS ENERGÉTICOS (TU VERSIÓN REAL)
GRUPOS = {
    5:  [26, 32, 5, 10],
    3:  [3, 15, 24, 23],
    8:  [35, 19, 16, 8],
    4:  [12, 4, 33, 30],
    1:  [28, 21, 1, 11],
    2:  [7, 2, 20, 36],
    13: [29, 25, 14, 13],
    17: [18, 17, 31, 27],
    6:  [22, 34, 9, 6]
}

# ✅ GRUPO ENERGÉTICO DE UN NÚMERO
def grupo_energetico(n):
    if n == 0:
        return None
    for g, nums in GRUPOS.items():
        if n in nums:
            return g
    return None

# ✅ GRUPOS ACTIVADOS (2 números del mismo grupo)
def grupos_activados(jugada):
    conteo = {}
    for n in jugada:
        if n == 0:
            continue
        g = grupo_energetico(n)
        conteo[g] = conteo.get(g, 0) + 1

    return [g for g, c in conteo.items() if c >= 2]

# ✅ EXPANSIÓN DE GRUPOS (mostrar los 4)
def expandir_grupos(activados):
    resultado = set()
    for g in activados:
        resultado |= set(GRUPOS[g])
    return resultado

# ✅ PREDICCIÓN ENERGÉTICA COMPLETA
def prediccion_visual(jugada):
    ultimo = jugada[0]  # número reciente

    r = reflejos(ultimo)
    activados = grupos_activados(jugada)
    g = expandir_grupos(activados)

    return sorted(r | g)
class ModuloPrediccion:

    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin",
            database="mayor"
        )

    # ✅ GRUPOS ACTIVADOS (2 números del mismo grupo)
    def grupos_activados(self, jugada):
        conteo = {}
        for n in jugada:
            if n == 0:
                continue
            g = grupo_energetico(n)
            conteo[g] = conteo.get(g, 0) + 1

        return [g for g, c in conteo.items() if c >= 2]

    # ✅ EXPANSIÓN DE GRUPOS (mostrar los 4)
    def expandir_grupos(self, activados):
        resultado = set()
        for g in activados:
            resultado |= set(GRUPOS[g])
        return resultado

    # ✅ PREDICCIÓN ENERGÉTICA (reflejos + grupos activados)
    def prediccion_visual(self, jugada):
        # El número más reciente SIEMPRE es jugada[0]
        ultimo = jugada[0]

        # A) reflejos del número reciente
        r = reflejos(ultimo)

        # B) grupos activados (2 números del mismo grupo)
        activados = self.grupos_activados(jugada)

        # C) expandir grupos activados (mostrar los 4)
        g = self.expandir_grupos(activados)

        # D) unión final
        return sorted(r | g)

    # ✅ PREDICCIÓN SQL (tu módulo original)

    def predecir(self, jugada):

        """
        jugada = [pos0, pos1, pos2, pos3]
        pos4 es el valor constante que buscamos en la base
        """

        # ✅ 1. Predicción energética
        prediccion_energetica = self.prediccion_visual(jugada)

        # ✅ 2. Predicción estadística SQL
        pos0, pos1, pos2, pos3 = jugada

        # ✅ Conexión fresca (SSL desactivado)
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin",
            database="mayor",
            ssl_disabled=True
        )
        cursor = conn.cursor()

        query = """
            SELECT pos0
            FROM historial
            WHERE pos4 = %s
              AND pos1 IN (%s, %s, %s)
              AND pos2 IN (%s, %s, %s)
              AND pos3 IN (%s, %s, %s)
        """

        params = (
            pos3,
            pos0, pos1, pos2,
            pos0, pos1, pos2,
            pos0, pos1, pos2
        )

        cursor.execute(query, params)
        resultados = cursor.fetchall()

        # ✅ Obtener TODAS las predicciones (sin límite)
        frecuencias = Counter([fila[0] for fila in resultados])
        predicciones_completas = frecuencias.most_common()

        # ✅ Cerrar conexión
        cursor.close()
        conn.close()

        return {
            "total_equivalentes": len(resultados),
            "predicciones": predicciones_completas,
            "prediccion_energetica": prediccion_energetica
        }




    # ✅ GUARDAR PREDICCIÓN (sin cambios)

    def guardar_prediccion(self, jugada, resultado):

        # ✅ Conexión fresca (SSL desactivado)
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin",
            database="mayor",
            ssl_disabled=True
        )
        cursor = conn.cursor()

        total_equivalentes = resultado["total_equivalentes"]
        predicciones = resultado["predicciones"]

        # ✅ Evitar NULL en columnas obligatorias
        if len(predicciones) > 0:
            numero_mas_probable = predicciones[0][0]
            frecuencia_maxima = predicciones[0][1]
        else:
            numero_mas_probable = -1   # valor seguro
            frecuencia_maxima = 0

        query = """
            INSERT INTO predicciones (
                fecha,
                jugada_usuario,
                total_equivalentes,
                predicciones,
                top9,
                numero_mas_probable,
                frecuencia_maxima
            )
            VALUES (NOW(), %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(query, (
            json.dumps(jugada),
            total_equivalentes,
            json.dumps(predicciones),
            json.dumps(predicciones[:9]),  # por compatibilidad
            numero_mas_probable,
            frecuencia_maxima
        ))

        conn.commit()

        cursor.close()
        conn.close()
