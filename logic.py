# import itertools
#
# # Diccionario número → índice (ruleta europea)
# numero_a_indice = {
#     0: 0, 32: 1, 15: 2, 19: 3, 4: 4, 21: 5, 2: 6, 25: 7, 17: 8,
#     34: 9, 6: 10, 27: 11, 13: 12, 36: 13, 11: 14, 30: 15, 8: 16,
#     23: 17, 10: 18, 5: 19, 24: 20, 16: 21, 33: 22, 1: 23, 20: 24,
#     14: 25, 31: 26, 9: 27, 22: 28, 18: 29, 29: 30, 7: 31, 28: 32,
#     12: 33, 35: 34, 3: 35, 26: 36
# }
# indice_a_numero = {v: k for k, v in numero_a_indice.items()}
#
# # --- Función genérica de progresiones ---
# import itertools
#
# import itertools
#
# def detectar_progresiones(nums, limite=50):
#     progresiones = []
#     pares = []
#
#     # --- Progresiones de 3 ---
#     for comb in itertools.combinations(nums, 3):
#         a, b, c = sorted(comb)
#         if (b - a) == (c - b) and (b - a) <= 6:
#             progresiones.append((a, b, c))
#
#     # --- Pares con diferencia ≤6 ---
#     for comb in itertools.combinations(nums, 2):
#         a, b = sorted(comb)
#         d = b - a
#         if d <= 6:
#             pares.append((a, b, d))  # siempre guardamos 3 valores
#
#     # --- Validación para evitar errores ---
#     diferencias = {}
#     for par in pares:
#         if len(par) == 3:
#             a, b, d = par
#             diferencias.setdefault(d, []).append((a, b))
#         else:
#             print("⚠️ Par inválido detectado:", par)
#
#     # --- Guardar todos los pares, no solo repetidos ---
#     pares_repetidos = {}
#     for d, v in diferencias.items():
#         if len(v) >= 2:   # ahora guarda también pares únicos
#             pares_repetidos[d] = v[:limite]
#
#     return progresiones, pares_repetidos
#
# # --- Procesar jugada ---
# def procesar_jugada(jugada):
#     try:
#         # Números de mesa
#         mesa = [int(jugada.get("pos0")), int(jugada.get("pos1")),
#                 int(jugada.get("pos2")), int(jugada.get("pos3")),
#                 int(jugada.get("pos4"))]
#
#         # Convertir mesa → índices de rueda
#         rueda_indices = [numero_a_indice[n] for n in mesa]
#
#         # Conjunto combinado: mesa + índices
#         conjunto = mesa + rueda_indices
#
#         # Log en consola
#         print(f"\n=== JUGADA {jugada['jugada_id']} ===")
#         print(f"Mesa: {mesa}, Índices: {rueda_indices}")
#         print(f"Conjunto analizado (mesa + índices): {conjunto}")
#
#         # Detectar progresiones y pares
#         progresiones, pares_repetidos = detectar_progresiones(conjunto)
#
#         # Progresiones en forma natural
#         progresiones_txt = ["-".join(map(str, prog)) for prog in progresiones]
#         progresiones_final = " | ".join(sorted(set(progresiones_txt))) if progresiones_txt else "N/A"
#
#         # Pares en forma natural
#         pares_dif1 = ["-".join(map(str, p)) for p in pares_repetidos.get(1, [])]
#         pares_dif2 = ["-".join(map(str, p)) for p in pares_repetidos.get(2, [])]
#         pares_dif3 = ["-".join(map(str, p)) for p in pares_repetidos.get(3, [])]
#         pares_dif4 = ["-".join(map(str, p)) for p in pares_repetidos.get(4, [])]
#
#         # Valores listos para observaciones_test
#         valores = (
#             jugada["jugada_id"],
#             ",".join(map(str, mesa)),
#             " | ".join(pares_dif1) if pares_dif1 else "",
#             " | ".join(pares_dif2) if pares_dif2 else "",
#             " | ".join(pares_dif3) if pares_dif3 else "",
#             " | ".join(pares_dif4) if pares_dif4 else "",
#             progresiones_final,
#             None
#         )
#
#     except Exception as e:
#         # Si algo falla, no se rompe la carga
#         print(f"⚠️ Error procesando jugada {jugada['jugada_id']}: {e}")
#         valores = (
#             jugada["jugada_id"],
#             ",".join([str(jugada.get("pos0")), str(jugada.get("pos1")),
#                       str(jugada.get("pos2")), str(jugada.get("pos3")),
#                       str(jugada.get("pos4"))]),
#             "", "", "", "", "N/A", None
#         )
#
#     return valores

