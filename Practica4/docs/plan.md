# Práctica 4: plan

Calcado al guion (`Practica_4_2026_2027.pdf`): mismos apartados, mismo orden, mismos nombres. Requisitos en `docs/requisitos.md`; registro de tomas y reintentos en `docs/intentos.md`.

Leyenda de estado: Pendiente / En curso / Hecho.

---

## Objetivo (cabecera, pág. 1)

**Qué pide.** Digitalizar una cinta con varios programas de ZX Spectrum, con un tzx por cara que se pueda ejecutar en un emulador, y entregarla como `SL-P4-nn.zip/rar` antes del miércoles 9 de diciembre.

**Requisitos.** R1, R2, R3, R4, R5.

**Tareas.**
- Montar `SL-P4-901421.zip` con los dos tzx y la memoria en PDF.
- Subir el zip a Drive y enviar el correo al profesor con el enlace antes del 2026-12-09.

**Verificación.** Listado del zip (nombres y tamaños), los dos tzx cargan en FUSE desde la copia extraída del zip, `/verificar` sin incumplidos, correo enviado.

**Estado.** Pendiente (se cierra al final).

---

## Descripción del soporte y contenido a preservar (pág. 1)

**Qué pide.** Nada que entregar: explica cómo grababa el Spectrum (unos 1500 baudios, cargas turbo a 3000-4000), la estructura habitual en bloques (BASIC, pantalla de carga, código máquina) y las señales de la Figura 2.

**Requisitos.** Ninguno propio; es la base técnica de R16, R24 y R28.

**Tareas.**
- Usar las frecuencias de la Figura 2 (piloto 807,3 Hz, sincronismo 2500 Hz, bit 0 2055 Hz, bit 1 1024 Hz) como referencia en `herramientas/analiza_wav.py`.
- Usar la estructura de bloques para interpretar la lista de `tzxlist` y para la memoria.

**Verificación.** El script detecta esas frecuencias en un wav de prueba sintético.

**Estado.** Pendiente.

---

## Objetivo (pág. 2)

**Qué pide.** Preservar la cinta en tzx, incluidos los programas turbo, cuidando la cinta «como oro en paño».

**Requisitos.** R6, R28.

**Tareas.**
- Protocolo de cuidado de la cinta (`docs/guia-sesion.md`, paso 0) repasado y confirmado antes de cada pasada.
- Fotos de la etiqueta y la carátula (caras A y B) **antes** de reproducir, en `img/`.
- Comprobar en los tzx finales si hay bloques turbo y que se conservan (tipos de bloque en `tzxlist`).

**Verificación.** La cinta se devuelve entera; fotos en `img/`; `tzxlist` de cada tzx.

**Estado.** Pendiente.

### 1. Digitalización de la cinta

**Qué pide.** Un wav por cara: cable minijack-minijack de la salida de auriculares del reproductor a la entrada de micro del PC, grabando con un programa como Audacity.

**Requisitos.** R7, R8, R9.

**Tareas.**
- *Preparación (antes de tener la cinta):* instalar Audacity con `herramientas/instalar-herramientas.ps1`; desactivar las mejoras de micrófono de Windows; configurar 44,1 kHz, 16 bit, estéreo; guía clic a clic para Imad.
- Conectar el cable y comprobar que Windows detecta la entrada del conector combinado. Si no la detecta: parar y proponer alternativa (A6).
- Prueba de nivel con los primeros segundos (tono guía): picos ~ -3 dB, sin saturar.
- Grabar la cara A completa y exportarla a `%USERPROFILE%\sl-p4\grabaciones\caraA-toma1.wav`; luego la cara B a `caraB-toma1.wav` (fuera del repo).
- Anotar en `docs/intentos.md` la configuración y la duración de cada toma.

**Verificación.** `analiza_wav.py` sobre cada wav: formato, duración, nivel de pico, sin saturación, tonos guía detectados.

**Estado.** Pendiente.

### 2. Creación del fichero tzx

**Qué pide.** Crear el tzx a partir del wav con un programa sacado de la web.

**Requisitos.** R10, R28.

