"""
Crea el personaje Panda: hoja de sprites, archivo JSON y guía.

Ejecutar desde la carpeta raíz del proyecto:
    python3 plantilla_personaje/crear_panda.py

Genera:
  resources/graphics/panda.png            -> hoja de sprites (fondo transparente)
  source/data/player/panda.json           -> dónde está cada dibujo dentro del PNG
  plantilla_personaje/guia_panda.png      -> guía ampliada con el número de cada cuadro

Se dibuja mirando a la derecha; el juego crea la versión hacia la izquierda
con pg.transform.flip.
"""
import json
import os
import sys

os.environ.setdefault('PYGAME_HIDE_SUPPORT_PROMPT', '1')
import pygame as pg

NOMBRE = 'panda'
PNG = os.path.join('resources', 'graphics', NOMBRE + '.png')
JSON = os.path.join('source', 'data', 'player', NOMBRE + '.json')
GUIA = os.path.join('plantilla_personaje', 'guia_panda.png')

# Qué representa cada cuadro (índice 0 a 10). Lo usa el código de player.py.
SIGNIFICADO = {
    'pequeño': ['quieto', 'caminar 1', 'caminar 2', 'caminar 3', 'saltar',
                'frenar', 'morir', 'crecer (medio)', 'encoger', 'mástil 1', 'mástil 2'],
    'grande':  ['quieto', 'caminar 1', 'caminar 2', 'caminar 3', 'saltar',
                'frenar', 'lanzar fuego', 'agachado', 'encoger (medio)', 'mástil 1', 'mástil 2'],
}

# Tamaño (ancho, alto) de cada cuadro, igual que el Mario original
# para que las colisiones funcionen igual.
TAM_PEQUENO = [(16, 16)] * 7 + [(16, 24)] + [(16, 16)] * 3
TAM_GRANDE = [(16, 32)] * 7 + [(16, 22)] + [(16, 29)] * 3

# Filas de la hoja: (clave del JSON, tamaños, tipo, y donde empieza la fila)
FILAS = [
    ('right_small_normal', TAM_PEQUENO, 'pequeño', 0),
    ('right_big_normal',   TAM_GRANDE,  'grande',  34),
    ('right_big_fire',     TAM_GRANDE,  'grande',  68),
]
ANCHO_CELDA = 20   # 16 px de dibujo + 4 px de separación
ALTO_FILA = 32
HOJA = (11 * ANCHO_CELDA, 68 + ALTO_FILA)   # 220 x 100 píxeles

BLANCO = (245, 245, 245)
SOMBRA = (205, 205, 215)
OSCURO = (28, 28, 34)        # casi negro: el negro puro (0,0,0) es transparente en el juego
ROJIZO = (165, 55, 35)       # patas del panda de fuego
NARANJA = (250, 160, 50)     # bufanda del panda de fuego
CIELO = (92, 148, 252)       # color del cielo del juego, solo para la guía


def cuadros():
    """Devuelve (clave, índice, Rect) de cada cuadro, alineado abajo en su fila.
    x = número de cuadro * 20
    y = inicio de la fila + 32 - alto del cuadro
    """
    for clave, tamanos, _, y_fila in FILAS:
        for i, (w, h) in enumerate(tamanos):
            yield clave, i, pg.Rect(i * ANCHO_CELDA, y_fila + ALTO_FILA - h, w, h)


