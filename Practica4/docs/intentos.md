# Práctica 4: registro de tomas, conversiones y pruebas de carga

Se rellena en cada intento, en el momento. Es la base de los apartados de problemas, resultados y reintentos de la memoria (R16, R20, R21, R23, R24).

## Material
- Cinta (lo que pone la etiqueta y la carátula, cara A y B): Shibata C/60 (2 x 30 min). Fotos del 2026-11-30, antes de reproducirla: `img/Cara1.jpeg`, `img/Cara2.jpeg`, `img/Interior.jpeg`.
  - Cara A: «Green Beret» (rojo), tachón rosa, «12» (rosa); «Goonies», «Enduro Racer», «Aspar GP», «Rambo», «Cadelon» (azul); «Pool» (lápiz). Lectura dudosa: «Goonies» (retocado), «Cadelon» y una palabra sobrescrita junto a «Rambo» (¿Pool?, ¿Robot?).
  - Cara B: «1942», «Cobra» (parece «Cobro») (azul); «3 -» (lápiz).
  - Carátula: no lista programas; garantía de Lauson S.A., serie NX227.
  - Estado inicial: carrete lleno a la izquierda con la cara A hacia arriba (al principio de la cara A o muy cerca); buen aspecto por la ventana.
- Reproductor (marca y modelo): Thomson TM 2000, «AM/FM portable radio cassette recorder»; etiqueta trasera: Radiocassette Thomson (B), AJ BJ SO012523 MT22 11. Salida: PHONES. El botón BASS (Extra Bass Boost) estaba en ON y se ha puesto en OFF.
- Protección de la cinta: pestañas antiborrado enteras en las dos esquinas (según Imad); no está protegida contra grabación.
- Cable y conexión: cable en Y con una clavija de 3 rayas (4 contactos), otra negra de 2 rayas y otra amarilla de 1 raya. Pruebas del 2026-11-30, con la radio y sin cinta:
  - Prueba 1: la clavija «negra grande» (auriculares y micro, según Imad) en PHONES. Windows activa «Headphone» y la entrada «Headset Microphone» sigue desconectada: no hay entrada utilizable.
  - Prueba 2: clavija de 3 rayas en el portátil y amarilla en PHONES. Windows activa la entrada «Headset Microphone (Realtek)». Falta comprobar que llega la señal de la radio.
- PC y entrada de sonido: HP Victus 15-fb0xxx, Realtek Audio; conector combinado de auriculares y micrófono. Micrófono interno: AMD Audio Device.

## Tomas de audio (paso 1)
| Toma | Fecha | Cara | Fichero | Audacity (Hz / bits / canales) | Nivel de pico | Ajustes (volumen, tono, balance, limpieza del cabezal) | Observaciones |
|---|---|---|---|---|---|---|---|
| Prueba | 2026-11-30 | A | `PruebaCinta.wav` | 44100 / 16 / 2 | unos -23 dB en la cinta | micro a 10, BASS OFF; alcohol sin constancia | 82,86 s; la señal se corta en 79,3 s. Ver pruebas con cinta |
| Prueba | 2026-12-01 | A | `pruebaCintaFinal.wav` | 44100 / 16 / 2 | unos -46 dB en la cinta | igual; cabezal limpiado con alcohol isopropílico | 60,15 s; parada por Imad. Demasiado floja |
| Prueba | 2026-12-01 | A | `PruebaRueda.wav` | 44100 / 16 / 2 | de -29 a -13 dB | rueda del mínimo al máximo | 21,12 s; elección de la rueda |
| caraA-toma1 | 2026-12-01 | A | `caraA-toma1.wav` | 44100 / 16 / 2 | entre -20 y -32 dB según el programa | segunda media vuelta, un poco menos (recomendada; posición real por confirmar); cabezal limpiado con alcohol isopropílico antes de grabar (según Imad, 2026-12-04) | 29 min 17 s. Falta el principio de la cara. SHA-256 `4d5ecb4b92f9136dfbc3e5c80e0c6333e7b7490c150b76db12ee1fa1e8f0a729` |
| caraA-toma2 | 2026-12-02 | A | `CaraA-toma2.wav` | 44100 / 16 / 2 | pico -12,1 dBFS, sin saturar; nivel por minuto igual al de caraA-toma1 (±1,5 dB) | rueda VOLUME a media vuelta y cuarto; cabezal sin limpiar antes de esta toma | 29 min 55 s. Empieza unos 34 s antes que caraA-toma1: incluye el principio de la cara. Velocidad un 0,25 % distinta (unos 4 s en 28 min). SHA-256 `fa351b09a57a63a11d903cd2fe44dabe4bea18e261e735cf40e25adb8c1c63e7` |
| caraB-toma1 | 2026-12-01 | B | `caraB-toma1.wav` | 44100 / 16 / 2 | entre -15 y -27 dB según el programa | los de caraA-toma1 (rueda sin mover, según lo pedido) | 29 min 56 s. SHA-256 `5b8ab8c8d7816a46431bd9bc1c03c37552b90d6c690e6f914e20bc9763087429` |
| caraB-toma2 | 2026-12-02 | B | `caraB-toma2.wav` | 44100 / 16 / 2 | pico -12,1 dBFS, sin saturar; nivel por minuto 1-2 dB por debajo de caraB-toma1 | rueda VOLUME a media vuelta y cuarto; cabezal sin limpiar (según Imad) | 29 min 55 s. Grabada por Imad fuera de la sesión de análisis. Se analiza después de la cara A. SHA-256 `f264165a147ccc8db328a3091c639b86c138a5f2e8c91e7b3cf9874ed748a20f` |
| caraB-toma3 | 2026-12-03 | B | `caraB-toma3.wav` | grabada a 44100 / 32 flotante / 2; exportada a 44100 / 16 / 2 | pico -11,9 dBFS (golpes sueltos); nivel por minuto de -40 a -57 dBFS, 10-15 dB por debajo de caraB-toma2 | rueda VOLUME a una vuelta; cabezal limpiado con alcohol isopropílico; cinta sin problemas (según Imad) | 29 min 46 s. Grabada a las 20:34, antes que la A. Tono guía a 16,8 dB sobre el ruido (32-34 dB en las tomas 1 y 2): causa sin aclarar. SHA-256 `e88c8a14dcd84609d21a1f6fab35f676f87c5cf2e223ca170c916fa5ea242618` |
| caraA-toma3 | 2026-12-03 | A | `caraA-toma3.wav` | grabada a 44100 / 32 flotante / 2; exportada a 44100 / 16 / 2 | pico -10,3 dBFS, sin muestras a fondo de escala; nivel por minuto de -15 a -24 dBFS (unos 20 dB más que caraA-toma1) | los de caraB-toma3 | 29 min 49 s, desde el principio de la cara. Pocas decenas de tramos de 3 muestras iguales en la cresta (minutos 0, 4 y 20-24): sin efecto medible en los bloques. Canales: diferencia de hasta 42 unidades (antes, hasta 7), probablemente por la conversión al exportar. SHA-256 `4a93ee3d03513125df713b97011293c1726192efcf79d930af19633bfbf95b39` |

Pruebas de nivel **con la radio, sin cinta** (2026-11-30, `Practica4/grabaciones/`, entrada «Headset Microphone», mejoras de Windows desactivadas en la lectura posterior a la prueba 2). Los dos canales son iguales (mono duplicado).

| Prueba | Fichero | Formato y duración | Pico | Nivel medio (rms) | Muestras > 95 % | Tramos planos (≥ 3 muestras) | Meseta más larga | Resultado |
|---|---|---|---|---|---|---|---|---|
| 1 | `grabacion-prueba.wav` | 44100 Hz, 16 bit, 2 canales, 15,46 s | -0,05 dB | -5,2 dB | 11,5 % | 3343 | 112 muestras | Saturada |
| 2 | `grabacion-prueba2.wav` (micro de Windows al 50 %, +1,5 dB) | 44100 Hz, 16 bit, 2 canales, 17,54 s | -0,05 dB | -3,3 dB | 20,1 % | 7778 | 121 muestras | Saturada |

Causa probable: PHONES da demasiado nivel para la entrada de micro. Las mesetas inclinadas apuntan a un recorte en la entrada, que no se arregla después en Audacity. La posición del volumen del Thomson no consta.

