# Genera docs/memoria-SL-P5-02.docx (python-docx, ~/.venvs/pdf). Misma estética que las de la P1-P4.
# Los diagramas salen de herramientas/diagramas.py y el anexo A se lee de docs/intentos.md.
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(RAIZ, 'capturas')
SALIDA = os.path.join(RAIZ, 'docs', 'memoria-SL-P5-02.docx')
AZUL = RGBColor(0x1F, 0x3A, 0x68)

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
for m in ('left_margin', 'right_margin'):
    setattr(sec, m, Cm(2))
sec.top_margin, sec.bottom_margin = Cm(1.8), Cm(1.8)

st = doc.styles['Normal']
st.font.name = 'Calibri'
st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
st.paragraph_format.space_after = Pt(4)
st.paragraph_format.line_spacing = 1.07
for nombre, tam, antes in (('Heading 1', 13, 10), ('Heading 2', 11, 6)):
    h = doc.styles[nombre]
    h.font.name = 'Calibri'
    h.font.size = Pt(tam)
    h.font.bold = True
    h.font.color.rgb = AZUL
    h.paragraph_format.space_before = Pt(antes)
    h.paragraph_format.space_after = Pt(3)
    h.paragraph_format.keep_with_next = True


def sombrear(celda, color):
    tcPr = celda._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color)
    tcPr.append(shd)


def sin_bordes(tabla):
    tblPr = tabla._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for lado in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement('w:' + lado)
        e.set(qn('w:val'), 'nil')
        b.append(e)
    tblPr.append(b)


def texto(p, s):
    """Añade s a p; `texto` entre acentos graves va en Consolas."""
    partes = s.split('`')
    for i, t in enumerate(partes):
        if not t:
            continue
        r = p.add_run(t)
        if i % 2:
            r.font.name = 'Consolas'
            r.font.size = Pt(9.5)
    return p


def parrafo(s, estilo=None):
    p = doc.add_paragraph(style=estilo)
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return texto(p, s)


def vineta(s):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(2)
    return texto(p, s)


def codigo(lineas):
    for i, l in enumerate(lineas):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0 if i < len(lineas) - 1 else 5)
        p.paragraph_format.left_indent = Cm(0.5)
        r = p.add_run(l)
        r.font.name = 'Consolas'
        r.font.size = Pt(8.5)


def pie(s):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(s)
    r.italic = True
    r.font.size = Pt(9)


def figura(imagenes, titulo, ancho=7.6):
    t = doc.add_table(rows=1, cols=len(imagenes))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    sin_bordes(t)
    for c, ruta in zip(t.rows[0].cells, imagenes):
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.keep_with_next = True   # la imagen no se separa de su pie
        p.add_run().add_picture(os.path.join(IMG, ruta), width=Cm(ancho))
    pie(titulo)


def enlace(p, url, tam=9.5):
    """Añade a p un hipervínculo real (clicable en Word y en el PDF)."""
    rid = p.part.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',
                           is_external=True)
    h = OxmlElement('w:hyperlink')
    h.set(qn('r:id'), rid)
    r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    for etiqueta, valor in (('w:color', '0563C1'), ('w:u', 'single'), ('w:sz', str(int(tam * 2)))):
        e = OxmlElement(etiqueta)
        e.set(qn('w:val'), valor)
        rPr.append(e)
    r.append(rPr)
    t = OxmlElement('w:t')
    t.text = url
    r.append(t)
    h.append(r)
    p._p.append(h)


def tabla(cabecera, filas, anchos, tam=9, partir=False):
    t = doc.add_table(rows=1, cols=len(cabecera))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for fila_datos, fila in ((cabecera, t.rows[0]), *[(f, None) for f in filas]):
        if fila is None:
            fila = t.add_row()
        for j, (c, v) in enumerate(zip(fila.cells, fila_datos)):
            c.width = Cm(anchos[j])
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            texto(p, v)
            for r in p.runs:
                r.font.size = Pt(tam if r.font.name != 'Consolas' else tam - 0.5)
                if fila is t.rows[0]:
                    r.bold = True
            if fila is t.rows[0]:
                sombrear(c, 'D9E2F3')
    unir(t, t.rows[:1] if partir else None)
    # La última fila también va con lo siguiente: todas las tablas llevan su pie debajo.
    for c in t.rows[-1].cells:
        for p in c.paragraphs:
            p.paragraph_format.keep_with_next = True
    return t


