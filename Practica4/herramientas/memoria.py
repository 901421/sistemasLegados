# Genera docs/memoria-SL-P4-901421.docx (python-docx, ~/.venvs/pdf). Misma estética que las de la P1-P3.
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
SALIDA = os.path.join(RAIZ, 'docs', 'memoria-SL-P4-901421.docx')
AZUL = RGBColor(0x1F, 0x3A, 0x68)
DRIVE = 'https://drive.google.com/file/d/1HS0Dvg3dt8Q_wChanI0JiHHtDK_Cc42z/view?usp=sharing'   # zip con los seis wav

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
                    ('Práctica 4', 26, True),
                    ('Digitalización de una cinta de ZX Spectrum y creación de un fichero tzx por cara', 15, False),
                    ('', 12, False), ('', 12, False),
                    ('Entrega individual', 14, True),
                    ('Imad Habib Jali (901421)', 12, False),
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
doc.add_heading('1. Introducción y material', 1)
parrafo('El objetivo de la práctica es digitalizar una cinta de cassette con programas de ZX Spectrum y crear '
        'un fichero tzx por cada cara que se pueda cargar en un emulador. La cinta es una Shibata C-60 '
        '(2 × 30 min) escrita a mano. En la etiqueta de la cara A pone «Green Beret», «Goonies», «Enduro '
        'Racer», «Aspar GP», «Rambo», «Cadelon» y, a lápiz, «Pool»; en la de la cara B, «1942» y «Cobra». '
        'Antes de reproducirla se fotografiaron la etiqueta y la carátula, que no lista programas.')
parrafo('Para reproducirla se usó un radiocasete Thomson TM 2000. Su salida de auriculares (PHONES) se conectó '
        'a la entrada de micrófono del conector combinado del portátil (HP Victus, Realtek) con un cable en Y; '
        'Windows la reconoce como «Headset Microphone». Antes de la primera y de la tercera toma se limpió el '
        'cabezal con alcohol isopropílico. Para desgastar la cinta lo menos posible, los reintentos se hicieron primero sobre los wav '
        'ya grabados: en total hay tres tomas completas de cada cara, tres pruebas cortas con la cinta y cinco '
        'con la radio para ajustar el nivel.')
parrafo('Antes del primer paso del guion se añadió un paso 0: ajustar el nivel con la radio FM del propio '
        'radiocasete, sin poner la cinta. Así se buscó la mejor posición de la rueda de volumen y del micrófono de '
        'Windows midiendo el recorte en cinco grabaciones cortas, y la cinta solo se reprodujo cuando el nivel ya '
        'era bueno.')
parrafo('Cada programa se graba en la cinta como una serie de bloques. Cada bloque empieza con un tono guía de '
        '807 Hz y un pulso de sincronismo, seguidos de los bytes: un bit 0 es un ciclo de unos 2055 Hz y un bit 1, '
        'un ciclo de unos 1024 Hz, el doble de largo (figura 2 del guion). El primer byte (flag) distingue las '
        'cabeceras, de 19 bytes con el nombre, el tipo y la longitud, de los datos; el último es un checksum, el '
        'XOR de todos los anteriores. Los juegos comerciales suelen llevar un cargador en BASIC y uno o varios '
        'bloques de código. Algunos, como Rambo, Cobra y 1942, se cargan con un pequeño programa en código '
        'máquina (`TRANSTAPE`) que lee el juego entero de una vez: un solo bloque de 49 054 bytes, sin cabecera, '
        'que ocupa unos 4 minutos de cinta. Por eso basta un tramo dañado para que no cargue nada.')
parrafo('El trabajo siguió los pasos del guion: (1) grabar cada cara en un wav, (2) convertir el wav en tzx, '
        '(3) cargar el tzx en el emulador y (4) repetir con los programas que fallan. Cada toma se analizó primero '
        'con un script propio que mide el nivel, el recorte y la posición de los tonos guía, y lista los bloques '
        'que se pueden leer con su checksum. Así se sabe qué programa hay en cada minuto de la cinta antes de '
        'intentar convertirla.')

