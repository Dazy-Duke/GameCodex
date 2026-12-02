"""Erzeugt die Inhalte für Fallout 3 (content/fallout3).

Quellen (Stand Dez. 2026):
  - Trophäen: trophies.de-Leitfaden (51 Hauptspiel + 22 DLC, deutsche Namen), Tipps in eigenen Worten
  - Sammelobjekte/Quests: koalanis/fallout3-checklist (GitHub, CSV) – Orte, Mengen, Questgeber
  - Kartenpositionen: lostgamer.io (fo3_karte.py), Fundorttexte: Fallout-Wiki (deutsch)
Alles ohne Gewähr. Copyright (c) 2026 by: Sascha Pick
"""
import csv, json, os, re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import fo3_karte as KA

HIER = pathlib.Path(__file__).resolve().parent
SRC = pathlib.Path(os.environ.get('FO3SRC', '/home/claude/fo3src/koalanis_fallout3-checklist/src/data'))
OUT = HIER.parent / 'content' / 'fallout3'
OUT.mkdir(parents=True, exist_ok=True)
FORUM = 'https://www.trophies.de/forum/thema/1486-troph%C3%A4en-leitfaden-fallout-3/'
COL = list(csv.DictReader(open(SRC / 'collectables.csv', encoding='utf-8')))
QU = list(csv.DictReader(open(SRC / 'quests.csv', encoding='utf-8')))
DLC = {'main': 'Hauptspiel', '': 'Hauptspiel', 'operation_anchorage': 'Operation Anchorage', 'the_pitt': 'The Pitt', 'broken_steel': 'Broken Steel',
       'point_lookout': 'Point Lookout', 'mothership_zeta': 'Mothership Zeta', 'zeta': 'Mothership Zeta'}


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


