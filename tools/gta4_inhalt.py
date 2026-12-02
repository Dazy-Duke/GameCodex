"""Erzeugt die Inhalte für Grand Theft Auto IV (content/gta4).

Quellen (Stand Dez. 2026):
  - Trophäen: trophies.de-Leitfaden (51 Trophäen, deutsche Namen/Beschreibungen), Tipps in eigenen Worten
  - Karte + Marker: interactive-game-maps/grand_theft_auto_iv (GitHub; Kartenbild GTAvision.com, Fotos gta4.net)
  - Missionen: gtabase.com (Reihenfolge), 100 %-Liste: gta.wiki, Cheats: gtabase.com
Alles ohne Gewähr. Copyright (c) 2026 by: Sascha Pick
"""
import json, os, re, pathlib, shutil
from PIL import Image

HIER = pathlib.Path(__file__).resolve().parent
SRC = pathlib.Path(os.environ.get('GTA4SRC', '/home/claude/gta4src/interactive-game-maps_grand_theft_auto_iv'))
OUT = HIER.parent / 'content' / 'gta4'
(OUT / 'karten').mkdir(parents=True, exist_ok=True)
FORUM = 'https://www.trophies.de/forum/thema/1206-troph%C3%A4en-leitfaden-grand-theft-auto-iv/'
W, H = 6000, 3800   # Kartenbild (Zoomstufe 5 = 1 Leaflet-Einheit ≙ 32 px)


def lade(name):
    s = open(SRC / 'marker' / f'{name}.js', encoding='utf-8').read()
    s = re.sub(r'^\s*//.*$', '', s, flags=re.M)
    b = s[s.index('{'):s.rindex('}') + 1]
    return json.loads(re.sub(r',(\s*[}\]])', r'\1', b))['features']


def pos(f, spiel_koord):
    c = f['geometry']['coordinates']
    if spiel_koord:   # Spielkoordinaten → Leaflet (Formel aus map_utils.js)
        lng, lat = (c[0] + 2571) * 0.0321, (c[1] - 2441) * 0.03187
    else:
        lng, lat = c[0], c[1]
    return {'k': 'liberty_city', 'x': round(lng * 32 / W, 5), 'y': round(-lat * 32 / H, 5), 'ca': True, 'genau': True}


def bild(pfad):
    return '/bildcache?u=https://media.gtanet.com/' + pfad


# ------------------------------------------------------------ Karte (Bild ins Repo)
ziel = OUT / 'karten' / 'liberty_city.jpg'
if not ziel.exists():
    shutil.copy(SRC / 'full_map.jpg', ziel)

# ------------------------------------------------------------ Sammeln
KAT = []
tauben = lade('pigeons')
KAT.append({'id': 'tauben', 'name': 'Tauben (Flying Rats)', 'kurz': 'T', 'farbe': '#9fd3ff', 'trophaee': 'Gefährdete Spezies',
            'quelle': 'interactive-game-maps / gta4.net', 'beschreibung': '200 versteckte Tauben – abschießen. Auf der Karte vorplatziert, Foto zu jeder Taube.',
            'eintraege': [{'id': f"t{int(f['properties']['id']):03d}", 'name': f"Taube {f['properties']['id']}", 'nr': int(f['properties']['id']),
                           'ort': 'Position siehe Karte – Tauben sitzen oft auf Dächern, Gerüsten und Brückenpfeilern.',
                           'link': [['Foto der Fundstelle', bild(f"gta4/images/flying-rats/{f['properties']['image_id']}.jpg")]],
                           'marker': True, 'pos': pos(f, True), 'karte': 'liberty_city'} for f in tauben]})
stunts = lade('stunt_jumps')
KAT.append({'id': 'stunts', 'name': 'Stunt-Sprünge', 'kurz': 'S', 'farbe': '#ffb347', 'trophaee': 'Stuntfahrer',
            'quelle': 'interactive-game-maps', 'beschreibung': '50 Monster-Stunts – mit genug Tempo über die Rampe, das Fahrzeug muss in der Zeitlupe sauber landen.',
            'eintraege': [{'id': f"s{int(f['properties']['id']):02d}", 'name': f"Stunt-Sprung {f['properties']['id']}", 'nr': int(f['properties']['id']),
                           'ort': 'Rampe siehe Karte. Motorräder lassen sich in der Luft am besten steuern.',
                           'link': [['Video (YouTube)', 'https://www.youtube.com/watch?v=' + f['properties']['video_id'].replace('?', '&')]] if f['properties'].get('video_id') else [],
                           'marker': True, 'pos': pos(f, True), 'karte': 'liberty_city'} for f in stunts]})
brueck = lade('under_bridges')
KAT.append({'id': 'bruecken', 'name': 'Unter den Brücken', 'kurz': 'B', 'farbe': '#7fe0c0', 'trophaee': 'Unter dem Radar',
            'quelle': 'interactive-game-maps', 'beschreibung': 'Mit einem Hubschrauber unter allen Brücken hindurchfliegen (14 Stellen markiert). Die Karte im Spiel zeigt fehlende Brücken an.',
            'eintraege': [{'id': f"b{int(f['properties']['id']):02d}", 'name': f"Brücke {f['properties']['id']}", 'nr': int(f['properties']['id']),
                           'ort': 'Langsam und tief anfliegen, mittig unter der Brücke durch.', 'marker': True, 'pos': pos(f, True), 'karte': 'liberty_city'} for f in brueck]})
