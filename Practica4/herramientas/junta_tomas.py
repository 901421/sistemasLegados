#!/usr/bin/env python3
"""Junta las lecturas de un mismo bloque en dos o tres tomas (Practica 4).

Uso: junta_tomas.py LECTURAS1.pkl[:clave] LECTURAS2.pkl[:clave] [LECTURAS3.pkl[:clave]]
                    [--ec NL K] [--todas] [--entra-tarde 1] [--salida JUNTA.pkl]

Cada fichero es la salida de lee_bloque.py (clave por defecto: «lecturas»). Se
usa en cada toma la lectura del ecualizador --ec (por defecto, 1 3); con --todas
se prueban los ocho, el mismo en todas las tomas.

Las tomas se recorren bit a bit a la vez. Donde no coinciden, se busca la
siguiente ventana de 64 bits comun a todas (resincronizacion, hasta 80 bits de
desfase, o 400 si no la hay) y se comparan los tramos de cada toma:
  - dos tomas (metodo de los reintentos 7 y 10): se prefiere la resincronizacion
    en la que los dos tramos duran lo mismo; se toma el tramo de la toma con mas
    calidad (minimo de q) y se marca si las dos son debiles (< 0,45);
  - tres tomas (reintento 11): si dos tramos son identicos, MAYORIA (se toma ese); si los tres
    son distintos, SIN MAYORIA (se toma el de mas calidad y se marca);
  - si una toma tiene un hueco largo, se sigue con las otras dos y se reengancha
    despues buscando los ultimos 64 bits elegidos.
El XOR del resultado solo confirma; no elige ninguna zona.

--entra-tarde T: la toma numero T empieza a mitad del bloque; se alinea con la
primera toma buscando 64 bits comunes (alineacion unica) y entra en ese punto.
"""
import argparse, os, pickle, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import decodifica_cinta as D

W, MAXD, DEBIL = 64, 80, .45
TIPOS = ('entra', 'mayoria', 'sin mayoria', 'solo dos', 'pierde', 'reengancha',
         'hueco largo', 'final mayoria', 'final sin mayoria')


def carga(arg):
    f, _, clave = arg.partition(':')
    with open(f, 'rb') as g:
        d = pickle.load(g)
    return d[clave or 'lecturas'], d['largo']


def elige(lista, nl, k):
    return next((r for r in lista if r['nl'] == nl and r['k'] == k), None)


def s01(b):
    return (np.asarray(b, np.uint8) + 48).astype(np.uint8).tobytes()


def resync(S, P, act, maxd=MAXD):
    """Menor desplazamiento de cada toma activa tras el que sus W bits siguientes coinciden."""
    a, otros = act[0], act[1:]
    best = None
    for da in range(maxd + 1):
        if best and da > sum(best.values()):
            break
        w = S[a][P[a] + da:P[a] + da + W]
        if len(w) < W:
            break
        d = {a: da}
        for o in otros:
            k = S[o].find(w, P[o], P[o] + maxd + W)
            if k < 0:
                break
            d[o] = k - P[o]
        else:
            if best is None or sum(d.values()) < sum(best.values()):
                best = d
    return best


def alinea(b_ref, b, prueba=(3000, 6000, 9000, 12000), n=64):
    """(j0, i0): el bit i0 de la toma b es el bit j0 de la toma de referencia. Exige un unico desfase."""
    s = s01(b_ref[:40000])
    res = set()
    for p in prueba:
        pat = s01(b[p:p + n])
        k = s.find(pat)
        if k < 0 or s.find(pat, k + 1) >= 0:
            continue
        res.add(k - p)
    if len(res) != 1:
        return None
    d = res.pop()
    i0 = max(0, -d) + 3000
    return i0 + d, i0


def resync_dos(b1, i, b2, j, w=W):
    best = None
    for s in range(0, 2 * MAXD + 1):           # s = d1 + d2, de menor a mayor
        for d1 in range(0, s + 1):
            d2 = s - d1
            if d1 > MAXD or d2 > MAXD:
                continue
            a, b = b1[i + d1:i + d1 + w], b2[j + d2:j + d2 + w]
            if len(a) == w == len(b) and (a == b).all():
                u1, u2 = int(b1[i:i + d1].sum()) + d1, int(b2[j:j + d2].sum()) + d2
                if best is None:
                    best = (d1, d2)
                if u1 == u2:                    # misma duracion: preferida
                    return d1, d2, True
        if best and s > sum(best) + 4:
            break
    return (*best, False) if best else None


