"""Regeltabellen für Baldur's Gate: Enhanced Edition (Werkzeuge-Seite) → content/baldurs_gate/regeln.json
Grundlage: AD&D-2E-Regeln, wie sie Baldur's Gate: EE umsetzt. Stärke- und Ruftabelle sowie die Schwächen-Tabelle
nach baldursgateee.th.gl (Spieldaten). Alles andere aus den bekannten Spielregeln zusammengestellt – ohne Gewähr.
Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib, csv
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'content' / 'baldurs_gate' / 'regeln.json'

# ------------------------------------------------------------------ Attribute
STR = [  # Wert, Treffer, Schaden, Türen öffnen, Traglast (lb)
    ('1', -5, -4, 1, 1), ('2', -3, -2, 2, 3), ('3', -3, -1, 3, 5), ('4', -2, -1, 4, 15), ('5', -2, -1, 5, 15), ('6', -1, 0, 6, 30),
    ('7', -1, 0, 7, 30), ('8', 0, 0, 8, 50), ('9', 0, 0, 9, 50), ('10', 0, 0, 10, 70), ('11', 0, 0, 11, 70), ('12', 0, 0, 12, 90),
    ('13', 0, 0, 13, 90), ('14', 0, 0, 14, 120), ('15', 0, 0, 15, 120), ('16', 0, 1, 16, 150), ('17', 1, 1, 18, 170), ('18', 1, 2, 20, 200),
    ('18/01–50', 1, 3, 25, 220), ('18/51–75', 2, 3, 30, 250), ('18/76–90', 2, 4, 35, 280), ('18/91–99', 2, 5, 40, 320), ('18/00', 3, 6, 45, 400),
    ('19', 3, 7, 50, 500), ('20', 3, 8, 55, 600), ('21', 4, 9, 60, 700), ('22', 4, 10, 65, 800), ('23', 5, 11, 70, 1000), ('24', 6, 12, 75, 1200), ('25', 7, 14, 80, 1600),
]
DEX_FERN = {1: -6, 2: -4, 3: -3, 4: -2, 5: -1, 16: 1, 17: 2, 18: 2, 19: 3, 20: 3, 21: 4, 22: 4, 23: 4, 24: 5, 25: 5}
DEX_RK = {1: 5, 2: 5, 3: 4, 4: 3, 5: 2, 6: 1, 15: -1, 16: -2, 17: -3, 18: -4, 19: -4, 20: -4, 21: -5, 22: -5, 23: -5, 24: -6, 25: -6}
CON_TP = {1: -3, 2: -2, 3: -2, 4: -1, 5: -1, 6: -1, 15: 1, 16: 2}
CON_KR = {17: 3, 18: 4, 19: 5, 20: 5, 21: 6, 22: 6, 23: 6, 24: 7, 25: 7}
INT = {9: (4, 35, 6), 10: (5, 40, 7), 11: (5, 45, 7), 12: (6, 50, 7), 13: (6, 55, 9), 14: (7, 60, 9), 15: (7, 65, 11), 16: (8, 70, 11),
       17: (8, 75, 14), 18: (9, 85, 18), 19: (9, 95, 'alle'), 20: (9, 96, 'alle'), 21: (9, 97, 'alle'), 22: (9, 98, 'alle'), 23: (9, 99, 'alle'), 24: (9, 100, 'alle'), 25: (9, 100, 'alle')}
WIS_BONUS = {13: '1×1', 14: '1×1', 15: '1×2', 16: '1×2', 17: '1×3', 18: '1×4', 19: '1×1, 1×3', 20: '1×2, 1×4', 21: '1×3, 1×5', 22: '1×4, 1×5', 23: '1×1, 1×6', 24: '1×5, 1×6', 25: '1×6, 1×7'}
CHA_REAKT = {1: -7, 2: -6, 3: -5, 4: -4, 5: -3, 6: -2, 7: -1, 13: 1, 14: 2, 15: 3, 16: 5, 17: 6, 18: 7, 19: 8, 20: 9, 21: 10, 22: 11, 23: 12, 24: 13, 25: 14}

def sg(v): return ('+' if v > 0 else '') + str(v) if isinstance(v, int) else v
attribute = [
    {'id': 'str', 'name': 'Stärke', 'kurz': 'ST', 'spalten': ['Wert', 'Trefferwurf', 'Schaden', 'Türen öffnen', 'Traglast'],
     'zeilen': [[w, sg(a), sg(b), c, f'{d:,} lb'.replace(',', '.')] for w, a, b, c, d in STR],
     'hinweis': '18/xx („außergewöhnliche Stärke“) gibt es nur für Krieger-Klassen.'},
    {'id': 'dex', 'name': 'Geschicklichkeit', 'kurz': 'GE', 'spalten': ['Wert', 'Fernkampf-Trefferwurf', 'Rüstungsklasse'],
     'zeilen': [[str(v), sg(DEX_FERN.get(v, 0)), sg(DEX_RK.get(v, 0))] for v in range(1, 26)],
     'hinweis': 'Negative RK-Werte verbessern die Rüstungsklasse (kleiner ist besser).'},
    {'id': 'con', 'name': 'Konstitution', 'kurz': 'KO', 'spalten': ['Wert', 'TP-Bonus je Stufe', 'TP-Bonus Krieger'],
     'zeilen': [[str(v), sg(CON_TP.get(v, 2 if v >= 17 else 0)), sg(CON_KR.get(v, CON_TP.get(v, 2 if v >= 17 else 0)))] for v in range(1, 26)],
     'hinweis': 'Krieger-Klassen (Kämpfer, Paladin, Waldläufer) erhalten ab 17 einen höheren Bonus. Der Bonus gilt bis Stufe 9 bzw. 10.'},
    {'id': 'int', 'name': 'Intelligenz', 'kurz': 'IN', 'spalten': ['Wert', 'Max. Zaubergrad', 'Lernchance', 'Max. Zauber je Grad'],
     'zeilen': [[str(v)] + ([str(INT[v][0]), f'{INT[v][1]} %', str(INT[v][2])] if v in INT else ['–', '–', '–']) for v in range(3, 26)],
     'hinweis': 'Magier brauchen mindestens 9. Die Lernchance gilt beim Abschreiben von Schriftrollen.'},
    {'id': 'wis', 'name': 'Weisheit', 'kurz': 'WE', 'spalten': ['Wert', 'Bonus-Priesterzauber (Anzahl × Grad)'],
     'zeilen': [[str(v), WIS_BONUS.get(v, '–')] for v in range(3, 26)],
     'hinweis': 'Boni sind kumulativ: Bei 18 erhältst du die Boni von 13 bis 18 zusammen.'},
    {'id': 'cha', 'name': 'Charisma', 'kurz': 'CH', 'spalten': ['Wert', 'Reaktionsanpassung'],
     'zeilen': [[str(v), sg(CHA_REAKT.get(v, 0))] for v in range(1, 26)],
     'hinweis': 'Charisma und Ruf bestimmen zusammen die Händlerpreise und Reaktionen von NSCs.'},
]
ruf = {
    'spalten': ['Ruf', 'Preisfaktor', 'Soziale Reaktion', 'Gute Gefährten', 'Neutrale Gefährten', 'Böse Gefährten', 'Tempelspende'],
    'zeilen': [
        ['1', '985 %', '−2', 'gehen', 'gehen', 'bleiben', '1.500 → +1'], ['2', '985 %', '−1', 'gehen', 'bleiben', 'bleiben', '1.200 → +1'],
        ['3', '185 %', '0', 'bleiben', 'bleiben', 'bleiben', '1.000 → +1'], ['4', '135 %', '+1', 'bleiben', 'bleiben', 'bleiben', '600 → +1'],
        ['5', '125 %', '+2', 'bleiben', 'bleiben', 'bleiben', '500 → +1'], ['6', '115 %', '+3', 'bleiben', 'bleiben', 'bleiben', '300 → +1'],
        ['7', '105 %', '+4', 'bleiben', 'bleiben', 'bleiben', '150 → +1'], ['8', '105 %', '+5', 'bleiben', 'bleiben', 'bleiben', '100 → +1'],
        ['9', '95 %', '+5', 'bleiben', 'bleiben', 'bleiben', '200 → +1'], ['10', '85 %', '+5', 'bleiben', 'bleiben', 'bleiben', '300 → +1'],
        ['11', '85 %', '+5', 'bleiben', 'bleiben', 'bleiben', '500 → +1'], ['12', '85 %', '+5', 'bleiben', 'bleiben', 'bleiben', '800 → +1'],
        ['13', '85 %', '+5', 'bleiben', 'bleiben', 'bleiben', '1.000 → +1'], ['14', '85 %', '+6', 'bleiben', 'bleiben', 'bleiben', '1.500 → +1'],
        ['15', '80 %', '+6', 'bleiben', 'bleiben', 'bleiben', '2.000 → +1'], ['16', '75 %', '+7', 'bleiben', 'bleiben', 'bleiben', '2.500 → +1'],
        ['17', '70 %', '+7', 'bleiben', 'bleiben', 'bleiben', '5.000 → +1'], ['18', '65 %', '+8', 'bleiben', 'bleiben', 'bleiben', 'kein Gewinn'],
        ['19', '60 %', '+8', 'bleiben', 'bleiben', 'gehen', 'kein Gewinn'], ['20', '55 %', '+9', 'bleiben', 'bleiben', 'gehen', 'kein Gewinn'],
    ],
    'hinweis': 'Werte bei Charisma 18; Ruf und Charisma werden in Prozentpunkten addiert. „gehen“ = Gefährten dieser Gesinnung verlassen die Gruppe bei diesem Ruf. Einzelne Gefährten haben eigene Skript-Ausnahmen. Ab Ruf 17 gibt es die Trophäe „Hero“, bei Ruf 4 „Villain“; Paladine und Waldläufer fallen unter Ruf 7.',
}

# ------------------------------------------------------------------ Klassen
XP = {
    'kaempfer': [0, 2000, 4000, 8000, 16000, 32000, 64000, 125000, 250000, 500000, 750000, 1000000, 1250000, 1500000, 1750000, 2000000, 2250000, 2500000, 2750000, 3000000],
    'paladin': [0, 2250, 4500, 9000, 18000, 36000, 75000, 150000, 300000, 600000, 900000, 1200000, 1500000, 1800000, 2100000, 2400000, 2700000, 3000000, 3300000, 3600000],
    'kleriker': [0, 1500, 3000, 6000, 13000, 27500, 55000, 110000, 225000, 450000, 675000, 900000, 1125000, 1350000, 1575000, 1800000, 2025000, 2250000, 2475000, 2700000],
    'druide': [0, 2000, 4000, 7500, 12500, 20000, 35000, 60000, 90000, 125000, 200000, 300000, 750000, 1500000, 3000000, 3500000, 4000000, 4500000, 5000000, 5500000],
    'magier': [0, 2500, 5000, 10000, 20000, 40000, 60000, 90000, 135000, 250000, 375000, 750000, 1125000, 1500000, 1875000, 2250000, 2625000, 3000000, 3375000, 3750000],
    'dieb': [0, 1250, 2500, 5000, 10000, 20000, 40000, 70000, 110000, 160000, 220000, 440000, 660000, 880000, 1100000, 1320000, 1540000, 1760000, 1980000, 2200000],
}
KLASSEN = [
    {'id': 'kaempfer', 'name': 'Kämpfer', 'gruppe': 'krieger', 'xp': 'kaempfer', 'tw': 'W10', 'min': {'str': 9}, 'prim': ['str']},
    {'id': 'paladin', 'name': 'Paladin', 'gruppe': 'krieger', 'xp': 'paladin', 'tw': 'W10', 'min': {'str': 12, 'con': 9, 'wis': 13, 'cha': 17}, 'prim': ['str', 'cha'], 'gesinnung': 'nur rechtschaffen gut'},
    {'id': 'waldlaeufer', 'name': 'Waldläufer', 'gruppe': 'krieger', 'xp': 'paladin', 'tw': 'W10', 'min': {'str': 13, 'dex': 13, 'con': 14, 'wis': 14}, 'prim': ['str', 'dex', 'wis'], 'gesinnung': 'nur gut'},
    {'id': 'kleriker', 'name': 'Kleriker', 'gruppe': 'priester', 'xp': 'kleriker', 'tw': 'W8', 'min': {'wis': 9}, 'prim': ['wis']},
    {'id': 'druide', 'name': 'Druide', 'gruppe': 'priester', 'xp': 'druide', 'tw': 'W8', 'min': {'wis': 12, 'cha': 15}, 'prim': ['wis', 'cha'], 'gesinnung': 'nur wahrhaft neutral'},
    {'id': 'schamane', 'name': 'Schamane', 'gruppe': 'priester', 'xp': None, 'tw': 'W8', 'min': {'wis': 9}, 'prim': ['wis'], 'gesinnung': 'nur neutral (beliebige Achse)'},
    {'id': 'magier', 'name': 'Magier', 'gruppe': 'magier', 'xp': 'magier', 'tw': 'W4', 'min': {'int': 9}, 'prim': ['int']},
    {'id': 'hexenmeister', 'name': 'Hexenmeister', 'gruppe': 'magier', 'xp': 'magier', 'tw': 'W4', 'min': {'cha': 9}, 'prim': ['cha']},
    {'id': 'dieb', 'name': 'Dieb', 'gruppe': 'schurke', 'xp': 'dieb', 'tw': 'W6', 'min': {'dex': 9}, 'prim': ['dex'], 'gesinnung': 'nicht rechtschaffen gut'},
    {'id': 'barde', 'name': 'Barde', 'gruppe': 'schurke', 'xp': 'dieb', 'tw': 'W6', 'min': {'dex': 12, 'int': 13, 'cha': 15}, 'prim': ['dex', 'cha'], 'gesinnung': 'nur neutral (beliebige Achse)'},
    {'id': 'moench', 'name': 'Mönch', 'gruppe': None, 'xp': None, 'tw': 'W8', 'min': {'dex': 15, 'wis': 15}, 'prim': ['dex', 'wis'], 'gesinnung': 'nur rechtschaffen'},
]
VOELKER = [
    {'id': 'mensch', 'name': 'Mensch', 'mod': {}, 'klassen': [k['id'] for k in KLASSEN], 'multi': [], 'zweiklassig': True},
    {'id': 'elf', 'name': 'Elf', 'mod': {'dex': 1, 'con': -1}, 'klassen': ['kaempfer', 'waldlaeufer', 'kleriker', 'magier', 'hexenmeister', 'dieb', 'barde', 'schamane'],
     'multi': ['kaempfer/magier', 'kaempfer/dieb', 'magier/dieb', 'kaempfer/magier/dieb'], 'zweiklassig': False},
    {'id': 'halbelf', 'name': 'Halbelf', 'mod': {}, 'klassen': ['kaempfer', 'waldlaeufer', 'kleriker', 'druide', 'magier', 'hexenmeister', 'dieb', 'barde', 'schamane'],
     'multi': ['kaempfer/kleriker', 'kaempfer/druide', 'kaempfer/magier', 'kaempfer/dieb', 'kleriker/waldlaeufer', 'kleriker/magier', 'magier/dieb', 'kaempfer/magier/dieb', 'kaempfer/magier/kleriker'], 'zweiklassig': False},
    {'id': 'zwerg', 'name': 'Zwerg', 'mod': {'con': 1, 'cha': -1}, 'klassen': ['kaempfer', 'kleriker', 'dieb', 'schamane'],
     'multi': ['kaempfer/kleriker', 'kaempfer/dieb'], 'zweiklassig': False},
    {'id': 'halbling', 'name': 'Halbling', 'mod': {'str': -1, 'dex': 1}, 'klassen': ['kaempfer', 'kleriker', 'dieb', 'schamane'],
     'multi': ['kaempfer/dieb'], 'zweiklassig': False},
    {'id': 'gnom', 'name': 'Gnom', 'mod': {'int': 1, 'wis': -1}, 'klassen': ['kaempfer', 'kleriker', 'magier', 'dieb', 'schamane'],
     'multi': ['kaempfer/kleriker', 'kaempfer/magier', 'kaempfer/dieb', 'kleriker/magier', 'kleriker/dieb', 'magier/dieb'], 'zweiklassig': False, 'hinweis': 'Gnome sind als Magier immer Illusionisten.'},
    {'id': 'halbork', 'name': 'Halb-Ork', 'mod': {'str': 1, 'con': 1, 'int': -2}, 'klassen': ['kaempfer', 'kleriker', 'dieb', 'schamane'],
     'multi': ['kaempfer/kleriker', 'kaempfer/dieb'], 'zweiklassig': False},
]
GESINNUNGEN = ['Rechtschaffen gut', 'Neutral gut', 'Chaotisch gut', 'Rechtschaffen neutral', 'Wahrhaft neutral', 'Chaotisch neutral', 'Rechtschaffen böse', 'Neutral böse', 'Chaotisch böse']

# Rettungswürfe: (bis Stufe, [Tod/Gift, Stab/Rute, Versteinerung/Verwandlung, Odem, Zauber])
RW = {
    'krieger': [(2, [14, 16, 15, 17, 17]), (4, [13, 15, 14, 16, 16]), (6, [11, 13, 12, 13, 14]), (8, [10, 12, 11, 12, 13]), (10, [8, 10, 9, 9, 11]),
                (12, [7, 9, 8, 8, 10]), (14, [5, 7, 6, 5, 8]), (16, [4, 6, 5, 4, 7]), (99, [3, 5, 4, 4, 6])],
    'priester': [(3, [10, 14, 13, 16, 15]), (6, [9, 13, 12, 15, 14]), (9, [7, 11, 10, 13, 12]), (12, [6, 10, 9, 12, 11]), (15, [5, 9, 8, 11, 10]),
                 (18, [4, 8, 7, 10, 9]), (99, [2, 6, 5, 8, 7])],
    'schurke': [(4, [13, 14, 12, 16, 15]), (8, [12, 12, 11, 15, 13]), (12, [11, 10, 10, 14, 11]), (16, [10, 8, 9, 13, 9]), (20, [9, 6, 8, 12, 7]), (99, [8, 4, 7, 11, 5])],
    'magier': [(5, [14, 11, 13, 15, 12]), (10, [13, 9, 11, 13, 10]), (15, [11, 7, 9, 11, 8]), (20, [10, 5, 7, 9, 6]), (99, [8, 3, 5, 7, 4])],
}
ETW0 = {'krieger': (1, 1), 'priester': (2, 3), 'schurke': (1, 2), 'magier': (1, 3)}  # Verbesserung pro x Stufen
MAGIER_ZAUBER = [[1], [2], [2, 1], [3, 2], [4, 2, 1], [4, 2, 2], [4, 3, 2, 1], [4, 3, 3, 2], [4, 3, 3, 2, 1], [4, 4, 3, 2, 2], [4, 4, 4, 3, 3],
                 [4, 4, 4, 4, 4, 1], [5, 5, 5, 4, 4, 2], [5, 5, 5, 4, 4, 2, 1], [5, 5, 5, 5, 5, 2, 1], [5, 5, 5, 5, 5, 3, 2, 1], [5, 5, 5, 5, 5, 3, 3, 2],
                 [5, 5, 5, 5, 5, 3, 3, 2, 1], [5, 5, 5, 5, 5, 3, 3, 3, 1], [5, 5, 5, 5, 5, 4, 3, 3, 2]]
PRIESTER_ZAUBER = [[1], [2], [2, 1], [3, 2], [3, 3, 1], [3, 3, 2], [3, 3, 2, 1], [3, 3, 3, 2], [4, 4, 3, 2, 1], [4, 4, 3, 3, 2], [5, 4, 4, 3, 2, 1],
                   [6, 5, 5, 3, 2, 2], [6, 6, 6, 4, 2, 2], [6, 6, 6, 5, 3, 2, 1], [6, 6, 6, 6, 4, 2, 1], [7, 7, 7, 6, 4, 3, 1], [7, 7, 7, 7, 5, 3, 2],
                   [8, 8, 8, 8, 6, 4, 2], [9, 9, 8, 8, 6, 4, 2], [9, 9, 9, 8, 7, 5, 2]]

# ------------------------------------------------------------------ Schwächen
SPALTEN = ['Feuer', 'Kälte', 'Elektrizität', 'Säure', 'Mag. Feuer', 'Mag. Kälte', 'Gift', 'Hieb', 'Stich', 'Wucht', 'Geschoss']
krea = []
for row in csv.reader(open(pathlib.Path('/home/claude/bgdl/daten/schwaechen.csv') if pathlib.Path('/home/claude/bgdl/daten/schwaechen.csv').exists() else ROOT / 'tools' / 'bg_schwaechen.csv', encoding='utf-8'), delimiter=';'):
    if not row: continue
    werte = [(int(v.replace('%', '').replace('+', '')) if v.strip() else None) for v in row[1:12]]
    krea.append({'name': row[0], 'werte': werte})

daten = {
    'quelle': "AD&D-2E-Regeln in Baldur's Gate: EE; Stärke-, Ruf- und Schwächen-Tabelle nach baldursgateee.th.gl. Ohne Gewähr.",
    'attribute': attribute, 'ruf': ruf, 'klassen': KLASSEN, 'voelker': VOELKER, 'gesinnungen': GESINNUNGEN, 'xp': XP,
    'rettungswuerfe': {k: [{'bis': b, 'werte': w} for b, w in v] for k, v in RW.items()},
    'rw_namen': ['Tod/Gift', 'Stab/Rute/Zauberstab', 'Versteinerung/Verwandlung', 'Odemwaffe', 'Zauber'],
    'etw0': {k: {'pro': v[1], 'um': v[0]} for k, v in ETW0.items()},
    'zauberplaetze': {'magier': MAGIER_ZAUBER, 'priester': PRIESTER_ZAUBER},
    'xp_grenze': {'bg1': 161000, 'sod': 500000},
    'schwaechen': {'spalten': SPALTEN, 'kreaturen': krea,
                   'hinweis': 'Prozentwerte verändern den erlittenen Schaden: −100 % = immun, unter −100 % = der Schaden heilt, positive Werte = verwundbar. Leere Felder = normaler Schaden.'},
    'zweiklassig': [
        'Nur Menschen können zweiklassig werden.',
        'Die alte Klasse braucht mindestens 15 im Primärattribut, die neue mindestens 17.',
        'Die Fähigkeiten der alten Klasse sind gesperrt, bis die neue Klasse die alte Stufe um 1 übertrifft.',
        'Nicht möglich für Barden, Paladine, Mönche, Hexenmeister und Schamanen; die meisten Kits sind ausgeschlossen.',
    ],
    'mehrklassig': [
        'Nur Nicht-Menschen können mehrklassig sein – welche Kombinationen gehen, zeigt der Planer je Volk.',
        'Erfahrung wird gleichmäßig auf alle Klassen verteilt; Trefferpunkte werden gemittelt.',
        'Kombinationen mit Dieb dürfen nur leichte Rüstung tragen, um Diebesfähigkeiten zu nutzen; Magier können in Rüstung nicht zaubern (Ausnahme: Elfenkettenhemd).',
    ],
}
OUT.write_text(json.dumps(daten, ensure_ascii=False, indent=1), 'utf-8')
# CSV für spätere Neuerzeugung im Repo ablegen
src = pathlib.Path('/home/claude/bgdl/daten/schwaechen.csv')
if src.exists():
    (ROOT / 'tools' / 'bg_schwaechen.csv').write_text(src.read_text('utf-8'), 'utf-8')
print('regeln.json:', len(krea), 'Kreaturen')
