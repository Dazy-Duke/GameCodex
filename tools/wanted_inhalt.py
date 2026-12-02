"""Erzeugt die Inhalte für Wanted: Weapons of Fate (PS3) – content/wanted.

Eigener deutscher Platin-Leitfaden. Trophäennamen deutsch (trophies.de, EU-Version), englischer Name in name_en für den PSN-Abgleich.
Grundlagen (eigene Worte): trophies.de-Leitfaden Thema 2652 (EU-Version), englische Trophäenliste (StrategyWiki).
Die playstationtrophies.org-Guides waren beim Erstellen nicht abrufbar. Alles ohne Gewähr. Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import wanted_sammeln as WS

HIER = pathlib.Path(__file__).resolve().parent
OUT = HIER.parent / 'content' / 'wanted'
OUT.mkdir(parents=True, exist_ok=True)
FORUM = 'https://www.trophies.de/forum/thema/2652-troph%C3%A4en-leitfaden-wanted-weapons-of-fate-eu-version/'
CODE = 'Achtung: Binärcodes (Cheats) sperren laut trophies.de „Kurvenkugelexperte“ und „Schrapnellsturmexperte“ – Codes erst eingeben, wenn beide Trophäen da sind.'
STAPEL = 'Höhere Schwierigkeitsgrade zählen mit – laut trophies.de reichen insgesamt zwei Durchgänge (Attentäter und The Killer).'

T = [('Wanted-Meister', 'Wanted Master', 'platin', 'Du hast alle Wanted-Trophäen!', 'Alle 50 anderen Trophäen.', 'Kommt automatisch mit der letzten Trophäe.', 'Platin'),
     ('Ich habe das Sagen', 'I am in control', 'bronze', 'Schließe das erste Tutorial ab.', 'Keine.', 'Story – kommt automatisch.', 'Story'),
     ('Es liegt mir im Blut', 'I have it in my blood', 'bronze', 'Schließe das zweite Tutorial ab.', 'Erstes Tutorial.',
      'Story – kommt automatisch. Laut trophies.de wird sie teils erst nach dem dritten Tutorial freigeschaltet.', 'Story'),
     ('Keine Panikattacken mehr', 'No more anxiety attacks', 'bronze', 'Schließe das dritte Tutorial ab.', 'Zweites Tutorial.', 'Story – kommt automatisch.', 'Story')]
for d, de_d, en_d in [('leicht', 'Leicht', 'Easy'), ('attentaeter', 'Attentäter', 'Assassin'), ('killer', 'The Killer', 'The Killer')]:
    for a in range(1, 10):
        if a == 9:
            if d == 'leicht':
                T.append((None, 'Ready to play with the big boys', 'bronze', 'Schließe Akt 9 auf dem leichtesten Schwierigkeitsgrad ab.', 'Akt 8.', 'Story. ' + STAPEL, 'Akte'))
            elif d == 'attentaeter':
                T.append(('Fertig ausgebildeter Attentäter', 'Fully trained assassin', 'silber', 'Schließe Akt 9 auf „Attentäter“ ab.', 'Akt 8 auf Attentäter.',
                          'Erster Durchgang. Danach wird „The Killer“ freigeschaltet. ' + STAPEL, 'Akte'))
            else:
                T.append(('The Killer', 'The Killer', 'gold', 'Schließe Akt 9 auf „The Killer“ ab.', '„The Killer“ freigeschaltet (Spiel auf Attentäter beendet).',
                          'Zweiter Durchgang. Ruhig und aus der Deckung spielen, Kurvenkugeln und Zeitlupe gezielt einsetzen.', 'Akte'))
            continue
        T.append((f'Akt {a} abgeschlossen – {de_d}', f'Completed Act {a} - {en_d}', 'bronze', f'Schließe Akt {a} auf „{de_d}“ ab.',
                  ('Keine.' if d == 'leicht' else ('„The Killer“ freigeschaltet (Spiel auf Attentäter beendet).' if d == 'killer' else 'Keine.')) if a == 1 else
                  (f'Akt {a - 1} auf „{de_d}“.'),
                  'Story – kommt automatisch. ' + (STAPEL if d != 'killer' else ''), 'Akte'))
T += [
    ('Sammelwütig', 'Collector Nerd', 'bronze', 'Finde 10 Prämiengegenstände.', 'Keine.', 'Kommt beim Sammeln für „Alles gehortet“ nebenbei.', 'Sammelobjekte'),
    ('Alles gehortet', 'Compulsive Hoarder', 'bronze', 'Finde alle Prämiengegenstände.', 'Keine – Akte sind nach Abschluss einzeln wählbar.',
     'Es gibt 62 Prämiengegenstände (40 Konzeptzeichnungen, 11 Bilder, 4 Poster, 4 Team-Zitate, 3 Videos), verteilt auf alle neun Akte (Akt 4 hat nur einen). '
     'Sie schweben als leuchtende Zettel und werden sofort gespeichert – auch über Durchgänge und Kapitelwahl hinweg. Alle Fundorte mit Videozeit stehen in der Platin-Checkliste. '
     'Achtung bei Akt 3 Nr. 2 und Akt 6 Nr. 1–2: Dort gibt es keinen Rückweg, wenn du zu früh weitergehst bzw. den letzten Gegner tötest.', 'Sammelobjekte'),
    ('Mit Barry nicht zu vergleichen', 'Half the man Barry is', 'bronze', 'Töte Kathy, deine Ex-Freundin.', 'Akt 1.',
     'Im ersten Level vor dem Kampf gegen den SWAT-Anführer: Kathy steht im rechten von zwei Fenstern – auf sie schießen.', 'Sonstiges'),
    ('Töte einen, rette tausend Donuts', 'Kill One, Save a Thousand Donuts', 'bronze', 'Töte Janice, deine Ex-Chefin.', 'Akt 5.',
     'In Akt 5 die Treppe mit dem Glasgeländer hochgehen, zur gegenüberliegenden Seite zielen und auf die markierte Stelle am rechten Schreibtisch schießen.', 'Sonstiges'),
    ('Bumm!', 'Boom!', 'bronze', 'Töte eine explosive Ratte.', 'Keine.',
     'Kommt mit der ersten Ratte – die erste gibt es schon in Akt 1 direkt nach der Zeitlupen-Sequenz links in der Ecke.', 'Sammelobjekte'),
    ('Schädlingseliminator', 'Pest Exterminator', 'silber', 'Töte alle explosiven Ratten.', 'Keine – Akte einzeln wählbar.',
     'Sechs rot blinkende Ratten in den Akten 1, 3, 5, 7, 8 und 9 – alle Fundorte mit Videozeit in der Platin-Checkliste.', 'Sammelobjekte'),
    ('Kurvenkugellehrling', 'Bullet Curving Trainee', 'bronze', 'Töte 10 Gegner mit Kurvenkugeln.', 'Kurvenkugel freigeschaltet (Story).', 'Kommt nebenbei. ' + CODE, 'Kampf'),
    ('Kurvenkugelexperte', 'Bullet Curving Expert', 'silber', 'Töte 100 Gegner mit Kurvenkugeln.', 'Kurvenkugel; keine Binärcodes aktiv.',
     'Kurvenkugeln konsequent nutzen, sobald die Adrenalinleiste es erlaubt – sie zählen über alle Durchgänge. ' + CODE, 'Kampf'),
    ('Schrapnellsturmlehrling', 'Shrapnel Storm Trainee', 'bronze', 'Töte 10 Gegner mit explosiven Kugeln.', 'Explosive Kugel freigeschaltet (Story).', 'Kommt nebenbei. ' + CODE, 'Kampf'),
    ('Schrapnellsturmexperte', 'Shrapnel Storm Expert', 'silber', 'Töte 80 Gegner mit explosiven Kugeln.', 'Explosive Kugel; keine Binärcodes aktiv.',
     'Explosive Kugeln (Schrapnell) bei Gruppen einsetzen – zählt über alle Durchgänge. ' + CODE, 'Kampf'),
    ('Zwei sind immer besser als einer', 'Two is always better than one', 'bronze', 'Töte 2 Gegner gleichzeitig mit einer einzigen Kurvenkugel.', 'Kurvenkugel.',
     'Beide Gegner müssen beim Zielen grau hinterlegt (markiert) sein. Am besten im Endkampf des letzten Levels.', 'Kampf'),
    ('Gut, dass ich nicht da stand', "Glad I wasn't there", 'bronze', 'Töte 3 Gegner gleichzeitig mit einer explosiven Kugel.', 'Explosive Kugel.',
     'Am besten im Glockenturm im letzten Level – dort gibt es zwei bis drei passende Gelegenheiten.', 'Kampf'),
    ('Reflexe sind alles', 'All in the reflexes', 'bronze', 'Töte 3 Gegner in einer einzigen eQM-Zeitlupe.', 'Keine.',
     'Mit der Ausweichen-Taste (Dreieck) von Deckung zu Deckung springen – dabei geht es in die Zeitlupe. In dieser Phase drei Gegner treffen. Viele Gelegenheiten im Spiel.', 'Kampf'),
    ('Ganz nah und persönlich', 'Up close and personal', 'bronze', 'Töte 15 Gegner im Nahkampf.', 'Keine.',
     'Mit dem Messer im Nahkampf töten – am leichtesten in den ersten drei Akten.', 'Kampf'),
    ('Herzensbrecher', 'Heart Breaker', 'silber', 'Töte Araña ohne Maske mit Wesley auf „The Killer“.', '„The Killer“ freigeschaltet; Binärcode 01000011 (Wesley ohne Spezialanzug).',
     'Code 01000011 eingeben (Wesley ohne Spezialanzug) und Akt 7 auf „The Killer“ spielen. Laut trophies.de funktioniert dieser Code in der deutschen Version nicht – '
     'die EU-/internationale Fassung nutzen. Erst nach den Kurvenkugel- und Schrapnell-Trophäen machen. ' + CODE, 'Charaktere'),
    ('Unter alten Freunden', 'Between Old Friends', 'silber', 'Töte den Unsterblichen (The Immortal) mit Cross auf „The Killer“.', '„The Killer“ freigeschaltet; Binärcode 01010100 (Cross).',
     'Cross per Code 01010100 freischalten und Akt 9 auf „The Killer“ wählen. Lässt sich mit „Butcher wäre stolz“ und „Dr. Lobotomie“ kombinieren (siehe Roadmap). ' + CODE, 'Charaktere'),
    ('Untergebene bestrafen', 'Punishing Subordinates', 'silber', 'Töte den Russen mit Pekwarsky im Nahkampf auf „The Killer“.', '„The Killer“ freigeschaltet.',
     'Akt 3 auf „The Killer“ (mit dem Unsterblichen/Pekwarsky). Zuerst den Schützen hinter der Kiste hinter dem Russen ausschalten, dann über die kleine Treppe zum Russen laufen und ihn mit dem Messer töten.', 'Charaktere'),
    ('Butcher wäre stolz', 'Butcher would be proud', 'silber', 'Beende das Spiel im „Nahkampfmodus“ (beliebiger Schwierigkeitsgrad).', 'Spiel einmal beendet (Modus frei).',
     'Trick: Nahkampfmodus wählen, Akt 1 bis zur dritten Videosequenz spielen, Start → Hauptmenü. Dann im selben Schwierigkeitsgrad Akt 9 wählen und den Unsterblichen töten. '
     'Akt 9 selbst wird dabei nicht im Nahkampfmodus gespielt.', 'Modi'),
    ('Dr. Lobotomie', 'Dr. Lobotomy', 'silber', 'Beende das Spiel im „Kopfschussmodus“ (beliebiger Schwierigkeitsgrad).', 'Spiel einmal beendet (Modus frei).',
     'Gleicher Trick wie bei „Butcher wäre stolz“, nur mit dem Kopfschussmodus.', 'Modi'),
    ('Fang mich doch!', 'Catch me if you can', 'gold', 'Erreiche den 1. Platz in der „Gegen die Uhr“-Rangliste.', 'Spiel einmal beendet (Modus frei).',
     'Trick: „Gegen die Uhr“ starten, bis zum ersten Checkpoint laufen, ins Hauptmenü und Akt 9 auf „The Killer“ spielen und den Unsterblichen töten. Der letzte Akt hat rund '
     '45 Minuten Zeit; die Zeit zählt ab den Checkpoints.', 'Modi'),
]
TR = []
for n, (de, en, stufe, besch, vor, tipp, kat) in enumerate(T):
    t = {'id': f'wo_{n:02d}', 'psn_id': None, 'name': de or en, 'stufe': stufe, 'gs': None, 'beschreibung': besch, 'voraussetzung': vor, 'tipp': tipp.strip(),
         'kategorie': kat, 'gruppe': 'haupt', 'verpassbar': False}
    if de and de != en:
        t['name_en'] = en
    TR.append(t)
z = {s: sum(1 for t in TR if t['stufe'] == s) for s in ('platin', 'gold', 'silber', 'bronze')}
assert len(TR) == 51 and z == {'platin': 1, 'gold': 2, 'silber': 9, 'bronze': 39}, z

ROADMAP = [
    {'titel': '1. Früh: Nahkampf', 'text': '15 Messer-Kills für „Ganz nah und persönlich“ in den ersten drei Akten erledigen – dort am leichtesten. Tutorials und Akt-Trophäen kommen automatisch.'},
    {'titel': '2. Durchgang „Attentäter“', 'text': 'Alle neun Akte beenden – zählt auch für „Leicht“. Dabei Prämiengegenstände, explosive Ratten, Kathy (Akt 1) und Janice (Akt 5) mitnehmen. '
     'Danach wird „The Killer“ frei.'},
    {'titel': '3. Durchgang „The Killer“', 'text': 'Alle Akte beenden. Fehlende Sammelobjekte, Kurvenkugel- und Schrapnell-Kills sowie „Untergebene bestrafen“ (Akt 3) erledigen. '
     'Erst wenn die beiden Experten-Trophäen da sind: Binärcodes für Cross und Wesley ohne Anzug eingeben und die Charakter-Trophäen holen.'},
    {'titel': '4. Kopfschuss- und Nahkampfmodus', 'text': 'Modus wählen, Akt 1 bis zur dritten Videosequenz spielen, ins Hauptmenü, Akt 9 im selben Schwierigkeitsgrad wählen und den Unsterblichen töten. '
     'Je einmal für Nahkampf- und Kopfschussmodus – mit Cross auf „The Killer“ gleich zusammen mit „Unter alten Freunden“.'},
    {'titel': '5. Gegen die Uhr', 'text': 'Modus starten, bis zum ersten Checkpoint, ins Hauptmenü, Akt 9 auf „The Killer“ spielen – rund 45 Minuten Zeit ab den Checkpoints.'},
]
HINWEISE = [
    '51 Trophäen (1 Platin, 2 Gold, 9 Silber, 39 Bronze) · komplett offline · nichts verpassbar · zwei Durchgänge (Attentäter, The Killer).',
    'Schwierigkeitsgrade: Leicht, Attentäter, The Killer. „The Killer“ wird durch das Beenden auf „Attentäter“ freigeschaltet.',
    CODE,
    'Doppel-Platin ist möglich: Es gibt eine deutsche und eine internationale (EU-)Trophäenliste. In der deutschen Version funktioniert der Code für Wesley ohne Anzug (Herzensbrecher) laut trophies.de nicht.',
    'Akte lassen sich nach Abschluss einzeln wählen; Sammelobjekte bleiben gespeichert und können per Kapitelwahl nachgeholt werden.',
]
json.dump({'spiel': 'wanted', 'psn_suche': 'Wanted: Weapons of Fate', 'forum_url': FORUM, 'standard_version': 'ps3_eu',
           'zusammenfassung': f"{len(TR)} Trophäen · 1 Platin · {z['gold']} Gold · {z['silber']} Silber · {z['bronze']} Bronze · offline · 2 Durchgänge",
           'gruppen': [{'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'}], 'roadmap': ROADMAP, 'hinweise': HINWEISE, 'trophaeen': TR},
          open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

AKT = {a: (t, y) for a, t, y in WS.AKTE}
NR = {}


def obj(i, o):
    akt, typ, zeit, ort, warn = o
    NR[akt] = NR.get(akt, 0) + 1
    m, sek = zeit.split(':')
    return {'id': f'so_{akt}_{NR[akt]:02d}', 'nr': NR[akt], 'name': f'Akt {akt} · Nr. {NR[akt]} – {typ}', 'region': f'Akt {akt}: {AKT[akt][0]}', 'ort': ort,
            'hinweis': ('⚠ ' + warn) if warn else '',
            'link': [[f'Video Akt {akt} ({zeit})', f'https://www.youtube.com/watch?v={AKT[akt][1]}&t={int(m) * 60 + int(sek)}s']]}


KAT = [
    {'id': 'durchgaenge', 'name': 'Durchgänge & Modi', 'kurz': 'D', 'farbe': '#d6202a', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Die zwei Durchgänge und die drei Modus-Tricks.',
     'eintraege': [{'id': 'd_att', 'name': 'Durchgang „Attentäter“', 'ort': 'Fertig ausgebildeter Attentäter (+ Leicht)', 'hinweis': ''},
                   {'id': 'd_kil', 'name': 'Durchgang „The Killer“', 'ort': 'The Killer', 'hinweis': ''},
                   {'id': 'd_nah', 'name': 'Nahkampfmodus (Trick)', 'ort': 'Butcher wäre stolz', 'hinweis': ''},
                   {'id': 'd_kopf', 'name': 'Kopfschussmodus (Trick)', 'ort': 'Dr. Lobotomie', 'hinweis': ''},
                   {'id': 'd_uhr', 'name': 'Gegen die Uhr – Platz 1', 'ort': 'Fang mich doch!', 'hinweis': ''}]},
    {'id': 'praemien', 'name': 'Prämiengegenstände', 'kurz': 'P', 'farbe': '#e8b04a', 'trophaee': None, 'quelle': 'Collectible & Rat Guide von solstice (playstationtrophies.org), übersetzt',
     'beschreibung': '62 Prämiengegenstände (schwebende, leuchtende Zettel): 40 Konzeptzeichnungen, 11 Bilder, 4 Poster, 4 Team-Zitate, 3 Videos. Jeder Fund wird sofort gespeichert – '
                     'auch über Durchgänge und Kapitelwahl hinweg. Videozeit = Stelle im verlinkten Video des Akts.',
     'eintraege': [obj(i, o) for i, o in enumerate(WS.OBJ) if o[1] != WS.R]},
    {'id': 'ratten', 'name': 'Explosive Ratten', 'kurz': 'R', 'farbe': '#ff4a3a', 'trophaee': None, 'quelle': 'Collectible & Rat Guide von solstice (playstationtrophies.org), übersetzt',
     'beschreibung': '6 rot blinkende Ratten mit Sprengsatz – einfach abschießen.',
     'eintraege': [obj(i, o) for i, o in enumerate(WS.OBJ) if o[1] == WS.R]},
    {'id': 'zaehler', 'name': 'Kill-Zähler', 'kurz': '#', 'typ': 'zaehler', 'farbe': '#bbbbbb', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Stand selbst eintragen.',
     'eintraege': [{'id': 'z_kurve', 'name': 'Kills mit Kurvenkugeln', 'ziel': 100, 'ort': 'Kurvenkugelexperte', 'hinweis': ''},
                   {'id': 'z_schrap', 'name': 'Kills mit explosiven Kugeln', 'ziel': 80, 'ort': 'Schrapnellsturmexperte', 'hinweis': ''},
                   {'id': 'z_nah', 'name': 'Nahkampf-Kills', 'ziel': 15, 'ort': 'Ganz nah und persönlich', 'hinweis': ''}]},
    {'id': 'einzel', 'name': 'Einzelaufgaben', 'kurz': '•', 'farbe': '#f2e6d6', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Einmalige Ziele.',
     'eintraege': [{'id': 'e_kathy', 'name': 'Kathy getötet (Akt 1)', 'ort': 'Mit Barry nicht zu vergleichen', 'hinweis': ''},
                   {'id': 'e_janice', 'name': 'Janice getötet (Akt 5)', 'ort': 'Töte einen, rette tausend Donuts', 'hinweis': ''},
                   {'id': 'e_zwei', 'name': '2 Gegner mit einer Kurvenkugel', 'ort': 'Zwei sind immer besser als einer', 'hinweis': ''},
                   {'id': 'e_drei', 'name': '3 Gegner mit einer explosiven Kugel', 'ort': 'Gut, dass ich nicht da stand', 'hinweis': ''},
                   {'id': 'e_eqm', 'name': '3 Gegner in einer eQM-Zeitlupe', 'ort': 'Reflexe sind alles', 'hinweis': ''},
                   {'id': 'e_russe', 'name': 'Russe mit Pekwarsky im Nahkampf (Akt 3, The Killer)', 'ort': 'Untergebene bestrafen', 'hinweis': ''},
                   {'id': 'e_cross', 'name': 'Unsterblicher mit Cross (Akt 9, The Killer)', 'ort': 'Unter alten Freunden', 'hinweis': 'Code 01010100'},
                   {'id': 'e_arana', 'name': 'Araña mit Wesley ohne Anzug (Akt 7, The Killer)', 'ort': 'Herzensbrecher', 'hinweis': 'Code 01000011 – nicht in der deutschen Version'}]},
]
json.dump({'spiel': 'wanted', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

SPIEL = {
    'id': 'wanted', 'titel': 'Wanted: Weapons of Fate', 'kurztitel': 'Wanted', 'theme': 'wanted', 'genre': 'Third-Person-Shooter (Deckung, Kurvenkugeln)',
    'entwickler': 'GRIN · Publisher Warner Bros. Interactive', 'release': '2009', 'plattformen': ['PS3', 'Xbox 360', 'PC'],
    'beschreibung': 'Die Fortsetzung zum Kinofilm „Wanted“: Wesley Gibson jagt in neun Akten die Bruderschaft der Killer – mit gekrümmten Kugeln, explosiven Schüssen, '
                    'Deckungssprüngen in Zeitlupe und Rückblenden mit seinem Vater Cross.',
    'kennzahlen_liste': [['Trophäen', len(TR), f"1 Platin · {z['gold']} Gold · {z['silber']} Silber · {z['bronze']} Bronze"], ['Akte', 9],
                         ['Durchgänge', 2, 'Attentäter + The Killer'], ['Verpassbar', 0], ['Online', 0]],
    'hinweis': 'Binärcodes (Cheats) sperren „Kurvenkugelexperte“ und „Schrapnellsturmexperte“ – erst danach eingeben. Den Code für „Herzensbrecher“ (Wesley ohne Anzug) gibt es laut trophies.de nicht in der deutschen Version.',
    'cover': {'igdb_suche': 'Wanted: Weapons of Fate'}, 'igdb_suche': 'Wanted: Weapons of Fate',
    'versionen': [{'id': 'ps3_eu', 'name': 'PS3 (EU/international)', 'info': f'{len(TR)} Trophäen inkl. Platin', 'art': 'platin'},
                  {'id': 'ps3_de', 'name': 'PS3 (deutsche Version)', 'info': 'Eigene Trophäenliste – Doppel-Platin möglich', 'art': 'platin'},
                  {'id': 'x360', 'name': 'Xbox 360', 'info': 'Erfolge · 1000 G', 'art': 'erfolge', 'gamerscore': 1000}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Platin-Leitfaden', 'kicker': 'Leitfaden', 'text': 'Deutscher Leitfaden mit Roadmap, allen 51 Trophäen samt Voraussetzungen und Tipps – Fortschritt aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Platin-Checkliste', 'kicker': 'Checkliste', 'text': 'Durchgänge und Modus-Tricks, alle 62 Prämiengegenstände und 6 Ratten mit deutscher Fundortbeschreibung und Video, Kill-Zähler und Einzelaufgaben.', 'url': 'sammeln.html'},
    ],
    'links': [['Trophäen-Leitfaden EU-Version (trophies.de)', FORUM], ['Trophy Guide (playstationtrophies.org)', 'https://www.playstationtrophies.org/game/wanted-weapons-of-fate/guide/'],
              ['Trophy Guide deutsche Version (playstationtrophies.org)', 'https://www.playstationtrophies.org/game/wanted-weapons-of-fate-german/guide/']],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), z, '· Checkliste', {k['id']: len(k['eintraege']) for k in KAT})
