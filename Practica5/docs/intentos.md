# Práctica 5 — Intentos y horas

Registro de todos los intentos (también los que no llevan a ningún sitio, R13) y del tiempo empleado (R18). Horas aproximadas.

## Horas

| Fecha | Persona | Apartado | Tarea | Horas |
|---|---|---|---|---|
| 2026-12-12 | Imad | — | Lectura del guion, extracción del material y planificación | |

## 1. legado1.bin (Paula)

_Pendiente de recibir._

## 2. legado2.bin (Ainhoa)

_Pendiente de recibir._

## 3. legado3.bin (Imad)

| N.º | Fecha | Qué se intentó | Resultado |
|---|---|---|---|
| 1 | 2026-12-12 | Análisis sin ejecutar: `file`, `strings`, cabecera SNA, descompresión del bloque `MEM0` (`herramientas/sna_mem0.py`) y dibujo de la pantalla guardada (`herramientas/sna_pantalla.py`) | Snapshot SNA v3 de CPC 6128 creado con Arnold; 64 KB en RLE (37.761 → 65.536 bytes). PC=`2D97h` dentro de una rutina que borra la pantalla (`LD HL,C000h`), por eso la pantalla guardada está vacía. Modo 1, ROMs desactivadas. «COPYRIGHT 1984 A.C.G.» en `327Fh` (Ultimate Play the Game). Sin indicios de protección. No se identifica el juego sin ejecutarlo. |
| 2 | 2026-12-12 | Cargar el snapshot en Caprice32 (rama `latest`, commit `5fb4644` del 2026-11-26), compilado en WSL, con capturas automáticas (`-a` con `CAP32_DELAY`/`CAP32_SCRNSHOT`) sobre una copia `legado3.sna` | Falla: «Error loading snapshot: zero size» (`src/slotshandler.cpp:790`). Caprice32 solo lee la memoria sin comprimir: mira el tamaño de RAM de la cabecera (`6Bh` = 0 en este fichero) y no entiende el bloque `MEM0` comprimido de la versión 3. El emulador arranca en BASIC sin el juego (`capturas/legado3/i2-caprice32-sin-juego.png`). |
| 3 | 2026-12-12 | Convertir una copia: `herramientas/sna_descomprime.py` deja la cabecera v3, pone `6Bh` = 64 KB y añade la RAM descomprimida (65.792 bytes). Cargarla en Caprice32 | **Carga.** Es **Knight Lore** (Ultimate Play the Game, «© 1984 A.C.G.»): menú con 1 Keyboard, 2 Joystick, 3 Directional control, 0 Start game (`capturas/legado3/i3-knight-lore-menu.png`). El original no cambia (sha256 `f42af4fe…`). |
| 4 | 2026-12-12 | Empezar la partida con `-a "…1…0…"` (una pulsación de cada tecla) | No arranca: sigue en el menú. Caprice32 mantiene la tecla 1-2 cuadros y el juego no la detecta. |
| 5 | 2026-12-12 | Igual, pero con 40 pulsaciones seguidas de `0` | **Empieza la partida**: Sabreman en la primera sala, 4 vidas, «DAY 00» (`capturas/legado3/i5-knight-lore-partida.png`). |
| 6 | 2026-12-12 | Buscar las teclas: una partida con ráfagas de 50 pulsaciones de q, w, e, a, s, z, x, m y una captura tras cada ráfaga | El juego responde: tras `q` Sabreman cambia de sala (castillo rojo) y pierde vidas en los pinchos (04 → 02). Las teclas se mezclan entre sí y no se puede saber qué hace cada una (`capturas/legado3/i6-rafaga-teclas.png`). Además, la última captura antes de `CAP32_EXIT` se pierde. |
| 7 | 2026-12-12 | Cada tecla (q w e r a s z x espacio) por separado, desde el inicio, 25 pulsaciones, captura antes y después. Dos repeticiones fallidas: capturas en el mismo segundo (se sobrescriben) y sin pausa antes de salir | Resultado provisional (`capturas/legado3/i7-prueba-teclas.png`): **q, w, e, r, a, s** hacen andar a Sabreman hacia delante (hacia el arco de arriba a la izquierda); **z, x** lo giran sin moverlo; **espacio**, sin cambio claro (¿salto?). Falta confirmarlo jugando con las teclas mantenidas (pendiente: `xdotool`). |

## 4. Canción Text Assist

| N.º | Fecha | Quién | Qué se intentó | Resultado |
|---|---|---|---|---|
