#!/usr/bin/env python3
"""Analisis de grabaciones de cinta de ZX Spectrum (Practica 4).

Uso:
  analiza_wav.py GRABACION.wav                    informe por canal y por bloque
  analiza_wav.py GRABACION.wav --mono8 SALIDA.wav  ademas, copia mono 8 bit 44,1 kHz
                                                  del mejor canal (o --canal N)
  opciones de la copia: --normaliza  --cola  --invierte
  analiza_wav.py GRABACION.wav --md               informe en tabla markdown

Para cada canal mide nivel de pico, saturacion y desplazamiento de continua;
localiza los tonos guia, mide sus frecuencias frente a las de la senal del
Spectrum (piloto 807,3 Hz, sincronismo 2500 Hz, bit 0 2055 Hz, bit 1 1024 Hz),
decodifica cada bloque y comprueba su checksum XOR para saber que bloque
falla y en que segundo de la grabacion.

No sustituye al conversor (audio2tape): sirve para diagnosticar.
"""

import argparse
import sys

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt

# Duraciones nominales de cada semiciclo (microsegundos), Figura 2 del guion
PILOTO_US = 619.4
SYNC1_US = 190.6
SYNC2_US = 210.0
BIT0_US = 243.3
BIT1_US = 488.6

TIPOS_CABECERA = {0: "Program", 1: "Number array", 2: "Character array", 3: "Bytes"}


# ----------------------------------------------------------------------------
# Lectura y medidas de nivel
# ----------------------------------------------------------------------------

def leer_wav(ruta):
    sr, datos = wavfile.read(ruta)
    if datos.ndim == 1:
        datos = datos[:, None]
    tipo = datos.dtype
    if tipo == np.uint8:
        x = (datos.astype(np.float64) - 128.0) / 128.0
        bits = 8
    elif tipo == np.int16:
        x = datos.astype(np.float64) / 32768.0
        bits = 16
    elif tipo == np.int32:
        x = datos.astype(np.float64) / 2147483648.0
        bits = 32
    elif tipo in (np.float32, np.float64):
        x = datos.astype(np.float64)
        bits = 32 if tipo == np.float32 else 64
    else:
        sys.exit(f"Formato de muestra no soportado: {tipo}")
    return sr, x, bits, str(tipo)


def db(v):
    return 20 * np.log10(max(v, 1e-12))


def niveles(x):
    pico = float(np.max(np.abs(x)))
    saturadas = int(np.sum(np.abs(x) >= 0.999))
    return {
        "pico_db": db(pico),
        "saturadas": saturadas,
        "dc": float(np.mean(x)),
        "rms_db": db(float(np.sqrt(np.mean(x ** 2)))),
    }


# ----------------------------------------------------------------------------
# Semiciclos (cruces con disparador Schmitt)
# ----------------------------------------------------------------------------

def semiciclos(x, sr, histeresis=0.08, invierte=False):
    """Devuelve (instantes de cada flanco en s, duracion de cada semiciclo en us)."""
    sos = butter(2, 100, btype="highpass", fs=sr, output="sos")
    y = sosfiltfilt(sos, x)
    if invierte:
        y = -y
    ref = np.percentile(np.abs(y), 99.5)
    h = histeresis * ref
    estado = np.full(len(y), np.nan)
    estado[y > h] = 1.0
    estado[y < -h] = 0.0
    idx = np.where(~np.isnan(estado), np.arange(len(y)), 0)
    np.maximum.accumulate(idx, out=idx)
    estado = estado[idx]
    estado[np.isnan(estado)] = 0.0
    flancos = np.nonzero(np.diff(estado))[0] + 1
    if len(flancos) < 2:
        return np.array([]), np.array([])
    # Instante fino: interpolacion lineal del paso por cero antes del flanco
    t = flancos.astype(np.float64)
    # busqueda vectorizada del ultimo cambio de signo en las 12 muestras previas
    s = np.sign(y)
    fino = t.copy()
    for k in range(1, 13):
        j = flancos - k
        ok = (j >= 0) & (s[np.clip(j, 0, None)] != s[np.clip(j + 1, 0, None)]) & (fino == t)
        a = y[np.clip(j, 0, None)]
        b = y[np.clip(j + 1, 0, None)]
        frac = np.where(b != a, -a / np.where(b != a, b - a, 1), 0.5)
        fino = np.where(ok, j + frac, fino)
    tiempos = fino / sr
    dur_us = np.diff(tiempos) * 1e6
    return tiempos[:-1], dur_us