- **Prueba 3** (`grabacion-prueba3.wav`, 17,67 s, micro de Windows a 10 según Imad): pico -10,6 dB, rms -14,2 dB, 0 % de muestras > 95 %, pero la onda sigue recortada: tope negativo casi constante (-0,286 a -0,294), mesetas de hasta 135 muestras y pico menos rms de solo 3,6 dB. El medidor la daba por buena. El recorte es anterior al control de nivel de Windows.
- **Prueba 4** (`prueba4.wav`, 21,89 s, micro a 10; volumen del Thomson desde el mínimo y subiendo):
  - 0-6,5 s, volumen al mínimo: rms -71/-73 dB, zumbido débil de 100 Hz. Imad gritó al lado del portátil y no se registra: no se cuela el micro interno.
  - 9-13 s: picos de -14 a -16 dB, pico menos rms de unos 10 dB: limpio.
  - Desde 13,5 s (picos de unos -14 dB) empieza el recorte, y desde 16 s la onda está muy aplastada (pico menos rms de 2,4-5 dB).
  - Conclusión: lo decisivo es el volumen del Thomson. Objetivo para la cinta: picos entre -20 y -16 dB.
- **Prueba 5**, misma posición de la rueda (según Imad) y micro de Windows distinto:
  - `prueba5-10.wav` (20,69 s, micro a 10): rms -19,8 dB, picos por medio segundo de -10,5 a -13,4 dB, tope negativo casi fijo en unos -13,6 dB, mesetas de hasta 62 muestras (135 en el último medio segundo). Recortada.
  - `prueba5-50.wav` (14,25 s, micro a 50): rms -6,9 dB, pico -0,05 dB, mesetas de hasta 41 muestras. Recortada y, además, en el máximo digital.
  - Conclusión: 50 sube unos 13 dB y no evita el recorte, que depende de la rueda. Se elige micro a 10 y se baja la rueda; nuevo objetivo con la radio, picos entre -22 y -18 dB.

Pruebas **con cinta** (cara A). Decodificación propia, en el scratchpad: se ecualiza la señal con un filtro ajustado sobre ella misma y se busca la secuencia de bits más probable.
- `PruebaCinta.wav`: cabecera con checksum correcto `Bytes: "G.1"`, 39378 bytes, inicio 25000; en los datos se lee `SELECT KEY`. Dos ajustes distintos discrepan en 30 bits de 98527 (además de los no alineados). La calidad (correlación) baja de 0,89 a 0,83-0,84. Sin bloque grande verificado: está cortada.
- `pruebaCintaFinal.wav`: cabeceras con checksum correcto `Program: "GREN BERET"` (200 bytes, autoarranque en la línea 1) y `Bytes: "G.1"`. La señal se apaga entre 16,5 y 25 s y los datos del cargador llegan muy débiles.
- `PruebaRueda.wav`: 0-2 s, -29 dB; 2-10 s, -23,5 dB; 10,5-15 s, -14,7 dB, sin recorte visible pero al límite; desde 15,5 s, recorte con topes fijos (-0,197 / +0,223). Los tramos de 6,4-10 y 11,5-15 s son los de menos discrepancias (7 y 3 de unos 5000).

Análisis de `caraA-toma1.wav` (2026-12-01). «Checksum» = XOR correcto con la longitud anunciada por la cabecera. Tiempos dentro del wav.

| Tiempo | Bloque | Resultado |
|---|---|---|
| 0:05,8 | Datos de `G.1`, ya empezados | La toma empieza unos 0,7 s dentro del bloque: faltan el cargador `GREN BERET`, la cabecera de `G.1` y el comienzo de sus datos (están en las dos pruebas) |
| 3:39-4:00 | Bloques sin identificar | Sin checksum correcto |
| 4:20 | `Program: "RAMBO"`, 34 bytes | Cabecera y datos: checksum correcto |
| 4:31-4:38 | `Bytes: "TRANSTAPE"`, 75 bytes, inicio 16384 | Cabecera y datos: XOR correcto (24 lecturas iguales con cada ecualizador, y mismos 77 bytes que en Cobra). Su código pide 49052 bytes |
| 4:41-8:53 | Bloque de 49054 bytes | Lectura directa sin XOR correcto; reconstruido con XOR 0 (reintento 5) |
| 8:55-13:26 | `Program: "GOONIES"`, 34 bytes; último bloque de 253 s | Cabecera correcta; resto sin checksum correcto |
| 13:27 | `Program: "ENDURO"`, 20 bytes | Cabecera y datos: checksum correcto (`analiza_wav.py`) |
| 13:37 | `Bytes: "  CARGADOR"`, 354 bytes | Cabecera y datos: checksum correcto (`analiza_wav.py`) |
| 13:48 | 9218 bytes sin cabecera | XOR correcto (`analiza_wav.py`) |
| 14:35-17:55 | Bloque de 37218 bytes sin cabecera | XOR correcto, 13 variantes. Velocidad estándar (no es turbo). El cargador toma la longitud, 37216, de la dirección 0x104 del bloque anterior |
| 17:56 | 1538 bytes sin cabecera | XOR correcto (`analiza_wav.py`) |
| 18:20 | `Program: "Aspar48"`, 296 bytes | Cabecera correcta; datos sin checksum correcto |
| 18:31 | `Bytes: "t:aspar$"`, 6932 bytes, inicio 30000 | Cabecera correcta; datos sin checksum correcto |
| 19:21-22:45 | `Bytes: "codasp"`, 36440 bytes, inicio 29096; datos de 198 s | Cabecera correcta; datos sin checksum correcto |
| 22:46-23:37 | Programa sin identificar (por orden, posible Pool) | Sin verificar |
| 23:38 | `Program: "cavelon"`, 348 bytes | Cabecera y datos: checksum correcto (`analiza_wav.py`) |
| 23:49 | `Bytes: "scr"`, 6912 bytes | Cabecera y datos: XOR correcto (29 variantes iguales) |
| 24:43 | `Program: "CAVELON"`, anuncia 39482 bytes | Cabecera y datos: XOR correcto con 27330 bytes (36 variantes iguales). El cargador pide 27000 y no comprueba el resultado: la longitud anunciada no es la real. La señal de 27:10-27:49 va después del bloque |
| 27:50 | `Program: "great"`, 116 bytes | Cabecera y datos: checksum correcto |
| 28:00 | `Bytes: "great "` + símbolo, 3047 bytes, inicio 32768 | Cabecera y datos: checksum correcto |
| 28:30 | `Bytes: "escape cm"`, 41472 bytes, inicio 24064 | Cabecera correcta; datos cortados a los 26 s (unos 4700 bytes) porque se acaba la cinta (llegó sola al final, según Imad): no recuperable de esta cara |

- Armónicos del tono guía respecto a la fundamental (2026-12-01; onda cuadrada ideal: 2.º nulo, 3.º -9,5 dB). Cavelon y Great: 2.º de -33 a -35 dB y 3.º de -19 a -22. Aspar, Atic, Scuba, Superman y Moonbuggy: 2.º de -18 a -30 y 3.º de -22 a -27. Cara B, 10:31-14:43: 2.º de -14 a -17 y 3.º de -28 a -32. Rambo, Goonies, Cobra y TRANSTAPE: 2.º de -6 a -13 y 3.º de -19 a -31 (onda muy asimétrica, que un filtro lineal no corrige). Enduro no medido. Corrección: antes se anotó que Cavelon y Great conservan los agudos; solo tienen unos 2-4 dB más que Aspar. La causa (azimut, grabador original o Thomson) no está demostrada.
- Corrección: una cabecera desplazada un bit conserva el XOR. La primera lectura dio por buenas cabeceras falsas; ahora se exige nombre legible (`herramientas/decodifica_cinta.py`).
- Sin ruidos raros en la cara A, según Imad.
- `audio2tape` sobre la cara completa solo da 3 bloques, ninguno válido.
- **`decodifica_cruces.py`** (2026-12-01): cruces por cero bloque a bloque, con filtros por bloque y fusión de pulsos cortos. Da 18 bloques con XOR correcto desde 13:27 (los 7 de Enduro, los 6 de Cavelon y 5 de Great) y ninguno antes; en la cara B, solo la cabecera `Program: "ADASTRA"` (0:12, 19 variantes). Enduro fallaba porque el principio de su tono guía (unos 2 s) llega muy débil y porque el umbral se calculaba para todo el wav.
- Dos defectos del script corregidos antes de usarlo: no detectaba los tonos guía de Enduro y aceptaba como buenos dos bloques casi todo ceros de la cara B; además exige nombre legible en las cabeceras.

Análisis de `CaraA-toma2.wav` (2026-12-02), comparado con `caraA-toma1.wav` con los mismos programas (`decodifica_cruces.py` y `decodifica_cinta.py`). Tiempos de la toma 2 (la toma 1 va entre 34 y 38 s por detrás).

