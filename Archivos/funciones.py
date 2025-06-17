# aca vamos a programar las funciones basicas.

import sys



def abrir_menu():
    
    
    
    print("1 - Comenzar Juego")
    print("2 - Guia")
    print("3 - Ajustes")
    print("4 - Salir")
    
    respuesta = input("Elegi una opcion ... : ")
    
    match respuesta:
        case "1":
            comenzar_juego()
            print("")
        case "2":
            abrir_guia()
            print("")
        case "3":
            abrir_ajustes()
            print("")
        case "4":
            salir()
            print("") 
            
              
        case _:
            print("elegi una opcion valida ... : ")    



def comenzar_juego():
    print("juego comenzado")
    
def abrir_guia():
    print("Guia Abierta")
        
def abrir_ajustes():
    print("Ajustes Abiertos")
        
def salir():
    print("saliendo ...")
    