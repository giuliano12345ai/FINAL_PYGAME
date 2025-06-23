# aca vamos a programar las funciones basicas.
from datos import *

import sys


def comenzar_juego():
    print("JUEGO COMNEZADO !!! ")
    print("Elegi la tematica... ")
        
    elegir_tematica()
    elegir_dificultad()
    extraer_frases_populares()

def abrir_menu():
    
    while True:
        
        print("1 - Comenzar Juego")
        print("2 - Guia")
        print("3 - Ajustes")
        print("4 - Salir")
        
        respuesta = input("Elegi una opcion ... : ")
        
        
        match respuesta:
            case "1":
                comenzar_juego()
                print("")
            case "2":
                abrir_guia()
                print("")
            case "3":
                abrir_ajustes()
                print("")
            case "4":
                break
                        
            case _:
                print("elegi una opcion valida ... : ")    


def extraer_frases_populares():
    
    for i in range(len(preguntas_frases_populares)):
        print(i)

     
    
    
def elegir_tematica():
    tematica_valida = False

    while tematica_valida == False:
        print("Deportes, Cultura General o Frases Populares")
        tematica = input("Elegí una temática: ")

        if tematica == "Deportes":
            print("Temática elegida: Deportes")
            tematica_valida = True

        elif tematica == "Cultura General":
            print("Temática elegida: Cultura General")
            tematica_valida = True

        elif tematica == "Frases Populares":
            print("Temática elegida: Frases Populares")
            tematica_valida = True

        else:
            print("⚠ Opción no válida. Intentá de nuevo.")
            print("")

    return tematica

    
    
    
    
def elegir_dificultad():
    dificultad_valida = False
    while dificultad_valida == False:
        dificultad = input("elegi la dificultad (Facil / Pro / Experto): ")
    
        if dificultad == "Facil":
            print("Tematica elegida: Facil")
            dificultad_valida = True

        elif dificultad == "Pro":
            print("Tematica elegida:" "Pro")
            dificultad_valida = True

        
        elif dificultad == "Experto":
            print("Tematica elegida:" "Experto")
            dificultad_valida = True
        
        else:
            print("⚠ Opción no válida. Intentá de nuevo.")
            print("")
    return dificultad
    
    
def abrir_guia():
    print("Guia Abierta")
        
def abrir_ajustes():
    print("Ajustes Abiertos")
        