# ------------------------------------------------- 2. Software y configuración
doc.add_heading('2. Software utilizado y configuración', 1)
tabla(['Tarea', 'Software', 'Configuración'],
      [['Grabación', 'Audacity 4.0.2 (Windows)',
        '44 100 Hz, estéreo, 16 bit (tomas 1 y 2) o 32 bit flotante exportado a 16 bit (toma 3). Micrófono de '
        'Windows a 10 y mejoras de audio desactivadas (ganancia automática, supresión de ruido y eco). Sin '
        'efectos en Audacity'],
       ['Reproducción', 'Thomson TM 2000', 'BASS (refuerzo de graves) en OFF, función TAPE; volumen entre media '
        'vuelta y una vuelta, elegido mirando que la onda no se recorte'],
       ['Análisis del wav', '`analiza_wav.py` (Python 3, numpy, scipy)', 'Nivel, recorte, tonos guía y lectura '
        'rápida de bloques con su checksum'],
       ['Decodificación', '`decodifica_cruces.py`, `decodifica_cinta.py`, `reconstruye_bloque.py`, '
        '`lee_bloque.py`, `junta_tomas.py`, `modelo_onda_tomas.py` (propios)', 'Ver apartado 4'],
       ['Conversión del wav limpio a tzx', '`audio2tape -r` (fuse-emulator-utils 1.4.3, Linux en WSL)', 'Sobre un wav limpio generado '
        'con los bloques verificados, con 3 s de tono guía al final (cara A y Cobra)'],
       ['Montaje y retoque del tzx', '`marca_paradas.py` y `monta_tzx.py` (propios)', '1 s de pausa tras cada '
        'bloque y «parar la cinta» al final de cada programa. `monta_tzx.py` añade bloques ya leídos sin pasar '
        'por audio (1942 y la «inocentada») y un comentario con la forma de carga de 1942'],
       ['Comprobación', 'FUSE 1.10.1 (Windows) y `tzxlist`', 'Spectrum 48K, carga a velocidad real: sin '
        'carga acelerada ni atajos (`--no-fastload --no-accelerate-loader --no-detect-loader --no-traps`)']],
      [2.6, 5.2, 9.2])
pie('Tabla 1. Software de cada tarea. Los scripts propios están en la carpeta herramientas de la entrega, con un README.')
parrafo('Se probaron también wav2pzx 3.0 con tapeconv, MakeTZX y Tapir. MakeTZX no llegó a ejecutarse: el '
        'control de aplicaciones de Windows (Smart App Control) lo bloquea, igual que la versión para Windows de '
        'fuse-utils. Tapir es un editor de tzx y no convierte wav. wav2pzx se descartó por el problema 4 del '
        'apartado 3.')

# ---------------------------------------------- 3. Problemas y soluciones
doc.add_heading('3. Principales problemas y cómo se resolvieron', 1)
vineta('**1. Grabación saturada.** Con el micrófono de Windows al 50 % la onda llegaba recortada (mesetas de '
       'más de 100 muestras), y la entrada de micrófono recorta hacia −14 dB aunque el medidor de Audacity no '
       'lo marque. Se bajó el micrófono a 10 y se ajustó la rueda de volumen del radiocasete con pruebas cortas, '
       'midiendo las mesetas en el wav.')
vineta('**2. Los conversores no leían casi nada.** La primera prueba con cinta no dio ningún bloque con wav2pzx '
       'ni con audio2tape. La señal llega con pocos agudos y la onda deformada, y estos conversores, que miden '
       'los cruces por cero, confunden un bit 1 con dos bits 0 (duran lo mismo). Solución: decodificadores '
       'propios (apartado 4) y, con los bits ya verificados, un wav limpio que audio2tape sí convierte bien.')
vineta('**3. Los extremos de la cara A.** A la primera toma le faltaba el principio de la cara (el cargador de '
       'Green Beret), que sí está en la toma 2 y en las pruebas. Al final, la cinta se acaba a mitad del '
       'bloque `escape cm` de Great Escape en las tres tomas.')
vineta('**4. Un tzx con los datos bien que no cargaba.** El de wav2pzx tenía los mismos bytes, pero al volver '
       'a pasarlo a audio los bloques pequeños perdían un bit y en FUSE solo cargaba con la carga acelerada. '
       'Desde entonces un tzx solo se da por bueno si carga a velocidad real; comparar bytes no basta.')