def unir(t, filas=None):
    # Que la tabla no se parta ni quede separada de su título.
    for fila in (t.rows[:-1] if filas is None else filas):
        for c in fila.cells:
            for p in c.paragraphs:
                p.paragraph_format.keep_with_next = True






def texto(p, s):
    """Añade s a p: `texto` en Consolas y **texto** en negrita."""
    for i, trozo in enumerate(s.split('**')):
        for j, t in enumerate(trozo.split('`')):
            if not t:
                continue
            r = p.add_run(t)
            r.bold = bool(i % 2) or None
            if j % 2:
                r.font.name = 'Consolas'
                r.font.size = Pt(9.5)
    return p


def mosaico(filas, titulo, ancho=5.5):
    t = doc.add_table(rows=len(filas), cols=len(filas[0]))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    sin_bordes(t)
    for fila, rutas in zip(t.rows, filas):
        for c, (ruta, nota) in zip(fila.cells, rutas):
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(os.path.join(IMG, ruta), width=Cm(ancho))
            q = c.add_paragraph()
            q.alignment = WD_ALIGN_PARAGRAPH.CENTER
            q.paragraph_format.space_after = Pt(3)
            q.paragraph_format.keep_with_next = True
            r = q.add_run(nota)
            r.font.size = Pt(8.5)
    pie(titulo)



# ---------------------------------------------------------------- Portada
LOGOS = os.path.join(os.path.dirname(RAIZ), 'img')
t = doc.add_table(rows=1, cols=2)
sin_bordes(t)
for c, logo, alin in zip(t.rows[0].cells, ('LogoUZ.png', 'LogoEina.png'),
                         (WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT)):
    p = c.paragraphs[0]
    p.alignment = alin
    p.add_run().add_picture(os.path.join(LOGOS, logo), height=Cm(1.7))
for _ in range(4):
    doc.add_paragraph()
for s, tam, neg in (('Sistemas Legados — Curso 2026-27', 14, False),
                    ('', 12, False),
                    ('Práctica 5', 26, True),
                    ('Ejecución de aplicaciones para sistemas y arquitecturas desconocidas', 15, False),
                    ('', 12, False), ('', 12, False),
                    ('Grupo 02', 14, True),
                    ('Imad Habib Jali (901421)', 12, False),
                    ('Ainhoa Carolina Romero Bustamante (901808)', 12, False),
                    ('Paula Melero Laviña (901449)', 12, False),
                    ('', 12, False),
                    ('Diciembre de 2026', 12, False)):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(s)
    r.font.size = Pt(tam)
    r.bold = neg
    if tam >= 15:
        r.font.color.rgb = AZUL
cuerpo = doc.add_section(WD_SECTION.NEW_PAGE)
pg = OxmlElement('w:pgNumType')
pg.set(qn('w:start'), '1')
cuerpo._sectPr.find(qn('w:pgMar')).addnext(pg)

# ---------------------------------------------------------- 1. Introducción
doc.add_heading('1. Introducción y primer análisis', 1)
parrafo('La práctica pide poner en marcha cuatro aplicaciones de las que no se sabe ni la arquitectura ni el '
        'sistema operativo: tres binarios (`legado1.bin`, `legado2.bin` y `legado3.bin`, dentro de '
        '`BinariosDesconocidos.rar`) y una canción en euskera para Creative TextAssist (`SB.txt`), que hay que '
        'grabar en mp3 sin editar el fichero. Cada binario se extrajo del rar en su propia carpeta y se estudió '
        'primero sin ejecutarlo, con `file`, `xxd` y `strings`; las pruebas se hicieron siempre sobre copias. '
        'La tabla 1 resume lo que se averiguó y con qué se ejecutó cada uno. Todo se hizo en Linux (Ubuntu en WSL '
        'y Linux Mint), salvo Ghidra y la vía alternativa de la canción, que se probaron en Windows.')
tabla(['Fichero', 'Qué es', 'Plataforma original', 'Cómo se ejecutó'],
      [['`legado1.bin`', 'Imagen de disquete HFS de 1,44 MB, volumen «Games #3», con el juego The Colony',
        'Apple Macintosh, Motorola 68000', 'Mini vMac + System 6.0.8'],
       ['`legado2.bin`', 'ELF de 32 bits enlazado dinámicamente, con símbolos: Stocks v2.35',
        'PC Intel i386, GNU/Linux 2.6.15', 'WSL, tras parchear 5 bytes'],
       ['`legado3.bin`', 'Snapshot `MV - SNA` versión 3 con la memoria comprimida: Knight Lore',
        'Amstrad CPC 6128 (Z80)', 'Caprice32, tras descomprimirlo'],
       ['`SB.txt`', 'Canción con fonemas y notas para TextAssist (`[:lang spanish]`)',
        'PC con Sound Blaster 16 y Windows 3.1', 'TextAssist español en DOSBox-X']],
      [2.3, 6.2, 4, 4.5])
