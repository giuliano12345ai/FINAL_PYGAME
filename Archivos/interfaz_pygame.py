# la caja de herramientas visual: fuentes, fondos, sonidos, textos, botones y cajas de texto

import pygame
import array
import re

ANCHO, ALTO = 1280, 720

ROJO_TITULO = (205, 25, 30)
BLANCO = (245, 245, 245)
GRIS_CLARO = (200, 200, 205)
AMARILLO = (255, 205, 40)
VERDE_OK = (60, 200, 90)
ROJO_MAL = (230, 60, 50)
CELESTE = (90, 200, 230)
FONDO_MENU = (10, 45, 35)
FONDO_JUEGO = (16, 28, 42)

COLORES_OPCIONES = [(214, 69, 48), (26, 122, 120), (46, 160, 67), (36, 98, 190)]

FUENTES = {}
SONIDOS = {}
FONDOS = {}


# abre la ventana del juego y deja todo listo: fuentes, fondos y sonidos
def iniciar_ventana():
    try:
        pygame.mixer.pre_init(22050, -16, 1, 512)
    except pygame.error:
        pass
    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("DESAFIO MENTAL")
    cargar_fuentes()
    cargar_fondos()
    cargar_sonidos()
    return pantalla


# carga las imagenes de fondo y les pone un velo oscuro para que el texto se lea bien
def cargar_fondos():
    rutas = {"menu": "Imagenes/fondo_menu.png", "juego": "Imagenes/fondo_juego.png"}
    for nombre, ruta in rutas.items():
        try:
            imagen = pygame.image.load(ruta)
            fondo = pygame.transform.scale(imagen, (ANCHO, ALTO))
            velo = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
            velo.fill((0, 0, 10, 120))
            fondo.blit(velo, (0, 0))
            FONDOS[nombre] = fondo
        except (pygame.error, FileNotFoundError):
            FONDOS[nombre] = None


# pinta el fondo: la imagen si cargo bien, y si no un color liso
def dibujar_fondo(pantalla, nombre):
    if FONDOS.get(nombre) is not None:
        pantalla.blit(FONDOS[nombre], (0, 0))
    else:
        pantalla.fill(FONDO_MENU if nombre == "menu" else FONDO_JUEGO)


# carga las fuentes que usa el juego, cada una con su tamaño
def cargar_fuentes():
    FUENTES["titulo"] = pygame.font.SysFont("impact", 70)
    FUENTES["subtitulo"] = pygame.font.SysFont("impact", 46)
    FUENTES["boton"] = pygame.font.SysFont("impact", 32)
    FUENTES["texto"] = pygame.font.SysFont("verdana", 24)
    FUENTES["chica"] = pygame.font.SysFont("verdana", 18)
    FUENTES["mono"] = pygame.font.SysFont("consolas", 22, bold=True)


# fabrica un sonido cortito a partir de una frecuencia, sin necesitar archivos de audio
def _crear_tono(frecuencia, duracion):
    sr = 22050
    n = int(sr * duracion)
    datos = array.array("h")
    periodo = sr / frecuencia
    for i in range(n):
        onda = 1 if (i % periodo) < periodo / 2 else -1
        apagado = min(1.0, (n - i) / (0.25 * n))
        datos.append(int(9000 * onda * apagado))
    return pygame.mixer.Sound(buffer=datos.tobytes())


# arma los sonidos del juego: click, correcto, incorrecto, jefe y ganar
def cargar_sonidos():
    try:
        if pygame.mixer.get_init() is None:
            return
        SONIDOS["click"] = _crear_tono(650, 0.05)
        SONIDOS["correcto"] = _crear_tono(784, 0.15)
        SONIDOS["incorrecto"] = _crear_tono(180, 0.25)
        SONIDOS["boss"] = _crear_tono(110, 0.4)
        SONIDOS["ganar"] = _crear_tono(1046, 0.3)
    except pygame.error:
        pass


# hace sonar el sonido que le pidas, si esta cargado
def sonar(nombre):
    if nombre in SONIDOS:
        SONIDOS[nombre].play()