| Zona | Toma 2 | Comparación con la toma 1 |
|---|---|---|
| 0:12-0:36 y bloque grande desde 0:36 (principio de la cara: cargador de Green Beret y `G.1`) | Ningún bloque con XOR correcto con ninguno de los dos programas | Solo está en la toma 2 (y en las pruebas) |
| 4:13-4:25 | Sin checksum correcto | Igual (3:39-4:00 en la toma 1) |
| 4:54-9:48 (Rambo y Goonies) | `decodifica_cinta.py` no detecta los tonos guía; `decodifica_cruces.py` los ve pero no los lee | **Peor**: en la toma 1 se leen las cabeceras `RAMBO`, `TRANSTAPE` y `GOONIES` |
| 14:02-18:33 (Enduro) | Los 7 bloques con XOR correcto (13 a 19 variantes) | Igual |
| 18:56-20:07 (Aspar) | Cabeceras correctas; datos sin checksum correcto | Igual |
| 24:16-25:26 (Cavelon) | Los 6 bloques con XOR correcto (33 a 40 variantes) | Igual o algo mejor (27 a 36 variantes en la toma 1) |
| 28:27-29:14 (Great Escape) | 5 bloques con XOR correcto; `escape cm` cortado a unos 4746 bytes | Igual. **El corte cae en el mismo punto en las dos tomas: está en la cinta, no en la grabación** |

- Conclusión: la toma 2 **no es mejor** en conjunto. Iguala a la toma 1 donde ya salía bien, es peor en Rambo y Goonies y solo aporta el principio de la cara, que aún no se decodifica.
- Comprobado (2026-12-02): los 18 bloques buenos (Enduro 7, Cavelon 6, Great 5) son **idénticos byte a byte** en las dos tomas, y los 13 de Enduro y Cavelon son los mismos que hay en `tzx/caraA.tzx`.
- Resultados y scripts del análisis, fuera del repo, en `~/sl-p4-trabajo/2026-12-02/` (`cinta_t1.log`, `cinta_t2.log`, `cruces_t2.log`, `analiza_t2.txt`, `al.py` para alinear las tomas por la envolvente).

Análisis de `caraB-toma1.wav` (2026-12-01), con `decodifica_cinta.py`. Desde 27:10 solo hay ruido. `analiza_wav.py` no da ningún bloque correcto.

| Tiempo | Bloque | Resultado |
|---|---|---|
| 0:12-4:48 | Programa sin identificar (¿1942?), `Bytes: "TRANSTAPE"` de 100 bytes y bloque de 243 s | Solo la cabecera `TRANSTAPE` correcta |
| 4:48 | `Program: "COBRA"`, 54 bytes | Cabecera y datos: checksum correcto |
| 5:02 | `Bytes: "TRANSTAPE"`, 75 bytes | Cabecera y datos: XOR correcto (mismos 77 bytes que en Rambo) |
| 5:11 | Bloque de 49054 bytes | XOR correcto (reintento 4) |
| 10:31-14:43 | Programa sin identificar, con un bloque de 215 s | Sin verificar |
| 14:44 | Dos bloques sin identificar | Sin verificar |
| 15:07 | `Program: "ATIC"`, 388 bytes | Cabecera y datos: checksum correcto |
| 15:20 | `Bytes: "ATSP"`, 6912 bytes, inicio 16384 | Cabecera correcta; datos sin checksum correcto |
| 16:07 | Cabecera sin leer y bloque de 166 s | Sin verificar |
| 19:01 | Bloques cortos | Nada fiable |
| 19:30 | `Program: "SCUBA"`, 188 bytes | Cabecera y datos: checksum correcto |
| 19:42 | `Bytes: "DIVE"`, 7150 bytes | Cabecera correcta; datos sin checksum correcto |
| 20:26-23:31 | Cabeceras sin leer y bloques de 130 y 35 s | Sin verificar |
| 23:32 | `Program: "SUPERMAN"` (con códigos de control en el nombre), 490 bytes | Cabecera correcta; datos sin checksum correcto |
| 24:00 | `Bytes: "SUPER"`, 6912 bytes | Cabecera correcta; datos sin checksum correcto |
| 24:39 | `Program: "SUPERMAN"`, 1027 bytes | Cabecera correcta; datos sin checksum correcto |
| 24:54 | `Bytes: "MOONBUGGY"`, 16384 bytes | Cabecera correcta; datos sin checksum correcto |
| 26:25-27:10 | Bloques sin identificar (en uno se lee `frere gustav`) | Sin verificar |

- Clasificador (red neuronal pequeña, dos iteraciones sobre 15:07-27:10): ningún bloque grande con XOR correcto y la longitud anunciada. Descartado.
- Descartados por poco fiables: los 100 bytes de `TRANSTAPE` (dura 2,9 s y la calidad es 0,60) y la cabecera `Bytes: "2"` de 19:10.

## Conversiones a tzx (paso 2)
| Conversión | Toma de origen | Programa y versión | Parámetros | Fichero tzx | Bloques (`tzxlist`) | Observaciones |
|---|---|---|---|---|---|---|
| 1 (prueba) | caraA-toma1 | wav2pzx 3.0 + tapeconv | wav limpio generado con los bloques verificados de Enduro y Cavelon | `prueba1.tzx` (fuera del repo) | 13 bloques | Iguales byte a byte a los decodificados |
| 2 (prueba) | caraA-toma1 | audio2tape 1.4.3 | el mismo wav, con cola de tono | `prueba2.tzx` (fuera del repo) | 13 bloques, PASS | Iguales byte a byte; sin probar en FUSE |
| 3 (prueba) | caraA-toma1 | wav2pzx 3.0 + tapeconv | el mismo wav, solo Cavelon | `cavelon.tzx` (fuera del repo) | 6 bloques | Checksum PASS en los seis |
| 4 (prueba) | caraB-toma1 | wav2pzx 3.0 + tapeconv | wav limpio generado con los bloques de Cobra | `cobra.tzx` (fuera del repo) | 5 bloques | Iguales byte a byte a los decodificados |
| 5 (prueba) | caraA-toma1 | wav2pzx 3.0 + tapeconv | wav limpio generado con los bloques de Rambo (el último, reconstruido) | `rambo.tzx` (fuera del repo) | 5 bloques | Iguales byte a byte a los de origen |
| 6 (prueba) | caraA-toma1 y caraB-toma1 | wav2pzx 3.0 + tapeconv | wav limpio de los cuatro programas, en el orden de la cinta | primeros `caraA.tzx` y `caraB.tzx` (sustituidos) | 18 y 5 bloques | Datos iguales byte a byte, pero al volver a audio los bloques pequeños salen con un bit menos. A velocidad real no carga (prueba 7) |
| 7 | caraA-toma1 y caraB-toma1 | audio2tape 1.4.3 (`-r`) | wav limpio con cola de tono guía; después, `marca_paradas.py`: pausa de 1 s y «parar la cinta» tras cada programa | `tzx/caraA.tzx` y `tzx/caraB.tzx` (provisionales) | 18 y 5 bloques `0x10`, PASS | Datos iguales byte a byte. Comprobado en audio: todos los bloques de la A, salvo los de 49054 y 37218 bytes, en los que falla el analizador (el de 49054 falla también con el wav limpio de la B) |
| 8 | caraB-toma1 y caraB-toma2 | Montaje directo de bloques leídos (script en el scratchpad) | Los 4 bloques de 1942 tal como salen de la lectura (sin pasar por audio), delante de los de Cobra; comentario (`0x30`) con la forma de carga y «parar la cinta» (`0x20`) tras 1942 | `tzx/caraB.tzx` (SHA-256 `b7c764d14352511270dd852c53d2898ef77a1cf2a62884a3b9bd446e70f24bf1`) | 12 bloques; 9 de datos, PASS | La parte de Cobra es idéntica byte a byte a la conversión 7 |
| 9 | caraB-toma1 y caraB-toma2 | Montaje directo de bloques leídos (script en el scratchpad) | `tzx/caraB.tzx` de la conversión 8 sin cambios, más la cabecera y los datos del programa `SUPERMAN` de 1027 bytes («inocentada», 24:39) y «parar la cinta» (`0x20`) | `tzx/caraB.tzx` (SHA-256 `92e70881b745c9127f16ade9cf1dbfdc6ff4edb2ae24c6ec23c3128378e17108`) | 14 bloques; 11 de datos, PASS | Los 11 primeros bloques, idénticos a la conversión 8 |

