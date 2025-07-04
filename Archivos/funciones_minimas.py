import os
import time

from colorama import *
import json
import csv
from funciones_basicas import *

ruta_archivo = "Preguntas_y_Respuestas/Archivos/archivos.json"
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

PREGUNTAS_CSV_FILE = "preguntas_juego.csv"

# --- LA FUNCIÓN cargar_preguntas_desde_csv (ESTA ES LA QUE DEBES COPIAR Y PEGAR) ---
def cargar_preguntas_desde_csv():
    preguntas_cargadas = []

    if not os.path.exists(PREGUNTAS_CSV_FILE):
        print(Fore.RED + f"Error: El archivo '{PREGUNTAS_CSV_FILE}' no se encontró. No se pudieron cargar preguntas." + Style.RESET_ALL)
        return []

    # Abrir el archivo y leerlo con csv.DictReader
    with open(PREGUNTAS_CSV_FILE, 'r', encoding='utf-8', newline='') as archivo_csv:
        lector = csv.DictReader(archivo_csv)

        for fila_dict in lector:
            try:
                # Estas claves deben coincidir EXACTAMENTE con los encabezados de tu CSV
                enunciado = fila_dict['enunciado'].strip()
                opciones = [
                    fila_dict['opcion1'].strip(),
                    fila_dict['opcion2'].strip(),
                    fila_dict['opcion3'].strip(),
                    fila_dict['opcion4'].strip()
                ]
                respuesta_correcta = fila_dict['respuesta_correcta'].strip()
                categoria = fila_dict['categoria'].strip()
                puntos = int(fila_dict['puntos'].strip()) # Asegúrate de que 'puntos' siempre sea un número en tu CSV

                pregunta_dict = {
                    "enunciado": enunciado,
                    "opciones": opciones,
                    "respuesta_correcta": respuesta_correcta,
                    "categoria": categoria,
                    "puntos": puntos
                }
                preguntas_cargadas.append(pregunta_dict)
            except KeyError as e:
                print(Fore.YELLOW + f"Advertencia: Fila con clave faltante en CSV: {e}. Fila: {fila_dict}. Se omitirá." + Style.RESET_ALL)
    return preguntas_cargadas










# todas = preguntas_cultura_general + preguntas_frases_deportivas + preguntas_frases_populares
# NOMBRE_ARCHIVO_CSV = "preguntas_juego.csv"

# def archivo_csv(texto):
#     # Convertir a cadena si no lo es (por ejemplo, si se pasa un número)
#     texto = str(texto)
#     if "," in texto or '"' in texto:
#         # Reemplazar comillas dobles por guiones para evitar conflictos
#         texto = texto.replace('"', "-")
#         # Si el texto aún contiene comas, encerrar el campo entre comillas dobles
#         if "," in texto:
#             texto = f'"{texto}"'
#     return texto

# with open(NOMBRE_ARCHIVO_CSV, "w", encoding="utf-8", newline="") as archivo:
#     # Crear un escritor CSV
#     escritor_csv = csv.writer(archivo)

#     # Escribir la fila de encabezado (nombres de las columnas)
#     encabezado = [
#         "enunciado",
#         "opcion1",
#         "opcion2",
#         "opcion3",
#         "opcion4",
#         "respuesta_correcta",
#         "categoria",
#         "puntos"
#     ]
#     escritor_csv.writerow(encabezado)

#     # Escribir cada pregunta en una nueva fila
#     for pregunta in todas:
#         # Preparar los datos de la fila
#         fila_datos = [
#             archivo_csv(pregunta["enunciado"]),
#             archivo_csv(pregunta["opciones"][0]),
#             archivo_csv(pregunta["opciones"][1]),
#             archivo_csv(pregunta["opciones"][2]),
#             archivo_csv(pregunta["opciones"][3]),
#             archivo_csv(pregunta["respuesta_correcta"]),
#             archivo_csv(pregunta["categoria"]),
#             archivo_csv(pregunta["puntos"]) # Los puntos se manejan como texto para archivo_csv
#         ]
#         escritor_csv.writerow(fila_datos) # Escribir la fila de datos  
                