vineta('**5. Uso de FUSE.** En Enduro y Cavelon, con carga acelerada, hay que pulsar F8 (play) cuando la cinta '
       'espera; a velocidad real la cinta solo se para en las marcas puestas entre programas. Pulsar una tecla '
       'durante la carga la interrumpe (BREAK). 1942 se carga con una orden distinta (apartado 5).')
vineta('**6. La tercera toma de la cara B salió más débil.** Con la rueda a una vuelta y el cabezal limpio, su '
       'nivel quedó 10-15 dB por debajo del de la toma 2, sin que se haya encontrado la causa. Aun así sirvió como tercer voto: confirmó los bloques ya recuperados.')

# ---------------------------------------------- 4. Recuperación
doc.add_heading('4. Recuperación de los programas problemáticos', 1)
parrafo('Aquí, decodificar es leer los bits del wav grabado para generar con ellos un wav limpio; el paso del '
        'wav limpio a tzx es una conversión, que hace `audio2tape`.')
parrafo('El guion propone repetir la grabación y la conversión cambiando los parámetros. Se hizo con la rueda '
        'de volumen y la limpieza del cabezal (tres tomas), pero la mejora vino sobre todo de procesar mejor los '
        'wav, con estos pasos:')
vineta('**Lectura bloque a bloque.** `decodifica_cruces.py` lee cada bloque varias veces con distintos filtros '
       'y solo lo da por bueno si las lecturas coinciden y el checksum es correcto. Así salieron Enduro y Cavelon.')
vineta('**Ecualización y programación dinámica.** Para los bloques largos con poca señal, `decodifica_cinta.py` '
       'y `reconstruye_bloque.py` calculan por mínimos cuadrados un filtro que deshace la deformación de la onda, '
       'con una versión lineal y otra no lineal (ocho lecturas por bloque), y buscan la secuencia de bits que '
       'mejor la explica. Con este método se leyeron Cobra y el bloque grande de 1942, sin cambiar ningún bit.')
vineta('**Reconstrucción de zonas.** Donde la señal casi desaparece, `modelo_onda_tomas.py` simula la onda de '
       'cada secuencia de bits candidata, con la deformación medida en la parte sana de alrededor, y elige la que '
       'más se parece a la grabada en las dos tomas. Rambo se recuperó así: tres zonas elegidas por la onda y una '
       'cuarta deducida de las filas vecinas del gráfico (tabla 2).')
vineta('**Varias tomas.** `junta_tomas.py` alinea las lecturas de dos o tres tomas bit a bit y, donde difieren, '
       'toma la de mejor señal (dos tomas) o la que coincide en dos de tres (tres tomas). Con la tercera toma se '
       'confirmó por mayoría el bloque `t:aspar$`, cuya pantalla de carga aparece entera (figura 2).')
tabla(['Byte', 'Cómo se eligió', 'Comprobación aparte', 'Toma 2 (reintento 7)'],
      [['23 454', 'Mejor ajuste a la onda', 'Código Z80 coherente', 'No decide: tres candidatos casi empatados'],
       ['38 311', 'Mejor ajuste a la onda', 'Tabla de direcciones con la misma pauta que sus vecinas',
        'Gana la misma secuencia'],
       ['45 091', 'Mejor ajuste a la onda', 'Gráfico simétrico', 'Lee lo mismo'],
       ['43 593', 'Filas vecinas del gráfico: `50 3D AB 56` → `60 3D B6 AA`', 'Única de 54 variantes con '
        'checksum correcto', 'Gana la misma corrección (margen 1,5 %)']],
      [1.4, 5.4, 5.4, 4.8], tam=8.5)
pie('Tabla 2. Las cuatro zonas reconstruidas del bloque de 49 054 bytes de Rambo. En las tres primeras, de 1728 '
    'combinaciones solo la mejor por la forma de la onda deja el final del bloque en su sitio; la cuarta se '
    'corrigió sabiendo ya que el checksum fallaba, así que es la menos segura.')
parrafo('Criterio de aceptación: el checksum de los bloques del Spectrum es un XOR de 8 bits y acierta por azar '
        'una de cada 256 veces, así que nunca se usó para elegir bits, solo para confirmar. Un bloque se da por '
        'recuperado si sale igual en varias lecturas sin tocar bits o si, reconstruido, el programa carga y se '
        'ejecuta en FUSE. El profesor confirmó que se pueden cambiar bits y juntar tomas si es razonable, '
        'demostrable y queda documentado, pero no inventar bloques. Los tzx se montan con los bloques en el orden '
        'de la cinta; todos salen de la toma 1 de su cara salvo 1942 y la «inocentada» (un programa casero grabado con el '
        'nombre `SUPERMAN`), que combinan las tomas 1 y 2.')
