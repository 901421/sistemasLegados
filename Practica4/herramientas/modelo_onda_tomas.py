#!/usr/bin/env python3
"""Modelo de onda con dos tomas para una zona que no se resuelve (Practica 4).

Uso: modelo_onda_tomas.py LECTURAS1.pkl[:clave] TOMA1.wav TONO1 LECTURAS2.pkl[:clave] TOMA2.wav TONO2
                          --ec NL1 K1 NL2 K2 --byte B [--detector cruces|cinta] [--cola N] [--tope N]

Junta las dos tomas como junta_tomas.py (dos tomas) y toma la zona distinta mas
cercana al byte B. La amplia mientras la calidad sea < 0,75 en alguna toma (como
mucho --tope bits por lado) y exige que los 40 bits de cada borde sean iguales
en las dos tomas. Con el modelo bits -> onda de reconstruye_bloque.py, ajustado
con la senal limpia de alrededor de la zona en cada toma (el ajuste fuera de la
zona tiene que llegar a 0,9 o se para), busca las secuencias de bits que mejor
explican la onda: de la duracion medida en cada toma, partiendo de las dos
lecturas, de todo ceros, de todo unos y de 12 al azar, y mejorando por vecinas.
Cada secuencia se puntua con la suma de los restos de las dos tomas.

Escribe las 12 mejores con su resto en cada toma, su puesto en cada toma por
separado y el XOR del bloque con esa secuencia y las demas zonas como las deja
la junta. Criterio de la practica: una zona solo se da por resuelta si el mismo
candidato gana en las dos tomas con margen; el XOR no elige.

TONO: inicio aproximado del tono guia del bloque en esa toma (el mismo que se dio
a lee_bloque.py). --detector: el detector de tonos con el que se leyo (cruces,
el de lee_bloque.py; cinta, el de decodifica_cinta.py).
"""
import argparse, os, pickle, random, sys
from fractions import Fraction
import numpy as np
from scipy.signal import butter, resample_poly, sosfiltfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import decodifica_cinta as D
import decodifica_cruces as C
import reconstruye_bloque as R
from junta_tomas import carga, elige, junta_dos

FS, Q, F2, K, UNIDAD = R.FS, R.Q, R.F2, R.K, R.UNIDAD


def senal(wav, tono, largo, detector):
    """Misma senal X2 (a F2) que usa reconstruye_bloque.py para el modelo.
    detector: el mismo con el que se hizo la lectura ('cinta' = D.pil, 'cruces' = C.pilotos)."""
    D.prepara(wav, 0, None)
    pil = D.pil if detector == 'cinta' else C.pilotos(D.x, D.sr)
    i = min(range(len(pil)), key=lambda k: abs(pil[k][0] - tono))
    ini, c = pil[i]
    assert abs(ini - tono) < 2
    fin = min(pil[i + 1][0] if i + 1 < len(pil) else len(D.x) / D.sr, c + largo * 8 * 2 * 488.6e-6 + 5)
    fr = Fraction(2 / D.speed(ini, c)).limit_denominator(60)
    cruda = np.array(D.x[int((c - .3) * D.sr):int(fin * D.sr)])
    X2 = resample_poly(cruda, fr.numerator, fr.denominator * Q)
    X2 = sosfiltfilt(butter(2, 60, 'high', fs=F2, output='sos'), X2)
    return sosfiltfilt(butter(4, 7000, fs=F2, output='sos'), X2)


