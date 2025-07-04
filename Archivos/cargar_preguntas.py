from colorama import *
import os
import csv

def cargar_preguntas_desde_csv(preguntas = "preguntas_juego.csv"):
    preguntas_cargadas = []
 
    if not os.path.exists(preguntas):
        print(Fore.RED + f"Error: El archivo '{preguntas}' no se encontró. No se pudieron cargar preguntas." + Style.RESET_ALL)
        return []

    # Abrir el archivo y leerlo con csv.DictReader
    with open(preguntas, 'r', encoding='utf-8', newline='') as archivo_csv:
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

