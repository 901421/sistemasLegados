# Herramientas de la Práctica 4

Scripts propios usados para digitalizar la cinta y crear `caraA.tzx` y `caraB.tzx`. La memoria explica el método (apartados 2 a 5); aquí se dice qué hace cada fichero y cómo se ejecuta.

## Requisitos

- Python 3 con `numpy` y `scipy`.
- `gcc`, para `decodifica_cinta.py` (compila al vuelo una rutina en C para la programación dinámica). La usan también `reconstruye_bloque.py`, `lee_bloque.py`, `junta_tomas.py` y `modelo_onda_tomas.py`.
- `audio2tape` y `tzxlist` (fuse-emulator-utils 1.4.3) para pasar el wav limpio a tzx y listar los bloques. Se usaron en Linux (WSL).
- Los scripts se importan entre sí: hay que tenerlos juntos en la misma carpeta.

Cada script muestra su uso completo con `--help` o sin argumentos.

## Ficheros

| Fichero | Paso del guion | Qué hace |
|---|---|---|
| `instalar-herramientas.ps1` | Preparación | Descarga en `%USERPROFILE%\sl-p4\` el software de Windows (Audacity, FUSE, Tapir, MakeTZX, fuse-utils), comprueba su SHA-256 y lanza los instaladores |
| `analiza_wav.py` | 1. Digitalización | Diagnóstico de una toma: nivel, recorte y desplazamiento de continua por canal, tonos guía y sus frecuencias frente a la figura 2 del guion, y lectura rápida de cada bloque con su checksum. Con `--mono8` saca una copia mono de 8 bit del mejor canal |
| `decodifica_cruces.py` | 2 y 4 | Lee los bloques por cruces por cero, con varias combinaciones de filtro, y solo acepta un bloque si varias lecturas dan los mismos bytes con checksum correcto. Con `--limpio` genera el wav limpio para el conversor. Así se recuperaron Enduro Racer y Cavelon |
| `decodifica_cinta.py` | 4. Recuperación | Para tomas sin agudos: ajusta en cada bloque un filtro que deshace la deformación de la onda (mínimos cuadrados) y busca la secuencia de bits más probable (programación dinámica). Marca cada bloque como OK, DEBIL o MAL |
| `reconstruye_bloque.py` | 4. Recuperación | Lee un bloque largo con los ecualizadores lineal y no lineal. Si las lecturas coinciden, es una lectura directa (Cobra). Si no, reconstruye las zonas sin señal comparando secuencias de bits con la onda grabada; las correcciones manuales se declaran con `--corrige` (Rambo) |
| `lee_bloque.py` | 4. Recuperación | Guarda en un `.pkl` las ocho lecturas de un bloque de una toma (dos ecualizadores, cuatro salidas cada uno), con los bits y su calidad, para combinarlas después |
| `junta_tomas.py` | 4. Recuperación | Junta las lecturas de un bloque en dos o tres tomas: las alinea bit a bit y, donde difieren, elige la de mejor señal (dos tomas) o la mayoría (tres tomas). Así salieron 1942, el bloque `t:aspar$` y el BASIC de Superman III |
| `modelo_onda_tomas.py` | 4. Recuperación | Para una zona que las tomas no resuelven: simula la onda de cada secuencia candidata y elige la que mejor se ajusta a las dos grabaciones a la vez |
| `marca_paradas.py` | 2. Creación del tzx | Retoca el tzx de `audio2tape`: 1 s de pausa tras cada bloque y «parar la cinta» (0x20) al final de cada programa, sin cambiar los datos |
| `monta_tzx.py` | 2. Creación del tzx | Monta un tzx con bloques ya leídos (`.bin`), comentarios y marcas de parada, comprobando el checksum de cada bloque. Con `--extrae` saca los bloques de un tzx. Con él se añadieron a `caraB.tzx` 1942 y la «inocentada» |
| `wav2tzx.sh` | 2. Creación del tzx | Conversión del wav a tzx con wav2pzx 3.0 + tapeconv o con `audio2tape`. **Probado y descartado** para los tzx finales con wav2pzx (problema 4 de la memoria): los bloques pequeños perdían un bit al volver a audio |

## Ejemplo de uso

Orientativo: muestra el orden de los pasos. Los parámetros de los bloques largos son los reales de Cobra y Rambo; el registro completo de cada toma, conversión y reintento está en la memoria.

```
# 1. Diagnóstico de la toma
python3 analiza_wav.py caraA-toma1.wav

# 2. Bloques que salen por cruces por cero (Enduro Racer y Cavelon) y wav limpio con ellos
python3 decodifica_cruces.py caraA-toma1.wav --limpio limpio.wav

# 3. Bloques largos: Cobra (lectura directa) y Rambo (reconstruido, con la corrección declarada)
python3 reconstruye_bloque.py caraB-toma1.wav --tono 311.55 --bytes 49054 --inicio ff4400421b --salida cobra.bin
python3 reconstruye_bloque.py caraA-toma1.wav --tono 281 --bytes 49054 --inicio ff44002060 \
    --final f53e013255fff1fbc9000018@49041 --corrige 43593:503dab56:603db6aa --salida rambo.bin

# 4. Conversión del wav limpio (con todos los bloques de la cara) a tzx, pausas y marcas de parada,
#    y lista de bloques
audio2tape -r limpio.wav provisional.tzx
python3 marca_paradas.py provisional.tzx caraA.tzx --programas RAMBO ENDURO cavelon
tzxlist caraA.tzx
```

Los tzx se dan por buenos solo si cargan en FUSE a velocidad real (sin carga acelerada); comparar bytes no basta.