# ----------------------------------------------------------------------------
# Bloques: tono guia + sincronismo + datos
# ----------------------------------------------------------------------------

def buscar_pilotos(d, min_semiciclos=600):
    """Tramos largos de semiciclos casi iguales entre 300 y 1200 us."""
    n = len(d)
    candidatos = (d > 300) & (d < 1200)
    pilotos = []
    i = 0
    while i < n:
        if not candidatos[i]:
            i += 1
            continue
        j = i
        ref = d[i]
        suma, cuenta = 0.0, 0
        while j < n and candidatos[j] and abs(d[j] - ref) < 0.25 * ref:
            suma += d[j]
            cuenta += 1
            ref = 0.9 * ref + 0.1 * d[j]
            j += 1
        if cuenta >= min_semiciclos:
            pilotos.append((i, j))
        i = j + 1 if j == i else j
    return pilotos


def decodificar(d, inicio, fin_max, medio_piloto):
    """Decodifica desde el final del piloto. Devuelve dict del bloque."""
    i = inicio
    # sincronismo: primer semiciclo claramente mas corto que el piloto
    while i < fin_max and d[i] > 0.6 * medio_piloto:
        i += 1
    if i + 2 >= fin_max:
        return None
    sync = (d[i], d[i + 1])
    i += 2
    # recoge pares de semiciclos hasta un hueco
    tope = 2.6 * medio_piloto
    j = i
    while j < fin_max and d[j] < tope:
        j += 1
    pares = d[i:j - ((j - i) % 2)].reshape(-1, 2)
    if len(pares) < 16:
        return None
    sumas = pares.sum(axis=1)
    # dos grupos (bit 0 / bit 1) por k-medias de 1 dimension
    c0, c1 = np.percentile(sumas, 10), np.percentile(sumas, 90)
    for _ in range(20):
        umbral = (c0 + c1) / 2
        g0, g1 = sumas[sumas < umbral], sumas[sumas >= umbral]
        if len(g0) == 0 or len(g1) == 0:
            break
        c0, c1 = g0.mean(), g1.mean()
    umbral = (c0 + c1) / 2
    bits = (sumas >= umbral).astype(np.uint8)
    # bits dudosos: lejos de los dos grupos o semiciclos muy asimetricos
    dist = np.minimum(np.abs(sumas - c0) / c0, np.abs(sumas - c1) / c1)
    asim = np.abs(pares[:, 0] - pares[:, 1]) / np.maximum(sumas, 1)
    dudosos = np.nonzero((dist > 0.25) | (asim > 0.35))[0]
    nbytes = len(bits) // 8
    datos = np.packbits(bits[: nbytes * 8]).tobytes()
    return {
        "sync_us": sync,
        "bit0_us": c0 / 2,
        "bit1_us": c1 / 2,
        "datos": datos,
        "bits_sobrantes": len(bits) - nbytes * 8,
        "dudosos": dudosos,
        "idx_datos": i,
        "idx_fin": j,
    }


def describir_cabecera(datos):
    if len(datos) != 19 or datos[0] != 0x00:
        return ""
    tipo = TIPOS_CABECERA.get(datos[1], f"tipo {datos[1]}")
    nombre = datos[2:12].decode("latin-1").rstrip()
    longitud = datos[12] | (datos[13] << 8)
    p1 = datos[14] | (datos[15] << 8)
    extra = f", inicio {p1}" if datos[1] == 3 else (f", autorun {p1}" if datos[1] == 0 and p1 < 32768 else "")
    return f'{tipo}: "{nombre}", {longitud} bytes{extra}'


