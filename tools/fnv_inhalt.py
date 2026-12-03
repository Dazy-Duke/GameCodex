"""Erzeugt die Inhalte für Fallout: New Vegas (PS3) – content/falloutnv.

Trophäen: eigener deutscher Platin-Leitfaden nach trophies.de (Thema 47211), Namen/Stufen laut deutschem Fallout-Wiki (CC BY-SA).
Karte: Marker von wand.com („Mojave Wasteland“, aus einer HAR-Aufzeichnung → tools/fnv_wand_mapdata.json), Kartenbild content/falloutnv/karten/mojave.jpg.
Kodex: tools/fnv_kodex.py.  Copyright (c) 2026 by: Sascha Pick
"""
import json, math, pathlib, re

HIER = pathlib.Path(__file__).resolve().parent
OUT = HIER.parent / 'content' / 'falloutnv'
OUT.mkdir(parents=True, exist_ok=True)
FORUM = 'https://www.trophies.de/forum/thema/47211-troph%C3%A4en-leitfaden-fallout-new-vegas/'
H, DM, HH, OW, LR, GR = 'haupt', 'deadmoney', 'honesthearts', 'oldworldblues', 'lonesomeroad', 'gunrunners'

EIN = 'Muss in EINEM Durchgang erreicht werden. Fortschritt im Pip-Boy unter Daten → Sonstiges (Dreieck = Herausforderungen).'
ENDE = 'Teil der Enden-Roadmap (siehe oben). Vor dem Endkampf zusätzlich speichern – danach gibt es keine Rückkehr in die Spielwelt.'
KARA = 'Ideales Deck: 8 Sechsen, 8 Zehnen, 7 Buben, 7 Könige. Eine 10 mit König verdoppeln und eine 6 drauf (26); kommt der Gegner auf 21+, mit Buben zerstören. Ringo (Tankstelle Goodsprings) spielt schwach.'