## Pruebas de carga (paso 3)
| Prueba | tzx | Orden en la cara | Programa (nombre de cabecera) | ¿Carga? | ¿Se ejecuta? | Error o comportamiento | Captura |
|---|---|---|---|---|---|---|---|
| 1 (2026-12-01, FUSE 1.10.1, 48K) | `prueba1.tzx` | — | ENDURO | Sí | Sí | Demo y tabla de récords | `enduro1.png` a `enduro4.png` (fuera del repo) |
| 2 | `prueba1.tzx` tras reset | — | cavelon | No probado | — | La cinta siguió girando durante Enduro y volvió al principio: cargó Enduro otra vez. Hay que pararla al arrancar el juego | — |
| 3 | `cavelon.tzx` | — | cavelon | Sí | Sí | Menú, instrucciones y partida | `cavelon_menu.png`, `m.png` (fuera del repo) |
| 4 (2026-12-01, FUSE 1.10.1, 48K) | `cobra.tzx` | — | COBRA | Sí | Sí | Menú y partida (marcador 700, vidas que bajan) | `cobra_menu.png`, `cobra_juego1.png`, `cobra_juego2.png` (fuera del repo) |
| 5 (2026-12-01, FUSE 1.10.1, 48K) | `rambo.tzx` | — | RAMBO | Sí | Sí | Menú, nombre y partida. Bloque reconstruido (reintento 5): probados solo los primeros instantes del juego | `rambo_menu.png`, `rambo_juego1.png`, `rambo_juego2.png` (fuera del repo) |
| 6 (2026-12-01) | primer `caraA.tzx` (wav2pzx), carga acelerada | 1 y 2 | RAMBO; después, ENDURO | Rambo sí; Enduro no | Rambo sí | Sin marcas de parada, la cinta llega al final, vuelve al principio y carga Rambo otra vez | — |
| 7 | el mismo, velocidad real y F8 | 1 a 3 | RAMBO, ENDURO, cavelon | No | No | Sin rayas de carga en ninguno de los tres | — |
| 8 | `tzx/caraA.tzx` (conversión 7), carga acelerada | 1 a 3 | RAMBO, ENDURO, cavelon | Rambo y Enduro sí; Cavelon no | Rambo sin probar; Enduro sí | Cavelon: error de manejo probable. Esperaba la cinta, se pulsó ESPACIO (BREAK) en vez de F8 y quedó en negro | — |
| 9 | `tzx/caraA.tzx`, tras cerrar y abrir FUSE | 1 | RAMBO | Sí | Sí | Menú y partida | `caraA_rambo_juego.png` |
| 10 | `tzx/caraA.tzx`, reset y `LOAD ""` | 2 | ENDURO | Sí, con F8 tras `CARGADOR` | Sí | Demo | `caraA_enduro_*.png` |
| 11 | `tzx/caraA.tzx`, reset y `LOAD ""` | 3 | cavelon | Sí, con F8 tras la pantalla de carga | Sí | Menú, instrucciones y comienzo de la partida | `caraA_cavelon_*.png` |
| 12 | `tzx/caraB.tzx` | 1 | COBRA | Sí | Sí | Menú y partida | `caraB_cobra_*.png` |
| 13 | `tzx/caraA.tzx`, velocidad real (mismas opciones que la 7) | 1 | RAMBO | Solo el principio (45 s) | — | Cabecera, cargador y pantalla correctos. El bloque entero no se ha cargado a velocidad real | `caraA_rambo_vreal1.png`, `caraA_rambo_vreal2.png` |
| 14 (2026-12-02) | `1942.tzx` (4 bloques de 1942, fuera del repo), carga acelerada | 1 | 1942 (sin cabecera de BASIC) | Sí, con `LOAD "" CODE` y después `RANDOMIZE USR 16384` | Sí | Menú (Elite 1986, conversión de Syrox) y partida | `1942_carga1.png`, `1942_carga2.png`, `1942_juego1.png`, `1942_juego2.png` |
| 15 | `1942.tzx`, velocidad real (dos intentos) | 1 | 1942 | No | — | Error propio: el script que abría FUSE perdía las opciones y la cinta (PowerShell tomaba el texto que empieza por `--` como nombre de opción). FUSE quedó sin cinta. Corregido con `g4.ps1` y comprobando la línea de órdenes del proceso | — |
| 16 | `1942.tzx`, velocidad real, dos órdenes separadas | 1 | 1942 | Solo `TRANSTAPE` | — | Error propio: la cinta se paró (F8) unos segundos tarde para escribir `RANDOMIZE USR 16384` y se perdió el tono guía del bloque grande | `1942_vreal1.png` a `1942_vreal5.png` |
| 17 | `1942.tzx`, velocidad real, `LOAD "" CODE : RANDOMIZE USR 16384` en una línea | 1 | 1942 | Sí | Sí | Menú y partida | `1942_vreal_linea.png`, `1942_vreal_a.png` a `_c.png`, `1942_vreal_juego.png` |
| 18 | `tzx/caraB.tzx` (conversión 8), velocidad real | 1 y 2 | 1942; después, COBRA | 1942 sí; Cobra sí | 1942 sí; Cobra no | Cobra volvió al BASIC con `D BREAK - CONT repeats, 11:2` tras cargar. Causa probable, sin demostrar: una pulsación de teclado llegó a FUSE, que estaba en primer plano (el cargador `TRANSTAPE` reintenta solo si falla la carga, así que el error D indica BREAK) | `caraB_v2_1942.png`, `caraB_v2_cobra0.png`, `caraB_v2_cobra1.png` |
| 19 | `tzx/caraB.tzx`, velocidad real, FUSE en segundo plano | 2 | COBRA (`LOAD ""`, que salta 1942, y F8 en la marca) | Sí | Sí | Menú y partida (marcador 150) | `caraB_v2_cobra2a.png` a `_c.png`, `caraB_v2_cobra2_juego.png` |
| 20 (2026-12-02, noche) | `tzx/caraA.tzx` (SHA-256 `28795af6…`), velocidad real | 1 | RAMBO | No | — | Error propio: `LOAD ""` se envió nada más abrir FUSE (ventana sin identificador todavía) y se perdió; solo llegó F8 y la cinta sonó sin que el Spectrum cargara. Se cerró FUSE y se repitió esperando 10 s y comprobando cada paso con una captura | `caraA_vreal2_inicio.png` |
| 21 | `tzx/caraA.tzx`, velocidad real, FUSE en segundo plano | 1 | RAMBO | Sí (unos 5 min); la cinta se para sola en la marca | Sí | Menú principal | `caraA_vreal2_t20.png`, `caraA_vreal2_t320.png` |
| 22 | el mismo, reset (F5 y confirmación) y `LOAD ""` + F8 | 2 | ENDURO | Sí (unos 290 s), sin pulsar F8 a mitad; la cinta se para sola en la marca | Sí | Pantalla de presentación, tabla de tiempos y `DEMO` en marcha; no jugado con el teclado | `caraA_vreal2_enduro_t25.png`, `_s1.png` a `_s6.png`, `_fin.png`, `_j1.png` a `_j6.png` |
| 23 | el mismo, reset y `LOAD ""` + F8 | 3 | cavelon | Sí (unos 220 s), sin pulsar F8 a mitad; la cinta se para sola en la marca | Sí | Pantalla de Ocean, menú; con `1` y Enter, instrucciones y comienzo de la partida (marcador y bonus que baja) | `caraA_vreal2_cav_t25.png`, `_s1.png` a `_s10.png`, `_j1.png` a `_j6.png` |
| 24 (2026-12-02, noche) | `inocentada.tzx` (solo los 2 bloques nuevos, fuera del repo), velocidad real | 1 | SUPERMAN (la «inocentada») | Sí | Sí | «28-DICIEMBRE», pregunta «QUE SANTO ES» (se respondió `a`) y recorre todas las pantallas hasta `RANDOMIZE USR 0` (reinicio), como dice su listado | `inoc_0.png` a `inoc_8.png` |
| 25 (2026-12-04) | `tzx/caraB.tzx` (SHA-256 `92e70881…`), velocidad real, FUSE en segundo plano | 1 | 1942 con `LOAD "" CODE : RANDOMIZE USR 16384` + F8; reset y `LOAD ""` + F8: COBRA; reset y `LOAD ""` + F8: SUPERMAN (la «inocentada») | Sí, los tres (unos 4 min 1942 y Cobra) | Sí, los tres | Menú y partida de 1942 y de Cobra (marcador 150); la inocentada arranca («28-DICIEMBRE», «QUE SANTO ES»). Cara B recorrida entera desde su tzx final | `caraBfinal_0.png` a `caraBfinal_10.png` |