**Tareas.**
- *Preparación:* `audio2tape`/`tzxlist` de WSL (fuse-emulator-utils 1.4.3, probados) y Tapir 1.0 (editor, funciona en Windows). MakeTZX y fuse-utils para Windows, bloqueados por Smart App Control.
- Sacar del wav estéreo de 16 bit la copia mono de 8 bit con el mejor canal (script).
- Convertir cada wav con `herramientas/wav2tzx.sh` (wav2pzx; y `audio2tape` como segunda opción), comprobar que no falta el último bloque, comparar bloques y quedarse con el mejor como `tzx/caraA.tzx` y `tzx/caraB.tzx`, anotando parámetros.
- Abrir los tzx en Tapir para ver los bloques y sacar capturas.
- Listar los bloques con `tzxlist`: tipos, nombres de cabecera, longitudes, bloques turbo.

**Verificación.** La salida de `tzxlist` de cada tzx, guardada en `docs/intentos.md`.

**Estado.** Pendiente.

### 3. Comprobación de carga

**Qué pide.** Probar en un emulador (FUSE) qué programas carga cada tzx: (a) cargar el tzx; (b) reset y `LOAD ""` + Enter para el siguiente; (c) repetir hasta recorrer las dos caras, anotando qué carga y se ejecuta bien y qué no, y compararlo con lo que dice la carátula.

**Requisitos.** R11, R12, R13, R14, R15.

**Tareas.**
- *Preparación:* instalar FUSE 1.10.1 para Windows (mismo script); guía del teclado del Spectrum (`LOAD` = `J`, `"` = Symbol Shift + `P`) y de la cinta virtual de FUSE.
- a. Abrir `caraA.tzx` en FUSE.
- b. Reset, `LOAD ""` y Enter, programa por programa.
- c. Recorrer la cara A y después la B; anotar en `docs/intentos.md` cada programa (nombre, carga sí/no, se ejecuta sí/no, error que aparece) con captura.
- Contrastar la lista con las fotos de la carátula.

**Verificación.** Tabla de resultados por programa en `docs/intentos.md` con su captura en `capturas/`.

**Estado.** Pendiente.

### 4. Recuperación de programas problemáticos

**Qué pide.** Con los programas que fallen, repetir los pasos 1-3 con un wav de mejor calidad, ajustando los parámetros de grabación (balance estéreo, tono, volumen…) y los del conversor; limpiar el cabezal puede ayudar.

**Requisitos.** R16, R17.

**Tareas.**
- *Preparación:* `herramientas/analiza_wav.py` probado con un wav sintético.
- Analizar con el script la zona del bloque que falla: nivel, saturación, desviación de frecuencias, canal con mejor señal.
- Reintentos primero en software sobre el wav ya grabado: elegir canal, ajustar ganancia o normalizar, filtrar, y probar otros parámetros de `audio2tape` (`-t simple`, `-c`, `-z`, `-k`) ; si aun así falla, valorar un segundo conversor (MakeTZX con Wine).
- Solo si el wav no da más de sí: limpiar cabezal (protocolo de la cinta) y regrabar ese tramo con otros ajustes.
- Si un bloque solo sale bien en otra toma, montar el tzx final con los mejores bloques y documentar de qué toma sale cada uno (A4, resuelta por el profesor el 2026-12-02: permitido si es razonable, demostrable y queda documentado).
- Cada reintento, con su resultado, en `docs/intentos.md`.

**Verificación.** Tabla de reintentos por programa con su resultado y la nueva prueba de carga en FUSE.

**Estado.** Pendiente.

---

## Documentación (pág. 2)

**Qué pide.** Memoria de unas 4-5 páginas: software y configuración de cada tarea, problemas y soluciones, programas de la cinta (con los tzx), recuperados y no recuperados (tipo de error y reintentos), pantallazos, reparto de tareas y cualquier otra información sobre el esfuerzo.

**Requisitos.** R18, R19, R20, R21, R22, R23, R24, R25, R26, R27.

**Tareas.**
- Portada con el mismo estilo de P1-P3 (logos de `img/`), indicando que la entrega es individual.
- Apartados: software y configuración; proceso por pasos; problemas y soluciones; programas de la cinta frente a la carátula y lista de bloques de los tzx; resultados (recuperados y no recuperados, con errores y reintentos); pantallazos elegidos; reparto y dedicación (horas); enlace de Drive a los wav.
- Pasar la memoria a PDF y comprobar el número de páginas.
- Revisión final de estilo y redacción.

**Verificación.** PDF de 4-5 páginas de contenido; recorrido requisito por requisito (R18-R27) con la página donde se cubre.

**Estado.** Pendiente.
