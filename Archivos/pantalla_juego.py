# pantalla_juego.py
# DIBUJO Y EVENTOS de la pantalla del juego (HUD, pregunta, opciones, feedback).
# Las reglas de la partida estan en partida.py (separacion logica / presentacion).

import pygame
import nucleo
import interfaz_pygame as ui
import partida
from nucleo import pantalla, ESTADO, ACC, tiempo_limite
from datos import respuestas
from boss import extraer_boost


def eventos_juego(evento):
    # se responde con click en un boton o con las teclas a, b, c, d
    p = ESTADO["partida"]
    fb = p["feedback"]
    if fb is not None:
        # con un cartel "click para continuar" esperamos el click
        if fb["hasta"] is None and evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            fb["hasta"] = 0
            partida.procesar_feedback()
        return

    if ESTADO["dificultad"] != "Experto":
        for j, boton in enumerate(p["botones_opciones"]):
            if ui.boton_apretado(boton, evento):
                partida.responder(respuestas[j])
                return
        # tambien se puede responder con las teclas a, b, c, d (eventos de teclado)
        if evento.type == pygame.KEYDOWN:
            teclas = {pygame.K_a: "a", pygame.K_b: "b", pygame.K_c: "c", pygame.K_d: "d"}
            if evento.key in teclas:
                partida.responder(teclas[evento.key])
    else:
        if ui.manejar_entrada(p["entrada"], evento):
            partida.responder(p["entrada"]["texto"])
            return
        if ui.boton_apretado(p["boton_responder"], evento):
            partida.responder(p["entrada"]["texto"])


def dibujar_hud_juego():
    # parte de arriba: tematica, numero de pregunta, puntaje, racha y el timer
    p = ESTADO["partida"]
    ui.dibujar_texto(pantalla, f"{ESTADO['tematica']}  |  {ESTADO['dificultad']}", "chica", ui.GRIS_CLARO, 30, 20)
    ui.dibujar_texto(pantalla, f"Pregunta {p['indice'] + 1}/{len(p['preguntas'])}", "texto", ui.BLANCO, 30, 55)
    ui.dibujar_texto(pantalla, f"Puntaje: {p['puntaje']:.2f}", "texto", ui.AMARILLO, 1020, 20)
    ui.dibujar_texto(pantalla, f"Racha: {p['seguidas']}", "texto", ui.CELESTE, 1020, 60)
    if p["jefe"] != "":
        ui.dibujar_texto(pantalla, f"BOOST +{extraer_boost(p['jefe'])}% ACTIVO", "texto", ui.VERDE_OK, 1020, 100)

    # temporizador visible: barra que se achica (animacion basica + movimiento en X)
    if p["feedback"] is None:
        limite = tiempo_limite()
        pasado = (pygame.time.get_ticks() - p["t_pregunta"]) / 1000
        restante = max(0, limite - pasado)
        proporcion = restante / limite
        barra_fondo = pygame.Rect(390, 30, 500, 28)
        pygame.draw.rect(pantalla, (20, 25, 22), barra_fondo, border_radius=12)
        if proporcion > 0:
            color_barra = ui.VERDE_OK if proporcion > 0.5 else (ui.AMARILLO if proporcion > 0.2 else ui.ROJO_MAL)
            pygame.draw.rect(pantalla, color_barra, pygame.Rect(392, 32, int(496 * proporcion), 24), border_radius=10)
        ui.dibujar_texto(pantalla, f"{restante:.0f}s", "texto", ui.BLANCO, 905, 28)


def dibujar_juego():
    # pantalla de la pregunta: enunciado + opciones (o caja de texto en experto)
    ui.dibujar_fondo(pantalla, "juego")
    p = ESTADO["partida"]
    dibujar_hud_juego()

    # mientras hay feedback se muestra solo el cartel (feedback inmediato y claro)
    if p["feedback"] is not None:
        y = ui.ALTO // 2 - 35 * len(p["feedback"]["lineas"])
        for texto, color in p["feedback"]["lineas"]:
            ui.dibujar_texto(pantalla, texto, "subtitulo", color, ui.ANCHO // 2, y, centrado=True)
            y += 70
        return

    pregunta = partida.pregunta_actual()
    ui.dibujar_texto(pantalla, "¡¡¡ COMPLETA LA FRASE !!!", "titulo", ui.BLANCO, ui.ANCHO // 2, 170, centrado=True)
    ui.dibujar_parrafo(pantalla, f'" {pregunta["enunciado"]} "', "texto", ui.AMARILLO,
                       ui.ANCHO // 2, 260, 1000, centrado=True)

    pos_mouse = pygame.mouse.get_pos()
    if ESTADO["dificultad"] != "Experto":
        for boton in p["botones_opciones"]:
            ui.dibujar_boton(pantalla, boton, pos_mouse)
    else:
        ui.dibujar_texto(pantalla, "Recorda: escribi la respuesta exacta, sin opciones multiples.",
                         "texto", ui.CELESTE, ui.ANCHO // 2, 500, centrado=True)
        ui.dibujar_caja_entrada(pantalla, p["entrada"])
        ui.dibujar_boton(pantalla, p["boton_responder"], pos_mouse)