pie('Tabla 1. Las cuatro aplicaciones.')

# ---------------------------------------------------------- 2. legado1
doc.add_heading('2. legado1.bin: The Colony (Macintosh 68k)', 1)
parrafo('`file` identifica el fichero como «Macintosh HFS data (bootable)», con 2874 bloques de 512 bytes y el '
        'volumen «Games #3». En `strings` aparecen recursos del Mac OS clásico (`StartUpScreen`, `Desktop DF`) y '
        'nombres del juego vectorial 3D **The Colony** (`Colony`, `airlock`, `elevator2`, `teleporter1`), así que '
        'hacía falta un emulador de Macintosh con procesador 68000. Se eligió **Mini vMac** (Macintosh Plus).')
vineta('Mini vMac no está en los repositorios de Ubuntu ni de Linux Mint, así que se descargó el binario oficial '
       '`minivmac-36.04-lx64.bin.tgz` de Gryphel.')
vineta('Al arrancar pide la ROM del Macintosh Plus («Unable to locate ROM image»), que no se distribuye con el '
       'emulador. Se obtuvo la ROM de 128 KB de Internet Archive y se renombró a `vMac.ROM`.')
vineta('Con la ROM aparece el disquete con interrogante. Arrastrar `legado1.bin` no basta: el volumen solo tiene '
       'el juego y le falta la carpeta del sistema (`System` y `Finder`).')
vineta('Se arrancó con un disco de System 6.0.8 de Internet Archive y, ya en el escritorio, se montó '
       '`legado1.bin`. Aparece «Games #3»; al abrir `Colony` el juego muestra la vista en alambre de la figura 1.a '
       'del guion (figura 1). La sala no es la misma, pero sí la pantalla del juego: vista 3D, panel de la '
       'izquierda y brújula.')
vineta('Mini vMac escribe en las imágenes que monta: el primer día se usó el original y quedó modificado. Se '
       'restauró desde el rar (sha256 `634ba956…5094`) y las pruebas se repitieron sobre una copia. El binario no '
       'tiene ninguna protección.')
figura(['legado1/i6-escritorio-games3.png', 'legado1/i6-the-colony.png'],
       'Figura 1. Volumen «Games #3» montado sobre System 6.0.8 y The Colony en ejecución en Mini vMac.', ancho=7.8)

# ---------------------------------------------------------- 3. legado2
doc.add_heading('3. legado2.bin: gestor de stocks (Linux i386) con mochila', 1)
parrafo('Es un ELF de 32 bits para Intel i386 y GNU/Linux 2.6.15, compilado con GCC 4.4.3 y sin quitar los '
        'símbolos (7907 bytes). Las cadenas lo identifican como «Stocks v2.35» y hablan de una «llave de acceso en '
        'puerto paralelo»: es la aplicación con mochila. Al ejecutar una copia en WSL muestra la bienvenida, '
        'empieza a comprobar la llave y termina con `Segmentation fault`.')
parrafo('El diagnóstico se hizo por pasos (figura 2). Con `nm` y `objdump` se vio que `main` llama a '
        '`compruebaPermisos`, `ioperm` e `inb`. `compruebaPermisos` ejecuta `ls -l` sobre el propio programa y '
        'exige `-rwx`; se supera, así que no es la causa. `strace` muestra que `ioperm(0x378, 2, 1)` devuelve '
        '`ENOSYS` en WSL y justo después llega `SIGSEGV`; con GDB el fallo está en la instrucción `in al,dx` de '
        '`inb` (`0x08048767`), con `DX = 0x378`. El programa no comprueba el resultado de `ioperm` y lee el puerto '
        'sin permiso. Aunque se concediera el acceso, sin la llave no llegaría el valor esperado.')
figura(['memoria/d1-legado2-flujo.png'], 'Figura 2. Comprobación de la llave en legado2 y punto donde actúa el '
       'parche.', ancho=8.2)
