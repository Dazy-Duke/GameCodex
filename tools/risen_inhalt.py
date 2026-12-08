"""Erzeugt die Inhalte für Risen (PS4/Xbox) – content/risen.

Eigener deutscher Platin-Leitfaden nach trophies.de (Thema 182017). Karte: Sammler-Karte aus dem Steam-Guide 3398857462
(„Risen Collector Map“) als Grundkarte; Marker aus der Karte von mikesrpgcenter.com (Orte 1–80, per Bildabgleich übertragen)
und der Fandom-Karte „Map of the island“ (Pflanzen, Steintafeln, Bücher, Schätze; CC BY-SA). Eigene Worte, ohne Gewähr.
Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib

HIER = pathlib.Path(__file__).resolve().parent
OUT = HIER.parent / 'content' / 'risen'
OUT.mkdir(parents=True, exist_ok=True)
FORUM = 'https://www.trophies.de/forum/thema/182017-troph%C3%A4en-leitfaden-risen/'
MIKES = 'https://mikesrpgcenter.com/risen/maps/island.html'
FANDOM = 'https://risen.fandom.com/wiki/Map:Map_of_the_island'
STEAM = 'https://steamcommunity.com/sharedfiles/filedetails/?id=3398857462'
AUTO = 'Automatisch im Spielverlauf.'
ORDEN = 'Nur als Mitglied des Ordens (Magier).'
BANDIT = 'Nur als Bandit – über den Spielstand vor dem Fraktionsbeitritt im zweiten Anlauf.'

# (Name, Stufe, Beschreibung, Voraussetzung, Tipp, Kategorie, verpassbar)
T = [
    ('Risen', 'platin', 'Erhalte alle anderen Trophäen.', 'Alle 50 Trophäen.', 'Kommt automatisch mit der letzten Trophäe.', 'Platin', False),
    # Quests
    ('Feldarbeiter', 'bronze', 'Sammle 10 Kornpflanzen.', 'Quest auf Tristans Hof (Novizenhof).', 'Für Benny auf dessen Feld das Korn ernten – Teil der Quests auf dem Hof gleich zu Beginn.', 'Quest', False),
    ('Menschenfreund', 'bronze', '„Rette Sara“ abgeschlossen.', 'Kapitel 1.', 'Sara (Karte Nr. 2) zu Neil im Sumpf oder zu Tristan auf den Hof bringen – beides zählt.', 'Quest', True),
    ('Samariter', 'bronze', '„Medizin für alle“ abgeschlossen.', 'Belschwur im Banditenlager.', 'Je einen Heiltrank an Arno, Finn, Cole und Josh verteilen.', 'Quest', True),
    ('Hehler', 'bronze', '„Ein Paket für den Don“ abgeschlossen.', 'Mindestens 4 der 7 Fraktionsquests in der Hafenstadt für die Banditen erledigt.', BANDIT, 'Fraktion', True),
    ('Frauenheld', 'bronze', '„Frauenschläger“ abgeschlossen.', 'Hafenstadt, Sonjas Bordell.', 'Erikson im Faustkampf besiegen.', 'Quest', True),
    ('Abserviert', 'bronze', '„Machtgerangel“ abgeschlossen.', 'Kapitel 1, vor dem Fraktionsbeitritt.', 'Brogar im Banditenlager stürzen – muss vor der Fraktionswahl passieren.', 'Quest', True),
    ('Meisterdetektiv', 'bronze', '„Finde den Mörder von Hemlar“ abgeschlossen.', ORDEN, 'Der Mörder ist Bronco. Belohnung von Meister Vitus: Dauertrank nach Wahl (Mana oder Stärke).', 'Fraktion', True),
    ('Der Barmherzige', 'bronze', '„Die kranke Bauersfrau“ abgeschlossen.', 'Hafenstadt.', 'Costa nach dem Schutzgeld-Problem 30 Gold geben (oder über Flavio lösen).', 'Quest', True),
    ('Der Weise', 'bronze', '„Prüfung von Meister Ignatius“ abgeschlossen.', ORDEN, 'Alle Bücher finden; der versteckte Bereich öffnet sich über Ring und Kristallkugeln.', 'Fraktion', True),
    ('Familienmensch', 'bronze', '„Die Söhne von Tilda“ abgeschlossen.', 'Hafenstadt.', 'Beppo, William und Marvin zu ihrer Mutter zurückschicken.', 'Quest', True),
    ('Tod einer Legende', 'bronze', 'Gyrger getötet.', 'Kapitel 2, östliche Halbinsel (Burgruine, Karte Nr. 54).', AUTO, 'Story', False),
    ('Archäologe', 'bronze', '„Das Geheimnis des Osttempels“ abgeschlossen.', 'Story.', 'Kommt mit dem Echsenpriester im Osttempel.', 'Story', False),
    ('Kleiner Held', 'bronze', '„Wo ist Patty?“ abgeschlossen.', 'Kapitel 2.', 'Patty ist Romanovs Gefangene in der Burgruine – befreien.', 'Quest', True),
    ('Freiheitskämpfer', 'bronze', '„Estebans Rückkehr“ abgeschlossen.', BANDIT, '', 'Fraktion', True),
    ('Der Verteidiger', 'bronze', '„Sicherung der Vulkanfestung“ abgeschlossen.', 'Story.', AUTO, 'Story', False),
    ('Die Büchse der Pandora', 'bronze', 'Titanenfalle aktiviert.', 'Story.', 'Die vier Schädel auf die Altäre legen – automatisch.', 'Story', False),
    ('Ordnungshüter', 'silber', '„Ruhe und Ordnung“ abgeschlossen.', 'Mindestens 4 der 7 Fraktionsquests in der Hafenstadt für den Orden.', 'Danach bei Kommandant Carlos melden.', 'Fraktion', True),
    ('Showdown', 'silber', '„Der Inquisitor ist tot!“ abgeschlossen.', 'Story.', AUTO, 'Story', False),
    ('Titanenlord', 'gold', 'Den Feuertitan besiegt.', 'Spielende.', 'Titanenrüstung, Titanenhammer und Titanenschild anlegen; sieben Treffer reichen. Vorher alles Verpassbare und das Gold-Exploit erledigen!', 'Story', False),
    # Sammeln
    ('Meister der Runen', 'bronze', 'Die vier Siegel gelernt.', ORDEN + ' Ab Kapitel 4; 200 Weisheit und 20 Lernpunkte.', 'Weisheit über Buchständer (+3) und Steintafeln (+4) ansparen – Fundorte auf der Karte.', 'Fertigkeiten', True),
    ('Geisterjäger', 'bronze', 'Sechs Vasallenringe gesammelt.', 'Quest „Die verfluchten Burgherren“ (Leon, Nr. 38).', 'Fünf Ringe tragen die untoten Burgherren. Achtung: Stürzt ein Burgherr nach dem Tod über eine Klippe, ist der Ring weg.', 'Sammeln', True),
    ('Der Reisende', 'bronze', 'Alle 14 Teleportsteine gefunden.', 'Die letzten zwei gibt es erst in Kapitel 4.', '', 'Sammeln', False),
    ('Der vierte Drilling', 'bronze', '10 Schätze gefunden.', 'Pattys Generalschlüssel (Kapitel 2) für vergrabene Truhen.', 'Schatzhöhle an der Nordwest-Ruine. Vorsicht bei Romanov: die falschen Truhen = Tod. Fundorte: Karte → „Schätze“.', 'Sammeln', True),
    ('Heimwerkerkönig', 'bronze', '20 Werkzeugbeutel gleichzeitig im Inventar.', 'Es gibt nur 23.', 'Walter NICHT die 15 Beutel für seine Quest geben, bevor die Trophäe da ist.', 'Sammeln', True),
    ('Kartenleser', 'bronze', 'Die erste Karte gefunden.', 'Kapitel 1.', 'Verlassenes Haus (Nr. 7): Schlüssel im Schrank, die Truhe enthält die kleine Inselkarte.', 'Sammeln', False),
    ('Abenteurer', 'bronze', 'Die erste Ruine erkundet.', 'Kapitel 1.', 'Falltür und Hebel in der ersten Tempelruine.', 'Sammeln', False),
    ('Schütze', 'bronze', 'Den ersten Bogen ausgerüstet.', 'Keine.', '', 'Fertigkeiten', False),
    # Fertigkeiten
    ('Arbeitstier', 'bronze', 'Alle Berufe gelernt.', 'Alchemie, Schmieden, Erz schürfen, Tiere ausweiden.', 'Danach speichern – teuer, aber Lehrer gibt es auf beiden Seiten.', 'Fertigkeiten', False),
    ('Magier', 'bronze', 'Magisches Geschoss, Feuerball und Frost auf Stufe 10.', ORDEN, 'Feuer- und Frostkristall NICHT an Eldric abgeben.', 'Fertigkeiten', True),
    ('Gladiator', 'bronze', 'Schwert, Axt und Stab auf Stufe 10.', 'Stab nur bei Mendoza.', 'Mendoza lehrt den Stab nur, solange du beim Orden bist und das Titanengefängnis noch nicht betreten hast.', 'Fertigkeiten', True),
    ('Meisterschütze', 'bronze', 'Bogen und Armbrust auf Stufe 10.', 'Bogen bei Sam, Armbrust bei Edgar.', BANDIT, 'Fertigkeiten', True),
    ('Meister der Klassen', 'bronze', 'Stärke, Geschick und Weisheit auf 200.', 'Je rund 90 Lernpunkte und ~6.000 Gold.', 'Rund 20 Dauertränke (Alchemie Stufe 3) und die Dauerpflanzen helfen enorm.', 'Fertigkeiten', True),
    ('Experte', 'gold', 'Ein Attribut auf 200.', 'Lernpunkte und Gold.', 'Steintafeln und Zutaten nicht an Händler verkaufen, die später sterben – das Gold ist dann weg.', 'Fertigkeiten', False),
    # Kampf / Zähler
    ('Anfänger', 'bronze', '10 Monster getötet.', 'Keine.', '', 'Zähler', False),
    ('Wildtöter', 'bronze', '500 Monster getötet.', 'Keine.', '', 'Zähler', False),
    ('Großwildjäger', 'silber', '2.000 Monster getötet.', 'Über 1,5 Durchgänge.', 'Die Inferno-Spruchrolle bei Cormac hilft beim Farmen.', 'Zähler', False),
    ('Das tapfere Schneiderlein', 'bronze', '7 Grabmotten getötet.', 'Hildas Hof (Nr. 21/22).', '', 'Zähler', False),
    ('Aggressive Wildschweine', 'bronze', '20 Wildschweine getötet.', 'Keine.', '', 'Zähler', False),
    ('Hühnerschreck', 'bronze', '20 Hühner getötet.', 'Keine.', 'Nicht vor Zeugen – sonst gibt es Ärger.', 'Zähler', False),
    ('Ogerfreund', 'bronze', 'Den Oger Dork befreit.', 'Nordosttempel (Echsengefängnis).', 'Die Wächter-Echse trägt den Schlüssel; Dork sitzt in der oberen Zelle.', 'Quest', True),
    ('Freischwimmer', 'bronze', '10 Gezeitenwürmer getötet.', 'Südstrand.', '', 'Zähler', False),
    ('Idiot', 'bronze', 'Dreimal durch Sturz gestorben.', 'Keine.', 'Von einer Klippe springen, nachladen, wiederholen.', 'Verschiedenes', False),
    ('Witzbold', 'bronze', '25 Witze erzählt.', 'Witz-Rune (Höhle Nr. 35) oder Spruchrollen.', '', 'Zähler', False),
    ('Panzerknacker', 'bronze', '100 Schlösser geknackt.', 'Schlösser öffnen Stufe 3.', 'Patty lehrt Schlösser öffnen bis 3 (Kapitel 2).', 'Zähler', False),
    ('Waffenschmied', 'bronze', '100 Waffen geschmiedet.', 'Schmieden.', 'Rohlinge schmieden, Stand vorher speichern und nachladen.', 'Zähler', False),
    ('Meisterdieb', 'bronze', '50 Mal Taschendiebstahl.', 'Taschendiebstahl.', 'Gilt als verbuggt: Nur Stufe 1 lernen und keine Dialoge überspringen – dann zählt es zuverlässiger.', 'Zähler', True),
    ('Der Fleißige', 'silber', '250 Quests abgeschlossen.', 'Rund 1,5 Durchgänge.', 'Kommt fast automatisch, wenn du beide Fraktionswege spielst.', 'Zähler', False),
    ('Wohlhabend', 'bronze', '1.000 Gold besessen.', 'Keine.', '', 'Gold', False),
    ('Goldene Nase', 'silber', '100.000 Gold besessen.', 'Vor dem Feuertitan.', 'Kraut-Exploit bei Rhobart: 10 Kraut für 70 Gold verkaufen, ihn bewusstlos schlagen, Gold zurücknehmen, wiederholen. Rhobart darf nicht sterben!', 'Gold', True),
    ('Dagobert', 'gold', '300.000 Gold besessen.', 'Vor dem Feuertitan.', 'Wie „Goldene Nase“ – dafür etwa 80–90 Krautpflanzen sammeln.', 'Gold', True),
]
TR = []
for n, (a, b, c, d, e, f, v) in enumerate(T):
    TR.append({'id': f'ri_{n:02d}', 'psn_id': None, 'name': a, 'stufe': b, 'gs': None, 'beschreibung': c, 'voraussetzung': d, 'tipp': e, 'kategorie': f, 'gruppe': 'haupt', 'verpassbar': v})
hz = {s: sum(1 for t in TR if t['stufe'] == s) for s in ('platin', 'gold', 'silber', 'bronze')}
assert hz == {'platin': 1, 'gold': 3, 'silber': 5, 'bronze': 42}, hz

ROADMAP = [
    {'titel': '1. Kapitel 1 neutral', 'text': 'Banditenlager-Quests (Sara, Medizin für alle, Machtgerangel …) und alles Neutrale erledigen, OHNE einer Fraktion beizutreten. Lernpunkte (~90) und Gold (~6.000) ansparen.'},
    {'titel': '2. Hafenstadt – Speicherpunkt', 'text': 'Hier einen eigenen Spielstand anlegen! Dann die 7 Fraktionsquests der Hafenstadt für den Orden lösen.'},
    {'titel': '3. Durchgang als Ordensmagier', 'text': 'Magier, Meister der Runen, Meisterdetektiv, Der Weise, Stab bei Mendoza – bis zum Feuertitan. Vorher Gold-Exploit (Dagobert) und alle Zähler.'},
    {'titel': '4. Zweiter Anlauf als Bandit', 'text': 'Spielstand aus Schritt 2 laden, die Hafenstadt-Quests für die Banditen lösen (Ein Paket für den Don), beitreten, Bogen/Armbrust lernen, Estebans Rückkehr – bis Kapitel 3 reicht.'},
]
HINWEISE = ['51 Trophäen (1 Platin, 3 Gold, 5 Silber, 42 Bronze), komplett offline. Schwierigkeitsgrad spielt keine Rolle.',
            'Etwa 1,5 Durchgänge: Orden komplett, Banditen über einen alten Spielstand bis Kapitel 3.',
            'Laut Leitfaden sind 28 Trophäen verpassbar – vor jeder Fraktionsentscheidung speichern.',
            '„Meisterdieb“ gilt als verbuggt – siehe Tipp bei der Trophäe.',
            'Karte: Sammler-Karte (Steam-Guide) mit den Orten 1–80 von mikesrpgcenter.com und den Fandom-Markern – Positionen ungefähr.']
json.dump({'spiel': 'risen', 'psn_suche': 'Risen', 'forum_url': FORUM, 'standard_version': 'ps4',
           'zusammenfassung': '51 Trophäen · 1 Platin · 3 Gold · 5 Silber · 42 Bronze · offline',
           'gruppen': [{'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'}],
           'roadmap': ROADMAP, 'hinweise': HINWEISE, 'trophaeen': TR}, open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- Karte ----------
ORTE = {
    1: ('Startpunkt', 'Strand nach dem Schiffbruch.'), 2: ('Sara', 'Quest „Rette Sara“.'), 3: ('Ertrunkener', 'Jagdmesser.'),
    4: ('Ausrüstung am Strand', 'Rostiges Schwert, kleiner Schild.'), 5: ('Verlassenes Haus', 'Schlüssel unter dem Bett; Truhe: Bratpfanne.'),
    6: ('Südwestlicher Tempel', ''), 7: ('Verlassenes Haus (Jan)', 'Schlüssel im Schrank; Truhe: Schwert und kleine Inselkarte – Trophäe „Kartenleser“.'),
    8: ('Westtempel', 'Schalter an der Decke per Telekinese oder Fernwaffe treffen. Schlosstruhe (RRLL): Lebenstrank.'),
    9: ('Rudolf', 'Quest „Verlorene Sache“.'), 10: ('Friedhof', 'Vergrabene Schatztruhe (Pattys Generalschlüssel): alte Schatulle.'),
    11: ('Banditenlager', 'Don, Brogar, Belschwur – Kapitel 1.'), 12: ('Novizenhof (Tristans Hof)', 'Tristan (Händler), Thomas, Henson, Tellur (Geleit in die Hafenstadt); Kornfeld für „Feldarbeiter“.'),
    13: ('Strandhaus', 'Bett zum Schlafen; Truhe: Perlenkette.'), 14: ('Höhle der hungrigen Wölfe', 'Eingang.'), 15: ('Kleiner Diamant', ''),
    16: ('Hafenstadt', 'Fraktionsquests für Orden oder Banditen.'), 17: ('Haupttor (Magnus)', 'Lässt dich erst ab Kapitel 2 hinein – oder mit dem Dokument von Kommandant Carlos.'),
    18: ('Hintertor (Leto)', '100 Gold Eintritt, dafür Stadtkarte (für Ordensmitglieder gratis).'), 19: ('Geheimer Stadtzugang', 'Kanalschlüssel nötig.'),
    20: ('Stan', ''), 21: ('Hildas Hof', 'Severin, Ruben (Händler), Sirius, Derry („Flatternde Grabmotten“); vergrabene Truhe hinter der Scheune.'),
    22: ('Grabmotten', 'Für „Das tapfere Schneiderlein“.'), 23: ('Diebische Gnome', 'Schlosstruhe (LRLR): kleiner Saphir.'),
    24: ('Bryn', '„Ein Bier für Bryn“, „Bryns gefährliche Monster“.'), 25: ('Gerissene Gnome', 'Truhe: Ring der Energie; Schlosstruhe (RRLL) am Klippenfuß: Rezept Novizeneintopf.'),
    26: ('Santiago', 'Bringt dich in die Vulkanfestung (Dokument von Carlos oder als Bandit).'), 27: ('Vulkanfestung', ''),
    28: ('Nordtempel', 'Truhe: kleiner Rubin; Nathan: Feuerkristall.'), 29: ('Kraybans Leiche', '„Die Prüfung von Meister Abrax“: Kraybans Ring.'),
    30: ('Ring des Duellanten', ''), 31: ('Plateau (Levitation)', 'Aus der Gnomenhöhle im Süden hinüberschweben: Rune Mittlere Heilung, feines Schwert, kleiner Smaragd.'),
    32: ('Patty', 'Nur Kapitel 2 – lehrt Akrobatik und Schlösser öffnen bis Stufe 3.'), 33: ('Ghulhöhle', 'Truhe: Rune Kleine Heilung, Ogerwurzel.'),
    34: ('Truhe', 'Amulett des Lebens.'), 35: ('Höhle', 'Witz-Rune, Rezept starker Heiltrank, kleiner Bernstein.'), 36: ('Truhe', 'Rezept herzhafter Fleischeintopf.'),
    37: ('Truhe', 'Kleiner Bernstein, Ring des Duellanten.'), 38: ('Leon', 'Quest „Die verfluchten Burgherren“ (Vasallenringe); Truhe: Rezept Fleischeintopf.'),
    39: ('Vergrabene Truhe', 'Pattys Generalschlüssel: Brief von Kapitän Stahlbart, Trank der Geschicklichkeit.'),
    40: ('Turmruine', 'Untoter Burgherr: Vasallenring; Trank der Magie; Schlosstruhe (RRLLRL): kleiner Bernstein.'),
    41: ('Höhle', 'Schatztruhe (LLLLRRRR): zerbrochenes Bastardschwert, Smaragd.'), 42: ('Vergrabene Truhe', 'Brief von Kapitän Stahlbart.'),
    43: ('Verlassenes Haus', 'Truhe: kleiner Rubin.'), 44: ('Turmruine', 'Untoter Burgherr: Vasallenring; Truhe: Eisschutzamulett; Schlosstruhe (LLRR): Lederhelm.'),
    45: ('Schlosstruhe & Ghulhöhle', 'Truhe (LLRR): Jagdamulett; Ghulhöhle: Ring des Schwertkämpfers, Schlosstruhe (RLLRLLRR): Eisschutzamulett.'),
    46: ('Osttempel', 'Eingang.'), 47: ('Osttempel', 'Ausgang.'), 48: ('Schlosstruhe', '(RLLRLR): Lebenstrank.'),
    49: ('Schlosstruhe', '(RRRRLLLL): kleiner Antimagie-Kristall, Kiefermeißel.'), 50: ('Lord Patroscon', 'Rune Skelett beschwören, altes Dokument, Runenschild.'),
    51: ('Schatztruhe', '(RLRRRLLL): Ring des Schwertkämpfers.'), 52: ('Hendrik', 'Lehrt Geschick und Bogen.'), 53: ('Jasmin', 'Händlerin für Bögen und Jagdzubehör; Schlosstruhe (RRLL): Hornsäge.'),
    54: ('Burgruine', 'Gyrger (Goldene Kristallscheibe, „Tod einer Legende“), Gnomenhäuptling (Rune Schlösser öffnen), untoter Burgherr (Vasallenring, Verräterklinge), viele Truhen u. a. Feenhut; Romanov.'),
    55: ('Eldrics Hütte', 'Ärmel, Rezept Trank der Magie; Eldrics Truhe (Schlüssel nötig): Magiekristall.'), 56: ('Steintafel', ''), 57: ('Druidenstab', ''),
    58: ('Nordosttempel', 'Echsengefängnis mit Dork („Ogerfreund“).'), 59: ('Schlosstruhe', '(LLLRRR): Bernstein.'),
    60: ('Vergrabene Truhe (Levitation)', 'Von der Klippe aus hinüberschweben: Brief von Kapitän Stahlbart.'), 61: ('Vergrabene Truhe', 'Brief von Kapitän Stahlbart.'),
    62: ('Trank der Geschicklichkeit', 'Dauertrank.'), 63: ('Truhe', 'Ring der Geschicklichkeit.'), 64: ('Vergrabene Truhe', 'Brief von Kapitän Stahlbart.'),
    65: ('Ruinen', 'Untoter Burgherr: Vasallenring; Rezept Stärketrank.'), 66: ('Gefängniszelle', 'Pattys Zellenschlüssel nötig.'), 67: ('Schlosstruhe', '(LLRR): Telekinese-Rune.'),
    68: ('Ruinen', 'Untoter Burgherr: Vasallenring; Schlosstruhe (RLLRLRLR): Amulett der Holzhaut, Rune Magieschutz.'),
    69: ('Stahlbarts Höhle', 'Dillingers Schatztruhe: Goldene Kristallscheibe, Stahlbarts Seekarte.'), 70: ('Boot', 'Lebenstrank.'),
    71: ('Schlosstruhe', '(LLRLRR): Schwertspitze, Ring der Energie.'), 72: ('Schlosstruhe', '(LLRR): kleiner Diamant.'), 73: ('Ebenentempel', ''),
    74: ('Wasserfall', 'Zum Priestergrab hinter dem Wasserfall.'), 75: ('Plateau über dem Wasserfall', 'Mit Levitation erreichbar.'),
    76: ('Truhe', 'Levitations-Rune, Ring des Axtkämpfers.'), 77: ('Vulkanhöhlen (West)', 'Ein- und Ausgang.'), 78: ('Vulkanhöhlen (Ost)', 'Ein- und Ausgang.'),
    79: ('Schatztruhe', '(LLRRLR): Amulett der Macht, zerbrochener Zweihänder.'), 80: ('Schnelligkeits-Rune', 'Mit Levitation von der Turmruine (Nr. 40) aus.'),
}
assert len(ORTE) == 80
MP = json.load(open(HIER / 'risen_mikes_pos.json'))
A = MP['affin']
W, H = 3920, 3111


def mpos(n):
    x, y = MP['pos'][str(n)]
    X = A[0][0] * x + A[0][1] * y + A[0][2]
    Y = A[1][0] * x + A[1][1] * y + A[1][2]
    return {'k': 'insel', 'x': round(min(max(X / W, 0), 1), 5), 'y': round(min(max(Y / H, 0), 1), 5), 'ca': True, 'genau': True}


FD = json.load(open(HIER / 'risen_fandom_karte.json'))
FKAT = {'1': ('heldenkrone', 'Heldenkrone', 'H', '#f5e400', 'Zutat für Dauertränke.'), '2': ('ogerwurzel', 'Ogerwurzel', 'O', '#3fae45', '+1 Stärke beim Verzehr.'),
        '3': ('feenhut', 'Feenhut', 'F', '#4f7df0', '+1 Geschick beim Verzehr.'), '4': ('steintafeln', 'Steintafeln', 'T', '#f0306e', '+4 Weisheit (Meister der Runen).'),
        '5': ('buecher', 'Buchständer & Bücher', 'B', '#d93fd7', '+3 Weisheit bzw. Erfahrung.'), '6': ('schaetze', 'Schätze', '✦', '#f2ede2', 'Für „Der vierte Drilling“ (10 nötig).')}
UEB = {"Inside cave. Entrance in swamp to the west.": 'In einer Höhle, Eingang im Sumpf weiter westlich.',
       "Inside ruin's chest/corpse. Enter from the east ruins.": 'In Truhe/Leiche der Ruine – Zugang von den Ostruinen.',
       'Inside chest close to ruined house.': 'In einer Truhe nahe dem zerstörten Haus.', 'Use levitation spell to reach from Pixie Hat 11': 'Mit Levitation von Feenhut 11 aus erreichbar.',
       'At the end of the bridge.': 'Am Ende der Brücke.', 'Inside chest/corpse.': 'In einer Truhe oder bei einer Leiche.', 'Top of the waterfall.': 'Oben am Wasserfall.',
       'temple ruin with inquisitors': 'Tempelruine mit Inquisitoren', 'Tristans house': 'Tristans Haus', 'Carlos room': 'Zimmer von Kommandant Carlos',
       'Don´s house - hidden room': 'Haus des Don – Geheimraum', 'in crypt': 'In der Gruft', '23 bookcases in monastery': '23 Bücherregale im Kloster',
       'from Trinstan´s farm down the cave ': 'Von Tristans Hof hinab in die Höhle', 'in the swamp': 'Im Sumpf', 'at ashbeast': 'Beim Aschebiest',
       'levitate down from tower': 'Vom Turm hinabschweben (Levitation)', 'patty treasure': 'Pattys Schatz', 'treasure in the cave': 'Schatz in der Höhle',
       'chest in shrine': 'Truhe im Schrein', 'na molu': 'Am Steg', 'merchant Conrad': 'Händler Konrad', 'Don´s House': 'Haus des Don', 'Patty chest': 'Pattys Truhe'}
fk = {k: [] for k in FKAT}
for m in FD['markers']:
    c = m['categoryId']; t = m['popup']['title'].strip(); d = m['popup']['description'].strip(); nr = len(fk[c]) + 1
    if c in '1234':
        name = f'{FKAT[c][1].rstrip("n") if c == "4" else FKAT[c][1]} {t.split()[-1]}'
        if c == '4':
            name = f'Steintafel {t.split()[-1]}'
        text = UEB.get(d, d)
    else:
        lab = UEB.get(t, t if t not in ('.', '') else '')
        name = f'{"Bücher" if c == "5" else "Schatz"} {nr}' + (f' – {lab}' if lab else '')
        text = UEB.get(d, d)
    x, y = m['position']
    fk[c].append({'id': f'fd_{c}_{nr:02d}', 'name': name, 'text': text, 'pos': {'k': 'insel', 'x': round(x / 1280, 5), 'y': round(1 - y / 1024, 5), 'ca': True, 'genau': False}, 'karte': 'insel'})

KARTE = {'quelle': 'Grundkarte: Steam-Guide „Risen Collector Map“ · Orte 1–80: mikesrpgcenter.com (übersetzt) · Pflanzen, Tafeln, Bücher, Schätze: risen.fandom.com (CC BY-SA)',
         'kategorien': [{'id': 'orte', 'name': 'Orte 1–80 (mikesrpgcenter)', 'kurz': '#', 'farbe': '#ff3b2f',
                         'orte': [{'id': f'mk_{n:02d}', 'name': f'{n}) {a}', 'text': b, 'pos': mpos(n), 'karte': 'insel'} for n, (a, b) in ORTE.items()]}]
         + [{'id': FKAT[c][0], 'name': FKAT[c][1], 'kurz': FKAT[c][2], 'farbe': FKAT[c][3], 'orte': fk[c]} for c in FKAT]}
json.dump(KARTE, open(OUT / 'karte_orte.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
nmark = sum(len(k['orte']) for k in KARTE['kategorien'])

BILDKARTEN = [
    ('insel', 'Insel Faranga', f'Sammler-Karte der ganzen Insel mit {nmark} abhakbaren Markern: Orte 1–80, Heldenkrone, Ogerwurzel, Feenhut, Steintafeln, Bücher und Schätze. Die eingezeichneten Nummern der Legende (Runen, Erzadern, Dauertränke …) stehen direkt im Bild.'),
    ('hafenstadt', 'Hafenstadt', 'Detailkarte der Hafenstadt mit Sammelobjekten (Steam-Guide).'),
    ('banditenlager', 'Banditenlager', 'Detailkarte des Banditenlagers im Sumpf.'),
    ('vulkanfestung', 'Vulkanfestung', 'Detailkarte von Kloster und Festung am Vulkan.'),
    ('osttempel', 'Osttempel', 'Detailkarte des Osttempels („Archäologe“).'),
    ('nordosttempel', 'Echsengefängnis (Nordosttempel)', 'Detailkarte – hier sitzt Dork („Ogerfreund“).'),
    ('priestergrab_wasserfall', 'Priestergrab hinter dem Wasserfall', 'Detailkarte des Grabs (Zugang Nr. 74).'),
    ('priestergrab_vulkan', 'Priestergrab in der östlichen Vulkanhöhle', 'Detailkarte.'),
    ('vulkanhoehlen', 'Höhlen unter dem Vulkan', 'Detailkarte (Zugänge Nr. 77/78).'),
    ('vulkan_befestigungen', 'Höhlen und Befestigungen unter dem Vulkan', 'Detailkarte bis zum Titanen.'),
]

# ---------- Checkliste ----------
RUNEN = ['Aschebiest-Verwandlung', 'Berserker', 'Starke magische Heilung', 'Witz', 'Mittlere magische Heilung', 'Nautilus-Verwandlung', 'Schnelligkeit', 'Skelett beschwören',
         'Illusion', 'Blaue Magiebarriere brechen', 'Inferno', 'Levitation', 'Magieschutz', 'Schlösser öffnen', 'Kleine magische Heilung', 'Telekinese']
DTR = [('Gesundheit', 6), ('Mana', 3), ('Stärke', 1), ('Geschick', 2), ('Reisender (Erfahrung)', 1)]
REZ = ['Manatrank', 'Stärketrank', 'Geschicklichkeitstrank', 'Trank des Reisenden', 'Jägerpfanne (Geschick)', 'Fleischgefülltes Brot (Gesundheit)', 'Schollen-Auflauf (Mana)']
LEHRER = [('Patty', 'Akrobatik, Schlösser öffnen bis 3', 'Kapitel 2 (Nr. 32)'), ('Hendrik', 'Geschick, Bogen', 'Nr. 52'), ('Sam', 'Bogen', 'Banditen'),
          ('Edgar', 'Armbrust', 'Banditen'), ('Mendoza', 'Stab', 'Orden, nur vor dem Titanengefängnis')]
RINGE = [(40, 'Turmruine – untoter Burgherr'), (44, 'Turmruine – untoter Burgherr'), (54, 'Burgruine – untoter Burgherr'), (65, 'Ruinen – untoter Burgherr'), (68, 'Ruinen – untoter Burgherr')]
VERP = [('Machtgerangel (Brogar)', 'Kapitel 1, vor der Fraktionswahl', 'Abserviert'), ('Rette Sara', 'Kapitel 1', 'Menschenfreund'),
        ('Medizin für alle', 'Banditenlager', 'Samariter'), ('Spielstand vor der Hafenstadt anlegen', 'Kapitel 1', 'Hehler · Ordnungshüter · Freiheitskämpfer'),
        ('Mörder von Hemlar (Bronco)', 'Orden', 'Meisterdetektiv'), ('Prüfung von Meister Ignatius', 'Orden', 'Der Weise'),
        ('Stab bei Mendoza lernen', 'Orden, vor dem Titanengefängnis', 'Gladiator'), ('Feuer-/Frostkristall behalten', 'nicht an Eldric geben', 'Magier'),
        ('20 Werkzeugbeutel gleichzeitig', 'vor Walters Quest', 'Heimwerkerkönig'), ('Rhobart am Leben lassen', 'Gold-Exploit', 'Goldene Nase · Dagobert'),
        ('Alles vor dem Feuertitan', 'Spielende', 'alle offenen')]


def eintr(c):
    return [{'id': o['id'], 'name': o['name'], 'ort': o['text'] or 'Auf der Karte markiert', 'hinweis': ''} for o in fk[c]]


KAT = [
    {'id': 'verpassbar', 'name': 'Verpassbares & Speicherpunkte', 'kurz': '!', 'farbe': '#ff5c3c', 'trophaee': None, 'quelle': 'trophies.de', 'beschreibung': 'Stellen, an denen du dir Trophäen verbauen kannst.',
     'eintraege': [{'id': f'vp_{i}', 'name': n, 'ort': o, 'hinweis': 'Trophäe: ' + t} for i, (n, o, t) in enumerate(VERP, 1)]},
    {'id': 'vasallen', 'name': 'Vasallenringe', 'kurz': '◎', 'farbe': '#c0a060', 'trophaee': 'Geisterjäger', 'quelle': 'mikesrpgcenter.com / trophies.de', 'beschreibung': 'Sechs Ringe für Leon. Fällt ein Burgherr in den Abgrund, ist sein Ring verloren.',
     'eintraege': [{'id': f'vr_{i}', 'name': f'Ring {i} – Karte Nr. {n}', 'ort': o, 'hinweis': ''} for i, (n, o) in enumerate(RINGE, 1)] + [{'id': 'vr_6', 'name': 'Ring 6', 'ort': 'Der sechste Ring stammt nicht von einem Burgherrn – Fundort siehe trophies.de-Leitfaden.', 'hinweis': ''}]},
    {'id': 'heldenkrone', 'name': 'Heldenkrone', 'kurz': 'H', 'farbe': '#f5e400', 'trophaee': 'Meister der Klassen', 'quelle': 'risen.fandom.com', 'beschreibung': 'Zutat für die Dauertränke.', 'eintraege': eintr('1')},
    {'id': 'ogerwurzel', 'name': 'Ogerwurzel', 'kurz': 'O', 'farbe': '#3fae45', 'trophaee': 'Meister der Klassen', 'quelle': 'risen.fandom.com', 'beschreibung': '+1 Stärke.', 'eintraege': eintr('2')},
    {'id': 'feenhut', 'name': 'Feenhut', 'kurz': 'F', 'farbe': '#4f7df0', 'trophaee': 'Meister der Klassen', 'quelle': 'risen.fandom.com', 'beschreibung': '+1 Geschick.', 'eintraege': eintr('3')},
    {'id': 'steintafeln', 'name': 'Steintafeln', 'kurz': 'T', 'farbe': '#f0306e', 'trophaee': 'Meister der Runen', 'quelle': 'risen.fandom.com', 'beschreibung': '+4 Weisheit je Tafel.', 'eintraege': eintr('4')},
    {'id': 'buecher', 'name': 'Buchständer & Bücher', 'kurz': 'B', 'farbe': '#d93fd7', 'trophaee': 'Meister der Runen', 'quelle': 'risen.fandom.com', 'beschreibung': '+3 Weisheit je Buchständer.', 'eintraege': eintr('5')},
    {'id': 'schaetze', 'name': 'Schätze', 'kurz': '✦', 'farbe': '#e8dcc0', 'trophaee': 'Der vierte Drilling', 'quelle': 'risen.fandom.com', 'beschreibung': '10 von 15 reichen. Vergrabene Truhen brauchen Pattys Generalschlüssel.', 'eintraege': eintr('6')},
    {'id': 'runen', 'name': 'Runen zum Finden', 'kurz': 'ᚱ', 'farbe': '#7fd0ff', 'trophaee': None, 'quelle': 'Steam-Guide 3398857462', 'beschreibung': '16 Runen liegen in der Welt (Licht gibt es nur von Illumar). Fundorte in der Inselkarte (hellblau).',
     'eintraege': [{'id': f'ru_{i:02d}', 'name': n, 'ort': 'Inselkarte, hellblaue Nummer ' + str(i), 'hinweis': ''} for i, n in enumerate(RUNEN, 1)]},
    {'id': 'dauertraenke', 'name': 'Dauertränke & Rezepte', 'kurz': '⚗', 'farbe': '#2fd08a', 'trophaee': 'Meister der Klassen · Experte', 'quelle': 'Steam-Guide 3398857462', 'beschreibung': '13 Dauertränke liegen herum; weitere gibt es von Don (Kap. 3), Leonardo („Alles, was heilt“) und Meister Vitus.',
     'eintraege': [{'id': f'dt_{i}', 'name': f'Dauertrank: {n}', 'typ': None, 'ort': f'{z}× in der Welt (Inselkarte, grüne Nummern)', 'hinweis': ''} for i, (n, z) in enumerate(DTR, 1)]
     + [{'id': f'rz_{i}', 'name': f'Rezept: {n}', 'ort': 'Inselkarte, pinke Nummern', 'hinweis': ''} for i, n in enumerate(REZ, 1)]},
    {'id': 'lehrer', 'name': 'Wichtige Lehrer', 'kurz': 'L', 'farbe': '#f0a040', 'trophaee': 'Gladiator · Meisterschütze · Panzerknacker', 'quelle': 'trophies.de / mikesrpgcenter.com', 'beschreibung': 'Wer was beibringt.',
     'eintraege': [{'id': f'le_{i}', 'name': f'{n}: {w}', 'ort': o, 'hinweis': ''} for i, (n, w, o) in enumerate(LEHRER, 1)]},
    {'id': 'zaehler', 'name': 'Zähler', 'kurz': '#', 'typ': 'zaehler', 'farbe': '#a09080', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Fortschritt selbst mitzählen.',
     'eintraege': [{'id': i, 'name': n, 'ziel': z, 'ort': t, 'hinweis': ''} for i, n, z, t in [
         ('z_monster', 'Monster getötet', 2000, 'Anfänger · Wildtöter · Großwildjäger'), ('z_quests', 'Quests abgeschlossen', 250, 'Der Fleißige'),
         ('z_tele', 'Teleportsteine', 14, 'Der Reisende'), ('z_korn', 'Kornpflanzen', 10, 'Feldarbeiter'), ('z_motten', 'Grabmotten', 7, 'Das tapfere Schneiderlein'),
         ('z_schwein', 'Wildschweine', 20, 'Aggressive Wildschweine'), ('z_huhn', 'Hühner', 20, 'Hühnerschreck'), ('z_wurm', 'Gezeitenwürmer', 10, 'Freischwimmer'),
         ('z_sturz', 'Sturztode', 3, 'Idiot'), ('z_witz', 'Witze', 25, 'Witzbold'), ('z_schloss', 'Geknackte Schlösser', 100, 'Panzerknacker'),
         ('z_waffen', 'Geschmiedete Waffen', 100, 'Waffenschmied'), ('z_dieb', 'Taschendiebstähle', 50, 'Meisterdieb'), ('z_beutel', 'Werkzeugbeutel gleichzeitig', 20, 'Heimwerkerkönig'),
         ('z_hafen_o', 'Hafenstadt-Quests für den Orden', 4, 'Ordnungshüter'), ('z_hafen_b', 'Hafenstadt-Quests für die Banditen', 4, 'Hehler'), ('z_schatz', 'Schätze', 10, 'Der vierte Drilling')]]},
]
for k in KAT:
    for e in k['eintraege']:
        e.pop('typ', None)
json.dump({'spiel': 'risen', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

SPIEL = {
    'id': 'risen', 'titel': 'Risen', 'kurztitel': 'Risen', 'theme': 'risen', 'genre': 'Action-Rollenspiel (Open World)',
    'entwickler': 'Piranha Bytes · Publisher Deep Silver (Konsole 2023: THQ Nordic)', 'release': '2009', 'plattformen': ['PS4', 'Xbox One', 'Xbox 360'],
    'beschreibung': 'Schiffbrüchig auf der Vulkaninsel Faranga gerät der namenlose Held zwischen den Orden der Inquisition und die Banditen im Sumpf – während uralte Tempel aus der Erde brechen und die Titanen erwachen.',
    'kennzahlen_liste': [['Trophäen', 51, '1 Platin · 3 Gold · 5 Silber · 42 Bronze'], ['Kartenmarker', nmark, 'Orte 1–80 + Sammelobjekte'], ['Detailkarten', len(BILDKARTEN) - 1],
                         ['Durchgänge', '≈1,5', 'Orden + Banditen'], ['Verpassbar', 28, 'laut Leitfaden']],
    'hinweis': 'Vor dem Fraktionsbeitritt in der Hafenstadt einen eigenen Spielstand behalten – Orden und Banditen haben exklusive Trophäen. Gold-Exploit bei Rhobart vor dem Feuertitan erledigen.',
    'cover': {'igdb_suche': 'Risen'}, 'igdb_suche': 'Risen',
    'versionen': [{'id': 'ps4', 'name': 'PS4 (2023)', 'info': '51 Trophäen inkl. Platin', 'art': 'platin'},
                  {'id': 'xone', 'name': 'Xbox One', 'info': 'Erfolge (abwärtskompatibel)', 'art': 'erfolge'}, {'id': 'x360', 'name': 'Xbox 360', 'info': 'Erfolge', 'art': 'erfolge'}],
    'bildkarten': [{'id': i, 'name': n, 'anleitung': a} for i, n, a in BILDKARTEN],
    'module': [
        {'id': 'trophaeen', 'titel': 'Platin-Leitfaden', 'kicker': 'Leitfaden', 'text': 'Deutscher Leitfaden mit Fraktions-Roadmap (Orden + Banditen) und allen 51 Trophäen samt Voraussetzungen – Fortschritt aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Platin-Checkliste', 'kicker': 'Checkliste', 'text': 'Verpassbares, Vasallenringe, Heldenkrone, Ogerwurzel, Feenhut, Steintafeln, Bücher, Schätze, Runen, Dauertränke, Lehrer und 17 Zähler.', 'url': 'sammeln.html'},
        {'id': 'karte', 'titel': 'Interaktive Karte', 'kicker': 'Karte', 'text': f'Sammler-Karte der Insel mit {nmark} abhakbaren Markern plus {len(BILDKARTEN) - 1} Detailkarten (Hafenstadt, Banditenlager, Tempel, Vulkanhöhlen).', 'url': 'karte.html'},
    ],
    'links': [['Trophäen-Leitfaden (trophies.de)', FORUM], ['Inselkarte 1–80 (mikesrpgcenter.com)', MIKES], ['Interaktive Karte (risen.fandom.com)', FANDOM], ['Collector Map (Steam-Guide)', STEAM]],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), '· Marker', nmark, '· Checkliste', {k['id']: len(k['eintraege']) for k in KAT})