def junta_dos(r1, r2, largo, cola=0, wc=16):
    """Dos tomas. cola: ultimos bytes en los que la ventana de resincronizacion baja a wc bits."""
    b1, q1, b2, q2 = r1['b'], r1['q'], r2['b'], r2['q']
    N, out, zonas, i, j = largo * 8, [], [], 0, 0
    while len(out) < N and i < len(b1) and j < len(b2):
        if b1[i] == b2[j]:
            out.append(b1[i]); i += 1; j += 1
            continue
        w = wc if len(out) >= N - cola * 8 else W
        if N - len(out) < w:                    # final: no queda ventana para resincronizar
            c1, c2 = float(q1[i:i + N - len(out)].min()), float(q2[j:j + N - len(out)].min())
            src = b1[i:] if c1 >= c2 else b2[j:]
            print('  final desde el bit %d: toma %d (calidad %.2f / %.2f)' % (len(out), 1 if c1 >= c2 else 2, c1, c2))
            out.extend(src[:N - len(out)].tolist())
            break
        rs = resync_dos(b1, i, b2, j, w)
        if rs is None:
            print('  sin resincronizar en el bit %d (byte %.1f)' % (len(out), len(out) / 8))
            break
        d1, d2, mismo = rs
        c1 = float(q1[max(0, i - 2):i + d1 + 2].min())
        c2 = float(q2[max(0, j - 2):j + d2 + 2].min())
        toma = 1 if c1 >= c2 else 2
        seg = b1[i:i + d1] if toma == 1 else b2[j:j + d2]
        zonas.append(dict(byte=len(out) / 8, bit=len(out), i=i, j=j, d1=d1, d2=d2,
                          s1=''.join(map(str, b1[i:i + d1])), s2=''.join(map(str, b2[j:j + d2])),
                          c1=c1, c2=c2, toma=toma, mismo=mismo, ambas_debiles=max(c1, c2) < DEBIL))
        out.extend(seg.tolist()); i += d1; j += d2
    bits = np.array(out[:N], np.uint8)
    return np.packbits(bits).tobytes(), zonas, len(out)