# (Name, Stufe, Beschreibung, Voraussetzung, Tipp, Kategorie, Gruppe, verpassbar)
T = [
    ('Platin-Trophäe', 'platin', 'Sammle alle anderen Trophäen.', 'Alle 50 Hauptspiel-Trophäen (ohne DLC).', 'Kommt automatisch mit der letzten Trophäe.', 'Platin', H, False),
    ('Neuling', 'bronze', 'Erreiche Stufe 10.', 'Keine.', 'EP aus Gegnern, Schlössern, Terminals, Sprache und Quests. Extra „Heller Kopf“ hilft; im eigenen Bett schlafen gibt „Gut ausgeruht“ (mehr EP).', 'Stufe', H, False),
    ('Aufsteiger', 'silber', 'Erreiche Stufe 20.', 'Keine.', 'Wie „Neuling“. Das Extra „Entdecker“ erleichtert die Orts-Trophäen.', 'Stufe', H, False),
    ('Der Boss', 'silber', 'Erreiche Stufe 30.', 'Keine.', 'Wie oben. Das Extra „Hier und Jetzt“ auf Stufe 28 spart EP.', 'Stufe', H, False),
    ('Ein Freund, ein guter Freund', 'bronze', 'Rekrutiere einen Gefährten.', 'Keine.', 'Meist ED-E in Primm (Nash-Haus): reparieren mit Wissenschaft und Reparieren oder mit 3 Altmetall, 2 Sensormodulen und 1 Elektroschrott.', 'Gefährten', H, True),
    ('Die ganze Rasselbande ist da', 'silber', 'Rekrutiere alle Gefährten.', 'Acht Gefährten (Bedingungen in der Platin-Checkliste).', 'Gefährten müssen nicht gleichzeitig dabei sein.', 'Gefährten', H, True),
    ('Goldenes Handwerk', 'bronze', 'Stelle 20 Gegenstände her.', 'Werkbank/Nachladebank.', 'Am einfachsten an einer Nachladebank Munition zerlegen und neu bauen.', 'Handwerk', H, True),
    ('Mods sind in Mode', 'bronze', 'Installiere 20 Waffenmods.', 'Mods kaufen.', 'Mods wiegen nichts – auch ohne passende Waffe kaufbar. Händler in der Platin-Checkliste.', 'Handwerk', H, True),
    ('Wanderer der Mojave', 'bronze', 'Entdecke 50 Orte.', 'Keine.', 'Mit dem Extra „Entdecker“ (Stufe 20) werden alle Orte sichtbar. Die interaktive Karte hilft.', 'Erkundung', H, True),
    ('Meister der Mojave', 'silber', 'Entdecke 125 Orte.', 'Keine.', 'Wie oben.', 'Erkundung', H, True),
    ('Schneekönig', 'silber', 'Finde alle Schneekugeln.', 'Alle 7 des Hauptspiels.', 'Fundorte in der Platin-Checkliste. Bei Jane im Lucky-38-Penthouse für je 2.000 Kronkorken abgeben – man muss sie nicht gleichzeitig besitzen.', 'Sammeln', H, True),
    ('Weg mit dem Ramsch', 'bronze', 'Verkaufe Waren im Wert von 10.000 Kronkorken.', 'Ein Durchgang.', 'Auch ausgegebenes Geld bei Karawane oder im Casino zählt laut Leitfaden.', 'Zähler', H, True),
    ('Blaster-Master', 'bronze', 'Verursache 10.000 Schaden mit Energiewaffen.', 'Ein Durchgang.', EIN + ' Tipp: Gaußgewehr und Todeskrallen bei Quarry Junction (nördlich von Sloan) geduckt mit kritischen Schleichangriffen.', 'Zähler', H, True),
    ('Bomben-Liebhaber', 'bronze', 'Verursache 10.000 Schaden mit Sprengstoff.', 'Ein Durchgang.', EIN + ' Raketenwerfer auf Todeskrallen. Bug: Raketen machen zeitweise keinen Schaden – neu laden.', 'Zähler', H, True),
    ('Blei-Säer', 'bronze', 'Verursache 10.000 Schaden mit Schusswaffen.', 'Ein Durchgang.', EIN + ' Cazadores eignen sich gut.', 'Zähler', H, True),
    ('New-Vegas-Samurai', 'bronze', 'Verursache 10.000 Schaden mit Nahkampfwaffen.', 'Ein Durchgang.', EIN + ' Thermische Lanze ist ideal.', 'Zähler', H, True),
    ('Boxer der Alten Schule', 'bronze', 'Verursache 10.000 Schaden waffenlos.', 'Ein Durchgang.', EIN + ' Power- oder Verdrängerfaust.', 'Zähler', H, True),
    ('Stim-Ungsmacher', 'bronze', 'Heile 10.000 Schaden mit Stimpaks.', 'Ein Durchgang.',
     EIN + ' Stimpaks auf Schnelltaste, in starken Gebieten kämpfen. Arcade als Begleiter verstärkt die Heilung. Trick: tauchen, bis die Luft ausgeht, kurz vor dem Tod auftauchen und heilen. Julie Farkas gibt nach „Hoch-Zeit“ täglich einen Stimpak.', 'Zähler', H, True),
    ('Das große Fressen', 'bronze', 'Heile 10.000 Schaden mit Nahrung.', 'Ein Durchgang.', EIN + ' Gleicher Tauch-Trick; Großhorn-Steaks eignen sich. Arcade verstärkt auch hier.', 'Zähler', H, True),
    ('Metallener Daumen', 'bronze', 'Repariere 30 Gegenstände.', 'Zwei gleiche Gegenstände im Inventar.', 'Günstige Waffen/Rüstungen doppelt kaufen und reparieren.', 'Zähler', H, True),
    ('Dietrich von Vegas', 'bronze', 'Knacke 25 Schlösser.', 'Fertigkeit Schlösser knacken.', 'Kommt meist nebenbei; sonst unbesuchte Orte abklappern.', 'Zähler', H, True),
    ('Mojave-Computer-Club', 'bronze', 'Hacke 25 Terminals.', 'Fertigkeit Wissenschaft.', 'Treffer-Anzeige zur Eingrenzung nutzen. Bei drei Fehlversuchen Terminal verlassen und neu öffnen.', 'Zähler', H, True),
    ('König der Beutelschneider', 'bronze', 'Begehe 50 Taschendiebstähle.', 'Fertigkeit Schleichen.',
     'Unbewegliche RNK-Soldaten an Barrikaden bestehlen, vorher speichern. Oder mit Stealth Boy Sarah im Vault-21-Geschenkeladen (unendlich Bier und Kaugummi).', 'Zähler', H, True),
    ('Mitreißender Redner', 'bronze', 'Bestehe 50 Sprachherausforderungen.', 'Sprache 25–35.',
     'Endlos-Methode: Emily Ortal (vor dem Lucky 38) – Quest „Wenn der Mond über dem Turm steht“, Wanze platzieren, melden, dann wiederholt „Gibt es eine andere Möglichkeit, an die Daten von Mr. House zu kommen?“ (Sprache 35). '
     'Alternativ Angela Williams (Camp McCarran, Sprache 25) oder Ultra-Luxe-Eingang mit kleiner versteckter Waffe (Schleichen 50).', 'Zähler', H, True),
    ('Die Karawane zieht nicht weiter', 'bronze', 'Gewinne 3 Partien Karawane.', 'Ein Deck.', KARA, 'Glücksspiel', H, True),
    ('Karawanenführer', 'silber', 'Gewinne 30 Partien Karawane.', 'Ein Deck.', KARA, 'Glücksspiel', H, True),
    ('Einarmiger Bandit', 'bronze', 'Spiele 10 Runden am Spielautomaten.', 'Casino.', 'Ergebnis egal.', 'Glücksspiel', H, True),
    ('Nichts geht mehr', 'bronze', 'Spiele 10 Runden Roulette.', 'Casino.', 'Ergebnis egal.', 'Glücksspiel', H, True),
    ('Einundzwanzig', 'bronze', 'Spiele 10 Runden Blackjack.', 'Casino.', 'Ergebnis egal.', 'Glücksspiel', H, True),
    ('Ein Kurier sprengt die Bank', 'silber', 'Erhalte Hausverbot in allen Casinos des Strips.', 'Tops 10.000, Gomorrah 9.000, Ultra-Luxe 15.000 Chips Gewinn.',
     'Blackjack: bei 17–20 stehen, Paare splitten, bei 10/11 verdoppeln. Vor jeder Hand speichern hilft.', 'Glücksspiel', H, True),
    ('Hardcore', 'gold', 'Spiele das ganze Spiel im Hardcore-Modus.', 'Hardcore ab Verlassen von Doc Mitchells Haus bis zum Ende aktiv.',
     'Hunger, Durst, Schlaf beachten; Verkrüppelungen heilen nur Ärzte oder Arzttaschen (Werkbank, Medizin 40). Es gibt einen Speedrun (ca. 1 Stunde, Yes-Man-Route) – siehe Leitfaden auf trophies.de. Unabhängig vom Schwierigkeitsgrad.', 'Durchgang', H, True),
    ('Gehirnerschütterung für Anfänger', 'bronze', 'Schließe „Gehirnerschütterung für Anfänger“ ab.', 'Story.', 'Automatisch nach der ersten Mission.', 'Story', H, False),
    ('Da sind sie lang!', 'silber', 'Schließe „Da sind sie lang!“ ab.', 'Story.', 'Automatisch.', 'Story', H, False),
    ('Ring-a-Ding-Ding!', 'silber', 'Schließe „Ring-a-Ding-Ding!“ ab.', 'Story.', 'Automatisch. Ob Benny stirbt oder flieht, ist egal.', 'Story', H, False),
    ('Der House gewinnt immer', 'silber', 'Schließe „Der House gewinnt immer“ ab.', 'Mr.-House-Weg.',
     'Chip holen, Securitron-Upgrade im Fort, Boomer gewinnen („Volare!“), Omerta-Quest „Schweigen ist Gold“, Bruderschaftsbunker zerstören (Selbstzerstörungscode), ggf. Kimball beschützen, Modul im Eldorado-Umspannwerk. ' + ENDE, 'Enden', H, True),
    ('Für die Republik, Teil 2', 'silber', 'Schließe „Für die Republik, Teil 2“ ab.', 'RNK-Weg.', ENDE, 'Enden', H, True),
    ('Gebt Caesar, was des Caesars ist', 'silber', 'Schließe „Gebt Caesar, was des Caesars ist“ ab.', 'Legions-Weg.',
     'Securitron-Vault, Benny töten, Mr. House töten, Boomer gewinnen, Feinschmecker-Gesellschaft, Bruderschaftsbunker zerstören, „Tumor, et brute“ (Medizin 75 oder Diagnosemodul), Kimball töten. ' + ENDE, 'Enden', H, True),
    ('Wild Card', 'silber', 'Schließe „Wild Card“ ab.', 'Yes-Man-Weg.', ENDE, 'Enden', H, True),
    ('Alles oder Nichts', 'bronze', 'Gewinne die Schlacht am Damm für Mr. House.', 'House-Ende.', ENDE, 'Enden', H, True),
    ('Veni, Vidi, Vici', 'bronze', 'Gewinne die Schlacht am Damm für die Legion.', 'Legions-Ende.', ENDE, 'Enden', H, True),
    ('Heureka!', 'bronze', 'Gewinne die Schlacht am Damm für die RNK.', 'RNK-Ende.', ENDE, 'Enden', H, True),
    ('Freiheit zu, Freiheit von', 'bronze', 'Gewinne die Schlacht am Damm für dich selbst.', 'Yes-Man-Ende.', ENDE, 'Enden', H, True),
    ('Flieger, grüß mir die Sonne', 'bronze', 'Schließe „Flieger, grüß mir die Sonne“ ab.', 'Novac.',
     'Manny Vargas will, dass du REPCONN (Hauptquartier) von Ghulen befreist. Zu Jason Bright, Keller räumen, die Raketen reparieren (oder mit Chris Haversam/Wissenschaft die Route ändern). Endet mit dem Raketenstart.', 'Quests', H, False),
    ('Tops-Stars', 'bronze', 'Schließe „Talentpool“ ab.', 'The Tops.',
     'Tommy Torini im Aces-Theater ansprechen, vier Künstler finden: am Tor Richtung Gomorrah, im Atomic Wrangler (Freeside, nach Vertragsauflösung), Novac (Dino-Dee-lite, Zimmer oben) und in der Mojave östlich des Eldorado-Trockensees.', 'Quests', H, True),
    ('Return to Sender', 'bronze', 'Schließe „Return to Sender“ ab.', 'Camp Forlorn Hope, guter RNK-Ruf.',
     'Funkerin im linken Kommandozelt: Codes zu den Ranger-Stationen Alpha bis Foxtrot bringen, Meldungen in drei Stationen prüfen, dann Camp Golf, zurück zur Funkerin.', 'Quests', H, True),
    ('Arizonakiller', 'bronze', 'Schließe „Arizonakiller“ ab.', 'Nur Legions-Weg.', 'RNK-Verkleidung vom Legionär, durchs Besucherzentrum, Kimball nach der Landung erschießen und fliehen.', 'Quests', H, True),
    ('Es geschah am helllichten Tag', 'bronze', 'Schließe „Es geschah am helllichten Tag“ ab.', 'House-, RNK- oder Yes-Man-Weg, positiver RNK-Ruf.',
     'Mit dem Ranger am Damm zum Turm, den verkleideten Legions-Attentäter ausschalten und melden. Abkürzung mit Hund (Rex/Ranger-Hund): auf dem Dach des Besucherzentrums den Ingenieur in Weiß ansprechen und töten.', 'Quests', H, True),
    ('Im Auftrag des Kings', 'bronze', 'Schließe „Im Auftrag des Kings“ ab.', 'Freeside.',
     'King in der „Schule der Verkörperung“: Orris beobachten, im Old Mormon Fort fragen, Lager der Landbesetzer untersuchen, zum King, Schießerei am Bahnhof friedlich lösen, wieder zum King.', 'Quests', H, True),
    ('Dem Ingeniör ist nix zu schwör', 'bronze', 'Schließe „Dem Ingeniör ist nix zu schwör“ ab.', 'HELIOS One, nicht mit der RNK verfeindet.',
     'Ingenieur Fantastic ansprechen, die zwei Terminals draußen bedienen, drinnen kämpfen (Impulsgranaten), Notstrom reparieren (Reparieren 35 oder Wissenschaft 45), Strom verteilen, zurück zu Fantastic.', 'Quests', H, True),
    ('Volare!', 'bronze', 'Schließe „Volare!“ ab.', 'Nellis-Luftwaffenbasis (Boomer).',
     'Pearl ansprechen: Jack hilft (Romanze mit der Rothaarigen der Crimson Caravan), Loyal braucht Solarteile von HELIOS One, den Jungen bei den Baracken anhören, dann den B-29-Bomber im Lake Mead mit Atemgerät und Luftkissen bergen.', 'Quests', H, True),
    ('Die Legende des Sterns', 'bronze', 'Schließe „Die Legende des Sterns“ ab.', '50 Sternkronkorken.',
     'Sunset-Sarsaparilla-Hauptquartier (westlich des Strips) – Festus ansprechen. Fundorte auf der Karte/Checkliste; Kronkorken kommen auch zufällig aus Sarsaparilla-Flaschen. Nach der Abgabe die eingestürzte Decke hoch zum Loch und zur Waffe „Piu Piu“. Festus NICHT deaktivieren.', 'Quests', H, True),
    # Dead Money
    ('Das Team', 'bronze', 'Rekrutiere Dean Domino, Christine und Hund.', 'DLC „Dead Money“.', 'Automatisch über die Halsband-Quests 8, 12 und 14.', 'Dead Money', DM, False),
    ('Abgang', 'silber', 'Stelle Vater Elijah in der Sierra-Madre-Vault.', 'Dead Money.', 'Schließt sich mit „Schließfach“ aus – vor dem Tresor manuell speichern.', 'Dead Money', DM, True),
    ('Lass es krachen', 'bronze', 'Beende die Gala-Eröffnung der Sierra Madre.', 'Dead Money.', 'Automatisch.', 'Dead Money', DM, False),
    ('Schließfach', 'gold', 'Schließe Vater Elijah in der Vault ein.', 'Dead Money.', 'Unbemerkt bleiben, wenn Elijah den Tresor betritt, hinausschleichen und die Vault verlassen.', 'Dead Money', DM, True),
    ('Sierra-Madre-Souvenirliebhaber', 'silber', 'Sammle 500 Sierra-Madre-Chips.', 'Dead Money.', 'Vor dem Verlassen des DLCs – keine Rückkehr!', 'Dead Money', DM, True),
    # Honest Hearts
    ('Verlerne die Hand ihre Kunst', 'gold', 'Evakuiere Zion.', 'DLC „Honest Hearts“.', 'Vor „Aufziehende Stürme“ Daniel helfen. Schließt sich mit „Oh, Tochter Babylons!“ aus – speichern.', 'Honest Hearts', HH, True),
    ('Im fremden Land', 'bronze', 'Suche das Zion-Tal nach den Weißbeinen ab.', 'Honest Hearts.', 'Automatisch.', 'Honest Hearts', HH, False),
    ('Oh, Tochter Babylons!', 'silber', 'Vernichte die Weißbeine.', 'Honest Hearts.', 'Vor „Aufziehende Stürme“ Joshua helfen.', 'Honest Hearts', HH, True),
    ('Wenn wir an Zion dachten', 'bronze', 'Erreiche Zion.', 'Honest Hearts.', 'Automatisch.', 'Honest Hearts', HH, False),
    ('Bringe unser Glück wieder', 'silber', 'Versorge Daniel und das Tränenvolk.', 'Honest Hearts.', 'Automatisch im Verlauf.', 'Honest Hearts', HH, False),
    # Old World Blues
    ('Herzschrittmacher!', 'bronze', 'Finde den X-13-Kardioregulator-Schleichanzug.', 'DLC „Old World Blues“.', 'Nach „X-13: Angriff des Infiltrators!“.', 'Old World Blues', OW, False),
    ('Entscheiden Sie sich', 'bronze', 'Behalte einen offenen Geist … für dein Gehirn.', 'Old World Blues.', 'Nach „Alte-Welt-Blues“.', 'Old World Blues', OW, False),
    ('Sich Freunde machen', 'silber', 'Reaktiviere alle Roboterassistenten des Beckens.', 'Old World Blues.', 'Nach „Alle meine Freunde haben Aus-Schalter“.', 'Old World Blues', OW, False),
    ('Ausgetrickst', 'gold', 'Schließe Old World Blues ab.', 'Old World Blues.', 'Automatisch.', 'Old World Blues', OW, False),
    ('Rückgrats-punktiert', 'bronze', 'Finde die Frequenz des X-8-Puls-Desensibilisierers.', 'Old World Blues.', 'Nach „X-8: Highschool-Horror!“.', 'Old World Blues', OW, False),
    # Lonesome Road
    ('ED-Experte', 'bronze', 'Finde alle Upgrades für ED-E.', 'DLC „Lonesome Road“.', 'Fünf Upgrades in zerstörten Augenbots in der Kluft.', 'Lonesome Road', LR, False),
    ('Verdammt, es zu wiederholen', 'bronze', 'Bestimme das Schicksal aller Kluftbewohner.', 'Lonesome Road.', 'Nach „Der Start“.', 'Lonesome Road', LR, False),
    ('Lokalheld', 'gold', 'Beende Lonesome Road.', 'Lonesome Road.', 'Nach „Apokalypse“.', 'Lonesome Road', LR, False),
    ('Der rote Schein der Rakete', 'silber', 'Rüste die Waffe der Kluft vollständig auf.', 'Lonesome Road.', 'Drei Mods (Alphaschlag, Autoraketenwerfer, Weitsicht) an Verkaufsterminals kaufen (je 13.000–15.000) – besitzen reicht, danach wieder verkaufen.', 'Lonesome Road', LR, False),
    ('Sprengkommando', 'silber', 'Zünde alle 30 Sprengköpfe in der Kluft.', 'Lonesome Road.', 'Mit dem Laserzünder aus sicherer Entfernung.', 'Lonesome Road', LR, False),
    # Gun Runners' Arsenal
    ('Der Herausforderung gewachsen', 'bronze', 'Schließe drei WSA-Herausforderungen mit einem Stern ab.', 'DLC „Gun Runners’ Arsenal“.', 'Fortschritt im Pip-Boy unter Notizen.', 'Gun Runners’ Arsenal', GR, True),
    ('Kampf-Veteran', 'silber', 'Schließe drei WSA-Herausforderungen mit zwei Sternen ab.', 'Gun Runners’ Arsenal.', 'Einige verlangen einmalige Personen (Benny, Caesar, House, Kimball …) – vorher mit starker Waffe schwächen.', 'Gun Runners’ Arsenal', GR, True),
    ('Nur für Profis', 'gold', 'Schließe drei WSA-Herausforderungen mit drei Sternen ab.', 'Gun Runners’ Arsenal.', 'Wie oben.', 'Gun Runners’ Arsenal', GR, True),
    ('Kurioses und Reliquien', 'bronze', 'Verursache 10.000 Schaden mit einzigartigen Mojave-Waffen.', 'Gun Runners’ Arsenal.', 'Nur Unikate des Hauptspiels (grün unterlegt). Tipp: „Die Knarre“ aus dem Dino-Bite-Geschenkeladen in Novac.', 'Gun Runners’ Arsenal', GR, True),
    ('Meister des Arsenals', 'silber', 'Verursache 10.000 Schaden mit WSA-Waffen.', 'Gun Runners’ Arsenal.', 'Bei den Waffenschiebern und Van Graffs. Die Powerfaust (WSA) zählt auch für „Boxer der Alten Schule“.', 'Gun Runners’ Arsenal', GR, True),
]
TR = [{'id': f'nv_{n:02d}', 'psn_id': None, 'name': a, 'stufe': b, 'gs': None, 'beschreibung': c, 'voraussetzung': d, 'tipp': e, 'kategorie': f, 'gruppe': g, 'verpassbar': v}
      for n, (a, b, c, d, e, f, g, v) in enumerate(T)]
