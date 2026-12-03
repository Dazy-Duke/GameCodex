"""Erzeugt den Fallout-New-Vegas-Kodex (Waffen, Rüstung & Kleidung) aus einer SiteForge-Kopie des deutschen Fallout-Wikis.

Quelle: fallout.fandom.com/de – „Waffen (Fallout: New Vegas)“, „Rüstung und Kleidung (Fallout: New Vegas)“ und verlinkte Artikel (CC BY-SA).
Aufruf: FNVFD=/pfad/zur/siteforge-kopie python3 tools/fnv_kodex.py
Ergebnis: content/falloutnv/kodex/{index,waffen,ruestung}.json und content/falloutnv/kodex/bilder/*.webp
Copyright (c) 2026 by: Sascha Pick
"""
import json, os, pathlib, re, shutil
from bs4 import BeautifulSoup

HIER = pathlib.Path(__file__).resolve().parent
FD = pathlib.Path(os.environ.get('FNVFD', '/home/claude/fnv/fd'))
WIKI = FD / 'fallout.fandom.com' / 'de' / 'wiki'
IMG = FD / 'static.wikia.nocookie.net' / 'fallout' / 'images'
OUT = HIER.parent / 'content' / 'falloutnv' / 'kodex'
BILD = OUT / 'bilder'
if BILD.exists():
    shutil.rmtree(BILD)
BILD.mkdir(parents=True)

# ---------- Bildindex: je Bildschlüssel die größte lokale Fassung bis 300 px Breite
BESTE = {}
for p in IMG.rglob('*'):
    if not p.is_file():
        continue
    teile = p.relative_to(IMG).parts
    if len(teile) < 4:
        continue
    key = teile[2]
    m = re.match(r'(\d+)_', p.name)
    w = int(m.group(1)) if m and 'scale-to-width' in str(p) else 999
    if w > 300:
        w = -w  # zu groß: nur nehmen, wenn nichts anderes da ist
    alt = BESTE.get(key)
    if alt is None or (w > alt[0]):
        BESTE[key] = (w, p)


def bild(key, sid):
    if not key or key not in BESTE:
        return None
    src = BESTE[key][1]
    ext = src.suffix if src.suffix in ('.webp', '.png', '.jpg', '.jpeg', '.gif') else '.webp'
    ziel = BILD / (sid + ext)
    if not ziel.exists():
        shutil.copyfile(src, ziel)
    return f'/inhalt/falloutnv/kodex/bilder/{ziel.name}'


def slug(s):
    s = s.lower().replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def text(el):
    return re.sub(r'\s+', ' ', el.get_text(' ', strip=True)).replace(' ,', ',').replace(' .', '.').replace('( ', '(').replace(' )', ')').strip()


EN = {'the', 'and', 'of', 'is', 'to', 'with', 'in', 'it', 'a', 'on', 'can', 'be', 'you', 'which', 'this', 'from', 'are'}


def deutsch(t):
    w = re.findall(r'[A-Za-zäöüÄÖÜß]+', t.lower())
    return len(w) > 3 and sum(1 for x in w if x in EN) / len(w) < 0.06


def artikel(href, name=''):
    """Kurztext und Fundort aus dem verlinkten Wiki-Artikel (nur deutsche Absätze)."""
    if not href or href.startswith('http'):
        return '', ''
    p = (WIKI / 'x' / href).resolve() if href.startswith('../') else None
    if not p or not p.exists():
        return '', ''
    b = BeautifulSoup(p.read_text('utf-8', 'ignore'), 'lxml')
    po = b.select_one('.mw-parser-output')
    if not po:
        return '', ''
    stamm = re.sub(r'[^a-zäöüß]', '', name.lower())[:6]
    h1 = b.find('h1')
    titel = re.sub(r'[^a-zäöüß]', '', (h1.get_text() if h1 else '').lower())
    if stamm and stamm not in titel and stamm not in re.sub(r'[^a-zäöüß]', '', po.get_text()[:1500].lower()):
        return '', ''
    intro, fund, sek = [], [], None
    for el in po.find_all(['h2', 'h3', 'p', 'ul'], recursive=False):
        if el.name in ('h2', 'h3'):
            sek = text(el).replace('[ ]', '').strip()
            continue
        t = text(el)
        if not t or not deutsch(t) or 'kann sich beziehen auf' in t:
            continue
        if sek is None and len(intro) < 2:
            intro.append(t)
        elif sek and sek.startswith(('Fundort', 'Standort', 'Vorkommen')) and len(' '.join(fund)) < 700:
            fund.append(t)
    return ' '.join(intro)[:700], ' '.join(fund)[:900]