# ------------------------------------------------------------ Trophäen (Name, Stufe, Beschreibung, Tipp, Kategorie, verpassbar, Gruppe)
T = [
    ('Platin', 'platin', 'Erhalte alle anderen Trophäen des Hauptspiels (ohne DLC).', 'Kommt automatisch.', 'Platin', False, 'haupt'),
    ('Vault-101-Bürgerpreis', 'bronze', 'Erhalte den Pip-Boy 3000.', 'Automatisch bei der Geburtstagsfeier.', 'Story', False, 'haupt'),
    ('G.O.A.T. Whisperer', 'bronze', 'Schließe den G.O.A.T.-Test ab.', 'Den Test selbst beantworten – lehnst du bei Mr. Brotch ab, gibt es die Trophäe nicht. Hängt der Test, neu laden.', 'Story', True, 'haupt'),
    ('Flucht!', 'bronze', 'Verlasse Vault 101.', 'Story.', 'Story', False, 'haupt'),
    ('Der Tritt in Seine Fußstapfen', 'bronze', 'Sprich zum ersten Mal mit Three Dog bei Galaxy News Radio.', 'Story.', 'Story', False, 'haupt'),
    ('Galaxy News Radio', 'bronze', 'Schließe die Quest „Galaxy News Radio“ ab.', 'Story.', 'Story', False, 'haupt'),
    ('Wissenschaftliche Anstrengungen', 'bronze', 'Sprich mit Dr. Li und betritt die Kapsel in Vault 112.', 'Bekannt fehlerhaft – vorher speichern. Notfalls Spieldaten neu installieren.', 'Story', False, 'haupt'),
    ('Tranquility Lane', 'bronze', 'Schließe die Quest „Tranquility Lane“ ab.', 'Story.', 'Story', False, 'haupt'),
    ('Das Wasser des Lebens', 'bronze', 'Schließe die Quest „Das Wasser des Lebens“ ab.', 'Story.', 'Story', False, 'haupt'),
    ('Die Spur wird aufgenommen', 'bronze', 'Schließe die Quest „Die Spur wird aufgenommen“ ab.', 'Story.', 'Story', False, 'haupt'),
    ('Rettung aus dem Paradies', 'bronze', 'Schließe die Quest „Rettung aus dem Paradies“ ab.', 'Den Bürgermeister von Little Lamplight nicht per Sprache überreden. Kinder bei Eulogy Jones in Paradise Falls freikaufen, nach Little Lamplight reisen und mit einem Kind sprechen.', 'Nebenquest', False, 'haupt'),
    ('Suche nach dem Garten Eden', 'bronze', 'Schließe die Quest „Suche nach dem Garten Eden“ ab.', 'Story.', 'Story', False, 'haupt'),
    ('Der amerikanische Traum', 'bronze', 'Schließe die Quest „Der amerikanische Traum“ ab.', 'Story.', 'Story', False, 'haupt'),
    ('Big Trouble in Big Town', 'bronze', 'Befreie die Gefangenen in der Polizeistation – Red muss überleben.', 'Ist Red versklavt worden, die Schlüssel bei den Händlern in Paradise Falls holen.', 'Nebenquest', True, 'haupt'),
    ('Der übermenschliche Gambit', 'bronze', 'Beende den Kampf in Canterbury Commons und melde dich beim Bürgermeister.', 'Egal wie es ausgeht.', 'Nebenquest', True, 'haupt'),
    ('Das Ödland-Überlebenshandbuch', 'bronze', 'Erledige Moiras neun Teilaufgaben.', 'Reihenfolge egal; manche lassen sich mit hoher Sprache abkürzen.', 'Nebenquest', True, 'haupt'),
    ('Formicula!', 'bronze', 'Finde Bryan Wilks\' Vater, töte die Ameisen und entscheide über Bryans Zukunft.', 'Bryan versteckt sich in einer Telefonzelle im Nordwesten von Grayditch.', 'Nebenquest', True, 'haupt'),
    ('Der Nuka Cola-Wettbewerb', 'bronze', 'Bringe Sierra in Girdershade 30 Nuka-Cola Quantum.', 'Bekannt fehlerhaft – vor der Abgabe speichern. Quantum nie verkaufen (siehe Checkliste).', 'Nebenquest', True, 'haupt'),
    ('Staatsoberhaupt', 'bronze', 'Schließe die Quest um Hannibal und das Lincoln Memorial ab.', 'Hannibal im Tempel der Union ansprechen; die Seitenwahl ist egal.', 'Nebenquest', True, 'haupt'),
    ('Der vervielfältigte Mensch', 'bronze', 'Sprich mit Dr. Zimmer und schließe die Quest ab.', 'Ausgang egal.', 'Nebenquest', True, 'haupt'),
    ('Blutsverwandtschaft', 'bronze', 'Bring Lucy Wests Brief nach Arefu und finde die Familie in der U-Bahn.', 'Entscheidungen egal.', 'Nebenquest', True, 'haupt'),
    ('Oasis', 'bronze', 'Schließe die Quest „Oasis“ ab.', 'Zum Tor von Oasis auf dem Plateau nördlich von Vault 112 – die Wahl beeinflusst nur die Belohnung.', 'Nebenquest', True, 'haupt'),
    ('Die Kraft des Atoms', 'bronze', 'Entschärfe oder zünde die Bombe in Megaton.', 'Mit Lucas Simms oder Mr. Burke sprechen. Entschärfen = gutes, Zünden = schlechtes Karma.', 'Nebenquest', True, 'haupt'),
    ('Tenpenny Tower', 'bronze', 'Schließe die Quest „Tenpenny Tower“ ab.', 'Über die Gegensprechanlage hinein, mit Chief Gustavo sprechen. Seite egal.', 'Nebenquest', True, 'haupt'),
    ('Alles rein geschäftlich', 'bronze', 'Lerne von Grouse das Versklaven und versklave jemanden.', 'Ganz zum Schluss erledigen – das Opfer ist zufällig und könnte für andere Quests gebraucht werden.', 'Nebenquest', True, 'haupt'),
    ('Schieß auf den Kopf', 'bronze', 'Gib Mr. Crowleys Schlüssel in Underworld ab.', 'Stehlen klappt auch.', 'Nebenquest', True, 'haupt'),
    ('Der Raub der Unabhängigkeit', 'bronze', 'Gib die Unabhängigkeitserklärung aus dem Nationalarchiv ab.', 'Start bei Abraham Washington in Rivet City.', 'Nebenquest', True, 'haupt'),
    ('Ärger an der Heimfront', 'bronze', 'Folge dem Notruf von Vault 101 und löse die Probleme dort.', 'Die Frequenz verschwindet, wenn du nach „Das Wasser des Lebens“ zu lange wartest.', 'Nebenquest', True, 'haupt'),
    ('Agathas Lied', 'bronze', 'Finde die Geige in Vault 92 und bring sie Agatha.', 'Agathas Haus liegt östlich des Eisenbahnfriedhofs bei Meresti.', 'Nebenquest', True, 'haupt'),
    ('Reillys Rangers', 'bronze', 'Rette Reillys Rangers im Statesman Hotel.', 'Das Dach erreichst du durch das Krankenhaus.', 'Nebenquest', True, 'haupt'),
    ('Reaver', 'bronze', 'Erreiche Stufe 8 mit schlechtem Karma.', 'Vor dem Stufenaufstieg speichern und Karma passend einstellen.', 'Karma', True, 'haupt'),
    ('Söldner', 'bronze', 'Erreiche Stufe 8 mit neutralem Karma.', 'Wie oben.', 'Karma', True, 'haupt'),
    ('Protektor', 'bronze', 'Erreiche Stufe 8 mit gutem Karma.', 'Wie oben.', 'Karma', True, 'haupt'),
    ('Vorbote des Krieges', 'bronze', 'Erreiche Stufe 14 mit schlechtem Karma.', 'Wie oben.', 'Karma', True, 'haupt'),
    ('Held der Überlebenskunst', 'bronze', 'Erreiche Stufe 14 mit neutralem Karma.', 'Wie oben.', 'Karma', True, 'haupt'),
    ('Friedensbotschafter', 'bronze', 'Erreiche Stufe 14 mit gutem Karma.', 'Wie oben.', 'Karma', True, 'haupt'),
    ('Schlechter Teamplayer', 'bronze', 'Töte 300 Menschen.', 'Kommt nebenbei.', 'Kampf', False, 'haupt'),
    ('Schlächter der Bestien', 'bronze', 'Töte 300 Kreaturen.', 'Kommt nebenbei.', 'Kampf', False, 'haupt'),
    ('Wahnsinniger Witzbold', 'bronze', 'Stecke jemandem per Taschendiebstahl eine Granate oder Mine zu.', 'Hohes Schleichen und Taschendiebstahl. Zählt auch, wenn du erwischt wirst.', 'Sonstiges', False, 'haupt'),
    ('Bring ihn zurück!', 'silber', 'Schließe die Quest „Bring ihn zurück!“ ab.', 'Story.', 'Story', False, 'haupt'),
    ('Geißel der Menschheit', 'silber', 'Erreiche Stufe 20 mit schlechtem Karma.', 'Vor dem Stufenaufstieg speichern.', 'Karma', True, 'haupt'),
    ('Paradigma der Menschheit', 'silber', 'Erreiche Stufe 20 mit neutralem Karma.', 'Wie oben.', 'Karma', True, 'haupt'),
    ('Letzte Hoffnung der Menschheit', 'silber', 'Erreiche Stufe 20 mit gutem Karma.', 'Wie oben.', 'Karma', True, 'haupt'),
    ('Waffenschmied', 'silber', 'Baue jede der 7 Spezialwaffen an einer Werkbank.', 'Für jede brauchst du einen Schaltplan (siehe Checkliste). Weitere Pläne verbessern die Haltbarkeit.', 'Sammeln', False, 'haupt'),
    ('Teufel mit der silbernen Zunge', 'silber', 'Gewinne 50 Sprachproben.', 'Vor jeder Probe speichern. Der Witz in Little Lamplight lässt sich wiederholen.', 'Sonstiges', False, 'haupt'),
    ('Datenklauspezialist', 'silber', 'Hacke 50 Terminals.', 'Nach dem dritten Fehlversuch abmelden – die Versuche setzen sich zurück.', 'Sonstiges', True, 'haupt'),
    ('Nur Feiglinge brauchen Schlüssel', 'silber', 'Knacke 50 Schlösser.', 'Tresor im Wartungsraum von Farragut West: knacken, per Terminal wieder verschließen, wiederholen.', 'Sonstiges', False, 'haupt'),
    ('Ein-Mann-Spähertrupp', 'silber', 'Entdecke 100 Orte.', 'Ein Extra auf Stufe 20 deckt alle Orte auf.', 'Sonstiges', False, 'haupt'),
    ('Ja, ich spiele mit Puppen', 'silber', 'Finde 10 Vault-Tec-Wackelköpfe.', 'Siehe Checkliste „Wackelköpfe“.', 'Sammeln', False, 'haupt'),
    ('Je größer, desto …', 'gold', 'Töte alle fünf Supermutanten-Behemoths.', 'Einer bei Galaxy News Radio (Story); die übrigen liegen verteilt – siehe Leitfaden auf trophies.de.', 'Kampf', False, 'haupt'),
    ('Vault-Tec-Generaldirektor', 'gold', 'Finde alle 20 Wackelköpfe.', 'Den Medizin-Wackelkopf in Vault 101 vor der Flucht mitnehmen – siehe Checkliste.', 'Sammeln', True, 'haupt'),
    ('Teufel', 'bronze', 'Erreiche Stufe 30 mit schlechtem Karma.', 'Ab Stufe 25 gibt es Karma-Extras: vor dem Aufstieg speichern und passend wählen.', 'Karma', True, 'bs'),
    ('Wahrhafter Sterblicher', 'bronze', 'Erreiche Stufe 30 mit neutralem Karma.', 'Wie oben.', 'Karma', True, 'bs'),
    ('Messias', 'bronze', 'Erreiche Stufe 30 mit gutem Karma.', 'Wie oben.', 'Karma', True, 'bs'),
    ('Tod von oben', 'silber', 'Schließe die Quest „Tod von oben“ ab.', 'Story von Broken Steel.', 'Story', False, 'bs'),
    ('Schreckfaktor', 'silber', 'Schließe die Quest „Schreckfaktor“ ab.', 'Story von Broken Steel.', 'Story', False, 'bs'),
    ('Wer wagt, gewinnt', 'gold', 'Schließe die Quest „Wer wagt, gewinnt“ ab.', 'Story von Broken Steel.', 'Story', False, 'bs'),
    ('Hilfe für die Ausgestoßenen', 'silber', 'Schließe die Quest „Hilfe für die Ausgestoßenen“ ab.', 'Startet per Funkspruch – endet beim Start der Simulation an Bailey\'s Crossroads.', 'Story', False, 'oa'),
    ('Die Geschütze von Anchorage', 'silber', 'Schließe die Quest „Die Geschütze von Anchorage“ ab.', 'Story.', 'Story', False, 'oa'),
    ('Bahnbrecher', 'silber', 'Schließe die Quest „Bahnbrecher“ ab.', 'Nach „Die Geschütze von Anchorage“ mit Lt. Morgan und dem Sergeant sprechen, das Ziel „chinesischer Horchposten“ wählen.', 'Story', False, 'oa'),
    ('Operation: Anchorage!', 'gold', 'Schließe die Quest „Operation: Anchorage!“ ab.', 'Story.', 'Story', False, 'oa'),
    ('Nach Pitt', 'silber', 'Schließe die Quest „Nach Pitt“ ab.', 'Story.', 'Story', False, 'pitt'),
    ('Ungeschützte Arbeitsbedingungen', 'silber', 'Schließe die Quest „Ungeschützte Arbeitsbedingungen“ ab.', 'Story.', 'Story', False, 'pitt'),
    ('Werksarbeiter', 'silber', 'Bring Everett alle 100 Rohstahlbarren.', 'Siehe Zähler in der Checkliste; Gespräch mit Everett beenden.', 'Sammeln', False, 'pitt'),
    ('Freie Arbeit', 'gold', 'Schließe die Quest „Freie Arbeit“ ab.', 'Alle Ausrüstung mitnehmen – du kannst nicht zurück. Pitt lässt sich erst nach dem Ende verlassen.', 'Story', False, 'pitt'),
    ('Einheimische Eigenarten', 'silber', 'Schließe die Quest „Einheimische Eigenarten“ ab.', 'Story.', 'Story', False, 'pl'),
    ('Von Geistern umgeben', 'silber', 'Schließe die Quest „Von Geistern umgeben“ ab.', 'Story.', 'Story', False, 'pl'),
    ('Moorwanderer', 'silber', 'Entdecke alle Orte in Point Lookout.', 'Karte von Point Lookout nutzen.', 'Erkunden', False, 'pl'),
    ('Begegnung der Gehirne', 'gold', 'Schließe die Quest „Begegnung der Gehirne“ ab.', 'Story.', 'Story', False, 'pl'),
    ('Nicht von dieser Welt', 'silber', 'Schließe die Quest „Nicht von dieser Welt“ ab.', 'Story.', 'Story', False, 'zeta'),
    ('Im Sternenhimmel', 'silber', 'Schließe die Quest „Im Sternenhimmel“ ab.', 'Story.', 'Story', False, 'zeta'),
    ('Das außerirdische Archiv', 'silber', 'Sammle alle Aufnahmen der Entführten.', 'Nach dem Maschinenraum per Teleporter zum Wartungsdeck. Zerstörst du alle drei Generatoren, ist der Teleporter weg und die letzte Aufnahme unerreichbar! Siehe Checkliste.', 'Sammeln', True, 'zeta'),
    ('Die Galaxie ist nicht groß genug', 'gold', 'Schließe die Quest „Die Galaxie ist nicht groß genug“ ab.', 'Story.', 'Story', False, 'zeta'),
]
TR = []
for n, (name, stufe, besch, tipp, kat, verp, gr) in enumerate(T):
    e = {'id': f'fo3_{n:02d}', 'psn_id': None, 'name': name, 'stufe': stufe, 'gs': None, 'beschreibung': besch, 'tipp': tipp, 'kategorie': kat,
         'gruppe': gr, 'verpassbar': verp}
    if stufe == 'platin':
        e['nur_ps'] = True
    TR.append(e)
