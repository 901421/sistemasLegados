#!/usr/bin/env bash
# Practica 4 - Conversion de una grabacion wav a tzx.
#
# Uso: wav2tzx.sh ENTRADA.wav SALIDA.tzx [wav2pzx|audio2tape]
#
#   wav2pzx    (por defecto) wav2pzx 3.0 de Fredrick Meunier -> .pzx -> tapeconv -> .tzx
#              Guarda los pulsos tal cual: conserva cargadores turbo y no pierde el ultimo bloque.
#   audio2tape audio2tape -r de fuse-utils: bloques estandar con tiempos ideales.
#              Necesita senal despues del ultimo bloque (ver analiza_wav.py --cola).
#
# La entrada recomendada es mono, 8 bit, 44,1 kHz (analiza_wav.py --mono8).
# Al terminar muestra la lista de bloques con tzxlist.
set -euo pipefail

if [ $# -lt 2 ]; then
    sed -n '2,13p' "$0"
    exit 1
fi
ENTRADA=$1
SALIDA=$2
METODO=${3:-wav2pzx}
W2P=${WAV2PZX_DIR:-/mnt/c/Users/imadx/sl-p4/herramientas/wav2pzx}

case "$METODO" in
    wav2pzx)
        PZX="${SALIDA%.tzx}.pzx"
        java -cp "$W2P/wav2pzx-3.0.jar:$W2P/dependency-jars/guava-19.0.jar:$W2P/dependency-jars/javafx-base-21.0.5-linux.jar" \
            xyz.meunier.wav2pzx.WAV2PZX "$ENTRADA" "$PZX"
        tapeconv "$PZX" "$SALIDA"
        ;;
    audio2tape)
        audio2tape -r "$ENTRADA" "$SALIDA"
        ;;
    *)
        echo "Metodo desconocido: $METODO (wav2pzx o audio2tape)" >&2
        exit 1
        ;;
esac

echo
echo "=== tzxlist $SALIDA ==="
tzxlist "$SALIDA"
