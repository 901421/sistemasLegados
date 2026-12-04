#!/usr/bin/env python3
"""Lecturas de un bloque de una toma con los ocho ecualizadores (Practica 4).

Uso:
  lee_bloque.py TOMA.wav --tono S --largo N --inicio HEX --salida LECTURAS.pkl
  lee_bloque.py TOMA.wav --tramo T0 T1 --tono S --largo N [--inicio HEX] [--ref A B] --salida LECTURAS.pkl

Modo normal (--tono): el bloque empieza tras el tono guia que hay en S segundos
(+-2 s) y acaba en el primer silencio de mas de 0,15 s. Cada lectura empieza en
los bits de INICIO (los primeros bytes del bloque, con el flag), que se buscan
tras el tono.

Modo tramo (--tramo): se lee el tramo [T0, T1) del wav y el bloque acaba en el
primer silencio de mas de 1 s. El tono de S segundos solo sirve para estimar la
velocidad de la cinta. Sin --inicio se lee desde el primer bit del tramo (una
toma que empieza a mitad del bloque). --ref da el tramo, en segundos desde T0,
con el que se mide el nivel de referencia (por defecto, los primeros 0,2 s).

Preparacion y ecualizadores, los de reconstruye_bloque.py: para cada uno de
los dos ecualizadores (lineal y no lineal) se guardan sus cuatro salidas. Cada
lectura guarda los bits (b), el inicio de cada bit (st) y su calidad (q).
"""
import argparse, os, pickle, sys
from fractions import Fraction
import numpy as np
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, resample_poly, sosfiltfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import decodifica_cinta as D
import decodifica_cruces as C
import reconstruye_bloque as R

FS, Q = R.FS, R.Q


def tono_cercano(t):
    """Tono guia (inicio, fin) mas cercano a t segundos, con el detector de decodifica_cruces."""
    pil = C.pilotos(D.x, D.sr)
    i = min(range(len(pil)), key=lambda k: abs(pil[k][0] - t))
    if abs(pil[i][0] - t) > 2:
        raise SystemExit('el tono encontrado (%.1f s) esta a mas de 2 s del pedido (%.1f s): parar' % (pil[i][0], t))
    return pil, i


def prepara_senal(cruda, vel, ref_s, silencio):
    """Remuestreo a la velocidad nominal, filtros, normalizacion y corte en el primer silencio."""
    fr = Fraction(2 / vel).limit_denominator(60)
    X = resample_poly(cruda, fr.numerator, fr.denominator)
    X = sosfiltfilt(butter(2, 60, 'high', fs=FS, output='sos'), X)
    X = sosfiltfilt(butter(4, 9000, fs=FS, output='sos'), X)
    niv = np.sqrt(uniform_filter1d(X**2, int(.03 * FS)))
    ref = np.median(niv[int(ref_s[0] * FS):int(ref_s[1] * FS)])
    mudo = uniform_filter1d((niv < .12 * ref).astype(float), int(silencio * FS)) > .99
    f = np.flatnonzero(mudo[int(.35 * FS):])
    margen = .05 if silencio < .5 else .55
    e = len(X) if not len(f) else f[0] + int(.35 * FS) - int(margen * FS)
    return resample_poly((X / (niv + .03 * ref))[:e], 1, Q), e


def lee_sin_inicio(y):
    """Como R.lee, pero desde el primer bit (no hay tono ni inicio que buscar)."""
    Y = R.sube(np.r_[y, np.zeros(200)])
    st, bi, _ = D.dp(Y, int(.02 * FS), int(.14 * FS), 8.)
    en, cs = np.r_[st[1:], st[-1] + 84], np.r_[0, np.cumsum(Y)]
    m = st + (en - st) // 2
    q = (2 * cs[m] - cs[st] - cs[en]) / (en - st)
    return st, bi, q / np.median(q)


def lecturas(x, largo, inicio):
    out = []
    for nl in (0, 1):
        for k, y in enumerate(R.ecualiza(x, nl)):
            if inicio:
                l = R.lee(np.r_[y, np.zeros(200)], inicio)   # relleno: evita salirse de la senal al final
            else:
                l = lee_sin_inicio(y)
            if l is None:
                print('  ec', nl, k, 'sin inicio', flush=True)
                continue
            st, b, q = l
            b = np.asarray(b, np.uint8)
            print('  ec', nl, k, '%d bits' % len(b),
                  'XOR %d' % D.xor(R.a_bytes(b[:largo * 8])) if len(b) >= largo * 8 else 'corto', flush=True)
            out.append(dict(nl=nl, k=k, st=st, b=b, q=q))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('wav')
    ap.add_argument('--tono', type=float, required=True, help='inicio aproximado del tono guia, en segundos')
    ap.add_argument('--largo', type=int, required=True, help='bytes del bloque, con flag y checksum')
    ap.add_argument('--inicio', help='primeros bytes del bloque, en hexadecimal')
    ap.add_argument('--tramo', type=float, nargs=2, metavar=('T0', 'T1'))
    ap.add_argument('--ref', type=float, nargs=2, metavar=('A', 'B'), default=(0, .2))
    ap.add_argument('--salida', required=True)
    a = ap.parse_args()
    inicio = bytes.fromhex(a.inicio) if a.inicio else None
    D.prepara(a.wav, 0, None)
    pil, i = tono_cercano(a.tono)
    ini, fin_tono = pil[i]
    vel = D.speed(ini, fin_tono)
    if a.tramo:
        t0, t1 = a.tramo
        silencio = 1.0
    else:
        if not inicio:
            raise SystemExit('sin --tramo hace falta --inicio')
        t0 = fin_tono - .3
        t1 = min(pil[i + 1][0] if i + 1 < len(pil) else len(D.x) / D.sr, fin_tono + a.largo * 8 * 2 * 488.6e-6 + 5)
        silencio = .15
    print('%s: tono en %.1f s (pedido %.1f), fin del tono %.1f; se lee %.2f-%.2f s, velocidad %.4f'
          % (a.wav, ini, a.tono, fin_tono, t0, t1, vel), flush=True)
    cruda = np.array(D.x[int(t0 * D.sr):int(t1 * D.sr)])
    x, e = prepara_senal(cruda, vel, a.ref, silencio)
    print('  fin del bloque en %.2f s del wav' % (t0 + e * vel / FS), flush=True)
    L = lecturas(x, a.largo, inicio)
    with open(a.salida, 'wb') as f:
        pickle.dump({'lecturas': L, 'largo': a.largo, 'wav': a.wav, 'tono': a.tono}, f)


if __name__ == '__main__':
    main()
