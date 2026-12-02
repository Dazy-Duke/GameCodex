"""Erzeugt die Inhalte für Sacred 2 Remaster (PS5) – content/sacred2.

Eigener deutscher Platin-Leitfaden. Trophäennamen und Bedingungen der PS5-Liste: trophieshunter.com (deutsch),
Erläuterungen/Tipps in eigenen Worten nach Trophäenlisten (PlatPursuit, PSNProfiles) und bekannten Abläufen aus
Sacred 2: Fallen Angel (TrueAchievements, PSNProfiles, xboxachievements). Alles ohne Gewähr.
Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib

HIER = pathlib.Path(__file__).resolve().parent
OUT = HIER.parent / 'content' / 'sacred2'
OUT.mkdir(parents=True, exist_ok=True)
QUELLE = 'https://trophieshunter.com/de/games/sacred-2-remaster-ps5'

KLASSE = 'Eine Klasse auf Stufe 15 dauert nur wenige Stunden. Neuen Charakter anlegen und die Startgebiete samt Nebenquests abgrasen – die Kampagne muss nicht beendet werden.'
SCHW = ('Schwierigkeitsgrade: Bronze und Silber sind von Anfang an wählbar. Gold schaltest du frei, indem du die Kampagne auf Silber beendest, Platin durch Gold, Niob durch Platin. '
        'Die Trophäe kommt bereits beim Start eines Spiels auf dem neuen Grad – durchspielen musst du ihn dafür nicht. Immer denselben, gut ausgerüsteten Hauptcharakter verwenden.')
ZAEHLT = 'Zählt pro Held. Am besten alles mit deinem Hauptcharakter erledigen.'

# (Name, Stufe, Beschreibung, Voraussetzung, Tipp, Kategorie, geheim, verpassbar)
T = [
    ('Auserwählter von Ancaria', 'platin', 'Sammle alle Trophäen.', 'Alle 46 anderen Trophäen.', 'Kommt automatisch mit der letzten Trophäe.', 'Platin', False, False),
    ('Respektiert', 'bronze', 'Ein Held erreicht Stufe 5.', 'Keine.', 'Kommt in der ersten Spielstunde.', 'Stufen', True, False),
    ('Das lebende Monument', 'bronze', 'Dein Tempelwächter erreicht Stufe 15.', 'Tempelwächter angelegt.', KLASSE, 'Klassen', False, False),
    ('Der Gefürchtete', 'bronze', 'Dein Inquisitor erreicht Stufe 15.', 'Inquisitor angelegt (nur Schattenpfad).',
     KLASSE + ' Guter Kandidat für den Schattenkampagnen-Durchgang auf Bronze („Zielstrebig“).', 'Klassen', False, False),
    ('Held von Tyr Lysia', 'bronze', 'Deine Hochelfe erreicht Stufe 15.', 'Hochelfe angelegt.', KLASSE, 'Klassen', False, False),
    ('Eins mit der Natur', 'bronze', 'Deine Dryade erreicht Stufe 15.', 'Dryade angelegt.', KLASSE, 'Klassen', False, False),
    ('Der jagende Geist', 'bronze', 'Dein Schattenkrieger erreicht Stufe 15.', 'Schattenkrieger angelegt.', KLASSE, 'Klassen', False, False),
    ('Gesegnet', 'bronze', 'Deine Seraphim erreicht Stufe 15.', 'Seraphim angelegt (nur Lichtpfad).', KLASSE + ' Bietet sich als Hauptcharakter für die Lichtkampagne an.', 'Klassen', False, False),
    ('Herr der Flammen', 'bronze', 'Dein Drachenmagier erreicht Stufe 15.', 'Drachenmagier angelegt (im Remaster enthalten, ehemals Erweiterung „Ice & Blood“).', KLASSE, 'Klassen', False, False),
    ('Legendär', 'silber', 'Ein Held erreicht Stufe 35.', 'Keine.', 'Kommt im Komplettierungs-Durchgang mit dem Hauptcharakter von selbst.', 'Stufen', False, False),
    ('Zähigkeit', 'silber', 'Ein Held erreicht den Schwierigkeitsgrad Gold.', 'Kampagne auf Silber beendet.', SCHW, 'Schwierigkeit', True, False),
    ('Heldenhafte Zähigkeit', 'gold', 'Ein Held erreicht den Schwierigkeitsgrad Platin.', 'Kampagne auf Gold beendet.', SCHW + ' Für Gold wird oft etwa Stufe 70 empfohlen.', 'Schwierigkeit', True, False),
    ('Sagenhafte Zähigkeit', 'gold', 'Ein Held erreicht den Schwierigkeitsgrad Niob.', 'Kampagne auf Platin beendet.', SCHW + ' Niob muss nicht durchgespielt werden.', 'Schwierigkeit', True, False),
    ('Spaziergänger', 'bronze', 'Ein Held erreicht Nor Plat, das Land der Orks, und erfüllt dort eine Storyquest.', 'Story bis Nor Plat.', 'Story – kommt automatisch.', 'Story', False, False),
    ('Wanderer', 'bronze', 'Ein Held erreicht das Drachenreich und erfüllt dort eine Storyquest.', 'Story bis zum Drachenreich.', 'Story – kommt automatisch.', 'Story', False, False),
    ('Handlungsreisender', 'bronze', "Ein Held erreicht die Sümpfe von Hissil'Ta und erfüllt dort eine Storyquest.", 'Story bis zu den Sümpfen.', 'Story – kommt automatisch.', 'Story', False, False),
    ('Abenteurer', 'bronze', 'Ein Held erreicht die Wüsten von Bengaresh und erfüllt dort eine Storyquest.', 'Story bis Bengaresh.', 'Story – kommt automatisch.', 'Story', False, False),
    ('Weltenbummler', 'bronze', 'Ein Held erreicht die Dschungelregion und erfüllt dort eine Storyquest.', 'Story bis zum Dschungel.', 'Story – kommt automatisch.', 'Story', False, False),
    ('Entdecker', 'bronze', 'Ein Held erreicht Dyr-Lain, die Dryaden-Insel, und erfüllt dort eine Storyquest.', 'Story bis Dyr-Lain.', 'Story – kommt automatisch.', 'Story', False, False),
    ('Expeditionsleiter', 'bronze', 'Ein Held erreicht das Ödland und erfüllt dort eine Storyquest.', 'Story bis zum Ödland.', 'Story – kommt automatisch.', 'Story', False, False),
    ('Strahlender Retter Ancarias', 'silber', 'Ein Held beendet die Lichtkampagne.', 'Held, der den Lichtpfad spielen kann (nicht Inquisitor).',
     'Mit dem Hauptcharakter (z. B. Seraphim) im Komplettierungs-Durchgang auf Silber.', 'Story', False, False),
    ('Dunkler Herrscher Ancarias', 'silber', 'Ein Held beendet die Schattenkampagne.', 'Held, der den Schattenpfad spielen kann (nicht Seraphim).',
     'Am besten zusammen mit „Zielstrebig“ in einem schnellen Bronze-Durchgang.', 'Story', False, False),
    ('Pflichtbewusst', 'silber', 'Ein Held erfüllt 50 % aller Nebenquests.', 'Keine.',
     'Im Komplettierungs-Durchgang jede Nebenquest annehmen, die du findest. Licht- und Schattenpfad haben teils eigene Quests – auf einem Pfad sind 50 % gut machbar. Fortschritt im Questlog/den Statistiken prüfen.', 'Erkundung', False, False),
    ('Überlebenskünstler', 'silber', 'Ein Held beendet die Hauptquest auf Gold, ohne zu sterben.', 'Gold freigeschaltet; starker Charakter.',
     'An den Durchgang gebunden: Ein einziger Tod macht die Trophäe für diesen Durchgang unmöglich. Mit hohem Level, viel Heilung und vorsichtig spielen; vor gefährlichen Bossen ausreichend Tränke. '
     'Lässt sich mit „Geizkragen“ im selben Gold-Durchgang kombinieren.', 'Herausforderung', False, True),
    ('Zielstrebig', 'silber', 'Ein Held beendet die Kampagne auf Bronze und deckt dabei höchstens 20 % der Karte auf.', 'Neuer Bronze-Durchgang.',
     'Nur der Hauptquest folgen, keine Umwege, Teleporter nutzen. Keine Ausrüstung mit größerem Sichtradius tragen – sie deckt schneller Karte auf. '
     'Im Original löste die Trophäe ein halbes Prozent früher aus; trotzdem mit Puffer spielen. Gut mit der Schattenkampagne kombinierbar.', 'Herausforderung', False, True),
    ('Drachentöter', 'bronze', 'Ein Held erlegt fünf Drachen.', 'Keine.', 'Einige Drachen kommen in der Story vor, weitere liegen in der Welt verteilt – im Komplettierungs-Durchgang mitnehmen. ' + ZAEHLT, 'Kampf', True, False),
    ('Schlachthaus', 'bronze', 'Ein Held beseitigt 10.000 Monster.', 'Keine.', 'Kommt im Komplettierungs-Durchgang nebenbei. ' + ZAEHLT, 'Kampf', True, False),
    ('Schlachtfest', 'silber', 'Ein Held beseitigt 1.337 Elite-Monster.', 'Keine.', 'Elite-Gegner (farbig hervorgehoben) zählen. Kommt meist im Komplettierungs- und Gold-Durchgang. ' + ZAEHLT, 'Kampf', True, False),
    ('Kampfmaschine', 'silber', 'Ein Held eliminiert 25 Boss-Monster.', 'Keine.', 'Story-Bosse, Drachen und Dungeon-Bosse zählen. Auf mehreren Schwierigkeitsgraden mit demselben Helden kommt die Zahl von selbst zusammen. ' + ZAEHLT, 'Kampf', False, False),
    ('Beam mich hoch!', 'bronze', 'Ein Held benutzt zum ersten Mal einen Teleporter.', 'Keine.', 'Kommt am ersten Teleporter (Portal) im Startgebiet.', 'Sonstiges', True, False),
    ('Lonesome Rider', 'bronze', 'Ein Held legt 300 km auf seinem Reittier zurück.', 'Klassen-Reittier freigeschaltet.',
     'Ab dem Erhalt des Reittiers konsequent reiten statt laufen – die Strecke kommt über die Durchgänge zusammen. ' + ZAEHLT, 'Sonstiges', True, False),
    ('Junior-Kartograph', 'bronze', 'Ein Held erforscht 30 % der Karte.', 'Keine.', 'Kommt mit „Meister-Kartograph“.', 'Erkundung', False, False),
    ('Meister-Kartograph', 'silber', 'Ein Held erforscht 50 % der Karte.', 'Keine.',
     'Im Komplettierungs-Durchgang systematisch Region für Region aufdecken, auch Küsten und Ränder. Ausrüstung mit größerem Sichtradius hilft. Prozentwert auf der Weltkarte prüfen.', 'Erkundung', False, False),
    ('Grabräuber', 'bronze', 'Ein Held liest 100 Grabinschriften.', 'Keine.', 'Auf Friedhöfen jeden Grabstein anlesen. Kommt beim Erkunden für den Kartographen nebenbei.', 'Erkundung', False, False),
    ('Polytheist', 'bronze', 'Ein Held besucht 20 Tempel.', 'Keine.', 'Tempel sind auf der Karte markiert, sobald du in der Nähe bist. Beim Erkunden jeden Tempel betreten/aktivieren.', 'Erkundung', False, False),
    ('Bücherwurm', 'bronze', 'Ein Held liest 33 Bücher.', 'Keine.', 'Bücher liegen in Häusern, Bibliotheken und Lagern. Jedes gefundene Buch lesen.', 'Erkundung', False, False),
    ('Kerkermeister', 'bronze', 'Ein Held betritt 100 Dungeons.', 'Keine.', 'Jede Höhle, Gruft und Mine kurz betreten – Betreten reicht. Kommt beim Erkunden.', 'Erkundung', False, False),
    ('Ascaron Fan', 'bronze', 'Ein Held findet die geheimen Hallen von Ascaron.', 'Keine.',
     'Easter Egg des Original-Entwicklers. Die genaue Lage liefern die genutzten Quellen nicht. In Ancaria triffst du außerdem in der Quest-Kette „Epic Office Quest“ Ascaron-Mitarbeiter (u. a. in Hagelstein, Crag Rock und am Tempel der Tränen).', 'Erkundung', False, False),
    ('Stadtführer', 'bronze', 'Ein Held besucht alle 42 Städte.', 'Keine.',
     'Alle Städte und Dörfer betreten. Hagelstein (Geisterdorf) ist nur nach einer abgeschlossenen Quest zugänglich. Die Checkliste hilft beim Mitzählen.', 'Erkundung', False, False),
    ('Easy Rider', 'silber', 'Ein Held benutzt zum ersten Mal sein Reittier.', 'Klassen-Reittier freigeschaltet.', 'Kommt beim ersten Aufsitzen.', 'Sonstiges', True, False),
    ('Kombinatorik', 'bronze', 'Ein Held führt seine erste Kombo aus.', 'Kombo-Fähigkeit.', 'Eine Kombo aus mehreren Kampfkünsten zusammenstellen und ausführen.', 'Sonstiges', True, False),
    ('Kampfkunst-Experte', 'bronze', 'Ein Held baut eine Kampfkunst-Modifikation eines Aspekts auf die Höchststufe aus.', 'Genug Stufen/Modifikationspunkte.',
     'Alle Punkte einer Modifikation einer einzelnen Kampfkunst vergeben. Kommt im Hauptdurchgang nebenbei.', 'Sonstiges', False, False),
    ('Millionär', 'bronze', 'Ein Held besitzt 1.000.000 Gold.', 'Keine.', 'Beute verkaufen statt horten. Spätestens auf Gold und Platin kommt das Geld schnell. Nicht im Geizkragen-Durchgang ausgeben.', 'Sonstiges', False, False),
    ('Markentreue', 'silber', 'Ein Held trägt erstmals ein vollständiges Rüstungsset.', 'Alle Teile eines Sets.', 'Set-Teile (grüner Name) sammeln, nicht verkaufen, und tauschen. Ein komplettes Set anziehen.', 'Sonstiges', False, False),
    ('Veredler', 'bronze', 'Ein Held schmiedet zum ersten Mal etwas in einen Gegenstand.', 'Schmied in einer Stadt.', 'Beim Schmied eine Rune oder einen Sockelgegenstand einschmieden.', 'Sonstiges', False, False),
    ('Medizinmann', 'bronze', 'Ein Held trinkt 1.000 Heiltränke.', 'Keine.', 'Kommt über die Durchgänge zusammen. Tränke großzügig nutzen. ' + ZAEHLT, 'Sonstiges', True, False),
    ('Geizkragen', 'bronze', 'Ein Held beendet die Hauptquest, ohne etwas zu kaufen.', 'Ein Durchgang ohne jeden Kauf.',
     'An den Durchgang gebunden: Kaufen bei Händlern ist verboten (auch Schmied/Dienste vorsichtshalber meiden). Mit dem starken Hauptcharakter auf Gold ist das am einfachsten – Ausrüstung ist schon vorhanden.', 'Herausforderung', False, True),
]
TR = [{'id': f's2_{n:02d}', 'psn_id': None, 'name': a, 'stufe': b, 'gs': None, 'beschreibung': c, 'voraussetzung': d, 'tipp': e, 'kategorie': f,
       'gruppe': 'haupt', 'verpassbar': h, 'geheim': g} for n, (a, b, c, d, e, f, g, h) in enumerate(T)]
z = {s: sum(1 for t in TR if t['stufe'] == s) for s in ('platin', 'gold', 'silber', 'bronze')}
assert len(TR) == 47 and z == {'platin': 1, 'gold': 2, 'silber': 12, 'bronze': 32}, z

ROADMAP = [
    {'titel': '1. Hauptcharakter: Lichtkampagne auf Silber', 'text': 'Komplettierungs-Durchgang, z. B. mit der Seraphim. Alle Storygebiete, 50 % der Nebenquests, 50 % der Karte, alle 42 Städte, 20 Tempel, '
     '33 Bücher, 100 Grabinschriften, 100 Dungeons, 5 Drachen, Reittier, Kombo, Schmieden, Set. Danach ist Gold freigeschaltet.'},
    {'titel': '2. Zweiter Held: Schattenkampagne auf Bronze', 'text': 'Neuer Charakter (z. B. Inquisitor oder Schattenkrieger), nur Hauptquest, höchstens 20 % Karte → „Zielstrebig“ und „Dunkler Herrscher Ancarias“.'},
    {'titel': '3. Restliche Klassen auf Stufe 15', 'text': 'Jede noch fehlende der sieben Klassen kurz auf Stufe 15 spielen.'},
    {'titel': '4. Hauptcharakter auf Gold', 'text': 'Neues Spiel auf Gold → „Zähigkeit“. Hauptquest ohne Tod und ohne jeden Kauf → „Überlebenskünstler“ und „Geizkragen“. '
     'Nebenbei Elite-Monster, Bosse, Heiltränke, Gold und Reitstrecke. Danach ist Platin freigeschaltet.'},
    {'titel': '5. Platin und Niob', 'text': 'Neues Spiel auf Platin starten → „Heldenhafte Zähigkeit“, Kampagne beenden. Dann Niob starten → „Sagenhafte Zähigkeit“. Fehlende Zähler-Trophäen aufräumen.'},
]
HINWEISE = [
    '47 Trophäen (1 Platin, 2 Gold, 12 Silber, 32 Bronze), davon 12 geheim. Anders als beim PS3-Original gibt es auf der PS5 keine Online-Trophäen.',
    'Durchgangsgebundene Trophäen: „Überlebenskünstler“ (Gold ohne Tod), „Zielstrebig“ (Bronze, max. 20 % Karte) und „Geizkragen“ (nichts kaufen). Ein Fehler kostet nur den laufenden Durchgang.',
    'Die PS5-Liste weicht vom PC-Remaster (Steam/GOG) ab, z. B. bei Kartenprozenten und Nebenquests. Dieser Leitfaden folgt der PS5-Liste.',
    'Seraphim kann nur den Lichtpfad, Inquisitor nur den Schattenpfad spielen.',
]
json.dump({'spiel': 'sacred2', 'psn_suche': 'Sacred 2 Remaster', 'forum_url': QUELLE, 'standard_version': 'ps5',
           'zusammenfassung': f"{len(TR)} Trophäen · 1 Platin · {z['gold']} Gold · {z['silber']} Silber · {z['bronze']} Bronze · offline · mehrere Durchgänge",
           'gruppen': [{'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'}], 'roadmap': ROADMAP, 'hinweise': HINWEISE, 'trophaeen': TR},
          open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def zl(i, n, ziel, ort):
    return {'id': i, 'name': n, 'ziel': ziel, 'ort': ort, 'hinweis': ''}


KAT = [
    {'id': 'durchgaenge', 'name': 'Durchgänge', 'kurz': 'D', 'farbe': '#e9b65a', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Die geplanten Durchgänge laut Roadmap.',
     'eintraege': [{'id': 'd_licht', 'name': 'Lichtkampagne auf Silber (Hauptcharakter)', 'ort': 'Strahlender Retter Ancarias', 'hinweis': 'Schaltet Gold frei'},
                   {'id': 'd_schatten', 'name': 'Schattenkampagne auf Bronze, max. 20 % Karte', 'ort': 'Zielstrebig · Dunkler Herrscher Ancarias', 'hinweis': ''},
                   {'id': 'd_gold', 'name': 'Gold: ohne Tod und ohne Kauf', 'ort': 'Überlebenskünstler · Geizkragen', 'hinweis': 'Schaltet Platin frei'},
                   {'id': 'd_platin', 'name': 'Platin durchgespielt', 'ort': 'Heldenhafte Zähigkeit', 'hinweis': 'Schaltet Niob frei'},
                   {'id': 'd_niob', 'name': 'Niob gestartet', 'ort': 'Sagenhafte Zähigkeit', 'hinweis': ''}]},
    {'id': 'klassen', 'name': 'Klassen auf Stufe 15', 'kurz': 'K', 'farbe': '#d0573f', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Alle sieben Helden einmal auf Stufe 15.',
     'eintraege': [{'id': 'k_' + i, 'name': n, 'ort': t, 'hinweis': h} for i, n, t, h in [
         ('tempel', 'Tempelwächter', 'Das lebende Monument', ''), ('inqui', 'Inquisitor', 'Der Gefürchtete', 'Nur Schattenpfad'), ('elfe', 'Hochelfe', 'Held von Tyr Lysia', ''),
         ('dryade', 'Dryade', 'Eins mit der Natur', ''), ('schatten', 'Schattenkrieger', 'Der jagende Geist', ''), ('seraph', 'Seraphim', 'Gesegnet', 'Nur Lichtpfad'),
         ('drache', 'Drachenmagier', 'Herr der Flammen', '')]]},
    {'id': 'regionen', 'name': 'Storygebiete', 'kurz': 'R', 'farbe': '#c9a46a', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'In jedem Gebiet eine Storyquest erfüllen.',
     'eintraege': [{'id': 'r_' + str(i), 'name': n, 'ort': t, 'hinweis': ''} for i, (n, t) in enumerate([
         ('Nor Plat (Land der Orks)', 'Spaziergänger'), ('Drachenreich', 'Wanderer'), ("Sümpfe von Hissil'Ta", 'Handlungsreisender'), ('Wüsten von Bengaresh', 'Abenteurer'),
         ('Dschungelregion', 'Weltenbummler'), ('Dyr-Lain (Dryaden-Insel)', 'Entdecker'), ('Ödland', 'Expeditionsleiter')])]},
    {'id': 'zaehler', 'name': 'Zähler', 'kurz': '#', 'typ': 'zaehler', 'farbe': '#9fb0c0', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Stand eintragen – die meisten Werte zeigt das Spiel in den Statistiken.',
     'eintraege': [zl('z_staedte', 'Städte besucht', 42, 'Stadtführer'), zl('z_tempel', 'Tempel besucht', 20, 'Polytheist'), zl('z_buecher', 'Bücher gelesen', 33, 'Bücherwurm'),
                   zl('z_graeber', 'Grabinschriften gelesen', 100, 'Grabräuber'), zl('z_dungeons', 'Dungeons betreten', 100, 'Kerkermeister'), zl('z_drachen', 'Drachen erlegt', 5, 'Drachentöter'),
                   zl('z_bosse', 'Boss-Monster', 25, 'Kampfmaschine'), zl('z_karte', 'Karte erforscht (%)', 50, 'Meister-Kartograph'), zl('z_neben', 'Nebenquests erfüllt (%)', 50, 'Pflichtbewusst'),
                   zl('z_reit', 'Reitstrecke (km)', 300, 'Lonesome Rider'), zl('z_elite', 'Elite-Monster (in Hundert)', 14, 'Schlachtfest – 1.337'),
                   zl('z_monster', 'Monster (in Tausend)', 10, 'Schlachthaus – 10.000'), zl('z_traenke', 'Heiltränke (in Hundert)', 10, 'Medizinmann – 1.000')]},
    {'id': 'einmalig', 'name': 'Einmalige Ziele', 'kurz': '•', 'farbe': '#efe4d0', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Kleinigkeiten zum Abhaken.',
     'eintraege': [{'id': 'e_' + i, 'name': n, 'ort': t, 'hinweis': ''} for i, n, t in [
         ('ascaron', 'Geheime Hallen von Ascaron gefunden', 'Ascaron Fan'), ('set', 'Komplettes Rüstungsset getragen', 'Markentreue'), ('schmied', 'Etwas eingeschmiedet', 'Veredler'),
         ('kombo', 'Erste Kombo ausgeführt', 'Kombinatorik'), ('ka', 'Kampfkunst-Modifikation maximiert', 'Kampfkunst-Experte'), ('mio', '1.000.000 Gold besessen', 'Millionär'),
         ('reittier', 'Reittier benutzt', 'Easy Rider'), ('tele', 'Teleporter benutzt', 'Beam mich hoch!'), ('stufe35', 'Stufe 35 erreicht', 'Legendär')]]},
]
json.dump({'spiel': 'sacred2', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

SPIEL = {
    'id': 'sacred2', 'titel': 'Sacred 2 Remaster', 'kurztitel': 'Sacred 2', 'theme': 'sacred2', 'genre': 'Action-Rollenspiel (Hack & Slay, Open World)',
    'entwickler': 'SparklingBit · Publisher THQ Nordic (Original: Ascaron, 2008)', 'release': 'PS5: 11.11.2025', 'plattformen': ['PS5', 'Xbox Series X|S', 'PC'],
    'beschreibung': 'Die Neuauflage des Ascaron-Klassikers: Sieben Helden – vom Tempelwächter bis zum Drachenmagier – ziehen auf Licht- oder Schattenpfad durch das riesige Ancaria, '
                    'jagen Drachen, sammeln Sets und Runen und steigen bis zum Schwierigkeitsgrad Niob auf.',
    'kennzahlen_liste': [['Trophäen', len(TR), f"1 Platin · {z['gold']} Gold · {z['silber']} Silber · {z['bronze']} Bronze"], ['Helden', 7], ['Städte', 42], ['Tempel', 20],
                         ['Durchgangsgebunden', 3, 'ohne Tod · ohne Kauf · max. 20 % Karte']],
    'hinweis': '„Überlebenskünstler“, „Zielstrebig“ und „Geizkragen“ gelten nur für einen Durchgang – Bedingungen vor dem Start lesen. Für Gold, Platin und Niob immer denselben Hauptcharakter weiterspielen.',
    'cover': {'steam_appid': 3906660, 'igdb_suche': 'Sacred 2 Remaster'}, 'igdb_suche': 'Sacred 2 Remaster',
    'versionen': [{'id': 'ps5', 'name': 'PS5', 'info': f'{len(TR)} Trophäen inkl. Platin', 'art': 'platin'},
                  {'id': 'xsx', 'name': 'Xbox Series X|S', 'info': 'Erfolge · 1000 G', 'art': 'erfolge', 'gamerscore': 1000},
                  {'id': 'pc', 'name': 'PC (Steam/GOG)', 'info': '48 Erfolge (abweichend)', 'art': 'erfolge'}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Platin-Leitfaden', 'kicker': 'Leitfaden', 'text': 'Deutscher Leitfaden mit Roadmap und allen 47 Trophäen inkl. Voraussetzungen und Tipps – Fortschritt aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'kodex', 'titel': 'Unique-Kodex', 'kicker': 'Kodex', 'text': 'Alle Uniques aus der SacredWiki: für alle Klassen, Klassen-Uniques und Quest-Uniques – mit Bild, Werte-Tooltip, Fundinfos, Suche, Filter und „gesammelt“-Markierung.', 'url': 'kodex.html'},
        {'id': 'sammeln', 'titel': 'Platin-Checkliste', 'kicker': 'Checkliste', 'text': 'Durchgänge, sieben Klassen, Storygebiete, Zähler (Städte, Tempel, Bücher, Gräber, Dungeons, Drachen …) und einmalige Ziele.', 'url': 'sammeln.html'},
    ],
    'links': [['Trophäenliste PS5 (trophieshunter.com)', QUELLE], ['Unique-Datenbank (SacredWiki)', 'https://www.sacredwiki.org/index.php/Sacred_2:Uniques_Database'],
              ['Steam-Seite', 'https://store.steampowered.com/app/3906660/'], ['Orte von Ancaria (SacredWiki)', 'https://sacredwiki.org/index.php/Sacred_2:Places_of_Ancaria']],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), z, '· Checkliste', {k['id']: len(k['eintraege']) for k in KAT})
