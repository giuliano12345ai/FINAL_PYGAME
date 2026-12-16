# partida.py
# REGLAS Y ESTADO de la partida (replica de iniciar_juego / manejar_pregunta
# de la consola, pero sin input/print). El dibujo esta en pantalla_juego.py.

import time
import random
import pygame
import nucleo
import interfaz_pygame as ui
from nucleo import ESTADO, IR_A, ACC, CANTIDAD_PREGUNTAS, tiempo_limite, duracion_feedback

# --- logica ya existente del juego de consola ---
from datos import enunciados_boss, respuestas
from funciones import matchear_tematica, aplicar_boost_jefe
from funciones_minimas import calcular_puntaje
from boss import extraer_boost

MENSAJES_MOTIVADORES = ("¡Segui asi, imparable!", "¡Que maquina!", "¡Excelente, no aflojes!")
MENSAJES_ANIMO = ("¡La proxima la sacas!", "¡Vamos que se puede!")


def ir_a_juego():
    # arma una partida nueva: mezcla las preguntas y resetea todo
    tematica_csv = matchear_tematica(ESTADO["tematica"])
    random.shuffle(tematica_csv)     # igual que en consola
    ESTADO["pantalla"] = "juego"
    ESTADO["partida"] = {
        "preguntas": tematica_csv[:CANTIDAD_PREGUNTAS],
        "indice": 0,
        "puntaje": 0.0,
        "aciertos": 0,
        "seguidas": 0,
        "jefe": "",                      # clave del jefe vencido ("dr_insano" / "jefe_gonza")
        "inicio": time.time(),
        "t_pregunta": pygame.time.get_ticks(),
        "feedback": None,                # {"lineas": [(texto,color)], "hasta": ms o None, "luego": str}
        "entrada": ui.crear_entrada(340, 560, 460, 56),
        "boton_responder": ui.crear_boton(820, 558, 190, 60, "RESPONDER", (46, 160, 67)),
        "botones_opciones": [],
    }
    armar_botones_opciones()
    ESTADO["partida"]["entrada"]["activa"] = True


def pregunta_actual():
    # la pregunta que toca segun el indice
    p = ESTADO["partida"]
    return p["preguntas"][p["indice"]]


def armar_botones_opciones():
    # un boton por opcion; en experto no hay botones, se escribe
    p = ESTADO["partida"]
    p["botones_opciones"] = []
    if ESTADO["dificultad"] == "Experto":
        return
    pregunta = pregunta_actual()
    posiciones = ((120, 440), (660, 440), (120, 545), (660, 545))
    for j in range(len(respuestas)):
        x, y = posiciones[j]
        texto = f"{respuestas[j].upper()} - {pregunta['opciones'][j]}"
        p["botones_opciones"].append(ui.crear_boton(x, y, 500, 74, texto, ui.COLORES_OPCIONES[j]))


def letra_correcta(pregunta):
    # misma logica que printear_respuestas: busca que letra tiene la respuesta correcta
    for j in range(len(respuestas)):
        if pregunta["opciones"][j] == pregunta["respuesta_correcta"]:
            return respuestas[j]
    return ""


