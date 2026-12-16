# la pantalla de inicio: la tabla de usuarios y despues la contraseña

import pygame
import nucleo
import interfaz_pygame as ui
from nucleo import pantalla, ESTADO, IR_A, leer_usuarios, cerrar_juego
from inicio_sesion import contraseña_tachada


# prepara la pantalla de inicio: la tabla con todos los usuarios
def ir_a_login():
    ESTADO["pantalla"] = "login"
    ESTADO["login"] = {
        "datos": leer_usuarios(),
        "filas": [],
        "boton_salir": ui.crear_boton(530, 630, 220, 60, "SALIR", (214, 69, 48)),
        "aviso": "",
    }


# si clickeas una fila elegis ese usuario, si tocas salir se cierra el juego
def eventos_login(evento):
    lg = ESTADO["login"]
    if ui.boton_apretado(lg["boton_salir"], evento):
        cerrar_juego()
    if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
        for rect, clave in lg["filas"]:
            if rect.collidepoint(evento.pos):
                usuario = lg["datos"][clave]
                if usuario["nombre"] != "":
                    ui.sonar("click")
                    ir_a_contra(usuario)
                return


# dibuja la tabla de usuarios con nombre, puntaje maximo y winrate
def dibujar_login():
    ui.dibujar_fondo(pantalla, "menu")
    lg = ESTADO["login"]
    ui.dibujar_texto(pantalla, "DESAFIO MENTAL", "titulo", ui.ROJO_TITULO, ui.ANCHO // 2, 70, centrado=True)
    ui.dibujar_texto(pantalla, "Hace click en un usuario para iniciar sesion", "texto", ui.AMARILLO,
                     ui.ANCHO // 2, 140, centrado=True)

    for texto, x in (("Usuario", 200), ("Nombre", 420), ("Puntaje Max", 680), ("Winrate", 950)):
        ui.dibujar_texto(pantalla, texto, "boton", ui.VERDE_OK, x, 185)

    lg["filas"] = []
    pos_mouse = pygame.mouse.get_pos()
    y = 245
    for clave in lg["datos"]:
        usuario = lg["datos"][clave]
        fila = pygame.Rect(160, y, 960, 50)
        lg["filas"].append((fila, clave))
        con_nombre = usuario["nombre"] != ""
        if con_nombre and fila.collidepoint(pos_mouse):
            pygame.draw.rect(pantalla, (25, 90, 75), fila, border_radius=6)
        color = ui.CELESTE if con_nombre else (110, 120, 115)
        nombre = usuario["nombre"] if con_nombre else "disponible"
        ui.dibujar_texto(pantalla, clave, "chica", color, 200, y + 14)
        ui.dibujar_texto(pantalla, nombre, "texto", color, 420, y + 10)
        ui.dibujar_texto(pantalla, str(round(usuario["puntaje_max"], 2)), "texto", color, 680, y + 10)
        ui.dibujar_texto(pantalla, f"{usuario['porcentaje_winrate']}%", "texto", color, 950, y + 10)
        y += 55

    if lg["aviso"] != "":
        ui.dibujar_texto(pantalla, lg["aviso"], "texto", ui.AMARILLO, ui.ANCHO // 2, 595, centrado=True)
    ui.dibujar_boton(pantalla, lg["boton_salir"], pos_mouse)


# prepara la pantalla para escribir la contraseña del usuario que elegiste
def ir_a_contra(usuario):
    ESTADO["pantalla"] = "contra"
    ESTADO["contra"] = {
        "usuario": usuario,
        "entrada": ui.crear_entrada(440, 360, 400, 56, oculta=True),
        "intentos": 3,
        "aviso": "",
        "boton_entrar": ui.crear_boton(440, 450, 190, 60, "ENTRAR", (46, 160, 67)),
        "boton_volver": ui.crear_boton(650, 450, 190, 60, "VOLVER"),
    }
    ESTADO["contra"]["entrada"]["activa"] = True


# compara lo que escribiste con la contraseña de verdad, tenes 3 intentos
def probar_contra():
    ct = ESTADO["contra"]
    if ct["entrada"]["texto"] == ct["usuario"]["contra"]:
        ESTADO["jugador"] = ct["usuario"]["nombre"]
        ui.sonar("ganar")
        IR_A["menu"]()
    else:
        ct["intentos"] -= 1
        ui.sonar("incorrecto")
        ct["entrada"]["texto"] = ""
        if ct["intentos"] <= 0:
            ir_a_login()
            ESTADO["login"]["aviso"] = "Te quedaste sin intentos..."
        else:
            ct["aviso"] = f"Incorrecta. Te quedan {ct['intentos']} intentos."


# enter o el boton prueban la contraseña, con escape volves al login
def eventos_contra(evento):
    ct = ESTADO["contra"]
    if ui.manejar_entrada(ct["entrada"], evento):
        probar_contra()
        return
    if ui.boton_apretado(ct["boton_entrar"], evento):
        probar_contra()
    elif ui.boton_apretado(ct["boton_volver"], evento):
        ir_a_login()
    elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
        ir_a_login()


# dibuja la pantalla de contraseña, con la pista y la caja para escribir
def dibujar_contra():
    ui.dibujar_fondo(pantalla, "menu")
    ct = ESTADO["contra"]
    ui.dibujar_texto(pantalla, "INICIAR SESION", "titulo", ui.BLANCO, ui.ANCHO // 2, 120, centrado=True)
    ui.dibujar_texto(pantalla, f"Usuario: {ct['usuario']['nombre']}", "subtitulo", ui.AMARILLO,
                     ui.ANCHO // 2, 230, centrado=True)
    pista = contraseña_tachada(ct["usuario"]["contra"])
    ui.dibujar_texto(pantalla, f"Contraseña (oculta): {pista}", "texto", ui.GRIS_CLARO,
                     ui.ANCHO // 2, 300, centrado=True)
    ui.dibujar_caja_entrada(pantalla, ct["entrada"])
    if ct["aviso"] != "":
        ui.dibujar_texto(pantalla, ct["aviso"], "texto", ui.ROJO_MAL, ui.ANCHO // 2, 560, centrado=True)
    pos_mouse = pygame.mouse.get_pos()
    ui.dibujar_boton(pantalla, ct["boton_entrar"], pos_mouse)
    ui.dibujar_boton(pantalla, ct["boton_volver"], pos_mouse)


IR_A["login"] = ir_a_login
