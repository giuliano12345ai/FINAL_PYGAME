from datos import preguntas_frases_populares, preguntas_frases_deportivas, preguntas_cultura_general
import os
import sys
import time
from colorama import Fore, Style
from funciones_minimas import *

tiempo = 120

def abrir_menu(nombre):
    
    while True:
        
        print(Fore.RED + "-- DESAFIO MENTAL --" + Style.RESET_ALL)
        print("1 - Comenzar Juego")
        print("2 - Guia")
        print("3 - Ajustes")
        print("4 - Salir")
        respuesta = input(Fore.LIGHTGREEN_EX + "Elegi una opcion: " + Style.RESET_ALL)

        match respuesta:
            case "1":
                comenzar_juego(nombre)
            case "2":
                abrir_guia()
            case "3":
                abrir_ajustes()
            case "4":
                break
            case _:
                print("Elegi una opcion valida")
                limpiar_pantalla()
                time.sleep(1)

# PARTE DEL MENU

def comenzar_juego(nombre):
    
    limpiar_pantalla()
    print(Fore.RED + "--- JUEGO COMENZADO ---" + Style.RESET_ALL)
    # Inicializamos el puntaje aquí para cada juego nuevo
    puntaje_acumulado = 0.00
    tematica = elegir_tematica()
    dificultad = elegir_dificultad()
    
    crear_loading()
    limpiar_pantalla()

    # Pasar los acumuladores para que puedan ser actualizados por referencia si fueran mutables
    # o para que se actualicen en el bucle si las funciones devuelven el valor incrementado.
    # En este caso, iniciar_juego acumulará los retornos de las funciones de pregunta.
    iniciar_juego(dificultad, tematica, puntaje_acumulado,nombre)
                   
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
    
    
    input("\n ENTER para volver al menu...")
    
    limpiar_pantalla()

######################

def matchear_tematica(tematica):
    
        match tematica:
            case "Frases Populares":
                tematica_preguntas = preguntas_frases_populares
            case "Deportes":
                tematica_preguntas = preguntas_frases_deportivas # Corregido: se importan como 'preguntas_deportes'
            case "Cultura General":
                tematica_preguntas = preguntas_cultura_general    
                
        return tematica_preguntas        

#-   INICIAR JUEGO   - ################################################################################################

def iniciar_juego(dificultad, tematica, puntaje_acumulado_inicial, nombre):
    
    puntaje_total_juego = puntaje_acumulado_inicial
    respuestas_correctas_juego = 0
    tematica_nueva = matchear_tematica(tematica)
    
    inicio = time.time()
     
    for pregunta in tematica_nueva:
        limpiar_pantalla()
        
        printear_enunciado(pregunta)
        
        respuesta_correcta_opcion = printear_respuestas(dificultad, pregunta)
        puntaje_ganado_pregunta = 0 
        
        if dificultad == "Experto":
            puntaje_ganado_pregunta = preguntar_por_respuesta_experto(pregunta) 
        else: # Facil o Pro
            puntaje_ganado_pregunta = preguntar_por_respuesta_pro_facil(respuesta_correcta_opcion, dificultad, pregunta)
        
        if puntaje_ganado_pregunta > 0:
            respuestas_correctas_juego += 1
        
        puntaje_total_juego += puntaje_ganado_pregunta

        loading_quieto()

    final = time.time()    
    tiempo = final - inicio
    
    terminar_juego(puntaje_total_juego, respuestas_correctas_juego, len(tematica_nueva) , nombre, tiempo)