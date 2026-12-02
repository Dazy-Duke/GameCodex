"""Baldur's Gate 3 – Kartenbilder und Kartenmarker.

Eingaben:
  $BG3KACHELN  entpacktes BG3-Kacheln.zip (Skript BG3-Kartenkacheln.ps1), Standard /tmp/kach
  $BG3SRC/gamestegy/nuxt_all.json  Kartendaten (Marker) aus den HAR-Mitschnitten von gamestegy.com/bg3/maps
Ausgaben:
  content/baldurs_gate_3/karten/<id>.jpg   zusammengesetzte Kartenbilder (der Server kachelt sie beim ersten Öffnen)
  content/baldurs_gate_3/karte.json        Marker (deutsch), Kategorien, Kodex-Fundpunkte je Karte, Kalibrierung
Kalibrierung: Spielkoordinaten (X/Y aus bg3-gear-finder) → gamestegy-Kartenkoordinaten über gemeinsame
Gegenstandsnamen (RANSAC, Maßstab + Verschiebung) – siehe tools/bg3_kalibrierung.json.
Copyright (c) 2026 by: Sascha Pick
"""
import json, os, re, sys, pathlib, html as H, random
import numpy as np
from PIL import Image

HIER = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
from bg3_gs_regeln import regel
from bg3_gs_segm import segmente

Image.MAX_IMAGE_PIXELS = None
SRC = pathlib.Path(os.environ.get('BG3SRC', '/home/claude/bg3src'))
KACH = pathlib.Path(os.environ.get('BG3KACHELN', '/tmp/kach'))
OUT = HIER.parent / 'content' / 'baldurs_gate_3'
(OUT / 'karten').mkdir(parents=True, exist_ok=True)
DE = json.load(open(HIER / 'bg3_gamestegy_de.json', encoding='utf-8'))
ORTE = json.load(open(HIER / 'bg3_orte.json', encoding='utf-8'))
NUXT = json.load(open(SRC / 'gamestegy/nuxt_all.json', encoding='utf-8'))
GEG = json.load(open(OUT / 'kodex/gegenstaende.json', encoding='utf-8'))['eintraege']

