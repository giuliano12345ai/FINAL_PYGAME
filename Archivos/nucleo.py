# nucleo.py
# Estado COMPARTIDO de la version grafica: ventana, configuracion (JSON),
# estado global y el registro de pantallas (IR_A) que usan los demas modulos.

import os
import sys
import json

RUTA_ARCHIVOS = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.dirname(RUTA_ARCHIVOS))   # el juego siempre corre desde la raiz del repo
sys.path.insert(0, RUTA_ARCHIVOS)

import pygame
import interfaz_pygame as ui
from datos import ruta_archivo

# --- configuracion desde el JSON (el enunciado pide disenar la interfaz segun este archivo) ---
try:
    with open("Archivos/configuracion.json", "r", encoding="utf-8") as archivo:
        CONFIG = json.load(archivo)
except (OSError, json.JSONDecodeError):
    CONFIG = {}

TIEMPO_POR_PREGUNTA = CONFIG.get("tiempo_por_pregunta", 30)
CANTIDAD_PREGUNTAS = CONFIG.get("cantidad_preguntas", 12)   # niveles del juego, desde el JSON

# --- accesibilidad (Sprint 6): modo dinamico para TDAH, guardado en el JSON ---
ACC = CONFIG.setdefault("accesibilidad", {})
ACC.setdefault("tdah", False)


def guardar_configuracion():
    # escribe la configuracion actual al json
    with open("Archivos/configuracion.json", "w", encoding="utf-8") as archivo:
        json.dump(CONFIG, archivo, indent=2, ensure_ascii=False)


def tiempo_limite():
    # modo dinamico (TDAH): juego rapido, preguntas mas cortas
    return 15 if ACC["tdah"] else TIEMPO_POR_PREGUNTA


def duracion_feedback():
    # modo dinamico (TDAH): feedback inmediato, cartelitos mas cortos
    return 900 if ACC["tdah"] else 1600


def leer_usuarios():
    # lee el json de usuarios, el mismo archivo que usa la consola
    with open(ruta_archivo, "r") as archivo:
        return json.load(archivo)


def cerrar_juego():
    # cierra pygame y termina el programa
    pygame.quit()
    sys.exit()


pantalla = ui.iniciar_ventana()
reloj = pygame.time.Clock()

ESTADO = {"pantalla": "login", "jugador": ""}

# Cada modulo registra aca su funcion de entrada (ej: IR_A["menu"] = ir_a_menu).
# Asi las pantallas se llaman entre si sin imports circulares.
IR_A = {}
