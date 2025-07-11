import random
import time
from funciones_basicas import limpiar_pantalla

def crear_tablero():
    frutas = ["🍎", "🍌", "🍓", "🍇"]
    frutas = frutas * 2
    random.shuffle(frutas)

    tablero = []
    indice = 0
    for fila in range(3):
        nueva_fila = []
        for col in range(3):
            if fila == 1 and col == 1:
                nueva_fila.append("  ")
            else:
                nueva_fila.append(frutas[indice])
                indice += 1
        tablero.append(nueva_fila)
    return tablero

def crear_visibles():
    visibles = []
    for fila in range(3):
        nueva_fila = []
        for col in range(3):
            if fila == 1 and col == 1:
                nueva_fila.append(True)
            else:
                nueva_fila.append(False)
        visibles.append(nueva_fila)
    return visibles

def mostrar_tablero(tablero, visibles):
    print("   0  1  2")
    for i in range(3):
        fila_mostrar = f"{i} "
        for j in range(3):
            if visibles[i][j]:
                fila_mostrar += tablero[i][j] + " "
            else:
                fila_mostrar += "⬜ "
        print(fila_mostrar)
    print()

def pedir_coordenada(texto, visibles):
    
    
    while True:
        entrada = input(texto).strip().lower()
        if entrada == "exit":
            return "exit", "exit"
        partes = entrada.split()
        if len(partes) != 2:
            print("fila columna (ej: 0 1)")
            continue
        try:
            fila = int(partes[0])
            col = int(partes[1])
            if fila < 0 or fila > 2 or col < 0 or col > 2:
                print("Coordenadas fuera de rango.")
                continue
            if fila == 1 and col == 1:
                print("No podes elegir el espacio del medio.")
                continue
            if visibles[fila][col]:
                print("Ya esta descubierta.")
                continue
            return fila, col
        except ValueError:
            print("Ingresa solo numeros o (exit) para salir.")

def tablero_completo(visibles):
    for i in range(3):
        for j in range(3):
            if not visibles[i][j] and not (i == 1 and j == 1):
                return False
    return True

def jugar_memoria():
    tablero = crear_tablero()
    visibles = crear_visibles()
    puntos = 0
    
    limpiar_pantalla()

    while True:
                    
        mostrar_tablero(tablero, visibles)
        print(f"Puntos: {puntos} | Escribi (exit) para salir")

        fila1, col1 = pedir_coordenada("Primera coordenada (fila col): ", visibles)
        if fila1 == "exit":
            print("Saliste del juego.")
            break
        visibles[fila1][col1] = True
        limpiar_pantalla()
        mostrar_tablero(tablero, visibles)

        fila2, col2 = pedir_coordenada("Segunda coordenada (fila col): ", visibles)
        if fila2 == "exit":
            print("Saliste del juego.")
            break
        visibles[fila2][col2] = True
        limpiar_pantalla()
        mostrar_tablero(tablero, visibles)
    
        if tablero[fila1][col1] == tablero[fila2][col2]:
            print("Correcto ✅")
            puntos += 1
        else:
            print("Incorrecto ❌")
            visibles[fila1][col1] = False
            visibles[fila2][col2] = False
        
        time.sleep(1)
        if tablero_completo(visibles):
            print("Ganaste el juego 🎉")
            break

        time.sleep(1)
        limpiar_pantalla()

    print("Tablero final:")
    for i in range(3):
        for j in range(3):
            visibles[i][j] = True
    mostrar_tablero(tablero, visibles)
    print(f"Puntos obtenidos: {puntos}")


