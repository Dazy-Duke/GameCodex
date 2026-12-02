"""Sacred 2 Remaster – Unique-Kodex aus einer SiteForge-Kopie der SacredWiki (Uniques Database, CC BY-NC-SA).

Aufruf: S2FD=/pfad/zur/kopie python3 tools/sacred2_kodex.py
Ergebnis: content/sacred2/kodex/{index,alle,klassen,quest}.json und content/sacred2/kodex/bilder/
Werte stehen im Wiki als Tooltip-Bild (englisch) – sie werden als Bild übernommen, Zusatzangaben übersetzt.
Copyright (c) 2026 by: Sascha Pick
"""
import json, os, pathlib, re, shutil
from bs4 import BeautifulSoup, NavigableString

HIER = pathlib.Path(__file__).resolve().parent
FD = pathlib.Path(os.environ.get('S2FD', '/home/claude/s2fd')) / 'www.sacredwiki.org' / 'index.php'
OUT = HIER.parent / 'content' / 'sacred2' / 'kodex'
BILD = OUT / 'bilder'
if BILD.exists():
    shutil.rmtree(BILD)
BILD.mkdir(parents=True)

ATTR = {'Strength': 'Stärke', 'Dexterity': 'Geschick', 'Intelligence': 'Intelligenz', 'Willpower': 'Willenskraft', 'Vitality': 'Vitalität', 'Stamina': 'Ausdauer', 'Physique': 'Körperkraft'}
SKILL = {'Sword Weapons': 'Schwertwaffen', 'Armor Lore': 'Rüstungskunde', 'Polearms': 'Stangenwaffen', 'Daggers': 'Dolche', 'Shield Lore': 'Schildkunde',
         'Bows': 'Bögen', 'Ranged Combat': 'Fernkampf', 'Hafted Weapons': 'Stumpfe Waffen', 'Dual Wielding': 'Zweihandkampf', 'Staff Lore': 'Stabkunde',
         'Blade Weapons': 'Klingenwaffen', 'Ranged Weapons': 'Fernkampfwaffen', 'Pole Arms': 'Stangenwaffen', 'Magic Staffs': 'Magische Stäbe', 'Sword Weapons Guide': 'Schwertwaffen', 'Mounted Combat': 'Reitkunst', 'Constitution': 'Konstitution', 'Tactics Lore': 'Taktikkunde'}
KLASSEN = [('hochelfe', 'Hochelfe', 'Sacred_2_High_Elf_Uniques'), ('inquisitor', 'Inquisitor', 'Sacred_2_Inquisitor_Uniques'),
           ('tempelwaechter', 'Tempelwächter', 'Sacred_2_Temple_Guardian_Uniques'), ('schattenkrieger', 'Schattenkrieger', 'Sacred_2_Shadow_Warrior_Uniques'),
           ('seraphim', 'Seraphim', 'Sacred_2_Seraphim_Uniques'), ('dryade', 'Dryade', 'Sacred_2_Dryad_Uniques'), ('drachenmagier', 'Drachenmagier', 'Sacred_2_Dragon_Mage_Uniques')]
TYPEN = [('stäbe', 'Stäbe & Zauberstäbe', 'Sacred_2_All_Class_Unique_Staffs_and_Wands'), ('fern', 'Fernkampf', 'Sacred_2_All_Class_Unique_Ranged'),
         ('schwert1', 'Schwerter (einhändig)', 'Sacred_2_All_Class_Unique_Swords_(One-Handed)'), ('stumpf1', 'Stumpfe Waffen (einhändig)', 'Sacred_2_All_Class_Unique_Hafted_(One-Handed)'),
         ('schwert2', 'Schwerter (zweihändig)', 'Sacred_2_All_Class_Unique_Swords_(Two-Handed)'), ('stange', 'Stangenwaffen', 'Sacred_2_All_Class_Unique_Polearms'),
         ('dolche', 'Dolche & Klingen', 'Sacred_2_All_Class_Unique_Blades'), ('schilde', 'Schilde', 'Sacred_2_All_Class_Unique_Shields'),
         ('ringe', 'Ringe', 'Sacred_2_All_Class_Unique_Rings'), ('amulette', 'Amulette', 'Sacred_2_All_Class_Unique_Amulets')]
