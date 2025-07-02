import os
import time
from datos import *
from colorama import *
import json


respuestas = ["a", "b", "c", "d"]   # Lista de opciones 'a', 'b', 'c', 'd'

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear') # Mejorado para compatibilidad con Windows y Linux/macOS
    print(Back.RED + "ESTAS JUGANDO `DESAFIO MENTAL`" + Style.RESET_ALL)

def validar_respuesta():     
    while True:
        print(Fore.YELLOW + "Elegi una opción válida (a, b, c, d)." + Style.RESET_ALL) 
        respuesta_usuario = input("\nTu respuesta: ").lower() # Convertir a minúsculas
        
        if respuesta_usuario in respuestas: 
            return respuesta_usuario
        else:
            print(Fore.RED + "Opción inválida. Intenta de nuevo." + Style.RESET_ALL)
            
def validar_respuesta_experto(): # Se eliminaron parámetros que no se usaban o que causaban mutaciones globales inconsistentes
    respuesta_usuario = input("\nTu respuesta: ")
    return respuesta_usuario
                        
def crear_loading():
    limpiar_pantalla()
    load_text = "LOADING" # Renombrado para claridad
    for i in range(3):
        agregar_puntos_loading(load_text)
        quitar_puntos_loading(load_text)
            
def agregar_puntos_loading(load_text): # Recibe el texto base
    temp_load = load_text # Usamos una variable temporal para construir los puntos
    for j in range(3):
        temp_load += "."
        print(Fore.LIGHTMAGENTA_EX + temp_load + Style.RESET_ALL)
        time.sleep(0.08)
        limpiar_pantalla()
                
def quitar_puntos_loading(load_text): # Recibe el texto base
    temp_load = load_text + "..." # Aseguramos que tenga los puntos para quitar
    for j in range(3):
        temp_load = temp_load[:-1]
        print(Fore.LIGHTMAGENTA_EX + temp_load + Style.RESET_ALL)
        time.sleep(0.2)
        limpiar_pantalla()          

def calcular_puntaje(dificultad, pregunta):
    # Esta función calcula el puntaje base por pregunta según la dificultad.
    # Es llamada por preguntar_por_respuesta_pro_facil.
    if dificultad == "Facil": 
        puntaje = pregunta["puntos"] * 0.75
    elif dificultad == "Pro":
        puntaje = pregunta["puntos"] * 1.96
    else: 
        puntaje = 0
    
    return puntaje    

def preguntar_por_respuesta_experto(pregunta): 
    
    # Esta función devuelve el puntaje ganado por la pregunta en modo Experto.
    puntaje_ganado = 0
    respuesta_usuario = validar_respuesta_experto()
    
    # Comparamos la respuesta del usuario (ignorando mayúsculas/minúsculas con el lower)
    if respuesta_usuario.lower() == pregunta["respuesta_correcta"].lower():
        puntaje_ganado = pregunta["puntos"] * 5 # Se calcula el puntaje directamente aquí
   

    print(Fore.CYAN + "Siguiente !!" + Style.RESET_ALL)  
    return puntaje_ganado # Devolver el puntaje ganado por esta pregunta
            
def preguntar_por_respuesta_pro_facil(respuesta_correcta_opcion, dificultad, pregunta):
    # Esta funcion devuelve el puntaje ganado por la pregunta en modo Facil/Pro.
    puntaje_ganado = 0
    respuesta_usuario = validar_respuesta() #'a', 'b', 'c', 'd'
    
    if respuesta_usuario == respuesta_correcta_opcion: # Compara la opcion elegida con la correcta
        print(Fore.GREEN + "¡Correcto!" + Style.RESET_ALL)
        puntaje_ganado = calcular_puntaje(dificultad, pregunta) # Calcula el puntaje
    else:
        if dificultad == "Facil":
            print(Fore.RED + f"Incorrecto. La respuesta correcta era: {pregunta['respuesta_correcta']}" + Style.RESET_ALL)
        elif dificultad == "Pro":
            print(Fore.RED + "Incorrecto." + Style.RESET_ALL)
            
    return puntaje_ganado # Devolver el puntaje ganado por esta pregunta
        
def printear_respuestas(dificultad, pregunta):
    # Esta función imprime las opciones y devuelve la letra de la opción 
    # correcta si no es Experto.
    
    respuesta_correcta_opcion = ""
    if dificultad != "Experto":
        for j in range(len(respuestas)):
            
            if 'opciones' in pregunta and j < len(pregunta['opciones']):
                print(f"({respuestas[j]}) {pregunta['opciones'][j]}")
                if pregunta["opciones"][j] == pregunta["respuesta_correcta"]:
                    respuesta_correcta_opcion = respuestas[j]
            else:
                print(Fore.RED + "Error: La pregunta no tiene opciones válidas." + Style.RESET_ALL)
                break # Salir del bucle si no hay opciones
    else:
        print(Fore.LIGHTCYAN_EX + "Recordá: escribí la respuesta exacta, sin opciones múltiples." + Style.RESET_ALL)
    
    return respuesta_correcta_opcion # Devuelve la letra de la opción correcta ('a', 'b', 'c', 'd')

def loading_quieto():
    print(Fore.LIGHTMAGENTA_EX + "\nLOADING..." + Style.RESET_ALL)
    time.sleep(1.5)
 
def printear_enunciado(pregunta):
    print("Pregunta:")
    print(Fore.BLUE + pregunta["enunciado"] + Style.RESET_ALL)
    print() 
 
# La función terminar_juego debe recibir el número total de preguntas para la temática
def terminar_juego(puntaje_acumulado, respuestas_correctas, total_preguntas_tematica, nombre):    
             
    limpiar_pantalla()
    print(f"Tu puntaje fue de: {puntaje_acumulado:.2f}") 
    print(Fore.YELLOW + f"Juego TERMINADO! Acertaste {respuestas_correctas} de {total_preguntas_tematica} preguntas." + Style.RESET_ALL)
    
    calcular_y_guardar_estadisticas(puntaje_acumulado, respuestas_correctas, total_preguntas_tematica, nombre)
    
    input("\nENTER para volver al menu...")
    limpiar_pantalla()
   
   
def calcular_y_guardar_estadisticas(puntaje_acumulado, respuestas_correctas, total_preguntas_tematica, nombre):
    with open(ruta_archivo, "r") as archivo:
        datos = json.load(archivo)
        
        for intervalo in datos:
            user = datos[intervalo]
            nombre_user = user["nombre"]
            if nombre_user == nombre:
                user["ultimo_puntaje"] = puntaje_acumulado
                user["total_respuestas_correctas"] += respuestas_correctas
                user["total_puntaje_acumulado"] += puntaje_acumulado
                user["total_de_veces_jugadas"] += 1
                user["total_aciertos"] += respuestas_correctas
                user["total_errores"] += (total_preguntas_tematica - respuestas_correctas)
                if puntaje_acumulado > user["puntaje_max"]: 
                    user["puntaje_max"] = puntaje_acumulado
                
                total_de_veces_jugadas = user["total_de_veces_jugadas"] 
                total_aciertos = user["total_aciertos"]
                
                preguntas_respondidas_en_total = (total_de_veces_jugadas * total_preguntas_tematica)    
                if preguntas_respondidas_en_total > 0:
                    winrate = (total_aciertos / preguntas_respondidas_en_total) * 100
                else:
                    winrate = 0
                user["porcentaje_winrate"] = round(winrate, 2)  

                with open(ruta_archivo, "w") as archivo:
                    json.dump(datos, archivo, indent=4) 
                      
     
  
                
                
             
                
                