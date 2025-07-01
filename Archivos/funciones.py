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

    iniciar_juego(dificultad, tematica, puntaje_acumulado)
 
                 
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

#-  INICIAR JUEGO  -################################################################################################

def iniciar_juego(dificultad, tematica, puntaje_acumulado):
    
    respuestas_correctas = 0
    tematica_nueva = matchear_tematica(tematica)

    for pregunta in tematica_nueva:
            limpiar_pantalla()
            respuesta_correcta = ""
            
            # printea el enunciado.
            printear_enunciado(pregunta)
            
            # printea respuestas.
            printear_respuestas(dificultad,pregunta)
            
            # preguntar la dificultad
            bandera = preguntar_por_respuesta_experto(dificultad,pregunta) # si es experto.
            preguntar_por_respuesta_pro_facil(respuesta_correcta,dificultad,pregunta,bandera)

            loading_quieto()

    terminar_juego(puntaje_acumulado, respuestas_correctas)

 