from colorama import *
import time
from funciones import *
from funciones_basicas import loading_quieto

def empezar_boss(nombre, dificultad, enunciados_boss):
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
    loading_quieto()
    time.sleep(3)    
    limpiar_pantalla()
    preguntas_boss(dificultad, enunciados_boss)

def preguntas_boss(dificultad, enunciados_boss):
    dificultad
    
    for i in enunciados_boss:
        
        print(Fore.RED + "----👿 Dr.Insano 👿----" + Style.RESET_ALL)
        enunciado = i["enunciado"] 
        print(Fore.RED + enunciado + Style.RESET_ALL)   
        print()
        respuesta = input(Fore.YELLOW + "Escribi la respuesta al Dr: " + Style.RESET_ALL)
        
        if respuesta == i["respuesta_correcta"]:
           print(Fore.GREEN + "EXCELENTE !" + Style.RESET_ALL)
           print(Fore.YELLOW + "obtienes un boost de x2 de puntaje" + Style.RESET_ALL) 
           break
        
        else:
           break   
     
#DR.SANO
#DR.GONZA     
           