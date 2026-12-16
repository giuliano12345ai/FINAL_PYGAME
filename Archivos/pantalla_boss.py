# pantalla_boss.py
# JEFES (boss.py grafico): el dibujo ASCII del jefe + su pregunta.
# Ganar da un boost por pregunta; perder descuenta el 25% del puntaje.

import random
import pygame
import nucleo
import interfaz_pygame as ui
import partida
from nucleo import pantalla, ESTADO, IR_A
from datos import enunciados_boss, respuestas
from boss import matchear_boss, extraer_boost


def clave_del_jefe(jefe_dict):
    # busca que clave tiene este jefe dentro del diccionario de jefes
    for clave in enunciados_boss:
        if enunciados_boss[clave] is jefe_dict:
            return clave
    return "dr_insano"


def arte_jefe(jefe_dict):
    # pasa el dibujo ascii del jefe a lineas limpias, sin codigos de color
    lineas = ui.quitar_ansi(jefe_dict["dibujo"]).split("\n")
    return [linea.rstrip() for linea in lineas if linea.strip() not in ("", '"')]


def ir_a_boss():
    # elige el jefe y arma su pregunta con los botones
    jefe_dict = matchear_boss(enunciados_boss)     # funcion original de boss.py
    pregunta = random.choice(jefe_dict["preguntas"])
    botones = []
    y = 300
    for j, opcion in enumerate(pregunta["opciones"]):
        texto = f"{respuestas[j].upper()} - {opcion}"
        botones.append(ui.crear_boton(640, y, 560, 74, texto, ui.COLORES_OPCIONES[j]))
        y += 95
    ESTADO["pantalla"] = "boss"
    ESTADO["boss"] = {
        "dict": jefe_dict,
        "clave": clave_del_jefe(jefe_dict),
        "pregunta": pregunta,
        "botones": botones,
        "resultado": None,      # lineas del cartel final
    }
    ui.sonar("boss")


def resolver_boss(opcion_elegida):
    # si acertas te queda el boost activo, si no perdes el 25% del puntaje
    b = ESTADO["boss"]
    p = ESTADO["partida"]
    nombre_jefe = ui.quitar_emojis(b["dict"]["nombre"])
    if opcion_elegida == b["pregunta"]["respuesta_correcta"]:
        p["jefe"] = b["clave"]
        boost = extraer_boost(b["clave"])
        b["resultado"] = [("¡EXCELENTE!", ui.VERDE_OK),
                          (f"Obtenes un boost de +{boost}% por pregunta!", ui.VERDE_OK),
                          ("El boost dura hasta que falles una pregunta.", ui.GRIS_CLARO),
                          ("(click para continuar)", ui.GRIS_CLARO)]
        ui.sonar("ganar")
    else:
        p["jefe"] = ""
        p["puntaje"] -= p["puntaje"] * 0.25      # perdes el 25% del puntaje acumulado
        b["resultado"] = [("RESPUESTA INCORRECTA JAJAJAJA!", ui.ROJO_MAL),
                          (f"{nombre_jefe} se rie de vos...", ui.ROJO_MAL),
                          ("Acabas de perder el 25% del puntaje sumado", ui.AMARILLO),
                          ("(click para continuar)", ui.GRIS_CLARO)]
        ui.sonar("incorrecto")


def eventos_boss(evento):
    # con el resultado en pantalla, un click vuelve al juego
    b = ESTADO["boss"]
    if b["resultado"] is not None:
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            ESTADO["pantalla"] = "juego"
            partida.avanzar_pregunta()
        return
    for j, boton in enumerate(b["botones"]):
        if ui.boton_apretado(boton, evento):
            resolver_boss(b["pregunta"]["opciones"][j])
            return


def dibujar_boss():
    ui.dibujar_fondo(pantalla, "juego")
    b = ESTADO["boss"]
    jefe_dict = b["dict"]
    nombre_jefe = ui.quitar_emojis(jefe_dict["nombre"])
    color_jefe = ui.VERDE_OK if b["clave"] == "jefe_gonza" else ui.ROJO_MAL

    ui.dibujar_texto(pantalla, f"AHORA ME TOCA A MI !! - {nombre_jefe.upper()}", "titulo", color_jefe,
                     ui.ANCHO // 2, 60, centrado=True)
    ui.dibujar_texto(pantalla, f"Experto en: {jefe_dict['categoria']}", "texto", ui.CELESTE,
                     ui.ANCHO // 2, 125, centrado=True)
    ui.dibujar_parrafo(pantalla, b["pregunta"]["enunciado"].replace("**", ""), "texto",
                       ui.BLANCO, ui.ANCHO // 2, 170, 1000, centrado=True)

    # la cara ASCII del jefe a la izquierda y las opciones a la derecha
    y = 280
    for linea in arte_jefe(jefe_dict):
        ui.dibujar_texto(pantalla, linea, "mono", color_jefe, 110, y)
        y += 26

    if b["resultado"] is None:
        pos_mouse = pygame.mouse.get_pos()
        for boton in b["botones"]:
            ui.dibujar_boton(pantalla, boton, pos_mouse)
    else:
        y = 300
        for texto, color in b["resultado"]:
            ui.dibujar_texto(pantalla, texto, "subtitulo", color, 900, y, centrado=True)
            y += 70


IR_A["boss"] = ir_a_boss
