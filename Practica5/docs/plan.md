# Práctica 5 — Plan

Calcado al guion: mismos apartados, mismo orden, mismos nombres.

## Objetivo

- **Qué pide:** ejecutar aplicaciones de arquitecturas desconocidas y entregar `SL-P5-02.zip` antes del jueves 17-12-2026.
- **Requisitos:** R1, R2.
- **Tareas:** carpeta `entrega/` con el contenido decidido (B6) y el zip; subirlo a Drive; correo al profesor (lo envía Imad).
- **Verificación:** `unzip -l` del zip; enlace de Drive abierto en modo incógnito; fecha del correo.
- **Estado:** En curso: falta montar el zip y enviarlo (R1, R2).

## Descripción

- **Qué pide:** poner en marcha cuatro aplicaciones; si alguna exige mochila, parchear el ejecutable.
- **Requisitos:** R3, R4, R5.
- **Tareas:** identificar arquitectura/SO de cada binario (R5); detectar y parchear la mochila donde la haya (R4).
- **Verificación:** la de cada punto 1-4.
- **Estado:** Cumplido (2026-12-16): R3, R4 y R5 comprobados en `/verificar`.

### 1. legado1.bin — **a cargo de Paula**

- **Qué pide:** ejecutar el juego vectorial 3D hasta la pantalla de la Figura 1.a.
- **Requisitos:** R5, R6 (R4 si tuviera protección).
- **Tareas:** Paula: emulador de Mac 68k, arranque del disquete «Games #3», localizar el juego. Imad recoge capturas, intentos y horas.
- **Verificación:** captura que coincide con la Figura 1.a (comprobada por Imad al recibirla).
- **Estado:** Cumplido (2026-12-16). Hecho por Paula; verificado por Imad: capturas `i6-*` y hash del original.

### 2. legado2.bin — **a cargo de Ainhoa**

- **Qué pide:** ejecutar el gestor de *stocks* hasta el menú de la Figura 1.b.
- **Requisitos:** R4, R5, R7.
- **Tareas:** Ainhoa: ejecutar en Linux i386, localizar la comprobación de la mochila (`ioperm`/puerto paralelo) y parchear el ejecutable. Imad recoge binario parcheado, bytes cambiados, capturas, intentos y horas.
- **Verificación:** captura con el menú `*** STOCKS ****`; `cmp -l` original vs. parcheado.
- **Estado:** Cumplido (2026-12-16). Hecho por Ainhoa; verificado por Imad: `cmp -l`, `objdump`, capturas y vídeo.

### 3. legado3.bin — **Imad**

- **Qué pide:** poner en marcha una aplicación de la que no hay información.
- **Requisitos:** R4 (si aplica), R5, R8.
- **Tareas:**
  1. Análisis sin ejecutar: formato del snapshot (SNA v3), modelo de CPC, registros, ROM y periféricos que pide, qué juego es (Ultimate/A.C.G. 1984), si hay protección.
  2. Elegir e instalar (Imad) un emulador de CPC para WSL que lea SNA v3.
  3. Cargar el snapshot, capturas y vídeo; jugar y llegar lo más lejos posible (B1).
  4. Si no carga: intentos alternativos, todos documentados.
- **Verificación:** capturas y vídeo del juego en marcha respondiendo al teclado; registro en `docs/intentos.md`.
- **Estado:** Cumplido (2026-12-12): Knight Lore en Caprice32, partida jugada (R8).

### 4. Canción para «Text Assist» — **la primera que termine**

- **Qué pide:** hacer cantar `SB.txt` con Text Assist, grabarlo y obtener un mp3, sin editar `SB.txt`.
- **Requisitos:** R9, R10, R11.
- **Tareas:** al cerrar el apartado 3, preguntar a Imad si alguien la ha hecho. Si no: Windows antiguo emulado + controlador SB16 + Text Assist original (B3); reproducir `SB.txt` sin tocarlo; grabar y convertir a mp3.
- **Verificación:** sha256 de `SB.txt` igual al original; mp3 que se escucha completo; `ffprobe` del mp3.
- **Estado:** Cumplido (2026-12-12): TextAssist en español canta `SB.txt`; mp3 en `cancion/` (R9-R11).

## Documentación

- **Qué pide:** documento de 4-6 páginas aprox. con proceso, intentos (también fallidos), material gráfico, mp3, herramientas, reparto, tiempo y otros.
- **Requisitos:** R12-R19, R15.
- **Tareas:** recoger el material de las tres; redactar (Imad) memoria única con una sección por aplicación + anexo técnico; pasar `/verificar` antes de entregar.
- **Verificación:** número de páginas del PDF; checklist R12-R19 con la sección donde se cumple cada uno.
- **Estado:** Cumplido (2026-12-16): `docs/memoria-SL-P5-02.pdf`, R12-R19 comprobados en `/verificar`.
