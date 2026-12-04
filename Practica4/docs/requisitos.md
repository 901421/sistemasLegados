# Práctica 4: requisitos

Guion: `Practica_4_2026_2027.pdf` (2 páginas). SHA-256: `c68ba7801273de392785f02df13b68fe12f499d8f32e36d5a5632f7a6af4abfd`.
Extraído el 2026-11-26; ambigüedades resueltas el 2026-11-29 (fase 4). Trabajo **individual**: Paula y Ainhoa la terminaron en la sesión de prácticas con Imad en Noruega, y él la entrega por su cuenta.

## Estructura del guion (orden y nombres exactos)

1. Objetivo (cabecera, pág. 1)
2. Descripción del soporte y contenido a preservar (pág. 1)
3. Objetivo (pág. 2) — R6, R28
   1. Digitalización de la cinta
   2. Creación del fichero tzx
   3. Comprobación de carga (a, b, c)
   4. Recuperación de programas problemáticos
4. Documentación (pág. 2)

## Requisitos

| ID | Apartado | Requisito | Cita | Ubicación | Tipo | Estado | Evidencia |
|---|---|---|---|---|---|---|---|
| R1 | Objetivo (cabecera) | Digitalizar una cinta de cassette con varios programas de ZX Spectrum | «Digitalizar una cinta de cassette con varios programas de Sinclair ZX Spectrum» | p. 1, viñeta 1 | Explícito | Cumplido | 6 wav de las tomas (44100 Hz/16 bit/estéreo, 29,3-29,9 min), `docs/intentos.md` «Tomas de audio» |
| R2 | Objetivo (cabecera) | Crear un fichero tzx por cada cara de la cinta | «creando un fichero tzx por cada cara de la misma» | p. 1, viñeta 1 | Explícito | Cumplido | `tzx/caraA.tzx` (SHA-256 `28795af6…`) y `tzx/caraB.tzx` (`92e70881…`) |
| R3 | Objetivo (cabecera) | Los tzx deben poder ejecutarse en un emulador de ZX Spectrum | «para poder ejecutarlos con un emulador de dicho sistema» | p. 1, viñeta 1 | Explícito | Cumplido | 6 programas cargan y se ejecutan en FUSE 1.10.1 a velocidad real (pruebas 21-25, `docs/intentos.md`; capturas en `capturas/`) |
| R4 | Objetivo (cabecera) | Entregar como muy tarde el miércoles 9 de diciembre de 2026 | «Fecha límite: miércoles 9 diciembre» | p. 1, viñeta 2 | Explícito | Pendiente | Envío por correo antes del 2026-12-09 |
| R5 | Objetivo (cabecera) | Fichero a enviar `SL-P4-nn.zip/rar`; nn = 901421 (A1) | «Fichero a enviar: SL-P4-nn.zip/rar (nn: número de grupo)» | p. 1, viñeta 2 | Ambiguo (A1, resuelta) | Pendiente | `SL-P4-901421.zip` por montar (memoria PDF + los dos tzx) |
| R6 | Objetivo | Cuidar la cinta entregada (protocolo en `docs/guia-sesion.md`, paso 0; romperla = suspenso) | «se le entregará una cinta que deberá cuidar como oro en paño» | p. 2, párrafo inicial | Implícito | Sin comprobar | Protocolo de la cinta seguido en cada pasada (`docs/guia-sesion.md`, paso 0); depende también de la devolución (A7) |
| R28 | Objetivo | El tzx debe conservar también los programas grabados en turbo | «que almacenará digitalmente el contenido de cualquier cinta, incluso con programas grabados en turbo» | p. 2, párrafo inicial | Implícito (añadido 2026-11-29) | Dudoso | Ningún bloque turbo en los programas leídos (`tzxlist`: solo 0x10); no se puede asegurar en los no recuperados |
| R7 | 1. Digitalización de la cinta | Crear un fichero wav con el audio de cada cara | «el objetivo es crear un fichero wav con el audio contenido en cada cara de la cinta» | p. 2, paso 1 | Explícito | Cumplido | Tres tomas por cara: `caraA-toma1..3`, `caraB-toma1..3` (`docs/intentos.md`); enlace de Drive en la memoria, apartado 7 |
| R8 | 1. Digitalización de la cinta | Conectar la salida de auriculares del reproductor a la entrada de micrófono del PC con un cable minijack-minijack | «conectaremos, mediante un cable minijack-minijack, la salida de sonido/auriculares del reproductor de cassette a la entrada de sonido/micrófono de un PC» | p. 2, paso 1 | Explícito (A6, resuelta) | Cumplido | Salida PHONES → entrada de micrófono del conector combinado con cable en Y (A6); memoria, apartado 1 |
| R9 | 1. Digitalización de la cinta | Usar un software de digitalización (p. ej. Audacity) | «usaremos algún software que nos permita realizar dicha digitalización (ej., Audacity)» | p. 2, paso 1 | Explícito | Cumplido | Audacity 4.0.2; memoria, tabla 1 |
| R10 | 2. Creación del fichero tzx | Crear el tzx a partir del wav con un programa obtenido de la web | «buscaremos algún programa por la Web que nos permita crear un fichero tzx a partir de un fichero wav» | p. 2, paso 2 | Explícito | Cumplido | `audio2tape -r` (fuse-emulator-utils 1.4.3) sobre el wav limpio; 1942 y la «inocentada» añadidas con `monta_tzx.py` (permitido por el profesor, A4); memoria, apartados 2 y 5 |
| R11 | 3. Comprobación de carga | Comprobar con un emulador (p. ej. FUSE) qué programas del tzx carga | «utilizando algún emulador de ZX Spectrum (ej., FUSE), probaremos qué programas contenidos en el fichero tzx es capaz de cargar» | p. 2, paso 3 | Explícito | Cumplido | FUSE 1.10.1, pruebas 1-25 en `docs/intentos.md` |
| R12 | 3. Comprobación de carga | a. Cargar el tzx en el emulador | «Cargaremos el fichero tzx en el emulador» | p. 2, paso 3a | Explícito | Cumplido | Pruebas 21-23 (`caraA.tzx`) y 25 (`caraB.tzx`) |
| R13 | 3. Comprobación de carga | b. Reset del emulador, `LOAD ""` y Enter para cargar el siguiente programa | «Hacemos que el emulador haga un reset del sistema, y una vez reiniciado escribimos LOAD "" y pulsamos la tecla Enter» | p. 2, paso 3b | Explícito | Cumplido | Reset, `LOAD ""` y Enter entre programas (pruebas 22, 23 y 25); 1942 con `LOAD "" CODE : RANDOMIZE USR 16384` por su cabecera ilegible, documentado en el tzx y en la memoria |
| R14 | 3. Comprobación de carga | c. Recorrer toda la cinta (caras A y B) anotando qué programas cargan y se ejecutan correctamente y cuáles no | «Repetiremos el paso b hasta recorrer toda la cinta (tanto la cara A y como la cara B), anotando aquellos programas que han cargado y ejecutado correctamente y aquellos que no» | p. 2, paso 3c | Explícito | Cumplido | Las dos caras recorridas enteras; resultado por programa en `docs/intentos.md` «Resultado final por programa» y memoria, tabla 4 |
| R15 | 3. Comprobación de carga | Contrastar con lo escrito en la cinta o la carátula, que puede no coincidir | «a veces aparecen escritos en la cinta, o en la carátula de su caja, los programas que supuestamente contiene… aunque esta información podría no corresponderse con la realidad» | p. 2, paso 3c (Nota) | Implícito | Cumplido | Etiqueta frente a contenido: memoria, apartado 1 y tablas 4 y 5 |
| R16 | 4. Recuperación de programas problemáticos | Con los programas que fallen, repetir los pasos 1-3 ajustando los parámetros del programa del wav (balance estéreo, tono, volumen…) y los del programa del tzx | «hay que repetir los pasos 1, 2, y 3 para crear y procesar un wav de mejor calidad, retocando tanto los parámetros del programa usado para crear el wav (balance estéreo, tono, volumen etc.) como los del programa usado para crear el tzx» | p. 2, paso 4 | Explícito | Cumplido | Tres tomas por cara con distinto volumen y 11 reintentos (`docs/intentos.md`; memoria, tabla 3) |
| R17 | 4. Recuperación de programas problemáticos | Limpiar el cabezal con un bastoncillo y alcohol (recomendado) | «Limpiar previamente los cabezales de lectura… también puede ayudar» | p. 2, paso 4 | Implícito | Cumplido | Cabezal limpiado con alcohol isopropílico antes de las tomas 1 y 3 (según Imad; `docs/intentos.md`) |
| R18 | Documentación | Unas 4-5 páginas | «Redactar 4-5 páginas aprox.» | p. 2, Documentación | Explícito | Cumplido | `docs/memoria-SL-P4-901421.pdf`: portada, 5 páginas de contenido y anexo |
| R19 | Documentación | Software utilizado para cada tarea y su configuración | «detallando el software utilizado para cada tarea y su configuración» | p. 2, Documentación | Explícito | Cumplido | Memoria, apartado 2 y tabla 1 |
| R20 | Documentación | Principales problemas encontrados | «los principales problemas encontrados» | p. 2, Documentación | Explícito | Cumplido | Memoria, apartado 3 (seis problemas) |
| R21 | Documentación | Pasos dados para solucionarlos | «los pasos dados para conseguir solucionarlos» | p. 2, Documentación | Explícito | Cumplido | Memoria, apartados 3 y 4 |
| R22 | Documentación | Programas que había en la cinta, incluidos los ficheros tzx | «los programas que había en la cinta (incluyendo los ficheros tzx)» | p. 2, Documentación | Ambiguo (A3, resuelta) | Cumplido | Memoria, tabla 4 (programas) y anexo, tablas A1 y A2 (bloques de cada tzx); tzx en el zip |
| R23 | Documentación | Cuáles se han recuperado correctamente y cuáles no | «cuales se han recuperado correctamente y cuales no» | p. 2, Documentación | Explícito | Cumplido | Memoria, tablas 4 y 5 |
| R24 | Documentación | Para los no recuperados: tipo de error y resultado de cada reintento | «indicando en este caso el tipo de error encontrado y el resultado de los distintos reintentos de recuperación» | p. 2, Documentación | Explícito | Cumplido | Memoria, tabla 3 (11 reintentos) y tabla 4 (tipo de error de cada programa) |
| R25 | Documentación | Pantallazos de interés | «pantallazos de interés» | p. 2, Documentación | Explícito | Cumplido | Memoria, figuras 1-3 (`capturas/`) |
| R26 | Documentación | Reparto de tareas entre los miembros | «cómo se han repartido las tareas entre los miembros del grupo» | p. 2, Documentación | Ambiguo (A2, resuelta) | Cumplido | Memoria, apartado 6 (trabajo individual y motivo) |
| R27 | Documentación | Cualquier otra información que ayude a entender el esfuerzo invertido | «así como cualquier otra información que se crea de importancia para entender el esfuerzo invertido» | p. 2, Documentación | Explícito | Cumplido | Memoria, apartado 6 y tabla 6 (23,5 h aproximadas) |

