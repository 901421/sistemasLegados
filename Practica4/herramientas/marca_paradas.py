#!/usr/bin/env python3
"""Pausas y marcas de parada en un tzx de audio2tape (Practica 4).

Uso: marca_paradas.py ENTRADA.tzx SALIDA.tzx --programas NOMBRE [NOMBRE ...]

Deja 1 s de pausa detras de cada bloque estandar (0x10) y anade «parar la cinta»
(0x20 con duracion 0) al final de cada programa, es decir, antes de cada cabecera
de tipo Program con uno de los nombres dados, y al final. Los datos no cambian.
Quita los separadores de audio2tape (pausas y tonos 0x12 de un solo pulso) y se
detiene ante cualquier otro tipo de bloque.
"""
import argparse


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('entrada')
    ap.add_argument('salida')
    ap.add_argument('--programas', nargs='+', required=True, metavar='NOMBRE',
                    help='nombre de la cabecera con la que empieza cada programa')
    a = ap.parse_args()
    t = open(a.entrada, 'rb').read()
    if t[:8] != b'ZXTape!\x1a':
        raise SystemExit('no es un tzx')
    bloques, p = [], 10
    while p < len(t):
        if t[p] == 0x20:
            p += 3
        elif t[p] == 0x12 and t[p + 3:p + 5] == b'\x01\x00':
            p += 5
        elif t[p] == 0x10:
            n = t[p + 3] + 256 * t[p + 4]
            bloques.append(t[p + 5:p + 5 + n])
            p += 5 + n
        else:
            raise SystemExit('bloque 0x%02x no previsto' % t[p])
    out, faltan = t[:10], list(a.programas)
    for i, d in enumerate(bloques):
        if len(d) == 19 and d[0] == 0 and d[1] == 0 and d[2:12].decode('latin-1').rstrip() in faltan:
            faltan.remove(d[2:12].decode('latin-1').rstrip())
            if i:
                out += b'\x20\x00\x00'
        out += b'\x10' + (1000).to_bytes(2, 'little') + len(d).to_bytes(2, 'little') + d
    if faltan:
        raise SystemExit('no estan: %s' % faltan)
    out += b'\x20\x00\x00'
    open(a.salida, 'wb').write(out)
    print(len(bloques), 'bloques y', len(a.programas), 'marcas de parada ->', a.salida)


if __name__ == '__main__':
    main()