def dibujar_panda(hoja, clave, i, r):
    fuego = clave == 'right_big_fire'
    pequeno = clave == 'right_small_normal'
    patas = ROJIZO if fuego else OSCURO
    x, top, bot, h = r.x, r.top, r.bottom, r.h
    muerto = pequeno and i == 6

    # --- cabeza ---
    alto_cab = 9 if h <= 16 else (10 if h <= 24 else 12)
    cab = pg.Rect(x + 2, top + 1, 12, alto_cab)
    pg.draw.circle(hoja, patas, (x + 4, top + 2), 2)      # oreja trasera
    pg.draw.circle(hoja, patas, (x + 11, top + 2), 2)     # oreja delantera
    pg.draw.ellipse(hoja, BLANCO, cab)
    ojo_y = top + 1 + alto_cab * 2 // 5
    if muerto:
        # de frente, ojos en X
        for ox in (x + 4, x + 9):
            pg.draw.rect(hoja, OSCURO, (ox, ojo_y, 3, 3))
            pg.draw.line(hoja, BLANCO, (ox, ojo_y), (ox + 2, ojo_y + 2))
            pg.draw.line(hoja, BLANCO, (ox + 2, ojo_y), (ox, ojo_y + 2))
        pg.draw.rect(hoja, OSCURO, (x + 7, ojo_y + 4, 2, 1))
    else:
        # mirando a la derecha: manchas de los ojos hacia la derecha
        for ox in (x + 6, x + 10):
            pg.draw.rect(hoja, OSCURO, (ox, ojo_y, 3, 3))
            hoja.set_at((ox + 2, ojo_y + 1), BLANCO)      # brillo del ojo
        pg.draw.rect(hoja, OSCURO, (x + 12, ojo_y + 4, 2, 2))   # nariz

    # --- cuerpo ---
    cuerpo_top = cab.bottom - 1
    cuerpo = pg.Rect(x + 3, cuerpo_top, 10, bot - 2 - cuerpo_top)
    if cuerpo.h > 0:
        pg.draw.rect(hoja, BLANCO, cuerpo, border_radius=2)
        pg.draw.rect(hoja, SOMBRA, (cuerpo.x, cuerpo.bottom - 2, cuerpo.w, 2))
        # banda oscura de los hombros
        pg.draw.rect(hoja, patas, (cuerpo.x, cuerpo.y, cuerpo.w, min(3, cuerpo.h)))
        if fuego:
            pg.draw.rect(hoja, NARANJA, (cuerpo.x, cuerpo.y, cuerpo.w, 2))   # bufanda

    # --- brazos según la acción ---
    brazo_y = cuerpo_top + 1
    if i == 4:                                   # saltar: brazo arriba
        pg.draw.rect(hoja, patas, (x + 12, brazo_y - 4, 2, 5))
    elif not pequeno and i == 6:                 # lanzar fuego: brazo adelante
        pg.draw.rect(hoja, patas, (x + 12, brazo_y + 1, 4, 2))
    elif i in (9, 10):                           # mástil: los dos brazos arriba
        pg.draw.rect(hoja, patas, (x + 12, brazo_y - 4, 2, 5))
        pg.draw.rect(hoja, patas, (x + 2, brazo_y - 4, 2, 5))
    elif not muerto:                             # brazo normal al costado
        pg.draw.rect(hoja, patas, (x + 11, brazo_y + 1, 2, max(2, (bot - brazo_y) // 3)))

    # --- patas (se mueven al caminar) ---
    paso = {1: (-1, 1), 2: (1, -1), 3: (0, 0), 5: (-2, 2)}.get(i, (0, 0))
    pg.draw.rect(hoja, patas, (x + 3 + paso[0], bot - 3, 4, 3))
    pg.draw.rect(hoja, patas, (x + 9 + paso[1], bot - 3, 4, 3))


def crear_png():
    # fondo transparente: en un editor se ve como cuadros grises
    # y en el juego queda el cielo detrás
    hoja = pg.Surface(HOJA, pg.SRCALPHA)
    hoja.fill((0, 0, 0, 0))
    for clave, i, r in cuadros():
        dibujar_panda(hoja, clave, i, r)
    pg.image.save(hoja, PNG)


def crear_json():
    datos = {
        'image_name': NOMBRE,  # nombre del PNG en resources/graphics, sin .png
        'image_frames': {},
        'speed': {'max_walk_speed': 6, 'max_run_speed': 12, 'max_y_velocity': 11,
                  'walk_accel': 0.15, 'run_accel': 0.3, 'jump_velocity': -10.5},
    }
    for clave, i, r in cuadros():
        datos['image_frames'].setdefault(clave, []).append(
            {'x': r.x, 'y': r.y, 'width': r.w, 'height': r.h})
    with open(JSON, 'w') as f:
        json.dump(datos, f, indent=4)


def crear_guia():
    """Imagen ampliada x6, sobre el cielo del juego, con el recuadro,
    el número y el significado de cada cuadro."""
    pg.font.init()
    z = 6
    fuente = pg.font.Font(None, 20)
    titulo = pg.font.Font(None, 26)
    hoja = pg.image.load(PNG)
    alto_fila = ALTO_FILA * z + 70
    guia = pg.Surface((HOJA[0] * z + 20, len(FILAS) * alto_fila + 20))
    guia.fill((40, 40, 48))
    nombres = {'right_small_normal': 'PEQUEÑO', 'right_big_normal': 'GRANDE',
               'right_big_fire': 'GRANDE CON FUEGO'}
    for n, (clave, tamanos, tipo, y_fila) in enumerate(FILAS):
        y0 = 10 + n * alto_fila
        guia.blit(titulo.render(nombres[clave], True, (255, 220, 120)), (10, y0))
        y_img = y0 + 24
        trozo = pg.transform.scale_by(hoja.subsurface((0, y_fila, HOJA[0], ALTO_FILA)), z)
        pg.draw.rect(guia, CIELO, (10, y_img, HOJA[0] * z, ALTO_FILA * z))
        guia.blit(trozo, (10, y_img))
        for i, (w, h) in enumerate(tamanos):
            r = pg.Rect(10 + i * ANCHO_CELDA * z, y_img + (ALTO_FILA - h) * z, w * z, h * z)
            pg.draw.rect(guia, (200, 30, 30), r, 1)
            etiqueta = '%d %s' % (i, SIGNIFICADO[tipo][i])
            guia.blit(fuente.render(etiqueta, True, (230, 230, 230)),
                      (r.x, y_img + ALTO_FILA * z + 4 + (i % 2) * 16))
            guia.blit(fuente.render('%dx%d' % (w, h), True, (255, 255, 255)), (r.x + 2, r.y + 2))
    pg.image.save(guia, GUIA)


if __name__ == '__main__':
    if not os.path.isdir('resources'):
        sys.exit('Ejecute este script desde la carpeta raíz del proyecto.')
    crear_png()
    crear_json()
    crear_guia()
    print('Panda creado:', PNG, JSON, GUIA)
