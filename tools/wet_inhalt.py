"""Erzeugt die Inhalte für WET (PS3) – content/wet.

Eigener deutscher Platin-Leitfaden. Trophäennamen: deutsche PS3-Namen, soweit aus dem trophies.de-Leitfaden bekannt,
sonst die englischen (name_en = englischer Name für den PSN-Abgleich).
Grundlagen (eigene Worte): trophies.de-Leitfaden (Thema 12902), playstationtrophies.org Roadmap/Guide,
Trophäenbeschreibungen der Xbox-/PS3-Liste. Alles ohne Gewähr. Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib

HIER = pathlib.Path(__file__).resolve().parent
OUT = HIER.parent / 'content' / 'wet'
OUT.mkdir(parents=True, exist_ok=True)
FORUM = 'https://www.trophies.de/forum/thema/12902-troph%C3%A4en-leitfaden-wet/'

KAPITEL = ['Chinatown Rundown', 'Vehicular Carnage', 'Boneyard Workout', 'You Dirty Rat', 'Everybody Runs', 'Falling for Kafka', 'Uninvited Guest',
           'Breaking the Ice', 'The Opera House', 'Shock Therapy', 'Road Rage', 'Head to Head']
KILL = ('Zählt über alle Durchgänge und Modi zusammen und kommt meist nebenbei. Fehlt am Ende etwas: im Punktezählmodus (Points Count) per Kapitelwahl farmen – '
        'dort sind die Waffen voll aufgerüstet.')
SPAR = ('An den Spielstand gebunden: Die Punkte gibt es nur im Storymodus, und Upgrades kannst du nur kaufen, solange du genug Stilpunkte hast. Plane dafür einen eigenen '
        'Durchgang ein (siehe Roadmap Schritt 3). Wer sich verplant hat, startet einfach einen neuen Story-Durchgang.')

# (deutscher Name oder None, englischer Name, Stufe, deutsche Beschreibung, Voraussetzung, Tipp, Kategorie)
T = [
    ('WET-Platintrophäe', 'WET Platinum Trophy', 'platin', 'Glückwunsch! Du bist die ultimative Fixerin!', 'Alle 40 anderen Trophäen.',
     'Kommt automatisch mit der letzten Trophäe – meist einer Waffen-Kill-Trophäe oder „Totaler Dickschädel“.', 'Platin'),
]
for i, en in enumerate(KAPITEL, 1):
    T.append((None, en, 'bronze', f'Schließe Kapitel {i} im Storymodus auf beliebigem Schwierigkeitsgrad ab.', 'Keine.' if i == 1 else f'Kapitel {i - 1} abgeschlossen.',
              'Story – nicht verpassbar.' + (' Kapitel 3 spielt auf Rubis Flugzeugfriedhof (Boneyard).' if i == 3 else '') +
              (' Besonders fordernd: Pistolenschaden möglichst voll aufrüsten bzw. Maschinenpistolen-Munition aus Kapitel 10 aufheben.' if i == 11 else ''), 'Story'))
T += [
    ('Kein Problem', 'No Sweat!', 'bronze', 'Beende den Storymodus auf „Cake Walk“ (leicht).', 'Story abgeschlossen.',
     'Schwierigkeitsgrade stapeln sich: Ein Durchgang auf „Fixer“ (schwer) schaltet auch „Cake Walk“ und „Hired Gun“ frei.', 'Schwierigkeit'),
    ('Ein ganz normaler Arbeitstag', 'Business as Usual', 'silber', 'Beende den Storymodus auf „Hired Gun“ (normal).', 'Story abgeschlossen.',
     'Kommt mit „Fixer“ automatisch mit.', 'Schwierigkeit'),
    ('Harte Zeiten', 'Hard Time', 'gold', 'Beende den Storymodus auf „Fixer“ (schwer).', 'Kein Vorab-Durchgang nötig – „Fixer“ ist von Anfang an wählbar.',
     'Erster Durchgang laut Roadmap. Pistolen früh aufrüsten (Schaden und Feuerrate) – sie haben als einzige Waffe unendlich Munition.', 'Schwierigkeit'),
    ('Blut, Schweiß und Tränen', 'Blood, Sweat and Tears', 'gold', 'Beende den Storymodus auf „Femme Fatale“ (ultraschwer).',
     'Einmal durchgespielt – „Femme Fatale“ wird dadurch freigeschaltet.',
     'Nur der Schaden von Gegnern und Rubi ändert sich. Pistolen früh aufwerten, in Zeitlupe (Akrobatik) kämpfen, nicht auf Sammelobjekte achten, zügig durchspielen.', 'Schwierigkeit'),
    ('Schnelle Kills', 'Quick Kills', 'silber', 'Beende den Storymodus auf „Golden Bullets“.', 'Einmal durchgespielt – der Modus „Golden Bullets“ wird dadurch freigeschaltet.',
     'Gegner sterben mit einem Treffer, du nimmst aber viel mehr Schaden. Möglichst dauerhaft in der Zeitlupe bleiben. Ideal, um nebenbei Affen, Stilpunkte und Upgrades zu erledigen.', 'Schwierigkeit'),
    # Affen
    ('Neugieriger Affe!', 'Monkey Curious!', 'bronze', 'Sammle ein Affenspielzeug.', 'Keine.', 'Kommt mit dem ersten gefundenen Affenspielzeug.', 'Sammelobjekte'),
    ('Affenliebe!', 'Monkey Addict!', 'bronze', 'Sammle alle Affenspielzeuge eines Kapitels.', 'Keine.',
     'Alle Affen eines beliebigen Kapitels einsammeln. Geht auch später im Punktezählmodus per Kapitelwahl.', 'Sammelobjekte'),
    ('Von Affen besessen!', 'Monkey Obsessed!', 'silber', 'Sammle alle Affenspielzeuge im Spiel.', 'Keine – Kapitelwahl/Punktezählmodus nach dem ersten Durchgang erleichtern das Nachholen.',
     'Affen sind in der Nähe zu hören – Ton aufdrehen. Fehlende Affen im Punktezählmodus nachholen. Die Checkliste führt pro Kapitel mit; für die Fundorte die Videos im trophies.de-Leitfaden nutzen.', 'Sammelobjekte'),
    # Upgrades / Punkte
    ('Halte die Bilanz', 'Keep Your Balance', 'silber', 'Habe 50.000 Stilpunkte auf dem Konto (Storymodus).', 'Story-Durchgang, in dem du anfangs nichts ausgibst.',
     'Einfach im Storymodus sparen, bis 50.000 Stilpunkte auf dem Konto stehen – danach darfst du alles ausgeben. Stilpunkte gibt es für akrobatische Kills und Kombos. ' + SPAR, 'Upgrades'),
    ('Spontankäufer!!', 'Impulse Buyer!', 'bronze', 'Kaufe 3 beliebige Upgrades.', 'Genug Stilpunkte (rund 3.000).', 'Kommt beim ersten Einkauf im Storymodus fast von selbst.', 'Upgrades'),
    ('Hochbegabt!', 'Fully Capable!', 'silber', 'Kaufe alle Fähigkeiten-Upgrades für Rubi.', 'Genug Stilpunkte in einem Durchgang.', SPAR, 'Upgrades'),
    ('Optimal bestückt!', 'Fully Loaded!', 'silber', 'Kaufe alle Waffen-Upgrades für Rubi.', 'Genug Stilpunkte in einem Durchgang.', SPAR, 'Upgrades'),
    ('Kaufrausch!', 'Hey Big Spender!', 'silber', 'Kaufe alle Upgrades.', 'Alle Fähigkeiten- und Waffen-Upgrades; insgesamt etwa 65.000–70.000 Stilpunkte.',
     'Kommt mit dem letzten Upgrade. Erst die 50.000 für „Halte die Bilanz“ ansparen, dann alles kaufen. ' + SPAR, 'Upgrades'),
    # Boneyard
    ('Skorpion', 'Scorpio', 'silber', 'Töte alle Skorpione auf Rubis Flugzeugfriedhof.', 'Story abgeschlossen (Boneyard frei).',
     'Die Skorpione sind auf dem Flugzeugfriedhof verteilt (Kapitel 3 bzw. im Aufgabenmodus). Das Gelände systematisch absuchen.', 'Boneyard'),
    ('Die ersten Sporen!', 'Bonafied!', 'bronze', 'Erreiche in jeder Boneyard-Aufgabe mindestens Bronze.', 'Story abgeschlossen (Boneyard-Aufgaben frei).',
     'Kommt mit „Totaler Dickschädel“ automatisch mit.', 'Boneyard'),
    ('Sturkopf', 'Bone-Head', 'silber', 'Erreiche in jeder Boneyard-Aufgabe mindestens Silber.', 'Story abgeschlossen.', 'Kommt mit „Totaler Dickschädel“ automatisch mit.', 'Boneyard'),
    ('Totaler Dickschädel', 'Total Bone-Head', 'gold', 'Erreiche in jeder Boneyard-Aufgabe Gold.', 'Story abgeschlossen.',
     'Die schwerste Trophäe. Jede Strecke vorher einmal zum Kennenlernen laufen und die Reihenfolge der Ziele merken. Für die Parkour-Strecken (B-Line) braucht es fast perfekte Läufe – '
     'Routen-Videos helfen sehr. Beim Minigun-Teil durchgehend feuern (keine Überhitzung) und die Scheiben zuerst treffen, sie bringen die meisten Punkte. '
     'Die Medaillen aus den Waffen-Einführungen in der Story zählen NICHT – nur der Aufgabenmodus.', 'Boneyard'),
    # Punktezählmodus
    ('Zielpunktstand-Soll erfüllt!', 'Target Score Sampler!', 'bronze', 'Übertreffe den Zielpunktestand in einem Kapitel (Punktezählmodus).', 'Story abgeschlossen (Punktezählmodus frei).',
     'Kommt mit dem ersten geschafften Kapitel.', 'Punktezählmodus'),
    ('Zielpunktest. Wiederholungstäter', 'Target Score Needy!', 'silber', 'Übertreffe den Zielpunktestand in 3 Kapiteln (Punktezählmodus).', 'Story abgeschlossen.', 'Kommt nebenbei.', 'Punktezählmodus'),
    ('Zielpunktest. Die reinste Sucht', 'Target Score Junky!', 'gold', 'Übertreffe den Zielpunktestand in jedem Kapitel (Punktezählmodus).', 'Story abgeschlossen.',
     'Alle Waffen sind hier voll aufgerüstet. Kombos nicht abreißen lassen: Gegner nur in der Zeitlupe (Sprung, Rutschen, Wandlauf) töten, damit der Multiplikator steigt. '
     'Ideal zum gleichzeitigen Farmen der Waffen-Kills.', 'Punktezählmodus'),
    # Kills
    (None, 'Revolver Onslaught!', 'bronze', 'Töte insgesamt 200 Gegner mit Rubis Pistolen während der akrobatischen Zeitlupe.', 'Keine.', KILL, 'Kämpfe'),
    (None, 'Shotgun Wallop!', 'bronze', 'Töte insgesamt 200 Gegner mit Rubis Schrotflinten während der akrobatischen Zeitlupe.', 'Schrotflinten erhalten (Story).', KILL, 'Kämpfe'),
    (None, 'Full-Auto Frenzy!', 'bronze', 'Töte insgesamt 200 Gegner mit Rubis Maschinenpistolen während der akrobatischen Zeitlupe.', 'Maschinenpistolen erhalten (Story).', KILL, 'Kämpfe'),
    (None, 'Crossbow Blitz!', 'bronze', 'Töte insgesamt 200 Gegner mit Rubis Armbrüsten während der akrobatischen Zeitlupe.', 'Armbrüste erhalten (Story).', KILL, 'Kämpfe'),
    ('Säbelrassler', 'Cutting Edge Combat', 'bronze', 'Töte 200 Gegner mit akrobatischen Schwertangriffen.', 'Keine.', KILL, 'Kämpfe'),
    ('Nicht die Waffe tötet…', "Guns Don't Kill People", 'bronze', 'Töte 30 Gegner mit Umgebungsobjekten oder Explosionen.', 'Keine.',
     'Auf rote Fässer und andere explosive Objekte schießen, wenn Gegner daneben stehen. Kommt meist nebenbei.', 'Kämpfe'),
    ('Gruppentherapie', 'Group Therapy', 'bronze', 'Töte 3 Gegner gleichzeitig.', 'Keine.', 'Am einfachsten mit einem explodierenden Fass, wenn sich drei Gegner darum sammeln.', 'Kämpfe'),
    ('Geschützturmsyndrom', 'Turret Syndrome', 'bronze', 'Töte insgesamt 100 Gegner mit stationären Geschützen.', 'Keine.',
     'Jedes stationäre Geschütz in der Story benutzen (u. a. in den Fahrzeug-Abschnitten). Fehlt etwas, Kapitel mit Geschütz per Kapitelwahl wiederholen.', 'Kämpfe'),
]
TR = []
for n, (de, en, stufe, besch, vor, tipp, kat) in enumerate(T):
    t = {'id': f'wt_{n:02d}', 'psn_id': None, 'name': de or en, 'stufe': stufe, 'gs': None, 'beschreibung': besch, 'voraussetzung': vor, 'tipp': tipp,
         'kategorie': kat, 'gruppe': 'haupt', 'verpassbar': False}
    if de:
        t['name_en'] = en
    TR.append(t)
z = {s: sum(1 for t in TR if t['stufe'] == s) for s in ('platin', 'gold', 'silber', 'bronze')}
assert len(TR) == 41 and z == {'platin': 1, 'gold': 4, 'silber': 10, 'bronze': 26}, z

ROADMAP = [
    {'titel': '1. Story auf „Fixer“ (schwer)', 'text': 'Pistolen-Schaden und -Feuerrate laufend aufrüsten (unendlich Munition). In Kapitel 11 brauchst du starke Pistolen – sonst '
     'Maschinenpistolen-Munition aus Kapitel 10 aufsparen. Keine Gold-Medaillen in den Waffen-Einführungen jagen (zählen nicht für den Aufgabenmodus). '
     'Bringt Kapitel-Trophäen sowie „Kein Problem“, „Ein ganz normaler Arbeitstag“ und „Harte Zeiten“.'},
    {'titel': '2. Story auf „Femme Fatale“ (ultraschwer)', 'text': 'Nach dem ersten Durchgang frei. Nur der Schaden ändert sich. Zügig durchspielen, Sammelobjekte ignorieren, nebenbei Waffen-Kills sammeln.'},
    {'titel': '3. Story auf „Golden Bullets“', 'text': 'Ein-Treffer-Kills, aber viel Schaden für dich – in der Zeitlupe bleiben. In diesem Durchgang: alle Affenspielzeuge einsammeln, '
     'erst 50.000 Stilpunkte ansparen („Halte die Bilanz“) und danach alle Upgrades kaufen (Fähigkeiten, Waffen, alles).'},
    {'titel': '4. Punktezählmodus', 'text': 'In jedem Kapitel den Zielpunktestand übertreffen. Gleichzeitig fehlende Affen und Waffen-Kills nachholen.'},
    {'titel': '5. Boneyard', 'text': 'Alle Skorpione töten und in jeder Aufgabe Gold holen – Strecken üben, Routen-Videos nutzen.'},
    {'titel': '6. Aufräumen', 'text': 'Restliche Waffen-Kills im Punktezählmodus per Kapitelwahl farmen. Fehlen Upgrades oder die 50.000 Stilpunkte, einen neuen Story-Durchgang starten.'},
]
HINWEISE = [
    '41 Trophäen (1 Platin, 4 Gold, 10 Silber, 26 Bronze) · komplett offline · mindestens 3 Story-Durchgänge (Fixer, Femme Fatale, Golden Bullets) · Schwierigkeit etwa 7/10 · ca. 15–25 Stunden.',
    'Schwierigkeitsgrade stapeln sich: „Fixer“ zählt auch für „Cake Walk“ und „Hired Gun“. „Femme Fatale“ und „Golden Bullets“ werden erst nach einem Durchgang frei.',
    'Verpassbar? trophies.de führt die Upgrade- und Stilpunkt-Trophäen als verpassbar, weil sie an einen Story-Durchgang gebunden sind; endgültig verpassen kannst du sie nicht – im Zweifel neuen Durchgang starten.',
    'Punktezählmodus und Boneyard-Aufgaben werden nach einem Durchgang auf beliebigem Schwierigkeitsgrad frei.',
    'Die Xbox-360-Fassung hat abweichende Erfolge (u. a. 100 Kopfschüsse). Dieser Leitfaden folgt der PS3-Liste.',
]
json.dump({'spiel': 'wet', 'psn_suche': 'WET', 'forum_url': FORUM, 'standard_version': 'ps3',
           'zusammenfassung': f"{len(TR)} Trophäen · 1 Platin · {z['gold']} Gold · {z['silber']} Silber · {z['bronze']} Bronze · offline · 3+ Durchgänge",
           'gruppen': [{'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'}], 'roadmap': ROADMAP, 'hinweise': HINWEISE, 'trophaeen': TR},
          open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

KAT = [
    {'id': 'durchgaenge', 'name': 'Durchgänge', 'kurz': 'D', 'farbe': '#ffcf2e', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Die drei Story-Durchgänge laut Roadmap.',
     'eintraege': [{'id': 'd_fixer', 'name': 'Story auf „Fixer“ (schwer)', 'ort': 'Harte Zeiten · Ein ganz normaler Arbeitstag · Kein Problem', 'hinweis': ''},
                   {'id': 'd_femme', 'name': 'Story auf „Femme Fatale“ (ultraschwer)', 'ort': 'Blut, Schweiß und Tränen', 'hinweis': ''},
                   {'id': 'd_golden', 'name': 'Story auf „Golden Bullets“', 'ort': 'Schnelle Kills', 'hinweis': 'Affen + Stilpunkte + Upgrades in diesem Durchgang'}]},
    {'id': 'affen', 'name': 'Affenspielzeuge je Kapitel', 'kurz': 'A', 'farbe': '#ff7a2e', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Abhaken, sobald alle Affen eines Kapitels gefunden sind (Fortschritt im Kapitelmenü). Fehlende im Punktezählmodus nachholen.',
     'eintraege': [{'id': f'af_{i:02d}', 'name': f'Kapitel {i}: {en}', 'ort': f'Kapitel {i}', 'hinweis': 'Alle Affen gefunden'} for i, en in enumerate(KAPITEL, 1)]},
    {'id': 'punkte', 'name': 'Zielpunktestand je Kapitel', 'kurz': 'P', 'farbe': '#e8322e', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Punktezählmodus: Zielpunktestand in jedem Kapitel übertreffen.',
     'eintraege': [{'id': f'pz_{i:02d}', 'name': f'Kapitel {i}: {en}', 'ort': f'Kapitel {i}', 'hinweis': 'Zielpunktestand übertroffen'} for i, en in enumerate(KAPITEL, 1)]},
    {'id': 'kills', 'name': 'Kill-Zähler', 'kurz': 'K', 'typ': 'zaehler', 'farbe': '#c9c9c9', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Stand eintragen (im Spiel unter Statistiken einsehbar).',
     'eintraege': [{'id': 'k_pist', 'name': 'Pistolen in Zeitlupe', 'ziel': 200, 'ort': 'Revolver Onslaught!', 'hinweis': ''},
                   {'id': 'k_schrot', 'name': 'Schrotflinten in Zeitlupe', 'ziel': 200, 'ort': 'Shotgun Wallop!', 'hinweis': ''},
                   {'id': 'k_mp', 'name': 'Maschinenpistolen in Zeitlupe', 'ziel': 200, 'ort': 'Full-Auto Frenzy!', 'hinweis': ''},
                   {'id': 'k_arm', 'name': 'Armbrüste in Zeitlupe', 'ziel': 200, 'ort': 'Crossbow Blitz!', 'hinweis': ''},
                   {'id': 'k_schwert', 'name': 'Akrobatische Schwert-Kills', 'ziel': 200, 'ort': 'Säbelrassler', 'hinweis': ''},
                   {'id': 'k_geschuetz', 'name': 'Kills mit stationären Geschützen', 'ziel': 100, 'ort': 'Geschützturmsyndrom', 'hinweis': ''},
                   {'id': 'k_umgebung', 'name': 'Kills durch Umgebung/Explosionen', 'ziel': 30, 'ort': 'Nicht die Waffe tötet…', 'hinweis': ''},
                   {'id': 'k_stil', 'name': 'Stilpunkte auf dem Konto (in Tausend)', 'ziel': 50, 'ort': 'Halte die Bilanz', 'hinweis': ''}]},
    {'id': 'sonstiges', 'name': 'Upgrades & Boneyard', 'kurz': '•', 'farbe': '#ffe9a8', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Einmalige Ziele.',
     'eintraege': [{'id': 's_faeh', 'name': 'Alle Fähigkeiten-Upgrades gekauft', 'ort': 'Hochbegabt!', 'hinweis': ''},
                   {'id': 's_waffe', 'name': 'Alle Waffen-Upgrades gekauft', 'ort': 'Optimal bestückt!', 'hinweis': ''},
                   {'id': 's_skorp', 'name': 'Alle Skorpione auf dem Boneyard getötet', 'ort': 'Skorpion', 'hinweis': ''},
                   {'id': 's_gold', 'name': 'Gold in jeder Boneyard-Aufgabe', 'ort': 'Totaler Dickschädel', 'hinweis': ''},
                   {'id': 's_gruppe', 'name': '3 Gegner gleichzeitig getötet', 'ort': 'Gruppentherapie', 'hinweis': ''}]},
]
json.dump({'spiel': 'wet', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

SPIEL = {
    'id': 'wet', 'titel': 'WET', 'kurztitel': 'WET', 'theme': 'wet', 'genre': 'Third-Person-Action (Grindhouse-Stil)',
    'entwickler': 'Artificial Mind and Movement (A2M) · Publisher Bethesda Softworks', 'release': '2009', 'plattformen': ['PS3', 'Xbox 360'],
    'beschreibung': 'Die Auftragskillerin Rubi Malone springt, rutscht und schießt sich in Zeitlupe durch zwölf Kapitel im Stil alter Grindhouse-Filme – inklusive Filmrauschen, '
                    'Rockabilly-Soundtrack und blutroter Raserei-Abschnitte.',
    'kennzahlen_liste': [['Trophäen', len(TR), f"1 Platin · {z['gold']} Gold · {z['silber']} Silber · {z['bronze']} Bronze"], ['Kapitel', 12],
                         ['Durchgänge', '3+', 'Fixer, Femme Fatale, Golden Bullets'], ['Zeit', '15–25 h', 'Schwierigkeit 7/10'], ['Online', 0]],
    'hinweis': 'Nichts ist endgültig verpassbar, aber Stilpunkte („Halte die Bilanz“) und Upgrades hängen an einem Story-Durchgang – erst 50.000 ansparen, dann alles kaufen.',
    'cover': {'igdb_suche': 'WET'}, 'igdb_suche': 'WET',
    'versionen': [{'id': 'ps3', 'name': 'PS3', 'info': f'{len(TR)} Trophäen inkl. Platin', 'art': 'platin'},
                  {'id': 'x360', 'name': 'Xbox 360', 'info': 'Erfolge · 1000 G', 'art': 'erfolge', 'gamerscore': 1000}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Platin-Leitfaden', 'kicker': 'Leitfaden', 'text': 'Deutscher Leitfaden mit Roadmap und allen 41 Trophäen inkl. Voraussetzungen und Tipps – Fortschritt aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Platin-Checkliste', 'kicker': 'Checkliste', 'text': 'Durchgänge, Affen und Zielpunkte je Kapitel, Kill-Zähler, Upgrades und Boneyard zum Abhaken.', 'url': 'sammeln.html'},
    ],
    'links': [['Trophäen-Leitfaden (trophies.de)', FORUM], ['Roadmap & Trophy Guide (playstationtrophies.org)', 'https://www.playstationtrophies.org/forum/topic/20071-wet-road-map-and-trophy-guide/'],
              ['Trophy Guide (playstationtrophies.org)', 'https://www.playstationtrophies.org/game/wet/guide/']],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), z, '· Checkliste', {k['id']: len(k['eintraege']) for k in KAT})
