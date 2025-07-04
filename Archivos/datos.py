#ruta_archivo = "Preguntas_y_Respuestas/Archivos/archivos.json"
#ruta_archivo = "Archivos/archivos.json"

from funciones_minimas import cargar_preguntas_desde_csv

respuestas = ("a", "b", "c", "d")

respuestas_correctas = 0
puntaje_acumulado = 0.00   

total_respuestas_correctas = 0
total_puntaje_acumulado = 0
total_de_veces_jugadas = 0
total_aciertos = 0
total_errores = 0
puntaje_max = 0
porcentaje_winrate = 0 
ultimo_puntaje = 0

# LECTURA -----------------
todas_las_preguntas_del_csv = cargar_preguntas_desde_csv()
preguntas_cultura_general = [
    p for p in todas_las_preguntas_del_csv if p["categoria"] == "Cultura general"
]
preguntas_frases_deportivas = [
    p for p in todas_las_preguntas_del_csv if p["categoria"] == "Frases deportivas"
]
preguntas_frases_populares = [
    p for p in todas_las_preguntas_del_csv if p["categoria"] == "Frases populares"
]

