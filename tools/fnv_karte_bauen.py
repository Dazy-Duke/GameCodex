"""Setzt die mit tools/fnv_kacheln.ps1 geladenen wand.com-Kacheln (Dateien <z>_<zeile>_<spalte>.webp) zum Kartenbild
content/falloutnv/karten/mojave.jpg zusammen. Die Marker-Positionen (Web-Mercator, ganze Welt = ganzes Bild) bleiben gültig.
Aufruf: python3 tools/fnv_karte_bauen.py /pfad/zu/FNV-Kacheln.zip
Copyright (c) 2026 by: Sascha Pick
"""
import io, pathlib, re, sys, zipfile
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
ZIEL = pathlib.Path(__file__).resolve().parent.parent / 'content' / 'falloutnv' / 'karten' / 'mojave.jpg'
z = zipfile.ZipFile(sys.argv[1])
kacheln = {}
for name in z.namelist():
    m = re.search(r'(\d+)_(\d+)_(\d+)\.webp$', name)
    if m:
        kacheln[tuple(map(int, m.groups()))] = name
zoom = max(k[0] for k in kacheln)
n, s = 2 ** zoom, 256
bild = Image.new('RGB', (n * s, n * s), '#949391')
for (zz, r, c), name in kacheln.items():
    if zz == zoom:
        bild.paste(Image.open(io.BytesIO(z.read(name))).convert('RGB'), (c * s, r * s))
bild.save(ZIEL, quality=86, optimize=True)
print(f'Zoom {zoom}: {len(kacheln)} Kacheln → {ZIEL} ({bild.size[0]} px, {ZIEL.stat().st_size / 1e6:.1f} MB)')