parrafo('La tabla 3 resume los once reintentos de recuperación, en el orden en que se hicieron. Cada uno está '
        'detallado, con los comandos y los resultados intermedios, en el registro de la práctica.')
tabla(['Nº', 'Programas', 'Qué se probó', 'Resultado'],
      [['1', 'Enduro, Cavelon', 'Lectura bloque a bloque y wav limpio', 'Recuperados; cargan en FUSE'],
       ['2', 'Cara B, 15:07-27:10', 'Clasificador de bits (red neuronal)', 'Sin mejora'],
       ['3', 'Rambo, Goonies, 1942, Cobra', 'Ecualizador no lineal ajustado por tramos', 'Cargador `TRANSTAPE` '
        'verificado; ningún bloque grande todavía'],
       ['4', 'Cobra', 'Lecturas del reintento 3 cortadas a 49 054 bytes', 'Recuperado sin cambiar bits'],
       ['5', 'Rambo', 'Reconstrucción de cuatro zonas', 'Recuperado (reconstruido); carga y se juega'],
       ['6', '1942, Goonies', 'Modelo de bits a onda, siguiendo la velocidad de la cinta', 'Ninguno'],
       ['7', 'Goonies, Aspar, Rambo', 'Combinación bit a bit de las tomas 1 y 2 de la cara A', '`Aspar48` y '
        '`t:aspar$` leídos; Rambo respaldado; Goonies y `codasp` no'],
       ['8', 'Green Beret', 'Búsqueda del inicio real y modelo de onda con dos tomas', 'Cargador leído; `G.1` no'],
       ['9', '1942', 'Combinación de las tomas 1 y 2 de la cara B', 'Recuperado por lectura directa'],
       ['10', 'Cara B, 10:31-27:10', 'Lectura de todos los bloques en dos tomas y modelo de onda en Moon Buggy',
        '«Inocentada» recuperada; cargadores de Atic Atac, Scuba Dive y Superman III leídos'],
       ['11', 'Las dos caras', 'Votación por mayoría con las tres tomas', 'Bloques de los tzx idénticos en la '
        'toma 3; `t:aspar$` confirmado; ningún juego nuevo']],
      [0.8, 3.6, 6.4, 6.2], tam=8.5, partir=True)
pie('Tabla 3. Reintentos de recuperación.')

# --------------------------------------------- 5. Programas y resultados
doc.add_heading('5. Programas de la cinta y resultados', 1)
parrafo('La tabla 4 compara lo que hay en la cinta con lo que pone la etiqueta. Hay programas que no aparecen en '
        'ella (Great Escape y casi toda la cara B) y uno de la etiqueta («Pool») que podría corresponder a unos '
        'bloques con las cabeceras ilegibles. Ningún bloque está grabado en turbo: todos van a velocidad estándar, también los de Enduro, que '
        'tiene su propio cargador.')