parrafo('Con el desensamblador y el decompilador de **Ghidra** se confirmó que el programa solo continúa si el '
        'byte leído del puerto `0x378` es `0x4D` (`M`). Como pide el guion, se modificó directamente el '
        'ejecutable: la llamada a `inb` se cambió por una instrucción que carga ese valor (tabla 2). Las dos ocupan '
        'cinco bytes, de modo que no se desplaza nada; la comparación `cmp al,0x4d` se cumple siempre. La llamada '
        'a `ioperm` se deja: su fallo no tiene efecto si no se lee el puerto.')
tabla(['Dirección (offset)', 'Original', 'Modificado'],
      [['`0x08048A5F` (`0xA5F`)', '`E8 F0 FC FF FF`   `call inb`', '`B8 4D 00 00 00`   `mov eax,0x4d`']],
      [4, 6, 6])
pie('Tabla 2. Bytes cambiados en legado2-modificado.bin (posiciones 2656-2660 según cmp -l).')
parrafo('`cmp -l` confirma que solo cambian esos cinco bytes (sha256 del original `ade2ac78…7d33`; del '
        'modificado, `9def23cb…cd89`). El ejecutable modificado dice «Llave de proteccion encontrada» y muestra el '
        'menú de la figura 1.b del guion (figura 3). Las opciones 1 a 6 muestran el nombre de la operación y '
        'esperan a ENTER, y la 7 sale. Si se escribe una letra en lugar de un número, el programa entra en un '
        'bucle porque no comprueba lo que devuelve `scanf`; es un defecto del programa original y no se corrigió.')
figura(['legado2/primera-ejecucion.png', 'legado2/menu-stocks.png'],
       'Figura 3. Ejecución del original (Segmentation fault) y del ejecutable modificado (menú STOCKS).',
       ancho=6.4)

# ---------------------------------------------------------- 4. legado3
doc.add_heading('4. legado3.bin: Knight Lore (Amstrad CPC)', 1)
parrafo('La cabecera `MV - SNA` indica un snapshot de Amstrad CPC: una copia de la memoria y de los registros '
        'del Z80 en un instante. Es de la versión 3, de un CPC 6128, guardado con el emulador Arnold, y la RAM va '
        'comprimida (RLE) en un bloque `MEM0`. Un script propio (`sna_mem0.py`) la descomprime en 64 KB, que contienen el '
        'texto «COPYRIGHT 1984 A.C.G.» (Ultimate Play the Game) y ningún indicio de protección. La pantalla guardada está '
        'vacía (`sna_pantalla.py`), porque el snapshot se tomó mientras el juego borraba la pantalla.')
vineta('**Caprice32** (compilado en WSL) no carga el fichero: «Error loading snapshot: zero size». Solo lee la '
       'RAM sin comprimir y la cabecera dice 0 KB.')
vineta('`sna_descomprime.py` crea una copia con la RAM descomprimida y el tamaño en la cabecera. Esa copia carga y '
       'aparece el menú de **Knight Lore** (figura 4); el original no se modifica.')
vineta('La partida no empieza con pulsaciones cortas: hay que mantener las teclas. En WSLg la grabación por '
       'coordenadas sale negra y las teclas no llegan a la ventana con foco; se resolvió grabando la ventana con '
       '`ffmpeg -f x11grab -window_id` y enviando las teclas con `xdotool keydown/keyup --window`. Se '
       'identificaron los controles (z/x giran, q/a andan, espacio salta).')
vineta('Una ruta fija a ciegas falla porque el juego sortea la sala inicial. Jugando paso a paso, con una captura '
       'tras cada movimiento, Sabreman pasa a una segunda sala sin perder vidas, se convierte en hombre lobo de '
       'noche y el contador avanza de DAY 00 a DAY 02 (vídeos de 60 y 146 s).')
figura(['legado3/i3-knight-lore-menu.png', 'legado3/i12-segunda-sala.png'],
       'Figura 4. Menú de Knight Lore y segunda sala de la partida en Caprice32.', ancho=6.4)

# ---------------------------------------------------------- 5. Canción
doc.add_heading('5. Canción en euskera con TextAssist', 1)
parrafo('TextAssist se distribuía con la Sound Blaster 16 para Windows 3.1. La primera idea fue instalarlo '
        'desde el CD de la SB16 (Internet Archive) en un Windows 3.1 sobre **DOSBox-X**, que emula esa tarjeta. '
        'Hicieron falta 22 intentos de Imad y 8 de Ainhoa, recogidos en el anexo A. Estos fueron los obstáculos:')
