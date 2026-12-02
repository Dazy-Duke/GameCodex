"""Erzeugt alle Inhalte für Baldur's Gate 3 (content/baldurs_gate_3).

Quellen (Stand Dez. 2026, lokale Klone unter $BG3SRC, Standard /home/claude/bg3src):
  - Lehoczky/baldurs-gate-3-walkthrough-planner (Begleiter, Zauber, Kreaturen, Bosse, Händler, Orte, Verbrauchsgüter)
  - frobones/bg3-gear-finder (Gegenstände mit Werten, Fundorte mit Spielkoordinaten)
  - joe1817/BG3-Item-Checklist (empfohlene Gegenstände je Akt/Gebiet, Symbole 50×50)
  - david-battle/bg3player (Begleiter-Werte, Mietlinge, permanente Boni)
  - YourHopelessness/BG3-foundryvtt-icons (Zaubersymbole) – unter $BG3ICONS (Standard /tmp/ico)
Deutsche Texte: tools/bg3_uebersetzung.json (Fundorte), tools/bg3_orte.json (Ortsnamen), bg3_daten.py, bg3_texte.py.
Bilder ohne lokales Symbol lädt der GameCodex-Server einmalig von bg3.wiki (/bildcache).
Copyright (c) 2026 by: Sascha Pick
"""
import json, os, re, pathlib, shutil, collections, sys, urllib.parse
from PIL import Image

HIER = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import bg3_daten as D, bg3_texte as T

SRC = pathlib.Path(os.environ.get('BG3SRC', '/home/claude/bg3src'))
ICONS = pathlib.Path(os.environ.get('BG3ICONS', '/tmp/ico'))
OUT = HIER.parent / 'content' / 'baldurs_gate_3'
KX = OUT / 'kodex'
for d in (OUT, KX, OUT / 'sprites'):
    d.mkdir(parents=True, exist_ok=True)

UE = json.load(open(HIER / 'bg3_uebersetzung.json', encoding='utf-8'))
ORTE = json.load(open(HIER / 'bg3_orte.json', encoding='utf-8'))
WP = json.load(open(SRC / 'wp/packages/planner/public/data.json', encoding='utf-8'))
FB = json.load(open(SRC / 'frobones_bg3-gear-finder/data/items.json', encoding='utf-8'))
AC = json.load(open(SRC / 'frobones_bg3-gear-finder/data/acquisitions.json', encoding='utf-8'))
LOC = {l['name']: l for l in json.load(open(SRC / 'frobones_bg3-gear-finder/data/locations.json', encoding='utf-8'))}
JOE = json.load(open(SRC / 'joe_tree.json', encoding='utf-8'))
DAV = SRC / 'david-battle_bg3player/data'
COMP = json.load(open(DAV / 'companions.json', encoding='utf-8'))
PBUFF = json.load(open(DAV / 'permanent_buffs.json', encoding='utf-8'))

# Schreibweisen der offiziellen deutschen Fassung
NAMEN_DE = [('Mondaufgangstürmen', 'Türmen des Mondaufgangs'), ('Mondaufgangstürme', 'Türme des Mondaufgangs'),
            ('Kloster Rosymorn', 'Kloster Rosenmorg'), ('Klosters Rosymorn', 'Klosters Rosenmorg'), ('Nethergehirn', 'Nesserhirn')]


def de(s):
    if not s:
        return ''
    t = UE.get(s) or UE.get(s.strip()) or s
    for a, b in NAMEN_DE:
        t = t.replace(a, b)
    return t


def ort(n):
    t = ORTE.get(n) or ORTE.get((n or '').strip()) or n or ''
    for a, b in NAMEN_DE:
        t = t.replace(a, b)
    return t


def slug(s):
    s = s.lower().replace("'", '').replace('’', '')
    s = re.sub(r'[^a-z0-9äöüß]+', '-', s).strip('-')
    return s or 'x'


