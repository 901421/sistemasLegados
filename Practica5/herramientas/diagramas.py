# Dibuja los dos diagramas de la memoria en capturas/memoria/ (Pillow, ~/.venvs/pdf).
#   d1-legado2-flujo.png: comprobación de la llave de legado2 y dónde actúa el parche.
#   d2-cancion-cadena.png: cadena de programas con la que se graba la canción.
from PIL import Image, ImageDraw, ImageFont
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SALIDA = os.path.join(RAIZ, 'capturas', 'memoria')
FUENTES = '/mnt/c/Windows/Fonts'
AZUL, FONDO, ROJO, VERDE, GRIS = (31, 58, 104), (217, 226, 243), (176, 32, 32), (30, 110, 50), (90, 90, 90)
E = 2   # escala: se dibuja al doble y se guarda así para que se lea bien en el PDF


def fuente(tam, negrita=False):
    nombre = 'calibrib.ttf' if negrita else 'calibri.ttf'
    try:
        return ImageFont.truetype(os.path.join(FUENTES, nombre), tam * E)
    except OSError:
        return ImageFont.truetype('DejaVuSans-Bold.ttf' if negrita else 'DejaVuSans.ttf', tam * E)


def caja(d, x, y, w, h, lineas, borde=AZUL, relleno=FONDO, tam=15, rombo=False):
    x, y, w, h = x * E, y * E, w * E, h * E
    if rombo:
        d.polygon([(x + w / 2, y), (x + w, y + h / 2), (x + w / 2, y + h), (x, y + h / 2)],
                  fill=relleno, outline=borde, width=2 * E)
    else:
        d.rounded_rectangle([x, y, x + w, y + h], 8 * E, fill=relleno, outline=borde, width=2 * E)
    altos = [fuente(tam, i == 0) for i in range(len(lineas))]
    total = sum(f.getbbox('Ág')[3] + 3 * E for f in altos)
    cy = y + (h - total) / 2
    for s, f in zip(lineas, altos):
        tw = d.textlength(s, font=f)
        d.text((x + (w - tw) / 2, cy), s, font=f, fill=(0, 0, 0))
        cy += f.getbbox('Ág')[3] + 3 * E


def flecha(d, puntos, color=AZUL, texto=None, tam=13, dx=6, dy=-4):
    p = [(a * E, b * E) for a, b in puntos]
    d.line(p, fill=color, width=2 * E)
    (x0, y0), (x1, y1) = p[-2], p[-1]
    import math
    ang = math.atan2(y1 - y0, x1 - x0)
    l = 10 * E
    d.polygon([(x1, y1), (x1 - l * math.cos(ang - 0.45), y1 - l * math.sin(ang - 0.45)),
               (x1 - l * math.cos(ang + 0.45), y1 - l * math.sin(ang + 0.45))], fill=color)
    if texto:
        mx, my = (p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2
        d.text((mx + dx * E, my + dy * E), texto, font=fuente(tam, True), fill=color)


def nota(d, x, y, lineas, color, tam=13):
    for i, s in enumerate(lineas):
        d.text((x * E, (y + i * (tam + 3)) * E), s, font=fuente(tam, i == 0), fill=color)


def legado2():
    W, H = 590, 610
    im = Image.new('RGB', (W * E, H * E), 'white')
    d = ImageDraw.Draw(im)
    cx, w = 230, 260
    x = cx - w / 2
    caja(d, x, 20, w, 44, ['Inicio de Stocks v2.35'])
    caja(d, x, 100, w, 56, ['compruebaPermisos()', 'ls -l del programa: exige «-rwx»'])
    caja(d, x, 192, w, 56, ['ioperm(0x378, 2, 1)', 'pide acceso al puerto paralelo'])
    caja(d, x, 284, w, 56, ['inb(0x378)  →  AL', 'lee la llave (0x08048A5F)'], borde=ROJO)
    caja(d, x + 20, 376, w - 40, 100, ['¿AL == 0x4D?', '(«M»)'], rombo=True)
    caja(d, 20, 540, 220, 56, ['Llave no encontrada', '«Ejecucion abortada», exit(1)'], borde=GRIS,
         relleno=(235, 235, 235))
    caja(d, 300, 540, 220, 56, ['Llave encontrada', 'menú *** STOCKS ****'], borde=VERDE,
         relleno=(220, 240, 222))
    for y0, y1 in ((64, 100), (156, 192), (248, 284), (340, 376)):
        flecha(d, [(cx, y0), (cx, y1)])
    flecha(d, [(cx - (w - 40) / 2, 426), (cx - (w - 40) / 2, 540)], texto='no', dx=-26, dy=-30)
    flecha(d, [(cx + (w - 40) / 2, 426), (410, 426), (410, 540)], texto='sí', dx=-4, dy=-24)
    nota(d, 400, 196, ['En WSL: devuelve -1 (ENOSYS)', 'y el programa no lo comprueba'], ROJO)
    nota(d, 400, 268, ['Original: IN AL,DX → SIGSEGV', '(sin la llave no habría «M»)'], ROJO)
    nota(d, 400, 316, ['Parche (5 bytes):', 'E8 F0 FC FF FF  call inb', '→ B8 4D 00 00 00  mov eax,0x4d'],
         VERDE)
    flecha(d, [(396, 312), (362, 312)], color=ROJO)
    im.save(os.path.join(SALIDA, 'd1-legado2-flujo.png'))


def cancion():
    W, H = 1000, 270
    im = Image.new('RGB', (W * E, H * E), 'white')
    d = ImageDraw.Draw(im)
    filas = [
        (20, [['SB.txt', 'sin editar', '(sha256 afe04a7d…)'],
              ['Texto\'LE', 'TextAssist en español', '(SB32 PnP, CAS-TAS-01-SPN)'],
              ['Windows 3.1', 'limpio, controladores', 'de la SB16 sin tocar'],
              ['DOSBox-X 2024.03', 'SB16 220/5/1/5', 'enable asp, mezclador 11 025 Hz']]),
        (150, [None,
               ['SDL audio «disk»', 'todo lo que suena', 'en DOSBox-X → .raw'],
               ['ffmpeg + soxr', 's16le 11 025 Hz', '→ 44,1 kHz'],
               ['cancion-euskera.mp3', '22,9 s, 192 kbps', '']]),
    ]
    w, h, sep = 215, 92, 33
    for y, cajas in filas:
        for i, l in enumerate(cajas):
            if l is None:
                continue
            borde = VERDE if l[0].endswith('.mp3') else AZUL
            caja(d, 20 + i * (w + sep), y, w, h, [s for s in l if s], borde=borde, tam=14)
            if i and cajas[i - 1] is not None:
                flecha(d, [(20 + i * (w + sep) - sep, y + h / 2), (20 + i * (w + sep), y + h / 2)])
    # De la fila de arriba (DOSBox-X) a la de abajo (audio «disk»)
    x4 = 20 + 3 * (w + sep) + w / 2
    x2 = 20 + 1 * (w + sep) + w / 2
    flecha(d, [(x4, 20 + h), (x4, 132), (x2, 132), (x2, 150)])
    nota(d, 20, 160, ['Todo en WSL (Ubuntu)', 'La ventana de DOSBox-X', 'se ve con WSLg'], GRIS)
    im.save(os.path.join(SALIDA, 'd2-cancion-cadena.png'))


os.makedirs(SALIDA, exist_ok=True)
legado2()
cancion()
print(SALIDA)
