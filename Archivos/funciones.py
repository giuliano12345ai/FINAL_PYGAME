from datos import preguntas_frases_populares
import os
import sys
import time
from colorama import Fore, Style
from funciones_minimas import *

respuestas = ("a", "b", "c", "d")
respuestas_correctas = 0

def abrir_menu():
    while True:
        
        print("1 - Comenzar Juego")
        print("2 - Guia")
        print("3 - Ajustes")
        print("4 - Salir")
        respuesta = input("Elegi una opcion: ")

        match respuesta:
            case "1":
                comenzar_juego()
            case "2":
                abrir_guia()
            case "3":
                abrir_ajustes()
            case "4":
                print("Nos vemoss!! ")
                break
            case _:
                print("Elegi una opcion valida")


def comenzar_juego():
    
    limpiar_pantalla()
    print("--- JUEGO COMENZADO ---")
    
    tematica = elegir_tematica()
    dificultad = elegir_dificultad()
    
    crear_loading()
    
    limpiar_pantalla()

    if tematica == "Frases Populares" and dificultad == "Facil":
        iniciar_juego_facil()


def elegir_tematica():
    print("Tematicas Disponibles : Deportes, Cultura General o Frases Populares")
    
    while True:
        tematica = input("Elegi la tematica: ")
        
        match tematica:
            
            case "Frases Populares":
                print(f"Temática elegida: {tematica}")
                return tematica 
            
            case "Cultura General":
                print(f"Temática elegida: {tematica}")
                return tematica 
            
            case "Deportes":
                print(f"Temática elegida: {tematica}")
                return tematica 
            
            case _:
                print("Elegi una opcion valida! ")
            
                
      
        
def elegir_dificultad():
    print("Dificultades disponibles: Facil / Pro / Experto")
    
    while True:
        dificultad = input("Elegí la dificultad: ")
        match dificultad:
            case "Facil":
                print("Modo Fácil: Multiple choice con pistas")
                return dificultad
            case "Pro":
                print("Modo Pro: Multiple choice sin pistas")
                return dificultad
            case "Experto":
                print("Modo Experto: Completá la palabra")
                return dificultad
            case _:
                print(Fore.RED + "Elegi una dificultad valida ! " + Style.RESET_ALL)


def abrir_guia():
    limpiar_pantalla()
    
    print("--- GUIA ---")
    print(" ACA HAY QUE PONER UN TEXTO CON LA GUIA ")
    input("\n ENTER para volver al menu...")
    
    limpiar_pantalla()


def abrir_ajustes():
    limpiar_pantalla()
    
    print("--- AJUSTES ---")
    print(" EN DESARROLLO ")
    input("\n ENTER para volver al menu...")
    
    limpiar_pantalla()


def iniciar_juego_facil():
    
    respuestas_correctas = 0  

    for i in preguntas_frases_populares:
        
        limpiar_pantalla()
        respuesta_correcta = ""

        print("Pregunta:")
        print(Fore.BLUE + i["enunciado"] + Style.RESET_ALL)
        print()

        for j in range(4):
            print(f"({respuestas[j]}) {i['opciones'][j]}")
            
            if i["opciones"][j] == i["respuesta_correcta"]:
                respuesta_correcta = respuestas[j]

        respuesta = validar_respuesta()
        
        if respuesta == respuesta_correcta:
            print(Fore.GREEN + "Correcto !!" + Style.RESET_ALL) 
        else:
            print(Fore.RED + f"Incorrecto !! La correcta era: ({respuesta_correcta}) {i['respuesta_correcta']}" + Style.RESET_ALL)
        
        print(Fore.LIGHTMAGENTA_EX + "\nLOADING" + Style.RESET_ALL)  
        time.sleep(1.5)
            
    limpiar_pantalla()
    print(Fore.YELLOW + f"Juego TERMINADO! Acertaste {respuestas_correctas} de {len(preguntas_frases_populares)} preguntas." + Style.RESET_ALL)
    input("\nENTER para volver al menu...")
    limpiar_pantalla()