autos = lade('car_thefts')
KAT.append({'id': 'autodiebstahl', 'name': 'Stevies Autodiebstähle', 'kurz': 'A', 'farbe': '#ff7a7a', 'trophaee': 'Nachricht erhalten',
            'quelle': 'interactive-game-maps / gta4.net', 'beschreibung': '30 Fahrzeuge, die Stevie per SMS bestellt – unbeschädigt zu seiner Werkstatt bringen. Die SMS kommen nach und nach, auch nach Abschluss der ersten Aufträge.',
            'eintraege': [{'id': 'a_' + re.sub(r'[^a-z0-9]', '', f['properties']['id'].lower()), 'name': f['properties']['id'], 'nr': n + 1,
                           'ort': 'Fundort des Fahrzeugs siehe Karte.', 'link': [['Foto', bild(f"gta4/images/car-thefts/{f['properties']['image_id']}.jpg")]],
                           'marker': True, 'pos': pos(f, False), 'karte': 'liberty_city'} for n, f in enumerate(autos)]})
FREMDE_DE = {
    'Unlocked after the mission "Shadow".': 'Nach der Mission „Shadow“.',
    "Unlocked after \"It's Your Call.\"": 'Nach „It\'s Your Call“.',
    'Unlocked after the first encounter.': 'Nach der ersten Begegnung.',
    'Unlocked one week after the second encounter.': 'Eine Woche (Spielzeit) nach der zweiten Begegnung.',
    'Unlocked after completing "The Holland Play," but only if you spared her during "Ruff Rider."': 'Nach „The Holland Play“ – nur wenn du sie in „Ruff Rider“ verschont hast (verpassbar).',
    'Unlocked after completing "Holland Nights," but only if you spared his life during that mission.': 'Nach „Holland Nights“ – nur wenn du ihn dort verschont hast (verpassbar).',
    'Unlocked after completing "Three Leaf Clover." Meet Eddie between 10PM and 4AM.': 'Nach „Three Leaf Clover“. Eddie trifft man zwischen 22 und 4 Uhr.',
    'Unlocked after the first encounter. Meet Eddie between 10PM and 4AM.': 'Nach der ersten Begegnung. Eddie trifft man zwischen 22 und 4 Uhr.',
    "Unlocked after a call from Gerry, three days after completing the mission \"Diamonds are a Girl's Best Friend.\"": 'Nach einem Anruf von Gerry, drei Tage nach „Diamonds are a Girl\'s Best Friend“.',
    'Unlocked after completing "The Puerto Rican Connection."': 'Nach „The Puerto Rican Connection“.',
    'Unlocked after completing "Three Leaf Clover," but only if you spared his life during "Ivan the Not So Terrible."': 'Nach „Three Leaf Clover“ – nur wenn du ihn in „Ivan the Not So Terrible“ verschont hast (verpassbar).',
    'Unlocked after completing "Photo Shoot".': 'Nach „Photo Shoot“.',
    'Unlocked after the second encounter.': 'Nach der zweiten Begegnung.',
    'Unlocked after "Three Leaf Clover."': 'Nach „Three Leaf Clover“.',
    'Unlocked after completing "Escuela of the Streets."': 'Nach „Escuela of the Streets“.',
}
fremde = lade('strangers')
KAT.append({'id': 'fremde', 'name': 'Zufallsbegegnungen', 'kurz': 'Z', 'farbe': '#d7a6ff', 'trophaee': 'Keine weiteren Fremden',
            'quelle': 'interactive-game-maps / gta4.net', 'beschreibung': 'Alle zufälligen Figuren treffen (Kreis-Symbol auf der Karte im Spiel). Cherise, Clarence und Ivan sind verpassbar, wenn sie vorher sterben.',
            'eintraege': [{'id': 'z_' + re.sub(r'[^a-z0-9]', '', f['properties']['id'].lower()), 'name': f['properties']['id'].replace('Ileyna', 'Ilyena'), 'nr': n + 1,
                           'ort': FREMDE_DE.get(f['properties'].get('description', ''), f['properties'].get('description', '')),
                           'link': [['Foto', bild(f"gta4/images/random-characters/{f['properties']['image_id']}.jpg")]],
                           'marker': True, 'pos': pos(f, False), 'karte': 'liberty_city'} for n, f in enumerate(fremde)]})
gondel = lade('window_cleaning_platforms')
KAT.append({'id': 'gondeln', 'name': 'Fensterputzer-Gondeln', 'kurz': 'G', 'farbe': '#c0c0c0', 'trophaee': None,
            'quelle': 'interactive-game-maps / gta4.net', 'beschreibung': 'Gondeln an Hochhäusern – damit kommst du auf Dächer (praktisch für Tauben, Aussicht und Hubschrauber).',
            'eintraege': [{'id': f"g{int(f['properties']['id']):02d}", 'name': f"Gondel {f['properties']['id']}", 'nr': int(f['properties']['id']),
                           'ort': 'Über die Treppe oben auf dem Gebäude erreichst du den Hubschrauberlandeplatz mit einem Annihilator.' if f['properties'].get('description') else 'Einsteigen und nach oben fahren.',
                           'link': [['Foto', bild(f"images/{f['properties']['image_id']}-gta-iv-window-cleaning-platform.jpg")]],
                           'marker': True, 'pos': pos(f, False), 'karte': 'liberty_city'} for f in sorted(gondel, key=lambda x: int(x['properties']['id']))]})