tabla(['Cara', 'Programa', 'Resultado', 'Tipo de error o forma de recuperarlo'],
      [['A', 'Green Beret', 'No recuperado', 'La señal se debilita a lo largo del bloque `G.1`; con tres tomas '
        'quedan 59 zonas sin mayoría y 30 huecos largos'],
       ['A', 'Rambo', '**Carga y se juega**', 'Bloque grande reconstruido (apartado 4)'],
       ['A', 'Goonies', 'No recuperado', 'Corte sin señal en los bytes 32 773-32 781, igual en las tres tomas'],
       ['A', 'Enduro Racer', '**Carga y se ejecuta**', 'Lectura bloque a bloque; demo en marcha'],
       ['A', 'Aspar GP Master', 'No recuperado', '`Aspar48` y `t:aspar$` leídos; en `codasp` queda una zona sin '
        'mayoría y ninguna de sus tres lecturas da el checksum'],
       ['A', '¿Pool?', 'No recuperado', 'Bloques de 22:46-23:37 (toma 1) con cabeceras ilegibles'],
       ['A', 'Cavelon («Cadelon»)', '**Carga y se juega**', 'Lectura bloque a bloque'],
       ['A', 'The Great Escape', 'No recuperado', 'La cinta se acaba a mitad de `escape cm`'],
       ['B', 'Ad Astra (resto)', '—', 'Solo su cargador: resto de una grabación anterior'],
       ['B', '1942', '**Carga y se juega**', 'Bloque grande: 8 lecturas de dos tomas idénticas, sin cambiar bits. La cabecera '
        'del BASIC es ilegible: se carga con `LOAD "" CODE : RANDOMIZE USR 16384`'],
       ['B', 'Cobra', '**Carga y se juega**', 'Lectura directa, sin cambiar bits'],
       ['B', 'Atic Atac', 'No recuperado', 'Cargador leído; faltan los bloques `"0"` y `"2"`'],
       ['B', 'Scuba Dive', 'No recuperado', 'Las tomas pierden la sincronía en el byte 37 de `DIVE`'],
       ['B', 'Superman III', 'No recuperado', 'BASIC (`SUPERMAN`, 490 bytes) recuperado juntando dos tomas; '
        'faltan el programa y la pantalla `SUPER`'],
       ['B', '«Inocentada»: programa casero grabado con el nombre `SUPERMAN`', '**Carga y se ejecuta**',
        'BASIC de 1027 bytes por lectura directa; texto del 28 de diciembre ("QUE SANTO ES"). No es Superman '
        'III: solo comparte el nombre'],
       ['B', 'Moon Buggy', 'No recuperado', 'Zonas sin señal y final del bloque perdido en las tres tomas'],
       ['B', 'Sin identificar (10:31-14:44 y 26:25-27:10)', 'No recuperado', 'Cabeceras ilegibles']],
      [1.1, 3.8, 3.0, 9.1], tam=8.5, partir=True)
pie('Tabla 4. Programas encontrados en la cinta, en su orden (los bloques sin identificar, al final). Los recuperados cargan a velocidad real desde el tzx '
    'final de su cara.')
parrafo('De los programas de la etiqueta, los que presumiblemente se grabaron a propósito, se han recuperado 5 '
        'de 9; de los 7 que no figuran en ella, 1 (tabla 5). De Ad Astra solo queda el cargador, resto de una '
        'grabación anterior; de los demás no se puede saber si se grabaron a propósito o quedaron de grabaciones '
        'anteriores, porque sus cabeceras están completas.')
tabla(['', 'En la etiqueta', 'Recuperados'],
      [['Cara A', '7 (6 a bolígrafo y «Pool» a lápiz)', '3: Rambo, Enduro Racer, Cavelon'],
       ['Cara B', '2', '2: 1942, Cobra'],
       ['**Total**', '**9**', '**5 (5 de los 8 a bolígrafo)**'],
       ['Fuera de la etiqueta', '7: Great Escape, Ad Astra (resto), Atic Atac, Scuba Dive, Superman III, '
        '«inocentada», Moon Buggy', '1: la «inocentada»']],
      [3.2, 8.3, 5.5], tam=8.5)
pie('Tabla 5. Programas recuperados según figuren o no en la etiqueta.')
parrafo('Hasta llegar a los tzx finales hubo nueve conversiones. Las seis primeras, de prueba, se hicieron '
        'con wav2pzx y tapeconv y se sustituyeron por el problema 4 del apartado 3. `caraA.tzx` sale de la '
        'conversión 7: `audio2tape -r` sobre el wav limpio de la toma 1 y después `marca_paradas.py`. `caraB.tzx` '
        'parte de la misma conversión para Cobra; 1942 y la «inocentada» se leyeron más tarde combinando las tomas '
        '1 y 2 y se añadieron como bloques estándar sin pasar por audio, en el orden de la cinta. Los bloques de '
        'los dos tzx se comparan byte a byte con los decodificados, y `monta_tzx.py` vuelve a montar `caraB.tzx` '
        'idéntico a partir de ellos.')
