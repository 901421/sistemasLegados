#!/usr/bin/env python3
"""Reconstruye un bloque largo de una grabacion de ZX Spectrum (Practica 4).

Uso: reconstruye_bloque.py GRABACION.wav --tono S --bytes N --inicio HEX --salida BLOQUE.bin
                           [--final HEX@POS] [--corrige POS:LEIDO:NUEVO ...]

  --tono S      segundo en que empieza el tono guia del bloque
  --bytes N     longitud con flag y checksum (la pide el cargador; se lee a mano)
  --inicio HEX  primeros bytes del bloque (flag y los siguientes)
  --final       bytes que deben quedar en esa posicion; se reconocen a mano
  --corrige     cambio manual declarado; se comprueba que lo leido coincide

1. Ecualiza la senal (minimos cuadrados sobre ella misma, lineal y no lineal) y
   busca la secuencia de bits mas probable (programacion dinamica).
2. Si todas las lecturas con XOR 0 de ese tamano son iguales, las hay en los dos
   ecualizadores y son mayoria, es una LECTURA DIRECTA: se guarda y se termina.
3. Si no, busca las zonas sin senal y, en cada una, compara secuencias de bits con
   la onda grabada. El XOR no interviene en la eleccion. --final descarta las
   combinaciones que no dejan el final en su sitio.
4. Aplica --corrige y calcula el XOR, que solo confirma: acierta por azar 1 de
   cada 256 veces. El resultado es RECONSTRUIDO, no una lectura directa.
"""
import argparse
import itertools
import random
from collections import Counter
from fractions import Fraction
import numpy as np
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, fftconvolve, resample_poly, sosfiltfilt
import decodifica_cinta as D

FS, Q = 88200, 4                # frecuencia de decodificacion y diezmado del ecualizador
F2, KK = FS // Q, 36            # frecuencia y semilongitud del ecualizador
K = 45                          # semilongitud del modelo bits -> onda
UNIDAD = 43.1                   # muestras de un bit 0 a FS (un bit 1 ocupa dos)


def a_bytes(bits):
    return np.packbits(np.asarray(bits, np.uint8)).tobytes()


def a_bits(datos):
    return ''.join('{:08b}'.format(v) for v in datos)


# ---------------------------------------------------------------- ecualizador

def canales(x, no_lineal):
    x = x / x.std()
    c = [x]
    if no_lineal:
        c += [x * x - (x * x).mean(), x**3, abs(x) - abs(x).mean()]
    return [v / v.std() for v in c]


def ajusta(C, z):
    """Filtros (uno por canal) que convierten C en z, por minimos cuadrados."""
    n, m = len(z), 2 * KK + 1
    N = 1 << int(np.ceil(np.log2(2 * n)))
    F, Z = [np.fft.rfft(c, N) for c in C], np.fft.rfft(z, N)
    A, b = np.zeros((len(C) * m,) * 2), np.zeros(len(C) * m)
    idx = np.arange(m)[:, None] - np.arange(m)[None, :]
    for i in range(len(C)):
        for j in range(len(C)):
            A[i * m:(i + 1) * m, j * m:(j + 1) * m] = np.fft.irfft(F[i] * np.conj(F[j]), N)[-idx]
        b[i * m:(i + 1) * m] = np.fft.irfft(Z * np.conj(F[i]), N)[np.arange(m) - KK]
    A += np.eye(len(A)) * A[0, 0] * 5e-4
    return np.linalg.solve(A, b).reshape(len(C), m)


def aplica(C, h):
    return sum(fftconvolve(c, k)[KK:KK + len(c)] for c, k in zip(C, h))


def sube(y):
    return resample_poly(y, Q, 1)