hz = {s: sum(1 for t in TR if t['stufe'] == s and t['gruppe'] == H) for s in ('platin', 'gold', 'silber', 'bronze')}
assert hz == {'platin': 1, 'gold': 1, 'silber': 13, 'bronze': 36}, hz

ROADMAP = [
    {'titel': '1. Bis „Ring-a-Ding-Ding!“', 'text': 'Story bis The Tops spielen. Nebenbei Gefährten, Schneekugeln, Sternkronkorken, Quests und Zähler (alle Schadens-/Heil-Zähler laufen nur innerhalb EINES Durchgangs).'},
    {'titel': '2. Caesar & Securitron-Vault', 'text': 'Caesars Einladung ins Fort folgen; dort Mr. Houses Auftrag erfüllen (Securitron-Upgrade) – Caesar wertet das trotzdem als Erfolg. Zu Mr. House ins Lucky 38: Speicherstand 1.'},
    {'titel': '3. Ende House', 'text': 'Alle House-Missionen, vor der Schlacht Speicherstand 2. Schlacht gewinnen → „Der House gewinnt immer“ + „Alles oder Nichts“.'},
    {'titel': '4. Ende RNK', 'text': 'Speicherstand 1 laden, House töten. RNK-Quests bis zu den Kings und Legions-Quests bis zu den Boomern, Speicherstand 3. RNK fertig spielen → „Für die Republik, Teil 2“ + „Heureka!“.'},
    {'titel': '5. Ende Legion & Wild Card', 'text': 'Passenden Stand laden und die Legion abschließen („Gebt Caesar …“ + „Veni, Vidi, Vici“). Für Yes-Man: House töten, Yes-Man anschließen und für dich selbst gewinnen.'},
    {'titel': '6. Hardcore', 'text': 'Eigener Durchgang mit Hardcore ab Doc Mitchells Haus – am schnellsten über die Speedrun-Route (Yes-Man).'},
]
HINWEISE = ['51 Trophäen (1 Platin, 1 Gold, 13 Silber, 36 Bronze), offline; dazu 25 DLC-Trophäen. 43 Trophäen gelten als verpassbar.',
            'Bug: Das Spiel kann den letzten Speicherstand und Autosave löschen – immer mehrere manuelle Stände anlegen. Große Spielstände ruckeln und stürzen ab: Gegner vollständig ausplündern.',
            'Vor dem Endkampf gibt es eine Warnung – danach keine Rückkehr in die Spielwelt.']
