from datos import preguntas_frases_populares, preguntas_frases_deportivas, preguntas_cultura_general
import os
import sys
import time
from colorama import Fore, Style
from funciones_minimas import *
from boss import empezar_boss

tiempo = 120

def abrir_menu(nombre):
    
    while True:
        
        print(Fore.RED + "-- DESAFIO MENTAL --" + Style.RESET_ALL)
        print("1 - Comenzar Juego")
        print("2 - Guia")
        print("3 - Estadisticas")
        print("4 - Salir")
        respuesta = input(Fore.LIGHTGREEN_EX + "Elegi una opcion: " + Style.RESET_ALL)

        match respuesta:
            case "1":
                comenzar_juego(nombre)
            case "2":
                abrir_guia()
            case "3":
                abrir_ajustes(nombre)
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

def abrir_ajustes(nombre):
    limpiar_pantalla()
    
    with open(ruta_archivo, "r") as archivo:
        datos = json.load(archivo)
        
    print(Fore.YELLOW +  "--- AJUSTES ---" + Style.RESET_ALL)
    
    for intervalo in datos:
        user = datos[intervalo]
        nombre_us = user["nombre"]
        if nombre == nombre_us:
            print(Fore.RED + f"stats de {nombre} maestria: {user["rango"]}\n" + Style.RESET_ALL)
            print(f"ultimo puntaje: {user["ultimo_puntaje"]}") 
            print(f"respuestas correctas: {user["total_respuestas_correctas"]}")
            print(f"puntaje: {user["total_puntaje_acumulado"]}")
            print(f"veces jugadas: {user["total_de_veces_jugadas"]}")
            print(f"aciertos en total: {user["total_aciertos"]}")
            print(f"errores en total: {user["total_errores"]}")
            print(f"maxima puntuacion: {user["puntaje_max"]}") 
            print(f"porcentaje de winrate: {user["porcentaje_winrate"]}%") 

    input(Fore.YELLOW + "\n ENTER para volver al menu..." + Style.RESET_ALL)
    
    limpiar_pantalla()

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

def iniciar_juego(dificultad, tematica, puntaje_acumulado_inicial, nombre, enunciados_boss):
    
    puntaje_total_juego = puntaje_acumulado_inicial
    respuestas_correctas_juego = 0
    tematica_nueva = matchear_tematica(tematica)
    
    cantidad_respuestas_seguidas = 0
    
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
        
        if dificultad == "Experto":
           ejecutar_boss = 4
        else: 
           ejecutar_boss = 3
           
        if puntaje_ganado_pregunta > 0:
            respuestas_correctas_juego += 1
            cantidad_respuestas_seguidas += 1
        
        if cantidad_respuestas_seguidas == ejecutar_boss:
            cantidad_respuestas_seguidas = 0
            empezar_boss(nombre, dificultad)
        
        puntaje_total_juego += puntaje_ganado_pregunta

        loading_quieto()

    final = time.time()    
    tiempo = final - inicio
    
    terminar_juego(puntaje_total_juego, respuestas_correctas_juego, len(tematica_nueva) , nombre, tiempo)