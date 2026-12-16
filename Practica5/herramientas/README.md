# Herramientas de la Práctica 5

Scripts propios usados en la práctica. Todos son Python 3; los que dibujan o generan documentos usan Pillow y python-docx.

## legado3.bin (snapshot de Amstrad CPC)

| Script | Qué hace | Uso |
|---|---|---|
| `sna_mem0.py` | Descomprime el bloque `MEM0` (RLE con marcador `E5h`) de un snapshot SNA v3 y escribe los 64 KB de RAM. Imprime el tamaño comprimido, el descomprimido y si el bloque llega justo al final del fichero. | `python3 sna_mem0.py legado3.bin ram.bin` |
| `sna_pantalla.py` | Dibuja la pantalla guardada en el snapshot a partir de la RAM: lee de la cabecera el modo de vídeo, la paleta y los registros del CRTC. | `python3 sna_pantalla.py legado3.bin ram.bin pantalla.png` |
| `sna_descomprime.py` | Crea una copia del snapshot con la RAM sin comprimir y el tamaño de memoria en la cabecera (`6Bh`), que es lo que lee Caprice32. El original no se modifica. | `python3 sna_descomprime.py legado3.bin legado3-sin-comprimir.sna` |

## Memoria

| Script | Qué hace | Uso |
|---|---|---|
| `diagramas.py` | Dibuja los diagramas de la memoria en `capturas/memoria/`: comprobación de la llave de legado2 y cadena de grabación de la canción. | `python3 diagramas.py` |
| `memoria.py` | Genera `docs/memoria-SL-P5-02.docx`. El anexo A se lee de `docs/intentos.md`. El PDF se exporta después con Word. | `python3 memoria.py` |
