# Borrador para la memoria: recuperación de bloques dañados

Para el apartado 4 del guion (R16, R19, R20, R21, R24). Datos completos en `docs/intentos.md`.

## Problema

La grabación pierde agudos y deforma la onda. Los conversores que se fijan en los cruces por cero (wav2pzx, audio2tape) no sacan de ella los bloques de 49054 bytes de Cobra y Rambo. El error típico es leer un bit 1 como dos bits 0, porque duran lo mismo.

## Método

1. **Ecualización.** Se calcula por mínimos cuadrados un filtro que deshace la deformación, ajustado por tramos sobre la propia grabación. Hay una versión lineal y otra no lineal.
2. **Decodificación.** Por programación dinámica (como en el algoritmo de Viterbi) se busca la secuencia de bits que mejor explica la señal ecualizada.
3. **Zonas sin señal.** Donde la calidad cae, el programa simula la onda de cada secuencia candidata, con la deformación medida en la parte sana de alrededor, y elige la que más se parece a la grabada. La búsqueda es guiada, no exhaustiva, y no usa el checksum.
4. **Comprobación.** La posición del final del bloque, la coherencia del código y de los datos, el checksum y la carga en FUSE. El checksum es un XOR de 8 bits y acierta por azar 1 de cada 256 veces, así que solo confirma.
5. **Creación del tzx.** Con los bits obtenidos se genera un wav limpio a velocidad estándar, con un tono guía al final, que `audio2tape -r` (fuse-emulator-utils) convierte en tzx de bloques estándar. Después, `herramientas/marca_paradas.py` pone 1 s de pausa tras cada bloque y una marca de «parar la cinta» al final de cada programa, sin cambiar los datos. Los bloques del tzx se comparan byte a byte con los decodificados.

Antes se usó wav2pzx con tapeconv. Los datos salían iguales, pero en el tzx se perdía un bit al final de los bloques pequeños al volver a pasarlo a audio, y en FUSE solo cargaba con la carga acelerada. Comparar los bytes no bastaba para dar por bueno el tzx.

El programa es `herramientas/reconstruye_bloque.py` (Python, numpy y scipy). Dos datos se leen a mano y se le pasan como parámetro: la longitud del bloque, que está en el cargador (`LD DE,49052`, más flag y checksum), y el final reconocible del bloque.

## Resultados

| Programa | Resultado |
|---|---|
| Cobra | Lectura directa, sin cambiar bits: XOR 0 con los dos ecualizadores. Carga y se ejecuta |
| Rambo | Reconstruido. Tres zonas elegidas por la forma de la onda; una cuarta, en el byte 43593, corregida a mano. Carga y se ejecuta |
| ¿1942? | No recuperado. Cargador verificado; en el bloque grande sobra un bit que no se ha localizado y hay un tramo con muy poca señal |
| Goonies | No recuperado. Corte de unos 30 bits en el que la onda no distingue entre candidatas |

En Rambo, la corrección manual cambia `50 3D AB 56` por `60 3D B6 AA` en una fila de un gráfico. Se dedujo de las filas vecinas cuando ya se sabía que el checksum fallaba (XOR 209). Por eso el XOR 0 final no la confirma de forma independiente, aunque es también la lectura que mejor se ajusta a la onda de las 12 comparadas. En FUSE solo se han probado los primeros instantes de la partida. A velocidad real se ha comprobado el principio de la carga (cabecera, cargador y pantalla); el bloque entero, solo con la carga acelerada.

## Carga en FUSE

`caraA.tzx` contiene Rambo, Enduro y Cavelon; `caraB.tzx`, Cobra. Para cada programa: reset, `LOAD ""` y Enter. En Enduro (tras `CARGADOR`) y en Cavelon (tras la pantalla de carga) hay que pulsar F8 para que la cinta siga, y ninguna otra tecla hasta que arranque.

## Cómo repetirlo

```
PY=~/.venvs/pdf/bin/python
$PY herramientas/reconstruye_bloque.py grabaciones/caraB-toma1.wav --tono 311.55 --bytes 49054 --inicio ff4400421b --salida cobra.bin
$PY herramientas/reconstruye_bloque.py grabaciones/caraA-toma1.wav --tono 281 --bytes 49054 --inicio ff44002060 \
    --final f53e013255fff1fbc9000018@49041 --corrige 43593:503dab56:603db6aa --salida rambo.bin
```

SHA-256: Cobra `1db9087cb0b61d65686f8ec8b92361d9b0ba75d1930b98cffefba6b2ab787e9c`; Rambo `5ee4756f8e9f211a36bbb825745abb03061aee3781cde45ef6ce677f22e4d5fc`. Son los mismos bloques que cargaron en FUSE.
