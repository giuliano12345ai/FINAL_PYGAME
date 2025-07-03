import os
import time
from colorama import *
from datos import *


def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear') # Mejorado para compatibilidad con Windows y Linux/macOS
    print(Back.RED + "ESTAS JUGANDO DESAFIO MENTAL" + Style.RESET_ALL)

def loading_quieto():
    print(Fore.LIGHTMAGENTA_EX + "\nLOADING..." + Style.RESET_ALL)
    time.sleep(1.5)
    
def validar_respuesta_facil_pro():     
    while True:
        print(Fore.YELLOW + "Elegi una opción válida (a, b, c, d)." + Style.RESET_ALL) 
        respuesta_usuario = input("\nTu respuesta: ").lower() # Convertir a minúsculas
        
        if respuesta_usuario in respuestas: 
            return respuesta_usuario
        else:
            print(Fore.RED + "Opción inválida. Intenta de nuevo." + Style.RESET_ALL)
            
def validar_respuesta_experto():  
    respuesta_usuario = input("\nTu respuesta: ")
    return respuesta_usuario
                        
def crear_loading():
    limpiar_pantalla()
    load_text = "LOADING" # Renombrado para claridad
    for i in range(3):
        agregar_puntos_loading(load_text)
        quitar_puntos_loading(load_text)
            
def agregar_puntos_loading(load_text):
    temp_load = load_text 
    for j in range(3):
        temp_load += "."
        print(Fore.LIGHTMAGENTA_EX + temp_load + Style.RESET_ALL)
        time.sleep(0.08)
        limpiar_pantalla()
                
def quitar_puntos_loading(load_text): 
    temp_load = load_text + "..." 
    for j in range(3):
        temp_load = temp_load[:-1]
        print(Fore.LIGHTMAGENTA_EX + temp_load + Style.RESET_ALL)
        time.sleep(0.2)
        limpiar_pantalla()          

def calcular_puntaje(dificultad, pregunta):
    
    if dificultad == "Facil": 
        puntaje = pregunta["puntos"] * 0.75
    elif dificultad == "Pro":
        puntaje = pregunta["puntos"] * 1.96
    else: 
        puntaje = 0
    
    return puntaje    
