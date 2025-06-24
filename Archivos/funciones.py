# aca vamos a programar las funciones basicas.
from datos import *
from funciones_minimas import *
import sys
import os
from colorama import *
import time

def limpiar_pantalla():
      os.system('cls')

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

respuestas = ("a","b","c","d")
respuestas_correctas = 0

def crear_loading():
    
    load = "LOADING"

    for j in range(3):
        for i in range(3):
            
        
            load += (".")
            print(load)
            time.sleep(0.08)
            limpiar_pantalla()

        for i in range(3):
        
            
            load = load[:-1]
            print(load)
            time.sleep(0.2)
            limpiar_pantalla()
            
    Style.RESET_ALL


def comenzar_juego():
    
    print("JUEGO COMNEZADO !!! ")
    print("Elegi la tematica... ")
    
    elegir_tematica()
    elegir_dificultad()

    
    crear_loading()
    
    limpiar_pantalla()
    
    
def extraer_frases_populares():
    
    for i in range(len(preguntas_frases_populares)):
        print(preguntas_frases_populares[i]["enunciado"])
        for j in range(4):
            
            if preguntas_frases_populares[i]["opciones"][j] == preguntas_frases_populares[i]["respuesta_correcta"]:
                respuesta_correcta = respuestas[j]
        
                
            print(f"({respuestas[j]}) {preguntas_frases_populares[i]["opciones"][j]}")
    return respuesta_correcta
        
    
def elegir_tematica():
    
    print("Deportes, Cultura General o Frases Populares")
    
    tematica = input("Elegi: ")
    
    match tematica:
        case "Deportes":
            print("en procesoo...")
            
        case "Cultura General":
            print("en proceso... ")
        
        case "Frases Populares":
            print(f"Tematica elegida: {tematica}")    
            
        case _:
            print("Elegi una opcion valida")   
            
    return tematica    
    
    
def elegir_dificultad():
    
    dificultad = input("elegi la dificultad (Facil / Pro / Experto): ")
    
    match dificultad:
        
        case "Facil":
            print(f"dificultad elegida: {dificultad}")
            print("")
            print("Multiple choise, 4 opciones.. +1 pista por ronda")
            print()
            iniciar_juego_facil()
                     
        case "Pro":
            print(f"dificultad elegida: {dificultad}")
            print("")
            print("Multiple choise, 4 opciones.. Sin pistas")
        
        case "Experto":
            print(f"dificultad elegida: {dificultad}")
            print("")
            print("Completa la palabra")    
            
    return dificultad
    
    
def abrir_guia():
    print("Guia Abierta")
        
def abrir_ajustes():
    print("Ajustes Abiertos")
        

def iniciar_juego_facil():

    limpiar_pantalla()
    extraer_frases_populares()
    
    respuesta_correcta = extraer_frases_populares()
    
    while True:
        respuesta = input("respuesta: ")
    
        print()
        
        if respuesta == respuesta_correcta:
            
            print(Fore.BLUE , f"respuesta correcta: {respuesta_correcta}" , Style.RESET_ALL)
            respuestas_correctas += 1
            
            time.sleep(2)
            limpiar_pantalla()
            
            break
    
        elif respuesta not in respuestas:
            print(Fore.RED , "elige una opcion valida!! " , Style.RESET_ALL)
        
    
        
        else:
            print(Fore.GREEN , "pasamos a la siguiente..." , Style.RESET_ALL)
            time.sleep(2)
            limpiar_pantalla()
            break    
    

print(f"le atinaste: {respuestas_correctas} veces !! ")
    




    
                    
        