json.dump({'spiel': 'falloutnv', 'psn_suche': 'Fallout: New Vegas', 'forum_url': FORUM, 'standard_version': 'ps3',
           'zusammenfassung': '51 Trophäen · 1 Platin · 1 Gold · 13 Silber · 36 Bronze · dazu 25 DLC-Trophäen · offline',
           'gruppen': [{'id': H, 'name': 'Hauptspiel', 'psn': 'default'}, {'id': DM, 'name': 'DLC: Dead Money', 'psn': '001'}, {'id': HH, 'name': 'DLC: Honest Hearts', 'psn': '002'},
                       {'id': OW, 'name': 'DLC: Old World Blues', 'psn': '003'}, {'id': LR, 'name': 'DLC: Lonesome Road', 'psn': '004'}, {'id': GR, 'name': 'DLC: Gun Runners’ Arsenal', 'psn': '005'}],
           'roadmap': ROADMAP, 'hinweise': HINWEISE, 'trophaeen': TR}, open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------------------ Karte (wand.com-Marker)
MD = json.load(open(HIER / 'fnv_wand_mapdata.json', encoding='utf-8'))['mapData']
KARTE = 'mojave'
UK = {  # Unterkategorie (Icon) → (id, Name, Kürzel, Farbe)
    'city': ('staedte', 'Städte & Siedlungen', '⌂', '#ffb642'), 'building': ('gebaeude', 'Gebäude', '▣', '#e0c080'), 'roundies:architecture-factory': ('fabriken', 'Fabriken', '⚙', '#c9a46a'),
    'roundies:utility-3-flag-two': ('wahrzeichen', 'Wahrzeichen', '⚑', '#d9c27a'), 'star': ('militaer', 'Militär', '★', '#8fbf6a'), 'monument': ('sehens', 'Sehenswürdigkeiten', '◆', '#bfa36a'),
    'house-chimney': ('unterschlupf', 'Unterschlüpfe', '⌂', '#a3906a'), 'mountain': ('hoehlen', 'Höhlen & Berge', '▲', '#9c8f7a'), 'roundies:utility-1-underline': ('unterirdisch', 'Unterirdisch', '▼', '#8f8a80'),
    'vault': ('vaults', 'Vaults', 'V', '#4fa3ff'), 'doctor': ('aerzte', 'Ärzte', '✚', '#ff6b6b'), 'shopping-bag': ('haendler', 'Händler', '$', '#7fe08a'), 'face-cowboy-hat': ('personen', 'Personen', '☺', '#e6b8ff'),
    'cassette-tape': ('holo', 'Holobänder', '▤', '#ffd36b'), 'book': ('buecher', 'Fertigkeitsbücher', 'B', '#ffe08a'), 'notebook': ('magazine', 'Magazine', 'M', '#ffc96b'),
    'circle-star': ('sterne', 'Sternkronkorken', '✪', '#ff8a3d'), 'shield': ('ruestung', 'Rüstung', '⛨', '#6bb5ff'), 'shield-plus': ('unikat_r', 'Einzigartige Rüstung', '⛨', '#3f8fff'),
    'roundies:airport-and-hotels-weapon-case': ('waffen', 'Waffen', '⚔', '#ff9f9f'), 'raygun': ('unikat_w', 'Einzigartige Waffen', '✦', '#ff5c5c'),
    'diamond-exclamation': ('hauptquests', 'Hauptquests', '!', '#ff3d3d'), 'lightbulb-exclamation': ('nebenquests', 'Nebenquests', '?', '#ffb0b0'), 'roundies:home-equipment-fridge': ('automaten', 'Automaten', '▢', '#c0c0c0'),
}
TITEL = {"Ain't that a kick in the head": 'Gehirnerschütterung für Anfänger', 'They Went That-a-Way': 'Da sind sie lang!', 'They Went That-a-Way (II)': 'Da sind sie lang! (II)',
         'Back in the saddle (II)': 'Zurück im Sattel (II)', 'Back in the saddle (III)': 'Zurück im Sattel (III)', 'Run Goodsprings Run': 'Lauf, Goodsprings, lauf',
         'By a Campfire on the Trail': 'Am Lagerfeuer auf dem Pfad', 'A Valuable Lesson': 'Eine wertvolle Lektion', 'Great Khan Armorer': 'Großkhan-Waffenschmied',
         'Wild Card: Side Bets (Brotherhood Of Steel)': 'Wild Card: Nebenwetten (Stählerne Bruderschaft)', "You'll Know It When It Happens": 'Es geschah am helllichten Tag',
         'Sierra Madre Vending Machine': 'Sierra-Madre-Automat', 'Crashed B-29': 'Abgestürzte B-29'}
UEB = {  # englische Beschreibungen → Deutsch (eigene Übersetzung)
    '5auUwTD6hY': 'Allied-Technologies-Büros, östlichster Raum: auf einem Eckschreibtisch neben leeren Flaschen.',
    'YjmbEtutxQ': 'Automatisch zu Beginn nach dem Aufwachen in Doc Mitchells Haus. Belohnung: Vault-21-Overall, Pip-Boy 3000, 18 Kronkorken, Startwaffe je nach gewählter Fertigkeit, 6 Haarnadeln (12 mit Schlösser knacken).',
    'yfg7z6uA8h': 'Nach „Zurück im Sattel“ Joe Cobb beim Prospector Saloon ansprechen. Belohnung: Ruhm bei den Pulverbanditen, Schande in Goodsprings.',
    'YyhXJg8mci': 'Startet nach „Gehirnerschütterung für Anfänger“ beim Verlassen von Doc Mitchells Haus. Belohnung: 1.000 EP.',
    'mp2NxHhpfA': 'Jean Sky Diving, Raummitte-Ost: auf dem Schreibtisch neben einer leeren Flasche und dem Spindschlüssel.',
    'H3QUdY6CnN': 'Unterschlupf. Nicht feindlich, aber für niedrige Stufen gefährlich (Vipers-Bande, Todeskrallen). Beute: Sunset-Sarsaparilla-Sternkronkorken.',
    'thnH0sjyly': 'Harpers Hütte, hinterer Raum: auf dem Tisch mit dem Ventilator.', 'aumvI1HsVq': 'Altes Atomtestgelände, in der Test-Hütte: auf dem Schreibtisch bei den Chemie-Kolben.',
    'YKEoSkpGdX': 'Scharfschützennest: oben auf der mittleren Bank.', 'UAyMrjCDAp': 'Person. Cottonwood Cove, Büro von Aurelius von Phoenix im 1. Stock – Befehlshaber der Legion.',
    'anInTX7xXp': '188. Handelsposten: auf der Theke beim Händler Samuel.', '9cNqVq7yuz': 'Händler in der Großkhan-Waffenkammer.',
    'sEi5CyUVZE': 'Startet nach dem Gespräch mit Jessup im Versteck der Großkhane. Belohnung: 900–1.200 EP.',
    '0KKa1x9YZj': 'Person. Ruinen nördlich des Westeingangs der Süd-Vegas-Ruinen – Ziel des Kopfgelds von Three-Card.',
    '3vBLa7gHKa': 'Sunny gibt 60 5,56-mm-Patronen; ihr mit Cheyenne nach Südosten Richtung Goodsprings-Quelle folgen. Mit „[TUTORIAL BEENDEN]“ lässt sich die Quest an drei Stellen sofort abschließen.',
    'tZ21Id9XEg': 'Die Geckos am südlichen Brunnen töten. Belohnung: Gereinigtes Wasser, Ruhm in Goodsprings, 50 Kronkorken.',
    'i4N1tMuyJo': 'Nach „Zurück im Sattel“ Sunny Smiles am Lagerfeuer hinter dem Saloon ansprechen. Belohnung: Heilpuder.',
    'sI8Luls7Ev': 'Wie von Deputy Beagle beschrieben über Nipton nach Novac.', 'ktxhwITewU': 'Nebenquest „Flieger, grüß mir die Sonne“ abschließen – dann verrät Manny Vargas Details zu den Khans.',
    '3xbEVfaGRS': 'Benny im Tops Casino stellen (vier Leibwächter). Belohnung: 1.000 EP und die Trophäe. Möglich: mit ihm schlafen und ihn im Schlaf töten, sofort töten oder laufen lassen und im Fort töten.',
    'y7LRgnK4Fv': 'Den nordwestlichen Bunker in Hidden Valley betreten – drei Paladine verhören dich. Du kannst Yes-Man danach sagen, dass du die Bruderschaft ignorierst.',
    'ZtHzcIHXao': 'Nach der „wahren“ Sunset-Sarsaparilla-Geschichte nach dem echten Preis fragen: Festus erwähnt einen Zusatzpreis. Dabei scheitert „Die Legende des Sterns“ zunächst.',
    'R3IoyKTAq5': 'Verlassener Bruderschaftsbunker – im verschlossenen Raum (Schloss: mittel).',
    'sqjM30UZxT': 'Teil von drei Fraktionswegen: Colonel Moore (RNK), Mr. House oder Yes-Man. Für die Legion gibt es das Gegenstück „Arizonakiller“. Belohnung: 1.000 EP, RNK-Ruhm.',
}


def md(t):
    out = []
    for z in (t or '').split('\n'):
        z = z.strip()
        if not z or re.fullmatch(r'[#|:\- ]+', z):
            continue
        z = re.sub(r'^#+\s*', '', z)
        z = z.replace('***', '').replace('**', '').replace('*', '').strip()
        z = z.strip('|').replace('|', ' · ').strip()
        z = re.sub(r'^- ', '• ', z)
        if z in ('Gebäude', 'Berg', 'Stadt', 'NPC', 'Holotape', 'Fähigkeitenbuch', 'Einzigartige Waffe'):
            continue
        out.append(z)
    ERS = [('Notable NPCs', 'Bemerkenswerte NPCs'), ('Notable Loot', 'Bemerkenswerte Beute'), ('Notable loot', 'Bemerkenswerte Beute'), ('Faction:', 'Fraktion:'), ('Hostile:', 'Feindlich:'),
           ('Location:', 'Ort:'), ('Where to Find It', 'Fundort'), ('Rewards', 'Belohnungen'), ('Merchant', 'Händler'), ('Safehouse', 'Unterschlupf'), ('Factory', 'Fabrik'),
           ('Cave', 'Höhle'), ('Landmark', 'Wahrzeichen'), ('Building', 'Gebäude'), ('Military', 'Militär')]
    for i, z in enumerate(out):
        for a, b in ERS:
            z = z.replace(a, b)
        z = re.sub(r'\bNone\b', 'Keine', z)
        z = re.sub(r'\bNo\b', 'Nein', z)
        out[i] = z
    out = [z for z in out if z not in ('Fabrik', 'Höhle', 'Wahrzeichen', 'Gebäude', 'Militär', 'Unterschlupf', 'Händler')]
    return ' '.join(x if x.endswith(('.', ':', '!', '?')) or x.startswith('•') else x + '.' for x in out).replace('.. ', '. ').strip()


def merc(lng, lat):
    s = math.sin(math.radians(lat))
    return round((lng + 180) / 360, 5), round(0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi), 5)


