"""Erzeugt die Inhalte für Knights Contract (PS3) – content/knightscontract.

Eigener deutscher 100-%-Platin-Leitfaden. Trophäennamen deutsch (wie in der deutschen PS3-Version), englischer Name zusätzlich.
Grundlagen (eigene Worte): trophies.de-Leitfaden (Thema 55032) und Trophy-Guide & Roadmap von playstationtrophies.org (SiteForge-Kopie).
Fundorte der Verlorenen Seiten, Ausrüstung und Hexenkünste nach trophies.de (Stand 2011). Alles ohne Gewähr.
Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib

HIER = pathlib.Path(__file__).resolve().parent
OUT = HIER.parent / 'content' / 'knightscontract'
OUT.mkdir(parents=True, exist_ok=True)
FORUM = 'https://www.trophies.de/forum/thema/55032-troph%C3%A4en-leitfaden-knights-contract/'
PST = 'https://www.playstationtrophies.org/game/knights-contract/guide/'

STAPEL = ('Schwierigkeits-Trophäen stapeln sich: Ein Sieg auf einer höheren Stufe schaltet alle niedrigeren mit frei. Reihenfolge: Page → Knappe → Ritter → '
          'Hexenritter (nach dem ersten Durchspielen) → Hexentöter (nach Hexenritter). Upgrades, Sammelobjekte und Zähler werden in jeden neuen Durchgang übernommen.')
ZAEHL = 'Zähler laufen über alle Durchgänge weiter – du musst nichts auf einmal schaffen.'
BOSS = 'Story, nicht verpassbar. Kommt automatisch nach dem Bosskampf in Episode {}.'
SAMMEL = 'Fundorte je Episode in der Platin-Checkliste. Im Menü „Episodenauswahl“ siehst du, in welcher Episode noch etwas fehlt.'

# (Name DE, Name EN, Stufe, Beschreibung, Voraussetzung, Tipp, Kategorie)
T = [
    ('Höchster Hexentöter', 'Supreme Witchslayer', 'platin', 'Erfülle deinen Ritter-Vertrag vollständig.', 'Alle 50 anderen Trophäen.', 'Kommt automatisch mit der letzten Trophäe.', 'Platin'),
    # Story
    ('Knochensammler', 'Bone Collector', 'bronze', 'Besiege die Hexe Sträggele.', 'Episode 2.', BOSS.format(2), 'Story'),
    ('Eisbrecher', 'Ice Breaker', 'bronze', 'Besiege die Hexe Trude.', 'Episode 5.', BOSS.format(5), 'Story'),
    ('Feuerwehrmann', 'Fire Fighter', 'bronze', 'Besiege die Hexe Holda.', 'Episode 7.', BOSS.format(7), 'Story'),
    ('Bis nächstes Mal …', 'Until Next Time…', 'bronze', 'Zwinge Faust zum Rückzug.', 'Episode 8.', BOSS.format(8), 'Story'),
    ('Sturmbrecher', 'Storm Stopper', 'bronze', 'Besiege die Hexe Trendula.', 'Episode 10.', BOSS.format(10), 'Story'),
    ('Frisör', 'Hair Cutter', 'bronze', 'Besiege die Hexe Rapunzel.', 'Episode 11.', BOSS.format(11), 'Story'),
    ('Steinbrecher', 'Stone Crusher', 'bronze', 'Besiege die Hexe Verderinde.', 'Episode 16.', BOSS.format(16), 'Story'),
    ('Zum Höllenfeuer', 'To the Fires of Hell', 'bronze', 'Besiege Faust.', 'Episode 19.', BOSS.format(19), 'Story'),
    ('Endlich wahrer Friede', 'True Peace at Last', 'bronze', 'Besiege deinen wahren Feind.', 'Episode 20 (geheime Trophäe).',
     BOSS.format(20) + ' Reaktionstasten im Endkampf – erste Form: Kreis (hämmern), linker Stick nach oben, Dreieck. Zweite Form: linker Stick nach links, Quadrat, Dreieck, Kreis.', 'Story'),
    ('Schrecken', 'Terror', 'bronze', 'Erhalte die Sense der Assassinenkönigin.', 'Episode 5.', 'Erstes von zwei Sensen-Upgrades – automatisch nach dem Sieg über Trude.', 'Story'),
    ('Grusel', 'Fright', 'bronze', 'Erhalte die Sense des Massakers.', 'Episode 11.', 'Zweites und letztes Sensen-Upgrade – automatisch nach dem Sieg über Rapunzel.', 'Story'),
    # Schwierigkeit
    ('Henker-Lehrling', 'Novice Executioner', 'bronze', 'Spiele das Spiel auf „Page“ durch.', 'Ein Durchgang.', STAPEL, 'Schwierigkeit'),
    ('Durchschnittlicher Henker', 'Average Executioner', 'bronze', 'Spiele das Spiel auf „Knappe“ durch.', 'Ein Durchgang.', STAPEL, 'Schwierigkeit'),
    ('Begabter Henker', 'Skilled Executioner', 'bronze', 'Spiele das Spiel auf „Ritter“ durch.', 'Ein Durchgang.', STAPEL, 'Schwierigkeit'),
    ('Meister-Henker', 'Master Executioner', 'silber', 'Spiele das Spiel auf „Hexenritter“ durch.', 'Hexenritter wird nach dem ersten Durchspielen frei.',
     STAPEL + ' Auf Hexenritter gehst du schneller zu Boden und Bosse halten mehr aus – Abläufe bleiben gleich.', 'Schwierigkeit'),
    ('Legendärer Henker', 'Legendary Executioner', 'gold', 'Spiele das Spiel auf „Hexentöter“ durch.', 'Hexentöter wird nach Hexenritter frei.',
     STAPEL + '\nAusrüstung für Heinrich + Gretchen: Colchis Falle III, Vlads Pfahl III (oder Tannhausers Illusion/Elizabeths Fänge), Maars Lanze III und Seelenkanone. '
     'Siegel der Magie und Siegel der Weisheit immer anlegen. Maars Lanze und Seelenkanone machen Bosse sehr einfach – die Lanze tötet manchmal sogar sofort.\n'
     'Gretchen immer tragen (R1), wenn Zauber aufladen – das schützt und heilt beide.\n'
     'Als Gretchen (Episode 13 und 15): Colchis Falle III, Vlads Pfahl III, Elizabeths Fänge, Enochs Hammer III oder Hildebrands Schwert (Hammer gegen Phantome). '
     'Mit R1 heilst du dich auf Kosten der blauen Leiste; Reliquien zerstören füllt sie wieder.', 'Schwierigkeit'),
    ('Die ultimative Waffe der Hexe', 'The Witch\'s Ultimate Weapon', 'gold', 'Erhalte die Seelenkraft-Kanone.', 'In ALLEN Episoden S-Rang auf EINER Schwierigkeit (Knappe oder höher), dann den Endboss besiegen.',
     'Gewertet werden Zeit, Kombos, Kills, Todesstöße und Wiederholungen – der Durchschnitt zählt. Zeit ist großzügig, solange du nicht trödelst. Kombos: viel Abwechslung, Zauber und Todesstöße. '
     'Kills: kaum Gegner auslassen. Wiederholung zählt nur beim „Weiter“-Bildschirm (nicht bei Heinrichs Wiederbelebung).\n'
     'Trick: Erscheint der „Weiter“-Bildschirm, über die PS-Taste ins XMB beenden, Spiel neu starten und „Fortsetzen“ – dann zählt kein Versuch.\n'
     'Fehlende S-Ränge per Episodenauswahl nachholen und den Endboss erneut besiegen. Episoden verschiedener Schwierigkeiten lassen sich NICHT mischen.', 'Schwierigkeit'),
    # Sammeln
    ('Leicht zu lesen', 'Light Reading', 'bronze', 'Finde ein Sammelitem.', 'Keine.', 'Kommt mit der ersten Verlorenen Seite (Episode 1).', 'Sammeln'),
    ('Informationen-Junkie', 'Information Junkie', 'silber', 'Finde alle Sammelitems.', 'Alle 50 Verlorenen Seiten.', SAMMEL, 'Sammeln'),
    ('Die feinen Dinge', 'The Finer Things', 'bronze', 'Sammle alle Ausrüstungsgegenstände.', 'Alle 9 Ausrüstungen (Siegel/Buch).', 'Ausrüstung steckt in bläulichen Sphären. ' + SAMMEL, 'Sammeln'),
    ('Wachsende Kräfte', 'Growing Power', 'bronze', 'Werte eine Hexenkunst auf.', 'Genug Seelen.', 'Upgrade-Menü jederzeit über START.', 'Sammeln'),
    ('Hexenkunstsammler', 'Witchcraft Collector', 'bronze', 'Erhalte alle Hexenkünste.', 'Alle 6 Grund-Hexenkünste auf Stufe III und alle 6 Extra-Hexenkünste.',
     'Grundzauber bekommst du in der Story (Colchis Falle Ende Ep. 2, Enochs Hammer Ep. 3, Schnitter-Klinge Ende Ep. 5, Maars Lanze Ep. 6). Versteckt: Tannhausers Illusion (Ep. 6), Hildebrands Schwert (Ep. 9), '
     'Elizabeths Fänge (Ep. 13), Fafrotskies Rain (Ep. 15). Kaspars Gewehr bekommst du für das Durchspielen (Ritter oder höher), die Seelenkanone für S-Ränge in allen Episoden. ' + SAMMEL, 'Sammeln'),
    ('Seelenfänger', 'Soul Grabber', 'bronze', 'Sammle 10.000 Seelen.', 'Keine.', 'Seelen werden beim Töten automatisch gesammelt. ' + ZAEHL, 'Zähler'),
    ('Seelenernter', 'Soul Reaper', 'silber', 'Sammle 100.000 Seelen.', 'Keine.', 'Kommt meist schon im ersten Durchgang. ' + ZAEHL, 'Zähler'),
    # Kampf
    ('Blut vergossen', 'Blood Spilled', 'bronze', 'Besiege einen Gegner.', 'Keine.', 'Automatisch in Episode 1.', 'Zähler'),
    ('Blutbad', 'Blood Bath', 'bronze', 'Besiege 100 Gegner.', 'Keine.', ZAEHL, 'Zähler'),
    ('Blutiges Massaker', 'Bloody Massacre', 'silber', 'Besiege 1.000 Gegner.', 'Keine.', 'Kommt sicher im ersten Durchgang. Zum Farmen eignet sich Episode 1 mit schwachen Gegnern. ' + ZAEHL, 'Zähler'),
    ('Hingerichtet', 'Executed', 'bronze', 'Führe einen Todesstoß aus.', 'Keine.',
     'Ist die Lebensleiste eines Gegners fast leer (mit L1 anvisieren), Gretchen einen Zauber wirken lassen (R2 + Taste) und beim Kreis-Symbol Kreis drücken.', 'Kampf'),
    ('Geschickt hingerichtet', 'Skillfully Executed', 'bronze', 'Führe 100 Todesstöße aus.', 'Keine.', 'Wie „Hingerichtet“. ' + ZAEHL, 'Zähler'),
    ('Kennerhaft hingerichtet', 'Expertly Executed', 'silber', 'Führe 1.000 Todesstöße aus.', 'Keine.', 'Bei jedem passenden Gegner einen Todesstoß machen – das hilft auch beim S-Rang. ' + ZAEHL, 'Zähler'),
    ('Elegant hingerichtet', 'Elegantly Executed', 'silber', 'Führe 100 perfekte Todesstöße aus.', 'Keine.',
     'Am Ende des Zaubers zieht sich ein blauer Ring um das Kreis-Symbol zusammen – drücken, wenn es blau leuchtet (Heinrich bekommt dann eine blaue Aura). '
     'Auf niedrigen Schwierigkeiten ist das Zeitfenster größer – notfalls dort nachholen.', 'Zähler'),
    ('Kombo-Meister', 'Combo Master', 'bronze', 'Erreiche die höchste Kombo-Wertung (S+).', 'Keine.',
     'Kommt meist von selbst. Sonst: bei vielen Gegnern Colchis Falle, dann Mag Mells Rose (beide am besten Stufe III), ein paar Sensenhiebe und ein Todesstoß.', 'Kampf'),
    ('Ritter der Schallgeschwindigkeit', 'The Sonic Knight', 'bronze', 'Erreiche eine 30-Treffer-Kombo.', 'Keine.',
     'Ohne Treffer einzustecken ständig angreifen – gut bei großen Gegnern (großer Baumgegner, Schreckenswölfe) oder mit Tannhausers Illusion gegen Holda.', 'Kampf'),
    ('Im Namen der Mannschaft', 'Take One for the Team', 'bronze', 'Kontere 10-mal, während du angegriffen wirst.', 'Keine.',
     'Packt dich ein Gegner, die angezeigte Taste hämmern. Schnell geht es in Episode 4 (Höhlen zu Gretchen, rechter Weg): Hammer-Wights töten, Schwert/Schild-Wights angreifen lassen und kontern.', 'Kampf'),
    ('Blick durch den Ring', 'Ring Around the Rosie', 'bronze', 'Fange und besiege fünf Gegner gleichzeitig mit Mag Mells Rose.', 'Mag Mells Rose (am besten Stufe III).',
     'Fünf schwache Gegner zusammenlocken, mit L1 einen anvisieren, Rose wirken und mit Kreis den Todesstoß machen. Gute Orte: Episode 1 beim Zurücklaufen zur Verlorenen Seite oder die kleinen Baumgegner in Episode 3.', 'Kampf'),
    ('Gesund bleiben', 'Keeping Healthy', 'bronze', 'Sammle 100 Erholungsitems.', 'Keine.',
     'Grüne Kristalle von Gegnern – nur Gretchen hebt sie auf (tragen oder mit R1 rufen). Meist bis Episode 7 erledigt.', 'Zähler'),
    ('Vereinte Seelen', 'Souls United', 'silber', 'Besiege 200 Gegner mit dem Berserker-Modus (Ritterzorn).', 'Ab Episode 3; blaue Leiste mindestens halb voll.',
     'L2 + Quadrat oder Dreieck. Fehlt es nach drei Durchgängen: Episode 3 starten, die 7 kleinen Baumgegner am Anfang im Berserker-Modus töten, zurück zur Episodenauswahl – die Kills bleiben gespeichert. Wiederholen.', 'Zähler'),
    ('Ihre wahre Stärke', 'Her True Strength', 'silber', 'Besiege 200 Gegner mit der Hexenumarmung.', 'Ab Episode 3; blaue Leiste mindestens halb voll.',
     'L2 + Kreuz oder Kreis – Gretchen tötet alle Gegner im Bild. Gleicher Farm-Trick wie bei „Vereinte Seelen“.', 'Zähler'),
    ('Ein würdiger Lehrling', 'A Worthy Apprentice', 'bronze', 'Besiege 50 Gegner mit Hilfe von Minukelsus.', 'Episoden 12 und 14.',
     'R2 + Dreieck (Eisflasche) einfrieren, dann mit der Sense erledigen; R2 + Quadrat (Schwertstoß) tötet schwache Gegner sofort und bricht Wight-Schilde. Phantome mit einer Flasche zu Boden bringen. '
     'Zählt auch, wenn er selbst tötet.', 'Kampf'),
    ('Headbangen', 'Head Bangin\'', 'bronze', 'Schleudere denselben Gegner fünfmal gegen eine Wand.', 'Keine.',
     'Mit Kreis packen, mit Kreuz Richtung Wand stürmen, am Boden wieder mit Kreis aufheben. Auf höherer Schwierigkeit leichter (Gegner halten mehr aus). Zusammen mit „Raus aus den Federn“.', 'Kampf'),
    ('Raus aus den Federn', 'Get \'Em Up', 'bronze', 'Hebe denselben Gegner fünfmal hoch.', 'Keine.', 'Siehe „Headbangen“ – beide kommen zusammen.', 'Kampf'),
    ('Netter Versuch!', 'Nice Try!', 'bronze', 'Wehre 10 gegnerische Angriffe ab.', 'Keine.', 'Kurz bevor ein Angriff trifft Quadrat drücken – die Zeit verlangsamt sich. Gleicher Ort wie „Im Namen der Mannschaft“.', 'Kampf'),
    ('Ist nur ein Kratzer', '\'Tis But a Scratch!', 'bronze', 'Erlebe deine erste Wiederbelebung.', 'Keine.', 'Heinrich ist unsterblich: Geht er zu Boden, Kreuz hämmern oder Gretchen mit R1 rufen.', 'Kampf'),
    ('Ist nur eine Fleischwunde', 'It\'s Just a Flesh Wound!', 'bronze', 'Werde 50-mal wiederbelebt.', 'Keine.', 'Wie oben. Episode 18 mit ihren Fallen eignet sich gut. ' + ZAEHL, 'Zähler'),
    ('Leibwächter', 'Bodyguard', 'bronze', 'Rette Gretchen vor einem gegnerischen Angriff.', 'Keine.', 'Roter Bildschirmrand = Gretchen wird festgehalten. Den Gegner, der sie hält, mit der Sense schlagen.', 'Kampf'),
    ('Wächterritter', 'Guardian Knight', 'bronze', 'Rette Gretchen 50-mal vor einem Angriff.', 'Keine.', 'Wie oben – meist im ersten Durchgang erledigt. ' + ZAEHL, 'Zähler'),
    ('Schön anzusehen', 'Eye Candy', 'bronze', 'Setze die Hexenumarmung ein, wenn keine Gegner da sind.', 'Hexenumarmung (ab Episode 3).', 'L2 + Kreuz/Kreis in einem leeren Bereich.', 'Kampf'),
    ('Du kommst mit mir', 'I\'m Taking You With Me', 'bronze', 'Verletze dich und einen Gegner mit einer Hexenkunst.', 'Colchis Falle oder Vlads Pfahl.',
     'Gegner mit Kreis packen und dann Gretchen Colchis Falle oder Vlads Pfahl wirken lassen (R2 + Taste) – beide nehmen Schaden. Nur bei schwachen Gegnern, sonst gerät Gretchen in Gefahr.', 'Kampf'),
    ('Vorsicht damit!', 'Careful With That!', 'bronze', 'Verletze dich und einen Gegner 10-mal mit einer Hexenkunst.', 'Wie oben.', 'Siehe „Du kommst mit mir“. Auf niedriger Schwierigkeit einfacher.', 'Kampf'),
    ('Eine Berührung zu viel', 'Touch Too Much', 'bronze', 'Trage Gretchen lange herum.', 'Keine.',
     'Etwa 2 Stunden Tragezeit (R1), über alle Durchgänge summiert. Immer tragen, wenn keine Gegner da sind. Notlösung: Spiel mit Gretchen im Arm laufen lassen (Controller verbunden) – Zeit im XMB zählt nicht.', 'Zähler'),
]
TR = [{'id': f'kc_{n:02d}', 'psn_id': None, 'name': a, 'name_en': b, 'stufe': s, 'gs': None, 'beschreibung': c, 'voraussetzung': d, 'tipp': e, 'kategorie': k,
       'gruppe': 'haupt', 'verpassbar': False} for n, (a, b, s, c, d, e, k) in enumerate(T)]
TR[[t['name_en'] for t in TR].index('True Peace at Last')]['geheim'] = True
z = {s: sum(1 for t in TR if t['stufe'] == s) for s in ('platin', 'gold', 'silber', 'bronze')}
assert z == {'platin': 1, 'gold': 2, 'silber': 8, 'bronze': 40}, z

ROADMAP = [
    {'titel': '1. Durchgang auf „Knappe“ (oder „Ritter“)', 'text': 'Story, alle Verlorenen Seiten, Ausrüstung und versteckten Hexenkünste einsammeln und in jeder Episode S-Rang holen. '
     'Episoden, in denen es nicht klappt, per Episodenauswahl wiederholen und den Endboss erneut besiegen → Seelenkanone. Dabei fallen fast alle Kampf- und Zähler-Trophäen.'},
    {'titel': '2. Durchgang auf „Hexenritter“', 'text': 'Alles wird übernommen. Fehlende Sammelobjekte nachholen. Hexenkünste auf Stufe III ausbauen.'},
    {'titel': '3. Durchgang auf „Hexentöter“', 'text': 'Mit voll ausgebauten Zaubern und Seelenkanone gut machbar. Schaltet alle Schwierigkeits-Trophäen frei.'},
    {'titel': '4. Aufräumen', 'text': 'Meist fehlen nur noch 200 Kills mit Berserker-Modus/Hexenumarmung, perfekte Todesstöße oder die Tragezeit – Farm-Tricks stehen bei den Trophäen.'},
]
HINWEISE = [
    '51 Trophäen (1 Platin, 2 Gold, 8 Silber, 40 Bronze), komplett offline, nichts verpassbar (Episodenauswahl), keine verbuggten Trophäen.',
    'Mindestens 3 Durchgänge, etwa 20–30 Stunden. Fortschritt, Sammelobjekte und Zähler werden übernommen.',
    'Die Seelenkanone gibt es nur, wenn alle S-Ränge auf derselben Schwierigkeit erreicht wurden (Knappe oder höher).',
]
json.dump({'spiel': 'knightscontract', 'psn_suche': 'Knights Contract', 'forum_url': FORUM, 'standard_version': 'ps3',
           'zusammenfassung': '51 Trophäen · 1 Platin · 2 Gold · 8 Silber · 40 Bronze · offline · nichts verpassbar',
           'gruppen': [{'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'}], 'roadmap': ROADMAP, 'hinweise': HINWEISE, 'trophaeen': TR},
          open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------------------ Checkliste
SEITEN = {
    1: ['Nach der ersten Zombiewelle die Treppe hinunter: links neben dem Haus, aus dem ein Zombie bricht, einen Erdhaufen zerstören.',
        'Am Speicherpunkt nach rechts – in einer braunen Kiste.', 'Nach der Treppe neben dem Speicherpunkt: Kisten und Fässer gleich rechts auf dem nächsten Bildschirm.',
        'Nachdem Sträggele flieht, zum Speicherpunkt zurück: Bei Minukelsus sind Ranken gewachsen – oben in einem Fass.'],
    2: ['Erste Verfolgungsjagd, kurz vor dem Ende links.', 'Im Kampf gegen Sträggele in der zerstörbaren Umgebung.', 'Im Kampf gegen Sträggele in der zerstörbaren Umgebung (zweite Seite).'],
    3: ['Den Eiszapfen über dem Weg nach der ersten Gruppe kleiner Baumgegner zerstören.', 'Nach dem ersten Wolfsangriff: aufrechter Baumstamm am Bach.',
        'Über der kaputten Brücke nach der Rettung von Minukelsus, direkt auf dem Weg.', 'Nach zwei Wights an den Ranken: Baumstämme am Boden.'],
    4: ['Höhle mit drei Ausgängen und Wolfsangriff: Ausgang mit dem leuchtenden Stein links, neben flachem Wasser.', 'Nach Gretchens Rettung rechts neben dem Baumstamm hinunterspringen – steckt im Eis.',
        'Am Speicherpunkt geradeaus, der Boden bricht ein – umdrehen zur Klippe.'],
    5: ['Nach dem ersten Schlangenkampf rechts bei Baumstämmen.', 'Nach dem zweiten Kampf hinter dir bei Baumstämmen.', 'Nach dem dritten Kampf direkt vor dir.', 'Im Kampf gegen Trude am Plattformrand vor der Schlange rechts.'],
    6: ['Nach dem ersten Trockenlegen: Rampe hinunter, aber in die Gegenrichtung des Kanals – vor dem Schleusentor.', 'Nach dem zweiten Schleusentor beim Lavagolem den Gully öffnen – direkt voraus.',
        'Nach dem dritten Schleusentor den Kanaleingang neben der Rampe: erste Rechtsabzweigung ignorieren, geradeaus über eine Kante, linke Abzweigung ignorieren.'],
    7: ['Schon in der zweiten Zwischensequenz sichtbar – direkt hinter dem Lavagolem.', 'Erster Teil des Holda-Kampfes: oben auf dem Turm links neben den Hinterrädern.'],
    8: ['Links vom ersten Gegner-Spawner direkt am Start.'],
    9: ['Unterirdischer, überfluteter Bereich: Nische links vom Eingang, nachdem der Raum geleert ist.', 'Nächster Raum: rechter Ausgang, dann Raum links – das rechte der drei großen Fässer zerschlagen.',
        'Draußen nach den Wights: durch die große Tür mit Brett, Ranken hinauf, links.', 'Nach Minukelsus’ Rettung die größere Tür unten an der Treppe – nächster Bildschirm links unten an der Steintreppe einen Wagen zerstören.'],
    10: ['Nach Trendula im ersten Bereich: Steinkante neben der Tür, auf der ein Baum steht.', 'Raum mit Speicherpunkt nach dem Loch in der Wand – neben dem Loch.', 'Raum mit den Wight-Statuen: die Statue ganz hinten rechts.'],
    11: ['Dritter Stock des Turms: Gold-Wight besiegen – die Seite erscheint in der Raummitte.', 'In der Raummitte während des Rapunzel-Kampfes.'],
    12: ['Nach den drei Homunkuli die Treppe ganz nach oben (nicht durch die erste Tür).', 'Überfluteter Keller: am Portal vorbei in den Raum – in der Mitte.', 'Am Ende in der Verfolgung: am Boden in der ersten Kurve.'],
    13: ['Zu Beginn den Abstieg wählen – in der Plattformmitte, bevor sich der Kreis schließt.'],
    14: ['Erster Portalbereich mit Gold-Wight: Ecke mit der Säule, die nicht durch Schutt verbunden ist.', 'Bekommst du von Minukelsus nach seiner Rettung.', 'Im Bosskampf in einer Ecke neben dem Eingang.'],
    15: ['Zu Beginn des Bosskampfes in der gegenüberliegenden Ecke.'],
    16: ['Hinter und rechts vom Boss – schon bei Kontrollübernahme sichtbar.'],
    17: ['Nach dem Bodeneinsturz neben dem Speicherpunkt den Raum leeren. Wandstelle ohne leuchtende Seile nahe dem Ausgang: Ranken hinauf, Felsbrocken zerstören, links weiter hoch – am Ende des Vorsprungs bei einem kleinen Baum.'],
    18: ['Nach dem ersten Kristall zurück, im Raum mit drei Ausgängen den gegenüberliegenden – am Korridorende im Podest hinten in der Mitte.', 'Raum mit dem Gold-Wight (nicht der im Sand): in einer der Statuen.',
         'Nach der Flucht vor dem Steinriesen die Ranken wieder hinauf – vor dem Felsbrocken.', 'Raum mit sechs Wight-Statuen: in einer davon.'],
    19: ['Sofort nach Kontrollübernahme umdrehen – in der Raummitte.', 'In der Raummitte während des Kampfes gegen die monströse Form mit der Lanze.'],
    20: ['Nach der Reaktionstasten-Sequenz am Ende der ersten Form – in der zweiten Form direkt vor dir.'],
}
assert sum(map(len, SEITEN.values())) == 50
AUSR = [(3, 'Siegel der Vitalität', 'Oben an den Ranken neben dem Baum, nach dem großen Baumgegner.'),
        (4, 'Siegel der Verbundenheit', 'Im Korridor mit dem Schlangenskelett: im Raum mit drei Ausgängen den gegenüberliegenden nehmen.'),
        (6, 'Siegel der Magie', 'Zur ausgelassenen Rechtsabzweigung (Seite 3) zurück, dann den Korridor mit zwei Linksabzweigungen – die erste nehmen; der Gang endet bei drei Gitterfenstern.'),
        (7, 'Siegel des Lebens', 'Auf einer Plattform, die an Ketten in der Luft hängt.'),
        (10, 'Siegel des Jägers', 'Direkt links vom Ausgang oben am Turm, vor dem letzten Trendula-Kampf.'),
        (13, 'Siegel der Weisheit', 'In der Lavastadt nicht die Rampe links, sondern geradeaus in den Kanal; rechte Abzweigung ignorieren.'),
        (13, 'Siegel des Zorns', 'Im Kanal-Korridor mit zwei Rechtsabzweigungen die erste nehmen.'),
        (14, 'Buch der Einheit', 'Bekommst du nach Abschluss der Episode.'),
        (15, 'Siegel der Seelen', 'Nach der Zwischensequenz an der ersten Barriere entsteht hinter dir ein Portal – nach den Gegnern geradeaus.')]
HEX = [('Mag Mells Rose', 'Von Beginn an.', 'Grundzauber – auf Stufe III ausbauen.'), ('Vlads Pfahl', 'Von Beginn an.', 'Grundzauber – auf Stufe III ausbauen.'),
       ('Colchis Falle', 'Ende von Episode 2.', 'Grundzauber – auf Stufe III ausbauen.'), ('Enochs Hammer', 'Episode 3, von Minukelsus.', 'Grundzauber – auf Stufe III ausbauen.'),
       ('Schnitter-Klinge', 'Ende von Episode 5.', 'Grundzauber – auf Stufe III ausbauen.'), ('Maars Lanze', 'Episode 6, von Minukelsus.', 'Grundzauber – auf Stufe III ausbauen.'),
       ('Tannhausers Illusion', 'Episode 6: zweite Linksabzweigung (siehe Siegel der Magie), die lange Leiter hoch, umdrehen.', 'Versteckt.'),
       ('Hildebrands Schwert', 'Episode 9: im Raum, in dem Minukelsus von Spinnen gefangen ist, die kleinere der zwei Türen unten an der Treppe – hinauf, links, neben dem Kerzenleuchter.', 'Versteckt.'),
       ('Elizabeths Fänge', 'Episode 13: im Schneebereich nach der ersten Flugwelle die Ranken an der Klippe geradeaus hinauf, neben dem Baum.', 'Versteckt.'),
       ('Fafrotskies Rain', 'Episode 15: wenn die aufsteigende Plattform stoppt, das Loch vor dir hinunter, links, die Treppe hinauf.', 'Versteckt.'),
       ('Kaspars Gewehr', 'Episode 20: Endboss auf „Ritter“ oder höher besiegen.', 'Belohnung.'),
       ('Seelenkanone', 'Episode 20: in allen Episoden S-Rang auf einer Schwierigkeit, dann Endboss.', 'Belohnung – Trophäe „Die ultimative Waffe der Hexe“.')]

seiten = [{'id': f'lp_{ep:02d}_{i}', 'name': f'Episode {ep} – Seite {i}', 'region': f'Episode {ep}', 'ort': o, 'hinweis': ''}
          for ep, l in SEITEN.items() for i, o in enumerate(l, 1)]
KAT = [
    {'id': 'seiten', 'name': 'Verlorene Seiten', 'kurz': 'S', 'farbe': '#c9b37e', 'trophaee': 'Informationen-Junkie', 'quelle': 'trophies.de-Leitfaden (Stand 2011), übersetzt/zusammengefasst',
     'beschreibung': '50 Verlorene Seiten in 20 Episoden. Nummerierung innerhalb jeder Episode in Spielreihenfolge.', 'eintraege': seiten},
    {'id': 'ausruestung', 'name': 'Ausrüstung', 'kurz': 'A', 'farbe': '#5dade2', 'trophaee': 'Die feinen Dinge', 'quelle': 'trophies.de / playstationtrophies.org',
     'beschreibung': '9 Ausrüstungen in bläulichen Sphären.', 'eintraege': [{'id': f'au_{i}', 'name': n, 'region': f'Episode {ep}', 'ort': f'Episode {ep}: {o}', 'hinweis': ''} for i, (ep, n, o) in enumerate(AUSR, 1)]},
    {'id': 'hexen', 'name': 'Hexenkünste', 'kurz': 'H', 'farbe': '#a569bd', 'trophaee': 'Hexenkunstsammler', 'quelle': 'trophies.de / playstationtrophies.org',
     'beschreibung': '6 Grundzauber auf Stufe III und 6 Extra-Hexenkünste.', 'eintraege': [{'id': f'hk_{i}', 'name': n, 'ort': o, 'hinweis': h} for i, (n, o, h) in enumerate(HEX, 1)]},
    {'id': 'srang', 'name': 'S-Rang je Episode', 'kurz': 'R', 'farbe': '#e74c3c', 'trophaee': 'Die ultimative Waffe der Hexe', 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Alle 20 Episoden mit mindestens S-Rang auf derselben Schwierigkeit (Knappe oder höher), danach den Endboss besiegen.',
     'eintraege': [{'id': f'sr_{ep:02d}', 'name': f'Episode {ep} – S-Rang', 'ort': 'Auf derselben Schwierigkeit.', 'hinweis': ''} for ep in range(1, 21)]},
    {'id': 'schwierigkeit', 'name': 'Schwierigkeitsgrade', 'kurz': 'D', 'farbe': '#d4ac0d', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Höhere Stufen schalten die niedrigeren Trophäen mit frei.',
     'eintraege': [{'id': f'sg_{i}', 'name': n, 'ort': t, 'hinweis': h} for i, (n, t, h) in enumerate([('Page', 'Henker-Lehrling', ''), ('Knappe', 'Durchschnittlicher Henker', ''), ('Ritter', 'Begabter Henker', ''),
                                                                                                        ('Hexenritter', 'Meister-Henker', 'Nach dem ersten Durchspielen'), ('Hexentöter', 'Legendärer Henker', 'Nach Hexenritter')], 1)]},
    {'id': 'zaehler', 'name': 'Zähler', 'kurz': '#', 'typ': 'zaehler', 'farbe': '#95a5a6', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Laufen über alle Durchgänge weiter.',
     'eintraege': [{'id': i, 'name': n, 'ziel': z, 'ort': t, 'hinweis': ''} for i, n, z, t in [
         ('z_seelen', 'Seelen', 100000, 'Seelenfänger · Seelenernter'), ('z_gegner', 'Besiegte Gegner', 1000, 'Blutbad · Blutiges Massaker'),
         ('z_tod', 'Todesstöße', 1000, 'Geschickt · Kennerhaft hingerichtet'), ('z_perfekt', 'Perfekte Todesstöße', 100, 'Elegant hingerichtet'),
         ('z_berserker', 'Kills im Berserker-Modus', 200, 'Vereinte Seelen'), ('z_umarmung', 'Kills mit Hexenumarmung', 200, 'Ihre wahre Stärke'),
         ('z_minu', 'Kills mit Minukelsus', 50, 'Ein würdiger Lehrling'), ('z_erhol', 'Erholungsitems', 100, 'Gesund bleiben'),
         ('z_revive', 'Wiederbelebungen', 50, 'Ist nur eine Fleischwunde'), ('z_gretchen', 'Gretchen gerettet', 50, 'Wächterritter'),
         ('z_konter', 'Konter beim Gepacktwerden', 10, 'Im Namen der Mannschaft'), ('z_abwehr', 'Abgewehrte Angriffe', 10, 'Netter Versuch!'),
         ('z_selbst', 'Selbst + Gegner mit Hexenkunst verletzt', 10, 'Vorsicht damit!')]]},
]
json.dump({'spiel': 'knightscontract', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

SPIEL = {
    'id': 'knightscontract', 'titel': 'Knights Contract', 'kurztitel': 'Knights Contract', 'theme': 'knightscontract', 'genre': 'Action (Hack & Slay, Dark Fantasy)',
    'entwickler': 'Game Republic · Publisher Namco Bandai', 'release': '2011', 'plattformen': ['PS3', 'Xbox 360'],
    'beschreibung': 'Mittelalterliche Hexenjagd: Der unsterbliche Henker Heinrich und die wiedererweckte Hexe Gretchen kämpfen gemeinsam gegen Doktor Faust und seine Hexen – '
                    'mit Sense, Hexenkünsten und blutigen Todesstößen. Heinrich kann nicht sterben, Gretchen schon.',
    'kennzahlen_liste': [['Trophäen', 51, '1 Platin · 2 Gold · 8 Silber · 40 Bronze'], ['Episoden', 20], ['Verlorene Seiten', 50], ['Durchgänge', 3, 'Knappe · Hexenritter · Hexentöter'], ['Verpassbar', 'nichts', 'Episodenauswahl']],
    'hinweis': 'Für die Seelenkanone (Gold) brauchst du in allen 20 Episoden S-Rang auf derselben Schwierigkeit – am besten schon im ersten Durchgang darauf achten.',
    'cover': {'igdb_suche': 'Knights Contract'}, 'igdb_suche': 'Knights Contract',
    'versionen': [{'id': 'ps3', 'name': 'PS3', 'info': '51 Trophäen inkl. Platin', 'art': 'platin'}, {'id': 'x360', 'name': 'Xbox 360', 'info': 'Erfolge', 'art': 'erfolge'}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Platin-Leitfaden', 'kicker': 'Leitfaden', 'text': 'Deutscher Leitfaden mit Roadmap über drei Durchgänge, S-Rang-Tipps und allen 51 Trophäen samt Voraussetzungen – Fortschritt aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Platin-Checkliste', 'kicker': 'Checkliste', 'text': '50 Verlorene Seiten, 9 Ausrüstungen und 12 Hexenkünste mit Fundort je Episode, S-Rang je Episode, Schwierigkeitsgrade und alle Zähler.', 'url': 'sammeln.html'},
    ],
    'links': [['Trophäen-Leitfaden (trophies.de)', FORUM], ['Trophy-Guide & Roadmap (playstationtrophies.org)', PST]],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), '· Checkliste', {k['id']: len(k['eintraege']) for k in KAT})