KARTEN = [  # id, gamestegy-Seite, Kachelordner, Name, Akt
    ('nautiloid', 'act-0-nautiloid', 'act-0-nautiloid', 'Nautiloid', 'Prolog'),
    ('wildnis', 'act-1-wilderness', 'act-1-wilderness-2', 'Wildnis, Unterreich & Grymschmiede', 'Akt 1'),
    ('rosenmorg', 'act-1-rosymorn', 'act-1-rosymorn-3', 'Gebirgspass & Kloster Rosenmorg', 'Akt 1'),
    ('schattenlande', 'act-2-shadowcursed-lands', 'act-2-shadowcursed-lands-3', 'Schattenverfluchte Lande', 'Akt 2'),
    ('rivington', 'act-3-rivington', 'act-3-rivington-v2', 'Rivington & Wyrmfurt', 'Akt 3'),
    ('stadt', 'act-3-city', 'act-3-city-v2', 'Baldurs Tor', 'Akt 3'),
]
KAT = {  # gamestegy-Kategorie → (deutsch, Farbe, Gruppe)
    'Boss': ('Boss', '#e0443a', 'Gegner'), 'Encounter': ('Kampf', '#f08a4b', 'Gegner'),
    'Area': ('Gebiet', '#d9b46a', 'Orte'), 'Ladder': ('Leiter', '#a58a5a', 'Orte'), 'Point of interest': ('Sehenswertes', '#e8d6ad', 'Orte'),
    'Secret': ('Geheimnis', '#ff6fb5', 'Orte'), 'Transition': ('Übergang', '#9fa8b5', 'Orte'), 'Waypoint': ('Wegpunkt', '#5fd0ff', 'Orte'),
    'Map names': ('Ortsname', '#ffffff', 'Orte'),
    'Animal': ('Tier', '#8bd17c', 'Figuren'), 'NPC': ('NSC', '#5fbf8f', 'Figuren'), 'Party member': ('Gefährte', '#3fe0a0', 'Figuren'), 'Trader': ('Händler', '#ffd24a', 'Figuren'),
    'Door/passage': ('Tür/Durchgang', '#8c7ab8', 'Sonstiges'), 'Lever': ('Hebel', '#a98ad8', 'Sonstiges'), 'Miscellaneous': ('Verschiedenes', '#b9a3e0', 'Sonstiges'),
    'Trap': ('Falle', '#c04a8a', 'Sonstiges'),
    'Book': ('Buch', '#c9a26a', 'Fundstücke'), 'Chest': ('Truhe', '#d98f3a', 'Fundstücke'), 'Container': ('Behälter', '#a8763a', 'Fundstücke'),
    'Crafting ingredient': ('Zutat', '#7fae5a', 'Fundstücke'), 'Illithid tadpole': ('Kaulquappe', '#c06ae8', 'Fundstücke'), 'Key': ('Schlüssel', '#f0d060', 'Fundstücke'),
    'Ornate chest': ('Verzierte Truhe', '#ffb03a', 'Fundstücke'), 'Other item': ('Gegenstand', '#c8b090', 'Fundstücke'), 'Quest item': ('Questgegenstand', '#f5e08a', 'Fundstücke'),
    'Scroll': ('Schriftrolle', '#e8e0c0', 'Fundstücke'), 'Soul coin': ('Seelenmünze', '#ff7a3a', 'Fundstücke'), 'Tool': ('Werkzeug', '#9a9a9a', 'Fundstücke'),
    'Valuable': ('Wertsache', '#ffe680', 'Fundstücke'),
    'Companion quest': ('Gefährten-Quest', '#4ad0c8', 'Quests'), 'Inspirational event': ('Inspiration', '#7ad8ff', 'Quests'),
    'Main quest': ('Hauptquest', '#ffcf4a', 'Quests'), 'Side quest': ('Nebenquest', '#6ab8e8', 'Quests'),
    'Unique accessory': ('Einzigartiges Zubehör', '#b05cf0', 'Ausrüstung'), 'Unique armor': ('Einzigartige Rüstung', '#3b8cf0', 'Ausrüstung'),
    'Unique item': ('Einzigartiger Gegenstand', '#e8a43a', 'Ausrüstung'), 'Unique weapon': ('Einzigartige Waffe', '#e85a5a', 'Ausrüstung'),
    'Restoration': ('Wiederherstellung', '#6ae89a', 'Sonstiges'), 'Restoration ': ('Wiederherstellung', '#6ae89a', 'Sonstiges'),
}
TITEL = {'Dirt Mound': 'Erdhügel', 'Wooden Chest': 'Holztruhe', 'Heavy Chest': 'Schwertruhe', 'Heavy chest': 'Schwertruhe', 'Gilded Chest': 'Vergoldete Truhe',
         'Gilded chest': 'Vergoldete Truhe', 'Skeleton': 'Skelett', 'Buried Chest': 'Vergrabene Truhe', 'Backpack': 'Rucksack', 'Opulent Chest': 'Prunkvolle Truhe',
         'Button': 'Knopf', "Traveller's Chest": 'Reisetruhe', "Traveler's Chest": 'Reisetruhe', 'Pile of bones': 'Knochenhaufen', 'Pouch': 'Beutel',
         'Wicker Chest': 'Weidentruhe', 'Rustic Chest': 'Rustikale Truhe', 'Illithid Tadpole': 'Illithiden-Kaulquappe', 'Wicker basket': 'Weidenkorb', 'Key': 'Schlüssel',
         'Soul Coin': 'Seelenmünze', 'Burrow Hole': 'Erdloch', 'Infernal Iron': 'Höllisches Eisen', 'Dead thrall': 'Toter Höriger', 'Hidden Door': 'Geheimtür',
         'Bookshelf': 'Bücherregal', 'Wooden trunk': 'Holzkiste', 'Birds nest': 'Vogelnest', 'Beehive': 'Bienenstock', 'Rat': 'Ratte', 'Floor Gas Vent Trap': 'Gasfalle im Boden',
         'Dirt mound': 'Erdhügel', 'Loose Stone': 'Loser Stein', 'Cracked Wall': 'Rissige Wand', 'Mushroom Circle': 'Pilzring', 'Sarcophagus': 'Sarkophag',
         'Burlap sack': 'Jutesack', 'Berry bush': 'Beerenstrauch', 'Arcane Turret': 'Arkaner Geschützturm', 'Elegant Chest': 'Elegante Truhe', 'Loose Planks': 'Lose Bretter',
         'Hostage': 'Geisel', 'Mind flayer corpse': 'Leiche eines Gedankenschinders', 'Restoration station': 'Wiederherstellungsstation', 'Hole': 'Loch',
         'Dead Goblin': 'Toter Goblin', 'Hunters stash': 'Jägerversteck', 'Mind Flayer': 'Gedankenschinder', 'Wardrobe': 'Kleiderschrank', 'Rusted Key': 'Rostiger Schlüssel',
         'Prison Key': 'Gefängnisschlüssel', 'Strange Ox': 'Seltsamer Ochse', 'Counsellor Florrick': 'Ratsherrin Florrick', 'Shadowheart': 'Schattenherz',
         'Lever': 'Hebel', 'Chest': 'Truhe', 'Crate': 'Kiste', 'Barrel': 'Fass', 'Corpse': 'Leiche', 'Painted Chest': 'Bemalte Truhe', 'Ornate Chest': 'Verzierte Truhe',
         'Strongbox': 'Geldkassette', 'Safe': 'Tresor', 'Mimic': 'Mimik', 'Shovel': 'Schaufel', 'Autumncrocus': 'Herbstzeitlose', 'Belladonna': 'Tollkirsche',
         'Mugwort': 'Beifuß', 'Mugworts': 'Beifuß', 'Black Oleander': 'Schwarzer Oleander', 'Wispweed': 'Irrlichtkraut', 'Weavemoss': 'Gewebemoos'}


