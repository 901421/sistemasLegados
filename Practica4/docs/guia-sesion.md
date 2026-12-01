# Práctica 4: guía de la sesión de digitalización

Pasos en orden. Todo lo que dice «me avisas» es porque yo analizo el resultado antes de seguir.
Carpeta de trabajo en Windows: `C:\Users\imadx\sl-p4\` (`grabaciones\`, `capturas\`, `herramientas\`).

---

## 0. Antes de tocar la cinta (5 min)

1. **Fotos** con el móvil de la cinta (cara A y cara B, etiqueta) y de la carátula por dentro y por fuera. Pásalas a `sl-p4\capturas\` y me avisas: transcribo lo que pone.
2. **Protocolo de la cinta** (romperla = suspenso):
   - Reproductor **vacío**: dale a PLAY, comprueba que el motor gira suave; mira que el rodillo de goma y el eje metálico estén limpios.
   - Limpia el **cabezal** (la pieza metálica brillante del centro) y el **rodillo** con un bastoncillo con unas gotas de alcohol. **Espera 2-3 minutos** a que se seque.
   - Mira la ventana de la cinta: si está floja, **no tires de ella con los dedos**; me avisas.
   - Al darle a PLAY con la cinta, **vigila los primeros segundos**: si arrastra, chirría o se enreda → **STOP**.
   - Nada de avanzar/rebobinar sin motivo. Al final de cada cara, STOP.

**Avisos del Thomson TM 2000:**
- **No pulsar nunca RECORD** (último botón, al lado de PLAY; «one touch recording»): puede borrar la cinta.
- **BASS** (botón rojo) siempre en **OFF**. Selector **FUNCTION**: **TAPE / RADIO OFF** para la cinta; FM solo para probar sin cinta.
- Guiarse por el texto de los botones: ◁◁ es F.FWD y ▷▷ es REWIND.
- El aparato dice «do not open»: no se abre; la limpieza se hace por la puerta de la casete.

## 1. Windows: preparar la entrada de sonido (una sola vez, 5 min)

1. Conecta el cable: **salida de auriculares (EAR/PHONES) del reproductor → conector de auriculares del portátil**.
   - Si Windows o el programa de audio del portátil pregunta «¿qué dispositivo has conectado?», elige **Micrófono** (o «Entrada de línea» si aparece).
2. `Win + R` → escribe `mmsys.cpl` → Enter → pestaña **Grabación**.
   - Debe aparecer un **Micrófono** (el del conector) además del interno. **Si no aparece, para y me avisas** (el conector combinado puede necesitar adaptador).
   - Clic derecho sobre él → **Establecer como dispositivo predeterminado**.
3. Doble clic en ese micrófono → **Propiedades**:
   - **Niveles**: micrófono a ~50 para empezar; **Amplificación (boost) a 0 dB** si existe.
   - **Mejoras** (si existe la pestaña): marca **Deshabilitar todas las mejoras**.
   - **Opciones avanzadas** → Formato predeterminado: **2 canales, 16 bits, 44100 Hz**.
   - Aceptar.
4. Pestaña **Comunicaciones** → **No hacer nada** → Aceptar.
5. `Win + I` → Sistema → Sonido → (en Entrada) tu micrófono → **Mejoras de audio: Desactivado** (si aparece la opción). Si hay «Efectos de voz/supresión de ruido» (Windows Studio, Realtek, etc.), **desactivados**.

## 2. Audacity: configurar y probar el nivel

1. Abre Audacity.
2. Elige en la barra de dispositivos (o en *Preferencias → Audio*):
   - Host: **Windows WASAPI** (si da problemas, MME).
   - Grabación: **el micrófono del conector**, **2 canales (estéreo)**.
   - Frecuencia del proyecto: **44100 Hz**.
   - (Audacity 4 ha cambiado la interfaz respecto a las guías de internet: si no encuentras algo, me dices qué ves y te guío.)
3. **Prueba de nivel** (solo 10-15 s, para no gastar pasadas):
   - Rebobina la cara A al principio si no lo está.
   - Pulsa **Grabar** en Audacity, luego **PLAY** en el reproductor. Se oirá/verá el tono continuo (el «piiii» de la cabecera).
   - Mira el medidor de grabación: los picos deben quedar entre **-20 y -16 dB**, con el micro de Windows a **10** (con el Thomson la onda empieza a recortarse con picos de unos -14 dB, aunque el medidor no llegue a rojo).
   - Ajusta solo **el volumen del reproductor**: el nivel de Windows no evita el recorte. Si el reproductor tiene **tono**, ponlo hacia **agudos** (nota 4 del guion: el sonido «bueno» de carga es nítido).
   - STOP en el reproductor y en Audacity. Exporta esta prueba como `sl-p4\grabaciones\prueba-nivel.wav` y **me avisas**: compruebo nivel, canales y que se ven los tonos.
4. Rebobina **solo ese tramo** (unos segundos) hasta el principio.

## 3. Grabar la cara A completa

1. **Grabar** en Audacity, espera **3 s**, **PLAY** en el reproductor.
2. Deja correr **toda la cara**. Cuando acabe el último programa, deja **5-10 s más** grabando y luego STOP en ambos.
3. Exportar: *Archivo → Exportar audio* → **WAV**, codificación **PCM 16 bit con signo** → `sl-p4\grabaciones\caraA-toma1.wav`.
4. Me avisas. Mientras analizo y convierto, puedes dar la vuelta a la cinta y repetir con la **cara B** → `caraB-toma1.wav`.
5. Apunta (o dime) volumen y tono del reproductor que usaste: van al registro de intentos.

## 4. Conversión (lo hago yo, en WSL)

- `analiza_wav.py` (niveles, bloques, checksums, mejor canal) → copia mono 8 bit → `wav2tzx.sh` (wav2pzx + tapeconv) → `tzxlist`.
- Resultado en `Practica4/tzx/caraA.tzx` y `caraB.tzx`, y todo anotado en `docs/intentos.md`.

## 5. FUSE: comprobación de carga (chuleta)

**Teclas de FUSE** (manual de FUSE 1.10.1):

| Tecla | Menú | Para qué |
|---|---|---|
| F7 | Media → Tape → Open... | meter el tzx en la cinta virtual |
| F8 | Media → Tape → Play | play/pausa de la cinta virtual |
| F5 | Machine → Reset | reset del Spectrum |
| F9 | Machine → Select... | elegir modelo (usaremos **Spectrum 48K**) |
| F3 | File → Open... | abre el tzx y, con *Auto-load media*, carga el primer programa solo |
| F1 | | menú (si no ves la barra) |
| — | File → Screenshot → Save Screen as PNG... | **captura de la pantalla del Spectrum** → `sl-p4\capturas\` |

**Teclado del Spectrum** (en el 48K cada palabra BASIC sale de una tecla):
- `LOAD` = tecla **J** (al principio de la línea, con el cursor **K**).
- `"` = **Ctrl + P** (Ctrl o Alt hacen de *Symbol Shift*). Dos veces para `""`.
- **Enter** = Enter. Borrar = Retroceso.
- Así: `J` → `Ctrl+P` → `Ctrl+P` → `Enter` escribe `LOAD ""`.

**Procedimiento (pasos a-c del guion):**
1. Opciones → Media: comprueba **Auto-load media**; si un tzx no carga bien, desactiva **Use tape traps** / *Fastloading* y usa F8 (el manual de FUSE lo recomienda para garantizar la carga de TZX).
2. **a.** F7 (o F3) → `caraA.tzx`. Puede que cargue ya el primer programa solo.
3. Cuando el programa arranque: **captura PNG** (pantalla de carga y juego/programa en marcha), y anota si **carga** y si **se ejecuta**.
4. **b.** F5 (reset) → `LOAD ""` → Enter. La cinta virtual sigue donde se quedó: carga el **siguiente** programa.
5. **c.** Repite hasta el final de la cara A; luego lo mismo con `caraB.tzx`.
6. Si algo falla: anota el mensaje exacto (p. ej. `R Tape loading error`) y en qué momento; captura PNG.

Las capturas PNG de FUSE no cogen nada de tu pantalla: solo la del Spectrum.