import itertools

# Diccionario número → índice (ruleta europea)
numero_a_indice = {
    0: 0, 32: 1, 15: 2, 19: 3, 4: 4, 21: 5, 2: 6, 25: 7, 17: 8,
    34: 9, 6: 10, 27: 11, 13: 12, 36: 13, 11: 14, 30: 15, 8: 16,
    23: 17, 10: 18, 5: 19, 24: 20, 16: 21, 33: 22, 1: 23, 20: 24,
    14: 25, 31: 26, 9: 27, 22: 28, 18: 29, 29: 30, 7: 31, 28: 32,
    12: 33, 35: 34, 3: 35, 26: 36
}
indice_a_numero = {v: k for k, v in numero_a_indice.items()}

# --- Función genérica de progresiones ---
def detectar_progresiones(nums, limite=50):
    progresiones = []
    pares = []

    # --- Progresiones aritméticas de 3 ---
    for comb in itertools.combinations(nums, 3):
        a, b, c = sorted(comb)
        if (b - a) == (c - b) and (b - a) <= 6:
            progresiones.append((a, b, c))

    # --- Pares con diferencia ≤6 ---
    for comb in itertools.combinations(nums, 2):
        a, b = sorted(comb)
        d = b - a
        if d <= 6:
            pares.append((a, b, d))

    # --- Validación y agrupación ---
    diferencias = {}
    for par in pares:
        if len(par) == 3:
            a, b, d = par
            diferencias.setdefault(d, []).append((a, b))

    pares_repetidos = {}
    for d, v in diferencias.items():
        if len(v) >= 2:
            pares_repetidos[d] = v[:limite]

    # --- Progresión geométrica ---
    geom = ""
    razones = []
    for i in range(1, len(nums)):
        if nums[i-1] != 0:
            razones.append(nums[i] / nums[i-1])
    if razones and all(r == razones[0] for r in razones):
        geom = f"Geométrica con razón {razones[0]}"

    # --- Progresión modular ---
    modulo = 37
    difs_mod = [(nums[i] - nums[i-1]) % modulo for i in range(1, len(nums))]
    mod = ""
    if difs_mod and all(d == difs_mod[0] for d in difs_mod):
        mod = f"Modular con diferencia {difs_mod[0]} (mod {modulo})"

    return progresiones, pares_repetidos, geom, mod

# --- Procesar jugada ---
def procesar_jugada(jugada):
    try:
        # Números de mesa
        mesa = [int(jugada.get("pos0")), int(jugada.get("pos1")),
                int(jugada.get("pos2")), int(jugada.get("pos3")),
                int(jugada.get("pos4"))]

        # Convertir mesa → índices de rueda
        rueda_indices = [numero_a_indice[n] for n in mesa]

        # Conjunto combinado: mesa + índices
        conjunto = mesa + rueda_indices

        # Detectar progresiones
        progresiones, pares_repetidos, geom, mod = detectar_progresiones(conjunto)

        # Progresiones en forma natural
        progresiones_txt = ["-".join(map(str, prog)) for prog in progresiones]
        progresiones_final = " | ".join(sorted(set(progresiones_txt))) if progresiones_txt else ""

        # Pares en forma natural
        pares_dif1 = ["-".join(map(str, p)) for p in pares_repetidos.get(1, [])]
        pares_dif2 = ["-".join(map(str, p)) for p in pares_repetidos.get(2, [])]
        pares_dif3 = ["-".join(map(str, p)) for p in pares_repetidos.get(3, [])]
        pares_dif4 = ["-".join(map(str, p)) for p in pares_repetidos.get(4, [])]

        # Valores listos para observaciones_test
        valores = (
            jugada["jugada_id"],
            ",".join(map(str, mesa)),
            " | ".join(pares_dif1) if pares_dif1 else "",
            " | ".join(pares_dif2) if pares_dif2 else "",
            " | ".join(pares_dif3) if pares_dif3 else "",
            " | ".join(pares_dif4) if pares_dif4 else "",
            progresiones_final,   # progresiones
            geom,                 # geom_progresiones
            mod,                  # mod_progresiones
            ""                    # ampliaciones (puedes usarlo para extras si quieres)
        )

    except Exception as e:
        print(f"⚠️ Error procesando jugada {jugada.get('jugada_id','?')}: {e}")
        valores = (
            jugada["jugada_id"],
            ",".join([str(jugada.get("pos0")), str(jugada.get("pos1")),
                      str(jugada.get("pos2")), str(jugada.get("pos3")),
                      str(jugada.get("pos4"))]),
            "", "", "", "",
            "", "", "", ""
        )

    return valores