def analizar_canal(x, sr, histeresis, invierte):
    t, d = semiciclos(x, sr, histeresis, invierte)
    bloques = []
    if len(d) == 0:
        return bloques
    pilotos = buscar_pilotos(d)
    esperado = None
    for k, (a, b) in enumerate(pilotos):
        fin_max = pilotos[k + 1][0] if k + 1 < len(pilotos) else len(d)
        medio = float(np.median(d[a:b]))
        r = decodificar(d, b, fin_max, medio)
        bloque = {
            "t_inicio": float(t[a]),
            "piloto_s": float(t[b] - t[a]) if b < len(t) else float("nan"),
            "piloto_us": medio,
            "piloto_hz": 1e6 / (2 * medio),
            "velocidad": medio / PILOTO_US,
        }
        if r is None:
            bloque.update({"estado": "sin datos tras el tono guia"})
            bloques.append(bloque)
            continue
        datos = r["datos"]
        cs = 0
        for v in datos:
            cs ^= v
        ok = len(datos) >= 2 and cs == 0
        # media de bit 0 y bit 1 (la carga estandar da unos 1366 baudios)
        baudios = 1e6 / (r["bit0_us"] + r["bit1_us"])
        bloque.update({
            "estado": "OK" if ok else "CHECKSUM MAL",
            "flag": datos[0] if datos else None,
            "bytes": len(datos),
            "bits_sobrantes": r["bits_sobrantes"],
            "bit0_us": r["bit0_us"], "bit1_us": r["bit1_us"],
            "bit0_hz": 1e6 / (2 * r["bit0_us"]), "bit1_hz": 1e6 / (2 * r["bit1_us"]),
            "sync_us": r["sync_us"],
            "baudios": baudios,
            "turbo": baudios > 1.25 * 1e6 / (BIT0_US + BIT1_US),
            "cabecera": describir_cabecera(datos),
            "n_dudosos": len(r["dudosos"]),
            "t_dudosos": [float(t[r["idx_datos"] + 2 * q]) for q in r["dudosos"][:5]],
            "t_fin": float(t[min(r["idx_fin"], len(t) - 1)]),
        })
        # una cabecera anuncia la longitud del bloque de datos siguiente
        if esperado is not None and datos and datos[0] != 0x00:
            bloque["esperados"] = esperado
        esperado = (datos[12] | (datos[13] << 8)) + 2 if bloque["cabecera"] else None
        bloques.append(bloque)
    return bloques


# ----------------------------------------------------------------------------
# Copia mono 8 bit para el conversor
# ----------------------------------------------------------------------------

