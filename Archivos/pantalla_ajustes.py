# pantalla_ajustes.py
# AJUSTES DE ACCESIBILIDAD (Sprint 6).
# La adaptacion para TDAH se guarda en configuracion.json y se aplica al instante.

import pygame
import nucleo
import interfaz_pygame as ui
from nucleo import pantalla, ESTADO, IR_A, ACC


def ir_a_ajustes():
    # arma el boton que prende y apaga el modo TDAH
    ESTADO["pantalla"] = "ajustes"
    ESTADO["ajustes"] = {
        "boton_tdah": ui.crear_boton(870, 300, 330, 62, ""),
        "boton_volver": ui.crear_boton(530, 630, 220, 60, "VOLVER", (214, 69, 48)),
    }


def eventos_ajustes(evento):
    # el boton invierte el modo y lo deja guardado en el json
    aj = ESTADO["ajustes"]
    if ui.boton_apretado(aj["boton_tdah"], evento):
        ACC["tdah"] = not ACC["tdah"]
        nucleo.guardar_configuracion()
    elif ui.boton_apretado(aj["boton_volver"], evento):
        IR_A["menu"]()
    elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
        IR_A["menu"]()


def dibujar_ajustes():
    ui.dibujar_fondo(pantalla, "menu")
    aj = ESTADO["ajustes"]
    ui.dibujar_texto(pantalla, "AJUSTES", "titulo", ui.BLANCO, ui.ANCHO // 2, 90, centrado=True)
    ui.dibujar_texto(pantalla, "Accesibilidad - se guarda en configuracion.json", "chica", ui.GRIS_CLARO,
                     ui.ANCHO // 2, 150, centrado=True)
    ui.dibujar_texto(pantalla, "MODO DINAMICO (TDA/H)", "boton", ui.AMARILLO, 140, 300)
    ui.dibujar_texto(pantalla, "Preguntas de 15 segundos, pausas cada 4 preguntas,", "chica", ui.GRIS_CLARO, 140, 345)
    ui.dibujar_texto(pantalla, "feedback inmediato y mensajes motivadores.", "chica", ui.GRIS_CLARO, 140, 370)

    # el texto y color del boton sale del estado actual de la configuracion
    aj["boton_tdah"]["texto"] = "ACTIVADO" if ACC["tdah"] else "DESACTIVADO"
    aj["boton_tdah"]["color"] = (46, 160, 67) if ACC["tdah"] else (75, 85, 90)

    pos_mouse = pygame.mouse.get_pos()
    ui.dibujar_boton(pantalla, aj["boton_tdah"], pos_mouse)
    ui.dibujar_boton(pantalla, aj["boton_volver"], pos_mouse)


IR_A["ajustes"] = ir_a_ajustes