def cuadrada(st, bi, n):
    return D.sq(st, bi, n * Q)[Q // 2::Q][:n]


def ecualiza(x, no_lineal):
    """Senal ecualizada: ajuste inicial sobre 8 s y despues por tramos de 6, 4 y 3 s."""
    C, i0 = canales(x, no_lineal), int(.35 * F2)
    e0, mejor = min(len(x), i0 + 8 * F2), None
    for forma in (x, -x, -np.gradient(x)):
        y = forma / forma.std()
        for it in range(10):
            st, bi, _ = D.dp(sube(y[i0:e0]))
            if len(bi) < 20:
                break
            z = cuadrada(st, bi, e0 - i0)
            n = 1 if it < 5 else len(C)     # primero lineal
            h = ajusta([v[i0:e0] for v in C[:n]], z)
            y = aplica(C[:n], h)
        if len(bi) >= 20:
            cor = np.corrcoef(y[i0:e0], z)[0, 1]
            if mejor is None or cor > mejor[0]:
                mejor = cor, h
    y = aplica(C, mejor[1])
    salidas = [y]
    for T in (6, 4, 3):
        for _ in range(2):
            st, bi, _s = D.dp(sube(y[i0:]))
            z = cuadrada(st, bi, len(y) - i0)
            o, w, H = np.zeros(len(y)), np.zeros(len(y)), T * F2 // 2
            for s in range(i0, len(x), H):
                b = min(len(x), s + 2 * H)
                a = max(i0, b - 2 * H) if b - s < F2 else s
                if b - a < F2 // 3:
                    continue
                tri = np.interp(np.arange(b - a), [0, (b - a) / 2, b - a], [.01, 1, .01])
                o[a:b] += tri * aplica([v[a:b] for v in C], ajusta([v[a:b] for v in C], z[a - i0:b - i0]))
                w[a:b] += tri
            y = y.copy()
            y[w > 0] = o[w > 0] / w[w > 0]
        salidas.append(y)
    return salidas


def lee(y, inicio):
    """(senal, comienzo de cada bit, bits, calidad) desde los bytes de inicio."""
    Y = sube(y)
    st, bi, _ = D.dp(Y, int(.02 * FS), int(.14 * FS), 8.)
    t = ''.join(map(str, bi[:3000]))
    k = t.find(a_bits(inicio))
    if k < 0:
        return None
    en, cs = np.r_[st[1:], st[-1] + 84], np.r_[0, np.cumsum(Y)]
    m = st + (en - st) // 2
    q = (2 * cs[m] - cs[st] - cs[en]) / (en - st)
    return st[k:], bi[k:], q[k:] / np.median(q)


# ------------------------------------------------- modelo hacia delante (bits -> onda)

def onda(st, bi, a, n):
    """Onda cuadrada de los bits, con bordes fraccionarios, a partir de la muestra a."""
    e = np.r_[st, st[-1] + (84 if bi[-1] else 43)] / Q
    ed = np.sort(np.r_[e, (e[:-1] + e[1:]) / 2])
    ac = np.r_[0, np.cumsum(np.diff(ed) * np.where(np.arange(len(ed) - 1) % 2 == 0, 1, -1))]
    return np.diff(np.interp(np.arange(a, a + n + 1) - .5, ed, ac))


def matriz(z):
    c = [z]
    for k in (4, 7, 10, 14, 19, 24):    # productos: la cinta deforma de forma no lineal
        v = np.zeros_like(z)
        v[k:] = z[k:] * z[:-k]
        c.append(v)
    return np.hstack([np.lib.stride_tricks.sliding_window_view(v, 2 * K + 1) for v in c])


def vecinas(b):
    for j in range(len(b)):
        if b[j] == 1:
            yield b[:j] + (0, 0) + b[j + 1:]
        if j + 1 < len(b) and b[j] == 0 == b[j + 1]:
            yield b[:j] + (1,) + b[j + 2:]
        if j + 1 < len(b) and b[j] != b[j + 1]:
            yield b[:j] + (b[j + 1], b[j]) + b[j + 2:]


def resuelve(X, st, b, q, i):
    """Secuencias candidatas para la zona sin senal en torno al bit i, de mejor a peor."""
    lo, hi = i - 5, i + 5
    while min(q[lo - 2:lo + 1]) < .75:
        lo -= 1
    while min(q[hi:hi + 3]) < .75:
        hi += 1
    # modelo ajustado con 2 s a cada lado, sin la zona
    a0, n0, d = int(st[i] / Q - 2 * F2), 4 * F2, slice(i - 5200, i + 5200)
    M, t = matriz(onda(st[d], b[d], a0, n0)), np.arange(a0 + K, a0 + n0 - K)
    w = (t < st[lo - 20] / Q) | (t > st[hi + 20] / Q)
    G = M[w].T @ M[w]
    h = np.linalg.solve(G + np.eye(len(G)) * np.trace(G) / len(G) * 1e-3, M[w].T @ X[t][w])
    s0, s1 = st[lo], st[hi]
    u = int(round((s1 - s0) / UNIDAD))      # la duracion fija cuantos bits caben
    p0 = int(s0 / Q) - 20
    n = int(s1 / Q) + 20 - p0
    y = X[p0:p0 + n]
    nudos = np.linspace(0, n, 7)
    tri = np.array([np.interp(np.arange(n), nudos, np.eye(7)[j]) for j in range(7)]).T
    base, sua = np.vander(np.linspace(-1, 1, n), 6), np.hanning(19) / np.hanning(19).sum()

    def resto(s):
        pos = s0 + (s1 - s0) / u * np.r_[0, np.cumsum(np.array(s[:-1]) + 1)]
        z = onda(np.r_[st[lo - 40:lo], pos, st[hi:hi + 40]], np.r_[b[lo - 40:lo], s, b[hi:hi + 40]], p0 - K, n + 2 * K)
        pr = matriz(z) @ h
        # en la zona se permite que varien el nivel y los graves
        R = np.hstack([tri * pr[:, None], tri * np.convolve(pr, sua, 'same')[:, None], base])
        c, *_ = np.linalg.lstsq(np.vstack([R, np.eye(R.shape[1]) * .02]), np.r_[y, np.zeros(R.shape[1])], rcond=None)
        e = y - R @ c
        return float(e @ e / (y @ y))

    azar, vistas = random.Random(1), {}

    def r(s):
        if s not in vistas:
            vistas[s] = resto(s)
        return vistas[s]

    def al_azar():
        o, k = [], 0
        while k < u:
            v = 1 if u - k > 1 and azar.random() < .5 else 0
            o.append(v)
            k += 1 + v
        return tuple(o)

    haz = [(0,) * u, (1,) * (u // 2) + (0,) * (u % 2)] + [al_azar() for _ in range(12)]
    for _ in range(14):
        todas = set(haz)
        for s in haz:
            todas.update(vecinas(s))
        nuevo = sorted(todas, key=r)[:14]
        if nuevo == haz:
            break
        haz = nuevo
    orden = sorted(vistas, key=vistas.get)
    print('  bytes %.1f-%.1f, %d secuencias evaluadas; lectura %s' % (lo / 8, hi / 8, len(vistas), ''.join(map(str, b[lo:hi]))))
    for s in orden[:3]:
        print('    resto %.4f  %s' % (vistas[s], ''.join(map(str, s))))
    return lo, hi, [(''.join(map(str, s)), vistas[s]) for s in orden[:12]]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('wav')
    ap.add_argument('--tono', type=float, required=True)
    ap.add_argument('--bytes', type=int, required=True, dest='largo')
    ap.add_argument('--inicio', type=bytes.fromhex, required=True)
    ap.add_argument('--final')
    ap.add_argument('--corrige', nargs='*', default=[])
    ap.add_argument('--salida', required=True)
    a = ap.parse_args()

    D.prepara(a.wav, 0, None)
    i = min(range(len(D.pil)), key=lambda k: abs(D.pil[k][0] - a.tono))
    ini, c = D.pil[i]
    fin = min(D.pil[i + 1][0] if i + 1 < len(D.pil) else len(D.x) / D.sr, c + a.largo * 8 * 2 * 488.6e-6 + 5)
    fr = Fraction(2 / D.speed(ini, c)).limit_denominator(60)
    cruda = np.array(D.x[int((c - .3) * D.sr):int(fin * D.sr)])
    X = resample_poly(cruda, fr.numerator, fr.denominator)
    X = sosfiltfilt(butter(2, 60, 'high', fs=FS, output='sos'), X)
    X = sosfiltfilt(butter(4, 9000, fs=FS, output='sos'), X)
    niv = np.sqrt(uniform_filter1d(X**2, int(.03 * FS)))
    ref = np.median(niv[:int(.2 * FS)])
    mudo = uniform_filter1d((niv < .12 * ref).astype(float), int(.15 * FS)) > .99
    f = np.flatnonzero(mudo[int(.35 * FS):])
    e = len(X) if not len(f) else f[0] + int(.35 * FS) - int(.05 * FS)
    x = resample_poly((X / (niv + .03 * ref))[:e], 1, Q)

    votos, base = {}, None
    for nl in (0, 1):
        votos[nl] = Counter()
        for k, y in enumerate(ecualiza(x, nl)):
            l = lee(y, a.inicio)
            if l is None or len(l[1]) < a.largo * 8:
                continue
            votos[nl][a_bytes(l[1][:a.largo * 8])] += 1
            if nl and k == 2:
                base = l
        print('ecualizador', 'no lineal:' if nl else 'lineal:', [(n, 'XOR %d' % D.xor(d)) for d, n in votos[nl].most_common()], flush=True)
    buenas = [{d for d in v if D.xor(d) == 0} for v in votos.values()]
    if buenas[0] == buenas[1] and len(buenas[0]) == 1:
        d = next(iter(buenas[0]))
        if all(2 * v[d] > sum(v.values()) for v in votos.values()):
            open(a.salida, 'wb').write(d)
            print('LECTURA DIRECTA: %d bytes, XOR 0 -> %s' % (len(d), a.salida))
            return
    if base is None:
        raise SystemExit('sin lectura de partida')

    st, b, q = base
    X2 = resample_poly(cruda, fr.numerator, fr.denominator * Q)
    X2 = sosfiltfilt(butter(2, 60, 'high', fs=F2, output='sos'), X2)
    X2 = sosfiltfilt(butter(4, 7000, fs=F2, output='sos'), X2)
    media, zonas = np.convolve(q, np.ones(8) / 8, 'same'), []
    for j in np.flatnonzero(media[:(a.largo - 20) * 8] < .45):
        if j < 100:
            continue
        if zonas and j - zonas[-1] < 200:
            if media[j] < media[zonas[-1]]:
                zonas[-1] = j
        else:
            zonas.append(j)
    print(len(zonas), 'zonas sin senal')
    S = [resuelve(X2, st, b, q, j) for j in zonas]
    t, res = ''.join(map(str, b)), []
    esperado, pos = (bytes.fromhex(a.final.split('@')[0]), int(a.final.split('@')[1])) if a.final else (b'', 0)
    for comb in itertools.product(*[s[2] for s in S]):
        o, ant = '', 0
        for (lo, hi, _), (s, _r) in zip(S, comb):
            o, ant = o + t[ant:lo] + s, hi
        o = (o + t[ant:])[:a.largo * 8]
        d = a_bytes([int(v) for v in o])
        res.append((sum(r for _, r in comb), d, d[pos:pos + len(esperado)] == esperado))
    res.sort(key=lambda r: r[0])
    valen = [k for k, r in enumerate(res) if r[2]]
    print('combinaciones: %d; con el final en su sitio: %d, en los puestos %s por parecido con la onda' % (len(res), len(valen), [k + 1 for k in valen[:5]]))
    if not valen:
        raise SystemExit('ninguna combinacion deja el final en su sitio')
    d = bytearray(res[valen[0]][1])
    print('XOR antes de las correcciones manuales:', D.xor(bytes(d)))
    for cor in a.corrige:
        p, leido, nuevo = cor.split(':')
        p, leido, nuevo = int(p), bytes.fromhex(leido), bytes.fromhex(nuevo)
        if bytes(d[p:p + len(leido)]) != leido or len(leido) != len(nuevo):
            raise SystemExit('en %d se esperaba %s y hay %s' % (p, leido.hex(), d[p:p + len(leido)].hex()))
        d[p:p + len(nuevo)] = nuevo
        print('CORRECCION MANUAL en %d: %s -> %s' % (p, leido.hex(), nuevo.hex()))
    open(a.salida, 'wb').write(d)
    print('RECONSTRUIDO: %d bytes, XOR %d -> %s' % (len(d), D.xor(bytes(d)), a.salida))


if __name__ == '__main__':
    main()
