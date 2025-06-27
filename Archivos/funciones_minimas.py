import os
import time
import sys
from datos import *
from colorama import *

respuestas = ["a", "b", "c", "d"]  

def limpiar_pantalla():
    os.system('cls')

def validar_respuesta():     
    while True:
        print(Fore.YELLOW + "Elegi una opción válida (a, b, c, d)." + Style.RESET_ALL) 
        respuesta_usuario = input("\nTu respuesta: ")
        
        for i in range(4):
            if respuesta_usuario == respuestas[i]:       
               return respuesta_usuario
           
def validar_respuesta_experto(i):
    while True:
        print(Fore.YELLOW + "Escriba la respuesta correcta: " + Style.RESET_ALL) 
        respuesta_usuario = input("\nTu respuesta: ")
        
        return respuesta_usuario                 
    
                
def crear_loading():
    limpiar_pantalla()
    load = "LOADING"
    for i in range(3):
        for j in range(3):
            load += "."
            print(Fore.LIGHTMAGENTA_EX + load + Style.RESET_ALL)
            time.sleep(0.08)
            limpiar_pantalla()
        for j in range(3):
            load = load[:-1]
            print(Fore.LIGHTMAGENTA_EX + load + Style.RESET_ALL)
            time.sleep(0.2)
            limpiar_pantalla()         
       