vineta('El instalador solo ofrece TextAssist si la tarjeta tiene el chip ASP. Con `enable asp = true` se instala, '
       'pero Texto\'LE dice «The speech engine cannot be opened». Ni copiar `CSPMAN.DLL` ni un parche de un byte '
       'en `CTSW.EXE`, el servidor de voz, lo resolvieron.')
vineta('Grabar el sonido de WSLg con PulseAudio da silencio. Funciona el controlador de audio «disk» de SDL, que '
       'escribe en un fichero todo lo que suena en DOSBox-X. Con él se vio que el software del CD había '
       'sustituido los controladores de sonido de Windows y lo había dejado mudo. Se volvió a un Windows limpio '
       'y se copiaron solo los ficheros de TextAssist.')
vineta('Como alternativa se compiló DECtalk, el motor del que deriva TextAssist, pero no entiende la notación '
       'de fonemas de `SB.txt` (`aa ee rx sx`) y adaptarla sería editar el fichero.')
vineta('La actualización TextAssist 1.3x de un recopilatorio de VOGONS ya abre el motor sin chip ASP, pero solo '
       'trae el inglés: lee `SB.txt` hablando, sin cantar. El TextAssist de los CD de la SB16 es inglés aunque '
       'tenga carpetas de otros idiomas.')
vineta('El módulo español apareció en el CD en español de la Sound Blaster 32 PnP (disco '
       '«CAS-TAS-01-SPN», con `SPANISH.DLL`). Con él, Texto\'LE canta `SB.txt` sin tocarlo: 22 s de canto con '
       'las notas del fichero (figura 6).')
figura(['memoria/d2-cancion-cadena.png'], 'Figura 5. Cadena de programas con la que se grabó la canción.',
       ancho=16)
parrafo('La primera grabación tenía ruido agudo: DOSBox-X mezclaba a 44,1 kHz el audio de TextAssist, que es de '
        '11 025 Hz, sin filtrarlo. Con el mezclador a 11 025 Hz y el paso a 44,1 kHz hecho después con soxr, el '
        'ruido por encima de 5,6 kHz baja 41 dB. Lo que queda es el timbre de la propia voz sintética a 11 kHz '
        '(los filtros de ruido y una voz más suave no lo mejoraron). Los aparentes microcortes son las pausas y '
        'las consonantes oclusivas cortas que marca `SB.txt`, no fallos del emulador: con otro núcleo de CPU la '
        'duración es idéntica. Ainhoa intentó además repetir la grabación con DOSBox-X nativo en Windows, sin '
        'conseguir otra versión. El resultado es `cancion-euskera.mp3` (22,9 s, 192 kbps); el sha256 de `SB.txt` '
        '(`afe04a7d…`) es el mismo antes y después.')
figura(['cancion/i19-textole-espanol-cantando.png', 'cancion/i19-espectro-cancion-final.png'],
       'Figura 6. Texto\'LE en español con SB.TXT y espectrograma de la canción grabada.', ancho=7.8)

# ---------------------------------------------------------- 6. Herramientas
doc.add_heading('6. Herramientas utilizadas', 1)
tabla(['Herramienta', 'Uso', 'Referencia'],
      [['`unar`, `file`, `xxd`, `strings`, `sha256sum`, `cmp`', 'Extracción y análisis estático, integridad',
        'Paquetes de Ubuntu (GNU coreutils, diffutils, binutils)'],
       ['Mini vMac 36.04', 'Emulador de Macintosh Plus (legado1)', 'gryphel.com/c/minivmac'],
       ['ROM Mac Plus, System 6.0.8', 'ROM y disco de arranque (legado1)',
        'archive.org/details/mini-v-mac-v-1.3.0, archive.org/details/mac_MacOS_6.0.8'],
       ['`nm`, `objdump`, `readelf`, `strace`, GDB', 'Diagnóstico de legado2', 'GNU binutils, strace.io, gnu.org/software/gdb'],
       ['Ghidra', 'Desensamblado, decompilación y parche de legado2', 'ghidra-sre.org'],
       ['Caprice32 (rama latest, `5fb4644`)', 'Emulador de Amstrad CPC (legado3)', 'github.com/ColinPitrat/caprice32'],
       ['`sna_mem0.py`, `sna_pantalla.py`, `sna_descomprime.py`', 'Scripts propios para el snapshot de legado3',
        'Carpeta `herramientas` del repositorio'],
       ['`xdotool`, ffmpeg 6.1', 'Teclado en la ventana del emulador, vídeos y paso a mp3', 'ffmpeg.org'],
       ['DOSBox-X 2024.03.01', 'PC con Sound Blaster 16 y Windows 3.1 (canción)', 'dosbox-x.com'],
       ['Windows 3.1, CD SB16 (1994), CD SB32 PnP en español', 'Sistema y TextAssist', 'archive.org'],
       ['TextAssist 1.3x (TASSTUPG)', 'Versión inglesa probada', '«SB16 and AWE Compilation CD», vogons.org'],
       ['DECtalk', 'Motor alternativo probado', 'github.com/dectalk/dectalk'],
       ['Pillow, python-docx', 'Diagramas y esta memoria', 'pypi.org']],
      [5, 5.5, 6.5], tam=8.5)
