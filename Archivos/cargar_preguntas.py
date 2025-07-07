from colorama import *
import os

def cargar_preguntas_desde_csv(preguntas="preguntas_juego.csv"):
    preguntas_cargadas = []

    if not os.path.exists(preguntas):
        print(Fore.RED + f"Error: El archivo '{preguntas}' no se encontró. No se pudieron cargar preguntas." + Style.RESET_ALL)
        return []
    
    with open(preguntas, 'r', encoding='utf-8') as archivo_csv:
        lineas = archivo_csv.readlines()

        if len(lineas) < 2:
            print(Fore.RED + "Error: El archivo CSV no contiene suficientes líneas." + Style.RESET_ALL)
            return []

        encabezados = lineas[0].strip().split(',')

        for linea in lineas[1:]:  # saltamos la primera línea de encabezado
            datos = linea.strip().split(',')

            if len(datos) != len(encabezados):
                print(Fore.YELLOW + f"Advertencia: La línea no tiene el número correcto de columnas. Se omitirá: {linea}" + Style.RESET_ALL)
                continue

            try:
                enunciado = datos[encabezados.index('enunciado')].strip()
                opciones = [
                    datos[encabezados.index('opcion1')].strip(),
                    datos[encabezados.index('opcion2')].strip(),
                    datos[encabezados.index('opcion3')].strip(),
                    datos[encabezados.index('opcion4')].strip()
                ]
                respuesta_correcta = datos[encabezados.index('respuesta_correcta')].strip()
                categoria = datos[encabezados.index('categoria')].strip()
                puntos = int(datos[encabezados.index('puntos')].strip())

                pregunta_dict = {
                    "enunciado": enunciado,
                    "opciones": opciones,
                    "respuesta_correcta": respuesta_correcta,
                    "categoria": categoria,
                    "puntos": puntos
                }
                preguntas_cargadas.append(pregunta_dict)

            except (ValueError, IndexError) as e:
                print(Fore.YELLOW + f"Advertencia: Error procesando la línea: {linea}. Error: {e}. Se omitirá." + Style.RESET_ALL)

    return preguntas_cargadas
