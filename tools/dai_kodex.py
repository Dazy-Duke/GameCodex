"""Dragon Age: Inquisition – Ausrüstungs-Kodex aus der SiteForge-Kopie des deutschen Dragon-Age-Wikis (CC BY-SA).

Liest alle Gegenstandsseiten mit Infobox (Rüstungen, Helme, Vitaar, Accessoires …) sowie die Übersichtsseite der Waffen
und schreibt content/dai/kodex/{index,ruestungen,helme,waffen}.json samt verkleinerten Bildern.
Aufruf: DAIFD=/pfad/zur/kopie python3 tools/dai_kodex.py
Copyright (c) 2026 by: Sascha Pick
"""
import html, json, os, pathlib, re, shutil, urllib.parse
from PIL import Image

HIER = pathlib.Path(__file__).resolve().parent
FD = pathlib.Path(os.environ.get('DAIFD', '/home/claude/dai/fd'))
WIKI = FD / 'dragonage.fandom.com' / 'de' / 'wiki'
OUT = HIER.parent / 'content' / 'dai' / 'kodex'
BILD = OUT / 'bilder'
if OUT.exists():
    shutil.rmtree(OUT)
BILD.mkdir(parents=True)
URL = 'https://dragonage.fandom.com/de/wiki/'


def text(h):
    h = re.sub(r'<br\s*/?>|</p>|</li>|</div>', '\n', h)
    t = html.unescape(re.sub(r'<[^>]+>', '', h))
    return re.sub(r'\n\s*\n+', '\n', re.sub(r'[ \t]+', ' ', t)).strip()