def titel_de(t, kn):
    t = (t or '').strip()
    t = re.sub(r'\(Lv\.\s*([\d\-–]+)\)', r'(St. \1)', t)
    m = re.match(r'^To (?:the )?(.+)$', t)
    if m:
        return 'Nach ' + ortsname(m.group(1))
    tl = {k.lower(): v for k, v in TITEL.items()}
    if t.lower() in tl:
        return tl[t.lower()]
    return ortsname(t) if kn in ORTSKAT else t


ORTSKAT = {'Area', 'Map names', 'Waypoint', 'Transition', 'Point of interest'}


def ortsname(t):
    return ORTE.get(t) or ORTE.get(re.sub(r'^The ', '', t or '')) or t


def satz_de(s):
    t = regel(s)
    if t is None:
        return DE.get(s, s)
    if isinstance(t, tuple):
        return f'⟪{t[1]}:⟫ ' + DE.get(t[2], t[2])
    return t


def beschreibung(d, ids):
    """gamestegy-HTML → deutsches, sicheres HTML (eigene Tags, Verweise auf andere Marker als data-m)."""
    abs_, links = segmente(d)
    if not abs_:
        return ''
    li = iter(links)
    out, liste = [], False
    for typ, saetze in abs_:
        t = ' '.join(satz_de(s) for s in saetze)
        t = H.escape(t, quote=False)

        def link(_):
            try:
                href, txt = next(li)
            except StopIteration:
                return ''
            m = re.search(r'marker-id=(\d+)', href)
            txt = H.escape(ortsname(txt.strip()), quote=False)
            return f'<a data-m="{m.group(1)}">{txt}</a>' if m and int(m.group(1)) in ids else f'<i>{txt}</i>'
        t = re.sub('⟨L⟩', link, t)
        t = re.sub(r'⟪(.*?)⟫', r'<b>\1</b>', t).replace('⟪', '').replace('⟫', '')
        t = re.sub(r'\*([^*]+)\*', r'<i>\1</i>', t).replace('\n', '<br>')
        if typ == 'li':
            if not liste:
                out.append('<ul>'); liste = True
            out.append(f'<li>{t}</li>')
        else:
            if liste:
                out.append('</ul>'); liste = False
            out.append(f'<p>{t}</p>')
    if liste:
        out.append('</ul>')
    return ''.join(out)


# ------------------------------------------------ Kalibrierung Spielkoordinaten → gamestegy
def norm(s):
    return re.sub(r'[^a-z0-9]', '', (s or '').lower())


items = {}
for e in GEG:
    if e.get('p'):
        items.setdefault(norm(e['name']), e)


def fit(P, thr=1.5):
    random.seed(7)
    P = np.array(P, float)
    best = (0, None)
    for _ in range(3000):
        i, j = random.sample(range(len(P)), 2)
        dx, dy = P[j, 0] - P[i, 0], P[j, 1] - P[i, 1]
        if abs(dx) + abs(dy) < 5:
            continue
        s = ((P[j, 2] - P[i, 2]) * dx + (P[j, 3] - P[i, 3]) * dy) / (dx * dx + dy * dy)
        if s <= 0:
            continue
        tx, ty = P[i, 2] - s * P[i, 0], P[i, 3] - s * P[i, 1]
        inl = np.hypot(s * P[:, 0] + tx - P[:, 2], s * P[:, 1] + ty - P[:, 3]) < thr
        if inl.sum() > best[0]:
            best = (inl.sum(), inl)
    if best[1] is None:
        return None
    Q = P[best[1]]
    A = np.zeros((2 * len(Q), 3)); b = np.zeros(2 * len(Q))
    A[0::2, 0] = Q[:, 0]; A[0::2, 1] = 1; A[1::2, 0] = Q[:, 1]; A[1::2, 2] = 1; b[0::2] = Q[:, 2]; b[1::2] = Q[:, 3]
    (s, tx, ty), *_ = np.linalg.lstsq(A, b, rcond=None)
    d = np.hypot(s * Q[:, 0] + tx - Q[:, 2], s * Q[:, 1] + ty - Q[:, 3])
    return {'s': float(s), 'tx': float(tx), 'ty': float(ty), 'paare': int(best[0]), 'rms': round(float(np.sqrt((d ** 2).mean())), 3)}