def modelo(X, st, b, lo, hi):
    """resto(s) para la zona [lo, hi) de una toma (copia de reconstruye_bloque.resuelve)."""
    i = (lo + hi) // 2
    # cerca del principio del bloque no hay 5200 bits antes: el tramo empieza en el bit 0
    # y la onda justo despues del primer bit (como zona.py del 2026-12-01)
    d = slice(max(0, i - 5200), i + 5200)
    a0, n0 = max(int(st[i] / Q - 2 * F2), int(st[d.start] / Q) + 30), 4 * F2
    M, t = R.matriz(R.onda(st[d], b[d], a0, n0)), np.arange(a0 + K, a0 + n0 - K)
    w = (t < st[lo - 20] / Q) | (t > st[hi + 20] / Q)
    G = M[w].T @ M[w]
    h = np.linalg.solve(G + np.eye(len(G)) * np.trace(G) / len(G) * 1e-3, M[w].T @ X[t][w])
    ajuste = np.corrcoef(M[w] @ h, X[t][w])[0, 1]
    s0, s1 = st[lo], st[hi]
    u = int(round((s1 - s0) / UNIDAD))
    p0 = int(s0 / Q) - 20
    n = int(s1 / Q) + 20 - p0
    y = X[p0:p0 + n]
    nudos = np.linspace(0, n, 7)
    tri = np.array([np.interp(np.arange(n), nudos, np.eye(7)[j]) for j in range(7)]).T
    base, sua = np.vander(np.linspace(-1, 1, n), 6), np.hanning(19) / np.hanning(19).sum()

    def resto(s):
        uu = sum(s) + len(s)
        pos = s0 + (s1 - s0) / uu * np.r_[0, np.cumsum(np.array(s[:-1]) + 1)]
        z = R.onda(np.r_[st[lo - 40:lo], pos, st[hi:hi + 40]], np.r_[b[lo - 40:lo], s, b[hi:hi + 40]], p0 - K, n + 2 * K)
        pr = R.matriz(z) @ h
        A = np.hstack([tri * pr[:, None], tri * np.convolve(pr, sua, 'same')[:, None], base])
        c, *_ = np.linalg.lstsq(np.vstack([A, np.eye(A.shape[1]) * .02]), np.r_[y, np.zeros(A.shape[1])], rcond=None)
        e = y - A @ c
        return float(e @ e / (y @ y))
    return resto, u, ajuste, (s1 - s0) / UNIDAD


