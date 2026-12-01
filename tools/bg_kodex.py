"""Baut Kodex (Datenbank) und Gebietsatlas für Baldur's Gate: EE aus einer gespeicherten Kopie von baldursgateee.th.gl.
Aufruf: python3 tools/bg_kodex.py /pfad/zur/kopie   (Ordner mit baldursgateee.th.gl/ und cdn.th.gl/)
Daten: baldursgateee.th.gl (Spieldaten aus Baldur's Gate: EE). Copyright (c) 2026 by: Sascha Pick
"""
import json, re, sys, shutil, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/sf/x')
SITE = SRC / 'baldursgateee.th.gl' / 'de'
CDN = SRC / 'cdn.th.gl' / 'baldurs-gate-ee'
OUT = ROOT / 'content' / 'baldurs_gate'
S = r'("(?:[^"\\]|\\.)*")'


def payload(path):
    s = open(path, encoding='utf-8').read()
    chunks = re.findall(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)</script>', s, re.S)
    return ''.join(json.loads('"' + c + '"') for c in chunks)


def arrays(t, key):
    out = []
    for m in re.finditer('"' + key + '":\\[', t):
        i = m.end() - 1; d = 0
        for j in range(i, len(t)):
            if t[j] == '[': d += 1
            elif t[j] == ']':
                d -= 1
                if d == 0: break
        try: out.append(json.loads(t[i:j + 1]))
        except Exception: pass
    return out

