# pantalla_resultados.py
# RESULTADOS de la partida. Guarda las estadisticas con la MISMA funcion
# que usa la version de consola (calcular_y_guardar_estadisticas).

import time
import pygame
import nucleo
import interfaz_pygame as ui
from nucleo import pantalla, ESTADO, IR_A, leer_usuarios
from funciones_minimas import calcular_y_guardar_estadisticas


def mensaje_final(puntaje):
    # mensajes personalizados segun el documento de diseño
    if puntaje <= 3:
        return "Medio flojo..."
    elif puntaje <= 6:
        return "Nada mal..."
    elif puntaje <= 10:
        return "Bien..."
    elif puntaje < 35:
        return "Excelente Conocimiento"
    else:
        return "Sos dios"


def ir_a_resultados():
    # calcula los numeros finales y guarda las estadisticas en el json
    p = ESTADO["partida"]
    tiempo = time.time() - p["inicio"]
    total = len(p["preguntas"])
    calcular_y_guardar_estadisticas(p["puntaje"], p["aciertos"], total, ESTADO["jugador"])
    puntaje_max = 0
    datos = leer_usuarios()
    for clave in datos:
        if datos[clave]["nombre"] == ESTADO["jugador"]:
            puntaje_max = datos[clave]["puntaje_max"]
    # set por comprension: las categorias jugadas, sin repetidos
    categorias = {pregunta["categoria"] for pregunta in p["preguntas"]}
    ESTADO["pantalla"] = "resultados"
    ESTADO["resultados"] = {
        "puntaje": p["puntaje"],
        "aciertos": p["aciertos"],
        "errores": total - p["aciertos"],
        "tiempo_promedio": tiempo / total,
        "puntaje_max": puntaje_max,
        "categorias": categorias,
        "boton_volver": ui.crear_boton(880, 610, 300, 64, "VOLVER AL MENU", (46, 160, 67)),
    }
    ui.sonar("ganar")


def eventos_resultados(evento):
    if ui.boton_apretado(ESTADO["resultados"]["boton_volver"], evento):
        IR_A["menu"]()
    elif evento.type == pygame.KEYDOWN and evento.key in (pygame.K_ESCAPE, pygame.K_RETURN):
        IR_A["menu"]()


def dibujar_resultados():
    # muestra el resumen de la partida, una fila por dato
    ui.dibujar_fondo(pantalla, "menu")
    r = ESTADO["resultados"]
    ui.dibujar_texto(pantalla, "TUS RESULTADOS", "titulo", ui.AMARILLO, ui.ANCHO // 2, 100, centrado=True)

    lineas = (
        ("PUNTUACION", f"{r['puntaje']:.2f}"),
        ("ACIERTOS", str(r["aciertos"])),
        ("ERRORES", str(r["errores"])),
        ("TIEMPO PROMEDIO", f"{r['tiempo_promedio']:.1f} seg por pregunta"),
        ("MEJOR PUNTUACION", str(round(r["puntaje_max"], 2))),
        ("CATEGORIAS JUGADAS", ", ".join(sorted(r["categorias"]))),
    )
    y = 200
    for etiqueta, valor in lineas:
        ui.dibujar_texto(pantalla, f"{etiqueta} :", "subtitulo", ui.BLANCO, 220, y)
        ui.dibujar_texto(pantalla, valor, "subtitulo", ui.AMARILLO, 700, y)
        y += 68

    ui.dibujar_texto(pantalla, mensaje_final(r["puntaje"]), "subtitulo", ui.CELESTE, 220, 615)
    ui.dibujar_boton(pantalla, r["boton_volver"], pygame.mouse.get_pos())


IR_A["resultados"] = ir_a_resultados
