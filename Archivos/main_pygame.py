# main_pygame.py
# BUCLE PRINCIPAL de la version grafica (Sprint 5 - Pygame). Se abre con main.py
# Junta todas las pantallas en MANEJADORES: cada una tiene su funcion de
# eventos y su funcion de dibujo.

import pygame
import nucleo
from nucleo import ESTADO, reloj, cerrar_juego
import partida
import pantalla_login
import pantalla_menu
import pantalla_estadisticas
import pantalla_ajustes
import pantalla_seleccion
import pantalla_juego
import pantalla_boss
import pantalla_resultados

MANEJADORES = {
    "login": (pantalla_login.eventos_login, pantalla_login.dibujar_login),
    "contra": (pantalla_login.eventos_contra, pantalla_login.dibujar_contra),
    "menu": (pantalla_menu.eventos_menu, pantalla_menu.dibujar_menu),
    "estadisticas": (pantalla_estadisticas.eventos_estadisticas, pantalla_estadisticas.dibujar_estadisticas),
    "ajustes": (pantalla_ajustes.eventos_ajustes, pantalla_ajustes.dibujar_ajustes),
    "seleccion": (pantalla_seleccion.eventos_seleccion, pantalla_seleccion.dibujar_seleccion),
    "juego": (pantalla_juego.eventos_juego, pantalla_juego.dibujar_juego),
    "boss": (pantalla_boss.eventos_boss, pantalla_boss.dibujar_boss),
    "resultados": (pantalla_resultados.eventos_resultados, pantalla_resultados.dibujar_resultados),
}


def main():
    # bucle principal: eventos -> actualizar -> dibujar, 60 veces por segundo
    pantalla_login.ir_a_login()
    while True:
        manejar_eventos, _ = MANEJADORES[ESTADO["pantalla"]]
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                cerrar_juego()
            manejar_eventos(evento)
            # por si la pantalla cambio en medio de los eventos
            manejar_eventos, _ = MANEJADORES[ESTADO["pantalla"]]

        if ESTADO["pantalla"] == "juego":
            partida.actualizar_juego()

        _, dibujar = MANEJADORES[ESTADO["pantalla"]]
        dibujar()
        pygame.display.flip()
        reloj.tick(60)


if __name__ == "__main__":
    main()