for nm, titel, dlc, pfad in [('seagulls_tlad', 'Möwen – The Lost and Damned', 'TLAD', 'seagulls'), ('seagulls_bogt', 'Möwen – The Ballad of Gay Tony', 'TBoGT', 'seagulls-bogt')]:
    m = lade(nm)
    KAT.append({'id': nm.replace('seagulls', 'moewen'), 'name': titel, 'kurz': 'M', 'farbe': '#ffe680' if dlc == 'TLAD' else '#ff9fd8', 'trophaee': None,
                'untertitel': 'Episodes from Liberty City', 'quelle': 'interactive-game-maps / gta4.net',
                'beschreibung': f'50 Möwen in {titel.split("– ")[1]} (eigene Trophäenliste von Episodes from Liberty City).',
                'eintraege': [{'id': f"{dlc.lower()}{int(f['properties']['id']):02d}", 'name': f"Möwe {f['properties']['id']} ({dlc})", 'nr': int(f['properties']['id']),
                               'ort': 'Position siehe Karte.', 'link': [['Foto', bild(f"gta4/images/{pfad}/{f['properties']['image_id']}.jpg")]],
                               'marker': True, 'pos': pos(f, True), 'karte': 'liberty_city'} for f in m]})


def zaehler(id_, name, ziel, ort, hinweis=''):
    return {'id': id_, 'name': name, 'ziel': ziel, 'ort': ort, 'hinweis': hinweis}


KAT.append({'id': 'nebenaufgaben', 'name': '100 % – Nebenaufgaben', 'kurz': '%', 'farbe': '#e9b44c', 'typ': 'zaehler', 'trophaee': 'Schlüssel zur Stadt',
            'quelle': 'gta.wiki, trophies.de', 'beschreibung': 'Zähler für alles, was neben Story und Sammelobjekten für 100 % nötig ist (plus die Trophäen-Aufgaben).',
            'eintraege': [
                zaehler('mostwanted', 'Most Wanted (Polizeicomputer)', 30, 'In einem Polizeiauto den Computer benutzen – je 10 pro Insel.', 'Trophäe „Menschenjagd“'),
                zaehler('vigilante', 'Bürgerwehr-Einsätze (aktuelle Verbrechen)', 20, 'Polizeicomputer → „Aktuelle Verbrechen“. Zu Fuß fliehende Täter sind am einfachsten.', 'Trophäe „Säubere die Straßen“ – ohne Cheats!'),
                zaehler('drogen', 'Little Jacobs Drogenlieferungen', 10, 'Nach „Logging On“ freigeschaltet – im Auto ausliefern.'),
                zaehler('rennen', 'Brucies Straßenrennen', 9, 'Jedes Rennen einmal gewinnen.', 'Für „Genetisch überlegen“ insgesamt 20 Rennsiege'),
                zaehler('exporte', 'Brucies Exotic Exports', 10, 'Liste per E-Mail im Internetcafé (TW@).', 'Trophäe „Bestellung ausgeführt“'),
                zaehler('attentate', 'Attentate für den Fixer', 9, 'Telefonzellen – mit dem Symbol „Fixer“ auf der Karte.', 'Trophäe „Assassin\'s Greed“'),
                zaehler('kurier', 'Kurierfahrten (Little Jacob)', 10, 'Jacob anrufen und „Job“ wählen; in der Zeit liefern.', 'Trophäe „Kurierdienst“ (nicht für 100 % nötig)'),
                zaehler('autos', 'Stevies Autodiebstähle', 30, 'Siehe Kategorie „Stevies Autodiebstähle“.'),
                zaehler('stunts', 'Stunt-Sprünge', 50, 'Siehe Kategorie „Stunt-Sprünge“.'),
                zaehler('tauben', 'Tauben', 200, 'Siehe Kategorie „Tauben“.'),
                zaehler('fremde', 'Zufallsbegegnungen (für 100 %)', 17, '17 Begegnungen mit 11 Figuren zählen für 100 %.'),
                zaehler('billard', 'Billard gewonnen', 1, 'Mit einem Freund oder einer Freundin.', 'Trophäe „Poolhai“'),
                zaehler('darts', 'Darts gewonnen', 1, 'Ganze Partie gewinnen.'),
                zaehler('bowling', 'Bowling gewonnen', 1, 'Ganze Partie gewinnen; drei Strikes am Stück für „Alle guten Dinge sind drei“.'),
                zaehler('qub3d', 'QUB3D-Highscore', 1, 'Spielautomat, z. B. am Eingang des Stripclubs in Bohan.', 'Trophäe „König des QUB3D“'),
                zaehler('heli', 'Hubschrauber-Rundflüge', 1, 'Am Helipad am Pier 43 (Algonquin). Überspringen erlaubt.', 'Trophäe „Tourist“ (nicht für 100 %)'),
            ]})