def slug(s):
    return re.sub(r'[^a-z0-9]+', '_', s.lower().replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')).strip('_')[:50]


def bild(seite, src, sid, hoehe=320):
    if not src or src.startswith('http'):
        return None
    p = (seite / urllib.parse.unquote(src.split('?')[0])).resolve()
    if not p.exists():
        return None
    try:
        im = Image.open(p).convert('RGBA')
    except Exception:
        return None
    im.thumbnail((hoehe, hoehe))
    ziel = BILD / (sid + '.webp')
    im.save(ziel, 'WEBP', quality=82)
    return '/inhalt/dai/kodex/bilder/' + ziel.name


TYPG = [('Vitaar', 'vitaar', 'Vitaar'), ('Helm', 'helme', 'Helme'), ('Kapuze', 'helme', 'Helme'), ('Haube', 'helme', 'Helme'), ('Maske', 'helme', 'Helme'), ('Hut', 'helme', 'Helme'),
        ('Leichte Rüstung', 'leicht', 'Leichte Rüstung'), ('Mittelschw', 'mittel', 'Mittelschwere Rüstung'), ('Mittelschwere Rüstung', 'mittel', 'Mittelschwere Rüstung'), ('Schwere Rüstung', 'schwer', 'Schwere Rüstung'),
        ('Rüstung', 'sonst', 'Sonstige Rüstung'), ('Kleidung', 'sonst', 'Sonstige Rüstung')]
FELDER = ['Typ', 'Gegenstandsstufe', 'Einschränkung', 'Voraussetzung', 'Rüstung', 'Schaden', 'Werte', 'Upgrade-Slot', 'Fundort']
eintraege, ids = [], set()
for d in sorted(WIKI.iterdir()):
    f = d / 'index.html'
    if not f.exists():
        continue
    s = f.read_text('utf-8', 'ignore')
    m = re.search(r'<aside[^>]*portable-infobox.*?</aside>', s, re.S)
    if not m or 'Inquisition' not in s[m.end():m.end() + 20000]:
        continue
    box = m.group(0)
    titel = re.search(r'class="pi-title">(.*?)</span>', box, re.S)
    if not titel:
        continue
    name = text(titel.group(1))
    werte = {}
    for lab, val in re.findall(r'<h3 class="pi-data-label[^"]*">(.*?)</h3>\s*<div class="pi-data-value[^"]*">(.*?)</div>\s*</div>', box, re.S):
        werte[text(lab)] = text(val)
    typ = werte.get('Typ', '')
    if not typ or not any(k in typ for k, _, _ in TYPG):
        continue
    g, k = next((gg, kk) for t, gg, kk in TYPG if t in typ)
    sid = slug(name)
    while sid in ids:
        sid += '_2'
    ids.add(sid)
    fig = re.search(r'<figure class="pi-item pi-image".*?<img[^>]*?src="([^"]+)"', box, re.S)
    ico = re.search(r'<img[^>]*?src="([^"]+)"[^>]*class="mw-file-element"', box)
    b = bild(d, fig.group(1) if fig else None, sid) or bild(d, ico.group(1) if ico else None, sid, 96)
    rest = s[m.end():].split('Kategorien:')[0]
    fund = re.search(r'id="Fundort".*?</h2>(.*?)(?:<h2|<div class="printfooter"|$)', rest, re.S)
    w = [(x, werte[x].replace('\n', ' · ').replace('[X]', 'ja')) for x in FELDER if werte.get(x) and x != 'Fundort']
    if werte.get('Fundort'):
        w.insert(4, ('Gebiet', werte['Fundort'].replace('\n', ' · ')))
    dlc = [x for x in ('Hakkons Fänge', 'Der Abstieg', 'Eindringling') if x in rest[-4000:] or x in werte.get('Fundort', '')]
    e = {'id': sid, 'name': name, 'g': g, 'k': typ, 'w': w}
    if b:
        e['b'] = b
    if fund and text(fund.group(1)):
        zl = []
        for x in text(fund.group(1)).split('\n'):
            x = re.sub(r',? (?:wird )?(?:verkauft )?für\s*0*[\d.]*(?: \(∞\))?\.?$', '', x.strip()).strip()
            if x.startswith('Kategorien') or x.startswith('Galerie'):
                break
            if x and not re.fullmatch(r'0*[\d.]+\s*(\(∞\))?\.?', x):
                zl.append(x)
        e['n'] = zl[:4]
    if dlc:
        e['n'] = e.get('n', []) + ['Benötigt DLC „' + dlc[0] + '“.']
    e['wiki'] = URL + d.name
    eintraege.append(e)

# Waffen: Übersichtsseite (Name, Seltenheit, Kategorie, Symbol)
wd = WIKI / 'Waffen_(Inquisition)'
s = (wd / 'index.html').read_text('utf-8', 'ignore')
s = s[s.find('mw-parser-output'):].split('Kategorien:')[0]
waffen = []
KAT = {'Einhändig': 'Einhandwaffen', 'Zweihändig': 'Zweihandwaffen', 'Stäbe': 'Stäbe', 'Dolche': 'Dolche', 'Bögen': 'Bögen', 'Schilde': 'Schilde'}
for teil in re.split(r'<h2>', s)[1:]:
    kopf = text(teil.split('</h2>')[0]).replace('[]', '').strip()
    if kopf not in KAT:
        continue
    for tab in re.findall(r'<table.*?</table>', teil, re.S):
        zeilen = re.findall(r'<tr>(.*?)</tr>', tab, re.S)
        if not zeilen:
            continue
        spalten = [text(x) for x in re.findall(r'<th[^>]*>(.*?)</th>', zeilen[0], re.S)]
        for z in zeilen[1:]:
            for i, zelle in enumerate(re.findall(r'<td[^>]*>(.*?)</td>', z, re.S)):
                n = text(zelle)
                if not n:
                    continue
                sid = 'w_' + slug(n)
                if sid in ids:
                    continue
                ids.add(sid)
                im = re.search(r'<img[^>]*?src="([^"]+)"', zelle)
                sel = spalten[i] if i < len(spalten) else ''
                e = {'id': sid, 'name': n, 'g': slug(KAT[kopf]), 'k': f'{KAT[kopf]} · {sel}'.strip(' ·'), 'w': [('Kategorie', KAT[kopf]), ('Seltenheit', sel)]}
                b = bild(wd, im.group(1) if im else None, sid, 96)
                if b:
                    e['b'] = b
                e['wiki'] = URL + 'Waffen_(Inquisition)'
                waffen.append(e)

Q = 'Daten: Dragon-Age-Wiki (dragonage.fandom.com/de, CC BY-SA). Werte gelten für die Grundversion des Gegenstands.'


def schreib(datei, titel, ein, reihenfolge):
    gr = {}
    for gid, gname in reihenfolge:
        if any(e['g'] == gid for e in ein):
            gr[gid] = gname
    json.dump({'titel': titel, 'gruppen': gr, 'quelle': Q, 'eintraege': ein}, open(OUT / datei, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)


ru = [e for e in eintraege if e['g'] in ('leicht', 'mittel', 'schwer', 'sonst')]
he = [e for e in eintraege if e['g'] in ('helme', 'vitaar')]
schreib('ruestungen.json', 'Rüstungen', ru, [('leicht', 'Leichte Rüstung'), ('mittel', 'Mittelschwere Rüstung'), ('schwer', 'Schwere Rüstung'), ('sonst', 'Sonstige')])
schreib('helme.json', 'Helme & Vitaar', he, [('helme', 'Helme'), ('vitaar', 'Vitaar')])
schreib('waffen.json', 'Waffen', waffen, [(slug(v), v) for v in KAT.values()])
json.dump({'kategorien': [{'id': 'ruestungen', 'titel': 'Rüstungen', 'anzahl': len(ru)}, {'id': 'helme', 'titel': 'Helme & Vitaar', 'anzahl': len(he)},
                          {'id': 'waffen', 'titel': 'Waffen', 'anzahl': len(waffen)}]}, open(OUT / 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
gr = sum(p.stat().st_size for p in BILD.iterdir())
print('Rüstungen', len(ru), '· Helme/Vitaar', len(he), '· Waffen', len(waffen), f'· Bilder {len(list(BILD.iterdir()))} ({gr / 1e6:.1f} MB)')
