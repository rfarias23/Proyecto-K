# ruleta_virtual_V0/estado_ruleta.py

historial_giros = []

def registrar_giro(numero):
    historial_giros.append(numero)
    if len(historial_giros) > 5:
        historial_giros.pop(0)

def obtener_ultimos_5():
    return historial_giros.copy()

