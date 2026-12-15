#!/usr/bin/env python3
"""Generate Treazure PWA icons (blue rounded square, yellow Z) with stdlib only.
Run by GitHub Actions before Pages deploy, so no binary files in the repo."""
import os, struct, zlib

BLUE = (11, 61, 145)
YELLOW = (245, 179, 1)

def in_rounded(x, y, s, r):
    if x < r and y < r: return (x - r) ** 2 + (y - r) ** 2 <= r * r
    if x >= s - r and y < r: return (x - (s - r - 1)) ** 2 + (y - r) ** 2 <= r * r
    if x < r and y >= s - r: return (x - r) ** 2 + (y - (s - r - 1)) ** 2 <= r * r
    if x >= s - r and y >= s - r: return (x - (s - r - 1)) ** 2 + (y - (s - r - 1)) ** 2 <= r * r
    return True

def in_z(x, y, s, pad):
    x0, y0, x1, y1 = pad, pad, s - pad, s - pad
    if not (x0 <= x < x1 and y0 <= y < y1):
        return False
    t = (y1 - y0) * 0.22
    if y < y0 + t or y >= y1 - t:
        return True
    # diagonal band from top-right to bottom-left
    frac = (y - y0) / (y1 - y0)
    cx = x1 - frac * (x1 - x0)
    return abs(x - cx) < t * 0.75

def write_png(path, s, maskable=False):
    r = 0 if maskable else int(s * 0.22)
    pad = s * (0.22 if maskable else 0.18)
    raw = bytearray()
    for y in range(s):
        raw.append(0)
        for x in range(s):
            if not maskable and not in_rounded(x, y, s, r):
                raw += b'\x00\x00\x00\x00'
            elif in_z(x, y, s, pad):
                raw += bytes((*YELLOW, 255))
            else:
                raw += bytes((*BLUE, 255))
    def chunk(tag, data):
        c = struct.pack('>I', len(data)) + tag + data
        return c + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', s, s, 8, 6, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(bytes(raw), 9))
           + chunk(b'IEND', b''))
    with open(path, 'wb') as f:
        f.write(png)

if __name__ == '__main__':
    os.makedirs('icons', exist_ok=True)
    write_png('icons/icon-192.png', 192)
    write_png('icons/icon-512.png', 512)
    write_png('icons/icon-maskable-512.png', 512, maskable=True)
    print('icons generated')