ICON = {s['externalId']: s['icon'] for s in MD['metadata']['subcategories']}
kat = {}
for f in MD['geojson']['features']:
    p = f['properties']
    ic = ICON[p['subcategoryExternalId']]
    kid, kn, ku, fa = UK[ic]
    k = kat.setdefault(kid, {'id': kid, 'name': kn, 'kurz': ku, 'farbe': fa, 'orte': []})
    x, y = merc(*f['geometry']['coordinates'])
    name = TITEL.get(p['title'], p['title'])
    if ic == 'circle-star':
        n = re.search(r'\(x(\d+)\)', name)
        name = 'Sternkronkorken' + (f' ×{n.group(1)}' if n else '')
    k['orte'].append({'id': 'w_' + p['externalId'], 'name': name, 'text': UEB.get(p['externalId']) or md(p.get('description')),
                      'pos': {'k': KARTE, 'x': x, 'y': y, 'ca': True, 'genau': True}, 'karte': KARTE})
ORDER = [v[0] for v in UK.values()]
json.dump({'quelle': 'wand.com „Mojave Wasteland“ (Marker und Texte, eigene Übersetzungen)', 'kategorien': sorted(kat.values(), key=lambda k: ORDER.index(k['id']))},
          open(OUT / 'karte_orte.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

# ------------------------------------------------------------ Platin-Checkliste
GEF = [('Craig Boone', 'Novac', 'Quest um seine verschwundene Frau: den Schuldigen nennen; Beweise im Safe der Motelrezeption.'),
       ('ED-E', 'Primm, Nash-Haus', 'Reparieren: Wissenschaft 55 + Reparieren 35 oder Reparieren 65 (alternativ Bauteile).'),
       ('Lily', 'Jacobstown', 'Quest „Nachtpirscher, ick hör dir trapsen“ erledigen.'), ('Veronica', '188. Handelsposten', 'Direkt rekrutierbar.'),
       ('Arcade Gannon', 'Old Mormon Fort', 'Quest „Hoch-Zeit“ für Julie Farkas – oder viel Sprache bzw. Intelligenz höchstens 3.'),
       ('Rose of Sharon Cassidy', 'Mojave-Außenposten', 'Karawanen-Auftrag der Crimson Caravan bis zu ihr abschließen, dann ansprechen.'),
       ('Raul', 'Black Mountain', 'Mit Wissenschaft 100 befreien oder Tabithas Schlüssel stehlen/abnehmen.'), ('Rex', 'Freeside', 'Vom King geliehen, um ein Heilmittel zu finden.')]
KUGELN = [('Goodsprings', 'Friedhof, am Grab.'), ('Old Mormon Fort', 'Julies Turm im Westen, auf einem Regal.'), ('Jacobstown', 'Lodge, auf dem Tresen beim Betreten.'),
          ('Lucky 38', 'Cocktail-Lounge (nach Gespräch mit Mr. House offen), Barbereich hinter einer Kasse.'), ('Vault 21', 'Hinter einer verschlossenen Tür nördlich des Aufenthaltsraums.'),
          ('Nellis-Luftwaffenbasis', 'Boomer-Museum, auf einem Tisch.'), ('Hoover-Staudamm', 'Besucherzentrum, Westseite, auf dem Empfangstresen.')]
MODS = [('Chet (Goodsprings)', '2'), ('Cliff (Novac)', '4'), ('Schrottplatz', '1'), ('Waffenhändler (188. Handelsposten)', '2'), ('Alexander (188. Handelsposten)', '6 – ab Schusswaffen 40'),
        ('Gloria Van Graff (Freeside)', '3'), ('Waffenschieber', '8'), ('Blake (Crimson Caravan)', '6')]
STARS = sorted(kat['sterne']['orte'], key=lambda o: (o['pos']['y'], o['pos']['x']))
KAT = [
    {'id': 'gefaehrten', 'name': 'Gefährten', 'kurz': 'G', 'farbe': '#ffb642', 'trophaee': 'Die ganze Rasselbande ist da', 'quelle': 'trophies.de, zusammengefasst', 'beschreibung': 'Alle acht einmal rekrutieren.',
     'eintraege': [{'id': f'gf_{i}', 'name': n, 'ort': o, 'hinweis': h} for i, (n, o, h) in enumerate(GEF, 1)]},
    {'id': 'kugeln', 'name': 'Schneekugeln', 'kurz': '❄', 'farbe': '#9fd8ff', 'trophaee': 'Schneekönig', 'quelle': 'trophies.de', 'beschreibung': 'Sieben Schneekugeln des Hauptspiels; bei Jane für je 2.000 Kronkorken abgeben.',
     'eintraege': [{'id': f'sk_{i}', 'name': f'Schneekugel {n}', 'ort': o, 'hinweis': ''} for i, (n, o) in enumerate(KUGELN, 1)]},
    {'id': 'sterne', 'name': 'Sternkronkorken-Fundorte', 'kurz': '✪', 'farbe': '#ff8a3d', 'trophaee': 'Die Legende des Sterns', 'quelle': 'wand.com (übersetzt)',
     'beschreibung': '50 Fundorte (manche mit mehreren Kronkorken) – auch auf der interaktiven Karte. Kronkorken gibt es zudem zufällig in Sarsaparilla-Flaschen.',
     'eintraege': [{'id': o['id'], 'name': f'{o["name"]} – Fundort {i}', 'ort': o['text'] or 'Siehe Karte.', 'hinweis': ''} for i, o in enumerate(STARS, 1)]},
    {'id': 'enden', 'name': 'Fraktionen & Enden', 'kurz': 'E', 'farbe': '#ff5c5c', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Je Fraktion den Weg und die Schlacht am Damm.',
     'eintraege': [{'id': f'en_{i}', 'name': n, 'ort': o, 'hinweis': ''} for i, (n, o) in enumerate([
         ('Mr. House', 'Der House gewinnt immer · Alles oder Nichts'), ('RNK', 'Für die Republik, Teil 2 · Heureka!'), ('Caesars Legion', 'Gebt Caesar, was des Caesars ist · Veni, Vidi, Vici'),
         ('Yes-Man (Wild Card)', 'Wild Card · Freiheit zu, Freiheit von'), ('Hardcore-Durchgang', 'Hardcore')], 1)]},
    {'id': 'tops', 'name': 'Tops-Stars: Künstler', 'kurz': '♪', 'farbe': '#e6b8ff', 'trophaee': 'Tops-Stars', 'quelle': 'trophies.de', 'beschreibung': 'Vier Künstler für Tommy Torini.',
     'eintraege': [{'id': f'tp_{i}', 'name': f'Künstler {i}', 'ort': o, 'hinweis': ''} for i, o in enumerate(['Direkt am Tor Richtung Gomorrah.', 'Atomic Wrangler (Freeside) – nach Vertragsauflösung.',
                                                                                                        'Novac, Dino-Dee-lite, Zimmer im Obergeschoss.', 'Mojave östlich des Eldorado-Trockensees, westlich von Boulder City.'], 1)]},
    {'id': 'mods', 'name': 'Waffenmod-Händler', 'kurz': '⚙', 'farbe': '#c9a46a', 'trophaee': 'Mods sind in Mode', 'quelle': 'trophies.de', 'beschreibung': 'Anzahl der angebotenen Mods je Händler.',
     'eintraege': [{'id': f'md_{i}', 'name': n, 'ort': f'{z} Mods', 'hinweis': ''} for i, (n, z) in enumerate(MODS, 1)]},
    {'id': 'zaehler', 'name': 'Zähler (ein Durchgang)', 'kurz': '#', 'typ': 'zaehler', 'farbe': '#95a5a6', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Stand im Pip-Boy unter Daten → Sonstiges.',
     'eintraege': [{'id': i, 'name': n, 'ziel': z, 'ort': t, 'hinweis': ''} for i, n, z, t in [
         ('z_orte', 'Entdeckte Orte', 125, 'Wanderer · Meister der Mojave'), ('z_handw', 'Hergestellte Gegenstände', 20, 'Goldenes Handwerk'), ('z_mods', 'Installierte Waffenmods', 20, 'Mods sind in Mode'),
         ('z_verk', 'Verkaufte Waren (Kronkorken)', 10000, 'Weg mit dem Ramsch'), ('z_energie', 'Schaden Energiewaffen', 10000, 'Blaster-Master'), ('z_spreng', 'Schaden Sprengstoff', 10000, 'Bomben-Liebhaber'),
         ('z_schuss', 'Schaden Schusswaffen', 10000, 'Blei-Säer'), ('z_nah', 'Schaden Nahkampf', 10000, 'New-Vegas-Samurai'), ('z_faust', 'Schaden waffenlos', 10000, 'Boxer der Alten Schule'),
         ('z_stim', 'Heilung Stimpaks', 10000, 'Stim-Ungsmacher'), ('z_essen', 'Heilung Nahrung', 10000, 'Das große Fressen'), ('z_rep', 'Reparaturen', 30, 'Metallener Daumen'),
         ('z_schloss', 'Geknackte Schlösser', 25, 'Dietrich von Vegas'), ('z_hack', 'Gehackte Terminals', 25, 'Mojave-Computer-Club'), ('z_dieb', 'Taschendiebstähle', 50, 'König der Beutelschneider'),
         ('z_sprache', 'Sprachherausforderungen', 50, 'Mitreißender Redner'), ('z_kara', 'Karawane-Siege', 30, 'Karawanenführer'), ('z_auto', 'Spielautomat-Runden', 10, 'Einarmiger Bandit'),
         ('z_roul', 'Roulette-Runden', 10, 'Nichts geht mehr'), ('z_bj', 'Blackjack-Runden', 10, 'Einundzwanzig'), ('z_sterne', 'Sternkronkorken', 50, 'Die Legende des Sterns')]]},
    {'id': 'dlc', 'name': 'DLC-Sammeln', 'kurz': 'D', 'typ': 'zaehler', 'farbe': '#4fa3ff', 'trophaee': None, 'quelle': 'trophies.de', 'beschreibung': 'Zähler aus den Erweiterungen.',
     'eintraege': [{'id': i, 'name': n, 'ziel': z, 'ort': t, 'hinweis': ''} for i, n, z, t in [
         ('d_chips', 'Sierra-Madre-Chips (Dead Money)', 500, 'Sierra-Madre-Souvenirliebhaber – vor dem Verlassen!'), ('d_ede', 'ED-E-Upgrades (Lonesome Road)', 5, 'ED-Experte'),
         ('d_kopf', 'Gezündete Sprengköpfe (Lonesome Road)', 30, 'Sprengkommando'), ('d_mods', 'Roter-Schein-Mods', 3, 'Der rote Schein der Rakete'),
         ('d_wsa1', 'WSA-Herausforderungen ★', 3, 'Der Herausforderung gewachsen'), ('d_wsa2', 'WSA-Herausforderungen ★★', 3, 'Kampf-Veteran'), ('d_wsa3', 'WSA-Herausforderungen ★★★', 3, 'Nur für Profis')]]},
]
json.dump({'spiel': 'falloutnv', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

ko = json.load(open(OUT / 'kodex' / 'index.json', encoding='utf-8'))['kategorien']
n = {k['id']: k['anzahl'] for k in ko}
orte = sum(len(k['orte']) for k in kat.values())
SPIEL = {
    'id': 'falloutnv', 'titel': 'Fallout: New Vegas', 'kurztitel': 'New Vegas', 'theme': 'falloutnv', 'genre': 'Rollenspiel (Open World, Endzeit)',
    'entwickler': 'Obsidian Entertainment · Publisher Bethesda Softworks', 'release': '2010', 'plattformen': ['PS3', 'Xbox 360', 'PC'],
    'beschreibung': 'Mojave-Ödland, 2281: Als angeschossener Kurier suchst du den Mann, der dir den Platin-Chip gestohlen hat – und entscheidest zwischen RNK, Caesars Legion, Mr. House und dir selbst über das Schicksal von New Vegas.',
    'kennzahlen_liste': [['Trophäen', 51, '1 Platin · 1 Gold · 13 Silber · 36 Bronze'], ['DLC-Trophäen', 25, '5 Erweiterungen'], ['Enden', 4, '+ Hardcore'],
                         ['Karte', orte, 'Orte & Fundorte'], ['Kodex', n['waffen'] + n['ruestung'], 'Waffen & Rüstungen']],
    'hinweis': 'Mehrere manuelle Speicherstände anlegen – das Spiel kann Spielstände löschen. Die Schadens- und Heil-Zähler zählen nur innerhalb eines Durchgangs.',
    'cover': {'steam_appid': 22380, 'igdb_suche': 'Fallout: New Vegas'}, 'igdb_suche': 'Fallout: New Vegas',
    'bildkarten': [{'id': KARTE, 'name': 'Mojave-Ödland', 'anleitung': 'Karte des Mojave-Ödlands mit Orten, Quests, Händlern, Fertigkeitsbüchern, Magazinen, Sternkronkorken und Unikaten.'}],
    'versionen': [{'id': 'ps3', 'name': 'PS3', 'info': '51 Trophäen inkl. Platin + 25 DLC', 'art': 'platin'}, {'id': 'x360', 'name': 'Xbox 360', 'info': 'Erfolge', 'art': 'erfolge'},
                  {'id': 'pc', 'name': 'PC', 'info': 'Erfolge (Steam)', 'art': 'erfolge'}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Platin-Leitfaden', 'kicker': 'Leitfaden', 'text': 'Deutscher Leitfaden mit Enden-Roadmap und allen 51 Hauptspiel- plus 25 DLC-Trophäen samt Voraussetzungen – Fortschritt aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Platin-Checkliste', 'kicker': 'Checkliste', 'text': 'Gefährten, Schneekugeln, 50 Sternkronkorken-Fundorte, Enden, Tops-Stars, Mod-Händler und alle Zähler inkl. DLC.', 'url': 'sammeln.html'},
        {'id': 'karte', 'titel': 'Interaktive Karte', 'kicker': 'Karte', 'text': f'Das Mojave-Ödland in 16.384 px mit {orte} Markern: Orte, Quests, Händler, Bücher, Magazine, Sternkronkorken und Unikate – abhakbar.', 'url': 'karte.html'},
        {'id': 'kodex', 'titel': 'Waffen & Rüstungen', 'kicker': 'Kodex', 'text': f'{n["waffen"]} Waffen und {n["ruestung"]} Rüstungen/Kleidungsstücke mit Bild und Werten aus dem deutschen Fallout-Wiki.', 'url': 'kodex.html'},
    ],
    'links': [['Trophäen-Leitfaden (trophies.de)', FORUM], ['Fallout-Wiki: Fallout: New Vegas', 'https://fallout.fandom.com/de/wiki/Fallout:_New_Vegas']],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), '· Karte', orte, {k: len(v['orte']) for k, v in kat.items()}, '· Checkliste', {k['id']: len(k['eintraege']) for k in KAT})