# ------------------------------------------------------------------ Übersetzung der englischen Textbausteine
ERSETZ = [
    (r'^Nothing to pickpocket\.$', 'Nichts zu stehlen.'),
    (r'Pickpocket chance: your Pick Pockets - (\d+)%?', r'Taschendiebstahl: dein Wert minus \1 %'),
    (r'Spawns when a party member comes close \(about a screen away\) while this spot itself is out of sight\.?', 'Erscheint, wenn sich die Gruppe nähert (etwa eine Bildschirmbreite) und der Punkt außer Sicht ist.'),
    (r'Appears through an event in this area, so it is not always there\.', 'Erscheint durch ein Ereignis in diesem Gebiet – nicht immer anwesend.'),
    (r'Respawn: after creatures appeared here, the spot rests for (\d+) game hours \(resting and travel count\) before it can spawn again\.', r'Wiederkehr: danach ruht der Punkt \1 Spielstunden (Rasten und Reisen zählen).'),
    (r'Possible encounter location: this is not a current creature position\.', 'Möglicher Begegnungsort – keine feste Position.'),
    (r'Spawns once: after creatures appeared here, this spot stays empty\.', 'Erscheint nur einmal.'),
    (r'Starts inactive: a story event switches this spawn point on\.', 'Zunächst inaktiv – ein Story-Ereignis aktiviert den Punkt.'),
    (r'Chance each check \(every 6 seconds while you stay near\): (\d+)%\.?', r'Chance je Prüfung (alle 6 Sekunden in der Nähe): \1 %.'),
    (r'Only here (.*?) \(game time\)\.', r'Nur hier \1 Uhr (Spielzeit).'),
    (r'If anyone awake sees you open it, the guards are summoned\.', 'Sieht dich jemand beim Öffnen, werden die Wachen gerufen.'),
    (r'\[How bashing and lockpicking work\]\([^)]*\)', ''),
    (r'Locked \(difficulty (\d+)\)', r'Verschlossen (Schwierigkeit \1)'),
    (r'Lock difficulty (\d+)', r'Schloss-Schwierigkeit \1'),
    (r'Trapped \(detect (\d+) remove (\d+)\)', r'Mit Falle (Entdecken \1, Entschärfen \2)'),
    (r'Detection difficulty', 'Entdecken-Schwierigkeit'), (r'Removal difficulty', 'Entschärfen-Schwierigkeit'),
    (r'^Bash: Strength', 'Aufbrechen: Stärke'), (r'^Pick: Open Locks', 'Knacken: Schlösser öffnen'), (r'\(([\d]+)%, \+(\d+)% per point\)', r'(\1 %, +\2 % je Punkt)'),
    (r'\balways\b', 'immer'), (r'Sells at (\d+)%, buys at (\d+)%', r'Verkauft zu \1 %, kauft zu \2 %'),
    (r'^Level (-?\d+)', r'Stufe \1'), (r'\bHP\b', 'TP'), (r'\bAC\b', 'RK'), (r'THAC0', 'ETW0'), (r'\bXP\b', 'EP'),
    (r'^Armor: ', 'Rüstung: '), (r' · Weapon: ', ' · Waffe: '), (r'^Weapon: ', 'Waffe: '), (r' · Shield: ', ' · Schild: '), (r' · Helmet: ', ' · Helm: '),
    (r'\bnone\b', 'keine'),
    (r'^Best: ', 'Am wirksamsten: '), (r'Slashing', 'Hieb'), (r'Piercing', 'Stich'), (r'Crushing', 'Wucht'), (r'Missile', 'Geschoss'),
    (r'AC Slash', 'RK Hieb'), (r'RK Slash', 'RK Hieb'), (r'\bAC\b', 'RK'), (r'Pierce', 'Stich'), (r'Crush', 'Wucht'), (r'vs all weapons', 'gegen alle Waffen'),
    (r'^Carries: ', 'Trägt: '), (r'\(steal (\d+)\+?\)', r'(stehlen ab \1)'), (r'^Random item \(steal (\d+)\+?\): ', r'Zufallsgegenstand (stehlen ab \1): '),
    (r'\((\d+) or less each\)', r'(je \1 oder weniger)'), (r'Random item', 'Zufallsgegenstand'), (r'(\d+) more\b', r'\1 weitere'), (r'% or less each', ' % oder weniger je Stück'),
    (r'^Immune to ', 'Immun gegen '), (r'^Needs \+(\d+) or better weapons', r'Nur mit Waffen ab +\1 verwundbar'), (r'Resists ', 'Widersteht: '),
    (r'Berserk', 'Berserker'), (r'Charm', 'Bezauberung'), (r'Confusion', 'Verwirrung'), (r'Death Effects', 'Todeseffekte'), (r'Fatigue', 'Ermüdung'),
    (r'Fear', 'Furcht'), (r'Hold', 'Festhalten'), (r'Level Drain', 'Stufenentzug'), (r'Paralysis', 'Lähmung'), (r'Poison', 'Gift'), (r'Sleep', 'Schlaf'),
    (r'Stun', 'Betäubung'), (r'Petrification', 'Versteinerung'), (r'Blindness', 'Blindheit'), (r'Disease', 'Krankheit'), (r'Silence', 'Stille'),
    (r'Magical Cold', 'Magische Kälte'), (r'Magical Fire', 'Magisches Feuer'), (r'\bCold\b', 'Kälte'), (r'\bFire\b', 'Feuer'), (r'\bAcid\b', 'Säure'),
    (r'Electricity', 'Elektrizität'), (r'\bMagic\b', 'Magie'),
    (r'^Quest: ', 'Quest: '), (r'^Here: ', 'Hier: '), (r'^Appear: ', 'Erscheinen: '), (r'When: ', 'Wann: '),
    (r'When the party enters with a reputation below (\d+) \(not while invisible\):', r'Betritt die Gruppe das Gebiet mit Ruf unter \1 (nicht unsichtbar):'),
    (r'When the party enters:', 'Beim Betreten durch die Gruppe:'), (r"After that it can't happen again for (\d+) days \(game time\)\.", r'Danach frühestens wieder nach \1 Tagen (Spielzeit).'),
    (r'<br>', '\n'),
]
ERSETZ = [(re.compile(a, re.M), b) for a, b in ERSETZ]
GEBIET = [
    (r"Baldur's Gate \(Siege of Dragonspear\)", 'Baldurs Tor (SoD)'), (r"Baldur's Gate", 'Baldurs Tor'),
    (r'\(Northwest\)', '(Nordwest)'), (r'\(Northeast\)', '(Nordost)'), (r'\(Southwest\)', '(Südwest)'), (r'\(Southeast\)', '(Südost)'),
    (r'\(North\)', '(Nord)'), (r'\(South\)', '(Süd)'), (r'\(East\)', '(Ost)'), (r'\(West\)', '(West)'), (r'\(Center\)', '(Zentrum)'),
    (r'Wilderness northwest of', 'Wildnis nordwestlich von'), (r'Wilderness northeast of', 'Wildnis nordöstlich von'),
    (r'Wilderness southwest of', 'Wildnis südwestlich von'), (r'Wilderness southeast of', 'Wildnis südöstlich von'),
    (r'Wilderness north of', 'Wildnis nördlich von'), (r'Wilderness south of', 'Wildnis südlich von'), (r'Wilderness east of', 'Wildnis östlich von'),
    (r'Wilderness west of', 'Wildnis westlich von'), (r'\bBuilding\b', 'Gebäude'), (r'\bLevel (\d+)', r'Ebene \1'), (r'\bDungeon\b', 'Verlies'),
    (r'\bCave\b', 'Höhle'), (r'\bArea\b', 'Gebiet'), (r'\bChapter (\d+)', r'Kapitel \1'), (r'\bPrologue\b', 'Prolog'), (r'Travel Ambush', 'Überfall auf Reisen'),
    (r'\bTutorial\b', 'Übung'),
]
GEBIET = [(re.compile(a), b) for a, b in GEBIET]