GRUPPE_DE = {'Armor': 'Rüstung', 'Armour': 'Rüstung', 'Weapons': 'Waffen', 'Weapon': 'Waffen', 'Shields': 'Schilde', 'Shield': 'Schilde', 'Jewelry': 'Schmuck',
             'Rings': 'Ringe', 'Swords': 'Schwerter', 'Polearms': 'Stangenwaffen', 'Amulets': 'Amulette', 'Helmets': 'Helme', 'Relics': 'Relikte', 'Other': 'Sonstiges', 'Items': 'Gegenstände'}


def slug(s):
    s = s.lower().replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')
    return re.sub(r'[^a-z0-9]+', '_', s.lower()).strip('_')[:40]


def txt(el):
    return re.sub(r'\s+', ' ', el.get_text(' ', strip=True)).strip()


def meta(t):
    out = []
    for m in re.finditer(r'Spawns every (\d+) levels?', t):
        out.append(('Stufen-Intervall', f'erscheint alle {m.group(1)} Stufen'))
    if re.search(r'\b1-handed', t):
        out.append(('Handhabung', 'einhändig'))
    if re.search(r'\b2-handed', t):
        out.append(('Handhabung', 'zweihändig'))
    for m in re.finditer(r'Base damage modified by (\w+) attribute', t):
        out.append(('Grundschaden skaliert mit', ATTR.get(m.group(1), m.group(1))))
    sk = [SKILL.get(m.group(1).strip(), m.group(1).strip()) for m in re.finditer(r'Affected by ([A-Z][\w ]+?) Skill', t)]
    if sk:
        out.append(('Beeinflusst durch Fertigkeit', ' / '.join(sk)))
    if 'Requires this skill to fully unlock' in t:
        out.append(('Hinweis', 'Diese Fertigkeit wird gebraucht, um alle Boni freizuschalten'))
    if 'Requires one of these skills' in t:
        out.append(('Hinweis', 'Eine dieser Fertigkeiten wird gebraucht, um alle Boni freizuschalten'))
    return out


def bild(src, base, sid):
    p = os.path.normpath(os.path.join(base, src))
    if not os.path.exists(p) or os.path.getsize(p) < 500:
        return None
    ext = os.path.splitext(p)[1].lower() or '.jpg'
    ziel = BILD / (sid + ext)
    if not ziel.exists():
        shutil.copyfile(p, ziel)
    return f'/inhalt/sacred2/kodex/bilder/{ziel.name}'


