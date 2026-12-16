# pantalla_menu.py
# MENU PRINCIPAL (menu interactivo con botones, como pide el Sprint 5).

import pygame
import nucleo
import interfaz_pygame as ui
from nucleo import pantalla, ESTADO, IR_A

OPCIONES_MENU = ("COMENZAR JUEGO", "ESTADISTICAS", "AJUSTES", "SALIR")


def ir_a_menu():
    # arma los 4 botones del menu, uno abajo del otro
    ESTADO["pantalla"] = "menu"
    botones = []
    y = 280
    for i, opcion in enumerate(OPCIONES_MENU):
        botones.append(ui.crear_boton(440, y, 400, 70, opcion, ui.COLORES_OPCIONES[i]))
        y += 100
    ESTADO["menu"] = {"botones": botones}


def eventos_menu(evento):
    # las funciones son ciudadanos de primera clase: cada boton tiene su accion
    acciones = (IR_A["tematica"], IR_A["estadisticas"], IR_A["ajustes"], IR_A["login"])
    for boton, accion in zip(ESTADO["menu"]["botones"], acciones):
        if ui.boton_apretado(boton, evento):
            accion()
            return


def dibujar_menu():
    # titulo, quien esta jugando y los botones
    ui.dibujar_fondo(pantalla, "menu")
    ui.dibujar_texto(pantalla, "DESAFIO MENTAL", "titulo", ui.ROJO_TITULO, ui.ANCHO // 2, 120, centrado=True)
    ui.dibujar_texto(pantalla, f"Jugando como: {ESTADO['jugador']}", "chica", ui.GRIS_CLARO,
                     ui.ANCHO // 2, 190, centrado=True)
    pos_mouse = pygame.mouse.get_pos()
    for boton in ESTADO["menu"]["botones"]:
        ui.dibujar_boton(pantalla, boton, pos_mouse)


IR_A["menu"] = ir_a_menu