def junta(R, largo, tarde=None):
    """Tres tomas (o dos con una que entra tarde). R: dict toma -> lectura (b, q).
    tarde: dict toma -> (toma de referencia, j0, i0)."""
    N = largo * 8
    T = list(R)
    S = {t: s01(R[t]['b']) for t in T}
    Q = {t: np.asarray(R[t]['q']) for t in T}
    P = {t: 0 for t in T}
    pend, fuera, ult = dict(tarde or {}), {}, 0
    out, zonas = [], []
    while len(out) < N:
        for t in list(pend):
            ref, j0, i0 = pend[t]
            if P[ref] >= j0:
                P[t] = i0 + (P[ref] - j0); del pend[t]
                zonas.append(dict(byte=len(out) / 8, tipo='entra', toma=t, seg={}, cal={}, gana=None, votos=[]))
        if fuera and len(out) >= W and len(out) - ult >= 256:
            ult = len(out)
            w = bytes(v + 48 for v in out[-W:])
            for t in list(fuera):
                lo, hi = max(0, P[t] - 4000), P[t] + 12000
                k = S[t].find(w, lo, hi)
                if k >= 0 and S[t].find(w, k + 1, hi) < 0:
                    P[t] = k + W; del fuera[t]
                    zonas.append(dict(byte=len(out) / 8, tipo='reengancha', toma=t, seg={}, cal={}, gana=None, votos=[]))
        act = [t for t in T if t not in pend and t not in fuera and P[t] < len(S[t])]
        if len(act) < 2:
            print('  quedan menos de dos tomas en el bit %d (byte %.1f)' % (len(out), len(out) / 8))
            break
        if len({S[t][P[t]] for t in act}) == 1:
            out.append(S[act[0]][P[act[0]]] - 48)
            for t in act:
                P[t] += 1
            continue
        d = resync(S, P, act)
        if d is None:
            d = resync(S, P, act, 400)
            if d:
                zonas.append(dict(byte=len(out) / 8, tipo='hueco largo', seg={}, cal={}, gana=None, votos=[]))
        if d is None and N - len(out) <= W + 400:
            # final del bloque: no queda ventana; tramos finales de la misma longitud
            resto = N - len(out)
            col = {t: S[t][P[t]:P[t] + resto] for t in act if len(S[t]) - P[t] >= resto}
            cnt = {}
            for t, v in col.items():
                cnt.setdefault(v, []).append(t)
            v, ts = max(cnt.items(), key=lambda kv: len(kv[1]))
            tipo = 'final ' + ('mayoria' if len(ts) >= 2 else 'sin mayoria')
            zonas.append(dict(byte=len(out) / 8, tipo=tipo, seg={t: c.decode() for t, c in col.items()}, cal={}, gana=ts[0], votos=ts))
            out.extend(b - 48 for b in v)
            break
        if d is None and len(act) == 3:
            pares = [(x, y) for i, x in enumerate(act) for y in act[i + 1:]]
            rs = [(resync(S, P, list(pr)), pr) for pr in pares]
            rs = [(dd, pr) for dd, pr in rs if dd]
            if rs:
                d, pr = min(rs, key=lambda r: sum(r[0].values()))
                perdida = next(t for t in act if t not in pr)
                fuera[perdida] = len(out)
                zonas.append(dict(byte=len(out) / 8, tipo='pierde', toma=perdida, seg={}, cal={}, gana=None, votos=[]))
                act = list(pr)
        if d is None:
            print('  sin resincronizar en el bit %d (byte %.1f), tomas %s' % (len(out), len(out) / 8, act))
            break
        seg = {t: S[t][P[t]:P[t] + d[t]] for t in act}
        cal = {t: float(Q[t][max(0, P[t] - 2):P[t] + d[t] + 2].min()) for t in act}
        cnt = {}
        for t in act:
            cnt.setdefault(seg[t], []).append(t)
        mejor = max(cnt.values(), key=len)
        if len(act) >= 3 and len(mejor) >= 2:
            tipo, gana = 'mayoria', mejor[0]
        else:
            gana = max(act, key=lambda t: cal[t])
            tipo = 'sin mayoria' if len(act) >= 3 else 'solo dos'
        zonas.append(dict(byte=len(out) / 8, tipo=tipo, seg={t: seg[t].decode() for t in act}, cal=cal, gana=gana,
                          votos=sorted(cnt[seg[gana]]), debil=max(cal.values()) < DEBIL))
        out.extend(b - 48 for b in seg[gana])
        for t in act:
            P[t] += d[t]
    bits = np.array(out[:N], np.uint8)
    return np.packbits(bits).tobytes(), zonas, len(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('tomas', nargs='+')
    ap.add_argument('--ec', type=int, nargs=2, default=(1, 3), metavar=('NL', 'K'))
    ap.add_argument('--todas', action='store_true')
    ap.add_argument('--entra-tarde', type=int, metavar='T')
    ap.add_argument('--salida')
    a = ap.parse_args()
    if not 2 <= len(a.tomas) <= 3:
        raise SystemExit('hacen falta dos o tres tomas')
    datos = [carga(t) for t in a.tomas]
    largo = datos[0][1]
    if any(l != largo for _, l in datos):
        raise SystemExit('las tomas no tienen la misma longitud de bloque')
    ecs = [(nl, k) for nl in (0, 1) for k in range(4)] if a.todas else [tuple(a.ec)]
    for ec in ecs:
        R = {i + 1: elige(L, *ec) for i, (L, _) in enumerate(datos)}
        if any(r is None for r in R.values()):
            print('ec%d.%d: falta la lectura en alguna toma' % ec)
            continue
        if len(R) == 2 and not a.entra_tarde:
            d, z, n = junta_dos(R[1], R[2], largo)
            print('ec%d.%d: %d zonas distintas (%d de la toma 1, %d de la toma 2, %d con distinta duracion, %d con las dos debiles); %d bits; XOR %s'
                  % (*ec, len(z), sum(q['toma'] == 1 for q in z), sum(q['toma'] == 2 for q in z), sum(not q['mismo'] for q in z),
                     sum(q['ambas_debiles'] for q in z), n, D.xor(d) if n >= largo * 8 else 'corto'), flush=True)
            if len(ecs) == 1:
                for q in z:
                    print('  byte %8.1f  t1 %-20s (%.2f)  t2 %-20s (%.2f)  -> toma %d%s%s' % (
                        q['byte'], q['s1'][:20], q['c1'], q['s2'][:20], q['c2'], q['toma'],
                        '' if q['mismo'] else '  DURACION DISTINTA', '  LAS DOS DEBILES' if q['ambas_debiles'] else ''))
                if a.salida:
                    with open(a.salida, 'wb') as f:
                        pickle.dump(dict(datos=d, zonas=z, bits=n, ec=ec, tomas=a.tomas), f)
            continue
        tarde = None
        if a.entra_tarde:
            al = alinea(R[1]['b'], R[a.entra_tarde]['b'])
            if al is None:
                print('ec%d.%d: la toma %d no se alinea de forma unica' % (*ec, a.entra_tarde))
                continue
            tarde = {a.entra_tarde: (1, *al)}
        d, z, n = junta(R, largo, tarde)
        cuenta = {t: sum(q['tipo'] == t for q in z) for t in TIPOS}
        print('ec%d.%d: %d zonas %s; %d bits; XOR %s' % (*ec, len(z), {k: v for k, v in cuenta.items() if v}, n,
                                                       D.xor(d) if n >= largo * 8 else 'corto'), flush=True)
        if len(ecs) == 1:
            for q in z:
                print('  byte %8.1f  %-17s %s' % (q['byte'], q['tipo'], '  '.join(
                    't%d %s (%.2f)' % (t, s[:24], q['cal'].get(t, 0)) for t, s in q['seg'].items())))
            if a.salida:
                with open(a.salida, 'wb') as f:
                    pickle.dump(dict(datos=d, zonas=z, bits=n, ec=ec, tomas=a.tomas), f)


if __name__ == '__main__':
    main()
