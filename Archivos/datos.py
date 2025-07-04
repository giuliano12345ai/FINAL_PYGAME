#ruta_archivo = "Preguntas_y_Respuestas/Archivos/archivos.json"

from funciones_minimas import cargar_preguntas_desde_csv

# en general
respuestas = ("a", "b", "c", "d")

# en juego (estas variables son de estado del juego, no de datos fijos)
respuestas_correctas = 0
puntaje_acumulado = 0.00   

# para el jugador (estas se guardan en archivos.json, no aquí)
total_respuestas_correctas = 0
total_puntaje_acumulado = 0
total_de_veces_jugadas = 0
total_aciertos = 0
total_errores = 0
puntaje_max = 0
porcentaje_winrate = 0 # Se inicializa a 0, se calcula en funciones_minimas
ultimo_puntaje = 0

# Ahora, todas las preguntas se cargan del CSV UNA VEZ
todas_las_preguntas_del_csv = cargar_preguntas_desde_csv()

# Filtramos las preguntas por categoría. Asegúrate que los nombres de las categorías en tu CSV
# (columna 'categoria') coincidan EXACTAMENTE con estos strings (ej. "Cultura general").
preguntas_cultura_general = [
    p for p in todas_las_preguntas_del_csv if p["categoria"] == "Cultura general"
]
preguntas_frases_deportivas = [
    p for p in todas_las_preguntas_del_csv if p["categoria"] == "Frases deportivas"
]
preguntas_frases_populares = [
    p for p in todas_las_preguntas_del_csv if p["categoria"] == "Frases populares"
]