def de(text):
    if not text: return ''
    lines = []
    for line in str(text).split('\n'):
        for rx, b in ERSETZ: line = rx.sub(b, line)
        lines.append(line)
    return '\n'.join(lines).strip()


def gebiet_de(name):
    for rx, b in GEBIET: name = rx.sub(b, name)
    return name


# ------------------------------------------------------------------ Kodex
GRUPPEN = {
    'items_jewelry': 'Ringe & Amulette', 'items_ammo': 'Munition', 'items_weapons': 'Waffen', 'items_misc': 'Verschiedenes', 'items_clothing': 'Kleidung & Umhänge',
    'items_scrolls': 'Schriftrollen', 'items_books': 'Bücher', 'items_armor': 'Rüstungen', 'items_headgear': 'Helme', 'items_gems': 'Edelsteine', 'items_keys': 'Schlüssel',
    'items_potions': 'Tränke', 'items_shields': 'Schilde', 'items_wands': 'Zauberstäbe',
    **{f'wizard_{i}': f'Magier Grad {i}' for i in range(1, 10)}, **{f'priest_{i}': f'Priester Grad {i}' for i in range(1, 8)}, 'innate_1': 'Angeborene Fähigkeiten',
    'achievements_any': 'Beliebige Kampagne', 'achievements_bg': "Baldur's Gate", 'achievements_sod': 'Siege of Dragonspear',
    'rules_locks': 'Schlösser', 'rules_thievery': 'Diebeskunst', 'rules_combat': 'Kampf', 'rules_xp': 'Erfahrung & Stufen', 'rules_reputation': 'Ruf', 'rules_lessons': 'Lektionen in Kerzenburg',
    'treasure_random': 'Zufallsschätze', 'damage_elements': 'Elementarschaden', 'damage_weapons': 'Waffenschaden',
}
KLASSEN_DE = {'Fighter': 'Kämpfer', 'Paladin': 'Paladin', 'Ranger': 'Waldläufer', 'Cleric': 'Kleriker', 'Druid': 'Druide', 'Mage': 'Magier', 'Thief': 'Dieb', 'Bard': 'Barde',
              'Wizard': 'Magier', 'Priest': 'Priester', 'Scribed from a scroll': 'aus Schriftrolle erlernbar', 'Quarterstaff': 'Kampfstab', 'Yes': 'Ja',
              'Abjuration': 'Bannmagie', 'Conjuration': 'Beschwörung', 'Divination': 'Erkenntnis', 'Enchantment': 'Verzauberung', 'Illusion': 'Illusion',
              'Invocation': 'Hervorrufung', 'Necromancy': 'Nekromantie', 'Alteration': 'Veränderung', 'Transmutation': 'Verwandlung',
              'Enchanters': 'nicht für Verzauberer', 'Diviners': 'nicht für Erkenntnismagier', 'Illusionists': 'nicht für Illusionisten', 'Necromancers': 'nicht für Nekromanten',
              'Conjurers': 'nicht für Beschwörer', 'Abjurers': 'nicht für Bannmagier', 'Transmuters': 'nicht für Verwandlungsmagier', 'Invokers': 'nicht für Hervorrufer',
              'Monk': 'Mönch', 'Sorcerer': 'Hexenmeister', 'Shaman': 'Schamane', 'No': 'Nein', 'Aufgabe': 'Aufgabe'}
