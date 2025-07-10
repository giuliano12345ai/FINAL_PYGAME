# matriz_frutas.py

import random

def generar_matriz_frutas():
    tam = 4
    frutas = ["🍎", "🍌", "🍓", "🍇"]
    
    # (tam * tam) // 4 = 4 → 4 pares * 4 = 16 frutas en total
    seleccionadas = frutas[:4] * 4  # 4 frutas, 4 veces = 16
    random.shuffle(seleccionadas)

    matriz = []
    for i in range(0, tam * tam, tam):
        matriz.append(seleccionadas[i:i+tam])
    return matriz
