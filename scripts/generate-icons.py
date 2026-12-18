#!/usr/bin/env python3
"""Gera os ícones PWA (PNG) por código, só com a biblioteca padrão.

Desenho: fundo azul-ardósia arredondado com pata clara (almofada + 4 dedos),
sem imagens de terceiros. Corre no build da Vercel (ver vercel.json) e pode
correr localmente: python3 scripts/generate-icons.py
Os PNG gerados não são commitados (ver .gitignore).
"""
import pathlib
import struct
import zlib

FUNDO = (30, 41, 59, 255)
PATA = (248, 250, 252, 255)
TRANSPARENTE = (0, 0, 0, 0)
# (cx, cy, rx, ry) em coordenadas normalizadas 0..1
ELIPSES = [
    (0.50, 0.64, 0.20, 0.16),  # almofada
    (0.24, 0.42, 0.085, 0.12),  # dedos
    (0.42, 0.30, 0.09, 0.13),
    (0.60, 0.30, 0.09, 0.13),
    (0.77, 0.43, 0.085, 0.12),
]


def pixel(x, y, size, maskable):
    u, v = x / size, y / size
    if not maskable:
        r = 0.22
        cx = min(max(u, r), 1 - r)
        cy = min(max(v, r), 1 - r)
        if (u - cx) ** 2 + (v - cy) ** 2 > r**2:
            return TRANSPARENTE
    escala = 0.78 if maskable else 1.0
    pu = 0.5 + (u - 0.5) / escala
    pv = 0.5 + (v - 0.5) / escala
    for cx, cy, rx, ry in ELIPSES:
        if ((pu - cx) / rx) ** 2 + ((pv - cy) / ry) ** 2 <= 1:
            return PATA
    return FUNDO


def write_png(path, size, maskable=False):
    ss = 2
    raw = bytearray()
    for y in range(size):
        raw.append(0)
        for x in range(size):
            acc = [0, 0, 0, 0]
            for dy in range(ss):
                for dx in range(ss):
                    c = pixel(x + (dx + 0.5) / ss, y + (dy + 0.5) / ss, size, maskable)
                    for i in range(4):
                        acc[i] += c[i]
            raw.extend(v // (ss * ss) for v in acc)

    def chunk(tag, data):
        return (
            struct.pack(">I", len(data))
            + tag
            + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
        + chunk(b"IEND", b"")
    )
    pathlib.Path(path).write_bytes(png)


def main():
    destino = pathlib.Path(__file__).resolve().parent.parent / "public" / "icons"
    destino.mkdir(parents=True, exist_ok=True)
    write_png(destino / "icon-192.png", 192)
    write_png(destino / "icon-512.png", 512)
    write_png(destino / "icon-maskable-512.png", 512, maskable=True)
    write_png(destino / "apple-touch-icon.png", 180)
    print(f"ícones gerados em {destino}")


if __name__ == "__main__":
    main()
