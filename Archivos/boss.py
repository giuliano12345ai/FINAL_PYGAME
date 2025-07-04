from colorama import *
import time
from funciones import *

def empezar_boss(nombre):
    limpiar_pantalla()

    jefe =""""
          __________       
         · --.  .-- ·
        | (o)/  \(o) |
        |     /\     |        
        \__|IIIIII|__/
         | \IIIIII/ |
         \__________/          
    """ 
    jefe_abierto =""""
          __________       
         · --.  .-- ·
        | (o)/  \(o) |
        |     /\     |        
        \__|IIIIII|__/
        
         | \IIIIII/ |
         \__________/          
    """ 
    for i in range(8, 0, -1):
        limpiar_pantalla()
        print(Fore.YELLOW + f"\r⏳ Esta por aparecer Dr.Insano en {i} segundos... ", end="" + Style.RESET_ALL)
        print(Fore.RED + jefe + Style.RESET_ALL)
        time.sleep(0.5)
        limpiar_pantalla()
        print(Fore.YELLOW + f"\r⏳ Esta por aparecer Dr.Insano en {i} segundos... ", end="" + Style.RESET_ALL)
        print(Fore.RED + jefe_abierto + Style.RESET_ALL )
     
    
    print(Fore.RED + f"\n Estas preparado {nombre}?" + Style.RESET_ALL)
    time.sleep(1)
    print(Fore.MAGENTA + "LOADING..." + Style.RESET_ALL)
    time.sleep(3)    
    limpiar_pantalla()
    preguntas_boss()

def preguntas_boss():
    print("deberiamos poner una pregunta del boss aca xd")    
    input("enter...")