pie('Tabla 3. Herramientas y dónde obtenerlas.')

# --------------------------------------------- 7. Reparto y tiempo
doc.add_heading('7. Reparto de trabajo y tiempo empleado', 1)
parrafo('Cada miembro se encargó de un binario: Paula de `legado1.bin`, Ainhoa de `legado2.bin` e Imad de '
        '`legado3.bin`. La canción era para quien acabara antes; la hizo Imad, y Ainhoa probó después una vía '
        'alternativa. Paula y Ainhoa redactaron las secciones de sus binarios; Imad reunió el material, comprobó '
        'las capturas contra la figura 1 y montó la memoria. La tabla 4 recoge las horas aproximadas de cada persona por apartado.')
t = tabla(['Tarea', 'Imad', 'Paula', 'Ainhoa', 'Total'],
          [['Guion y planificación', '0,5', '0,5', '0,5', '1,5'],
           ['1. legado1.bin', '—', '4,5', '—', '4,5'],
           ['2. legado2.bin', '—', '—', '6', '6'],
           ['3. legado3.bin', '3,5', '—', '—', '3,5'],
           ['4. Canción', '9,5', '—', '4', '13,5'],
           ['Revisión general', '1,5', '1,5', '—', '3'],
           ['Redacción de la memoria', '2,5', '2', '2', '6,5'],
           ['**Total**', '**17,5**', '**8,5**', '**12,5**', '**38,5**']],
          [6.5, 2.2, 2.2, 2.2, 2.2])
for fila in t.rows:   # números centrados; columna y fila de total en negrita y sombreadas
    for k, c in enumerate(fila.cells):
        if k:
            c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        if k == 4 and fila is not t.rows[0]:
            for r in c.paragraphs[0].runs:
                r.bold = True
for c in t.rows[-1].cells:
    sombrear(c, 'EDF1F9')
pie('Tabla 4. Tiempo empleado, en horas. Cada apartado incluye análisis, emulador, pruebas, capturas, vídeo y '
    'registro de intentos.')

# --------------------------------------------- 8. Ficheros entregados
doc.add_heading('8. Ficheros entregados', 1)
parrafo('`SL-P5-02.zip` contiene:')
vineta('`memoria-SL-P5-02.pdf`: este documento.')
vineta('`cancion-euskera.mp3`: la canción de `SB.txt` cantada por TextAssist.')
vineta('`parches/legado2-modificado.bin`: el ejecutable de legado2 con el parche de la tabla 2.')
vineta('`videos/`: `ejecucion-legado1.mp4` (The Colony, 61 s), `ejecucion-legado2.mp4` (Stocks, 27 s), '
       '`legado3-knight-lore.mp4` (60 s) y `legado3-knight-lore-recorrido.mp4` (146 s).')

# ------------------------------------------------------------ Anexo A
anexo = doc.add_section(WD_SECTION.NEW_PAGE)
doc.add_heading('Anexo A. Registro de todos los intentos', 1)
parrafo('Copia del registro que llevamos durante la práctica, con todos los intentos, también los que no '
        'llevaron a ningún sitio. Las rutas de capturas son de la carpeta `capturas` del repositorio.')