haupt = [t for t in TR if t['gruppe'] == 'haupt']
z = {s: sum(1 for t in haupt if t['stufe'] == s) for s in ('platin', 'gold', 'silber', 'bronze')}
GR = [{'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'}, {'id': 'oa', 'name': 'Operation Anchorage', 'psn': '001'}, {'id': 'pitt', 'name': 'The Pitt', 'psn': '002'},
      {'id': 'bs', 'name': 'Broken Steel', 'psn': '003'}, {'id': 'pl', 'name': 'Point Lookout', 'psn': '004'}, {'id': 'zeta', 'name': 'Mothership Zeta', 'psn': '005'}]
json.dump({'spiel': 'fallout3', 'psn_suche': 'Fallout 3', 'forum_url': FORUM, 'standard_version': 'ps3',
           'zusammenfassung': f"{len(haupt)} Trophäen im Hauptspiel ({z['platin']} Platin · {z['gold']} Gold · {z['silber']} Silber · {z['bronze']} Bronze) + {len(TR) - len(haupt)} DLC-Trophäen · offline",
           'gruppen': GR,
           'roadmap': [
               {'titel': '1. Charakter & Grundregeln', 'text': 'Früh Schlossknacken, Wissenschaft und Sprache steigern – damit öffnen sich Wege und Proben. Nuka-Cola Quantum nie verkaufen (30 nötig), jedes Terminal hacken und jedes Schloss knacken (je 50). Questgeber nicht töten.'},
               {'titel': '2. Karma-Trophäen', 'text': 'Vor jedem Aufstieg auf Stufe 8, 14, 20 (und 30 mit Broken Steel) speichern, mit gutem Karma aufsteigen, neu laden und mit neutralem bzw. schlechtem Karma wiederholen.'},
               {'titel': '3. Story & Nebenquests', 'text': 'Alle Quest-Trophäen mitnehmen, dabei die Wackelköpfe einsammeln – den Medizin-Wackelkopf in Vault 101 vor der Flucht mitnehmen. Fehlerhafte Trophäen (Wissenschaftliche Anstrengungen, Nuka Cola-Wettbewerb): vorher speichern.'},
               {'titel': '4. Zum Schluss', 'text': '„Alles rein geschäftlich“ (Versklaven) ganz am Ende erledigen. Leichen leer plündern hält den Spielstand klein und verhindert Ruckler.'},
               {'titel': '5. DLC', 'text': 'Jede Erweiterung hat eigene Trophäen. Bei The Pitt alle Ausrüstung mitnehmen; bei Mothership Zeta alle Aufnahmen holen, bevor du die drei Generatoren zerstörst.'}],
           'trophaeen': TR}, open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------------------ Sammeln
FERT = KA.FERT
_ALT = {'Strength': 'Stärke', 'Perception': 'Wahrnehmung', 'Endurance': 'Ausdauer', 'Charisma': 'Charisma', 'Intelligence': 'Intelligenz', 'Agility': 'Beweglichkeit',
        'Luck': 'Glück', 'Barter': 'Feilschen', 'Big Guns': 'Große Waffen', 'Energy Weapons': 'Energiewaffen', 'Explosives': 'Sprengstoff', 'Lockpick': 'Schlossknacken',
        'Medicine': 'Medizin', 'Melee Weapons': 'Nahkampfwaffen', 'Melee': 'Nahkampfwaffen', 'Repair': 'Reparieren', 'Science': 'Wissenschaft', 'Small Guns': 'Handfeuerwaffen',
        'Sneak': 'Schleichen', 'Speech': 'Sprache', 'Unarmed': 'Waffenlos'}
BOB_HINW = {'Medicine': 'Im Büro von Dad in Vault 101 – vor der Flucht mitnehmen, später nur noch über „Ärger an der Heimfront“ erreichbar.', 'Charisma': 'Vault 108 (Klone).',
            'Strength': 'In Megaton.', 'Intelligence': 'Rivet City.'}
SPECIAL = {'Strength', 'Perception', 'Endurance', 'Charisma', 'Intelligence', 'Agility', 'Luck'}
WIKI_W = {r[0].split(' - ')[1].replace('*', '').strip(): KA.sauber(r[1]) for r in json.load(open(HIER / 'fo3_wackel_de.json', encoding='utf-8'))}
WIKI_W['Sprengstoff'] = WIKI_W.get('Sprengstoffe', ''); WIKI_W['Waffenlos'] = WIKI_W.get('Unbewaffnet', '')


def wackel(e):
    de = FERT.get(e['name'], e['name'])
    p, o = KA.pos_wackelkopf(e['name'])
    x = {'id': 'w_' + slug(e['name']), 'name': f"Wackelkopf: {de}", 'region': KA.ort(e['location']),
         'ort': WIKI_W.get(de) or (e['location'] + ('. ' + BOB_HINW[e['name']] if e['name'] in BOB_HINW else '')),
         'hinweis': ('+1 ' if e['name'] in SPECIAL else '+10 ') + de + ('. ' + BOB_HINW['Medicine'] if e['name'] == 'Medicine' else '')}
    if p:
        x.update(marker=True, pos=p, karte=KA.KARTE)
    return x


KAT = []
bob = [e for e in COL if e['type'] == 'bobblehead']
KAT.append({'id': 'wackelkoepfe', 'name': 'Vault-Tec-Wackelköpfe', 'kurz': 'W', 'farbe': '#7cff9a', 'trophaee': 'Vault-Tec-Generaldirektor',
            'quelle': 'koalanis/fallout3-checklist', 'beschreibung': '20 Wackelköpfe: 7 S.P.E.C.I.A.L. (+1 Attribut) und 13 Fertigkeiten (+10). 10 für „Ja, ich spiele mit Puppen“, alle 20 für Gold. Den Medizin-Wackelkopf in Vault 101 vor der Flucht mitnehmen.',
            'eintraege': [wackel(e) for e in bob]})
sb = [e for e in COL if e['type'] == 'skill_book']
KAT.append({'id': 'buecher', 'name': 'Fertigkeitsbücher', 'kurz': 'B', 'farbe': '#e8d68a', 'typ': 'zaehler', 'trophaee': None, 'quelle': 'koalanis/fallout3-checklist',
            'beschreibung': 'Jedes Buch gibt +1 auf seine Fertigkeit (+2 mit dem Extra „Kluger Kopf“). Zähler für die Anzahl im Spiel.',
            'eintraege': [{'id': 'b_' + slug(e['secondary_type']), 'name': e['secondary_type'], 'ziel': int(e['amount']), 'ort': FERT.get(e['location'], e['location']), 'hinweis': ''} for e in sb]})
qu = [e for e in COL if e['type'] == 'nukacola_quantum']
KAT.append({'id': 'quantum', 'name': 'Nuka-Cola Quantum', 'kurz': 'Q', 'farbe': '#4fc3ff', 'trophaee': 'Der Nuka Cola-Wettbewerb',
            'quelle': 'koalanis/fallout3-checklist', 'beschreibung': f"{sum(int(e['amount']) for e in qu)} Flaschen an {len(qu)} Orten – 30 für Sierra in Girdershade. Nie verkaufen!",
            'eintraege': [{'id': 'q_' + slug(e['location']), 'name': e['location'].strip(), 'region': DLC.get(e['game_section'], ''),
                           'ort': f"{e['amount']}× Nuka-Cola Quantum" + ('' if e['game_section'] == 'main' else f" ({DLC.get(e['game_section'])})"), 'hinweis': ''} for e in qu]})
SCHALT = [(de, en) for en, de in KA.SCHALT.items()]


def schalt(de, en):
    p, o = KA.pos_schaltplan(en)
    x = {'id': 'sp_' + slug(en), 'name': de, 'ort': (KA.fundtext(o) + ' · ' if o else '') + f'Englisch: {en}', 'hinweis': 'Schaltplan finden und an einer Werkbank bauen'}
    if p:
        x.update(marker=True, pos=p, karte=KA.KARTE)
    return x

KAT.append({'id': 'schaltplaene', 'name': 'Spezialwaffen (Schaltpläne)', 'kurz': 'S', 'farbe': '#ffb347', 'trophaee': 'Waffenschmied',
            'quelle': 'trophies.de', 'beschreibung': 'Je einen Schaltplan finden und die Waffe an einer Werkbank bauen. Weitere Pläne derselben Waffe erhöhen die Haltbarkeit.',
            'eintraege': [schalt(de, en) for de, en in SCHALT]})
KAT.append({'id': 'zaehler', 'name': 'Zähler für Trophäen', 'kurz': '#', 'farbe': '#9fe0ff', 'typ': 'zaehler', 'trophaee': None, 'quelle': 'trophies.de',
            'beschreibung': 'Fortschritt für die Zähl-Trophäen – im Spiel unter „Statistik“ im Pip-Boy nachsehen.',
            'eintraege': [
                {'id': 'z_terminals', 'name': 'Terminals gehackt', 'ziel': 50, 'ort': 'Trophäe „Datenklauspezialist“', 'hinweis': ''},
                {'id': 'z_schloesser', 'name': 'Schlösser geknackt', 'ziel': 50, 'ort': 'Trophäe „Nur Feiglinge brauchen Schlüssel“', 'hinweis': ''},
                {'id': 'z_sprache', 'name': 'Sprachproben gewonnen', 'ziel': 50, 'ort': 'Trophäe „Teufel mit der silbernen Zunge“', 'hinweis': ''},
                {'id': 'z_orte', 'name': 'Orte entdeckt', 'ziel': 100, 'ort': 'Trophäe „Ein-Mann-Spähertrupp“', 'hinweis': ''},
                {'id': 'z_behemoth', 'name': 'Supermutanten-Behemoths getötet', 'ziel': 5, 'ort': 'Trophäe „Je größer, desto …“', 'hinweis': ''},
                {'id': 'z_menschen', 'name': 'Menschen getötet', 'ziel': 300, 'ort': 'Trophäe „Schlechter Teamplayer“', 'hinweis': ''},
                {'id': 'z_kreaturen', 'name': 'Kreaturen getötet', 'ziel': 300, 'ort': 'Trophäe „Schlächter der Bestien“', 'hinweis': ''},
                {'id': 'z_stahl', 'name': 'Rohstahlbarren (The Pitt)', 'ziel': 100, 'ort': 'Trophäe „Werksarbeiter“ – bei Everett abgeben', 'hinweis': ''}]})
rare = [e for e in COL if e['type'] == 'rare_items']
GRUPPE_DE = {'Museum of History Items': 'Museum of History (Lincoln-Gegenstände)', 'Sheet Music Books': 'Notenblätter (Agathas Lied)', 'Buttercup Toy': 'Buttercup-Spielzeug (Mothership Zeta)', 'other': 'Sonstiges'}
KAT.append({'id': 'selten', 'name': 'Seltene Gegenstände', 'kurz': 'R', 'farbe': '#d7a6ff', 'trophaee': None, 'quelle': 'koalanis/fallout3-checklist',
            'beschreibung': 'Lincoln-Andenken für Abraham Washington oder Hannibal, Notenblätter für Agatha, Buttercup-Spielzeug und mehr.',
            'eintraege': [{'id': 'r_' + slug(e['secondary_type'] + '-' + e['name']), 'name': e['name'].replace('Sheet ', 'Notenblatt ').replace('Toy ', 'Spielzeug '),
                           'region': GRUPPE_DE.get(e['secondary_type'], e['secondary_type']), 'ort': e['location'] or 'Museum of History', 'hinweis': GRUPPE_DE.get(e['secondary_type'], '')} for e in rare]})
logs = [e for e in COL if e['type'] == 'alien_captive_logs']
KAT.append({'id': 'aufnahmen', 'name': 'Aufnahmen der Entführten', 'kurz': 'A', 'farbe': '#9fffb0', 'trophaee': 'Das außerirdische Archiv', 'untertitel': 'Mothership Zeta',
            'quelle': 'koalanis/fallout3-checklist', 'beschreibung': '25 Aufnahmen auf dem Mutterschiff. Achtung: Nr. 19 (Abfallentsorgung) ist nur einmal erreichbar.',
            'eintraege': [{'id': 'l_' + slug(e['name']), 'name': e['name'].replace('Log #', 'Aufnahme Nr. '), 'region': e['location'], 'ort': e['location'],
                           'hinweis': 'Nur einmal erreichbar!' if e.get('notes') else ''} for e in logs]})
json.dump({'spiel': 'fallout3', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

# ------------------------------------------------------------ Quests
QDE = {'Escape': 'Flucht!', 'Following in His Footsteps': 'Der Tritt in Seine Fußstapfen', 'Galaxy News Radio': 'Galaxy News Radio', 'Scientific Pursuits': 'Wissenschaftliche Anstrengungen',
       'Tranquility Lane': 'Tranquility Lane', 'The Waters of Life': 'Das Wasser des Lebens', 'Picking Up the Trail': 'Die Spur wird aufgenommen',
       'Rescue from Paradise': 'Rettung aus dem Paradies', 'Finding the Garden of Eden': 'Suche nach dem Garten Eden', 'The American Dream': 'Der amerikanische Traum',
       'Take It Back!': 'Bring ihn zurück!', 'Big Trouble in Big Town': 'Big Trouble in Big Town', 'The Superhuman Gambit': 'Der übermenschliche Gambit',
       'Wasteland Survival Guide': 'Das Ödland-Überlebenshandbuch', 'Those!': 'Formicula!', 'Head of State': 'Staatsoberhaupt', 'The Replicated Man': 'Der vervielfältigte Mensch',
       'Blood Ties': 'Blutsverwandtschaft', 'Oasis': 'Oasis', 'The Power of the Atom': 'Die Kraft des Atoms', 'Tenpenny Tower': 'Tenpenny Tower',
       'Strictly Business': 'Alles rein geschäftlich', "You Gotta Shoot 'Em in the Head": 'Schieß auf den Kopf', 'Stealing Independence': 'Der Raub der Unabhängigkeit',
       'Trouble on the Homefront': 'Ärger an der Heimfront', "Agatha's Song": 'Agathas Lied', 'Death From Above': 'Tod von oben', 'Shock Value': 'Schreckfaktor',
       'Who Dares Wins': 'Wer wagt, gewinnt', 'Aiding the Outcasts': 'Hilfe für die Ausgestoßenen', 'The Guns of Anchorage': 'Die Geschütze von Anchorage',
       'Paving the Way': 'Bahnbrecher', 'Operation: Anchorage!': 'Operation: Anchorage!', 'Into The Pitt': 'Nach Pitt', 'Unsafe Working Conditions': 'Ungeschützte Arbeitsbedingungen',
       'Free Labor': 'Freie Arbeit', 'Mill Worker': 'Werksarbeiter', 'The Local Flavor': 'Einheimische Eigenarten', 'Walking with Spirits': 'Von Geistern umgeben',
       'A Meeting of the Minds': 'Begegnung der Gehirne', 'Not of This World': 'Nicht von dieser Welt', 'Among the Stars': 'Im Sternenhimmel',
       "This Galaxy Ain't Big Enough...": 'Die Galaxie ist nicht groß genug', 'Mississippi Quantum Pie': 'Der Nuka Cola-Wettbewerb (Mississippi Quantum Pie)'}
ART = {'main': 'Hauptquest', 'side': 'Nebenquest', 'unmarked': 'Unmarkierte Quest'}
LOES = []
for dlc in ['main', 'broken_steel', 'operation_anchorage', 'the_pitt', 'point_lookout', 'zeta']:
    for art in (['main', 'side', 'unmarked'] if dlc == 'main' else [None]):
        qs = [q for q in QU if q['dlc'] == dlc and (art is None or q['type'] == art)]
        if not qs:
            continue
        name = (ART[art] + 'n') if art else DLC[dlc]
        name = {'Hauptquestn': 'Hauptquests', 'Nebenquestn': 'Nebenquests', 'Unmarkierte Questn': 'Unmarkierte Quests'}.get(name, name)
        LOES.append({'id': f'{dlc}_{art or "alle"}', 'name': name, 'kurz': (name[0]), 'farbe': '#7cff9a', 'trophaee': None, 'untertitel': DLC[dlc] if dlc != 'main' else '',
                     'quelle': 'koalanis/fallout3-checklist', 'beschreibung': 'Questnamen auf Deutsch, wo eine Trophäe den offiziellen Namen verrät – sonst englischer Originalname.',
                     'eintraege': [{'id': 'qu_' + slug(dlc + '-' + q['name'] + '-' + q['location']), 'name': QDE.get(q['name'], q['name']) + ('' if q['name'] not in QDE or QDE[q['name']] == q['name'] else f" ({q['name']})"),
                                    'region': q['location'], 'ort': f"{q['location']} – Questgeber: {q['acquired']}".replace('After completing', 'nach'),
                                    'hinweis': ART.get(q['type'], q['type']) + (' · Trophäe' if q['name'] in QDE else '')} for q in qs]})
json.dump({'spiel': 'fallout3', 'kategorien': LOES}, open(OUT / 'loesung.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

# ------------------------------------------------------------ Spiel
SPIEL = {
    'id': 'fallout3', 'titel': 'Fallout 3', 'kurztitel': 'Fallout 3', 'theme': 'fallout3',
    'genre': 'Rollenspiel (Open World, Endzeit)', 'entwickler': 'Bethesda Game Studios',
    'release': '28./30.10.2008 · Game of the Year Edition 2009', 'plattformen': ['PS3', 'Xbox 360', 'PC', 'Xbox One/Series (Abwärtskompatibilität)'],
    'dlc': ['Operation Anchorage', 'The Pitt', 'Broken Steel', 'Point Lookout', 'Mothership Zeta'],
    'beschreibung': '2277, zweihundert Jahre nach dem Atomkrieg: Dein Vater verlässt Vault 101 – und du folgst ihm hinaus ins Ödland der Hauptstadt. Zwischen Supermutanten, Raidern, Ghulen und der Stählernen Bruderschaft suchst du ihn und stößt auf Projekt Purity, das sauberes Wasser für alle verspricht. Karma, Entscheidungen und fünf Erweiterungen von Alaska bis ins All.',
    'kennzahlen_liste': [['Trophäen', len(haupt), f"{z['platin']} Platin · {z['gold']} Gold · {z['silber']} Silber · {z['bronze']} Bronze"],
                         ['DLC', len(TR) - len(haupt), '5 Erweiterungen, nicht für Platin'], ['Wackelköpfe', 20, '10 für Silber, 20 für Gold'],
                         ['Quantum', 30, 'für Sierra in Girdershade'], ['Online', 0]],
    'hinweis': 'Viele Quest- und alle Karma-Trophäen sind verpassbar: Vor jedem Karma-Aufstieg (Stufe 8, 14, 20, 30) speichern. Den Medizin-Wackelkopf in Vault 101 vor der Flucht mitnehmen. Zwei Trophäen sind fehleranfällig (Wissenschaftliche Anstrengungen, Der Nuka Cola-Wettbewerb) – vorher manuell speichern.',
    'cover': {'steam_appid': 22370, 'igdb_suche': 'Fallout 3'}, 'igdb_suche': 'Fallout 3',
    'versionen': [{'id': 'ps3', 'name': 'PS3', 'info': f'Eigene Trophäenliste · {len(haupt)} Trophäen inkl. Platin + {len(TR) - len(haupt)} DLC', 'art': 'platin'},
                  {'id': 'x360', 'name': 'Xbox 360 / One / Series', 'info': 'Erfolge · 1000 G + DLC (abwärtskompatibel)', 'art': 'erfolge', 'gamerscore': 1000},
                  {'id': 'pc', 'name': 'PC (Steam/GOG)', 'info': 'Steam-Erfolge', 'art': 'erfolge'}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Trophäenleitfaden', 'kicker': 'Leitfaden', 'text': f'Alle {len(TR)} Trophäen (Hauptspiel und fünf DLC) mit Roadmap und Tipps – Fortschritt automatisch aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Sammelobjekte', 'kicker': 'Checkliste', 'text': 'Wackelköpfe, Nuka-Cola Quantum, Fertigkeitsbücher, Spezialwaffen, seltene Gegenstände, Aufnahmen der Entführten und Zähler für die Trophäen.', 'url': 'sammeln.html'},
        {'id': 'karte', 'titel': 'Interaktive Karte', 'kicker': 'Karte', 'text': 'Das Ödland der Hauptstadt in 16.384 px mit Siedlungen, 148 Orten, Wackelköpfen, 303 Fertigkeitsbüchern, 96 Quantum-Flaschen, Schaltplänen, Unikaten und Werkbänken – abhakbar.', 'url': 'karte.html'},
        {'id': 'kodex', 'titel': 'Waffen & Rüstungen', 'kicker': 'Kodex', 'text': 'Alle Waffen und alle Rüstungen und Kleidungsstücke mit Bild, Werten, Beschreibung und Fundort.', 'url': 'kodex.html'},
        {'id': 'loesung', 'titel': 'Quests', 'kicker': 'Questliste', 'text': 'Alle Haupt-, Neben- und unmarkierten Quests samt DLC zum Abhaken – mit Ort und Questgeber.', 'url': 'loesung.html'},
    ],
    'bildkarten': [{'id': KA.KARTE, 'name': 'Ödland der Hauptstadt', 'anleitung': 'Satellitenkarte des Ödlands der Hauptstadt mit Orten, Wackelköpfen, Fertigkeitsbüchern, Nuka-Cola Quantum, Schaltplänen, Unikaten und Werkbänken.'}],
    'links': [['Interaktive Karte (lostgamer.io)', 'https://lostgamer.io/maps/fallout-3'], ['Trophäen-Leitfaden (trophies.de)', FORUM],
              ['Waffen (Fallout-Wiki, deutsch)', 'https://fallout.fandom.com/de/wiki/Waffen_(Fallout_3)']],
}
KO, _z = KA.karte_orte()
json.dump(KO, open(OUT / 'karte_orte.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), z, '· Sammeln', {k['id']: len(k['eintraege']) for k in KAT}, '· Quests', sum(len(k['eintraege']) for k in LOES))
