#!/usr/bin/env python3
"""Decodificador por cruces por cero, bloque a bloque (Practica 4).

Uso: decodifica_cruces.py GRABACION.wav [--desde S] [--hasta S] [--limpio SALIDA.wav]

Cada bloque se decodifica por separado con varias combinaciones de filtro y
fusionando los pulsos muy cortos. Solo se acepta un bloque si al menos tres
variantes dan los mismos bytes, con XOR 0, sin otra lectura valida y sin mas
de 3 bits anomalos. Con --limpio se genera un wav sin ruido, a velocidad
estandar, con los bloques aceptados, para pasarlo al conversor (wav2tzx.sh).
No acepta bloques turbo. Para senales sin agudos: decodifica_cinta.py.
"""
import argparse
from collections import Counter
from functools import reduce
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
from scipy.ndimage import uniform_filter1d
import decodifica_cinta as D

TIPOS = {0: 'Program', 1: 'Number array', 2: 'Character array', 3: 'Bytes'}


def pilotos(x, sr):
    """Tonos guia. Se compara solo por debajo de 1,8 kHz: con los armonicos, los
    programas con buenos agudos (Enduro) no pasarian el criterio de D.prepara."""
    ancho = sosfiltfilt(butter(3, [300, 1800], 'band', fs=sr, output='sos'), x)
    banda = sosfiltfilt(butter(3, [740, 920], 'band', fs=sr, output='sos'), x)
    paso = int(.05 * sr)
    n = len(x) // paso
    w = ancho[:n * paso].reshape(n, paso).std(1) + 1e-9
    b = banda[:n * paso].reshape(n, paso).std(1)
    es = (b > .85 * w) & (w > 10**(-65 / 20))
    res, k = [], 0
    while k < n:
        if not es[k]:
            k += 1
            continue
        j = k
        while j < n and es[j:j + 3].any():
            j += 1
        while not es[j - 1]:
            j -= 1
        if (j - k) * .05 >= .9:
            if res and k * .05 - res[-1][1] < .6:
                res[-1][1] = j * .05
            else:
                res.append([k * .05, j * .05])
        k = j + 3
    return res


def xor(b):
    return reduce(lambda p, q: p ^ q, b, 0)


def cabecera(b):
    # una cabecera desplazada un bit conserva el XOR: se exige nombre legible
    return len(b) == 19 and b[1] <= 3 and sum(32 <= q < 127 for q in b[2:12]) >= 8


def variantes(seg, sr, t0, c, vel):
    """Lecturas (bytes, bits anomalos) del bloque con cada combinacion de filtros."""
    for hp in (60, 150, 300, 500):
        for lp in (0, 4500, 3200):
            y = sosfiltfilt(butter(2, hp, 'high', fs=sr, output='sos'), seg)
            if lp:
                y = sosfiltfilt(butter(2, lp, fs=sr, output='sos'), y)
            for derivada in (False, True):
                v = y
                if derivada:
                    v = np.gradient(y)
                    v = v / (np.sqrt(uniform_filter1d(v**2, int(.03 * sr))) + 1e-5)
                z = np.flatnonzero(np.signbit(v[1:]) != np.signbit(v[:-1]))
                t = z + v[z] / (v[z] - v[z + 1])
                dd, tl = (np.diff(t) / sr * 1e6 / vel).tolist(), (t / sr + t0).tolist()
                for minimo in (0, 115):
                    e, ts, j = [], [], 0
                    while j < len(dd):
                        if dd[j] < minimo and e and j + 1 < len(dd):
                            e[-1] += dd[j] + dd[j + 1]
                            j += 2
                        else:
                            e.append(dd[j])
                            ts.append(tl[j])
                            j += 1
                    e, ts = np.array(e), np.array(ts)
                    sinc = np.flatnonzero((e[:-1] < 330) & (e[1:] < 330)
                                          & (ts[:-1] > c - .15) & (ts[:-1] < c + .1))
                    for s in sinc[:3]:
                        p = e[s + 2:]
                        f = np.flatnonzero(p > 1300)
                        p = p[:f[0] // 2 * 2 + 2] if len(f) else p
                        suma = p[:len(p) // 2 * 2].reshape(-1, 2).sum(1)
                        raros = int(((abs(suma - 487) > 130) & (abs(suma - 977) > 190)).sum())
                        by = np.packbits(suma[:len(suma) // 8 * 8] > 735).tobytes()
                        # el corte final puede anadir hasta dos bytes de ruido
                        for n in range(len(by), max(len(by) - 3, 18), -1):
                            # flag 00 solo en cabeceras; un bloque casi todo a cero no prueba nada
                            if (cabecera(by[:n]) if by[0] == 0 else by[0] == 255 and any(by[1:n])) and xor(by[:n]) == 0:
                                yield by[:n], raros
                                break


def onda(bloques, sr=44100):
    out = [np.zeros(sr)]
    for b in bloques:
        u = [619.4] * (8063 if b[0] < 128 else 3223) + [190.6, 210.0]
        for q in np.unpackbits(np.frombuffer(b, np.uint8)):
            u += [488.6 if q else 244.3] * 2
        u += [500]
        e = np.r_[0, np.cumsum(u)] * sr / 1e6
        k = np.searchsorted(e, np.arange(int(e[-1])) + .5, 'right') - 1
        out += [np.where(k % 2 == 0, .5, -.5), np.zeros(sr)]
    return (np.concatenate(out + [np.zeros(sr)]) * 127 + 128).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('wav')
    ap.add_argument('--desde', type=float, default=0.)
    ap.add_argument('--hasta', type=float)
    ap.add_argument('--limpio', metavar='SALIDA.wav')
    a = ap.parse_args()
    D.prepara(a.wav, a.desde, a.hasta)
    sr, x, buenos = D.sr, D.x, []
    pil = pilotos(x, sr)
    for i, (ini, c) in enumerate(pil):
        fin = pil[i + 1][0] if i + 1 < len(pil) else len(x) / sr
        t0 = c - .4
        seg = x[int(t0 * sr):int(min(fin, c + 290) * sr)]
        ok = Counter()
        if len(seg) >= sr / 2:
            ok.update(b for b, r in variantes(seg, sr, t0, c, D.speed(ini, c)) if r <= 3)
        t = ini + a.desde
        pre = '%02d:%04.1f' % (t // 60, t % 60)
        if len(ok) == 1 and max(ok.values()) >= 3:
            b = next(iter(ok))
            txt = ''
            if len(b) == 19 and b[0] == 0:
                txt = ' %s "%s", %d bytes, parametro %d' % (TIPOS.get(b[1], b[1]), b[2:12].decode('latin-1').rstrip(), b[12] + 256 * b[13], b[14] + 256 * b[15])
            print(pre, 'OK', 'flag %02x, %d bytes, %d variantes' % (b[0], len(b), ok[b]) + txt, flush=True)
            buenos.append(b)
        else:
            print(pre, 'SIN VERIFICAR', '%d lecturas distintas, %d votos' % (len(ok), sum(ok.values())), flush=True)
    if a.limpio and buenos:
        wavfile.write(a.limpio, 44100, onda(buenos))
        print(len(buenos), 'bloques ->', a.limpio)


if __name__ == '__main__':
    main()