KALIB = {}
for kid, seite, *_ in KARTEN:
    r = NUXT[f'https://gamestegy.com/bg3/maps/{seite}']['pinia']['interactiveMap']
    paare = {}
    for g in r['groupedLocations']:
        for m in g['markers']:
            e = items.get(norm(m['title']))
            if e:
                for p in e['p']:
                    paare.setdefault(p[0], []).append((p[1], p[2], m['positionX'], m['positionY']))
    for reg, P in paare.items():
        if len(P) < 6:
            continue
        f = fit(P)
        if f and f['paare'] >= 6 and f['rms'] < 1.1 and f['s'] > 0.05:
            KALIB[reg] = {'karte': kid, **f}
json.dump(KALIB, open(HIER / 'bg3_kalibrierung.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------ Karten zusammensetzen + Marker
daten = {'karten': [], 'kategorien': [], 'quelle': 'Kartenbilder und Marker: gamestegy.com/bg3/maps (übersetzt); Fundpunkte: Kodex (bg3-gear-finder), kalibriert.'}
kat_ids = {}
for name, (de_, farbe, gruppe) in KAT.items():
    if de_ in [k['name'] for k in daten['kategorien']] and name.strip() != name:
        continue
    kat_ids[name] = len(daten['kategorien'])
    daten['kategorien'].append({'id': len(daten['kategorien']), 'name': de_, 'farbe': farbe, 'gruppe': gruppe, 'label': name in ('Map names',)})

for kid, seite, ordner, titel, akt in KARTEN:
    r = NUXT[f'https://gamestegy.com/bg3/maps/{seite}']['pinia']['interactiveMap']
    zdir = KACH / ordner
    z = int(sorted(os.listdir(zdir))[-1])
    fs = list((zdir / str(z)).glob('*/*.webp'))
    xs = [int(f.parent.name) for f in fs]; ys = [int(f.stem) for f in fs]
    W, Hh = (max(xs) + 1) * 256, (max(ys) + 1) * 256
    ziel = OUT / 'karten' / f'{kid}.jpg'
    if not ziel.exists() or os.environ.get('NEU'):
        im = Image.new('RGB', (W, Hh), (10, 8, 6))
        for f, x, y in zip(fs, xs, ys):
            t = Image.open(f).convert('RGBA')
            im.paste(t, (x * 256, y * 256), t)
        im.save(ziel, 'JPEG', quality=82, optimize=True, progressive=True)
        del im
    f2 = 2 ** z
    alle = [m for g in r['groupedLocations'] for m in g['markers']]
    ids = {m['id'] for m in alle}
    mk = []
    for g in r['groupedLocations']:
        kn = g['category_name']
        if kn not in kat_ids:
            print('Kategorie fehlt:', kn); continue
        for m in g['markers']:
            px, py = m['positionX'] * f2 / W, -m['positionY'] * f2 / Hh
            if not (0 <= px <= 1 and 0 <= py <= 1):
                continue
            t = titel_de(m['title'], kn)
            e = [m['id'], kat_ids[kn], round(px, 5), round(py, 5), t]
            b = beschreibung(m.get('description'), ids)
            if b:
                e.append(b)
            mk.append(e)
    # Kodex-Fundpunkte über die Kalibrierung (nur Punkte auf Kartenfläche, nicht im Leeren)
    klein = Image.open(ziel); klein.draft('L', (W // 8, Hh // 8)); klein = np.asarray(klein.convert('L'))
    kh, kw = klein.shape

    def auf_karte(px, py):
        x, y = int(px * kw), int(py * kh)
        return klein[max(0, y - 3):y + 4, max(0, x - 3):x + 4].max() > 40
    fund = []
    for e in GEG:
        for n, p in enumerate(e.get('p') or []):
            k = KALIB.get(p[0])
            if not k or k['karte'] != kid:
                continue
            gx, gy = k['s'] * p[1] + k['tx'], k['s'] * p[2] + k['ty']
            px, py = gx * f2 / W, -gy * f2 / Hh
            if 0 <= px <= 1 and 0 <= py <= 1 and auf_karte(px, py):
                fund.append([e['id'], n, round(px, 5), round(py, 5)])
    daten['karten'].append({'id': kid, 'name': titel, 'akt': akt, 'breite': W, 'hoehe': Hh, 'marker': mk, 'fund': fund,
                            'regionen': sorted(r_ for r_, k in KALIB.items() if k['karte'] == kid)})
    print(f'{kid}: {W}×{Hh}, {len(mk)} Marker, {len(fund)} Fundpunkte, Regionen {daten["karten"][-1]["regionen"]}')

json.dump(daten, open(OUT / 'karte.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('Kalibrierung:', {k: (v['karte'], v['paare'], v['rms']) for k, v in KALIB.items()})