def escribir_mono8(ruta, x, sr, normaliza, cola, invierte):
    y = x - np.mean(x)
    if invierte:
        y = -y
    if normaliza:
        pico = np.max(np.abs(y))
        if pico > 0:
            y = y * (0.89 / pico)  # -1 dB
    if sr != 44100:
        from scipy.signal import resample_poly
        from math import gcd
        g = gcd(int(sr), 44100)
        y = resample_poly(y, 44100 // g, int(sr) // g)
        sr = 44100
    partes = [np.zeros(sr), y]
    if cola:
        # 0,5 s de silencio y 1 s de tono guia para que audio2tape cierre el ultimo bloque
        n = sr
        tt = np.arange(n) / sr
        partes += [np.zeros(sr // 2), 0.7 * np.sign(np.sin(2 * np.pi * (1e6 / (2 * PILOTO_US)) * tt))]
    z = np.concatenate(partes)
    u8 = np.clip(np.round(z * 127 + 128), 0, 255).astype(np.uint8)
    wavfile.write(ruta, sr, u8)


# ----------------------------------------------------------------------------
# Informe
# ----------------------------------------------------------------------------

def mmss(s):
    return f"{int(s // 60):02d}:{s % 60:05.2f}"


def informe_texto(ruta, sr, bits, tipo, x, por_canal, niv):
    dur = x.shape[0] / sr
    print(f"Fichero: {ruta}")
    print(f"Formato: {sr} Hz, {bits} bit ({tipo}), {x.shape[1]} canal(es), {mmss(dur)} ({dur:.1f} s)")
    for c, bloques in enumerate(por_canal):
        n = niv[c]
        aviso = "  << SATURA" if n["saturadas"] > 0 else ("  << nivel bajo" if n["pico_db"] < -12 else "")
        print(f"\n=== Canal {c} ===  pico {n['pico_db']:.1f} dBFS, RMS {n['rms_db']:.1f} dBFS, "
              f"saturadas {n['saturadas']}, continua {n['dc']:+.4f}{aviso}")
        if not bloques:
            print("  No se ha encontrado ningun tono guia.")
            continue
        for k, b in enumerate(bloques):
            print(f"  Bloque {k}: {mmss(b['t_inicio'])}  piloto {b['piloto_s']:.2f} s a {b['piloto_hz']:.1f} Hz "
                  f"(nominal 807,3; velocidad {100 * (1 / b['velocidad'] - 1):+.1f} %)")
            if "bytes" not in b:
                print(f"           {b['estado']}")
                continue
            print(f"           {b['estado']}  flag 0x{b['flag']:02x}, {b['bytes']} bytes"
                  f"{' + ' + str(b['bits_sobrantes']) + ' bits sueltos' if b['bits_sobrantes'] else ''}"
                  f"{' (la cabecera anuncia ' + str(b['esperados']) + ')' if 'esperados' in b and b['esperados'] != b['bytes'] else ''}"
                  f", fin {mmss(b['t_fin'])}")
            if b["cabecera"]:
                print(f"           cabecera -> {b['cabecera']}")
            print(f"           sincronismo {b['sync_us'][0]:.0f}/{b['sync_us'][1]:.0f} us (nominal 191/210); "
                  f"bit 0 {b['bit0_hz']:.0f} Hz, bit 1 {b['bit1_hz']:.0f} Hz (nominal 2055/1024); "
                  f"~{b['baudios']:.0f} baudios{'  TURBO' if b['turbo'] else ''}")
            if b["n_dudosos"]:
                print(f"           bits dudosos: {b['n_dudosos']}; primeros en "
                      + ", ".join(mmss(v) for v in b["t_dudosos"]))
    print()
    print(f"Mejor canal: {mejor_canal(por_canal)}")


def informe_md(ruta, por_canal):
    c = mejor_canal(por_canal)
    print(f"Analisis de `{ruta}` (canal {c}):\n")
    print("| Bloque | Inicio | Estado | Flag | Bytes | Cabecera | Piloto Hz | Baudios | Bits dudosos |")
    print("|---|---|---|---|---|---|---|---|---|")
    for k, b in enumerate(por_canal[c]):
        if "bytes" not in b:
            print(f"| {k} | {mmss(b['t_inicio'])} | {b['estado']} | | | | {b['piloto_hz']:.1f} | | |")
            continue
        print(f"| {k} | {mmss(b['t_inicio'])} | {b['estado']} | 0x{b['flag']:02x} | {b['bytes']} | "
              f"{b['cabecera']} | {b['piloto_hz']:.1f} | {b['baudios']:.0f}{' turbo' if b['turbo'] else ''} | "
              f"{b['n_dudosos']} |")


def mejor_canal(por_canal):
    def nota(bloques):
        ok = sum(1 for b in bloques if b.get("estado") == "OK")
        dud = sum(b.get("n_dudosos", 0) for b in bloques)
        return (ok, len(bloques), -dud)
    return max(range(len(por_canal)), key=lambda c: nota(por_canal[c]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("wav")
    ap.add_argument("--mono8", metavar="SALIDA.wav", help="escribe copia mono 8 bit 44,1 kHz")
    ap.add_argument("--canal", type=int, help="canal para la copia (por defecto, el mejor)")
    ap.add_argument("--normaliza", action="store_true", help="normaliza la copia a -1 dB")
    ap.add_argument("--cola", action="store_true", help="anade 1 s de tono guia al final de la copia")
    ap.add_argument("--invierte", action="store_true", help="invierte la polaridad")
    ap.add_argument("--histeresis", type=float, default=0.08,
                    help="umbral del disparador Schmitt, fraccion del nivel (0,08)")
    ap.add_argument("--md", action="store_true", help="informe en tabla markdown")
    a = ap.parse_args()

    sr, x, bits, tipo = leer_wav(a.wav)
    niv = [niveles(x[:, c]) for c in range(x.shape[1])]
    por_canal = [analizar_canal(x[:, c], sr, a.histeresis, a.invierte) for c in range(x.shape[1])]
    if a.md:
        informe_md(a.wav, por_canal)
    else:
        informe_texto(a.wav, sr, bits, tipo, x, por_canal, niv)
    if a.mono8:
        c = a.canal if a.canal is not None else mejor_canal(por_canal)
        escribir_mono8(a.mono8, x[:, c], sr, a.normaliza, a.cola, a.invierte)
        print(f"Copia mono 8 bit (canal {c}{', normalizada' if a.normaliza else ''}"
              f"{', con cola' if a.cola else ''}) -> {a.mono8}")


if __name__ == "__main__":
    main()
