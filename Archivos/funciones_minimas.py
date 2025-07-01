import os
import time
import sys
from datos import *
from colorama import *

respuestas = ["a", "b", "c", "d"]  

def limpiar_pantalla():
    os.system('cls')
    print(Back.RED + "ESTAS JUGANDO  `DESAFIO MENTAL`" + Style.RESET_ALL)

def validar_respuesta():     
    while True:
        print(Fore.YELLOW + "Elegi una opción válida (a, b, c, d)." + Style.RESET_ALL) 
        respuesta_usuario = input("\nTu respuesta: ")
        
        for i in range(4):
            if respuesta_usuario == respuestas[i]:       
               return respuesta_usuario
           
def validar_respuesta_experto():
    respuesta_usuario = input("\nTu respuesta: ")
    return respuesta_usuario
                        
def crear_loading():
    limpiar_pantalla()
    load = "LOADING"  #modularizar
    for i in range(3):
        agregar_puntos_loading(load)
        quitar_puntos_loading(load)
            
def agregar_puntos_loading(load):
    for j in range(3):
                load += "."
                print(Fore.LIGHTMAGENTA_EX + load + Style.RESET_ALL)
                time.sleep(0.08)
                limpiar_pantalla()
                
def quitar_puntos_loading(load):
    for j in range(3):
            load = load[:-1]
            print(Fore.LIGHTMAGENTA_EX + load + Style.RESET_ALL)
            time.sleep(0.2)
            limpiar_pantalla()                                   

def calcular_puntaje(dificultad,pregunta):
    
    if dificultad == "Facil": 
        puntaje = pregunta["puntos"] * 0.75
    elif dificultad == "Pro":
        puntaje = pregunta["puntos"] * 1.96
    else:
        puntaje = 0
    
    return puntaje    

def preguntar_por_respuesta_experto(dificultad,pregunta):
    bandera = False
    if dificultad == "Experto":
        bandera = True    
        respuesta = validar_respuesta_experto()
        correcta = respuesta == pregunta["respuesta_correcta"]

        if correcta:
            respuestas_correctas += 1
            puntaje_acumulado += pregunta["puntos"] * 5

        print(Fore.CYAN + "Siguiente !!" + Style.RESET_ALL)   
    return bandera             

def preguntar_por_respuesta_pro_facil(respuesta_correcta,dificultad,pregunta,bandera):
    if bandera == False:
        respuesta = validar_respuesta()
        correcta = respuesta == respuesta_correcta

        puntaje = calcular_puntaje(dificultad,pregunta)
        printear_respuesta_correcta_en_facil_pro(correcta,dificultad,puntaje,pregunta)
        
  
def printear_respuesta_correcta_en_facil_pro(correcta,dificultad,puntaje,pregunta):
    if correcta: # agregar algo extra para la jugabilidad
                print(Fore.GREEN + "¡Correcto!" + Style.RESET_ALL)
                respuestas_correctas += 1
                puntaje_acumulado += puntaje
    else:
        if dificultad == "Facil":
            print(Fore.RED + f"Incorrecto. La respuesta correcta era: {pregunta['respuesta_correcta']}" + Style.RESET_ALL)
        elif dificultad == "Pro":
            print(Fore.RED + "Incorrecto." + Style.RESET_ALL)
 
def printear_respuestas(dificultad,pregunta):
    if dificultad != "Experto":
        for j in range(4): #cambiar al len
            print(f"({respuestas[j]}) {pregunta['opciones'][j]}")
            if pregunta["opciones"][j] == pregunta["respuesta_correcta"]:
                respuesta_correcta = respuestas[j]
    else:
        print(Fore.LIGHTCYAN_EX + "Recordá: escribí la respuesta exacta, sin opciones múltiples." + Style.RESET_ALL)
    return respuesta_correcta

def loading_quieto():
    print(Fore.LIGHTMAGENTA_EX + "\nLOADING..." + Style.RESET_ALL)
    time.sleep(1.5)
 
def printear_enunciado(pregunta):
    print("Pregunta:")
    print(Fore.BLUE + pregunta["enunciado"] + Style.RESET_ALL)
    print() 
  
def terminar_juego(puntaje_acumulado,respuestas_correctas):  
          
    limpiar_pantalla()
    print(f"tu puntaje fue de: {puntaje_acumulado}")
    print(Fore.YELLOW + f"Juego TERMINADO! Acertaste {respuestas_correctas} de {len(preguntas_frases_populares)} preguntas." + Style.RESET_ALL)
    
    # guardar,mostrar estadisticas
    
    input("\nENTER para volver al menu...")
    limpiar_pantalla()       