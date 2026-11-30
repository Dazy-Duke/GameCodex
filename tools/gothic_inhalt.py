"""Erzeugt die Inhalte für Gothic 1 Remake (spiel.json, trophaeen.json, sammeln.json, karte_orte.json).
Quellen der Recherche (Stand Nov. 2026): GIGA (Trophäen-Roadmap, Lehrer, Chromanin, Bestiarium), GamePro (Karten),
PC Games (Fokussteine), space4games, PowerPyx (Trophäenliste/Reihenfolge), colony-guide.com (Spruchrollen), allthings.how.
Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / 'content' / 'gothic_remake'
OUT.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------------ spiel.json
spiel = {
    'id': 'gothic_remake', 'titel': 'Gothic 1 Remake', 'kurztitel': 'Gothic Remake', 'theme': 'gothic',
    'genre': 'Action-Rollenspiel', 'entwickler': 'Alkimia Interactive · THQ Nordic', 'release': 'Erschienen am 05.06.2026',
    'plattformen': ['PS5', 'Xbox Series X|S', 'PC'], 'dlc': [],
    'beschreibung': 'Die Neuauflage des Klassikers von 2001: Als namenloser Held wirst du in die Minenkolonie von Khorinis geworfen – gefangen unter einer magischen Barriere. Du schließt dich dem Alten Lager, dem Neuen Lager oder der Bruderschaft im Sumpf an, sammelst die Fokussteine und stellst dich dem Schläfer. Ohne Kompass und Minikarte: Karten musst du dir erst kaufen.',
    'kennzahlen_liste': [
        ['Trophäen', 41, '1 Platin · 2 Gold · 20 Silber · 18 Bronze'],
        ['Xbox-Erfolge', 41, '1000 Gamerscore'],
        ['Durchgänge', 'mind. 4', 'Altes Lager · Sumpflager · Permadeath · ohne Schlafen'],
        ['Verpassbar', 'viele', 'Fraktionen, Mud, Gomez, Lektionen'],
        ['Spielzeit', '50+ Std.', 'pro gründlichem Durchgang'],
        ['Online', 0],
    ],
    'hinweis': 'Plane mindestens vier Durchgänge: Die Lager schließen sich gegenseitig aus, „Der eifrigste Schüler“ verlangt alle Lektionen in EINEM Durchgang, dazu ein Permadeath-Durchgang und einer ohne Schlafen. Speichere vor Diegos Vorratsliste in Kapitel 1 und zu Beginn jedes Kapitels.',
    'cover': {'steam_appid': 1297900, 'igdb_suche': 'Gothic 1 Remake'},
    'igdb_suche': 'Gothic 1 Remake',
    'versionen': [
        {'id': 'ps5', 'name': 'PS5', 'info': 'Eigene Trophäenliste · 41 Trophäen inkl. Platin', 'art': 'platin'},
        {'id': 'xseries', 'name': 'Xbox Series X|S', 'info': 'Eigene Erfolgsliste · 41 Erfolge · 1000 G', 'art': 'erfolge', 'gamerscore': 1000},
    ],
    'bildkarten': [
        {'id': 'kolonie', 'name': 'Kolonie'},
        {'id': 'altes_lager', 'name': 'Altes Lager'},
        {'id': 'neues_lager', 'name': 'Neues Lager'},
        {'id': 'sumpflager', 'name': 'Sumpflager'},
        {'id': 'orkstadt', 'name': 'Orkstadt'},
        {'id': 'tempel', 'name': 'Tempel des Schläfers'},
        {'id': 'orkgebiet', 'name': 'Orkgebiet (Ausschnitt)'},
    ],
    'module': [
        {'id': 'trophaeen', 'titel': 'Trophäenleitfaden', 'kicker': 'Leitfaden', 'text': 'Roadmap für vier Durchgänge und alle 41 Trophäen mit Tipps – Fortschritt automatisch aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Sammelobjekte', 'kicker': 'Checkliste', 'text': 'Karten, Fokussteine, Bestiarium, Chromanin, Verwandlungen, Lektionen und Zähler für die Fleiß-Trophäen.', 'url': 'sammeln.html'},
        {'id': 'truhen', 'titel': 'Truhenschloss-Löser', 'kicker': 'Werkzeug', 'text': 'Schloss einstellen, Kopplungen setzen – kürzeste Zugfolge berechnen, Schritt für Schritt nachspielen und Truhen speichern.', 'url': 'truhen.html'},
        {'id': 'bildkarte', 'titel': 'Interaktive Karte', 'kicker': 'Karte', 'text': 'Die Spielkarte als zoombare Karte – Fundorte, Lager, Händler und Lehrer platzieren und abhaken.', 'url': 'karte.html'},
    ],
}

# ------------------------------------------------------------------ Trophäen
T = []
def t(psn_id, name, name_en, stufe, besch, tipp, kat, verp=False, durchgang=None, sammeln=None):
    e = {'id': f'g1r_{psn_id:02d}', 'psn_id': psn_id, 'name': name, 'name_en': name_en, 'stufe': stufe, 'gs': None,
         'beschreibung': besch, 'tipp': tipp, 'kategorie': kat, 'gruppe': 'haupt', 'verpassbar': verp}
    if durchgang: e['durchgang'] = durchgang
    if sammeln: e['sammeln'] = sammeln
    T.append(e)

t(0, 'Die Kolonie ist mein Zuhause', 'Colonyholic', 'platin', 'Erhalte alle anderen Trophäen.', 'Schaltet sich frei, sobald alle 40 anderen Trophäen erspielt sind.', 'Platin')
t(6, 'In den Hallen des Schläfers', 'The Sleeper is with you', 'gold', 'Betritt den Tempel des Schläfers.', 'Story – im Verlauf der Hauptquest automatisch.', 'Story')
t(39, 'Keine Zeit zu sterben', 'No time to die', 'gold', 'Schließe das Spiel im Permadeath-Modus ab.', 'Ein Tod bedeutet Neustart des Durchgangs – deshalb ganz zum Schluss mit Erfahrung machen. Einfachsten Schwierigkeitsgrad wählen und nur der Hauptstory folgen.\nDie Leitfäden sind uneins, ob man ihn mit „Schlaf wird überbewertet“ kombinieren sollte: Es spart einen Durchgang, ein Tod kostet dann aber beide Fortschritte.', 'Challenge', verp=True, durchgang='Durchgang 3')
t(1, 'Im Auftrag der Bruderschaft', 'Sect-ary', 'silber', 'Schließe Kapitel 2 ab.', 'Story – automatisch.', 'Story')
t(2, 'Fokussiert!', 'Focus Maniac', 'silber', 'Schließe Kapitel 3 ab.', 'Story – alle Fokussteine für Saturas sammeln (siehe Checkliste „Fokussteine“).', 'Story', sammeln='sammeln.html#fokus')
t(3, 'Der blinde Magier', 'My new friend the Necromancer', 'silber', 'Schließe Kapitel 4 ab.', 'Story – automatisch.', 'Story')
t(4, 'Auf meine Art', 'Orc Culture Ninja', 'silber', 'Schließe Kapitel 5 ab.', 'Story – automatisch.', 'Story')
t(5, 'Der Fall der Barriere', 'The Sleeper awakens…Not!', 'silber', 'Schließe Kapitel 6 ab.', 'Story – automatisch mit dem Ende.', 'Story')
t(7, 'Für Gomez!', "Gomez' Paperboy", 'silber', 'Tritt dem Alten Lager bei.', 'Quest „Aufnahme in das Alte Lager“. Pro Durchgang ist nur ein Lager möglich.\nTrick: Vor der Übergabe der Vorratsliste an Diego (Kapitel 1, „Prüfung des Vertrauens“) speichern – so lassen sich Altes und Neues Lager mit wenig Aufwand nacheinander holen.', 'Fraktion', verp=True, durchgang='Durchgang 1')
t(8, 'Ein Hauch von Freiheit', 'Lowlife', 'silber', 'Tritt dem Neuen Lager bei.', 'Quest „Aufnahme ins Neue Lager“. Am bequemsten vom Spielstand vor Diegos Vorratsliste (Kapitel 1) aus nachholen.', 'Fraktion', verp=True, durchgang='Durchgang 1 (Spielstand)')
t(9, 'Im Namen des Schläfers', 'Cult Loon', 'silber', 'Tritt dem Sumpflager bei.', 'Quest „Aufnahme in das Sumpflager“ (über Baal Namib, nachdem Lester das Lager gezeigt hat). Achtung: Im Sumpflager ist nur der 4. Magiekreis möglich – für „Der eifrigste Schüler“ ein anderes Lager wählen.', 'Fraktion', verp=True, durchgang='Durchgang 2')
t(10, 'Das ist der Weg', 'Way of the Guild', 'bronze', 'Steige in einer Gilde auf.', 'Einen höheren Rang in deiner Gilde erreichen (z. B. vom Schatten zum Gardisten) – kommt im Verlauf der Lagerquests.', 'Fraktion')
t(11, 'Ich weiß, wo es langgeht!', 'Map Sniffer', 'bronze', 'Finde alle 10 Karten.', 'Sechs eigenständige Karten (Kolonie, Altes Lager, Neues Lager, Sumpflager, Orkstadt, Tempel des Schläfers) plus vier Kartenmarkierungen aus der Story. Start bei Graham im Alten Lager.', 'Sammeln', sammeln='sammeln.html#karten')
t(12, 'Mit blitzenden Klingen', 'Adept of Arms', 'silber', 'Erreiche die Meisterstufe (III) in allen Nahkampfarten.', 'Faustkampf (Jan), Einhand (Scatty/Cord), Zweihand (Thorus/Lee/Cor Angar, ab Kapitel 3) und Ork-Waffen (Chokta, Kapitel 5). Viele Lernpunkte nötig – siehe Checkliste „Lektionen“.', 'Lektionen', sammeln='sammeln.html#lektionen')
t(13, 'Wer ist dieser Robin Hood?', 'String Wielder', 'silber', 'Erreiche die Meisterstufe in allen Fernkampfwaffen.', 'Bogen III bei Wolf oder Cavalorn, Armbrust bei Scorpio (Gardist ab Kapitel 3, ab Kapitel 4 bei Cavalorns Hütte).', 'Lektionen', sammeln='sammeln.html#lektionen')
t(14, 'Meister der mystischen Mächte', 'Abracadabra', 'silber', 'Erreiche den sechsten Magiekreis.', 'Feuer- oder Wassermagier werden, Kreise 1–4 bei Corristo bzw. 1–5 bei Saturas lernen. Den 6. Kreis lehrt Xardas (Kapitel 4/5) – vorher Kreis 5 lernen.', 'Lektionen', sammeln='sammeln.html#lektionen')
t(15, 'Das kann mich nicht aufhalten', 'No gate can stop you', 'bronze', 'Schleiche dich ins verschlossene Alte Lager.', 'Ab Kapitel 4 (Lager verschlossen) erneut in den Innenring gelangen: mit einer Fleischwanzen-Spruchrolle durch den unterirdischen Gang, durch den du mit Milten geflohen bist – das Haus mit dem Gang liegt östlich vom Südtor.', 'Erkundung')
t(16, 'Der Dämonenbeschwörer', 'In bed with Xardas', 'bronze', 'Besuche Xardas’ Zimmer.', 'Den obersten Raum von Xardas’ Turm erreichen, ohne offiziell einzutreten: als Blutfliege von einem höher gelegenen Punkt (verschneites Gebiet hinter dem Turm) hinüberfliegen oder ab Kapitel 5 als Harpyie nach oben fliegen.', 'Erkundung', verp=True)
t(17, 'Die Macht des Erzes', 'Armor-geddon', 'bronze', 'Besorge die Erzrüstung.', 'Liegt in einer Truhe in Gomez’ Gemächern im Innenring des Alten Lagers. Seit Patch 1.0.1 nicht mehr in Kapitel 1 lootbar – bis Kapitel 5 warten, Gomez umhauen und seinen Schlüssel nehmen.', 'Ausrüstung')
t(18, 'Ich will das alles', 'Pimp my armor', 'silber', 'Erhalte alle Modifikationen für eine Rüstung.', 'Für EINE Rüstung alle Modifikationen kaufen (Oberkörper, Hüfte, Beine – jeweils alle Varianten). Teuer: vorher speichern, kaufen, Trophäe holen und ggf. neu laden.', 'Ausrüstung')
t(19, 'Eisenfaust', 'The way of the fist', 'bronze', 'Besiege 10 Gegner mit deinen Fäusten.', 'Faustkampf bei Jan (Haus am See vor dem Neuen Lager, Quest „Harte Bandagen“) lernen, Fäuste ausrüsten und schwache Gegner wie Molerats verprügeln.', 'Kampf', sammeln='sammeln.html#zaehler')
t(20, 'Verwandlungskünstler', 'Transformer', 'bronze', 'Verwandle dich in alle Kreaturen.', 'Jede Verwandlung einmal benutzen (Spruchrollen bei Torrez, Cronos, Baal Cadar oder aus Truhen). Einige gibt es erst in späteren Kapiteln, die Schattenläufer-Formel aus der Chromanin-Belohnung. Siehe Checkliste „Verwandlungen“.', 'Sammeln', sammeln='sammeln.html#verwandlung')
t(21, 'Langfinger', 'Garrett', 'bronze', 'Bestehle 20 Personen.', 'Taschendiebstahl bei Fingers (Altes Lager, Quest „Ein Ring für Fingers“) lernen. Höhere Stufe und Geschick erhöhen die Erfolgschance. Vorher speichern.', 'Diebstahl', sammeln='sammeln.html#zaehler')
t(22, 'Schlossknacker', 'Master Garrett', 'bronze', 'Knacke 20 Schlösser.', 'Schlösserknacken bei Fingers (Altes Lager) oder Wedge (Neues Lager) lernen und 20 Truhen/Türen öffnen.', 'Diebstahl', sammeln='sammeln.html#zaehler')
t(23, 'Handgemacht', 'Crafting Newbie', 'bronze', 'Stelle deinen ersten Gegenstand her.', 'Ein beliebiges Rezept in der Pfanne oder am Kessel kochen.', 'Handwerk')
t(24, 'Feuer, Stahl und Wille', 'Anvil Enthusiast', 'bronze', 'Schmiede 5 Waffen.', 'Schmieden bei Huno (Altes Lager, Hütte im Osten nahe der Arena) lernen und fünf Waffen herstellen.', 'Handwerk', sammeln='sammeln.html#zaehler')
t(25, 'Braumeister', 'Alkimist', 'bronze', 'Braue 10 Tränke.', 'Alchemie bei Damarok (Altes Lager, Feuermagier) oder Riordan (Neues Lager, Wassermagier) lernen.', 'Handwerk', sammeln='sammeln.html#zaehler')
t(26, 'Schreiberling', 'Scribbler', 'bronze', 'Stelle deine erste Spruchrolle her.', 'Inskribieren bei Baal Cadar (Sumpflager) oder Torrez (ab Kapitel 3) lernen und an einem Schreibtisch eine Spruchrolle anfertigen.', 'Handwerk')
t(27, 'Meister der Sprachen', 'Foreign Language Master', 'silber', 'Lerne Orkisch bis Stufe 2.', 'Stufe 1 lehrt Xardas in Kapitel 4 („Bring mir Orkisch bei“), Stufe 2 kurz danach Ur-Shak in der Quest „Ein ausgestoßener Schamane“ – beides kostenlos.', 'Lektionen')
t(28, 'Ausgetrickst', 'The Fixer', 'silber', 'Schließe die Quest „Fluchtplan“ ab.', 'Neue Questreihe von Syra (Innenburg des Alten Lagers): „Kloppe für Bullit“ (Kapitel 1 oder 2), Gespräch mit Chani im Tempel des Sumpflagers, „Geheimnisse“ (Kapitel 3), „Fluchtplan“ (Kapitel 4).', 'Nebenquest', verp=True, sammeln='sammeln.html#syra')
t(29, 'Kenner von Fleisch und Blut', 'The Anatomaniac', 'silber', 'Schließe alle Quests „Bestien von Khorinis“ ab.', 'Fünf Bestiarium-Bücher finden und jeweils zu Cavalorn bringen (Hütte am Weg zwischen Altem und Neuem Lager). Reihenfolge egal. Fundorte und Aufgaben in der Checkliste „Bestiarium“.', 'Nebenquest', sammeln='sammeln.html#bestiarium')
t(30, 'Der Fremde', 'True Stranger', 'silber', 'Schließe die Chromanin-Quests ab.', 'Versteckte Questreihe ohne Auftraggeber: Alle sechs Chromanin-Bücher in der richtigen Reihenfolge lesen – das nächste Buch erscheint erst, wenn das vorige gelesen wurde. Start im Gewölbe unter dem Nebelturm.', 'Nebenquest', sammeln='sammeln.html#chromanin')
t(31, 'Wahnsinn', 'Mud Freak', 'silber', 'Höre alle 24 Dialoge von Mud.', 'Mud sitzt im Norden des Alten Lagers nahe Snaf. Erst bis 21 Dialoge sammeln, dann zweimal mit den passenden Antworten ansprechen (Zähler auf 23), danach angreifen, ohne ihn zu töten – er kommt zurück und geht für immer. Vorher speichern! Verpassbar, sobald Mud verschwunden ist.', 'Nebenquest', verp=True, sammeln='sammeln.html#zaehler')
t(32, 'Ein Mann, ein Wort', 'Mercy Over Madness', 'silber', 'Verschone Gomez.', 'In Kapitel 5 bei der Entscheidung Gomez am Leben lassen. Vorher speichern.', 'Story', verp=True)
t(33, 'Bücherwurm', 'Bookworm', 'bronze', 'Lies 10 Bücher.', 'Zählt beim Öffnen/Lesen, nicht beim Besitz. Bücher gibt es bei Torrez und Cronos oder liegen in der Welt.', 'Sammeln', sammeln='sammeln.html#zaehler')
t(34, 'Herr der Elemente', 'Elemental Showoff', 'bronze', 'Belege denselben Gegner mit „Gefroren“, „Bewegungsunfähig“ und „Brennend“.', 'Einen zähen Gegner nacheinander einfrieren, lähmen und anzünden (Spruchrollen/Runen).', 'Kampf')
t(35, 'Der tiefe Fall', 'Gravity Kills', 'bronze', 'Töte einen Gegner durch Fallschaden.', 'Ideal: Okyl in der Freien Mine südlich des Neuen Lagers, auf der Planke über dem Minental – von hinten angreifen oder mit der Windfaust-Spruchrolle herunterstoßen. Vorher speichern.', 'Kampf')
t(36, 'Bollwerk', 'Deflecto', 'bronze', 'Pariere fünfmal einen Gegner, ohne auszuweichen oder Schaden zu nehmen.', 'Gegen einen langsamen Nahkämpfer – beim Faustkampf-Training mit Jan gut machbar.', 'Kampf')
t(37, 'Der eifrigste Schüler', 'Overachiever', 'silber', 'Lerne alle Lektionen.', 'Alle Lektionen (laut GIGA 49) inklusive 6. Magiekreis in EINEM Durchgang – im Sumpflager nicht möglich (max. Kreis 4). Leichten Schwierigkeitsgrad wählen und zwischen den Kapiteln Gebiete leeren, damit genug Erfahrung, Lernpunkte und Erz zusammenkommen. Einige Jagd-Lektionen kommen aus Büchern (Bestiarium).', 'Lektionen', verp=True, durchgang='Durchgang 1', sammeln='sammeln.html#lektionen')
t(38, 'Adlerauge', 'Headshot Houdini', 'bronze', 'Töte 10 Gegner mit Kopfschüssen.', 'Mit Bogen oder Armbrust auf langsame Gegner zielen.', 'Kampf', sammeln='sammeln.html#zaehler')
t(40, 'Schlaf wird überbewertet', 'Insomnia Champion', 'silber', 'Beende das Spiel, ohne zu schlafen.', 'Niemals ein Bett benutzen. Zeit vergeht stattdessen z. B. beim Warten. Gut als letzter, story-fokussierter Durchgang.', 'Challenge', verp=True, durchgang='Durchgang 4')
T.sort(key=lambda x: x['psn_id'])

trophaeen = {
    'spiel': 'gothic_remake', 'psn_suche': 'Gothic', 'forum_url': 'https://www.trophies.de/forum/thema/202558-troph%C3%A4en-leitfaden-gothic-1-remake/', 'standard_version': 'ps5',
    'zusammenfassung': '41 Trophäen · 1 Platin · 2 Gold · 20 Silber · 18 Bronze · mind. 4 Durchgänge',
    'gruppen': [{'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'}],
    'roadmap': [
        {'titel': 'Durchgang 1 – Altes Lager (Skill-Run)', 'text': 'Leichter Schwierigkeitsgrad, Altes Lager, Feuer- oder Wassermagier. Alle Lektionen in diesem Durchgang lernen (Der eifrigste Schüler), alle Sammelobjekte, Mud, Syra, Bestiarium, Chromanin, Karten, Verwandlungen und Zähler-Trophäen. Vor Diegos Vorratsliste in Kapitel 1 speichern und das Neue Lager über diesen Spielstand nachholen.'},
        {'titel': 'Durchgang 2 – Sumpflager', 'text': 'Der Bruderschaft beitreten („Im Namen des Schläfers“). Ansonsten nur der Story folgen.'},
        {'titel': 'Durchgang 3 – Permadeath', 'text': '„Keine Zeit zu sterben“: einfachster Schwierigkeitsgrad, Hauptstory, viel Heilung. Optional mit Durchgang 4 kombinieren (spart Zeit, Risiko doppelt).'},
        {'titel': 'Durchgang 4 – Ohne Schlafen', 'text': '„Schlaf wird überbewertet“: niemals schlafen. Danach sollte Platin aufploppen.'},
    ],
    'hinweise': [
        'Speicherstände: 3 Auto- und 18 manuelle Plätze – zu Beginn jedes der 6 Kapitel einen eigenen Spielstand anlegen.',
        'Verpassbar: Lager-Beitritte (pro Durchgang eines), Wahnsinn (Mud), Ein Mann, ein Wort (Gomez), Ausgetrickst (Syra), Der eifrigste Schüler.',
        'Namen und Texte kommen nach der PSN-Verknüpfung direkt aus deiner PSN API. Tipps zusammengestellt aus GIGA, space4games, PC Games, GamePro und PowerPyx – ohne Gewähr.',
    ],
    'trophaeen': T,
}

# ------------------------------------------------------------------ Sammelobjekte
def E(id, name, ort='', hinweis='', kapitel=None, region=None, marker=True, karte=None, **kw):
    d = {'id': id, 'name': name, 'ort': ort, 'hinweis': hinweis, 'marker': marker}
    if kapitel: d['kapitel'] = kapitel
    if region: d['region'] = region
    if karte: d['karte'] = karte
    d.update(kw)
    return d

kategorien = [
    {'id': 'karten', 'name': 'Karten', 'kurz': 'K', 'farbe': '#e0b04a', 'trophaee': 'Ich weiß, wo es langgeht!', 'quelle': 'GamePro',
     'beschreibung': 'Es gibt keine Karte von Anfang an – du musst sie kaufen oder finden. Die Trophäe zählt 10 Karten: sechs eigenständige Karten und vier Markierungen, die im Story-Verlauf auf deine Karte kommen.',
     'eintraege': [
        E('karte_kolonie', 'Karte der Kolonie', 'Graham im Alten Lager (rechts vom Eingang) für 34 Erz – kann ihm auch gestohlen werden. Dexter auf dem Marktplatz verkauft sie teurer.', kapitel='1', region='Altes Lager'),
        E('karte_altes_lager', 'Karte des Alten Lagers', 'Graham im Alten Lager für 35 Erz.', kapitel='1', region='Altes Lager'),
        E('karte_neues_lager', 'Karte des Neuen Lagers', 'Cronos in der Wohnhöhle des Neuen Lagers für 37 Erz. Weg: vom Alten Lager am Fluss entlang nach Westen – oder Mordrag (Bank im Alten Lager) bringt dich hin.', kapitel='1', region='Neues Lager'),
        E('karte_sumpflager', 'Karte des Sumpflagers', 'Baal Cadar (Mitte des Lagers, im Osten) für 41 Erz. Vorher einen seiner Novizen mit einem Schlafzauber belegen. Baal Parvez auf dem Marktplatz des Alten Lagers führt dich hin.', kapitel='1', region='Sumpflager'),
        E('karte_orkstadt', 'Karte der Orkstadt', 'Erhältst du automatisch im Story-Verlauf.', marker=False),
        E('karte_tempel', 'Karte des Tempels des Schläfers', 'Liegt im Tempel des Schläfers, den du in der Story betrittst.', marker=False),
        E('karte_m_mine', 'Markierung: Weg zur Alten Mine', 'Von Graham, nachdem Diego dir die Quest „Prüfung des Vertrauens“ gegeben hat. Unter Druck gibt Graham sie kostenlos.', kapitel='1', marker=False),
        E('karte_m_fokus1', 'Markierung: Weg zum ersten Fokus', 'Automatisch von Y’Berion, wenn er dich nach dem Fokus schickt.', kapitel='2', marker=False),
        E('karte_m_fokus', 'Markierung: Alle Fokussteine', 'Wird ergänzt, sobald du die übrigen Fokussteine suchen sollst.', kapitel='3', marker=False),
        E('karte_m_nebelturm', 'Markierung: Treffpunkt der vier Freunde am Nebelturm', 'Automatisch, bevor du alle Fokussteine gesammelt hast.', kapitel='3', marker=False),
     ]},
    {'id': 'fokus', 'name': 'Fokussteine', 'kurz': 'F', 'farbe': '#6fb7ff', 'untertitel': 'Story · Kapitel 2 und 3', 'quelle': 'PC Games, wikily.gg',
     'beschreibung': 'Die fünf Fokussteine der Wassermagier. Den ersten holst du in Kapitel 2 für Y’Berion, die übrigen vier in Kapitel 3 für Saturas (Trophäe „Fokussiert!“ für Kapitel 3).',
     'eintraege': [
        E('fokus_klippe', 'Fokus auf der Klippe', 'Y’Berion schickt dich mit Nyras los, den Fokusstein von der Klippe zu holen. Nyras dreht durch und greift dich an.', kapitel='2'),
        E('fokus_kloster', 'Fokus in der Klosterruine', 'Vom Nebelturm durch den Wald bis zur kleinen Brücke – dort wartet Gorn. Gemeinsam das Snapper-Nest in den Höhlen unter dem Kloster ausräuchern. Im alten Lagerraum die Truhe leeren (Spruchrollen und Klosterschlüssel). Am Abflussloch unter den lila Blumen (linke Mauer) als Fleischwanze durchschlüpfen und das Tor von innen öffnen. Durch die Tür hinten rechts in die Höhle zum oberen Rang – der Stein liegt an der Klippe.', 'Gegner: Snapper, ein Schattenläufer, im Hof ein junger Troll.', kapitel='3'),
        E('fokus_troll', 'Fokus in der Trollschlucht', 'Zwischen Altem und Neuem Lager; Milten wartet am Rand der Schlucht. Drei Trollfelle rund um die Steinsäule sammeln (für Miltens Schrumpf-Spruchrolle), zusammen beide Hebel zu den Katakomben ziehen. Mit Telekinese die lila-blauen Kristalle aktivieren – ein Steg führt zum Stein.', 'Gegner: ausgewachsener Troll (wird geschrumpft), Harpyien.', kapitel='3'),
        E('fokus_steinkreis', 'Fokus unter dem Steinkreis (Krypta)', 'Steinkreis im Westen der Karte, Diego wartet dort. Die vier Säulen entzünden – vier Skelettkrieger erscheinen, danach öffnet sich die Krypta. Die drei Siegel an der Wand mit Bogen oder Magie treffen, damit die Blitzfalle den unverwundbaren Zombie dreimal trifft. Der Stein schwebt über dem Gitter in der Kammermitte.', kapitel='3'),
        E('fokus_festung', 'Fokus in der Bergfestung', 'Südwestlicher Kartenrand, Lester wartet an der Brücke. Den Steingolem mit einer stumpfen Waffe besiegen. Geheimtür im Kamin des großen Forschungszimmers: Bücher in der Reihenfolge Sumpfhai, Wolf, Molerat ziehen (steht auf dem Gemälde im Speisesaal). Oben warten Harpyien.', kapitel='3'),
     ]},
    {'id': 'bestiarium', 'name': 'Bestiarium', 'kurz': 'B', 'farbe': '#b8e07a', 'trophaee': 'Kenner von Fleisch und Blut', 'quelle': 'GIGA, GameStar',
     'beschreibung': 'Fünf Bestiarium-Bücher starten die Questreihe „Bestien von Khorinis“. Bring jedes Buch zu Cavalorn (Hütte am Weg zwischen Altem und Neuem Lager) – er lehrt dir dafür Jagdlektionen.',
     'eintraege': [
        E('best_1', 'Bestiarium I – Scavenger', 'Jans Hütte im Fischerdorf am See südlich des Neuen Lagers (Tisch). Jan ist tagsüber am Steg. Alternativ bei Fisk im Alten Lager für 9 Erz.', 'Cavalorns Fragen: entlang der oberen Wirbelsäule · sie verstärken ihre Schreie · um ihren Futterplatz besser zu verteidigen. Belohnung: Schädelpanzerung entnehmen.', region='Neues Lager'),
        E('best_2', 'Bestiarium II – Minecrawler', 'Wolfs Hütte im Neuen Lager (oben links vom Haupteingang) auf einer Holzkiste hinter dem Bett – oder in einer Truhe im Seitengang bei Aleph in der Alten Mine.', 'Aufgabe: Drüse der Minecrawler-Königin (Hauptquest „Das Nest der Minecrawler“, Kapitel 2 – erst Cor Kalom zeigen). Belohnung: Organe entnehmen.', region='Neues Lager'),
        E('best_3', 'Bestiarium III – Warane', 'Orkgebiet südlich des Alten Lagers: am Tor nahe dem Südtor vorbei, der linken Felswand bis zum kaputten Karren folgen, kleine Höhle – zweite Truhe. Ab Kapitel 4 verkauft Scorpio es bei Cavalorns Hütte.', 'Aufgabe: drei Knochenpanzer von Waranen (auch im versunkenen Turm im Süden). Belohnung: Hornschuppen entnehmen.', region='Orkgebiet'),
        E('best_4', 'Bestiarium IV – Sumpfhaie', 'Shrats Hütte am Südrand des Sumpflagers: an der Südgrenze am Templer vorbei, durch einen hohlen Baumstamm, Holzpfad zu Virans Aussichtspunkt, rechts halten und hochklettern – Tisch.', 'Aufgabe: Sumpfhaihaut und Sumpfhai-Platte (Stärke 50–60 oder Kugelblitz-Spruchrollen). Belohnung: Haihaut abziehen.', region='Sumpflager'),
        E('best_5', 'Bestiarium V – Frost-Schattenläufer', 'Xardas’ Turm (Kapitel 4, Hauptquest „Xardas“): ganz oben auf dem runden Tisch hinter Xardas.', 'Aufgabe: Fell eines Frost-Schattenläufers – Wand links vom Eingang der Alten Mine hochklettern, durch die Goblinhöhle in das verschneite Gebiet mit Tundrawölfen. Belohnung: Wirbelsäule entnehmen.', kapitel='4', region='Xardas’ Turm'),
     ]},
    {'id': 'chromanin', 'name': 'Chromanin', 'kurz': 'C', 'farbe': '#c48cff', 'trophaee': 'Der Fremde', 'quelle': 'GIGA, allthings.how',
     'beschreibung': 'Versteckte Questreihe: Jedes Buch erscheint erst, nachdem du das vorige gelesen hast – unbedingt der Reihe nach. Die Fundorte unterscheiden sich vom Original. Belohnungstruhe (nach Band 6, gegenüber im Nebelturm-Gewölbe): Feuersturm-Rune, Ring der Unbesiegbarkeit, Formel „Verwandlung in Schattenläufer“, Spruchrolle „Skelette beschwören“, Elixier der Magie, 5 leere Spruchrollen.',
     'eintraege': [
        E('chrom_1', 'Chromanin 1', 'Gewölbe unter dem Nebelturm (Küste nordöstlich des Alten Lagers): rechte Treppe hinab, Leiter in den Schacht, links halten in die Katakomben – der Skelettmagier trägt das Buch. Lesen startet die Quest.', 'Viele Skelette – stumpfe Waffe und Heilung mitnehmen.', region='Nebelturm'),
        E('chrom_2', 'Chromanin 2', 'Kleiner See vor dem Neuen Lager (bei Faustkämpfer Jan): Hütte auf der anderen Seeseite, auf dem Tisch.', '500 EP', region='Neues Lager'),
        E('chrom_3', 'Chromanin 3', 'Bergfestung (Kapitel 3, beim Fokus): Geheimtür im Kaminzimmer öffnen, Leiter zum Dachboden, in den nächsten Raum springen, Tür hinter dir – Lesepult im hinteren Raum (neben der Truhe mit der Königsgarde-Rüstung).', '700 EP · Schlüssel auf der Turmspitze oder Schloss knacken', kapitel='3', region='Bergfestung'),
        E('chrom_4', 'Chromanin 4', 'Folterkeller unter der Innenburg des Alten Lagers: Leiter gegenüber von Syras Küche, links durch die Tür, an der nächsten Kreuzung rechts, Treppe hinab – Tisch links von der Streckbank.', '850 EP · Als Nicht-Mitglied über den Geheimweg zum Weinkeller (Quest „Besondere Stücke“)', region='Altes Lager'),
        E('chrom_5', 'Chromanin 5', 'Altes Kastell (bei der Bergfestung): statt der linken Brücke geradeaus über die kaputte Brücke zur Ruine, südlich des Bereichs mit der großen Glocke hochklettern, Glocke herunterstoßen und ins Loch springen – Golemraum, kleiner Tisch vorne links.', '1000 EP · Steingolem: stumpfe Waffe · laut allthings.how in Kapitel 4', kapitel='4', region='Altes Kastell'),
        E('chrom_6', 'Chromanin 6', 'Zurück zum Skelettmagier-Raum unter dem Nebelturm: die Barrieren sind weg – rechter Nebenraum, Lesepult. Danach erscheinen drei Skelette.', 'Abschluss der Quest und Trophäe. Belohnungstruhe im anderen Nebenraum.', region='Nebelturm'),
     ]},
    {'id': 'verwandlung', 'name': 'Verwandlungen', 'kurz': 'V', 'farbe': '#ff9a6b', 'trophaee': 'Verwandlungskünstler', 'quelle': 'GIGA, colony-guide.com',
     'beschreibung': 'Jede Verwandlung muss einmal BENUTZT werden – Besitz der Spruchrolle reicht nicht. Die Quellen nennen 15–17 Formen; diese Liste folgt GIGA (17). Verkauft werden die Rollen vor allem von Torrez (Altes Lager), Cronos (Neues Lager) und Baal Cadar (Sumpflager), das Angebot wechselt je Kapitel.',
     'eintraege': [
        E('vw_fleischwanze', 'Fleischwanze', 'Baal Cadar, Cronos, Torrez; Funde in der Burg des Alten Lagers und im Nebelturm. Wird in der Hauptquest ohnehin gebraucht.', marker=False),
        E('vw_molerat', 'Molerat', 'Cronos, Torrez; Funde in der Goblinhöhle und der Klosterruine.', marker=False),
        E('vw_scavenger', 'Scavenger', 'Cronos, Torrez; Belohnung der Quest „Ein Brief von den Feuermagiern“.', marker=False),
        E('vw_wolf', 'Wolf', 'Cronos, Torrez; Fund in der Alten Mine.', marker=False),
        E('vw_blutfliege', 'Blutfliege', 'Cronos, Torrez. Auch nützlich für „Der Dämonenbeschwörer“.', marker=False),
        E('vw_waran', 'Waran', 'Cronos, Torrez (kapitelabhängig).', marker=False),
        E('vw_lurker', 'Lurker', 'Cronos, Torrez; Truhe auf dem Dach der Taverne am See im Neuen Lager.', marker=False),
        E('vw_crawler', 'Minecrawler', 'Cronos, Torrez; Fund im Tempel des Schläfers.', marker=False),
        E('vw_orkhund', 'Orkhund', 'Cronos (kapitelabhängig).', marker=False),
        E('vw_beisser', 'Beißer', 'Cronos; Fund in Xardas’ Turm.', marker=False),
        E('vw_snapper', 'Snapper', 'Torrez (kapitelabhängig).', marker=False),
        E('vw_feuerwaran', 'Feuerwaran', 'Cronos, Torrez (kapitelabhängig).', marker=False),
        E('vw_razor', 'Razor', 'Torrez (kapitelabhängig).', marker=False),
        E('vw_harpyie', 'Harpyie', 'Ab Kapitel 5 – laut Leitfäden ebenfalls über Händler/Truhen. Nützlich für „Der Dämonenbeschwörer“.', kapitel='5', marker=False),
        E('vw_sumpfhai', 'Sumpfhai', 'Späte Kapitel – Händler und Truhen prüfen.', marker=False),
        E('vw_bluthund', 'Bluthund', 'Späte Kapitel – Händler und Truhen prüfen.', marker=False),
        E('vw_schattenlaeufer', 'Schattenläufer', 'Formel aus der Belohnungstruhe der Chromanin-Quest (Katakomben unter dem Nebelturm).', marker=False),
     ]},
    {'id': 'syra', 'name': 'Syras Fluchtplan', 'kurz': 'S', 'farbe': '#ff6b8a', 'trophaee': 'Ausgetrickst', 'quelle': 'GIGA, GameStar',
     'beschreibung': 'Neue Questreihe im Remake: Syra in der Innenburg des Alten Lagers hat genug von Gomez. Alle vier Teile erledigen.',
     'eintraege': [
        E('syra_1', 'Kloppe für Bullit', 'Syra in der Burg besuchen und ihr einen Gefallen tun.', kapitel='1–2', region='Altes Lager', marker=False),
        E('syra_2', 'Gespräch mit Chani', 'Chani im Tempel des Sumpflagers ansprechen.', region='Sumpflager', marker=False),
        E('syra_3', 'Geheimnisse', 'Fortsetzung der Questreihe.', kapitel='3', marker=False),
        E('syra_4', 'Fluchtplan', 'Abschluss – schaltet die Trophäe frei.', kapitel='4', marker=False),
     ]},
]
# Lektionen (Der eifrigste Schüler)
L = []
def les(id, name, lehrer, hinweis=''):
    L.append(E('lek_' + id, name, lehrer, hinweis, marker=False))
les('faust2', 'Faustkampf II', 'Jan (Haus am See vor dem Neuen Lager) · 5 LP', 'Quest „Harte Bandagen“ – Heilsalbe bei Cronos kaufen.')
les('faust3', 'Faustkampf III', 'Jan · 10 LP', 'Jan im Faustkampf besiegen.')
les('einh2', 'Einhand II', 'Scatty (Arena, Altes Lager) oder Cord (Neues Lager) · 10 LP, 50 Erz')
les('einh3', 'Einhand III', 'Scatty oder Cord · 20 LP, 200 Erz')
les('zweih2', 'Zweihand II', 'Thorus, Lee oder Cor Angar (Lagermitglied, ab Kapitel 3) · 30 LP')
les('zweih3', 'Zweihand III', 'Thorus, Lee oder Cor Angar · 40 LP')
les('bogen2', 'Bogen II', 'Wolf (Neues Lager) oder Cavalorn · 10 LP, 50 Erz')
les('bogen3', 'Bogen III', 'Wolf oder Cavalorn · 20 LP, 150 Erz')
les('armbrust2', 'Armbrust II', 'Scorpio (Gardist ab Kapitel 3; ab Kapitel 4 bei Cavalorns Hütte) · 10 LP, 200 Erz')
les('orkw2', 'Ork-Waffen II', 'Chokta (Ork-Enklave, ab Kapitel 5, Quest „Kriegerehre“)', 'Ohne Rüstung einen Beißer mit einer Ork-Waffe töten.')
les('orkw3', 'Ork-Waffen III', 'Chokta', 'Ohne Rüstung einen Feuerwaran mit einer Ork-Waffe töten.')
les('schmied2', 'Schmieden II (Einhandwaffen)', 'Huno (Altes Lager, nahe der Arena) · 10 LP, 50 Erz')
les('schmied3', 'Schmieden III (Zweihandwaffen)', 'Stone (Schmiede in der Innenburg, Gardist) · 15 LP, 150 Erz')
les('alchemie', 'Alchemie', 'Damarok (Feuermagier) oder Riordan (Wassermagier) · 10 LP, 100 Erz')
les('inskr', 'Inskribieren', 'Baal Cadar (Sumpflager) oder Torrez (ab Kapitel 3) · 10 LP, 100 Erz')
les('tasche2', 'Taschendiebstahl II', 'Fingers (Altes Lager, Quest „Ein Ring für Fingers“) · 10 LP, 80 Erz')
les('tasche3', 'Taschendiebstahl III', 'Fingers · 20 LP, 160 Erz')
les('schloss2', 'Schlösserknacken II', 'Fingers oder Wedge (Neues Lager) · 10 LP, 100 Erz')
les('schloss3', 'Schlösserknacken III', 'Fingers oder Wedge · 20 LP, 200 Erz')
les('rune', 'Runenmagie (Magier-Novize)', 'Torrez (Marktplatz Altes Lager, Quest „Der Preis der Magie“) · 5 LP')
for i, lp in zip(range(1, 7), (10, 15, 20, 25, 30, 35)):
    les(f'kreis{i}', f'{i}. Magiekreis', ('Xardas (Kapitel 4/5) · ' if i == 6 else 'Corristo (Feuermagier, bis Kreis 4) oder Saturas (Wassermagier, bis Kreis 5) · ') + f'{lp} LP')
for k, (n, w) in enumerate([('Zähne ziehen', 'Aidan · 1 LP, 175 Erz'), ('Fell abziehen', 'Aidan · 1 LP, 250 Erz'), ('Krallen ziehen', 'Aidan · 1 LP, 150 Erz'), ('Haut abziehen', 'Aidan · 1 LP, 250 Erz'),
        ('Stachel ziehen', 'Buch „Die Blutfliegen“ lesen (Wolf oder Baal Cadar)'), ('Schädelpanzerung entnehmen', 'Bestiarium I → Cavalorn'), ('Organe entnehmen', 'Bestiarium II → Cavalorn'),
        ('Hornschuppen entnehmen', 'Bestiarium III → Cavalorn'), ('Haihaut abziehen', 'Bestiarium IV → Cavalorn'), ('Wirbelsäule entnehmen', 'Bestiarium V → Cavalorn'),
        ('Flossen entnehmen', 'Buch „Über die Feuerwarane“ (Höhle nördlich des Sumpflagers)'), ('Sekret entnehmen', 'Automatisch von Cor Angar („Das Nest der Minecrawler“)'),
        ('Ulu-Mulu entnehmen', 'Automatisch von Ur-Shak („Das Banner der Banner“, Kapitel 4)'), ('Platten entnehmen', 'Automatisch von Wolf in Kapitel 4 („Die Minecrawler-Rüstung“)')]):
    les(f'jagd{k}', 'Jagd: ' + n, w)
les('reiten', 'Scavenger-Reiten', 'Cohsel (Hütte am Weg zwischen den Lagern) – dreimal ansprechen, Quest „Grünschnabel“')
les('akro2', 'Akrobatik II', 'Buster (Neues Lager) · 10 LP, 60 Erz')
les('klettern2', 'Klettern II', 'Theron (Strand östlich des Tempels im Sumpflager, Quest „Hoch hinaus“) · 5 LP')
les('tauchen2', 'Tauchen II', 'Homer (Brücke Reisfelder/Wohnhöhle, Neues Lager) · 5 LP, 30 Erz')
les('orkisch1', 'Orkisch Stufe 1', 'Xardas (Kapitel 4) – kostenlos')
les('orkisch2', 'Orkisch Stufe 2', 'Ur-Shak („Ein ausgestoßener Schamane“) – kostenlos')
kategorien.append({'id': 'lektionen', 'name': 'Lektionen', 'kurz': 'L', 'farbe': '#9ad0c2', 'trophaee': 'Der eifrigste Schüler', 'quelle': 'GIGA (Lehrer-Übersicht)',
    'beschreibung': f'Alle Lektionen in EINEM Durchgang – laut GIGA 49; diese Checkliste umfasst die {len(L)} bekannten Fertigkeitsstufen (Attribute wie Stärke, Geschick und Mana zählen dort ggf. mit). Maßgeblich ist der Zähler im Spiel bzw. auf PSN. Im Sumpflager nicht möglich (max. Kreis 4).',
    'eintraege': L})
kategorien.append({'id': 'zaehler', 'name': 'Zähler', 'typ': 'zaehler', 'untertitel': 'Fleiß-Trophäen hochzählen',
    'beschreibung': 'Für Trophäen mit Zielwert – mit + und − mitzählen.',
    'eintraege': [
        {'id': 'z_mud', 'name': 'Wahnsinn – Dialoge mit Mud', 'ziel': 24, 'hinweis': 'Bis 21 sammeln, dann wie im Leitfaden beschrieben vorgehen.'},
        {'id': 'z_tasche', 'name': 'Langfinger – Personen bestohlen', 'ziel': 20},
        {'id': 'z_schloss', 'name': 'Schlossknacker – Schlösser geknackt', 'ziel': 20},
        {'id': 'z_buecher', 'name': 'Bücherwurm – Bücher gelesen', 'ziel': 10},
        {'id': 'z_faust', 'name': 'Eisenfaust – Gegner mit Fäusten besiegt', 'ziel': 10},
        {'id': 'z_kopf', 'name': 'Adlerauge – Kopfschuss-Kills', 'ziel': 10},
        {'id': 'z_traenke', 'name': 'Braumeister – Tränke gebraut', 'ziel': 10},
        {'id': 'z_waffen', 'name': 'Feuer, Stahl und Wille – Waffen geschmiedet', 'ziel': 5},
    ]})
sammeln = {'spiel': 'gothic_remake', 'kategorien': kategorien}

# ------------------------------------------------------------------ Orte für die Karte
def O(id, name, text='', region=''):
    return {'id': id, 'name': name, 'text': text, 'region': region}
orte = {'kategorien': [
    {'id': 'orte', 'name': 'Lager & Orte', 'kurz': '⌂', 'farbe': '#d9d2c3', 'orte': [
        O('o_altes_lager', 'Altes Lager', 'Gomez, Erzbarone, Schatten und Gardisten.'), O('o_neues_lager', 'Neues Lager', 'Lee, Söldner, Banditen und Wassermagier.'),
        O('o_sumpflager', 'Sumpflager', 'Bruderschaft des Schläfers, Y’Berion.'), O('o_austausch', 'Austauschplatz', 'Startpunkt des Spiels.'),
        O('o_alte_mine', 'Alte Mine'), O('o_freie_mine', 'Freie Mine', 'Südlich des Neuen Lagers – hier lässt sich „Der tiefe Fall“ an Okyl erledigen.'),
        O('o_nebelturm', 'Nebelturm', 'Küste nordöstlich des Alten Lagers – Chromanin 1 und 6.'), O('o_bergfestung', 'Bergfestung', 'Südwestlicher Kartenrand.'),
        O('o_kastell', 'Altes Kastell', 'Bei der Bergfestung – Chromanin 5.'), O('o_kloster', 'Klosterruine'), O('o_trollschlucht', 'Trollschlucht'),
        O('o_steinkreis', 'Steinkreis', 'Westen der Karte.'), O('o_orkfriedhof', 'Orkfriedhof'), O('o_xardas', 'Xardas’ Turm'),
        O('o_orkstadt', 'Orkstadt / Tempel des Schläfers'), O('o_fischerdorf', 'Fischerdorf am See (Jan)'), O('o_goblinhoehle', 'Goblinhöhle'),
    ]},
    {'id': 'haendler', 'name': 'Händler', 'kurz': '€', 'farbe': '#f2c14e', 'orte': [
        O('h_graham', 'Graham', 'Karten (Kolonie, Altes Lager) – rechts vom Eingang des Alten Lagers.', 'Altes Lager'),
        O('h_dexter', 'Dexter', 'Marktplatz – Karte der Kolonie (teurer).', 'Altes Lager'),
        O('h_fisk', 'Fisk', 'Bestiarium I für 9 Erz.', 'Altes Lager'),
        O('h_torrez', 'Torrez', 'Runen, Spruchrollen, Verwandlungen, Bücher.', 'Altes Lager'),
        O('h_cronos', 'Cronos', 'Karte des Neuen Lagers, Spruchrollen, Verwandlungen, Bücher, Mana-Lehrer.', 'Neues Lager'),
        O('h_baal_cadar', 'Baal Cadar', 'Karte des Sumpflagers, Spruchrollen, Inskribieren, Mana.', 'Sumpflager'),
    ]},
    {'id': 'lehrer', 'name': 'Lehrer', 'kurz': 'L', 'farbe': '#9ad0c2', 'orte': [
        O('l_diego', 'Diego', 'Stärke & Geschick.', 'Altes Lager'), O('l_scatty', 'Scatty', 'Einhand.', 'Altes Lager'), O('l_fingers', 'Fingers', 'Taschendiebstahl, Schlösserknacken.', 'Altes Lager'),
        O('l_huno', 'Huno', 'Schmieden II.', 'Altes Lager'), O('l_stone', 'Stone', 'Schmieden III.', 'Altes Lager'), O('l_thorus', 'Thorus', 'Stärke/Geschick, Zweihand.', 'Altes Lager'),
        O('l_damarok', 'Damarok', 'Alchemie.', 'Altes Lager'), O('l_corristo', 'Corristo', 'Magiekreise 1–4.', 'Altes Lager'), O('l_scorpio', 'Scorpio', 'Armbrust.', 'Altes Lager'),
        O('l_lares', 'Lares', 'Stärke & Geschick.', 'Neues Lager'), O('l_lee', 'Lee', 'Stärke/Geschick, Zweihand.', 'Neues Lager'), O('l_cord', 'Cord', 'Einhand.', 'Neues Lager'),
        O('l_wedge', 'Wedge', 'Schlösserknacken.', 'Neues Lager'), O('l_wolf', 'Wolf', 'Bogen.', 'Neues Lager'), O('l_riordan', 'Riordan', 'Alchemie.', 'Neues Lager'),
        O('l_saturas', 'Saturas', 'Magiekreise 1–5.', 'Neues Lager'), O('l_buster', 'Buster', 'Akrobatik.', 'Neues Lager'), O('l_homer', 'Homer', 'Tauchen.', 'Neues Lager'),
        O('l_horatio', 'Horatio', 'Einmalig +5 Stärke (Gerücht aus Jeremiahs Taverne).', 'Neues Lager'), O('l_jan', 'Jan', 'Faustkampf.', 'Fischerdorf'),
        O('l_cor_angar', 'Cor Angar', 'Stärke/Geschick, Zweihand.', 'Sumpflager'), O('l_theron', 'Theron', 'Klettern.', 'Sumpflager'),
        O('l_cavalorn', 'Cavalorn', 'Bogen, Bestiarium-Quests.', 'Zwischen den Lagern'), O('l_aidan', 'Aidan', 'Jagdwissen.', 'Zwischen den Lagern'),
        O('l_cohsel', 'Cohsel', 'Scavenger-Reiten.', 'Zwischen den Lagern'), O('l_chokta', 'Chokta', 'Ork-Waffen (Kapitel 5).', 'Ork-Enklave'),
    ]},
]}

POS = {  # x, y relativ zur Koloniekarte (0–1)
    'o_altes_lager': (.527, .49), 'o_neues_lager': (.234, .339), 'o_sumpflager': (.811, .625), 'o_nebelturm': (.709, .347),
    'o_alte_mine': (.363, .215), 'o_kloster': (.67, .194), 'o_trollschlucht': (.421, .13), 'o_steinkreis': (.355, .609),
    'o_bergfestung': (.676, .896),
    'fokus_kloster': (.67, .194), 'fokus_troll': (.421, .13), 'fokus_steinkreis': (.355, .609), 'fokus_festung': (.676, .896), 'fokus_klippe': (.844, .469),
    'chrom_1': (.703, .353), 'chrom_6': (.715, .353), 'chrom_3': (.684, .884), 'chrom_5': (.66, .875),
}
def _pos(e):
    if e['id'] in POS:
        e['pos'] = {'k': 'kolonie', 'x': POS[e['id']][0], 'y': POS[e['id']][1], 'ca': True}
for k in kategorien:
    for e in k['eintraege']:
        _pos(e)
for k in orte['kategorien']:
    for e in k['orte']:
        _pos(e)

for name, data in (('spiel.json', spiel), ('trophaeen.json', trophaeen), ('sammeln.json', sammeln), ('karte_orte.json', orte)):
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=1), 'utf-8')
from collections import Counter
print(len(T), Counter(x['stufe'] for x in T), {k['id']: len(k['eintraege']) for k in kategorien}, sum(len(k['orte']) for k in orte['kategorien']))