def rehace(b1, zonas, a, e):
    """Bits de la toma 1 en [a, e) con las zonas ya elegidas por merge aplicadas."""
    out, k = [], a
    zi = {z['i']: z for z in zonas}
    while k < e:
        if k in zi:
            z = zi[k]
            out += [int(v) for v in (z['s1'] if z['toma'] == 1 else z['s2'])]
            k += z['d1']
        else:
            out.append(int(b1[k])); k += 1
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('lect1'); ap.add_argument('wav1'); ap.add_argument('tono1', type=float)
    ap.add_argument('lect2'); ap.add_argument('wav2'); ap.add_argument('tono2', type=float)
    ap.add_argument('--ec', type=int, nargs=4, required=True, metavar=('NL1', 'K1', 'NL2', 'K2'))
    ap.add_argument('--byte', type=float, required=True)
    ap.add_argument('--detector', choices=('cruces', 'cinta'), default='cruces')
    ap.add_argument('--cola', type=int, default=0, help='ultimos bytes con ventana de resincronizacion de 16 bits')
    ap.add_argument('--tope', type=int, default=10**9, help='maximo de bits que se amplia la zona por cada lado')
    ap.add_argument('--salida', help='pickle con la zona y los candidatos')
    args = ap.parse_args()
    L1, largo = carga(args.lect1)
    L2, largo2 = carga(args.lect2)
    if largo != largo2:
        raise SystemExit('las dos tomas no tienen la misma longitud de bloque')
    N = largo * 8
    sel = args.ec
    r1, r2 = elige(L1, *sel[:2]), elige(L2, *sel[2:])
    COLA, TOPE = args.cola, args.tope
    _, zonas, _ = junta_dos(r1, r2, largo, cola=COLA)
    z = min(zonas, key=lambda z: abs(z['byte'] - args.byte))
    b1, q1, st1, b2, q2, st2 = r1['b'], r1['q'], r1['st'], r2['b'], r2['q'], r2['st']
    pre, post = z['j'] - z['i'], (z['j'] + z['d2']) - (z['i'] + z['d1'])
    # zona: lo que tenga calidad < .75 en cualquiera de las dos tomas
    lo, hi = z['i'] - 3, z['i'] + z['d1'] + 3
    lo0, hi0 = lo, hi
    while min(q1[lo - 3:lo + 1].min(), q2[lo + pre - 3:lo + pre + 1].min()) < .75 and lo0 - lo < TOPE:
        lo -= 1
    while min(q1[hi:hi + 4].min(), q2[hi + post:hi + post + 4].min()) < .75 and hi - hi0 < TOPE:
        hi += 1
    if lo0 - lo >= TOPE or hi - hi0 >= TOPE:
        print('  AVISO: zona recortada a %d bits por lado (la senal sigue debil mas alla)' % TOPE)
    lo2, hi2 = lo + pre, hi + post
    for a, bb in ((b1[lo - 40:lo], b2[lo2 - 40:lo2]), (b1[hi:hi + 40], b2[hi2:hi2 + 40])):
        assert (a == bb).all(), 'los bordes de la zona no coinciden en las dos tomas'
    zonas_fuera = [zz for zz in zonas if not (lo <= zz['i'] < hi)]
    print('zona: toma 1 bits %d-%d, toma 2 bits %d-%d (bytes de datos %.1f-%.1f)' % (lo, hi, lo2, hi2, (lo + 0) / 8, hi / 8))
    print('  lectura t1', ''.join(map(str, b1[lo:hi])))
    print('  lectura t2', ''.join(map(str, b2[lo2:hi2])))
    X1, X2 = senal(args.wav1, args.tono1, largo, args.detector), senal(args.wav2, args.tono2, largo, args.detector)
    f1, u1, aj1, uf1 = modelo(X1, st1, b1, lo, hi)
    f2, u2, aj2, uf2 = modelo(X2, st2, b2, lo2, hi2)
    print('  unidades: t1 %.2f, t2 %.2f; ajuste del modelo fuera de la zona: t1 %.3f, t2 %.3f' % (uf1, uf2, aj1, aj2), flush=True)
    if min(aj1, aj2) < .9:
        raise SystemExit('el modelo no encaja fuera de la zona (< 0,9): la onda y los bits no estan alineados; parar')
    vistas = {}

    def r(s):
        if s not in vistas:
            vistas[s] = (f1(s), f2(s))
        return sum(vistas[s])

    azar = random.Random(1)
    res = {}
    for u in sorted({u1, u2}):
        def al_azar():
            o, k = [], 0
            while k < u:
                v = 1 if u - k > 1 and azar.random() < .5 else 0
                o.append(v); k += 1 + v
            return tuple(o)
        semillas = [tuple(int(v) for v in b1[lo:hi]), tuple(int(v) for v in b2[lo2:hi2])]
        semillas = [s for s in semillas if sum(s) + len(s) == u]
        haz = semillas + [(0,) * u, (1,) * (u // 2) + (0,) * (u % 2)] + [al_azar() for _ in range(12)]
        for _ in range(20):
            todas = set(haz)
            for s in haz:
                todas.update(R.vecinas(s))
            nuevo = sorted(todas, key=r)[:14]
            if nuevo == haz:
                break
            haz = nuevo
    orden = sorted(vistas, key=lambda s: sum(vistas[s]))
    antes = rehace(b1, zonas_fuera, 0, lo)
    despues = rehace(b1, zonas_fuera, hi, len(b1))
    print('  %d secuencias evaluadas' % len(vistas))
    print('  puesto  suma    t1      t2     puesto_t1 puesto_t2  XOR  secuencia')
    o1 = sorted(vistas, key=lambda s: vistas[s][0])
    o2 = sorted(vistas, key=lambda s: vistas[s][1])
    out = []
    for k, s in enumerate(orden[:12]):
        bits = (antes + list(s) + despues)[:N]
        d = np.packbits(np.array(bits, np.uint8)).tobytes()
        out.append((s, vistas[s], d))
        print('  %3d  %.4f  %.4f  %.4f  %5d  %5d  %4d  %s' % (k + 1, sum(vistas[s]), *vistas[s], o1.index(s) + 1, o2.index(s) + 1,
                                                          D.xor(d) if len(bits) == N else -1, ''.join(map(str, s))))
    if args.salida:
        with open(args.salida, 'wb') as f:
            pickle.dump(dict(zona=(lo, hi, lo2, hi2), cand=out, vistas=vistas), f)


if __name__ == '__main__':
    main()
