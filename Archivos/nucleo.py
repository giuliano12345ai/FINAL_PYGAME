# lo compartido por todo el juego: la config, la ventana y el estado de en que pantalla estas

import os
import sys
import json

RUTA_ARCHIVOS = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.dirname(RUTA_ARCHIVOS))
sys.path.insert(0, RUTA_ARCHIVOS)

import pygame
import interfaz_pygame as ui
from datos import ruta_archivo

try:
    with open("Archivos/configuracion.json", "r", encoding="utf-8") as archivo:
        CONFIG = json.load(archivo)
except (OSError, json.JSONDecodeError):
    CONFIG = {}

TIEMPO_POR_PREGUNTA = CONFIG.get("tiempo_por_pregunta", 30)
CANTIDAD_PREGUNTAS = CONFIG.get("cantidad_preguntas", 12)

ACC = CONFIG.setdefault("accesibilidad", {})
ACC.setdefault("tdah", False)


# guarda la config en el json, asi lo que elegiste queda para la proxima vez
def guardar_configuracion():
    with open("Archivos/configuracion.json", "w", encoding="utf-8") as archivo:
        json.dump(CONFIG, archivo, indent=2, ensure_ascii=False)


# cuanto tiempo tenes por pregunta: 30 segundos, o 15 si esta el modo tdah
def tiempo_limite():
    return 15 if ACC["tdah"] else TIEMPO_POR_PREGUNTA


# cuanto dura el cartel de correcto/incorrecto (mas corto en modo tdah)
def duracion_feedback():
    return 900 if ACC["tdah"] else 1600


# lee el json donde estan los usuarios con sus contraseñas y estadisticas
def leer_usuarios():
    with open(ruta_archivo, "r") as archivo:
        return json.load(archivo)


# cierra la ventana y termina el programa
def cerrar_juego():
    pygame.quit()
    sys.exit()


pantalla = ui.iniciar_ventana()
reloj = pygame.time.Clock()

ESTADO = {"pantalla": "login", "jugador": ""}

# cada modulo anota aca su funcion de entrada, asi las pantallas se llaman entre si sin importarse en circulo
IR_A = {}