def tablas_md(ruta):
    """Devuelve [(titulo_seccion, cabecera, filas)] de las tablas de intentos de docs/intentos.md."""
    sal, titulo, cab, filas = [], None, None, []
    for l in open(ruta, encoding='utf-8').read().split('\n') + ['']:
        if l.startswith('## '):
            titulo = l[3:].strip()
        elif l.startswith('|') and titulo:
            celdas = [c.strip() for c in l.strip().strip('|').split(' | ')]
            if set(l.replace('|', '').strip()) <= {'-', ' '}:
                continue
            if cab is None:
                cab = celdas
            else:
                filas.append(celdas)
        elif cab is not None:
            sal.append((titulo, cab, filas))
            cab, filas = None, []
    return sal


for titulo, cab, filas in tablas_md(os.path.join(RAIZ, 'docs', 'intentos.md')):
    if 'N.º' not in cab:
        continue
    doc.add_heading(titulo.replace('Text Assist', 'TextAssist'), 2)
    quitar = [cab.index('Fecha')]
    cab2 = [c for i, c in enumerate(cab) if i not in quitar]
    filas2 = [[c.replace('\\\\', '\\') for i, c in enumerate(f) if i not in quitar] for f in filas]
    anchos = [0.8, 7.7, 8.5] if len(cab2) == 3 else [0.8, 1.4, 6.6, 8.2]
    tabla(cab2, filas2, anchos, tam=7.5, partir=True)

# ------------------------------------------------------------ Anexo B
doc.add_heading('Anexo B. Otras capturas', 1)
mosaico([[('legado1/i3-error-rom.png', 'legado1: falta la ROM'),
          ('legado1/i4-disquete-interrogante.png', 'legado1: sin disco de arranque'),
          ('legado1/i5-sin-sistema.png', 'legado1: el volumen no tiene sistema')],
         [('legado2/diagnostico-strace.png', 'legado2: strace (ioperm → ENOSYS)'),
          ('legado2/diagnostico-gdb.png', 'legado2: GDB en inb'),
          ('legado2/integridad-parche.png', 'legado2: cmp -l y sha256')]],
        'Figura B1. Pasos intermedios de legado1 y legado2.', ancho=5.3)
mosaico([[('legado2/ghidra-main.png', 'legado2: main en Ghidra (original)'),
          ('legado2/ghidra-modificacion.png', 'legado2: main en Ghidra (modificado)')]],
        'Figura B2. Ghidra antes y después del parche.', ancho=8.2)
mosaico([[('legado3/i2-caprice32-sin-juego.png', 'legado3: snapshot original rechazado'),
          ('legado3/i9-hombre-lobo.png', 'legado3: Sabreman de noche'),
          ('legado3/i12-dia-02.png', 'legado3: DAY 02')],
         [('cancion/i2-aviso-asp.png', 'Canción: el instalador pide el chip ASP'),
          ('cancion/i3-motor-no-abre.png', 'Canción: el motor no abre'),
          ('cancion/i15-espectro-sb-txt-habla.png', 'Canción: TextAssist inglés habla')],
         [('cancion/i20-espectro-mezclador-44k-ruido.png', 'Canción: mezclador a 44,1 kHz'),
          ('cancion/i20-espectro-mezclador-11k.png', 'Canción: mezclador a 11 025 Hz'),
          ('cancion/ainhoa-01-windows31-iniciado.png', 'Canción: vía alternativa de Ainhoa')]],
        'Figura B3. Pasos intermedios de legado3 y de la canción.', ancho=5.3)

# Portada sin número; los anexos siguen la numeración del cuerpo.
portada, cuerpo, anexo = doc.sections
portada.footer.is_linked_to_previous = False
cuerpo.footer.is_linked_to_previous = False
anexo.footer.is_linked_to_previous = True
for e in anexo._sectPr.findall(qn('w:pgNumType')):
    anexo._sectPr.remove(e)
p = cuerpo.footer.paragraphs[0]
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
for tipo, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
    r = p.add_run()
    if tipo:
        e = OxmlElement('w:fldChar')
        e.set(qn('w:fldCharType'), tipo)
    else:
        e = OxmlElement('w:instrText')
        e.set(qn('xml:space'), 'preserve')
        e.text = txt
    r._r.append(e)

cp = doc.core_properties
cp.title = 'Memoria de la Práctica 5 — Sistemas Legados'
cp.author = 'Grupo 02: Imad Habib Jali, Ainhoa Carolina Romero Bustamante, Paula Melero Laviña'
cp.last_modified_by = cp.author
cp.comments = ''
cp.keywords = ''
cp.subject = 'Sistemas Legados, curso 2026-27'

doc.save(SALIDA)
print(SALIDA)
