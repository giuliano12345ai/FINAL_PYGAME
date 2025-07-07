from datos import enunciados_boss
import time
from colorama import Fore, Style
from funciones_minimas import *
from boss import empezar_boss
from datos import preguntas_cultura_general,preguntas_frases_deportivas,preguntas_frases_populares
import random
from funciones_basicas import loading_quieto,crear_loading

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

    puntaje_acumulado = 0.00
    tematica = elegir_tematica()
    dificultad = elegir_dificultad()
    time.sleep(1.5)
    
    limpiar_pantalla()
    print(f"tematica elegida {tematica} en {dificultad}")
    crear_loading()
    limpiar_pantalla()

    iniciar_juego(dificultad, tematica, puntaje_acumulado, nombre)
                   
def elegir_tematica():
    print(Fore.BLUE + "Tematicas Disponibles : Deportes, Cultura General o Frases Populares\n" + Style.RESET_ALL)
    while True:
        print(Fore.YELLOW + "(a, b, c)" + Style.RESET_ALL) 
        tematica = input("Elegi la tematica: ")
        match tematica:
            case "a":
                tematica = "Frases Populares"
                return tematica
            case "b":
                tematica = "Cultura General"
                return tematica
            case "c":
                tematica = "Deportes"
                return tematica
            case _:
                print("Elegi una opcion valida! ")
              
def elegir_dificultad():
    print(Fore.GREEN + "Dificultades disponibles: Facil / Pro / Experto\n" + Style.RESET_ALL)

    while True:
        print(Fore.YELLOW + "(a, b, c)" + Style.RESET_ALL) 
        dificultad = input("Elegi la dificultad: ")
        match dificultad:
            case "a":
                print(Fore.CYAN + "Modo Facil: Multiple choice, Sabes el resultado de tu respuesta" + Style.RESET_ALL)
                dificultad = "Facil"
                return dificultad
            case "b":
                print(Fore.CYAN + "Modo Pro: Multiple choice sin pistas" + Style.RESET_ALL)
                dificultad = "Pro"
                return dificultad
            case "c":
                print(Fore.CYAN + "Modo Experto: Escribi la respuesta." + Style.RESET_ALL)
                dificultad = "Experto"
                return dificultad
            case _:
                print(Fore.YELLOW + "Elegi una dificultad valida ! " + Style.RESET_ALL)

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
                tematica_preguntas = preguntas_frases_deportivas
            case "Cultura General":
                tematica_preguntas = preguntas_cultura_general    
                
        return tematica_preguntas   
#-   INICIAR JUEGO   - ################################################################################################

def iniciar_juego(dificultad, tematica, puntaje_acumulado_inicial, nombre):
    
    puntaje_total_juego = puntaje_acumulado_inicial
    respuestas_correctas_juego = 0
    tematica_nueva = matchear_tematica(tematica)
    
    cantidad_respuestas_seguidas = 0
    jefe = ""
    
    inicio = time.time()
    random.shuffle(tematica_nueva)
    for pregunta in tematica_nueva:
        limpiar_pantalla()
        
        printear_enunciado(pregunta)
        
        respuesta_correcta_opcion = printear_respuestas(dificultad, pregunta)
        puntaje_ganado_pregunta = 0 
        
        # CORREGIR "PREGUNTAR POR"
        if dificultad == "Experto":
            puntaje_ganado_pregunta = preguntar_por_respuesta_experto(pregunta, jefe) 
        else: # Facil o Pro
            puntaje_ganado_pregunta = preguntar_por_respuesta_pro_facil(respuesta_correcta_opcion, dificultad, pregunta, jefe)
        
        match jefe:
            case "jefe_gonza":
                puntaje_ganado_pregunta = puntaje_ganado_pregunta * 1.30
            case "dr_insano":
                puntaje_ganado_pregunta = puntaje_ganado_pregunta * 1.30
            case _:
                pass    
    
        ejecutar_boss = 4
        
        if puntaje_ganado_pregunta > 0:
            respuestas_correctas_juego += 1
            cantidad_respuestas_seguidas += 1
        
        if cantidad_respuestas_seguidas == ejecutar_boss - 1:
            print(Fore.LIGHTWHITE_EX + "\n se escucha de fondo.." + Style.RESET_ALL)
            print(Fore.LIGHTRED_EX + "HMM interesante... veo que se te da bien esto😡" + Style.RESET_ALL)
            time.sleep(1)    
        elif cantidad_respuestas_seguidas == ejecutar_boss:
            cantidad_respuestas_seguidas = 0
            print(Fore.LIGHTRED_EX + "\nAHORA ME TOCA A MI 👀‼ " + Style.RESET_ALL)  
            time.sleep(2)
            jefe = empezar_boss(nombre, enunciados_boss)
        
         
        puntaje_total_juego += puntaje_ganado_pregunta
        loading_quieto()   
    
    final = time.time()    
    tiempo = final - inicio
        
    terminar_juego(puntaje_total_juego, respuestas_correctas_juego, 9 , nombre, tiempo)