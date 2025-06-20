# aca vamos a programar las funciones basicas.
from datos import *
from funciones_minimas import *
import sys



def abrir_menu():
    
    while True:
        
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
                break
                        
            case _:
                print("elegi una opcion valida ... : ")    


    


    
def extraer_frases_populares():
    
    for i in range(len(preguntas_frases_populares)):
        pregunta = preguntas_frases_populares[i]

        # Lista de claves conocidas
        claves = ["enunciado", "opciones"]

        for j in range(len(claves)):
            clave = claves[j]
            valor = pregunta[clave]
            print(clave)

        print()  # Línea en blanco entre preguntas
        
    
    
    
def elegir_tematica():
    
    print("Deportes, Cultura General o Frases Populares")
    
    tematica = input("Elegi: ")
    
    match tematica:
        case "Deportes":
            print("en procesoo...")
            
        case "Cultura General":
            print("en proceso... ")
        
        case "Frases Populares":
            print(f"Tematica elegida: {tematica}")    
            
        case _:
            print("Elegi una opcion valida")   
            
    return tematica    
    
    
    
    
def elegir_dificultad():
    
    dificultad = input("elegi la dificultad (Facil / Pro / Experto): ")
    
    match dificultad:
        
        case "Facil":
            print(f"dificultad elegida: {dificultad}")
            print("")
            print("Multiple choise, 4 opciones.. +1 pista por ronda")
            
            
        case "Pro":
            print(f"dificultad elegida: {dificultad}")
            print("")
            print("Multiple choise, 4 opciones.. Sin pistas")
        
        case "Experto":
            print(f"dificultad elegida: {dificultad}")
            print("")
            print("Completa la palabra")    
            
    return dificultad
    
    
def abrir_guia():
    print("Guia Abierta")
        
def abrir_ajustes():
    print("Ajustes Abiertos")
        