# le saca al texto los codigos de color de la consola, que en pygame se verian como basura
def quitar_ansi(texto):
    return re.sub(r"\x1b\[[0-9;]*m", "", texto)


# saca los emojis porque la fuente de pygame no sabe dibujarlos
def quitar_emojis(texto):
    return re.sub(r"[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍⌚⌛‼]", "", texto).strip()


# dibuja un texto donde le digas (centrado si queres)
def dibujar_texto(pantalla, texto, fuente, color, x, y, centrado=False):
    render = FUENTES[fuente].render(texto, True, color)
    rect = render.get_rect()
    if centrado:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    pantalla.blit(render, rect)
    return rect


# corta un texto largo en varias lineas para que no se vaya de la pantalla
def partir_texto(texto, fuente, ancho_max):
    lineas, actual = [], ""
    for palabra in texto.split():
        prueba = (actual + " " + palabra).strip()
        if FUENTES[fuente].size(prueba)[0] <= ancho_max:
            actual = prueba
        else:
            lineas.append(actual)
            actual = palabra
    if actual != "":
        lineas.append(actual)
    return lineas


# dibuja un texto largo, linea por linea
def dibujar_parrafo(pantalla, texto, fuente, color, x, y, ancho_max, centrado=False):
    alto_linea = FUENTES[fuente].get_height() + 8
    for i, linea in enumerate(partir_texto(texto, fuente, ancho_max)):
        dibujar_texto(pantalla, linea, fuente, color, x, y + i * alto_linea, centrado=centrado)


# arma un boton: un diccionario con su rectangulo, su texto y su color
def crear_boton(x, y, ancho, alto, texto, color=(26, 122, 120)):
    return {"rect": pygame.Rect(x, y, ancho, alto), "texto": texto, "color": color}


# dibuja el boton, y si el mouse esta encima lo aclara un poco
def dibujar_boton(pantalla, boton, pos_mouse):
    rect = boton["rect"]
    color = boton["color"]
    if rect.collidepoint(pos_mouse):
        color = tuple(min(255, c + 30) for c in color)
    pygame.draw.rect(pantalla, color, rect, border_radius=12)
    pygame.draw.rect(pantalla, (0, 0, 0), rect, width=3, border_radius=12)
    dibujar_texto(pantalla, boton["texto"], "boton", BLANCO, rect.centerx, rect.centery, centrado=True)


# devuelve True si hiciste click adentro de ese boton
def boton_apretado(boton, evento):
    if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
        if boton["rect"].collidepoint(evento.pos):
            sonar("click")
            return True
    return False


# arma una caja para escribir (si es oculta muestra asteriscos, para contraseñas)
def crear_entrada(x, y, ancho, alto, oculta=False):
    return {"rect": pygame.Rect(x, y, ancho, alto), "texto": "", "activa": False, "oculta": oculta}


# maneja lo que escribis en la caja: letras, borrar, y enter para confirmar
def manejar_entrada(entrada, evento):
    if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
        entrada["activa"] = entrada["rect"].collidepoint(evento.pos)
    if entrada["activa"]:
        if evento.type == pygame.TEXTINPUT and len(entrada["texto"]) < 30:
            entrada["texto"] += evento.text
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_BACKSPACE:
                entrada["texto"] = entrada["texto"][:-1]
            elif evento.key == pygame.K_RETURN:
                return True
    return False


# dibuja la caja de texto, con borde amarillo cuando esta activa
def dibujar_caja_entrada(pantalla, entrada):
    rect = entrada["rect"]
    pygame.draw.rect(pantalla, (18, 24, 22), rect, border_radius=8)
    color_borde = AMARILLO if entrada["activa"] else (90, 100, 95)
    pygame.draw.rect(pantalla, color_borde, rect, width=3, border_radius=8)
    texto = "*" * len(entrada["texto"]) if entrada["oculta"] else entrada["texto"]
    dibujar_texto(pantalla, texto, "texto", BLANCO, rect.x + 14, rect.centery - 15)
