"""Erzeugt die Inhalte für Dead Space (2008, PS3) – content/deadspace.

Eigener deutscher Platin-Leitfaden nach trophies.de (Thema 1546). Fundorte der Energieknoten und Schemata nach der
Fundortliste von cheathappens.com (Dead Space 2008), übersetzt und zusammengefasst. Alles ohne Gewähr.
Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib

HIER = pathlib.Path(__file__).resolve().parent
OUT = HIER.parent / 'content' / 'deadspace'
OUT.mkdir(parents=True, exist_ok=True)
FORUM = 'https://www.trophies.de/forum/thema/1546-troph%C3%A4en-leitfaden-dead-space/'
CH = 'https://www.cheathappens.com/features/dead_space/ds_locations.asp'

WAFFE = ('Waffe kaufen und ab Kampfbeginn durchgehend nutzen. Trick: Vor einem „Guardian“ (Wandwesen, das ständig Gegner ausspuckt, z. B. in Kapitel 5) speichern '
         '– dort lassen sich alle Waffen-Trophäen nacheinander farmen, danach den Stand laden (wichtig für „Eine Waffe“).')
LOGS = 'Es gibt 168 Logs, davon 48 zum Aufheben – der Rest sind Story-Logs, die automatisch zählen. Logs leuchten meist; jeden Raum gründlich absuchen.'
GLIED = 'Plasmacutter (Schuss lässt sich horizontal/vertikal drehen). Köpfe, Arme und Beine zählen – auch bei Leichen; auf Leichen treten (R2) geht ebenfalls.'

# (Name, Stufe, Beschreibung, Voraussetzung, Tipp, Kategorie, verpassbar)
T = [
    ('Konkordanz-Offizier', 'platin', 'Erhalte alle Trophäen.', 'Alle 48 anderen Trophäen.', 'Kommt automatisch mit der letzten Trophäe.', 'Platin', False),
    ('Bei Ankunft tot', 'bronze', 'Beende Kapitel 1.', 'Story.', 'Automatisch, beliebige Schwierigkeit.', 'Kapitel', False),
    ('Laborratte', 'bronze', 'Beende Kapitel 2.', 'Story.', 'Automatisch.', 'Kapitel', False),
    ('Alle Systeme los!', 'bronze', 'Beende Kapitel 3.', 'Story.', 'Automatisch.', 'Kapitel', False),
    ('Kanonenfutter', 'bronze', 'Beende Kapitel 4.', 'Story.', 'Automatisch.', 'Kapitel', False),
    ('Wahre Gläubige', 'bronze', 'Beende Kapitel 5.', 'Story.', 'Automatisch.', 'Kapitel', False),
    ('Treibhauseffekt', 'bronze', 'Beende Kapitel 6.', 'Story.', 'Automatisch.', 'Kapitel', False),
    ('SOS', 'bronze', 'Beende Kapitel 7.', 'Story.', 'Automatisch.', 'Kapitel', False),
    ('Seltsame Nachrichten', 'bronze', 'Beende Kapitel 8.', 'Story.', 'Automatisch.', 'Kapitel', False),
    ('Wrack', 'bronze', 'Beende Kapitel 9.', 'Story.', 'Automatisch.', 'Kapitel', False),
    ('Bewahrer des Glaubens', 'bronze', 'Beende Kapitel 10.', 'Story.', 'Automatisch.', 'Kapitel', False),
    ('Verrat', 'bronze', 'Beende Kapitel 11.', 'Story.', 'Automatisch.', 'Kapitel', False),
    ('Exodus', 'bronze', 'Beende Kapitel 12.', 'Story.', 'Automatisch.', 'Kapitel', False),
    ('Überlebender', 'silber', 'Beende das Spiel auf beliebigem Schwierigkeitsgrad.', 'Ein Durchgang.', 'Automatisch. Schaltet „Unmöglich“ frei und gibt 10 Energieknoten.', 'Story', False),
    ('Genialer Techniker, Stufe 3', 'gold', 'Beende das Spiel auf „Unmöglich“.', 'Erst nach dem ersten Durchspielen wählbar.',
     'Aufgewerteter Plasmacutter ist die beste Waffe. Munition und Medikits sparen, Stase ist entscheidend: nach einem Schuss taumelt der Gegner, dann erneut Stase. '
     'Notlösung: Stase-Nachfüll-Cheat im Pausenmenü (Dreieck, Viereck, Dreieck, Dreieck, Viereck, Dreieck) – nimmt viel Spannung.', 'Schwierigkeit', False),
    ('Eine Waffe', 'gold', 'Beende das ganze Spiel nur mit dem Plasmacutter.', 'Ein Durchgang.',
     'Andere Waffen dürfen gekauft, ausgerüstet und aufgewertet werden – aber keinen Schuss abgeben. Gefundene Munition verkaufen und in Plasmacutter-Munition stecken. '
     'Lässt sich mit „Unmöglich“ kombinieren. Waffen-Kill-Trophäen auf einem separaten Stand farmen.', 'Schwierigkeit', True),
    ('Absolutes Maximum', 'gold', 'Werte alle Waffen und Ausrüstung maximal auf.', 'Über 150 Energieknoten – zwei Durchgänge auf derselben Schwierigkeit.',
     'Alle Waffen, RIG, Stase- und Kinese-Modul. Auch die leeren Felder belegen, um an die farbigen zu kommen. Knoten kosten im Shop 10.000 Credits. Voll aufgewertete Waffen NIE verkaufen, '
     'sondern in den Safe legen. Pausenmenü-Cheats: 2 Knoten (Dreieck, Viereck, Viereck, Viereck, Dreieck) und 5 Knoten (Dreieck, Viereck, Dreieck, Viereck, Viereck, Dreieck, Viereck, Viereck, Dreieck, Viereck, Viereck, Dreieck) – je einmal pro Schwierigkeitsgrad.', 'Ausrüstung', False),
    ('Komplettes Arsenal', 'silber', 'Besitze jede Waffe.', '55.000 Credits und die Waffen-Schemata.', 'Ripper, Impulsgewehr, Flammenwerfer, Laserkanone, Energiekanone und Strahlenkanone im Shop kaufen (Plasmacutter findest du).', 'Ausrüstung', False),
    ('Händler', 'bronze', 'Sammle 8 Schemata.', 'Schemata einlösen.', 'Es gibt 15 Schemata – Fundorte in der Platin-Checkliste. Im Shop einlösen, danach sind die Gegenstände kaufbar.', 'Ausrüstung', False),
    ('Hamster', 'bronze', 'Lagere 25 Gegenstände im Safe.', 'Shop-Safe.', 'Alles Überflüssige einlagern (Luftkanister, Stasepacks). Oder alles verkaufen, kleine Medikits kaufen und einlagern – vorher speichern, danach laden.', 'Ausrüstung', False),
    ('Lieblingskunde', 'bronze', 'Gib 200.000 Credits im Shop aus.', 'Keine.', 'Über die Durchgänge verteilt. Leiterplatinen bringen viel Geld beim Verkauf.', 'Ausrüstung', False),
    ('Geschichtenerzähler', 'bronze', 'Sammle 75 Logs.', 'Keine.', LOGS, 'Sammeln', False),
    ('Legendenerzähler', 'silber', 'Sammle 150 Logs.', 'Ein Durchgang.', LOGS + ' Wenig Spielraum – nichts auslassen.', 'Sammeln', True),
    ('Es gibt immer Peng!', 'bronze', 'Finde den Peng-Schatz.', 'Kapitel 11, Kinese.', 'Schon in Kapitel 1 im Hangar zu sehen, erreichbar erst in Kapitel 11: am Boden zwischen den beiden großen Laufwegen der Hangarbucht – mit Kinese heranziehen (Wert 30.000 Credits).', 'Sammeln', True),
    ('Z-Baller', 'bronze', 'Schaffe Level 6 im Zero-G-Basketball.', 'Kapitel 10.',
     'Minispiel an der ersten Plattform starten, auf die letzte stellen. Ball mit Kinese (L1 + Kreis) fangen und mit L1 + R1 in die bunten Löcher schießen. Pro Runde mindestens 15 Punkte, danach die Zeit ablaufen lassen. '
     'Alle sechs Level. Belohnung: ein Energieknoten im Spind des Vorraums.', 'Minispiele', True),
    ('Ballermann', 'bronze', 'Erziele die perfekte Wertung am Schießstand.', 'Kapitel 9, Waffenkammer.', 'Fünf Runden: rote Ziele treffen, blaue nicht. Plasmacutter oder Impulsgewehr. Belohnung: Energieknoten.', 'Minispiele', True),
    ('Nur nicht übermütig werden!', 'bronze', 'Überstehe die AA-Kanonen-Sequenz mit mindestens 50 % Schild.', 'Ende Kapitel 4.',
     'Große Brocken zuerst, Splitter ebenfalls. Gezielte Einzelschüsse statt Dauerfeuer (Überhitzung). Randasteroiden ignorieren. Helligkeit hochdrehen.', 'Minispiele', True),
    ('Runter von meinem Schiff!', 'bronze', 'Besiege den Slug-Boss.', 'Kapitel 8.', 'Mit der AA-Kanone auf die gelben Stellen der Tentakel schießen, geworfene Gegenstände abwehren. (Die offizielle Beschreibung ist fehlerhaft.)', 'Bosse', False),
    ('Schläger', 'bronze', 'Besiege den Slug-Boss mit mindestens 50 % Schild.', 'Kapitel 8.', 'Gleicher Kampf, aber Würfe konsequent abschießen. Vorher speichern.', 'Bosse', True),
    ('Exterminator', 'bronze', 'Töte den Leviathan.', 'Ende Kapitel 6.', 'Im Uhrzeigersinn um ihn laufen, gelbe Punkte an den Tentakeln beschießen; Kapseln ausweichen oder per Kinese ins Maul zurückwerfen.', 'Bosse', False),
    ('Hirnlose Beute', 'bronze', 'Besiege das kollektive Bewusstsein.', 'Kapitel 12.', 'Gelbe Stellen am Bauch beschießen, bis zwei übrig sind; gepackt die letzten beiden kopfüber schnell treffen.', 'Bosse', False),
    ('Bestialische Gewalt', 'bronze', 'Töte einen Brute.', 'Ab Kapitel 4.', 'Erster Brute nach dem Treffen mit Hammond. Einfrieren und auf den Rücken schießen.', 'Kampf', False),
    ('Fangen spielen', 'bronze', 'Fange mit Kinese eine Kapsel eines Brutes oder des Leviathans.', 'Leviathan- oder Brute-Kampf.', 'Eine einzige Kapsel mit Kinese fangen reicht.', 'Kampf', True),
    ('Gut gekickt', 'bronze', 'Entkomme zehnmal dem Griff eines Lurkers.', 'Lurker.', 'Dicht vor einen Lurker stellen, bis er springt, dann X hämmern.', 'Kampf', False),
    ('Schwere Masse', 'bronze', 'Zwinge fünf Gegner in ein Schwerkraftfeld.', 'Defekte Schwerkraftfelder (Luftströme).', 'Gegner davor mit Stase verlangsamen und hineinschieben – zählt auch, wenn sie selbst hineinlaufen.', 'Kampf', False),
    ('Scharfschütze', 'bronze', 'Trenne 20 Gliedmaßen ab.', 'Keine.', GLIED, 'Zähler', False),
    ('Chirurg', 'bronze', 'Trenne 500 Gliedmaßen ab.', 'Keine.', GLIED, 'Zähler', False),
    ('Schlachter', 'silber', 'Trenne 1.000 Gliedmaßen ab.', 'Keine.', GLIED + ' Zählt über alle Spielstände.', 'Zähler', False),
    ('Keine Bewegung!', 'bronze', 'Setze bei 50 Gegnern Stase ein.', 'Keine.', 'L1 + Viereck.', 'Zähler', False),
    ('Armstrong', 'bronze', 'Schleudere 50 Objekte mit Kinese.', 'Keine.', 'Kisten, Leichenteile usw. – jede Ballberührung beim Z-Ball zählt auch.', 'Zähler', False),
    ('Luftalarm', 'bronze', 'Mache über 100 Zero-G-Sprünge.', 'Schwerelose Bereiche.', 'L1 + Dreieck, am besten im gegnerfreien Z-Ball-Raum.', 'Zähler', False),
    ('Schläger (Nahkampf)', 'bronze', 'Töte 30 Gegner im Nahkampf.', 'Keine.', 'R1/R2. Auf Leicht und mit Stase einfacher – aber nicht zu viele gleichzeitig verlangsamen.', 'Zähler', False),
    ('Zeit zum Basteln', 'bronze', 'Töte 30 Gegner mit dem Plasmacutter.', 'Keine.', WAFFE, 'Waffen', False),
    ('Schnitter', 'bronze', 'Töte 30 Gegner mit dem Ripper.', 'Ripper.', WAFFE, 'Waffen', False),
    ('Auto-Feuer', 'bronze', 'Töte 30 Gegner mit dem Impulsgewehr.', 'Impulsgewehr.', WAFFE, 'Waffen', False),
    ('Spiel mit dem Feuer', 'bronze', 'Töte 30 Gegner mit dem Flammenwerfer.', 'Flammenwerfer.', WAFFE, 'Waffen', False),
    ('Körperkontakt', 'bronze', 'Töte 30 Gegner mit der Laserkanone.', 'Laserkanone.', WAFFE, 'Waffen', False),
    ('Treiber', 'bronze', 'Töte 30 Gegner mit der Energiekanone.', 'Energiekanone.', WAFFE, 'Waffen', False),
    ('Ausweider', 'bronze', 'Töte 30 Gegner mit der Strahlenkanone.', 'Strahlenkanone.', WAFFE, 'Waffen', False),
]
TR = [{'id': f'ds_{n:02d}', 'psn_id': None, 'name': a, 'stufe': b, 'gs': None, 'beschreibung': c, 'voraussetzung': d, 'tipp': e, 'kategorie': f, 'gruppe': 'haupt', 'verpassbar': v}
      for n, (a, b, c, d, e, f, v) in enumerate(T)]
z = {s: sum(1 for t in TR if t['stufe'] == s) for s in ('platin', 'gold', 'silber', 'bronze')}
assert z == {'platin': 1, 'gold': 3, 'silber': 4, 'bronze': 41}, z

ROADMAP = [
    {'titel': '1. Durchgang – Normal/Leicht', 'text': 'Story, alle Logs (150 nötig), Schemata, Energieknoten, Minispiele (Z-Ball, Schießstand, AA-Kanone, Slug mit 50 %), Peng-Schatz, Fangen spielen. '
     'Waffen kaufen und vor einem Guardian die Waffen-Kill-Trophäen farmen (separater Stand). Danach Neues Spiel+ auf DERSELBEN Schwierigkeit.'},
    {'titel': '2. Durchgang – Neues Spiel+', 'text': 'Alle Knoten weitersammeln und die Ausrüstung voll aufwerten („Absolutes Maximum“). Cheats für 2+5 Knoten einmal nutzen.'},
    {'titel': '3. Durchgang – Unmöglich', 'text': 'Neues Spiel auf „Unmöglich“, nur mit dem Plasmacutter – damit fallen „Genialer Techniker, Stufe 3“ und „Eine Waffe“ zusammen.'},
]
HINWEISE = ['49 Trophäen (1 Platin, 3 Gold, 4 Silber, 41 Bronze), komplett offline, keine verbuggten Trophäen. 8 sind verpassbar.',
            'Mindestens drei Durchgänge. „Unmöglich“ gibt es erst nach dem ersten Durchspielen.',
            'Die Trophäe „Schläger“ gibt es zweimal mit ähnlichem Text: einmal Slug-Boss mit 50 % Schild, einmal 30 Nahkampf-Kills (hier „Schläger (Nahkampf)“ genannt).']
json.dump({'spiel': 'deadspace', 'psn_suche': 'Dead Space', 'forum_url': FORUM, 'standard_version': 'ps3',
           'zusammenfassung': '49 Trophäen · 1 Platin · 3 Gold · 4 Silber · 41 Bronze · offline',
           'gruppen': [{'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'}], 'roadmap': ROADMAP, 'hinweise': HINWEISE, 'trophaeen': TR},
          open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

KNOTEN = {
    1: ['Bahn-Reparaturraum: rechte Wand auf der Eingangsseite.', 'Wartungs-Kontrollraum (Lager): hintere Wand, nach dem Öffnen der Lagertür mit der Datenplatine.'],
    2: ['Hauptlabor: im blauen Behälter an der Wand.', 'Bildgebende Diagnostik: verschlossener Raum gegenüber der Rampe im Untergeschoss.', 'Leichenhalle: rechts auf dem Boden im Raum des Kapitäns, nachdem das Glas zerbricht.'],
    3: ['Betankungskammer: Sackgasse nahe einer Treppe – mit der Gondel erreichbar.', 'Zentrifugen-Gang: linker Abzweig an der Gabelung.', 'Triebwerks-Laufsteg: Vorratsraum rechts.', 'Triebwerksraum: blauer Behälter auf der rechten Seite.'],
    4: ['Hauptatrium: kleiner Raum rechts, hinter der Tür, die der Brute durchbricht.', 'Schiffssysteme: lässt der Brute fallen, gegen den du hier kämpfst.', 'Computerraum der Bergbauverwaltung: gleich nach dem Betreten.'],
    5: ['Chemielabor: blauer Behälter zwischen zwei großen Reagenzröhren, linke Wand.', 'Kryolabor: blauer Behälter im Kontrollraum-Bereich.'],
    6: ['Luftfilterung: Kontrollraum im 2. Stock – durch die Flammen und mit dem Aufzug nach oben.', 'Östliche Zuchtkammer: lässt der Brute nach dem Kampf fallen.', 'Kühlraum, Ostgang: Wand links beim Betreten, nahe einem Speicherpunkt.'],
    7: ['Bergbau-Gang: blauer Behälter, linke Wand.', 'Gang zum Aufzug: blauer Behälter, rechte Wand.', 'Wartungslager: hintere Wand – der Raum, den Nicole öffnet, während du sie verteidigst.', 'Bergbau-Kontrolle: rechte Wand, nach dem Entriegeln vom Bergbau-Gang aus.'],
    8: ['Kommunikationsgang: blauer Behälter, linke Wand.', 'Luftschleuse Kommunikations-Array: blauer Behälter vor der schwerelosen Kammer.', 'ADS-Kanone 48: blauer Behälter rechts, bevor du auf den Slug-Boss schießt.'],
    9: ['Waffenkammer: an der Seite des Raums mit dem Schießstand (Exploder greifen hier an).', 'Waffenkammer: Belohnung für Stufe 5 am Schießstand.', 'Kasernen-Gänge: rechter Gang beim Betreten, nach der Krankenstation mit dem Laserarm.'],
    10: ['Messe 1. OG: Seitenwand mit dem angewachsenen Torso (greift aus der Nähe an).', 'Schlafblock B: Lagerraum nahe der Stelle, an der der Stase-Slasher von der Decke fällt.',
         'Zero-G-Basketball: Belohnung für Level 6 – im Spind des Vorraums.', 'Shuttle-Hangar der Führung: hinterlässt der Regenerator nach Flammenschaden; auf dem Laufsteg beim Hinausgehen aufheben.'],
    11: ['Frachtraum: rechte Seite, über den Eck-Laufsteg.', 'Kontrollraum B: Raum, in dem Isaac Nicole trifft.'],
    12: ['Schwerkraftanker-Kern: lässt der Dunkle Brute fallen, der nach der Rückkehr durch die Schwerkraftröhre erscheint.', 'Schwerkraftanker Operationen B: rechte Seite des Raums.', 'Nottunnel: links am Tunnelanfang.'],
}
SCHEMA = [(2, 'Flammenwerfer', 'Bahnstation: den Gang gegenüber der Bahn hinunter.'), (2, 'Impulsgewehr-Munition', 'Bildgebende Diagnostik: links nach der mittleren Rampe.'),
          (2, 'Linienbetrieb-Munition (Plasmacutter)', 'Notaufnahme-Gang A: im Knotenraum (Energieknoten nötig).'), (3, 'Flammenwerfer-Treibstoff', 'Maschinenwerkstatt: verschlossener Raum die Treppe hinunter.'),
          (3, 'Ripper', 'Betankungskammer: am Boden nahe einem Speicherpunkt gegenüber der Gondel.'), (3, 'Mittleres Medipack', 'Triebwerks-Gang: am Boden beim Eingang.'),
          (3, 'Ripper-Klingen', 'Triebwerks-Laufsteg: im Knotenraum an der verschlossenen unteren Tür.'), (4, 'Anzug Stufe 3', 'Hauptatrium: am Boden unter der hinteren Treppe vor der Tür zum Kapitänsdeck.'),
          (4, 'Laserkanone', 'Gang zu den Schiffssystemen: hinter dem Speicherpunkt.'), (4, 'Energiekanone', 'ADS-Untergang: am Boden neben dem Aufzugsausgang.'),
          (6, 'Energiekanonen-Energie', 'Setzlingsraum: erster kleiner Raum vom Gang (Hammond kauert vorne).'), (7, 'Anzug Stufe 4', 'Wartungslager: im selben Raum wie das SOS-Signal.'),
          (8, 'Mittlerer Luftkanister', 'Kommunikationskontrolle: linke Raumseite.'), (9, 'Großes Medipack', 'Krankenstation: links beim Laserarm – mit Stase oder Kinese holen.'),
          (10, 'Anzug Stufe 5', 'Umkleide vor dem Zero-G-Basketballfeld: am Boden.')]
KRAUM = [(2, 'Bildgebende Diagnostik', 'Links nach dem Betreten.'), (2, 'Notaufnahme-Gang A', 'Rechts, kurz nach dem Betreten.'), (3, 'Triebwerks-Laufsteg', 'Unteres Stockwerk, rechts der zuschlagenden Türen.'),
         (6, 'Gang zum Ostturm', 'Neben dem Spawner, rechte Wand im Gang des Erdgeschosses.'), (7, 'Mineralverarbeitung', 'Rechte Seite im schwerelosen Raum hinter dem Asteroidenloch.'), (10, 'Schlafblock C', 'Gleich rechts nach dem Betreten.')]
VERP = [('Z-Ball Level 6', 'Kapitel 10', 'Z-Baller'), ('Schießstand perfekt', 'Kapitel 9', 'Ballermann'), ('AA-Kanone mit ≥ 50 % Schild', 'Ende Kapitel 4', 'Nur nicht übermütig werden!'),
        ('Slug-Boss mit ≥ 50 % Schild', 'Kapitel 8', 'Schläger'), ('Kapsel mit Kinese fangen', 'Kapitel 6 (Leviathan) oder Brute', 'Fangen spielen'), ('Peng-Schatz', 'Kapitel 11', 'Es gibt immer Peng!'),
        ('150 Logs in einem Durchgang', 'alle Kapitel', 'Legendenerzähler'), ('Nur Plasmacutter benutzt', 'ganzer Durchgang', 'Eine Waffe')]
KAT = [
    {'id': 'knoten', 'name': 'Energieknoten', 'kurz': '◈', 'farbe': '#4fd3ff', 'trophaee': 'Absolutes Maximum', 'quelle': 'cheathappens.com (Dead Space 2008), übersetzt',
     'beschreibung': '36 Knoten in der Welt, dazu 10 für das Durchspielen. Für „Absolutes Maximum“ in mehreren Durchgängen sammeln.',
     'eintraege': [{'id': f'en_{k:02d}_{i}', 'name': f'Kapitel {k} – Knoten {i}', 'region': f'Kapitel {k}', 'ort': o, 'hinweis': ''} for k, l in KNOTEN.items() for i, o in enumerate(l, 1)]},
    {'id': 'schemata', 'name': 'Schemata', 'kurz': 'S', 'farbe': '#ffb347', 'trophaee': 'Händler', 'quelle': 'cheathappens.com, übersetzt', 'beschreibung': '15 Schemata – 8 reichen für die Trophäe; Waffen-Schemata für „Komplettes Arsenal“.',
     'eintraege': [{'id': f'sc_{i:02d}', 'name': f'Kapitel {k} – {n}', 'region': f'Kapitel {k}', 'ort': o, 'hinweis': ''} for i, (k, n, o) in enumerate(SCHEMA, 1)]},
    {'id': 'knotenraeume', 'name': 'Knotenräume', 'kurz': '▣', 'farbe': '#9ad0e0', 'trophaee': None, 'quelle': 'cheathappens.com, übersetzt', 'beschreibung': 'Verschlossene Räume, die einen Energieknoten kosten – lohnen sich vor allem im ersten Durchgang.',
     'eintraege': [{'id': f'kr_{i}', 'name': f'Kapitel {k} – {n}', 'region': f'Kapitel {k}', 'ort': o, 'hinweis': ''} for i, (k, n, o) in enumerate(KRAUM, 1)]},
    {'id': 'verpassbar', 'name': 'Verpassbares', 'kurz': '!', 'farbe': '#ff5c5c', 'trophaee': None, 'quelle': 'trophies.de', 'beschreibung': 'Alles, was nur an einer Stelle geht.',
     'eintraege': [{'id': f'vp_{i}', 'name': n, 'ort': o, 'hinweis': 'Trophäe: ' + t} for i, (n, o, t) in enumerate(VERP, 1)]},
    {'id': 'waffen', 'name': 'Waffen kaufen', 'kurz': 'W', 'farbe': '#c0c8d0', 'trophaee': 'Komplettes Arsenal', 'quelle': 'trophies.de', 'beschreibung': 'Zusammen 55.000 Credits.',
     'eintraege': [{'id': f'wf_{i}', 'name': n, 'ort': o, 'hinweis': ''} for i, (n, o) in enumerate([('Plasmacutter', 'Startwaffe'), ('Ripper', 'Schema Kapitel 3'), ('Impulsgewehr', 'Shop'),
                                                                                              ('Flammenwerfer', 'Schema Kapitel 2'), ('Laserkanone', 'Schema Kapitel 4'), ('Energiekanone', 'Schema Kapitel 4'), ('Strahlenkanone', 'Shop')], 1)]},
    {'id': 'zaehler', 'name': 'Zähler', 'kurz': '#', 'typ': 'zaehler', 'farbe': '#95a5a6', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Laufen über Durchgänge weiter (außer Logs).',
     'eintraege': [{'id': i, 'name': n, 'ziel': z, 'ort': t, 'hinweis': ''} for i, n, z, t in [
         ('z_logs', 'Logs (ein Durchgang)', 150, 'Geschichten- · Legendenerzähler'), ('z_glied', 'Abgetrennte Gliedmaßen', 1000, 'Scharfschütze · Chirurg · Schlachter'),
         ('z_stase', 'Stase auf Gegner', 50, 'Keine Bewegung!'), ('z_kinese', 'Kinese-Würfe', 50, 'Armstrong'), ('z_sprung', 'Zero-G-Sprünge', 100, 'Luftalarm'),
         ('z_nah', 'Nahkampf-Kills', 30, 'Schläger (Nahkampf)'), ('z_lurker', 'Lurker abgeschüttelt', 10, 'Gut gekickt'), ('z_grav', 'Gegner in Schwerkraftfeldern', 5, 'Schwere Masse'),
         ('z_safe', 'Gegenstände im Safe', 25, 'Hamster'), ('z_credits', 'Ausgegebene Credits', 200000, 'Lieblingskunde'), ('z_schema', 'Schemata', 8, 'Händler'),
         ('w_plasma', 'Kills Plasmacutter', 30, 'Zeit zum Basteln'), ('w_ripper', 'Kills Ripper', 30, 'Schnitter'), ('w_puls', 'Kills Impulsgewehr', 30, 'Auto-Feuer'),
         ('w_flamme', 'Kills Flammenwerfer', 30, 'Spiel mit dem Feuer'), ('w_laser', 'Kills Laserkanone', 30, 'Körperkontakt'), ('w_energie', 'Kills Energiekanone', 30, 'Treiber'),
         ('w_strahl', 'Kills Strahlenkanone', 30, 'Ausweider')]]},
]
json.dump({'spiel': 'deadspace', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

SPIEL = {
    'id': 'deadspace', 'titel': 'Dead Space', 'kurztitel': 'Dead Space', 'theme': 'deadspace', 'genre': 'Survival-Horror (Third Person)',
    'entwickler': 'EA Redwood Shores · Publisher Electronic Arts', 'release': '2008', 'plattformen': ['PS3', 'Xbox 360', 'PC'],
    'beschreibung': 'Der Ingenieur Isaac Clarke soll das verstummte Bergbauschiff USG Ishimura reparieren – und findet ein Schiff voller Necromorphs. Gliedmaßen abtrennen ist die einzige Chance.',
    'kennzahlen_liste': [['Trophäen', 49, '1 Platin · 3 Gold · 4 Silber · 41 Bronze'], ['Kapitel', 12], ['Energieknoten', 36, '+10 fürs Durchspielen'], ['Schemata', 15, '8 für Trophäe'], ['Durchgänge', 3, 'inkl. Unmöglich']],
    'hinweis': '„Absolutes Maximum“ braucht über 150 Energieknoten – den zweiten Durchgang als Neues Spiel+ auf DERSELBEN Schwierigkeit spielen.',
    'cover': {'steam_appid': 17470, 'igdb_suche': 'Dead Space (2008)'}, 'igdb_suche': 'Dead Space',
    'versionen': [{'id': 'ps3', 'name': 'PS3', 'info': '49 Trophäen inkl. Platin', 'art': 'platin'}, {'id': 'x360', 'name': 'Xbox 360', 'info': 'Erfolge', 'art': 'erfolge'},
                  {'id': 'pc', 'name': 'PC', 'info': 'Erfolge (Steam/EA)', 'art': 'erfolge'}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Platin-Leitfaden', 'kicker': 'Leitfaden', 'text': 'Deutscher Leitfaden mit Roadmap über drei Durchgänge und allen 49 Trophäen samt Voraussetzungen – Fortschritt aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Platin-Checkliste', 'kicker': 'Checkliste', 'text': '36 Energieknoten und 15 Schemata mit Fundort je Kapitel, Knotenräume, verpassbare Stellen, Waffen und 18 Zähler.', 'url': 'sammeln.html'},
    ],
    'links': [['Trophäen-Leitfaden (trophies.de)', FORUM], ['Fundorte Knoten & Schemata (cheathappens.com)', CH]],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), '· Checkliste', {k['id']: len(k['eintraege']) for k in KAT})
