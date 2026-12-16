# una pantalla generica de eleccion que sirve tanto para tematica como para dificultad

import pygame
import nucleo
import interfaz_pygame as ui
from nucleo import pantalla, ESTADO, IR_A


# arma una pantalla de eleccion generica: le pasas el titulo, las opciones
# y que funcion llamar cuando eligen (asi no se repite codigo)
def ir_a_seleccion(titulo, opciones, al_elegir, al_volver):
    ESTADO["pantalla"] = "seleccion"
    botones = []
    y = 260
    for i, opcion in enumerate(opciones):
        botones.append(ui.crear_boton(390, y, 500, 76, opcion.upper(), ui.COLORES_OPCIONES[i]))
        y += 105
    ESTADO["seleccion"] = {"titulo": titulo, "opciones": opciones, "botones": botones,
                           "al_elegir": al_elegir, "al_volver": al_volver,
                           "volver": ui.crear_boton(530, 630, 220, 56, "VOLVER", (214, 69, 48))}


# te muestra las tres tematicas para elegir
def ir_a_tematica():
    ir_a_seleccion("TEMATICAS DISPONIBLES", ("Deportes", "Cultura General", "Frases Populares"),
                   elegir_tematica, IR_A["menu"])


# guarda la tematica elegida y te manda a elegir dificultad
def elegir_tematica(opcion):
    ESTADO["tematica"] = opcion
    ir_a_dificultad()


# te muestra las tres dificultades
def ir_a_dificultad():
    ir_a_seleccion("DIFICULTADES DISPONIBLES", ("Facil", "Pro", "Experto"),
                   elegir_dificultad, ir_a_tematica)


# guarda la dificultad y arranca la partida
def elegir_dificultad(opcion):
    ESTADO["dificultad"] = opcion
    IR_A["juego"]()


# si tocas una opcion se llama a la funcion que corresponda, con volver retrocedes
def eventos_seleccion(evento):
    sel = ESTADO["seleccion"]
    for i, boton in enumerate(sel["botones"]):
        if ui.boton_apretado(boton, evento):
            sel["al_elegir"](sel["opciones"][i])
            return
    if ui.boton_apretado(sel["volver"], evento):
        sel["al_volver"]()
    elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
        sel["al_volver"]()


# dibuja el titulo y un boton por cada opcion
def dibujar_seleccion():
    ui.dibujar_fondo(pantalla, "menu")
    sel = ESTADO["seleccion"]
    ui.dibujar_texto(pantalla, sel["titulo"], "titulo", ui.CELESTE, ui.ANCHO // 2, 130, centrado=True)
    pos_mouse = pygame.mouse.get_pos()
    for boton in sel["botones"]:
        ui.dibujar_boton(pantalla, boton, pos_mouse)
    ui.dibujar_boton(pantalla, sel["volver"], pos_mouse)


IR_A["tematica"] = ir_a_tematica