SUP = re.compile(r'[¹²³⁴⁵⁶⁷⁸⁹⁰*†‡]+')
KURZ = {'Schaden pro Schuss': 'Schaden', 'Schaden pro Attacke': 'Schaden', 'Schaden pro Sekunde': 'Schaden/Sek.', 'Feuerrate': 'Feuerrate',
        'Attacken pro Sekunde': 'Angriffe/Sek.', 'Multiplikator kritische Treffer': 'Krit.-Multiplikator', 'Schaden Kritische Treffer': 'Krit.-Schaden',
        'Kosten Aktionspunkte': 'AP-Kosten', 'Schaden pro Aktionspunkt': 'Schaden/AP', 'Streuung': 'Streuung', 'Munition': 'Munition',
        'Magazinkapazität': 'Magazin', 'Haltbarkeit': 'Haltbarkeit', 'Waffenhaltbarkeit': 'Haltbarkeit', 'Gewicht': 'Gewicht', 'Wert in Kronkorken': 'Wert (Kronkorken)',
        'Rate Gewicht zu Wert': 'Wert/Gewicht', 'AoE': 'Wirkungsradius', 'Umgebungseffekt': 'Wirkungsradius', 'SR': 'Schadensresistenz (SR)', 'Zustand': 'Zustand',
        'Effekte': 'Effekte', 'Wert': 'Wert (Kronkorken)', 'Limit': 'Anzahl im Spiel', 'Fertigkeit': 'Fertigkeit', 'Komponenten': 'Bauteile', 'Diagramm': 'Schaltplan'}
FERT_GRUPPE = {'pistolen': 'Schusswaffen', 'gewehre': 'Schusswaffen', 'maschinenpistolen': 'Schusswaffen', 'schrotflinten': 'Schusswaffen', 'schwere-waffen': 'Schusswaffen',
               'energiepistolen': 'Energiewaffen', 'energiegewehre': 'Energiewaffen', 'schwere-energiewaffen': 'Energiewaffen', 'projektilwaffen': 'Sprengstoff',
               'sprengstoff-wurfwaffen': 'Sprengstoff', 'aufstellbar-und-minen': 'Sprengstoff', 'mit-schneide': 'Nahkampfwaffen', 'stumpfe-waffen': 'Nahkampfwaffen',
               'wurfwaffen': 'Nahkampfwaffen', 'unbewaffnet': 'Waffenlos'}


def kopf(th):
    t = th.find(attrs={'title': True})
    s = t.get('title') if t else text(th)
    if s.startswith('Name') or s == 'Waffenname':
        return 'Name'
    return s


def tabellen(datei, ende):
    b = BeautifulSoup((WIKI / datei / 'index.html').read_text('utf-8'), 'lxml')
    po = b.select_one('.mw-parser-output')
    h2 = h3 = ''
    for el in po.find_all(['h2', 'h3', 'table']):
        if el.name == 'h2':
            h2, h3 = text(el).replace('[ ]', '').strip(), ''
            if h2 in ende:
                return
            continue
        if el.name == 'h3':
            h3 = text(el).replace('[ ]', '').strip()
            continue
        if 'va-table' not in (el.get('class') or []):
            continue
        rows = el.find_all('tr')
        if not rows:
            continue
        kopfz = [kopf(th) for th in rows[0].find_all(['th', 'td'])]
        yield h2, h3, kopfz, rows[1:]


