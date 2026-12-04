#!/usr/bin/env python3
"""Monta un tzx con bloques ya leidos, o saca los bloques de un tzx (Practica 4).

Uso:
  monta_tzx.py SALIDA.tzx ELEMENTO [ELEMENTO ...]
  monta_tzx.py --extrae ENTRADA.tzx CARPETA

ELEMENTO, en el orden de la cinta:
  FICHERO.bin          bloque estandar (0x10) con esos bytes (flag, datos y
                       checksum) y 1000 ms de pausa detras
  @comentario=TEXTO    bloque de comentario (0x30), en ASCII
  @parada              «parar la cinta» (0x20 con duracion 0): FUSE para la
                       cinta y espera a que se pulse play (F8)

Antes de escribir comprueba que cada bloque de datos da XOR 0 (checksum
correcto) y lo dice si no. --extrae escribe cada bloque 0x10 de un tzx en
CARPETA/NN.bin y lista los demas bloques, para poder montarlo de nuevo.
TZX version 1.20.
"""
import argparse, os, struct, sys

CABECERA = b'ZXTape!\x1a\x01\x14'


def xor(b):
    x = 0
    for v in b:
        x ^= v
    return x


def monta(salida, elementos):
    out = bytearray(CABECERA)
    for e in elementos:
        if e == '@parada':
            out += b'\x20' + struct.pack('<H', 0)
        elif e.startswith('@comentario='):
            t = e[len('@comentario='):].encode('ascii')
            if len(t) > 255:
                raise SystemExit('comentario de mas de 255 caracteres')
            out += b'\x30' + bytes([len(t)]) + t
        else:
            d = open(e, 'rb').read()
            if xor(d) != 0:
                print('AVISO: %s da XOR %d (checksum incorrecto)' % (e, xor(d)))
            out += b'\x10' + struct.pack('<HH', 1000, len(d)) + d
    open(salida, 'wb').write(out)


def extrae(entrada, carpeta):
    b = open(entrada, 'rb').read()
    if b[:8] != CABECERA[:8]:
        raise SystemExit('no es un tzx')
    os.makedirs(carpeta, exist_ok=True)
    i, n = 10, 0
    while i < len(b):
        t = b[i]
        if t == 0x10:
            p, l = struct.unpack('<HH', b[i + 1:i + 5])
            f = os.path.join(carpeta, '%02d.bin' % n)
            open(f, 'wb').write(b[i + 5:i + 5 + l])
            print('%s  0x10, %d bytes, pausa %d ms, XOR %d' % (f, l, p, xor(b[i + 5:i + 5 + l])))
            i += 5 + l
        elif t == 0x20:
            print('@parada' if struct.unpack('<H', b[i + 1:i + 3])[0] == 0 else '0x20 pausa'); i += 3
        elif t == 0x30:
            l = b[i + 1]
            print('@comentario=' + b[i + 2:i + 2 + l].decode('ascii')); i += 2 + l
        else:
            raise SystemExit('bloque 0x%02x no soportado' % t)
        n += 1


def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--extrae':
        if len(sys.argv) != 4:
            raise SystemExit(__doc__)
        extrae(sys.argv[2], sys.argv[3])
        return
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('salida')
    ap.add_argument('elementos', nargs='+')
    a = ap.parse_args()
    monta(a.salida, a.elementos)


if __name__ == '__main__':
    main()
