from datos import preguntas_frases_populares
import os
import sys
import time
from colorama import Fore, Style
from funciones_minimas import *

respuestas = ("a", "b", "c", "d")
respuestas_correctas = 0

puntaje_acumulado = 0.00                  

def abrir_menu():
    while True:
        
        print(Fore.RED + "-- DESAFIO MENTAL --" + Style.RESET_ALL)
        print("1 - Comenzar Juego")
        print("2 - Guia")
        print("3 - Ajustes")
        print("4 - Salir")
        respuesta = input(Fore.LIGHTGREEN_EX + "Elegi una opcion: " + Style.RESET_ALL)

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
    print(Fore.RED + "--- JUEGO COMENZADO ---" + Style.RESET_ALL)
    puntaje_acumulado = 0.00
    tematica = elegir_tematica()
    dificultad = elegir_dificultad()
    
    crear_loading()
    limpiar_pantalla()

    if dificultad == "Facil":
        iniciar_juego_facil(tematica,puntaje_acumulado)
    elif dificultad == "Pro":
        iniciar_juego_pro(tematica,puntaje_acumulado)
    elif dificultad == "Experto":
        iniciar_juego_experto(tematica,puntaje_acumulado)          


def elegir_tematica():
    print(Fore.BLUE + "Tematicas Disponibles : Deportes, Cultura General o Frases Populares" + Style.RESET_ALL)
    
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
    print(Fore.GREEN + "Dificultades disponibles: Facil / Pro / Experto" + Style.RESET_ALL)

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

def matchear_tematica(tematica):
    
    match tematica:
        case "Frases Populares":
            tematica = preguntas_frases_populares
        case "Deportes":
            tematica = preguntas_frases_deportivas
        case "Cultura General":
            tematica = preguntas_cultura_general    
            
    return tematica        


def iniciar_juego_facil(tematica,puntaje_acumulado):
    
    respuestas_correctas = 0 
    tematica_nueva = matchear_tematica(tematica)

    for i in tematica_nueva:
        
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
            respuestas_correctas += 1  
            
            puntaje = i["puntos"] * 0.75
            puntaje_acumulado += puntaje
        
        else:
            print(Fore.RED + f"Incorrecto !! La correcta era: ({respuesta_correcta}) {i['respuesta_correcta']}" + Style.RESET_ALL)
        
        print(Fore.LIGHTMAGENTA_EX + "\nLOADING" + Style.RESET_ALL)  
        time.sleep(1.5)
            
    limpiar_pantalla()
    print(f"tu puntaje fue de: {puntaje_acumulado}")
    print(Fore.YELLOW + f"Juego TERMINADO! Acertaste {respuestas_correctas} de {len(preguntas_frases_populares)} preguntas." + Style.RESET_ALL)

    input("\nENTER para volver al menu...")
    limpiar_pantalla()


def iniciar_juego_pro(tematica,puntaje_acumulado):
    
    respuestas_correctas = 0 
    tematica_nueva = matchear_tematica(tematica)
    
    
    for i in tematica_nueva:
        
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
            print(Fore.GREEN + "Siguiente !!" + Style.RESET_ALL)
            respuestas_correctas += 1  
                  
            puntaje = i["puntos"] * 1.96
            puntaje_acumulado += puntaje
        
        else:
            print(Fore.GREEN + "Siguiente !!" + Style.RESET_ALL)
        
        print(Fore.LIGHTMAGENTA_EX + "\nLOADING" + Style.RESET_ALL)  
        time.sleep(1.5)
            
    limpiar_pantalla()
    print(f"tu puntaje fue de: {puntaje_acumulado}")
    print(Fore.YELLOW + f"Juego TERMINADO! Acertaste {respuestas_correctas} de {len(preguntas_frases_populares)} preguntas." + Style.RESET_ALL)

    input("\nENTER para volver al menu...")
    limpiar_pantalla()


def iniciar_juego_experto(tematica,puntaje_acumulado):
    
    respuestas_correctas = 0
    tematica_nueva = matchear_tematica(tematica)  

    for i in tematica_nueva:
        
        limpiar_pantalla()
        respuesta_correcta = ""

        print("Pregunta:")
        print(Fore.BLUE + i["enunciado"] + Style.RESET_ALL)
        print()

        for j in range(4):
            print(f"({respuestas[j]}) {i['opciones'][j]}")
            
            if i["opciones"][j] == i["respuesta_correcta"]:
                respuesta_correcta = respuestas[j]
        
                

        respuesta = validar_respuesta_experto(i)
        
        if respuesta == i["respuesta_correcta"]:
            print(Fore.GREEN + "Siguiente !!" + Style.RESET_ALL)
            respuestas_correctas += 1  
                  
            puntaje = i["puntos"] * 1.96
            puntaje_acumulado += puntaje
        
        else:
            print(Fore.GREEN + "Siguiente !!" + Style.RESET_ALL)
        
        print(Fore.LIGHTMAGENTA_EX + "\nLOADING" + Style.RESET_ALL)  
        time.sleep(1.5)
            
    limpiar_pantalla()
    print(f"tu puntaje fue de: {puntaje_acumulado}")
    print(Fore.YELLOW + f"Juego TERMINADO! Acertaste {respuestas_correctas} de {len(preguntas_frases_populares)} preguntas." + Style.RESET_ALL)

    input("\nENTER para volver al menu...")
    limpiar_pantalla()


