# pantalla_estadisticas.py
# ESTADISTICAS del jugador logueado (los mismos datos que la version de consola).

import pygame
import nucleo
import interfaz_pygame as ui
from nucleo import pantalla, ESTADO, IR_A, leer_usuarios


def ir_a_estadisticas():
    # busca al jugador logueado dentro del json de usuarios
    datos = leer_usuarios()
    usuario = None
    for clave in datos:
        if datos[clave]["nombre"] == ESTADO["jugador"]:
            usuario = datos[clave]
    ESTADO["pantalla"] = "estadisticas"
    ESTADO["estadisticas"] = {
        "usuario": usuario,
        "boton_volver": ui.crear_boton(530, 630, 220, 56, "VOLVER", (214, 69, 48)),
    }


def eventos_estadisticas(evento):
    if ui.boton_apretado(ESTADO["estadisticas"]["boton_volver"], evento):
        IR_A["menu"]()
    elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
        IR_A["menu"]()


def dibujar_estadisticas():
    # muestra todas las stats guardadas del jugador, una por fila
    ui.dibujar_fondo(pantalla, "menu")
    st = ESTADO["estadisticas"]
    usuario = st["usuario"]
    ui.dibujar_texto(pantalla, "ESTADISTICAS", "titulo", ui.AMARILLO, ui.ANCHO // 2, 80, centrado=True)
    if usuario is None:
        ui.dibujar_texto(pantalla, "No se encontro el usuario...", "texto", ui.ROJO_MAL,
                         ui.ANCHO // 2, 300, centrado=True)
    else:
        ui.dibujar_texto(pantalla, f"Stats de {usuario['nombre']}  -  maestria: {ui.quitar_emojis(usuario['rango'])}",
                         "subtitulo", ui.CELESTE, ui.ANCHO // 2, 160, centrado=True)
        lineas = (
            ("Ultimo puntaje", usuario["ultimo_puntaje"]),
            ("Respuestas correctas", usuario["total_respuestas_correctas"]),
            ("Puntaje acumulado", round(usuario["total_puntaje_acumulado"], 2)),
            ("Veces jugadas", usuario["total_de_veces_jugadas"]),
            ("Aciertos en total", usuario["total_aciertos"]),
            ("Errores en total", usuario["total_errores"]),
            ("Maxima puntuacion", usuario["puntaje_max"]),
            ("Porcentaje de winrate", f"{usuario['porcentaje_winrate']}%"),
        )
        y = 225
        for etiqueta, valor in lineas:
            ui.dibujar_texto(pantalla, f"{etiqueta.upper()} :", "boton", ui.BLANCO, 320, y)
            ui.dibujar_texto(pantalla, str(valor), "boton", ui.AMARILLO, 780, y)
            y += 48
    ui.dibujar_boton(pantalla, st["boton_volver"], pygame.mouse.get_pos())


IR_A["estadisticas"] = ir_a_estadisticas