Notas al pie 3 (teclado del Spectrum) y 4 (reconocer de oído el tono de carga): consejos, no requisitos.

## Restricciones

- Formato de salida obligatorio: **tzx**, un fichero por cara.
- Entrega en **zip o rar** con el nombre `SL-P4-nn` → `SL-P4-901421.zip`.
- El tzx debe conservar también los programas turbo (R28).
- Fecha límite: **miércoles 2026-12-09**.
- No se prohíbe ningún software: Audacity y FUSE aparecen solo como ejemplos.

## Entregables y fechas

- `SL-P4-901421.zip` con:
  - tzx de la cara A y de la cara B (B3)
  - memoria en PDF (4-5 págs.), con la lista de bloques de cada tzx y enlace de Drive a los wav (B5)
- Canal de entrega: correo al profesor con enlace de Drive (B7; el guion no lo indica).
- Fecha: miércoles 2026-12-09.

## Ambigüedades (resueltas en la fase 4, 2026-11-29)

| ID | Requisito | Cita | Decisión | Profesor |
|---|---|---|---|---|
| A1 | R5 | «(nn: número de grupo)» | `SL-P4-901421` (NIP de Imad), por ser entrega individual | — |
| A2 | R26 | «cómo se han repartido las tareas entre los miembros del grupo» | Apartado «Reparto y dedicación»: trabajo individual (motivo) y horas por tarea; cubre también R27 | — |
| A3 | R22 | «(incluyendo los ficheros tzx)» | Los dos tzx dentro del zip y, en la memoria, la lista de bloques de cada uno | — |
| A4 | R2, R16 | «un fichero tzx por cada cara» / «repetir los pasos 1, 2, y 3» | **Resuelta (2026-12-02, respuesta del profesor según Imad):** se puede hacer lo necesario para recuperar los bloques, también juntar bloques y bits de varias tomas o cambiar algún bit, siempre que sea razonable, se pueda demostrar y quede documentado; no vale inventar un bloque entero. Cada tzx documenta de qué toma sale cada bloque (`docs/intentos.md`, «Resultado final por programa») | Respondido |
| A5 | R7 | «crear un fichero wav» | Los wav no van en el zip: la memoria da sus parámetros y un enlace de Drive a ellos | — |
| A6 | R8 | «cable minijack-minijack… entrada de sonido/micrófono» | Se usa lo del guion: el portátil tiene conector de auriculares (combinado). Si Windows no lo detecta como entrada, se propone alternativa y se justifica en la memoria | — |
| A7 | R4, R6 | — | Entrega por correo con enlace de Drive, como en P1-P3. Devolución de la cinta | **Preguntar** |

## Pendientes de preguntar al profesor
- A7: si hay que devolver la cinta y cuándo.

## Información técnica del guion (Figura 2, leída sobre la imagen)

| Señal | Frecuencia | Duración de cada semiciclo |
|---|---|---|
| Cabecera (tono piloto) | 807,3 Hz | 619,4 µs |
| Sincronismo | 2500 Hz | 190,6 / 210 µs |
| Bit 0 | 2055 Hz | 243,3 µs |
| Bit 1 | 1024 Hz | 488,6 µs |

Velocidad estándar unos 1500 baudios; las cargas turbo van a 3000-4000 baudios.
