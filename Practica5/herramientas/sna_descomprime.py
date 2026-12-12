"""Convierte un snapshot SNA v3 con la memoria en bloques MEMx comprimidos
en un SNA v3 con la memoria sin comprimir tras la cabecera (lo que leen
los emuladores que no entienden los bloques). No modifica el original.

Uso: python3 sna_descomprime.py entrada.sna salida.sna
"""
import sys

def rle(c):
    out = bytearray(); i = 0
    while i < len(c):
        if c[i] == 0xE5:
            n = c[i + 1]
            if n == 0:
                out.append(0xE5); i += 2
            else:
                out += bytes([c[i + 2]]) * n; i += 3
        else:
            out.append(c[i]); i += 1
    return bytes(out)

d = open(sys.argv[1], 'rb').read()
assert d[:8] == b'MV - SNA', 'no es un snapshot SNA'
cab = bytearray(d[:0x100])
pos = 0x100; mem = {}
while pos + 8 <= len(d):
    nombre = d[pos:pos + 4]; tam = int.from_bytes(d[pos + 4:pos + 8], 'little')
    datos = d[pos + 8:pos + 8 + tam]
    if nombre.startswith(b'MEM'):
        bloque = datos if tam == 0x10000 else rle(datos)
        assert len(bloque) == 0x10000, f'{nombre} mide {len(bloque)} bytes'
        mem[int(nombre[3:4])] = bloque
    print(nombre.decode('ascii', 'replace'), tam)
    pos += 8 + tam
ram = b''.join(mem[i] for i in sorted(mem))
cab[0x6B:0x6D] = (len(ram) // 1024).to_bytes(2, 'little')
open(sys.argv[2], 'wb').write(bytes(cab) + ram)
print('RAM', len(ram), 'bytes; cabecera 6Bh =', len(ram) // 1024, 'KB')