Pruebas 6 a 13: FUSE 1.10.1, 48K; capturas fuera del repo, en `sl-p4\pruebas\`. Para cargar `caraA.tzx` hay que pulsar F8 (play) cuando la cinta espera: en Enduro tras `CARGADOR` y en Cavelon tras la pantalla de carga. La prueba 7 falla y la 13 no con las mismas opciones: el cambio está en el tzx, aunque no se ha identificado qué lo causaba. Las pruebas 1 a 5 (wav2pzx) solo cargaron con la carga acelerada.

Pruebas 14 a 19: FUSE 1.10.1, 48K; «velocidad real» es con `--no-traps --no-fastload --no-accelerate-loader --no-detect-loader` (FUSE carga del sonido del tzx, sin atajos). Hasta la prueba 19, Cobra solo se había probado con carga acelerada (prueba 12) y Rambo, a velocidad real, solo en sus primeros 45 s (prueba 13). Enduro, Cavelon y Rambo entero siguen sin probar a velocidad real.

Pruebas 20 a 23: mismas opciones que la 14-19, con `g4.ps1`, en una sola sesión de FUSE. **Los tres programas de `tzx/caraA.tzx` (Rambo, Enduro y Cavelon) cargan enteros y se ejecutan a velocidad real.** A velocidad real no hace falta pulsar F8 a mitad de Enduro ni de Cavelon: en el tzx no hay parada entre sus bloques (`tzxlist`). En las pruebas 10 y 11, con carga acelerada, sí se pulsó; no se ha comprobado por qué hacía falta allí.

Prueba 24: dentro de `tzx/caraB.tzx` la «inocentada» no se ha cargado en FUSE: hay que escribir `LOAD "SUPERMAN"` en mayúsculas y el script de teclas no lo hace. Los bytes son los mismos que en la prueba 24.

## Reintentos (paso 4)
| Reintento | Programa | Qué se cambió (wav o tzx) | Resultado | Captura |
|---|---|---|---|---|
| 1 | Enduro, Cavelon | Decodificación por bloques y wav limpio (`decodifica_cruces.py`) | Los dos completos; cargan y se ejecutan | pruebas 1 y 3 |
| 2 | Cara B, 15:07-27:10 | Clasificador (red neuronal) | Sin mejora | — |
| 3 | Rambo, Goonies, 1942, Cobra y 10:31-14:43 de la B | Ecualizador no lineal (x, x², x³ y valor absoluto) ajustado por tramos | Controles de Great (118 y 3049 bytes) exactos. Verificado el cargador `TRANSTAPE` de Rambo y Cobra (77 bytes). Ningún bloque grande: Cobra da unos 49050 bytes y Rambo unos 49180, de 49054 esperados según ese cargador. Corrección: esas cuentas no incluían los 12-13 primeros bytes ni descontaban la cola de ruido (ver reintento 4) | — |
| 4 | Cobra | Mismas lecturas del reintento 3, cortando la cola de ruido a 49054 bytes | XOR 0 sin cambiar bits; lectura lineal (6 de 8 votos) y no lineal (8 de 8) idénticas. En 0xFFF4 hay `JP A67C` y en 0xFFFF un `18` (interrupciones IM2). Carga y se ejecuta | prueba 4 |
| 5 | Rambo | Reconstrucción de cuatro zonas (ver abajo) | XOR 0. Carga y se ejecuta; no es una lectura directa | prueba 5 |
| 6 | ¿1942? (cara B, 0:45) y Goonies | Modelo de bits a onda; en ¿1942?, con seguimiento de la velocidad de la cinta | Ninguno recuperado (ver abajo) | — |
| 7 | Goonies, Aspar y Rambo (cara A) | Combinación de las dos tomas de la cara A, bit a bit, y modelo de onda con las dos tomas (ver abajo) | `Aspar48` leído; `t:aspar$` reconstruido con XOR 0; Rambo respaldado en 3 de 4 zonas; Goonies y `codasp` no | — |
| 8 | Principio de la cara A: cargador `GREN BERET` y `G.1` | Lectura con el ecualizador de `reconstruye_bloque.py` buscando el inicio real; en `G.1`, las dos tomas alineadas por bits y modelo de onda de las dos tomas en cada zona (ver abajo) | Datos de `GREN BERET` leídos (lectura directa). `G.1` no recuperado: 138 zonas resueltas y 432 dudosas | — |
| 9 | 1942 (cara B, 0:12-4:48) | Combinación de las dos tomas de la cara B y lectura de los bloques pequeños con el mismo ecualizador (ver abajo) | **Recuperado**: bloque grande por lectura directa en las dos tomas; carga y se juega a velocidad real con la cabecera del BASIC ilegible | pruebas 14 a 19 |
| 10 | Cara B, 10:31-27:10 | Lectura de todos los bloques en las dos tomas con el ecualizador de `reconstruye_bloque.py`; junta de tomas con `merge.py`; modelo de onda con las dos tomas en Moon Buggy (ver abajo) | **Recuperado**: programa de la «inocentada» (lectura directa). Leídos sin juego completo: cargadores de Atic Atac, Scuba Dive y Superman III y algunos bloques. Moon Buggy: no recuperado (defecto de la cinta en las dos tomas) | prueba 24 |
| 11 | Toda la cinta (toma 3 de las dos caras) | Votación por mayoría de tres tomas (`vota3.py`, ver abajo) | `t:aspar$` confirmado por mayoría; los bloques de los tzx, idénticos en la toma 3; ningún programa nuevo | — |

Reconstrucción de Rambo (reintento 5). El final se reconoce (`F5 3E 01 32 55 FF F1 FB C9 00 00 18` desde 0xFFF4) y sobraban 11 bits en la lectura usada. Donde la señal se debilita, un bit 1 se leía como dos ceros. Modelo de bits a onda, ajustado con la señal limpia de alrededor:

| Byte | Segundo del wav | Elección | Comprobación aparte |
|---|---|---|---|
| 23454 | 398,0 | Mejor ajuste a la onda | Código Z80 coherente |
| 38311 | 468,6 | Mejor ajuste a la onda | Tabla de direcciones con la misma pauta que sus vecinas |
| 45091 | 504,4 | Mejor ajuste a la onda | Gráfico simétrico |
| 43593 | sin calcular | Por las filas vecinas del gráfico: `50 3D AB 56` pasa a `60 3D B6 AA` | Mejor ajuste a la onda de 12 lecturas; única de 54 con XOR 0 |

En las tres primeras no se usó el XOR: de 1728 combinaciones, solo la mejor por forma de onda deja el final en su sitio (daba XOR 209). La cuarta se cambió sabiendo ya que el XOR fallaba, así que es la menos segura.
En los menús de Cobra y Rambo se ven líneas de puntos en la parte alta de la pantalla; la causa no está comprobada.

Reintento 6:
- **¿1942?** Cargador `TRANSTAPE` verificado (102 bytes, XOR 0, primeros 76 bytes iguales a los de Cobra y Rambo): pide 49054 bytes. Resueltas las lecturas dudosas de 31576, 37232 y 48951. Al encajar 48951 sobra un bit antes de 48805; el modelo no señala dónde. Las ristras de 40 o más ceros (738) tienen el número exacto. Hipótesis de 48374 (`E5` por `EA`, según el dibujo): XOR 142, no confirmada y sin apoyo de la onda. Los peores ajustes están en 7064 y 7176-7224 (muy poca señal). Una lectura daba XOR 0 con el final desplazado un bit: descartada.
- **Goonies.** Principio y final compatibles con 49054 bytes, con el cargador sin verificar. Corte de unos 30 bits en torno a 32777: los mejores candidatos empatan (resto de 0,1877 a 0,1883). No se rellena. Sin repaso completo del bloque.
- `herramientas/reconstruye_bloque.py` reproduce byte a byte los bloques de Cobra (lectura directa) y Rambo (tres zonas automáticas y la corrección manual declarada de 43593).

Reintento 7 (2026-12-02): **combinación de las dos tomas de la cara A** (`caraA-toma1.wav` y `CaraA-toma2.wav`), propuesta por Imad.
- Método: cada bloque se lee en las dos tomas con los ecualizadores lineal y no lineal de `reconstruye_bloque.py`; salen 8 lecturas por toma, cada bit con su calidad. Las dos lecturas se recorren a la vez: donde coinciden se copian; donde difieren, se busca el menor desplazamiento con el que vuelven a coincidir 64 bits seguidos (16 en el final de `codasp`). En cada zona distinta se elige la toma con más señal. Donde las dos son débiles, el modelo de bits a onda se ajusta en cada toma por separado y se puntúa cada candidato con **las dos ondas a la vez**.
- Criterio: una zona solo se da por resuelta si el mismo candidato gana en las dos tomas con margen. El XOR no elige: solo confirma al final, porque acierta por azar 1 de cada 256 veces.
- Límites: con dos tomas no hay mayoría; si las dos fallan en el mismo sitio, el defecto está en la cinta. Mezclar bits de dos tomas dentro de un bloque va más allá de B4 (pregunta 4 de `docs/consulta-profesor.md`).
- Errores propios corregidos durante el análisis (los resultados de abajo son los de después de corregir): el tono de la toma 2 se buscaba con un detector que no ve los de Rambo y Goonies (tomaba el de Enduro); en Goonies, la onda de la toma 1 se reconstruía con otro detector de tono y quedaba desplazada 0,8 s (el modelo encajaba con 0,104); las zonas cercanas al principio del bloque no tenían señal anterior para el ajuste. Ahora el ajuste fuera de la zona tiene que llegar a 0,9 o el cálculo se para.

| Programa | Bloque | Resultado | Detalle |
|---|---|---|---|
| Goonies | Datos, 49054 bytes | **No recuperado** | Las dos tomas coinciden salvo en 1-5 zonas. Las de los bytes 7, 20975 y 46078 se resuelven con la toma 2. **El corte de los bytes 32773-32781 está en las dos tomas** (calidad 0,00 y -0,05): defecto de la cinta. Con las dos ondas, los extremos del corte quedan fijados, pero los 10-12 bits centrales no (los 12 mejores, de 0,3423 a 0,3452) y ninguno da XOR 0 |
| Aspar | `Aspar48`, 298 bytes | **Lectura directa** | Las 8 lecturas no lineales (4 por toma) dan los mismos bytes con XOR 0. El BASIC se lee entero: `CLEAR 29000`, `LOAD "" CODE 30000`, `RANDOMIZE USR 30000`, `LOAD "" CODE`, `RANDOMIZE USR 45588` |
| Aspar | `t:aspar$`, 6934 bytes | **Reconstruido, XOR 0** | Salían dos versiones con XOR 0 (la B, la A desplazada un bit desde el byte 364). La onda de las dos tomas elige la A en el 359 (0,0517 frente a 0,0892). Zonas 444,6, 4221 y 5287: el mismo candidato gana en las dos tomas. **Zona 494 sin resolver por la onda**: cada toma prefiere su lectura y miden duraciones distintas (18,84 y 18,05 unidades); la versión A lleva la de la toma 2, que es la que da XOR 0. No es una lectura directa |
| Aspar | `codasp`, 36442 bytes | **No recuperado** | 6 de las 7 zonas con las dos tomas débiles se resuelven por la onda (márgenes del 22-40 %); la de 25093 empata (0,1682 frente a 0,1718). Los últimos unos 110 bytes son débiles en las dos tomas: con ventana de 16 bits se alinean, pero el modelo no encaja ahí (0,75-0,87). Los bytes finales son un juego de caracteres de la P a la U bien formado, así que el final no está desplazado. XOR 208 |
| Rambo | Datos, 49054 bytes | **El tzx actual queda respaldado** | Las tomas solo difieren en las zonas reconstruidas el 2026-12-01. 45091: las dos leen lo mismo que el tzx. 38311: gana en las dos tomas la secuencia del tzx. 43593: gana en las dos tomas `60 3D B6 AA`, la corrección hecha por el gráfico (margen 1,5 %); con ella el bloque es idéntico al tzx. 23454: tres candidatos en menos del 1 %; el del tzx queda 2.º en las dos tomas, ni confirmado ni desmentido. `tzx/caraA.tzx` no cambia |

- Scripts y resultados, fuera del repo, en `~/sl-p4-trabajo/2026-12-02/`: `comb.py` (lecturas por toma), `merge.py` (juntar tomas), `fill.py` (modelo de onda con dos tomas), `vuelca.py` (bloques OK de cada toma), los `.pkl` de cada programa y los `.log`. Sin pasar a `herramientas/`.

Reintento 8 (2026-12-02): **principio de la cara A** (Green Beret).
- Cabeceras: `Program: "GREN BERET"` y `Bytes: "G.1"` ya tenían checksum correcto en las pruebas (`pruebaCintaFinal.wav`; `G.1` también en `PruebaCinta.wav`). En `CaraA-toma2.wav` no se leen: tras el tono guía sale una secuencia que no se parece a la cabecera. Se toman de las pruebas (B4).
- **Datos de `GREN BERET` (202 bytes), de `CaraA-toma2.wav` (tono en 18,6 s): lectura directa.** Las 8 lecturas (4 por ecualizador) son idénticas y dan XOR 0. El inicio real es `ff 00 0a 0d 00` (línea 10), visto en los bits que siguen al tono; el autoarranque en la línea 1 no indica la primera línea. El BASIC se lee entero:
  `10 CLEAR 24999` · `20 LOAD "G.1" CODE : LOAD "G.2" CODE : INPUT "QUIERES INTRODUCIR POKES?";A$ : IF A$<>"s" THEN RANDOMIZE USR 20140` · `30 IF A$="s" THEN INPUT "PRINCIPIO BUCLE..";G` · `40 INPUT "FINAL BUCLE..";H` · `50 INPUT "VALOR?..";N` · `60 FOR S=G TO H : POKE S,N : NEXT S : RANDOMIZE USR 20140`.
- **Nuevo: Green Beret tiene un bloque `G.2`**, que pide el cargador. Probablemente es el de 3:39-4:00 de `caraA-toma1.wav` (4:13-4:25 en la toma 2), sin identificar hasta ahora. Sin analizar.
- **`G.1` (39380 bytes): no recuperado.** Inicio `ff 61 e4 65 aa 5f aa 5f…`, igual en `CaraA-toma2.wav` y en `PruebaCinta.wav`. La toma 2 lo tiene entero (de 38,6 a 248,3 s, con una caída de 0,25 s en 246,15 s); la toma 1 empieza ya dentro del bloque y se alinea con la 2 buscando 64 bits comunes (alineación única).
  - Las dos tomas coinciden casi del todo en los primeros unos 10000 bytes y las discrepancias crecen a lo largo del bloque (de 0-4 a 60-80 por cada 2000 bytes; 570 zonas en total).
  - **Causa, medida en las dos tomas: la señal grabada en la cinta se debilita a lo largo del bloque**, 6 dB en total (300-5000 Hz: de -45,7 a -51,7 dB en la toma 2 y de -44,5 a -50,3 dB en la toma 1) y 10 dB en la banda de 2 kHz, la del bit 0 (de -52,1 a -61,8 dB). Ruido de fondo: -68,6 dB. Descartados: la velocidad de la cinta (varía un 1,5 %, de 950 a 936 µs por bit 1; el decodificador admite ±14 %) y la alineación.
  - Modelo de onda con las dos tomas en las 570 zonas (mismo criterio: el mismo candidato, primero en cada toma por separado y con un 3 % de margen): **138 resueltas y 432 dudosas** (411 porque cada toma prefiere un candidato distinto). Las dudosas se concentran en la segunda mitad (por cada 4000 bytes: 1 4 10 15 37 31 70 75 102 86). El bloque montado da XOR 216: no se da por recuperado.
  - Siguiente paso acordado con Imad: **tercera pasada del principio de la cara A** (de 0:00 a unos 4:30), cuando tenga la cinta, para tener tres lecturas por zona y elegir por mayoría.
- Errores propios corregidos durante el análisis: inicio buscado con un nombre mal escrito (`GRET`) y con una primera línea supuesta (`ff 00 01`); corte del bloque en el primer silencio de 0,15 s, que en la toma 2 tiraba los últimos unos 2 s de `G.1`; cálculo del final de la toma 1 mal hecho (no afectó al resultado); comparación de las tomas desde el bit 0 de la toma 1 en vez de desde el punto de alineación.
- Scripts y resultados en `~/sl-p4-trabajo/2026-12-02/`: `lee1.py` y `mira.py` (lectura de un bloque y primeros bits), `g1.py` (lecturas de `G.1` en las dos tomas), `g1_junta.py` (alineación), `reparto.py` (discrepancias a lo largo del bloque), `crudo.py` (semiperiodos sin decodificar), `fillg1.py` y `asmg1.py` (relleno por lotes y montaje).

Indicaciones del profesor (2026-12-02, por Imad):
- Se puede hacer lo necesario para recuperar los bloques, incluido cambiar algún bit, siempre que sea razonable, se pueda demostrar y quede documentado; no vale inventar un bloque entero. Responde a A4 y a la pregunta 4 de `docs/consulta-profesor.md`: juntar bloques y bits de varias tomas está permitido con estas condiciones.
- Estéreo no es lo mismo que mono. Comprobado en `caraA-toma1.wav`, `CaraA-toma2.wav` y `caraB-toma2.wav`: los dos canales son casi idénticos (correlación 0,999999; diferencias de como mucho 7 unidades, unos 48 dB por debajo de la señal), así que promediarlos no aporta. La causa probable, sin comprobar, es que la entrada de micro del conector combinado es mono. Si el Thomson tuviera cabezal estéreo, solo una entrada de línea estéreo permitiría grabar los dos canales por separado.
- Los ajustes de los conversores de wav a tzx pueden ayudar, y la eliminación de ruido puede quitar frecuencias necesarias. No se usa eliminación de ruido en ningún paso: mejoras de micrófono de Windows desactivadas, sin efectos en Audacity, y los filtros propios solo quitan lo que queda por debajo de 60 Hz y por encima de 9 kHz.

Reintento 9 (2026-12-02): **cara B con dos tomas** (`caraB-toma1.wav` y `caraB-toma2.wav`).
- Comparación general con `decodifica_cruces.py`: las dos tomas dan lo mismo (solo la cabecera `ADASTRA` correcta) y tienen los 56 tonos guía en los mismos sitios (desfase de 0,3 s al principio y unos 6 s al final: velocidad un 0,4 % distinta).
- **Bloque grande de 1942 (49054 bytes, tono en 45,3 s de la toma 1 y 45,6 s de la toma 2): lectura directa.** 8 de las 16 lecturas (1 de la toma 1 y 7 de la toma 2) dan XOR 0 y son idénticas byte a byte (SHA-256 `6df426bc8d89165dd16a88c1f534f9658678b5fa40ecd41136f019b4bf357aa0`). No se cambia ningún bit. Contiene el texto `"1942 III"`. Juntando las tomas con `merge.py`, varias parejas no difieren en ninguna zona. Lo que en el reintento 6 parecía un bit de más antes de 48805 era un fallo de la toma 1 sola.
- **Datos de `TRANSTAPE` (102 bytes, 39,1 s): leídos.** 5 lecturas con XOR 0 (4 de la toma 1 y 1 de la toma 2), idénticas. Los primeros 75 bytes coinciden con el cargador de Rambo y Cobra; pide `LD DE,49052` (49054 con flag y checksum), justo lo que mide el bloque grande. Corrige lo anotado el 2026-12-01: estos 100 bytes se habían descartado por poco fiables.
- **Datos del BASIC (36 bytes, 28,4 s): leídos** en la toma 1 (3 lecturas con XOR 0, idénticas): `10 LOAD "" CODE 16384 : RANDOMIZE USR 16384`, los mismos bytes que el BASIC de Rambo.
- **Cabecera del BASIC (22,5 s): ilegible** en las dos tomas (ninguna lectura con XOR 0; el tramo de datos que sigue al tono es casi todo ruido). Sin ella, `LOAD ""` no carga el BASIC, y su nombre no se puede saber, así que no se reconstruye. **Forma de carga:** `LOAD "" CODE : RANDOMIZE USR 16384`, que son las órdenes del BASIC leído; va escrita en un bloque de comentario del tzx.
- **Cabecera y BASIC `ADASTRA` (0:12 y 0:17): son de otro juego.** El BASIC (199 bytes, 4 lecturas idénticas con XOR 0) hace `LOAD "GARG" SCREEN$`, `LOAD "A" CODE`, `LOAD "B" CODE` y `RANDOMIZE USR 33000`, y lleva el texto «GARGOYLE GAMES»: es el cargador de *Ad Astra* (Gargoyle Games). Sus bloques no están en la cinta; parece un resto de una grabación anterior. No va en el tzx.
- Error propio corregido: `comb.py` no rellenaba con ceros el final de la señal y `lee()` daba `IndexError` en bloques cortos (el mismo arreglo que ya llevaba `g1.py`).
- Scripts y resultados en `~/sl-p4-trabajo/2026-12-02/` (`b1942.pkl`, `B_*.pkl`, `b1942_dos_tomas.bin`, `B_TRANSTAPE_1942.bin`, `B_BASIC_1942.bin`).

Reintento 10 (2026-12-02, noche): **cara B desde 10:31**, con las dos tomas.
- Los 56 tonos guía están en los mismos sitios en las dos tomas. Cabeceras leídas con el flag y el tipo como inicio (`00 00` o `00 03`), para no tomar lecturas desplazadas un bit que dan XOR 0 por casualidad.
- **Cabeceras nuevas:** `Bytes: "0"` (30209 bytes en 24575), `"1"` (18 bytes en 23424), `"2"` (1 byte en 23728), `"3"` (2 bytes en 23672), `"S"` (25856 bytes en 24576) y `"D"` (6144 bytes en 55552). Las de 10:31-14:44 y de 26:25 en adelante siguen sin leerse.
- **Lectura directa (XOR 0, idénticas en las dos tomas):** BASIC de `ATIC` (390 bytes), `"1"` (20), `"3"` (4), BASIC de `SCUBA` (190), `"D"` (6146) y el BASIC de 1027 bytes.
- **Atic Atac** (Ultimate): el BASIC hace `LOAD "" SCREEN$` (`ATSP`), cuatro `LOAD "" CODE` (`"0"` a `"3"`) y `PRINT USR 23424`. Falta `"0"` (30211 bytes) y `"2"` (ninguna lectura cuadra). `ATSP`: las tomas se juntan enteras con 12 zonas distintas (las 12, de la toma 2) y se ve la pantalla de carga de Atic Atac, pero el XOR da 253 y hay unos 30 tramos débiles en las dos tomas. No se sigue: sin `"0"` el juego no carga.
- **Scuba Dive:** el BASIC hace tres `LOAD "" CODE` (`DIVE`, `"S"`, `"D"`). `DIVE` y `"S"` no salen: las tomas no se resincronizan desde el byte 37 de `DIVE`.
- **Superman III:** el BASIC de 490 bytes se **recupera juntando las dos tomas**: las 42 combinaciones con XOR 0 dan los mismos bytes. Dos zonas («un 1 o dos 0»); la otra opción cambia el número de bits y desplaza el resto, y con la elegida salen justo los 3936 bits y el texto legible hasta el final (`"S U P E R M A N  I I I"`, «THIS GAME IS LOADING», `LOAD ""`). Falta el programa de 23:44 (cabecera ilegible) y la pantalla `SUPER` (las tomas no se resincronizan desde el byte 129).
- **«Inocentada»:** el segundo `SUPERMAN` (1027 bytes) es un programa casero del 28 de diciembre («QUE SANTO ES», «INOCENTADA», «Y AHORA POR FIN YA SOMOS EUROPEOS», «F I N»). Datos por lectura directa (8 lecturas, idénticas en las dos tomas). Cabecera: la lectura no lineal de la toma 1 da `00 00 | 29 aa a8 22 a9 26 a0 be 20 20 | 03 04 01 00 ed 03 eb`, con el nombre corrido un bit y realineado en `N`; escrito `00 00 "SUPERMAN  " 03 04 01 00 ed 03`, el XOR da `eb`, el checksum leído, y coincide con la lectura correcta del 2026-12-01 (`B.log`: `24:39.2 OK … "SUPERMAN", 1027 bytes, parametro 1`). Carga y se ejecuta en FUSE (prueba 24).
- **Moon Buggy** (Visions, 1983; 16386 bytes en 16384): las tomas se juntan enteras con 10 zonas distintas, 4 de ellas débiles en las dos, y la pantalla de carga se ve («Visions Software Factory», «MOONBUGGY», «Copyright Visions 1983»). XOR 137; el final del bloque es débil en las dos tomas. Las zonas débiles en las dos tomas (bytes 4011, 4051, 4439 y 5789, de 14 a unos 100 bits) y el final caen en el mismo sitio en las dos tomas: defecto de la cinta, como el corte de Goonies. Modelo de onda con las dos tomas (`fill.py`): el modelo encaja fuera de las zonas (0,95-0,975), pero tras 2 h (zona 4011), 45 min (4439) y 18 min (5789) ninguna dio resultado y se pararon. **No recuperado**, decidido con Imad: aunque saliera, cinco zonas casi sin señal en las dos tomas no serían un cambio de bits demostrable, y una tercera pasada de la cara B probablemente fallaría en los mismos puntos y desgastaría la cinta.
- Error propio: `lb.py` guardaba las lecturas por bloque y no por inicio, y las de `00 00` se sobrescribieron con las de `00 03`; se repitió la cabecera 46.
- Recursos: con 4 modelos de onda en paralelo WSL se quedó sin memoria (otra carga en el equipo); se pasó a dos o tres a la vez.
- Scripts y resultados en `~/sl-p4-trabajo/2026-12-02b/` (`pil.py`, `lb.py`, `scr.py`, `*.pkl`, `*.log`, `inocentada.tzx`).

Reintento 11 (2026-12-04): **toma 3 de las dos caras**, votando por mayoría (2 de 3) con las tomas 1 y 2.
- Grabación (2026-12-03): rueda VOLUME a una vuelta, cabezal limpiado con alcohol isopropílico, cinta sin problemas. Audacity a 44100 Hz y 32 bit flotante; los wav se exportaron a 16 bit (comprobado en su cabecera). Las tomas 1 y 2 también son de 44100 Hz en el fichero.
- Método: las mismas lecturas que en los reintentos 7-10 (`decodifica_cruces.py`, `decodifica_cinta.py`, `comb.py`, `g1.py`). Script nuevo `vota3.py`: recorre las tres tomas a la vez; donde difieren, se resincroniza con 64 bits comunes a las tres y compara los tres tramos: dos iguales = mayoría; tres distintos = sin mayoría (no se elige); si una toma tiene un hueco largo, sigue con las otras dos y la reengancha después.
- **Bloques ya recuperados, idénticos en la toma 3:** Rambo (cabecera, BASIC y TRANSTAPE), Enduro (7 bloques) y Cavelon (6 bloques), byte a byte frente a `tzx/caraA.tzx`; los 4 primeros de Great Escape; el BASIC de 1942 y los datos de la «inocentada» frente a los de `tzx/caraB.tzx`. Nueva cabecera legible: `G.1` (tipo 3, 39380 bytes en 25000).
- **`t:aspar$`: confirmado por mayoría.** Con dos juegos de ecualizadores el montaje por mayoría da XOR 0 y los mismos bytes (SHA-256 `2d998f4169b69062…`). La zona 494 (reintento 7, decidida solo por el XOR) sale por mayoría (tomas 2 y 3). Los 12 primeros bytes copian la pantalla (`LD HL,30012 / LD DE,16384 / LD BC,6912 / LDIR / RET`); dibujada desde el byte 12 es la pantalla de carga de *Aspar GP Master*, sin fallos visibles.
- **No recuperados con tres tomas:**
  - `G.1` (Green Beret): 553 zonas distintas, 462 por mayoría; quedan 59 sin mayoría, 30 huecos largos y el final, sobre todo en la segunda mitad (la señal se debilita en la cinta, reintento 8). XOR 131.
  - Goonies: el corte de los bytes 32773-32781 está en las tres tomas (calidad 0,04, -0,06 y 0,02), sin mayoría. Una lectura de la toma 3 da XOR 0, pero contradice a las tomas 1 y 2 en dos zonas con buena señal (39580 y 46078): se toma como coincidencia probable (un XOR de 8 bits acierta por azar 1 de cada 256). Montado por mayoría con el corte de cada toma: XOR 181, 3 y 176. Decidido con Imad: no recuperado.
  - `codasp` (Aspar): 26 zonas, 24 por mayoría; la del byte 13053 sin mayoría (`000`, `01`, `10`, misma duración) y ninguna de las tres da XOR 0 (220, 11 y 7): queda al menos un error en el que coinciden dos tomas.
  - Moon Buggy: las zonas 4011 y 4439 salen por mayoría; quedan sin mayoría 2187, 4052 y 5789, y los últimos bytes no tienen señal en ninguna toma. ATSP (Atic Atac): 5 zonas sin mayoría, XOR 1 (y falta `"0"`). DIVE: las tres tomas se pierden en el byte 37, o quedan 14-18 zonas sin mayoría. SUPER: la toma 3 se pierde al principio. La cabecera del BASIC de 1942 sigue ilegible.
- **Corrección propia:** el analizador rápido (`analiza_wav.py`) no leía Enduro en la toma 3 y se dijo que empeoraba; `decodifica_cruces.py` lo lee entero e idéntico al tzx.
- `decodifica_cinta.py` da el `scr` de Cavelon como DEBIL con un bit corrido desde el byte 6, igual en las tres tomas: fallo de ese decodificador, no de la cinta (el del tzx sale de `decodifica_cruces.py`).
- Conclusión: los tzx no cambian. Los defectos que quedan aparecen en el mismo sitio en las tres tomas: están en la cinta. No se proponen más pasadas.
- Scripts en `herramientas/`: `lee_bloque.py` (lecturas de un bloque), `junta_tomas.py` (dos o tres tomas), `modelo_onda_tomas.py` y `monta_tzx.py`; comprobados el 2026-12-04 contra los resultados originales (mismas lecturas de Goonies, mismo `t:aspar$` por mayoría, `caraB.tzx` idéntico al montarlo de nuevo). Resultados intermedios fuera del repo, en `~/sl-p4-trabajo/2026-12-04/`.

## Resultado final por programa
| Cara | Programa | Según la etiqueta | Recuperado | Tzx y toma de la que sale | Notas |
|---|---|---|---|---|---|
| A | Green Beret | «Green Beret» | No | — | BASIC `GREN BERET` leído (toma 2) y cabecera `G.1` (toma 3); `G.1` no: la señal se debilita en la cinta a lo largo del bloque (reintentos 8 y 11, tres tomas). `G.2`, sin analizar |
| A | Rambo | «Rambo» | **Sí: carga y se juega** (pruebas 5, 9 y 21) | `caraA.tzx` #0-#4; caraA-toma1 | Bloque grande reconstruido en cuatro zonas (reintento 5), respaldado por la toma 2 (reintento 7); el resto, idéntico en las tomas 1 y 3 |
| A | Goonies | «Goonies» | No | — | Cabecera y BASIC leídos. Corte en los bytes 32773-32781, sin señal en las tres tomas (reintentos 7 y 11) |
| A | Enduro Racer | «Enduro Racer» | **Sí: carga y se ejecuta** (demo; pruebas 1, 10 y 22) | `caraA.tzx` #5-#11; caraA-toma1 | Los 7 bloques, idénticos en las tres tomas |
| A | Aspar GP Master | «Aspar GP» | No | — | `Aspar48` (lectura directa) y `t:aspar$` (mayoría de tres tomas, pantalla de carga correcta) recuperados; `codasp` no (reintento 11) |
| A | ¿Pool? | «Pool» (lápiz) | No | — | Posiblemente el programa sin identificar de 22:46-23:37 (toma 1); cabeceras ilegibles en las tres tomas |
| A | Cavelon | «Cadelon» | **Sí: carga y se juega** (pruebas 3, 11 y 23) | `caraA.tzx` #12-#17; caraA-toma1 | Los 6 bloques, idénticos en las tres tomas |
| A | The Great Escape | — | No | — | Cargador y 3 bloques leídos; la cinta se acaba a mitad de `escape cm` (las tres tomas) |
| B | *Ad Astra* (Gargoyle Games) | — | No (no está) | — | Solo su cabecera y BASIC: resto de otra grabación |
| B | 1942 | «1942» | **Sí: carga y se juega** (pruebas 14, 17, 18 y 25) | `caraB.tzx` #0-#4; caraB-toma1 y caraB-toma2 | Cabecera del BASIC ilegible en las tres tomas: se carga con `LOAD "" CODE : RANDOMIZE USR 16384` (comentario en el tzx). Bloque grande por lectura directa (reintento 9) |
| B | Cobra | «Cobra» | **Sí: carga y se juega** (pruebas 4, 12, 19 y 25) | `caraB.tzx` #6-#10; caraB-toma1 | Bloque grande por lectura directa (reintento 4) |
| B | Atic Atac | — | No | — | BASIC leído; faltan `"0"` y `"2"`; `ATSP` sin mayoría (reintentos 10 y 11) |
| B | Scuba Dive | — | No | — | BASIC y `"D"` leídos; `DIVE` y `"S"` no |
| B | Superman III | — | No | — | BASIC recuperado juntando dos tomas; faltan el programa y la pantalla `SUPER` |
| B | «Inocentada» (programa casero) | — | **Sí: carga y se ejecuta** (pruebas 24 y 25) | `caraB.tzx` #12-#13; caraB-toma1 y caraB-toma2 | Datos por lectura directa, idénticos en las tres tomas. Carga y se ejecuta desde `caraB.tzx` (prueba 25) |
| B | Moon Buggy | — | No | — | Pantalla de carga visible; zonas sin señal y final perdido en las tres tomas |
| B | Bloques sin identificar de 10:31-14:44 y 26:25-27:10 | — | No | — | Cabeceras ilegibles |