BEHAELTER = {'Crate': 'Kiste', 'Barrel': 'Fass', 'Bag': 'Beutel', 'Drawer': 'Schublade', 'Table': 'Tisch', 'Shelf': 'Regal', 'Chest': 'Truhe', 'Cabinet': 'Schrank',
             'Bookcase': 'Bücherregal', 'Bookshelf': 'Bücherregal', 'Wardrobe': 'Kleiderschrank', 'Desk': 'Schreibtisch', 'Pile': 'Haufen', 'Body': 'Leiche', 'Corpse': 'Leiche',
             'Sack': 'Sack', 'Box': 'Kasten', 'Locked': 'verschlossen', 'Trapped': 'mit Falle', 'Container': 'Behälter', 'Rubble': 'Schutt', 'Rock': 'Felsen', 'Rocks': 'Felsen',
             'Tree': 'Baum', 'Statue': 'Statue', 'Altar': 'Altar', 'Bed': 'Bett', 'Dresser': 'Kommode', 'Coffin': 'Sarg', 'Urn': 'Urne', 'Bones': 'Knochen', 'Bush': 'Busch',
             'Nest': 'Nest', 'Hole': 'Loch', 'Stump': 'Baumstumpf', 'Pot': 'Topf', 'Vase': 'Vase', 'Basket': 'Korb', 'Trunk': 'Truhe', 'Footlocker': 'Fußkiste', 'Armoire': 'Schrank',
             'Rack': 'Ständer', 'Weapon Rack': 'Waffenständer', 'Armor Rack': 'Rüstungsständer', 'Sarcophagus': 'Sarkophag', 'Tomb': 'Grab', 'Grave': 'Grab', 'Pedestal': 'Sockel', 'Hidden Cache': 'Verstecktes Lager', 'Spellbook': 'Zauberbuch'}
def behaelter(n):
    return re.sub(r"[A-Za-z][A-Za-z ]*[A-Za-z]|[A-Za-z]", lambda m: BEHAELTER.get(m.group(0), m.group(0)), n)
def schatz(n):
    for a, b in [('Random Ammunition', 'Zufällige Munition'), ('Random Gem', 'Zufälliger Edelstein'), ('Random Treasure', 'Zufallsschatz'), ('Random Potion', 'Zufälliger Trank'),
                 ('Random Scroll', 'Zufällige Schriftrolle'), ('Random Jewelry', 'Zufälliger Schmuck'), ('Random Weapon', 'Zufällige Waffe'), ('Random Armor', 'Zufällige Rüstung'),
                 ('Random Ring', 'Zufälliger Ring'), ('Random Wand', 'Zufälliger Zauberstab'), ('Random Item', 'Zufälliger Gegenstand'), ('Random Book', 'Zufälliges Buch'), ('Random', 'Zufällig')]:
        n = n.replace(a, b)
    return n
KODEX = [('inventory', 'gegenstaende', 'Gegenstände'), ('spells', 'zauber', 'Zauber'), ('bestiary', 'bestiarium', 'Bestiarium'), ('characters', 'charaktere', 'Charaktere'),
         ('quests', 'quests', 'Quests'), ('stores', 'haendler', 'Händler'), ('achievements', 'erfolge', 'Erfolge'), ('treasure', 'schaetze', 'Zufallsschätze')]