def parse(seite, gruppe_fix=None, ids=None):
    f = FD / seite / 'index.html'
    base = str(f.parent)
    po = BeautifulSoup(f.read_text('utf-8', 'ignore'), 'lxml').select_one('.mw-parser-output')
    gruppenmodus = any(txt(h) in GRUPPE_DE or txt(h) == 'See Also' for h in po.find_all('h2'))
    items, cur, grp = [], None, gruppe_fix or ''
    for el in po.children:
        if isinstance(el, NavigableString) or not getattr(el, 'name', None):
            continue
        if el.name == 'h2' and gruppenmodus and not gruppe_fix:
            grp = GRUPPE_DE.get(txt(el), txt(el)); cur = None; continue
        if el.name in (('h3',) if gruppenmodus else ('h2', 'h3')):
            name = txt(el).replace('[edit]', '').strip()
            if name in ('Contents', 'See also', 'See Also', 'Notes'):
                cur = None; continue
            cur = {'name': name, 'g': slug(grp or 'alle'), 'k': grp, 'w': [], 'bilder': [], 'notiz': []}
            items.append(cur); continue
        if cur is None:
            continue
        t = txt(el)
        for im in el.find_all('img'):
            s = im.get('src', '')
            if 'bbicons' in s or 'Cmpatchrequired' in s or 'logo' in s.lower():
                continue
            cur['bilder'].append((s, int(im.get('width') or 0)))
        if 'Community Patch' in t or 'Cmpatchrequired' in str(el):
            cur['cm'] = True
        m = re.search(r'Associated Quest:\s*(.+)', t)
        if m:
            q = re.sub(r'\(final phase of the (.+?) chain quest\)', r'(letzte Phase der Quest-Kette „\1“)', m.group(1))
            cur['w'].append(('Zugehörige Quest', q))
        cur['w'] += meta(t)
        n = re.search(r"part of the set (.+?) but was not added to the set until the release of Ice and Blood", t)
        if n:
            cur['notiz'].append(f'Gehört eigentlich zum Set „{n.group(1).strip()}“, wurde aber erst mit „Ice & Blood“ ins Set aufgenommen – im Grundspiel erscheint es als einzelnes Unique.')
    out = []
    for it in items:
        sid = slug(it['name'])
        while sid in ids:
            sid = (sid + '_2')[:40]
        ids.add(sid)
        stats = [b for b in it['bilder'] if 'stat' in b[0].lower() or b[1] >= 400]
        rest = [b for b in it['bilder'] if b not in stats]
        e = {'id': sid, 'name': it['name'], 'g': it['g'], 'k': it['k'], 'w': list(dict.fromkeys(it['w']))}
        if rest:
            b = bild(rest[0][0], base, 'p_' + sid)
            if b: e['b'] = b
        st = [bild(s[0], base, f's_{sid}_{i}') for i, s in enumerate(stats[:7])]
        st = [s for s in st if s]
        if st:
            e['s'] = st
            if 'b' not in e: e['b'] = st[0]
        if it['notiz']:
            e['n'] = it['notiz'][:3]
        if it.get('cm'):
            e['cm'] = 1
        e['wiki'] = 'https://www.sacredwiki.org/index.php/' + seite.replace('Sacred_2_', 'Sacred_2:', 1) + '#' + it['name'].replace(' ', '_')
        out.append(e)
    return out


IDS = set()
alle = []
for gid, gname, seite in TYPEN:
    for e in parse(seite, gname, IDS):
        e['g'], e['k'] = gid, gname
        alle.append(e)
quest = parse('Sacred_2_All_Class_Unique_Quest_Items', 'Quest-Uniques', IDS)
for e in quest:
    e['g'], e['k'] = 'quest', 'Quest-Uniques'
klassen = []
for kid, kname, seite in KLASSEN:
    for e in parse(seite, None, IDS):
        e['g'] = kid + '_' + e['g']
        e['k'] = kname + (' · ' + e['k'] if e['k'] else '')
        klassen.append(e)


def gruppen(ein):
    g = {}
    for e in ein:
        g.setdefault(e['g'], e['k'])
    return g


Q = 'Daten und Bilder: SacredWiki (sacredwiki.org, „Uniques Database“, CC BY-NC-SA). Werte-Tooltips englisch, Stand Sacred 2 (Original/Community Patch) – im Remaster können Werte abweichen.'
for name, titel, ein in [('alle', 'Uniques für alle Klassen', alle), ('klassen', 'Klassen-Uniques', klassen), ('quest', 'Quest-Uniques', quest)]:
    json.dump({'titel': titel, 'gruppen': gruppen(ein), 'quelle': Q, 'eintraege': ein}, open(OUT / f'{name}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump({'kategorien': [{'id': 'alle', 'titel': 'Alle Klassen', 'anzahl': len(alle)}, {'id': 'klassen', 'titel': 'Klassen-Uniques', 'anzahl': len(klassen)},
                          {'id': 'quest', 'titel': 'Quest-Uniques', 'anzahl': len(quest)}]}, open(OUT / 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
mb = sum(p.stat().st_size for p in BILD.iterdir()) / 1e6
print(f'alle {len(alle)} · klassen {len(klassen)} · quest {len(quest)} · ohne Bild {sum(1 for e in alle + klassen + quest if "b" not in e)} · Bilder {mb:.1f} MB')
print(gruppen(klassen))