parrafo('Cada tzx se recorrió entero en FUSE como pide el guion: reset, `LOAD ""` y Enter para cada programa '
        '(F8 para seguir la cinta tras cada marca de parada). `caraA.tzx` tiene 18 bloques de datos: Rambo (5), '
        'Enduro (7) y Cavelon (6). `caraB.tzx` tiene un comentario y 11 bloques de datos: 1942 (4), Cobra (5) '
        'y la «inocentada» (2). `tzxlist` da todos los checksums como correctos. La figura 1 muestra los seis '
        'programas en FUSE; el anexo recoge otras pantallas y la lista de '
        'bloques de los dos tzx (tablas A1 y A2). En total se hicieron 25 pruebas de carga, primero con '
        'tzx de prueba y carga acelerada y al final con los tzx definitivos a velocidad real.')
mosaico([[('rambo_partida.png', 'Rambo'), ('enduro_demo.png', 'Enduro Racer'), ('cavelon_partida.png', 'Cavelon')],
         [('1942_partida.png', '1942'), ('cobra_partida.png', 'Cobra'), ('inocentada_inicio.png', '«Inocentada»')]],
        'Figura 1. Los seis programas recuperados, cargados a velocidad real en FUSE desde caraA.tzx y caraB.tzx.', ancho=4.6)
figura(['aspar_pantalla_reconstruida.png'], 'Figura 2. Pantalla de carga de Aspar GP Master dibujada con los bytes '
       'de t:aspar$ votados con tres tomas. El juego no carga porque falta el bloque codasp.', ancho=4.6)

# --------------------------------------------- 6. Reparto y dedicación
doc.add_heading('6. Reparto de tareas y dedicación', 1)
parrafo('La práctica es individual: Paula Melero y Ainhoa Romero la hicieron en la sesión de prácticas mientras '
        'yo estaba en Noruega, así que la he hecho y entregado por mi cuenta. La cinta, el radiocasete y el cable '
        'son material de la universidad que me prestó el profesor para la práctica. La tabla 6 recoge las horas '
        'aproximadas de trabajo por tarea, entre el 28 de noviembre y el 4 de diciembre. No cuenta el tiempo de reproducción '
        'de la cinta (unos 30 minutos por toma y cara), en el que solo había que vigilar el radiocasete.')
tabla(['Tarea', 'Horas'],
      [['Preparación: lectura del guion, plan e instalación y prueba del software', '3'],
       ['Conexión, ajuste del nivel y pruebas cortas', '2,5'],
       ['Grabación de las tres tomas de cada cara (sin contar la reproducción)', '1'],
       ['Análisis de las tomas, decodificación, reconstrucción y combinación de tomas', '11'],
       ['Creación de los tzx y pruebas de carga en FUSE', '3'],
       ['Capturas y memoria', '3'],
       ['**Total**', '**23,5**']],
      [12, 3])
pie('Tabla 6. Dedicación aproximada por tarea, en horas.')

# --------------------------------------------- 7. Ficheros entregados
doc.add_heading('7. Ficheros entregados', 1)
vineta('`SL-P4-901421.zip`: esta memoria en PDF, los ficheros `caraA.tzx` y `caraB.tzx` y la carpeta `herramientas`.')
p = vineta('Grabaciones: un zip con las seis tomas en wav (unos 1,9 GB, que no caben en la entrega), de '
           '44 100 Hz, 16 bit, estéreo y unos 30 min cada una, en ')
if DRIVE:
    enlace(p, DRIVE)
else:
    p.add_run('[ENLACE DE DRIVE POR COMPLETAR]')
p.add_run('.')
vineta('Scripts propios: carpeta `herramientas` de la entrega, con un README que explica qué hace cada uno y '
       'cómo se ejecuta.')

# ------------------------------------------- 8. Uso de herramientas de IA
doc.add_heading('8. Uso de herramientas de IA', 1)
parrafo('El uso de IA es libre en la asignatura y la he usado como una herramienta más, igual que Audacity, '
        'FUSE o los conversores. Las ideas y el enfoque del trabajo son míos: ajustar el nivel antes de tocar la '
        'cinta, cuándo grabar otra toma, juntar las tomas de una misma cara o votar con tres, y qué hacer con '
        'cada programa que fallaba. La IA me ha servido para pasar esas ideas a código más deprisa (los scripts '
        'de análisis, decodificación y combinación de tomas), analizar los wav, manejar FUSE desde scripts en las '
        'pruebas de carga, extraer los requisitos del guion y redactar borradores de esta memoria, que he '
        'revisado y corregido. Los resultados los he comprobado yo, en las sesiones y por mi cuenta fuera de '
        'ellas: ningún bloque se ha dado por bueno sin su checksum y varias lecturas o tomas, y ningún programa '
        'sin cargarlo a velocidad real en FUSE. La cinta y el radiocasete los he manejado solo yo, y las '
        'decisiones (qué grabar, qué bloques aceptar y qué cambios de bits documentar) son mías. Los scripts '
        'solo usan librerías conocidas (numpy, scipy y python-docx) y no copian código de otros proyectos.')