def kodex():
    (OUT / 'kodex').mkdir(parents=True, exist_ok=True)
    index = []
    for src, ziel, titel in KODEX:
        t = payload(SITE / 'db' / src / 'index.html')
        items = max(arrays(t, 'items'), key=len)
        groups = {}
        for m in re.finditer(r'"([a-z0-9_]+)":\{"label":' + S, t):
            groups[m.group(1)] = GRUPPEN.get(m.group(1), json.loads(m.group(2)))
        out = []
        for it in items:
            txt = it.get('text') or ''
            if txt.startswith('$'): txt = ''
            parts = [KLASSEN_DE.get(p.strip(), p.strip()) for p in txt.split('·')] if txt else []
            if src == 'inventory' and len(parts) == 1 and ',' in parts[0]:
                parts = [', '.join(KLASSEN_DE.get(x.strip(), x.strip()) for x in parts[0].split(','))]
            ic = it.get('icon') or {}
            name = it['name']
            if src == 'stores': name = gebiet_de(name)
            if src == 'treasure': name = schatz(name)
            parts = [re.sub(r'Dein Taschendiebstahlwert minus (\d+), in %', r'Taschendiebstahl −\1 %', p) for p in parts]
            out.append({'id': it['id'], 'name': name, 'g': it.get('groupId'), 'info': parts,
                        'i': [ic.get('x'), ic.get('y'), ic.get('width'), ic.get('height')] if ic.get('url') == 'icons.webp' else None})
        used = [g for g in dict.fromkeys(o['g'] for o in out)]
        (OUT / 'kodex' / f'{ziel}.json').write_text(json.dumps({'titel': titel, 'gruppen': {g: groups.get(g, GRUPPEN.get(g, g)) for g in used}, 'eintraege': out}, ensure_ascii=False, separators=(',', ':')), 'utf-8')
        index.append({'id': ziel, 'titel': titel, 'anzahl': len(out)})
        print(titel, len(out))
    (OUT / 'kodex' / 'index.json').write_text(json.dumps(index, ensure_ascii=False), 'utf-8')


# ------------------------------------------------------------------ Atlas
TYP = {'companion': 'Begleiter', 'store': 'Händler', 'inn': 'Wirtshaus', 'tavern': 'Schenke', 'temple': 'Tempel', 'ground_item': 'Am Boden', 'container': 'Behälter',
       'npc': 'Personen', 'townsfolk': 'Bürger', 'map_note': 'Ortsnotizen', 'exit': 'Ausgänge', 'travel_ambush': 'Überfälle'}


def atlas():
    t = payload(next((SITE / 'maps').glob('Beregost/index.html')))
    refs = {m.group(1): json.loads(m.group(2)) for m in re.finditer(r'"(@[a-z0-9]{4,8})":' + S, t)}
    R = lambda v: refs.get(v, v) if isinstance(v, str) and v.startswith('@') else v
    mk = {}
    for m in re.finditer(r'"([a-z_]+)@([A-Z]{2}\d{4})_(\d+):(\d+)(_desc)?":' + S, t):
        typ, area, x, y, d, val = m.groups()
        e = mk.setdefault((typ, area, int(x), int(y)), {})
        e['d' if d else 'n'] = R(json.loads(val))
    areas = {m.group(1): gebiet_de(R(json.loads(m.group(2)))) for m in re.finditer(r'"([A-Z]{2}\d{4})":' + S, t)}
    vorschau = OUT / 'gebiete'; vorschau.mkdir(parents=True, exist_ok=True)
    per = {}
    for (typ, area, x, y), v in sorted(mk.items(), key=lambda k: (k[0][1], k[0][0], k[0][3], k[0][2])):
        if typ == 'townsfolk' and not v.get('d', '').strip(): continue
        n = gebiet_de(v.get('n', '')) if typ == 'exit' else (behaelter(v.get('n', '')) if typ == 'container' else v.get('n', ''))
        if n.startswith('→ '): n = '→ ' + gebiet_de(n[2:])
        per.setdefault(area, []).append([typ, n, de(v.get('d', '')), x, y])
    liste = []
    for code, name in sorted(areas.items()):
        prev = CDN / 'map-tiles' / code / 'preview.webp'
        if prev.exists(): shutil.copy(prev, vorschau / f'{code}.webp')
        region = name.split(':')[0].strip()
        liste.append({'code': code, 'name': name, 'region': region, 'bild': prev.exists(), 'sod': code.startswith('BD'), 'm': per.get(code, [])})
    (OUT / 'atlas.json').write_text(json.dumps({'typen': TYP, 'gebiete': liste}, ensure_ascii=False, separators=(',', ':')), 'utf-8')
    print('Atlas:', len(liste), 'Gebiete,', sum(len(a['m']) for a in liste), 'Einträge')


if __name__ == '__main__':
    shutil.copy(next(CDN.glob('icons/icons.*.webp')), OUT / 'icons.webp')
    kodex(); atlas()