def responder(eleccion):
    # replica de preguntar_por_respuesta + aplicar_boost_jefe, sin input/print
    p = ESTADO["partida"]
    pregunta = pregunta_actual()
    dificultad = ESTADO["dificultad"]
    puntos = pregunta["puntos"]
    lineas = []

    if dificultad != "Experto":
        acerto = (eleccion == letra_correcta(pregunta))
        if acerto:
            puntaje_ganado = calcular_puntaje(dificultad, pregunta)
            lineas.append(("¡Correcto!", ui.VERDE_OK))
            if ACC["tdah"]:
                lineas.append((random.choice(MENSAJES_MOTIVADORES), ui.CELESTE))
        else:
            puntaje_ganado = -(puntos - 1)
            if eleccion == "tiempo":
                lineas.append(("¡Se acabo el tiempo!", ui.ROJO_MAL))
            if dificultad == "Facil":
                letra = letra_correcta(pregunta)
                lineas.append(("Incorrecto. La respuesta correcta era:", ui.ROJO_MAL))
                lineas.append((f"({letra}) {pregunta['respuesta_correcta']}", ui.ROJO_MAL))
            else:
                lineas.append(("Incorrecto.", ui.ROJO_MAL))
            if ACC["tdah"]:
                lineas.append((random.choice(MENSAJES_ANIMO), ui.CELESTE))
    else:
        # Experto: se escribe la respuesta y no se avisa si estuvo bien o mal (como dice el diseño)
        acerto = (eleccion.strip().lower() == pregunta["respuesta_correcta"].strip().lower())
        puntaje_ganado = puntos * 5 if acerto else -(puntos - 1)
        lineas.append(("Siguiente...", ui.AMARILLO))

    # boost del jefe activo (funcion original de funciones.py)
    if p["jefe"] != "":
        boost = extraer_boost(p["jefe"])
        puntaje_ganado = aplicar_boost_jefe(p["jefe"], puntaje_ganado, p["puntaje"])
        if acerto and dificultad != "Experto":
            nombre_jefe = ui.quitar_emojis(enunciados_boss[p["jefe"]]["nombre"])
            lineas.append((f"Sumando el boost del {boost}% por vencer al {nombre_jefe}", ui.CELESTE))

    p["puntaje"] += puntaje_ganado
    if acerto:
        p["aciertos"] += 1
        p["seguidas"] += 1
        ui.sonar("correcto")
    else:
        p["seguidas"] = 0
        p["jefe"] = ""     # el boost se pierde al fallar
        ui.sonar("incorrecto")

    # que pasa despues del cartelito (misma logica de rachas que manejar_pregunta)
    luego = "avanzar"
    if p["seguidas"] == 2:
        luego = "anuncio"
    elif p["seguidas"] == 3:
        p["seguidas"] = 0
        luego = "boss"
    elif ACC["tdah"] and (p["indice"] + 1) % 4 == 0 and p["indice"] + 1 < len(p["preguntas"]):
        luego = "pausa"    # modo dinamico: bloques cortos con pausas
    p["feedback"] = {"lineas": lineas, "hasta": pygame.time.get_ticks() + duracion_feedback(), "luego": luego}


def avanzar_pregunta():
    # pasa a la siguiente pregunta, o a resultados si ya no quedan
    p = ESTADO["partida"]
    p["feedback"] = None
    p["indice"] += 1
    if p["indice"] >= len(p["preguntas"]):
        IR_A["resultados"]()
        return
    p["t_pregunta"] = pygame.time.get_ticks()
    p["entrada"]["texto"] = ""
    p["entrada"]["activa"] = True
    armar_botones_opciones()


def procesar_feedback():
    # cuando termina el cartelito de feedback decide a donde ir
    p = ESTADO["partida"]
    fb = p["feedback"]
    if fb is None or fb["hasta"] is None or pygame.time.get_ticks() < fb["hasta"]:
        return
    if fb["luego"] == "avanzar":
        avanzar_pregunta()
    elif fb["luego"] == "anuncio":
        ui.sonar("boss")
        p["feedback"] = {"lineas": [("* se escucha de fondo *", ui.GRIS_CLARO),
                                    ("HMM interesante... solo una mas para conocernos..", ui.ROJO_MAL),
                                    ("(click para continuar)", ui.GRIS_CLARO)],
                         "hasta": None, "luego": "avanzar"}
    elif fb["luego"] == "pausa":
        respondidas = p["indice"] + 1
        p["feedback"] = {"lineas": [("PAUSA", ui.CELESTE),
                                    (f"Vas {respondidas} de {len(p['preguntas'])} preguntas. Respira un segundo.", ui.BLANCO),
                                    ("(click para seguir)", ui.GRIS_CLARO)],
                         "hasta": None, "luego": "avanzar"}
    elif fb["luego"] == "boss":
        IR_A["boss"]()


def actualizar_juego():
    # corre en cada vuelta del bucle: cierra el feedback o corta por tiempo
    p = ESTADO["partida"]
    if p["feedback"] is not None:
        procesar_feedback()
        return
    # tiempo agotado = respuesta incorrecta
    pasado = (pygame.time.get_ticks() - p["t_pregunta"]) / 1000
    if pasado >= tiempo_limite():
        responder("tiempo")


IR_A["juego"] = ir_a_juego
