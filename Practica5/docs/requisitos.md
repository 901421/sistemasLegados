# Práctica 5 — Requisitos

Guion: `Practica_5_2026_2027.pdf` (1 página), sha256 `7d37c948dd063f44ca3d1d3dfb89832f25e6699df050d6e6355b874445259bb9`.
Markdown de trabajo: `docs/fuente/Practica_5_2026_2027.md` (la Figura 1.a es imagen y no aparece en el markdown; ver el PDF).

## Estructura del guion (orden y nombres exactos)

1. Objetivo
2. Descripción
   1. legado1.bin (juego vectorial 3D, Figura 1.a)
   2. legado2.bin (gestor de *stocks*, Figura 1.b)
   3. legado3.bin (sin información)
   4. Canción en euskera para «Text Assist» (SB.txt → mp3)
3. Documentación
4. Notas al pie 1 y 2

## Tabla de requisitos

| ID | Apartado | Requisito | Cita | Ubicación | Tipo | Estado | Evidencia |
|---|---|---|---|---|---|---|---|
| R1 | Objetivo | Entregar un único fichero `SL-P5-02.zip` (o .rar) | «Fichero a enviar: SL-P5-nn.zip/rar (nn: número de grupo)» | p. 1, Objetivo, viñeta 2 | Explícito | Pendiente | |
| R2 | Objetivo | Entregar antes del jueves 17-12-2026 | «Fecha límite: Jueves 17 diciembre» | p. 1, Objetivo, viñeta 2 | Explícito | Pendiente | |
| R3 | Descripción | Poner en marcha las cuatro aplicaciones | «Se desea poner en marcha cuatro aplicaciones» | p. 1, Descripción, párr. 1 | Explícito | **Cumplido** | Las cuatro en marcha: R6 (legado1), R7 (legado2), R8 (legado3), R9-R10 (canción). Comprobado en `/verificar` del 2026-12-16. |
| R4 | Descripción | Si una aplicación exige mochila, parchear directamente el ejecutable para saltar la comprobación | «habrá que modificar directamente el fichero ejecutable para evitar dichas comprobaciones de seguridad y conseguir que se ejecute correctamente» | p. 1, Descripción, párr. 1 | Explícito (a qué binario aplica: Ambiguo) | **Cumplido** | Solo legado2 tiene mochila (llave en el puerto paralelo `0x378`, espera `0x4D`). Parche de Ainhoa en `parches/legado2-modificado.bin`: en `0x08048A5F` (offset `0xA5F`, posiciones 2656-2660 de `cmp`, que cuenta desde 1) `E8 F0 FC FF FF` (`call inb`) → `B8 4D 00 00 00` (`mov eax,0x4d`); comprobado el 2026-12-16 con `cmp -l` (5 bytes) y `objdump` en los dos binarios. sha256 original `ade2ac78…7d33`, parcheado `9def23cb…cd89`. legado1 y legado3 sin protección (intento 5 de legado1; intento 1 de legado3). |
| R5 | Descripción | Identificar arquitectura y sistema de cada binario | «ni tan siquiera se conocen las arquitecturas y sistemas operativos para los que fueron desarrolladas» | p. 1, Descripción, párr. 1 | Implícito | **Cumplido** | legado3: snapshot SNA v3 de Amstrad CPC 6128 (`docs/intentos.md`, intento 1). legado1: imagen de disquete Macintosh HFS «Games #3» para Mac 68k (Macintosh Plus), con *The Colony* (`docs/intentos.md`, legado1, intento 1; `capturas/legado1/i1-file-strings.png`). legado2: ELF 32 bits Intel 80386 para GNU/Linux 2.6.15, dinámico, con símbolos (`file`, comprobado el 2026-12-16; intento 1 de legado2). |
| R6 | 1. legado1.bin | Ejecutar legado1.bin hasta mostrar la pantalla de la Figura 1.a | «La primera aplicación (fichero “legado1.bin”) corresponde a una especie de juego vectorial en 3D» + nota 1 «Una vez se muestren las pantallas indicadas en la Figura 1, objetivo conseguido» | p. 1, punto 1 y nota 1 | Explícito | **Cumplido** | *The Colony* en Mini vMac 36.04 (ROM del Macintosh Plus) arrancando con System 6.0.8 y montando `legado1.bin` después: `capturas/legado1/i6-escritorio-games3.png` (volumen «Games #3») e `i6-the-colony.png` y vídeo `videos/ejecucion-legado1.mp4` (61 s) (misma pantalla de juego que la Figura 1.a: vista vectorial en alambre, panel izquierdo y brújula; otra sala). Intentos 1-7 de Paula en `docs/intentos.md`. Sin mochila (R4 no aplica). El original de `binarios/` coincide con el del `.rar` (sha256 `634ba956…5094`, comprobado el 2026-12-16). |
| R7 | 2. legado2.bin | Ejecutar legado2.bin hasta mostrar el menú de la Figura 1.b | «La segunda aplicación (fichero “legado2.bin”) es un gestor de stocks del que sólo se conoce su menú principal» + nota 1 | p. 1, punto 2 y nota 1 | Explícito | **Cumplido** | `parches/legado2-modificado.bin` en WSL muestra «Llave de proteccion encontrada» y el menú `*** STOCKS ****` con las 7 opciones de la Figura 1.b: `capturas/legado2/menu-stocks.png` y vídeo `videos/ejecucion-legado2.mp4` (27,2 s, sale con la opción 7). Diagnóstico previo: `primera-ejecucion.png`, `diagnostico-strace.png` (`ioperm` → ENOSYS), `diagnostico-gdb.png` (`in al,dx` con DX=0x378). Intentos 1-14 de Ainhoa en `docs/intentos.md`. |
| R8 | 3. legado3.bin | Ejecutar legado3.bin | «De la tercera aplicación (fichero “legado3.bin”) no se dispone de ninguna información» | p. 1, punto 3 | Ambiguo (criterio de éxito) | **Cumplido** | Knight Lore (Ultimate, 1984) en Caprice32 tras convertir el snapshot (`herramientas/sna_descomprime.py`); partida jugada con teclado, dos salas y paso de los días: `videos/legado3-knight-lore.mp4`, `videos/legado3-knight-lore-recorrido.mp4`, `capturas/legado3/`; intentos 1-12 en `docs/intentos.md`. |
| R9 | 4. Canción | Hacer que el ordenador cante SB.txt con Text Assist (que no tenemos) | «El objetivo es conseguir que podamos volver a escuchar al ordenador cantar esa canción» | p. 1, punto 4 | Explícito (motor: Ambiguo) | **Cumplido** | Creative TextAssist original con el módulo de español (disco «CAS-TAS-01-SPN» del SB32 PnP en español) en Windows 3.1 sobre DOSBox-X, sin chip ASP; canta `SB.txt` (melodía comprobada: intervalos y rango de 15 semitonos). `docs/intentos.md`, canción, intentos 1-19; `capturas/cancion/i19-*`. |
| R10 | 4. Canción | Grabar la canción y obtener un mp3 | «grabarla, y obtener un fichero mp3 de la misma» | p. 1, punto 4 | Explícito | **Cumplido** | Grabado con el audio «disk» de SDL (todo lo que suena en DOSBox-X); `cancion/cancion-euskera.mp3`, 22,9 s, 192 kbps, mezclador de DOSBox-X a 11.025 Hz para no añadir ruido de remuestreo (intento 20; `ffprobe`). |
| R11 | 4. Canción | No editar SB.txt | «No se permite editar el fichero que describe la canción» | p. 1, punto 4 | Explícito | **Cumplido** | sha256 de `SB.txt` y de la copia `C:\\SB.TXT` = `afe04a7d…` antes y después; las pruebas de diagnóstico se hicieron sobre copias aparte (intento 16). |
| R12 | Documentación | Documento de 4-6 páginas aprox. con el proceso seguido (pasos, problemas) | «Redactar un documento de 4-6 páginas aprox. detallando el proceso seguido para la puesta en marcha de las aplicaciones (pasos dados, principales problemas, etc.)» | p. 1, Documentación | Explícito | **Cumplido** | `docs/memoria-SL-P5-02.pdf`: cuerpo de 5 páginas numeradas (secciones 1-8) + anexos A y B; proceso, pasos y problemas por aplicación en secciones 2-5. |
| R13 | Documentación | Incluir todos los intentos, también los fallidos | «incluyendo todos los intentos realizados (aunque no hayan llevado a ningún sitio)» | p. 1, Documentación | Explícito | **Cumplido** | `docs/memoria-SL-P5-02.pdf`, anexo A: los 63 intentos de `docs/intentos.md` (7 + 14 + 12 + 30), generado desde el propio registro. |
| R14 | Documentación | Información gráfica: diagramas, esquemas, capturas, vídeos | «información gráfica (diagramas, esquemas, capturas de pantalla, vídeos, etc.)» | p. 1, Documentación | Explícito | **Cumplido** | `docs/memoria-SL-P5-02.pdf`: figuras 1-6 (2 diagramas: `capturas/memoria/`), anexo B; vídeos en `videos/` (4). |
| R15 | Documentación | Incluir el mp3 de la canción | «y el mp3 obtenido con la canción» | p. 1, Documentación | Explícito | **Cumplido** | `cancion/cancion-euskera.mp3` (22,9 s, 192 kbps, decodifica sin errores); citado en las secciones 5 y 8 de la memoria; va en el zip. |
| R16 | Documentación | Describir y referenciar las herramientas usadas | «describir y referenciar las herramientas utilizadas» | p. 1, Documentación | Explícito | **Cumplido** | `docs/memoria-SL-P5-02.pdf`, sección 6, tabla 3: 13 herramientas con su referencia; scripts propios en `herramientas/` con `README.md`. |
| R17 | Documentación | Reparto de trabajo | «reparto de trabajo» | p. 1, Documentación | Explícito | **Cumplido** | `docs/memoria-SL-P5-02.pdf`, sección 7: reparto por binario, canción y memoria. |
| R18 | Documentación | Tiempo empleado | «tiempo empleado» | p. 1, Documentación | Explícito | **Cumplido** | `docs/memoria-SL-P5-02.pdf`, sección 7, tabla 4: 38,5 h (Imad 17,5 · Paula 8,5 · Ainhoa 12,5), igual a la suma de `docs/intentos.md`. |
| R19 | Documentación | Otra información de interés | «y cualquier otra información que se considere de interés» | p. 1, Documentación | Explícito (opcional) | **Cumplido** | `docs/memoria-SL-P5-02.pdf`: sección 8 (ficheros entregados), explicación del ruido y de los «microcortes» (sección 5), defecto de `scanf` de legado2 (sección 3). |

## Restricciones

- **No se puede editar `SB.txt`** (R11). Comprobar el sha256 antes de entregar: `afe04a7d56cc24c81e695c7d2f1ff23eb96d4b525f96e8521b73edc91eba1adb`.
- La protección por mochila se salta **modificando el ejecutable** (R4), no con otro método.
- No se fija lenguaje, herramientas ni emuladores.

## Entregables y fechas

- `SL-P5-02.zip` (o .rar), grupo 02, antes del **jueves 17-12-2026**. El guion no dice el medio de envío (en prácticas anteriores fue correo + Drive).
- Contenido: el documento (4-6 págs.) y el mp3 (R15). El guion no dice si hay que incluir el binario parcheado ni las capturas o vídeos sueltos.

## Ambigüedades (resueltas en la fase 4, 2026-12-12)

| ID | Cita | Decisión |
|---|---|---|
| A1 | «De la tercera aplicación (fichero “legado3.bin”) no se dispone de ninguna información» | Llegar al máximo posible: arrancar y jugar si se puede; si no, pantallazo. Si no se logra, documentar todo lo intentado (indicación del profesor). |
| A2 | «podría ocurrir que alguna de ellas necesitara […] mochilas» | Parchear solo el binario que lo exija; el binario parcheado va en el zip y la memoria lista los bytes cambiados (dirección, antes, después). |
| A3 | «para la aplicación “Text Assist” […] del que no disponemos» | Text Assist original en Windows emulado con SB16. Otro motor solo si es imposible, documentado. No se consulta al profesor: lo no conseguido se documenta. |
| A4 | «Se desea poner en marcha cuatro aplicaciones» | La cuarta aplicación es la canción (Text Assist + SB.txt). |
| A5 | «4-6 páginas aprox.» | Cuerpo de 4-6 páginas + anexo técnico corto. |
| A6 | «Fichero a enviar: SL-P5-nn.zip/rar» | Zip con memoria PDF, mp3, binario(s) parcheado(s) y vídeos. Envío por correo con enlace de Drive. |

Pendientes de preguntar al profesor: ninguna.

## Primer vistazo a los binarios (solo `file` y `strings`, nada ejecutado)

| Fichero | Tamaño | Qué parece | Pista |
|---|---|---|---|
| legado1.bin | 1.474.560 B | Imagen de disquete Macintosh HFS de 1,44 MB, arrancable, volumen «Games #3» | Emulador de Mac 68k (Mini vMac / Basilisk II) |
| legado2.bin | 7.907 B | ELF 32 bits i386 Linux, enlazado dinámicamente, sin strip | Importa `ioperm`: acceso a puertos, probable mochila en el puerto paralelo (R4) |
| legado3.bin | 38.025 B | Cabecera `MV - SNA`: snapshot de Amstrad CPC | Texto «COPYRIGHT 1984 A.C.G.» (Ultimate Play the Game) y «Arnold» |
