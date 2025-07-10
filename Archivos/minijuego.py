# juego_memoria.py

from datos_minijuego import generar_matriz_frutas
import os
import time

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def crear_visibles(tam=4):
    return [[False for _ in range(tam)] for _ in range(tam)]

def mostrar_tablero(tablero, visibles, ocultar=True):
    print("   " + "  ".join(str(i) for i in range(4)))
    for i in range(4):
        fila = []
        for j in range(4):
            if visibles[i][j] == True or ocultar == False:
                fila.append(tablero[i][j])
            else:
                fila.append("⬜")
        print(f"{i}  " + " ".join(fila))
    time.sleep(2)

def tablero_completo(visibles):
    for fila in visibles:
        for celda in fila:
            if celda == False:
                return False
    return True

def pedir_coordenada(mensaje, visibles):
    while True:
        entrada = input(mensaje).strip().split()
        if len(entrada) != 2:
            print("Formato inválido. Usá: fila columna (ej: 1 2)")
            continue
        try:
            fila, col = int(entrada[0]), int(entrada[1])
            if fila < 0 or fila >= 4 or col < 0 or col >= 4:
                print("Coordenadas fuera de rango.")
                continue
            if visibles[fila][col] == True:
                print("Ya está descubierta.")
                continue
            return fila, col
        except ValueError:
            print("Debés ingresar números.")

def procesar_turno(tablero, visibles, fila1, col1, fila2, col2):
    if tablero[fila1][col1] == tablero[fila2][col2]:
        print("¡Correcto! ✅")
        return True
    else:
        print("Incorrecto ❌")
        visibles[fila1][col1] = False
        visibles[fila2][col2] = False
        return False

def juego_memoria():
    intentos = 5
    puntos = 0

    tablero = generar_matriz_frutas()
    visibles = crear_visibles()

    input("Presioná ENTER para comenzar...")
    limpiar()

    while intentos > 0:
        mostrar_tablero(tablero, visibles)
        print(f"\nIntentos: {intentos} | Puntos: {puntos}")

        fila1, col1 = pedir_coordenada("Primera coordenada (fila col): ", visibles)
        visibles[fila1][col1] = True
        limpiar()
        mostrar_tablero(tablero, visibles)

        fila2, col2 = pedir_coordenada("Segunda coordenada (fila col): ", visibles)
        visibles[fila2][col2] = True
        limpiar()
        mostrar_tablero(tablero, visibles)
        time.sleep(1)

        if procesar_turno(tablero, visibles, fila1, col1, fila2, col2):
            puntos += 1
        else:
            intentos -= 1

        if tablero_completo(visibles):
            print("¡Ganaste! 🎉")
            mostrar_tablero(tablero, visibles, ocultar=False)
            print(f"Puntos totales: {puntos}")
            return

        time.sleep(1)
        limpiar()

    print("Te quedaste sin intentos.")
    print("Este era el tablero:")
    mostrar_tablero(tablero, visibles, ocultar=False)
    print(f"Puntos totales: {puntos}")

def abrir_mini_juego():
    juego_memoria()