def zeilen(datei, ende, ist_waffe):
    out, ids = [], set()
    for h2, h3, kopfz, rows in tabellen(datei, ende):
        gruppe = h3 or h2
        for r in rows:
            zellen = r.find_all(['td', 'th'])
            if len(zellen) < 3:
                continue
            werte, name, href, key = [], '', None, None
            for k, z in zip(kopfz, zellen):
                if k in ('', 'Bild'):
                    im = z.find('img')
                    if im:
                        key = im.get('data-image-key')
                    continue
                if k == 'Name':
                    a = z.find('a')
                    href = a.get('href') if a else None
                    name = SUP.sub('', text(z)).strip()
                    if not key:
                        im = z.find('img')
                        key = im.get('data-image-key') if im else None
                    continue
                if k in ('Base ID', 'ID', 'Form ID'):
                    v = text(z)
                    werte.append(('Base ID', v))
                    continue
                v = text(z).replace('Schrot patrone', 'Schrotpatrone').replace('Energie modul', 'Energiemodul').replace('Mini atombombe', 'Mini-Atombombe')
                v = v.replace('Mikrofusions zelle', 'Mikrofusionszelle').replace('Elektronen ladungspaket', 'Elektronenladungspaket')
                if v and v not in ('—', '-', '?'):
                    werte.append((KURZ.get(k, k), v))
            if not name:
                continue
            dlc = any(k == 'Base ID' and v.startswith('xx') for k, v in werte)
            werte = [(k, v) for k, v in werte if k != 'Base ID']
            sid = slug(name)
            while sid in ids:
                sid += '-2'
            ids.add(sid)
            intro, fund = artikel(href, name)
            e = {'id': sid, 'name': name, 'g': slug(gruppe), 'k': gruppe + (' · Add-On' if dlc else ''), 'w': werte}
            if ist_waffe and slug(gruppe) in FERT_GRUPPE:
                e['w'] = [('Fertigkeit', FERT_GRUPPE[slug(gruppe)])] + e['w']
            b = bild(key, ('w_' if ist_waffe else 'r_') + sid)
            if b:
                e['b'] = b
            if intro:
                e['t'] = intro
            if fund:
                e['f'] = fund
            if dlc:
                e['dlc'] = 1
            if href and href.startswith('../'):
                e['wiki'] = 'https://fallout.fandom.com/de/wiki/' + href.split('/')[1]
            out.append(e)
    return out


waffen = zeilen('Waffen_(Fallout__New_Vegas)', {'Nicht verwendete Waffen', 'Konzept Waffen', 'Nicht-Spieler Waffen', 'Sonstiges', 'Siehe auch', 'Geschnittene Waffen', 'Geschnittener Inhalt', 'NPC Waffen'}, True)
waffen = [e for e in waffen if e['g'] not in ('geschnittener-inhalt', 'npc-waffen')]
ruest = zeilen('Rüstung_und_Kleidung_(Fallout__New_Vegas)', {'Siehe auch', 'Sonstiges', 'Nicht verwendete Gegenstände', 'Nicht verwendet'}, False)


def gruppen(ein):
    g = {}
    for e in ein:
        g.setdefault(e['g'], e['k'].split(' · ')[0])
    return g


Q = 'Daten und Bilder: Fallout-Wiki (fallout.fandom.com/de, CC BY-SA). Bilder © Bethesda Softworks.'
json.dump({'titel': 'Waffen', 'gruppen': gruppen(waffen), 'quelle': Q, 'eintraege': waffen}, open(OUT / 'waffen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump({'titel': 'Rüstung & Kleidung', 'gruppen': gruppen(ruest), 'quelle': Q, 'eintraege': ruest}, open(OUT / 'ruestung.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump({'kategorien': [{'id': 'waffen', 'titel': 'Waffen', 'anzahl': len(waffen)}, {'id': 'ruestung', 'titel': 'Rüstung & Kleidung', 'anzahl': len(ruest)}]},
          open(OUT / 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
mb = sum(p.stat().st_size for p in BILD.iterdir()) / 1e6
print(f'Waffen {len(waffen)} (Bild {sum(1 for e in waffen if "b" in e)}, Text {sum(1 for e in waffen if "t" in e)}, Fundort {sum(1 for e in waffen if "f" in e)}) · '
      f'Rüstung {len(ruest)} (Bild {sum(1 for e in ruest if "b" in e)}, Text {sum(1 for e in ruest if "t" in e)}) · Bilder {mb:.1f} MB')