json.dump({'spiel': 'gta4', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

# ------------------------------------------------------------ Lösungsweg (Story-Missionen)
MISS = ["The Cousins Bellic", "It's Your Call", "Three's a Crowd", "First Date", "Bleed Out", "Easy Fare", "Jamaican Heat", "Bull in a China Shop", "Hung Out to Dry",
        "Clean Getaway", "Ivan the Not So Terrible", "Concrete Jungle", "Uncle Vlad", "Crime and Punishment", "Do You Have Protection?", "Shadow", "Final Destination",
        "No Love Lost", "Logging On", "Rigged to Blow", "Search and Delete", "Easy as Can Be", "The Master and the Molotov", "Russian Revolution", "Roman's Sorrow",
        "Out of the Closet", "No. 1", "Escuela of the Streets", "Street Sweeper", "Luck of the Irish", "Blow Your Cover", "The Puerto Rican Connection", "The Snow Storm",
        "Have a Heart", "Call and Collect", "Harboring a Grudge", "Waste Not Want Knots", "Three Leaf Clover", "Final Interview", "Holland Nights", "Lure",
        "Deconstruction for Beginners", "Photo Shoot", "Ruff Rider", "Undress to Kill", "Wrong is Right", "Portrait of a Killer", "Hostile Negotiation", "The Holland Play",
        "Dust Off", "Paper Trail", "Actions Speak Louder than Words", "I Need Your Clothes, Your Boots, and Your Motorcycle", "Smackdown", "A Long Way to Fall",
        "Babysitting", "Tunnel of Death", "Blood Brothers", "Undertaker", "Taking in the Trash", "Meltdown", "I'll Take Her", "Museum Piece", "No Way on the Subway",
        "Late Checkout", "Weekend at Florian's", "Ransom", "She's a Keeper", "Hating the Haters", "Union Drive", "Buoys Ahoy", "Truck Hustle", "Pegorino's Pride",
        "Payback", "Catch the Wave", "Trespass", "To Live and Die in Alderney", "Diamonds are a Girl's Best Friend", "Entourage", "Dining Out", "Liquidize the Assets",
        "Flatline", "Pest Control", "That Special Someone", "One Last Thing"]
HINW = {"The Cousins Bellic": 'Trophäe „Runter vom Boot“.', "Uncle Vlad": 'Trophäe „Gefütterte Fische“.', "Roman's Sorrow": 'Trophäe „Tiefpunkt“ – danach öffnen sich Bohan und Algonquin.',
        "Ivan the Not So Terrible": 'Ivan verschonen, sonst fehlt später seine Zufallsbegegnung.', "Holland Nights": 'Clarence verschonen (Zufallsbegegnung).',
        "Ruff Rider": 'Cherise verschonen (Zufallsbegegnung).', "Three Leaf Clover": 'Die 250.000 $ helfen bei „Eine halbe Million“.',
        "Harboring a Grudge": 'Packie darf nicht sterben – sonst später per SMS wiederholen.', "Museum Piece": 'Trophäe „Unmögliche Trinität“.',
        "I'll Take Her": 'Trophäe „Gracie-öse Lieferung“.', "That Special Someone": 'Trophäe „That Special Someone“.',
        "One Last Thing": 'Danach die Entscheidung: Deal (grünes $) oder Rache (roter Dolch). Für Romans Taxi-Fähigkeit („Mr. Bellics Chauffeur“) vorher freischalten!'}
teile = [("Teil 1 – Broker & Dukes", 0, 25), ("Teil 2 – Bohan & Algonquin", 25, 50), ("Teil 3 – Algonquin & Alderney", 50, 70), ("Teil 4 – bis zur Entscheidung", 70, 85)]
LOES = [{'id': f'teil{n + 1}', 'name': t, 'kurz': str(n + 1), 'farbe': '#e9b44c', 'trophaee': None, 'quelle': 'gtabase.com (Reihenfolge)',
         'beschreibung': 'Missionsnamen wie in der deutschen Fassung (englisch). Einige Missionen werden gleichzeitig freigeschaltet.',
         'eintraege': [{'id': f'm{i + 1:02d}', 'name': f'{i + 1}. {MISS[i]}', 'ort': HINW.get(MISS[i], '')} for i in range(a, b)]} for n, (t, a, b) in enumerate(teile)]
LOES.append({'id': 'ende', 'name': 'Finale – Deal oder Rache', 'kurz': 'E', 'farbe': '#ff7a7a', 'trophaee': 'Gewonnen!', 'quelle': 'gtabase.com',
             'beschreibung': 'Nach „One Last Thing“ entscheidest du dich. Beide Enden zählen gleich für 100 % – vorher speichern, wenn du beide sehen willst.',
             'eintraege': [{'id': 'deal1', 'name': '86. If the Price is Right (Deal)', 'ort': 'Deal mit Dimitri (grünes $).'},
                           {'id': 'deal2', 'name': '87. Mr and Mrs Bellic (Deal)', 'ort': ''}, {'id': 'deal3', 'name': '88. A Revenger\'s Tragedy (Deal)', 'ort': 'Letzte Mission – Trophäe „Gewonnen!“.'},
                           {'id': 'rache1', 'name': '86. A Dish Served Cold (Rache)', 'ort': 'Rache an Dimitri (roter Dolch).'},
                           {'id': 'rache2', 'name': '87. Mr and Mrs Bellic (Rache)', 'ort': ''}, {'id': 'rache3', 'name': '88. Out of Commission (Rache)', 'ort': 'Letzte Mission – Trophäe „Gewonnen!“.'}]})
json.dump({'spiel': 'gta4', 'kategorien': LOES}, open(OUT / 'loesung.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

# ------------------------------------------------------------ Cheats
CHEATS = {'hinweis': 'Cheats gibst du über Nicos Handy ein (nach der zweiten Mission): Handy öffnen, Nummernfeld aufrufen, Nummer wählen. Einige Cheats sperren Trophäen für die laufende Sitzung – ohne Speichern neu laden, dann sind sie wieder möglich.',
          'gruppen': [
              {'name': 'GTA IV – Gesundheit, Waffen, Fahndung', 'cheats': [
                  ['362-555-0100', 'Volle Gesundheit und Panzerung', 'Säubere die Straßen, Finish Him, Einmannarmee, Freie Bahn'],
                  ['482-555-0100', 'Gesundheit, Panzerung und Munition', 'sperrt Trophäen'],
                  ['486-555-0150', 'Waffenset 1 (einfach)', 'Säubere die Straßen'],
                  ['486-555-0100', 'Waffenset 2 (fortgeschritten)', 'Säubere die Straßen'],
                  ['267-555-0100', 'Fahndungslevel entfernen', 'Einmannarmee, Freie Bahn'],
                  ['267-555-0150', 'Fahndungslevel erhöhen', ''],
                  ['468-555-0100', 'Wetter wechseln', '']]},
              {'name': 'GTA IV – Fahrzeuge', 'cheats': [
                  ['227-555-0142', 'Cognoscenti', ''], ['227-555-0175', 'Comet', ''], ['227-555-0100', 'FIB Buffalo', ''], ['227-555-0168', 'Super GT', ''],
                  ['227-555-0147', 'Turismo', ''], ['625-555-0100', 'NRG-900 (Motorrad)', ''], ['625-555-0150', 'Sanchez (Motorrad)', ''],
                  ['359-555-0100', 'Annihilator (Hubschrauber)', 'Einmannarmee, Freie Bahn'], ['938-555-0100', 'Jetmax (Boot)', '']]},
              {'name': 'The Lost and Damned', 'cheats': [
                  ['245-555-0125', 'Double T Custom', ''], ['245-555-0199', 'Hakuchou Custom', ''], ['245-555-0150', 'Hexer', ''], ['245-555-0100', 'Innovation', ''],
                  ['826-555-0150', 'Gang Burrito', ''], ['826-555-0100', 'Slamvan', '']]},
              {'name': 'The Ballad of Gay Tony', 'cheats': [
                  ['486-555-2526', 'Explosive Scharfschützenmunition', ''], ['276-555-2666', 'Superschlag', ''], ['359-555-7272', 'Fallschirm', ''],
                  ['272-555-8265', 'APC (Panzer)', ''], ['227-555-9666', 'Bullet GT', ''], ['625-555-0200', 'Akuma (Motorrad)', ''], ['625-555-3273', 'Vader (Motorrad)', ''],
                  ['359-555-2899', 'Buzzard (Hubschrauber)', 'Einmannarmee, Freie Bahn'], ['938-555-0150', 'Floater (Boot)', '']]},
          ], 'quelle': 'gtabase.com, giga.de, mein-mmo.de'}
json.dump(CHEATS, open(OUT / 'cheats.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------------------ Trophäen
T = [  # Name, Stufe, Beschreibung, Tipp, Kategorie, verpassbar, online
    ('Libertys Freizügigkeit', 'platin', 'Erhalte alle Trophäen (ohne DLC).', 'Kommt automatisch nach allen anderen Trophäen.', 'Platin', False, False),
    ('Runter vom Boot', 'bronze', 'Schließe die erste Mission ab.', 'Story – „The Cousins Bellic“.', 'Story', False, False),
    ('Einhundertundachtzig', 'bronze', 'Wirf mit drei Darts 180 Punkte.', 'Dreimal die Triple-20 treffen. Trick: Den ersten Pfeil zielen und bei Fehlwurf neu laden.', 'Minispiele', False, False),
    ('Poolhai', 'bronze', 'Besiege einen Freund beim Billard.', 'Mit einem Freund Billard spielen; die Vogelperspektive hilft beim Zielen.', 'Minispiele', False, False),
    ('König des QUB3D', 'bronze', 'Knacke den Highscore bei QUB3D.', 'Spielautomat, z. B. am Eingang des Stripclubs in Bohan.', 'Minispiele', False, False),
    ('Finish Him', 'bronze', 'Kontere 10 Nahkampfangriffe innerhalb von 4 Minuten.', 'Am besten bei den Heli-Touren auf Insel 2. Frauen oder ältere Männer provozieren; Hotdog-Stand für Gesundheit. Keine Cheats.', 'Kampf', False, False),
    ('Genetisch überlegen', 'bronze', 'Gewinne 20 Straßenrennen im Einzelspieler.', 'Auto mit gutem Grip wählen, am Start das vordere Auto anstupsen.', 'Rennen', False, False),
    ('Wheelie-Fahrer', 'bronze', 'Fahre mit einem Motorrad einen 500 Fuß langen Wheelie.', 'Mit Sixaxis/Stick das Gewicht nach hinten verlagern; ein Roller ist leichter zu kontrollieren.', 'Fahren', False, False),
    ('Alle guten Dinge sind drei', 'bronze', 'Wirf beim Bowling drei Strikes hintereinander.', 'Gleichmäßige Stick-Bewegung, immer dieselbe Position und denselben Effet.', 'Minispiele', False, False),
    ('Überroller', 'bronze', 'Überschlage dich nach einem Crash fünfmal mit einem Auto.', 'Rampen am Flughafen, schnelles Auto (z. B. Comet) und nie vom Gas gehen.', 'Fahren', False, False),
    ('Freie Bahn', 'bronze', 'Werde 4 Fahndungssterne los, ohne verhaftet zu werden.', 'Per U-Bahn, Flughafen oder Boot fliehen. Keine Cheats!', 'Polizei', False, False),
    ('Kurierdienst', 'bronze', 'Erledige alle 10 Paketkurier-Aufträge in der Zeit.', 'Little Jacob anrufen und einen Job wählen.', 'Nebenaufgaben', False, False),
    ('Kettenreaktion', 'bronze', 'Sprenge 10 Fahrzeuge innerhalb von 10 Sekunden.', 'Brücke mit einem Bus blockieren und mit dem Raketenwerfer in den Stau schießen.', 'Kampf', False, False),
    ('Bestellung ausgeführt', 'bronze', 'Liefere alle 10 Fahrzeuge für „Exotic Exports“.', 'Die Liste kommt per E-Mail – im Internetcafé nachsehen.', 'Nebenaufgaben', False, False),
    ('Menschenjagd', 'bronze', 'Schließe die „Most Wanted“-Nebenmissionen ab.', '30 Ziele (10 pro Insel) über den Polizeicomputer.', 'Polizei', False, False),
    ('Säubere die Straßen', 'bronze', 'Fasse 20 Verbrecher über den Polizeicomputer.', 'Zu Fuß fliehende Verbrecher wählen; Computer neu öffnen für neue Liste. Keine Cheats.', 'Polizei', False, False),
    ('Das wird teuer', 'bronze', 'Fahre mit dem Taxi zwischen zwei Inseln, ohne die Fahrt zu überspringen.', 'Vor einer Brücke einsteigen und dahinter aussteigen.', 'Fahren', False, False),
    ('Tourist', 'bronze', 'Absolviere alle Hubschrauber-Rundflüge.', 'Helipad am Pier 43; Überspringen ist erlaubt.', 'Nebenaufgaben', False, False),
    ('Warmer Kaffee', 'bronze', 'Werde von einer Freundin zu ihr nach Hause eingeladen.', 'Mit Michelle nach dem zweiten Date – russische Kleidung tragen hilft.', 'Freunde', False, False),
    ('Eine halbe Million', 'bronze', 'Habe 500.000 $ auf dem Konto.', 'Die 250.000 $ aus „Three Leaf Clover“ nicht ausgeben; Autos bei Stevie verkaufen.', 'Sonstiges', False, False),
    ('Komplette Erkundung', 'bronze', 'Schalte alle Inseln frei.', 'Kommt mit der Story.', 'Story', False, False),
    ('Nachricht erhalten', 'bronze', 'Liefere alle 30 per SMS bestellten Autos an Stevie.', 'Siehe Checkliste/Karte. In einer Wohnung nahe der Werkstatt speichern – die SMS kommen schneller.', 'Nebenaufgaben', False, False),
    ("Assassin's Greed", 'bronze', 'Erledige alle 9 Attentatsaufträge.', 'Telefonzellen mit dem Fixer-Symbol.', 'Nebenaufgaben', False, False),
    ('Unter dem Radar', 'bronze', 'Fliege mit einem Hubschrauber unter allen Brücken hindurch.', 'Siehe Karte – das Spiel markiert fehlende Brücken.', 'Sammeln', False, False),
    ('Teamspieler', 'bronze', 'Töte im Mehrspieler 5 verschiedene Mitglieder gegnerischer Teams.', 'Team-Modi im Online-Spiel.', 'Online', False, True),
    ('Erste Lorbeeren', 'bronze', 'Steige im Mehrspieler einen Rang auf.', 'Mit Abschüssen schnell erledigt.', 'Online', False, True),
    ('Midnight Club-Mitglied', 'bronze', 'Gewinne ein Ranglisten-Rennen mit wenig Schaden.', 'Privates Spiel mit Booten und kurzer Strecke.', 'Online', False, True),
    ('Zusammen seid ihr stark', 'bronze', 'Schlage die Ranglistenzeiten bei N.O.S.E-Alarm, Deal-Verderber und Bombenanschlag II.', 'Ziele: 2:32, 7:03 und 5:34 – auf „Schwer“ fallen Gegner schneller.', 'Online', False, True),
    ('Voller Einsatz für das Team', 'bronze', 'Gewinne fünf Team-Modi in der Rangliste.', 'Cops ‚n‘ Crooks, Team Deathmatch, Team Mafiya Work, Turf War, Team Car Jack City.', 'Online', False, True),
    ('Spitze der Nahrungskette', 'bronze', 'Erziele 20 Pistolen-Kills im Ranglisten-Deathmatch.', 'Privates Spiel nur mit Pistolen, 60 Minuten.', 'Online', False, True),
    ('An der Spitze des Midnight Club', 'bronze', 'Gewinne 20 verschiedene Standard-Ranglistenrennen.', 'Nur normale Rennen zählen, keine GTA-Rennen.', 'Online', False, True),
    ('Dosvidanya, Petrovic', 'bronze', 'Gewinne jede Mehrspieler-Variante.', 'Checkliste führen – die Statistik im Spiel ist unzuverlässig. Bekannt fehlerhaft.', 'Online', False, True),
    ('Rockstars Schläferzelle', 'bronze', 'Töte im Mehrspieler einen Gegner.', 'Leicht.', 'Online', False, True),
    ('Einmannarmee', 'silber', 'Überlebe 5 Minuten mit 6 Fahndungssternen.', 'Versteck auf Insel 3; Alternativen: Hubschrauber, Boot oder Happiness Island. Keine Cheats.', 'Polizei', False, False),
    ('Stuntfahrer', 'silber', 'Absolviere alle Monster-Stunts.', 'Siehe Karte/Checkliste. Motorräder lassen sich in der Luft gut steuern.', 'Sammeln', False, False),
    ('Gefährdete Spezies', 'silber', 'Erlege alle 200 versteckten Tauben.', 'Siehe Karte/Checkliste mit Foto zu jeder Taube.', 'Sammeln', False, False),
    ('Liberty City (5)', 'silber', 'Bringe alle Freundschaften über 90 %.', 'Lieblingsaktivitäten der Freunde wählen, drei Aktivitäten pro Treffen.', 'Freunde', False, False),
    ('Gewonnen!', 'silber', 'Schließe die Story ab.', 'Kommt mit dem Ende (Deal oder Rache).', 'Story', False, False),
    ('Liberty City-Zeitraffer', 'gold', 'Schließe die Story in weniger als 30 Stunden ab.', 'Taxis nutzen, Zwischensequenzen und Fahrten überspringen. Nebenkram auf später verschieben.', 'Story', True, False),
    ('Schlüssel zur Stadt', 'gold', 'Erreiche 100 % Spielfortschritt.', 'Siehe Checkliste „100 % – Nebenaufgaben“.', 'Sonstiges', False, False),
    ('Gesucht', 'gold', 'Erreiche den höchsten Mehrspieler-Rang (10).', 'Insgesamt rund 5.000.000 $; N.O.S.E-Alarm auf „Schwer“ – der Host erledigt die Polizisten.', 'Online', False, True),
    ('Mr. Bellics Chauffeur', 'bronze', 'Schalte Romans Taxi-Fähigkeit frei.', 'Beim Geld-Ende stirbt Roman – vorher freischalten und seinen Anruf annehmen.', 'Freunde', True, False),
    ('Frustkauf', 'bronze', 'Schalte Little Jacobs Waffenlieferung frei.', '75 % Freundschaft, dann Jacob anrufen.', 'Freunde', False, False),
    ('Tiefpunkt', 'bronze', 'Schließe „Roman\'s Sorrow“ ab.', 'Story.', 'Story', False, False),
    ('Gefütterte Fische', 'bronze', 'Schließe „Uncle Vlad“ ab.', 'Story.', 'Story', False, False),
    ('Das ist unser Style!', 'bronze', 'Schalte Brucies Hubschrauber-Flug frei.', '75 % Freundschaft; Maverick wird bereitgestellt.', 'Freunde', False, False),
    ('Unmögliche Trinität', 'bronze', 'Schließe „Museum Piece“ ab.', 'Story.', 'Story', False, False),
    ('Wähle B für Bombe', 'bronze', 'Schalte Packies Autobomben frei.', '75 % Freundschaft. Stirbt Packie in „Harboring a Grudge“, Mission per SMS wiederholen.', 'Freunde', False, False),
    ('Gracie-öse Lieferung', 'bronze', 'Schließe „I\'ll Take Her“ ab.', 'Story.', 'Story', False, False),
    ('Keine weiteren Fremden', 'bronze', 'Triff alle Zufallsfiguren.', 'Siehe Karte/Checkliste. Cherise, Clarence und Ivan sind verpassbar, wenn sie sterben.', 'Sammeln', False, False),
    ('That Special Someone', 'bronze', 'Schließe „That Special Someone“ ab.', 'Story – deine Entscheidung ist egal.', 'Story', False, False),
]
TR = []
for n, (name, stufe, besch, tipp, kat, verp, online) in enumerate(T):
    e = {'id': f'gta4_{n:02d}', 'psn_id': None, 'name': name, 'stufe': stufe, 'gs': None, 'beschreibung': besch, 'tipp': tipp, 'kategorie': kat,
         'gruppe': 'haupt', 'verpassbar': verp}
    if online:
        e['online'] = True
    if stufe == 'platin':
        e['nur_ps'] = True
    TR.append(e)
z = {s: sum(1 for t in TR if t['stufe'] == s) for s in ('platin', 'gold', 'silber', 'bronze')}
json.dump({'spiel': 'gta4', 'psn_suche': 'Grand Theft Auto IV', 'forum_url': FORUM, 'standard_version': 'ps3',
           'zusammenfassung': f"{len(TR)} Trophäen · {z['platin']} Platin · {z['gold']} Gold · {z['silber']} Silber · {z['bronze']} Bronze · {sum(1 for t in TR if t.get('online'))} online",
           'gruppen': [{'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'}],
           'roadmap': [
               {'titel': '1. Story zügig durchspielen', 'text': 'Unter 30 Stunden bleiben (Liberty City-Zeitraffer): Taxis nehmen, Fahrten und Zwischensequenzen überspringen. Vor „One Last Thing“ Romans Taxi-Fähigkeit freischalten (Mr. Bellics Chauffeur). Ivan, Clarence und Cherise verschonen.'},
               {'titel': '2. Freunde und Fähigkeiten', 'text': 'Michelle-Dates (Warmer Kaffee), Little Jacob, Brucie und Packie auf 75 % bringen, Roman nicht vergessen. Danach alle Freundschaften über 90 %.'},
               {'titel': '3. Nebenaufgaben & Sammeln', 'text': 'Most Wanted, Bürgerwehr, Kurier, Exporte, Stevies Autos, Stunts, Tauben, Brücken, Zufallsbegegnungen und Heli-Touren – alles auf Karte und in den Checklisten.'},
               {'titel': '4. Mehrspieler', 'text': '10 Online-Trophäen, darunter Rang 10 (Gesucht). Am besten mit einem Boosting-Partner in privaten Spielen.'},
               {'titel': '5. 100 % und Platin', 'text': 'Restliche Punkte der 100 %-Liste abarbeiten – Schlüssel zur Stadt, dann Platin. Cheats sperren einige Trophäen für die laufende Sitzung.'}],
           'trophaeen': TR}, open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------------------ Spiel
SPIEL = {
    'id': 'gta4', 'titel': 'Grand Theft Auto IV', 'kurztitel': 'GTA IV', 'theme': 'gta4',
    'genre': 'Action-Adventure (Open World)', 'entwickler': 'Rockstar North · Rockstar Games',
    'release': '29.04.2008 (PS3/Xbox 360) · PC 02.12.2008 · Episodes from Liberty City 2009/2010',
    'plattformen': ['PS3', 'Xbox 360', 'PC', 'Xbox One/Series (Abwärtskompatibilität)'],
    'dlc': ['The Lost and Damned', 'The Ballad of Gay Tony'],
    'beschreibung': 'Niko Bellic kommt aus Osteuropa nach Liberty City, um bei seinem Cousin Roman den amerikanischen Traum zu leben – und um einen alten Verrat zu rächen. Statt Villen und Sportwagen warten Schulden, Kredithaie, russische Mafia und irische Gangster. Zwischen Broker, Algonquin und Alderney entscheidet Niko am Ende zwischen Geld und Rache.',
    'kennzahlen_liste': [['Trophäen', len(TR), f"{z['platin']} Platin · {z['gold']} Gold · {z['silber']} Silber · {z['bronze']} Bronze"],
                         ['Online', sum(1 for t in TR if t.get('online')), 'Mehrspieler-Trophäen'], ['Verpassbar', 2, 'Zeitraffer, Mr. Bellics Chauffeur'],
                         ['Tauben', 200, 'plus 50 Stunt-Sprünge'], ['Missionen', 88, 'zwei Enden']],
    'hinweis': 'Zwei Trophäen sind verpassbar: „Liberty City-Zeitraffer“ (Story unter 30 Stunden) und „Mr. Bellics Chauffeur“ (Romans Taxi vor dem Finale freischalten). Cheats sperren einige Trophäen für die laufende Sitzung – siehe Cheat-Liste. Für die zehn Online-Trophäen hilft ein Boosting-Partner in privaten Spielen.',
    'cover': {'steam_appid': 12210, 'igdb_suche': 'Grand Theft Auto IV'},
    'igdb_suche': 'Grand Theft Auto IV',
    'versionen': [
        {'id': 'ps3', 'name': 'PS3', 'info': 'Eigene Trophäenliste · 51 Trophäen inkl. Platin', 'art': 'platin'},
        {'id': 'x360', 'name': 'Xbox 360 / Xbox One / Series', 'info': 'Erfolge · 1000 G (abwärtskompatibel)', 'art': 'erfolge', 'gamerscore': 1000},
        {'id': 'pc', 'name': 'PC (Complete Edition)', 'info': 'Steam-Erfolge', 'art': 'erfolge'},
    ],
    'bildkarten': [{'id': 'liberty_city', 'name': 'Liberty City', 'anleitung': 'Spielkarte von Liberty City mit allen Tauben, Stunt-Sprüngen, Brücken, Autodiebstählen, Zufallsbegegnungen und Möwen.'}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Trophäenleitfaden', 'kicker': 'Leitfaden', 'text': f'Alle {len(TR)} Trophäen mit Roadmap und Tipps auf Deutsch – Fortschritt automatisch aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'karte', 'titel': 'Interaktive Karte', 'kicker': 'Karte', 'text': 'Liberty City mit 200 Tauben (mit Fotos), 50 Stunt-Sprüngen, 14 Brücken, 30 Autodiebstählen, 22 Zufallsbegegnungen, Gondeln und 100 Möwen der Episoden – abhakbar.', 'url': 'karte.html'},
        {'id': 'sammeln', 'titel': 'Sammelobjekte & 100 %', 'kicker': 'Checkliste', 'text': 'Alle Sammelobjekte zum Abhaken plus Zähler für Most Wanted, Bürgerwehr, Exporte, Attentate, Rennen und Minispiele.', 'url': 'sammeln.html'},
        {'id': 'loesung', 'titel': 'Story-Missionen', 'kicker': 'Lösungsweg', 'text': 'Alle 88 Missionen in Reihenfolge zum Abhaken – mit Hinweisen zu verpassbaren Momenten und beiden Enden.', 'url': 'loesung.html'},
        {'id': 'cheats', 'titel': 'Cheats', 'kicker': 'Handy-Nummern', 'text': 'Alle Handy-Cheats für GTA IV, The Lost and Damned und The Ballad of Gay Tony – mit den Trophäen, die sie sperren.', 'url': 'cheats.html'},
    ],
    'links': [['Interaktive Karte (jeanropke)', 'https://jeanropke.github.io/GTAIVMap/'], ['Trophäen-Leitfaden (trophies.de)', FORUM],
              ['100 %-Checkliste (gtabase)', 'https://gtabase.com/grand-theft-auto-iv/gta-4-100-completion-guide-checklist'],
              ['Missionen (gtabase)', 'https://www.gtabase.com/grand-theft-auto-iv/story-missions-iv'], ['GTA Wiki', 'https://gta.wiki/w/100%25_Completion_in_GTA_IV']],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), z, '· Sammeln', {k['id']: len(k['eintraege']) for k in KAT}, '· Missionen', sum(len(k['eintraege']) for k in LOES))
