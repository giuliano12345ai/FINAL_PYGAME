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

enunciados_boss = [
    {
        "enunciado": "Si Juan tiene el doble de edad que Ana y la suma de sus edades es 36, entonces la edad de Ana es...",
        "opcion_1": "10",
        "opcion_2": "12",
        "opcion_3": "14",
        "opcion_4": "18",
        "respuesta_correcta": "12",
        "categoria": "Razonamiento matematico",
        "puntos": 2
    },
    {
        "enunciado": "Si un tren viaja a 60 km por hora y recorre 180 km, el tiempo que tarda en llegar es...",
        "opcion_1": "2",
        "opcion_2": "3",
        "opcion_3": "4",
        "opcion_4": "5",
        "respuesta_correcta": "3",
        "categoria": "Razonamiento matematico",
        "puntos": 2
    },
    {
        "enunciado": "Un numero mas su triple da 48. Ese numero es...",
        "opcion_1": "12",
        "opcion_2": "16",
        "opcion_3": "18",
        "opcion_4": "24",
        "respuesta_correcta": "12",
        "categoria": "Razonamiento matematico",
        "puntos": 2
    },
    {
        "enunciado": "Un auto consume 8 litros cada 100 km. Cuantos litros usara para recorrer 250 km?",
        "opcion_1": "20",
        "opcion_2": "18",
        "opcion_3": "16",
        "opcion_4": "22",
        "respuesta_correcta": "20",
        "categoria": "Razonamiento matematico",
        "puntos": 2
    },
    {
        "enunciado": "En una bolsa hay 5 bolas rojas y 7 azules. La probabilidad de sacar una bola azul es...",
        "opcion_1": "5/12",
        "opcion_2": "7/12",
        "opcion_3": "1/2",
        "opcion_4": "2/5",
        "respuesta_correcta": "7/12",
        "categoria": "Razonamiento matematico",
        "puntos": 2
    },
    {
        "enunciado": "Si un producto cuesta 120 y tiene un descuento del 25 por ciento, el precio final es...",
        "opcion_1": "100",
        "opcion_2": "90",
        "opcion_3": "85",
        "opcion_4": "95",
        "respuesta_correcta": "90",
        "categoria": "Razonamiento matematico",
        "puntos": 2
    },
    {
        "enunciado": "Si Pedro corre 3 km en 20 minutos, cuantos km recorrera en 1 hora al mismo ritmo?",
        "opcion_1": "6",
        "opcion_2": "7.5",
        "opcion_3": "9",
        "opcion_4": "10",
        "respuesta_correcta": "9",
        "categoria": "Razonamiento matematico",
        "puntos": 2
    },
    {
        "enunciado": "Un numero multiplicado por 6 da 72. Ese numero es...",
        "opcion_1": "10",
        "opcion_2": "12",
        "opcion_3": "14",
        "opcion_4": "16",
        "respuesta_correcta": "12",
        "categoria": "Razonamiento matematico",
        "puntos": 1
    },
    {
        "enunciado": "Si 4 personas hacen un trabajo en 6 dias, cuantos dias les tomaria a 2 personas?",
        "opcion_1": "10",
        "opcion_2": "12",
        "opcion_3": "6",
        "opcion_4": "8",
        "respuesta_correcta": "12",
        "categoria": "Razonamiento matematico",
        "puntos": 2
    },
    {
        "enunciado": "Si hoy es martes, dentro de 17 dias sera...",
        "opcion_1": "viernes",
        "opcion_2": "jueves",
        "opcion_3": "sabado",
        "opcion_4": "domingo",
        "respuesta_correcta": "sabado",
        "categoria": "Razonamiento matematico",
        "puntos": 1
    },
    {
        "enunciado": "Un estudiante obtiene 70, 85 y 95 en tres examenes. Su promedio es...",
        "opcion_1": "83.3",
        "opcion_2": "85",
        "opcion_3": "80",
        "opcion_4": "82",
        "respuesta_correcta": "83.3",
        "categoria": "Razonamiento matematico",
        "puntos": 2
    },
    {
        "enunciado": "Un rectangulo tiene 6 metros de largo y 4 metros de ancho. Su area es...",
        "opcion_1": "20",
        "opcion_2": "24",
        "opcion_3": "26",
        "opcion_4": "28",
        "respuesta_correcta": "24",
        "categoria": "Razonamiento matematico",
        "puntos": 1
    },
    {
        "enunciado": "Si un celular baja su precio un 40 por ciento y ahora cuesta 300, su precio original era...",
        "opcion_1": "400",
        "opcion_2": "500",
        "opcion_3": "450",
        "opcion_4": "600",
        "respuesta_correcta": "500",
        "categoria": "Razonamiento matematico",
        "puntos": 3
    },
    {
        "enunciado": "Una tienda tiene oferta 3x2 en remeras de 150. Cuanto pagare por 3 remeras?",
        "opcion_1": "150",
        "opcion_2": "300",
        "opcion_3": "450",
        "opcion_4": "350",
        "respuesta_correcta": "300",
        "categoria": "Razonamiento matematico",
        "puntos": 2
    },
    {
        "enunciado": "Si un auto tarda 2 horas en ir y 3 en volver, el tiempo total del viaje es...",
        "opcion_1": "4",
        "opcion_2": "5",
        "opcion_3": "6",
        "opcion_4": "3.5",
        "respuesta_correcta": "5",
        "categoria": "Razonamiento matematico",
        "puntos": 1
    }
]