def thumb(url, px=96):
    """bg3.wiki-Bild als Vorschaubild über den lokalen Bildcache."""
    if not url:
        return None
    u = url.replace('%27', "'")
    if '/thumb/' in u:
        u = re.sub(r'/\d+px-', f'/{px}px-', u)
    else:
        m = re.match(r'(https://bg3\.wiki/w/images/)([0-9a-f]/[0-9a-f]{2}/)(.+)$', u)
        if m:
            u = f'{m.group(1)}thumb/{m.group(2)}{m.group(3)}/{px}px-{m.group(3)}'
    return '/bildcache?u=' + urllib.parse.quote(u, safe=':/')


def sprite(bilder, ziel, kachel, spalten=40):
    """Packt Bilder zu einem Sprite (WebP). bilder: Liste (schluessel, pfad) → dict schluessel → [x, y, w, h]."""
    zeilen = (len(bilder) + spalten - 1) // spalten
    blatt = Image.new('RGBA', (spalten * kachel, max(1, zeilen) * kachel), (0, 0, 0, 0))
    pos = {}
    for n, (k, p) in enumerate(bilder):
        im = Image.open(p).convert('RGBA')
        if im.size != (kachel, kachel):
            im.thumbnail((kachel, kachel), Image.LANCZOS)
        x, y = (n % spalten) * kachel, (n // spalten) * kachel
        blatt.paste(im, (x + (kachel - im.width) // 2, y + (kachel - im.height) // 2), im)
        pos[k] = [x, y, kachel, kachel]
    blatt.save(OUT / 'sprites' / ziel, 'WEBP', quality=88, method=6)
    return pos


def kodex(datei, titel, gruppen, eintraege, extra=None):
    d = {'titel': titel, 'gruppen': gruppen, 'eintraege': eintraege}
    if extra:
        d.update(extra)
    json.dump(d, open(KX / f'{datei}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    return {'id': datei, 'titel': titel, 'anzahl': len(eintraege)}


INDEX = []

# ---------------------------------------------------------------- Joe-Baum (Checkliste, Symbole, Koordinaten)
JOE_IT = []  # (akt, gebiet, tip, item)
for akt in JOE['children']:
    for g in akt['children']:
        for c in g.get('children', []):
            if 'children' in c:
                continue
            JOE_IT.append((akt['title'], g['title'], g.get('tip', ''), c))
JOE_BY = {}
for a, g, tip, c in JOE_IT:
    JOE_BY.setdefault(c['title'], []).append((a, g, c))

IMG_DIR = SRC / 'joe1817_BG3-Item-Checklist/docs'
item_bilder, gesehen = [], set()
for a, g, tip, c in JOE_IT:
    p = IMG_DIR / (c.get('img') or '')
    if c.get('img') and p.is_file() and c['title'] not in gesehen:
        gesehen.add(c['title']); item_bilder.append((c['title'], p))
ISPR = sprite(item_bilder, 'gegenstaende.webp', 50)
SPR_URL = '/inhalt/baldurs_gate_3/sprites/'


def joe_text(c):
    s = re.sub(r"<span class='coordinates'>.*?</span>", '', c.get('desc') or '')
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', s).strip()


def joe_xy(c):
    m = re.search(r'X:\s*(-?\d+)\s*Y:\s*(-?\d+)', c.get('desc') or '')
    return (int(m.group(1)), int(m.group(2))) if m else None


# ---------------------------------------------------------------- Regionen der Fundortkarte
REG_NAME = {'Nautiloid': ('Nautiloid', 'Prolog'), 'Wilderness': ('Wildnis', 'Akt 1'), 'Rosymorn Monastery Trail': ('Pfad zum Kloster Rosenmorg', 'Akt 1'),
            'Underdark': ('Unterreich', 'Akt 1'), 'Grymforge': ('Grymschmiede', 'Akt 1'), 'Shadow-Cursed Lands': ('Schattenverfluchte Lande', 'Akt 2'),
            'Shadowfell': ('Schattenfell', 'Akt 2'), 'Rivington': ('Rivington', 'Akt 3'), "Wyrm's Crossing": ('Wyrmfurt', 'Akt 3'),
            "Wyrm's Rock Fortress": ('Festung Wyrmfels', 'Akt 3'), 'Lower City': ('Unterstadt', 'Akt 3'), 'Undercity': ('Ruinen der Unterstadt', 'Akt 3'),
            'Upper City': ('Oberstadt', 'Akt 3'), 'Avernus': ('Avernus', 'Akt 3'), 'Astral Plane': ('Astralebene', 'Akt 3'), 'Jungle': ('Dschungel', 'Akt 3')}
punkte_je_item = collections.defaultdict(list)
zonen = collections.defaultdict(list)
for a in AC:
    if a.get('x') is None or not a.get('path'):
        continue
    reg = a['path'][0]
    if reg not in REG_NAME:
        continue
    z = ort(a.get('zone') or a['path'][-1])
    punkte_je_item[a['uid'] or a['item']].append([slug(reg), a['x'], a['y'], z, de(a.get('description'))])
    punkte_je_item.setdefault('name:' + a['item'], [])
    zonen[(reg, z)].append((a['x'], a['y']))
regionen = []
for reg, (name, akt) in REG_NAME.items():
    zz = [[z, round(sum(p[0] for p in v) / len(v)), round(sum(p[1] for p in v) / len(v)), len(v)] for (r, z), v in zonen.items() if r == reg]
    if not zz:
        continue
    alle = [p for (r, z), v in zonen.items() if r == reg for p in v]
    xs, ys = [p[0] for p in alle], [p[1] for p in alle]
    regionen.append({'id': slug(reg), 'name': name, 'akt': akt, 'grenzen': [min(xs), min(ys), max(xs), max(ys)],
                     'zonen': sorted(zz, key=lambda z: -z[3])})
json.dump({'regionen': regionen, 'hinweis': 'Koordinaten wie im Spiel (X/Y unten links in der Karte bzw. Minikarte).'},
          open(OUT / 'regionen.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

# ---------------------------------------------------------------- Gegenstände (frobones + joe)
def gruppe_typ(t):
    for g, l in D.GRUPPE_TYP.items():
        if t in l:
            return g
    return 'sonst'


def werte(i):
    w = []
    typ = D.TYP.get(i.get('type'), i.get('type') or '')
    if typ:
        w.append(['Typ', typ])
    if i.get('rarity'):
        w.append(['Seltenheit', D.SELTEN.get(i['rarity'], i['rarity'])])
    if i.get('damage'):
        s = str(i['damage']) + ' ' + D.SCHADEN.get(i.get('damage_type'), i.get('damage_type') or '')
        w.append(['Schaden', s.strip()])
    if i.get('versatile_damage'):
        w.append(['Vielseitig (zweihändig)', str(i['versatile_damage'])])
    if i.get('extra_damage'):
        w.append(['Zusatzschaden', (str(i['extra_damage']) + ' ' + D.SCHADEN.get(i.get('extra_damage_type'), i.get('extra_damage_type') or '')).strip()])
    if i.get('enchantment'):
        w.append(['Verzauberung', f"+{i['enchantment']}"])
    if i.get('category'):
        w.append(['Waffenart', D.ART.get(i['category'], i['category'])])
    if i.get('handedness'):
        w.append(['Handhabung', D.HAND.get(i['handedness'], i['handedness'])])
    if i.get('range_m'):
        w.append(['Reichweite', f"{i['range_m']} m".replace('.', ',')])
    if i.get('armour_class') is not None:
        w.append(['Rüstungsklasse', str(i['armour_class'])])
    if i.get('armour_class_bonus'):
        w.append(['RK-Bonus', f"+{i['armour_class_bonus']}"])
    if i.get('proficiency'):
        w.append(['Benötigte Übung', D.PROF.get(i['proficiency'], i['proficiency'])])
    if i.get('stealth_disadvantage'):
        w.append(['Heimlichkeit', 'Nachteil'])
    if i.get('weight_kg') is not None:
        w.append(['Gewicht', f"{i['weight_kg']} kg".replace('.', ',')])
    if i.get('price') is not None:
        w.append(['Wert', f"{i['price']} GM"])
    return w


GEG, gesehen_namen = [], set()
for i in FB:
    name = i.get('name') or i.get('page') or i.get('id')
    if name in gesehen_namen:
        continue
    gesehen_namen.add(name)
    typ = D.TYP.get(i.get('type'), i.get('type') or 'Sonstiges')
    e = {'id': slug(name), 'name': name, 'g': gruppe_typ(typ), 's': i.get('rarity') or 'common'}
    e['k'] = ' · '.join(x for x in [typ, D.SELTEN.get(i.get('rarity'), '')] if x)
    if name in ISPR:
        e['i'] = ISPR[name]
    else:
        e['b'] = thumb(i.get('icon_url') or i.get('image_url'), 96)
    e['w'] = werte(i)
    fx = [D.AKTION.get(x, x) for x in (i.get('weapon_actions') or [])]
    if fx:
        e['ak'] = fx
    ps = [p for p in (i.get('weapon_passives') or []) + (i.get('passives') or []) if isinstance(p, str)]
    if ps:
        e['pa'] = ps
    if i.get('special'):
        e['en'] = i['special'] if isinstance(i['special'], str) else ' '.join(map(str, i['special']))
    ft = de(i.get('where_to_find'))
    if not ft and name in JOE_BY:
        ft = de(joe_text(JOE_BY[name][0][2]))
    if ft:
        e['t'] = ft
    pts = punkte_je_item.get(i.get('uid') or name) or []
    if not pts:
        pts = [p for a in AC if a['item'] == name for p in punkte_je_item.get(a['uid'] or a['item'], [])]
    if pts:
        e['p'] = pts
    akte = sorted({D.AKT.get(a['act']) for a in AC if a['item'] == name and a.get('act')} - {None})
    if not akte and name in JOE_BY:
        akte = sorted({D.AKT.get(a, a) for a, g, c in JOE_BY[name]})
    if akte:
        e['a'] = akte
    if i.get('wiki_url'):
        e['wiki'] = i['wiki_url']
    GEG.append(e)

# Joe-Einträge, die frobones nicht kennt (Bücher, Story-Gegenstände, Boni)
for a, g, tip, c in JOE_IT:
    n = c['title']
    if n in gesehen_namen:
        continue
    gesehen_namen.add(n)
    e = {'id': slug(n), 'name': n, 'g': 'sonst', 's': c.get('rarity') or 'common', 'k': ' · '.join(x for x in [D.SELTEN.get(c.get('rarity'), ''), D.AKT.get(a, a)] if x)}
    if n in ISPR:
        e['i'] = ISPR[n]
    e['w'] = [['Seltenheit', D.SELTEN.get(c.get('rarity'), c.get('rarity') or '–')]]
    e['t'] = ort(g) + ': ' + de(joe_text(c))
    e['a'] = [D.AKT.get(a, a)]
    if c.get('link'):
        e['wiki'] = c['link']
    GEG.append(e)
GEG.sort(key=lambda e: (list(D.GRUPPEN_ITEMS).index(e['g']), -D.SELTEN_ORD.index(e['s']) if e['s'] in D.SELTEN_ORD else 0, e['name']))
INDEX.append(kodex('gegenstaende', 'Gegenstände', D.GRUPPEN_ITEMS, GEG, {'sprite': SPR_URL + 'gegenstaende.webp'}))
ITEM_ID = {e['name']: e['id'] for e in GEG}

# ---------------------------------------------------------------- Verbrauchsgüter
VERB, vg = [], {'potions': 'Tränke', 'elixirs': 'Elixiere', 'grenades': 'Wurfgeschosse', 'arrows': 'Pfeile', 'coatings': 'Waffengifte', 'scrolls': 'Schriftrollen'}
for k in vg:
    for x in WP[k]:
        r = (x.get('rarity') or '').lower()
        e = {'id': slug(x['name']), 'name': x['name'], 'g': k, 's': r if r in D.SELTEN_ORD else ('story' if 'story' in r else 'common'),
             'k': ' · '.join(v for v in [vg[k], D.SELTEN.get(r, x.get('rarity') or ''), (x.get('level') or '').replace('Level', 'Grad')] if v)}
        if x['name'] in ISPR:
            e['i'] = ISPR[x['name']]
        else:
            e['b'] = thumb(x.get('icon'), 80)
        e['w'] = [['Art', vg[k]], ['Seltenheit', D.SELTEN.get(r, x.get('rarity') or '–')]] + ([['Zaubergrad', x['level'].replace('Level', 'Grad')]] if x.get('level') else [])
        if x['name'] in JOE_BY:
            a, g, c = JOE_BY[x['name']][0]
            e['t'] = ort(g) + ': ' + de(joe_text(c))
        e['wiki'] = x.get('wikiLink')
        VERB.append(e)
INDEX.append(kodex('verbrauch', 'Tränke & Schriftrollen', vg, VERB, {'sprite': SPR_URL + 'gegenstaende.webp'}))

# ---------------------------------------------------------------- Begleiter & Mietlinge
WPC = {c['name']: c for c in WP['companions']}
BEG = []
for c in COMP['companions']:
    n = c['name']
    akt, wo, kurz = D.BEGLEITER.get(n, ('', '', ''))
    e = {'id': slug(n), 'name': D.BEGLEITER_EN.get(n, n), 'g': 'ursprung' if c.get('role') == 'Origin' else 'begleiter', 'k': kurz}
    bild = WPC.get(n, {}).get('icon')
    if bild:
        e['b'] = thumb(bild, 180)
        e['rund'] = 1
    st = c.get('stats') or {}
    e['w'] = [['Rekrutierung', akt]] + [[D.ATTR[i], str((st.get(k) or {}).get('score', '–'))] for i, k in enumerate(['STR', 'DEX', 'CON', 'INT', 'WIS', 'CHA'])]
    e['t'] = wo
    e['wiki'] = WPC.get(n, {}).get('wikiLink') or f"https://bg3.wiki/wiki/{n.replace(' ', '_')}"
    BEG.append(e)
VOLK = {'Human': 'Mensch', 'Elf': 'Elf', 'Half-Elf': 'Halbelf', 'Halfling': 'Halbling', 'Dwarf': 'Zwerg', 'Gnome': 'Gnom', 'Tiefling': 'Tiefling',
        'Dragonborn': 'Drachengeborener', 'Githyanki': 'Githyanki', 'Drow': 'Drow', 'Half-Orc': 'Halbork'}
KL = {k[1]: k[1] for k in D.KLASSEN}
KL_EN = {'Barbarian': 'Barbar', 'Bard': 'Barde', 'Cleric': 'Kleriker', 'Druid': 'Druide', 'Fighter': 'Kämpfer', 'Monk': 'Mönch', 'Paladin': 'Paladin',
         'Ranger': 'Waldläufer', 'Rogue': 'Schurke', 'Sorcerer': 'Zauberer', 'Warlock': 'Hexenmeister', 'Wizard': 'Magier'}
for h in COMP['hirelings']:
    BEG.append({'id': slug(h['name']), 'name': h['name'], 'g': 'mietling', 'k': f"{VOLK.get(h['race'], h['race'])} · {KL_EN.get(h['class'], h['class'])}",
                'w': [['Volk', VOLK.get(h['race'], h['race'])], ['Klasse', KL_EN.get(h['class'], h['class'])], ['Kosten', '200 GM bei Withers']],
                't': 'Im Lager bei Withers anheuern (ab Akt 1, sobald Withers im Lager ist).'})
INDEX.append(kodex('begleiter', 'Begleiter & Mietlinge', {'ursprung': 'Ursprungsfiguren', 'begleiter': 'Begleiter', 'mietling': 'Mietlinge'}, BEG))

# ---------------------------------------------------------------- Zauber
zdir = ICONS / 'bg3_spell_icons'
vorhanden = {p.name: p for p in zdir.glob('*.webp')} if zdir.is_dir() else {}


def zsym(n):
    kand = [n, re.sub(r'\s*\(.*?\)', '', n), n.split(':')[0], n.replace(':', '')]
    for k in kand:
        f = k.strip().replace(' ', '_').replace('/', '_') + '.webp'
        if f in vorhanden:
            return vorhanden[f]
    return None


zb = [(s['name'], zsym(s['name'])) for s in WP['spells']]
ZSPR = sprite([(n, p) for n, p in zb if p], 'zauber.webp', 56) if vorhanden else {}
ZAU = []
for s in WP['spells']:
    g = slug(s['level'])
    e = {'id': slug(s['name']), 'name': s['name'], 'g': g, 'k': f"{D.GRAD.get(s['level'], s['level'])} · {D.SCHULE.get(s['school'], s['school'])}",
         'w': [['Grad', D.GRAD.get(s['level'], s['level'])], ['Schule', D.SCHULE.get(s['school'], s['school'])]], 'wiki': s.get('wikiLink')}
    if s['name'] in ZSPR:
        e['i'] = ZSPR[s['name']]
    else:
        e['b'] = thumb(s.get('icon'), 80)
    ZAU.append(e)
ZAU.sort(key=lambda e: (list(D.GRAD.values()).index(e['w'][0][1]) if e['w'][0][1] in D.GRAD.values() else 9, e['name']))
INDEX.append(kodex('zauber', 'Zauber', {slug(k): v for k, v in D.GRAD.items()}, ZAU, {'sprite': SPR_URL + 'zauber.webp'}))

# ---------------------------------------------------------------- Kreaturen, Bosse
KRE = []
for c in WP['creatures']:
    t = c['type']['name'] if isinstance(c.get('type'), dict) else (c.get('type') or '')
    KRE.append({'id': slug(c['name']), 'name': c['name'], 'g': slug(t), 'k': D.KREATUR.get(t, t), 'b': thumb(c.get('icon'), 140), 'rund': 1,
                'w': [['Kreaturentyp', D.KREATUR.get(t, t)]], 'wiki': c.get('wikiLink')})
INDEX.append(kodex('kreaturen', 'Kreaturen', {slug(k): v for k, v in D.KREATUR.items()}, KRE))
BOS = [{'id': slug(b['name']), 'name': b['name'], 'g': slug(b['act']), 'k': D.AKT.get(b['act'], b['act']), 'b': thumb(b.get('icon'), 140), 'rund': 1,
        'w': [['Akt', D.AKT.get(b['act'], b['act'])]], 'wiki': b.get('wikiLink')} for b in WP['bosses']]
INDEX.append(kodex('bosse', 'Bosse', {'prologue': 'Prolog', 'act-one': 'Akt 1', 'act-two': 'Akt 2', 'act-three': 'Akt 3'}, BOS))

# ---------------------------------------------------------------- Händler
HAE = []
for h in WP['traders']:
    lo = re.sub(r'\[\d+\]', '', h.get('location') or '').strip()
    l = LOC.get(lo)
    akt = D.AKT.get(l['act']) if l and l.get('act') else ''
    ware = D.WARE.get(re.sub(r'\[\d+\]', '', h.get('goods') or '').strip(), h.get('goods') or '')
    e = {'id': slug(h['name'] + '-' + lo), 'name': h['name'], 'g': slug(akt or 'unbekannt'), 'k': ort(lo) + (' · ' + ware if ware else ''),
         'b': thumb(h.get('icon'), 140), 'rund': 1, 'w': [['Ort', ort(lo)], ['Waren', ware]] + ([['Akt', akt]] if akt else []), 'wiki': h.get('wikiLink')}
    HAE.append(e)
INDEX.append(kodex('haendler', 'Händler', {'akt-1': 'Akt 1', 'akt-2': 'Akt 2', 'akt-3': 'Akt 3', 'unbekannt': 'Sonstige'}, HAE))

# ---------------------------------------------------------------- Orte
ORT = []
for n, l in enumerate(WP['locations']):
    akt = D.AKT.get(l['act']['name'], l['act']['name'])
    ber = D.BEREICH.get((l.get('area') or {}).get('name', ''), '')
    ORT.append({'id': slug(l['name']), 'name': ort(l['name']), 'g': slug(akt), 'k': ' · '.join(x for x in [akt, ber] if x), 'b': thumb(l.get('icon'), 400),
                'breit': 1, 'w': [['Akt', akt], ['Bereich', ber]], 't': D.ORT_TEXT[n], 'en': l['name'], 'wiki': (l.get('link') or {}).get('link') if isinstance(l.get('link'), dict) else None})
INDEX.append(kodex('orte', 'Orte', {'akt-1': 'Akt 1', 'akt-2': 'Akt 2', 'akt-3': 'Akt 3'}, ORT))

# ---------------------------------------------------------------- Permanente Boni
BON = []
for a in PBUFF:
    for b in a['bonuses']:
        akt, wirkung, wie = D.BONI[b['name']]
        e = {'id': slug(b['name']), 'name': b['name'], 'g': slug(akt), 'k': wirkung, 'w': [['Akt', akt]], 't': wie, 'wirkung': wirkung,
             'wiki': 'https://bg3.wiki/wiki/Permanent_character_bonuses'}
        if b['name'] in ISPR:
            e['i'] = ISPR[b['name']]
        BON.append(e)
INDEX.append(kodex('boni', 'Permanente Boni', {'akt-1': 'Akt 1', 'akt-2': 'Akt 2', 'akt-3': 'Akt 3'}, BON, {'sprite': SPR_URL + 'gegenstaende.webp'}))

# ---------------------------------------------------------------- Talente
TAL = [{'id': slug(en), 'name': dn, 'g': 'talent', 'k': txt, 'w': [['Englisch', en]], 't': txt, 'wiki': f"https://bg3.wiki/wiki/{en.replace(' ', '_')}"}
       for en, dn, txt in D.TALENTE]
INDEX.append(kodex('talente', 'Talente', {'talent': 'Talente'}, TAL))
json.dump(INDEX, open(KX / 'index.json', 'w', encoding='utf-8'), ensure_ascii=False)

# ---------------------------------------------------------------- Checkliste (sammeln.json)
KAT = []
FARBEN = {'Act 1': '#7fd38a', 'Act 2': '#b48cff', 'Act 3': '#ffb35c'}
for akt in JOE['children']:
    eintr = []
    for g in akt['children']:
        for c in g.get('children', []):
            if 'children' in c:
                continue
            n = c['title']
            e = {'id': ITEM_ID.get(n, slug(n)), 'name': n, 'region': ort(g['title']),
                 'ort': de(joe_text(c)), 'hinweis': ' · '.join(x for x in [D.SELTEN.get(c.get('rarity'), ''),
                                                                          'empfohlen' if c.get('suggested') else '', 'Auswahl (nur eins)' if c.get('choice') else '',
                                                                          'Herstellung' if c.get('crafting') else ''] if x)}
            if n in ISPR:
                x, y, w, h = ISPR[n]
                e['sprite'] = {'url': SPR_URL + 'gegenstaende.webp', 'x': x, 'y': y, 'w': w, 'h': h, 'px': 44}
            ge = next((q for q in GEG if q['name'] == n), None)
            if joe_text(c) not in UE and ge and ge.get('t'):
                e['ort'] = ge['t']
            xy = joe_xy(c)
            if xy:
                e['ort'] = f'(X: {xy[0]} Y: {xy[1]}) ' + e['ort']
            ge = next((q for q in GEG if q['name'] == n), None)
            if ge and ge.get('p'):
                e['marker'] = True
                e['pos'] = {'k': 'fund'}
            eintr.append(e)
    a = D.AKT.get(akt['title'], akt['title'])
    KAT.append({'id': slug(a), 'name': f'Gegenstände {a}', 'kurz': a[-1], 'farbe': FARBEN.get(akt['title'], '#e0c28a'), 'trophaee': None,
                'quelle': 'joe1817/BG3-Item-Checklist (übersetzt)', 'beschreibung': f'Empfehlenswerte Gegenstände in {a}, nach Gebiet sortiert – mit Spielkoordinaten.',
                'eintraege': eintr})
KAT.append({'id': 'begleiter', 'name': 'Begleiter', 'kurz': 'B', 'farbe': '#7fc8ff', 'trophaee': None, 'quelle': 'eigene Zusammenstellung',
            'beschreibung': 'Alle Begleiter mit Rekrutierungsort.', 'eintraege': [
                {'id': 'b_' + e['id'], 'name': e['name'], 'ort': e.get('t', ''), 'hinweis': e['k'], 'bild': e.get('b'), 'rund': 1}
                for e in BEG if e['g'] != 'mietling']})
KAT.append({'id': 'boni', 'name': 'Permanente Boni', 'kurz': '+', 'farbe': '#ffd76a', 'trophaee': None, 'quelle': 'bg3player (übersetzt)',
            'beschreibung': 'Dauerhafte Verbesserungen für deine Figuren – viele davon sind verpassbar.',
            'eintraege': [{'id': 'p_' + e['id'], 'name': e['name'], 'region': e['w'][0][1], 'ort': e['t'], 'hinweis': e['wirkung'],
                           **({'sprite': {'url': SPR_URL + 'gegenstaende.webp', 'x': e['i'][0], 'y': e['i'][1], 'w': 50, 'h': 50, 'px': 44}} if e.get('i') else {})}
                          for e in BON]})
json.dump({'spiel': 'baldurs_gate_3', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

# ---------------------------------------------------------------- Build-Planer
json.dump({'attribute': D.ATTR, 'fertigkeiten': D.FERT, 'klassen': D.KLASSEN, 'voelker': D.VOELKER, 'hintergruende': D.HINTERGRUENDE,
           'talente': [[dn, txt] for en, dn, txt in D.TALENTE]}, open(OUT / 'regeln.json', 'w', encoding='utf-8'), ensure_ascii=False)

# ---------------------------------------------------------------- Spiel & Trophäen
json.dump(T.SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
TR = []
for n, (name, stufe, besch, tipp, kat, verp, geheim, akt) in enumerate(T.TROPHAEEN):
    e = {'id': f'bg3_{n:02d}', 'psn_id': None, 'name': name, 'stufe': stufe, 'gs': None, 'beschreibung': besch, 'tipp': tipp,
         'kategorie': kat, 'gruppe': 'haupt', 'verpassbar': verp}
    if geheim:
        e['geheim'] = True
    if stufe == 'platin':
        e['nur_ps'] = True
    TR.append(e)
z = collections.Counter(t['stufe'] for t in TR)
json.dump({'spiel': 'baldurs_gate_3', 'psn_suche': "Baldur's Gate 3", 'forum_url': T.FORUM, 'standard_version': 'ps5',
           'zusammenfassung': f"{len(TR)} Trophäen · {z['platin']} Platin · {z['gold']} Gold · {z['silber']} Silber · {z['bronze']} Bronze "
                              f"({sum(t['verpassbar'] for t in TR)} verpassbar) · offline",
           'gruppen': [{'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'}], 'roadmap': T.ROADMAP, 'trophaeen': TR},
          open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

print('Kodex:', ', '.join(f"{k['titel']} {k['anzahl']}" for k in INDEX))
print('Regionen:', len(regionen), '· Items mit Fundpunkten:', sum(1 for e in GEG if e.get('p')), '· Sprite Items', len(ISPR), '· Zauber', len(ZSPR))
print('Trophäen:', len(TR), dict(z))
