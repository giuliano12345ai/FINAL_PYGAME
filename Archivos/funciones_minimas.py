import os
import time
from datos import *
from colorama import *
import json
import csv
from funciones_basicas import *

respuestas = ["a", "b", "c", "d"]  

def printear_enunciado(pregunta): # Muestra el Enunciado de cada pregunta.
    print("Pregunta:")
    print(Fore.BLUE + pregunta["enunciado"] + Style.RESET_ALL)
    print() 
    
def printear_respuestas(dificultad, pregunta): # Muestra las respuestas, si dificultad =! experto, a,b,c,d.

    respuesta_correcta_opcion = ""
    if dificultad != "Experto":
        for j in range(len(respuestas)):
            if "opciones" in pregunta and j < len(pregunta["opciones"]):
                print(f"({respuestas[j]}) {pregunta["opciones"][j]}")
                if pregunta["opciones"][j] == pregunta["respuesta_correcta"]:
                    respuesta_correcta_opcion = respuestas[j]
    else:
        print(Fore.LIGHTCYAN_EX + "Recorda: escribi la respuesta exacta, sin opciones multiples." + Style.RESET_ALL)
    return respuesta_correcta_opcion # Devuelve la letra de la opción correcta ('a', 'b', 'c', 'd')

# VERIFICA LA RESPUESTA DEL JUGADOR
def preguntar_por_respuesta_experto(pregunta): 
    
    puntaje_ganado = 0
    respuesta_usuario = validar_respuesta_experto()

    if respuesta_usuario.lower() == pregunta["respuesta_correcta"].lower():
        puntaje_ganado = pregunta["puntos"] * 5 
    else:
        puntaje_ganado = - (pregunta["puntos"] - 1)
        print(Fore.YELLOW + "Siguiente !!" + Style.RESET_ALL)  
    return puntaje_ganado 
            
def preguntar_por_respuesta_pro_facil(respuesta_correcta_opcion, dificultad, pregunta):

    puntaje_ganado = 0
    respuesta_usuario = validar_respuesta_facil_pro() # a, b, c, d.
    
    if respuesta_usuario == respuesta_correcta_opcion: 
        print(Fore.GREEN + "¡Correcto!" + Style.RESET_ALL)
        puntaje_ganado = calcular_puntaje(dificultad, pregunta) # Calcula el puntaje
    else:
        puntaje_ganado = - (pregunta["puntos"] - 1)
        if dificultad == "Facil":
            print(Fore.RED + f"Incorrecto. La respuesta correcta era: {pregunta['respuesta_correcta']}" + Style.RESET_ALL)
        elif dificultad == "Pro":
            print(Fore.RED + "Incorrecto." + Style.RESET_ALL)
            
    return puntaje_ganado # Devolver el puntaje ganado por esta pregunta
  
# TERIMNAR JUEGO, Muestra puntaje y guarda estadisticas
def terminar_juego(puntaje_acumulado, respuestas_correctas, total_preguntas_tematica, nombre, tiempo):          
    limpiar_pantalla()
    print(f"Tu puntaje fue de: {puntaje_acumulado:.2f}") 
    print(Fore.YELLOW + f"Juego TERMINADO! Acertaste {respuestas_correctas} de {total_preguntas_tematica} preguntas en {tiempo:.0f} segundos⌚ !!" + Style.RESET_ALL)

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
                user["porcentaje_winrate"] = round(winrate, 0)  
                
                if user["total_de_veces_jugadas"] >= 5:
                    if user["porcentaje_winrate"] < 20:
                        user["rango"] = "Bronce🥉"
                    elif user["porcentaje_winrate"] < 40:
                        user["rango"] = "Plata🥈"
                    elif user["porcentaje_winrate"] < 60:
                        user["rango"] = "Oro🥇"
                    else:
                        user["rango"] = "Leyenda💎"       
              
                with open(ruta_archivo, "w") as archivo:
                    json.dump(datos, archivo, indent= 4)
                      
   
                