# ------------------------------------------------------------ Anexo
anexo = doc.add_section(WD_SECTION.NEW_PAGE)
doc.add_heading('Anexo. Otras capturas', 1)
parrafo('Pantallas de los programas recuperados, cargados a velocidad real en FUSE desde los tzx finales.')
mosaico([[('anexo_rambo_menu.png', 'Rambo: menú'), ('anexo_enduro_creditos.png', 'Enduro Racer: créditos'),
          ('anexo_cavelon_carga.png', 'Cavelon: pantalla de carga')],
         [('anexo_cavelon_menu.png', 'Cavelon: menú'), ('anexo_1942_orden_carga.png', '1942: orden de carga'),
          ('anexo_1942_menu.png', '1942: menú')],
         [('anexo_cobra_menu.png', 'Cobra: menú'), ('anexo_inocentada_texto.png', '«Inocentada»: texto'),
          ('anexo_inocentada_fin.png', '«Inocentada»: final')]],
        'Figura 3. Otras pantallas de los programas recuperados.', ancho=5)


def bloques_tzx(ruta, programas):
    """Filas de la tabla de bloques de un tzx: nº de bloque (como tzxlist), contenido, bytes y programa."""
    import struct
    b = open(os.path.join(RAIZ, 'tzx', ruta), 'rb').read()
    filas, i, n, prog = [], 10, 0, iter(programas)
    actual = next(prog)
    while i < len(b):
        t = b[i]
        if t == 0x10:
            l = struct.unpack('<H', b[i + 3:i + 5])[0]
            d = b[i + 5:i + 5 + l]
            if d[0] == 0 and l == 19:
                tipo = {0: 'Program', 3: 'Bytes'}.get(d[1], 'tipo %d' % d[1])
                filas.append([str(n), 'Cabecera `%s: "%s"`' % (tipo, d[2:12].decode('latin1').strip()), '19', actual])
            else:
                filas.append([str(n), 'Datos', '{:,}'.format(l).replace(',', ' '), actual])
            i += 5 + l
        elif t == 0x20:
            filas.append([str(n), 'Parar la cinta (0x20)', '—', actual])
            actual = next(prog, actual)
            i += 3
        elif t == 0x30:
            filas.append([str(n), 'Comentario (0x30): forma de carga de 1942', '—', '1942'])
            i += 2 + b[i + 1]
        else:
            raise SystemExit('bloque 0x%02x no previsto en %s' % (t, ruta))
        n += 1
    return filas


parrafo('Bloques de los dos tzx entregados, en el orden en que los lista `tzxlist`. Todos los bloques de datos son '
        'estándar (0x10, con 1 s de pausa) y su checksum es correcto. Los bytes incluyen el flag y el checksum.')
for ruta, programas, num in (('caraA.tzx', ['Rambo', 'Enduro Racer', 'Cavelon'], 1),
                             ('caraB.tzx', ['1942', 'Cobra', '«Inocentada»'], 2)):
    t = tabla(['Nº', 'Bloque', 'Bytes', 'Programa'], bloques_tzx(ruta, programas), [1, 8.5, 2, 3.5], tam=8,
              partir=True)
    if num == 2:   # la tabla de la cara B empieza en página nueva, sin dejar la cabecera sola
        t.rows[0].cells[0].paragraphs[0].paragraph_format.page_break_before = True
    pie('Tabla A%d. Bloques de %s.' % (num, ruta))

# Portada sin número; el anexo sigue la numeración del cuerpo. Las secciones se toman al final:
# add_section deja siempre la última en el sectPr del cuerpo del documento.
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
cp.title = 'Memoria de la Práctica 4 — Sistemas Legados'
cp.author = 'Imad Habib Jali (901421)'
cp.last_modified_by = cp.author
cp.comments = ''
cp.keywords = ''
cp.subject = 'Sistemas Legados, curso 2026-27'

doc.save(SALIDA)
print(SALIDA)
