"""Erzeugt die Inhalte für Dead Space 2 (PS3) – content/deadspace2.

Eigener deutscher Platin-Leitfaden nach trophies.de (Thema 53148) inkl. DLC „Severed“. Ergänzt um Tipps aus dem Trophy-Guide von
powerpyx.com, die Kapitel-Übersicht von criticalhits.com.br (Energieknoten, Knotenräume, Schemata, Halbleiter) und das
Dead-Space-Wiki (Peng-Schatz, Anzüge; CC BY-SA). Eigene Worte, ohne Gewähr.  Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib

HIER = pathlib.Path(__file__).resolve().parent
OUT = HIER.parent / 'content' / 'deadspace2'
OUT.mkdir(parents=True, exist_ok=True)
FORUM = 'https://www.trophies.de/forum/thema/53148-troph%C3%A4en-leitfaden-dead-space-2/'
PPX = 'https://www.powerpyx.com/guides/dead_space_2.html'
CH = 'https://criticalhits.com.br/detonados/dead-space-2-detonado/'
H, SV = 'haupt', 'severed'
NG = 'Kill-Zähler bleiben im Neuen Spiel+ erhalten – Verpasstes lässt sich im nächsten Durchgang nachholen (Kapitelauswahl gibt es nicht).'
AUTO = 'Automatisch im Spielverlauf.'

# (Name, Stufe, Beschreibung, Voraussetzung, Tipp, Kategorie, Gruppe, verpassbar, geheim)
T = [
    ('Die letzte Grenze', 'platin', 'Erhalte alle Trophäen von Dead Space 2.', 'Alle 50 Hauptspiel-Trophäen (ohne DLC).', 'Kommt automatisch mit der letzten Trophäe.', 'Platin', H, False, False),
    # Story / geheim
    ('Patient auf freiem Fuß', 'bronze', 'Kaufe im ersten Shop den ersten Anzug.', 'Kapitel 1.', 'Den CEC-Ingenieursanzug für 1.000 Credits kaufen.', 'Story', H, False, True),
    ('Entgleist', 'bronze', 'Überlebe die Bahnsequenz.', 'Story.', AUTO, 'Story', H, False, True),
    ('Ein kleiner Schritt', 'bronze', 'Durchquere den ersten schwerelosen Bereich.', 'Story.', AUTO, 'Story', H, False, True),
    ('Clevere Mädchen', 'bronze', 'Überlebe die erste Begegnung mit Stalkern.', 'Story.', AUTO, 'Story', H, False, True),
    ('Bitte keine Folter mehr', 'bronze', 'Schalte den Tormentor aus.', 'Story.', AUTO, 'Story', H, False, True),
    ('Die Reifeprüfung', 'bronze', 'Gewinne den Kampf in der Schule.', 'Story.', AUTO, 'Story', H, False, True),
    ('Action im Aufzug', 'bronze', 'Töte während der Aufzugsfahrt alle Tripods.', 'Kapitel 7.',
     'Alle erledigen, bevor sie fliehen – ein abgeschossener Arm reicht, dann stürzen sie ab. Einfachster Weg: Detonator-Minen, ein Treffer tötet jeden (mindestens 22 Minen, Detonator muss nicht aufgewertet sein). '
     'Alternativen: voll aufgewertetes Impulsgewehr mit Granaten, im zweiten Durchgang die Laserkanone (Sekundärfeuer auf den Boden) oder nach Hardcore die Ein-Schuss-Handfeuerwaffe auf „Leicht“. Vor dem Aufzug speichern.', 'Story', H, True, True),
    ('Abschaltung', 'bronze', 'Besiege die KI.', 'Story.', AUTO, 'Story', H, False, True),
    ('Aufgeladen', 'bronze', 'Löse das Rätsel der Solaranlage.', 'Story.', AUTO, 'Story', H, False, True),
    ('Hornissennest', 'bronze', 'Zerstöre das Tripod-Nest.', 'Story.', AUTO, 'Story', H, False, True),
    ('Operation!', 'bronze', 'Fange das Fragment mit der Ishimura ein.', 'Story.', AUTO, 'Story', H, False, True),
    ('Klopf, klopf', 'bronze', 'Überstehe die Fahrt auf dem Bohrer.', 'Story.', AUTO, 'Story', H, False, True),
    ('Ins Auge dich die Nadel sticht', 'bronze', 'Überlebe die Augenstichmaschine.', 'Story.', AUTO + ' Langsam bis in den grünen Bereich führen, dann ruhig halten.', 'Story', H, False, True),
    ('Das letzte Opfer', 'bronze', 'Zerstöre den Marker.', 'Story.', AUTO, 'Story', H, False, True),
    ('Mach uns ganz', 'bronze', 'Beende das Spiel auf beliebigem Schwierigkeitsgrad.', 'Ein Durchgang.', AUTO, 'Story', H, False, False),
    ('Auf der Flucht', 'gold', 'Entkomme aus der Anlage.', 'Story.', AUTO, 'Story', H, False, False),
    # Schwierigkeit
    ('Mission Impossible', 'gold', 'Beende das Spiel auf „Fanatiker“.', 'Ein Durchgang auf Fanatiker.', 'Wird NICHT durch einen Hardcore-Abschluss mit freigeschaltet – eigener Durchgang.', 'Schwierigkeit', H, False, False),
    ('Beinhart', 'gold', 'Beende das Spiel auf „Hardcore“.', 'Hardcore wird nach dem ersten Durchspielen frei; höchstens drei Speicherungen.',
     'Vorschlag für die drei Speicherungen: Kapitel 7 vor dem Tripod-Aufzug (oder schon Kapitel 6 vor dem Kerzenraum), Kapitel 11 vor der Bohrer-Fahrt, Kapitel 13 vor der Augenstichmaschine. '
     'Belohnung: die Handfeuerwaffe, die jeden Gegner mit einem Schuss tötet.', 'Schwierigkeit', H, False, False),
    # Sammeln
    ('Der Bibliothekar', 'bronze', 'Sammle 100 Logs.', 'Ein Durchgang.', 'Gesprächssequenzen zählen mit. Immer einen Energieknoten dabeihaben – in Knotenräumen liegen bis zu drei Logs. Kapitel 12 hat keine. Stand im Pausenmenü → Trophäen oder RIG-Datenbank.', 'Sammeln', H, True, False),
    ('Sammle Peng ein', 'silber', 'Finde den Peng-Schatz.', 'Kapitel 7.',
     'Großrechnerraum: Schalter einmal benutzen, in den linken Raum, die Schaltkreise so legen, dass alle blau leuchten – ein weiterer Schalter erscheint. Damit die Zugangsluke drehen und in den Raum dahinter kriechen; der Schatz steht hinten auf dem Boden (dort auch Energieknoten).', 'Sammeln', H, True, False),
    ('Der Elektriker', 'silber', 'Sammle 10 Halbleiterplatinen.', 'Mehrere Durchgänge oder Glitch.', 'Es gibt mehr als zehn. Halbleiter liegen meist in Knotenräumen. Endlos-Glitch in Kapitel 14 siehe Platin-Checkliste.', 'Sammeln', H, True, False),
    ('Der Mechaniker', 'silber', 'Sammle 10 Schaltpläne und löse sie im Shop ein.', 'Einlösen nicht vergessen.', 'Es gibt 25 Schaltpläne – Fundorte in der Platin-Checkliste.', 'Sammeln', H, True, False),
    ('Junge von Milo', 'bronze', 'Schieße der blauen Raumfahrer-Statue im Einkaufszentrum den Kopf ab.', 'Kapitel 3 (oder 6).', 'Statue „Lightspeed Boy“ links hinter dem Eingang des Einkaufszentrums – mit beliebiger Waffe.', 'Sammeln', H, True, False),
    ('Sieht toll aus', 'bronze', 'Kaufe den erweiterten Anzug.', 'Schaltplan Kapitel 11.', 'Der Schaltplan liegt in Kapitel 11 im Knotenraum (Energieknoten nötig).', 'Ausrüstung', H, True, False),
    ('Komplett ausgestattet', 'bronze', 'Werte RIG und Stase vollständig auf.', 'Viele Energieknoten.', 'Trick: speichern, Knoten aus anderen Waffen entfernen, in RIG und Stase stecken, danach Stand laden.', 'Ausrüstung', H, False, False),
    ('Die Waffe der Wahl', 'bronze', 'Werte eine Waffe vollständig auf.', 'Energieknoten.', 'Plasmacutter braucht am wenigsten (18 Knoten).', 'Ausrüstung', H, False, False),
    ('Bis an die Zähne bewaffnet', 'bronze', 'Habe vier Waffen gleichzeitig vollständig aufgewertet.', 'Viele Energieknoten.',
     'Knotenbedarf: Plasmacutter 18, Detonator 20, Impulsgewehr 22, Strahlenkanone 24, Flammenwerfer 24, Ripper 25, Energiekanone 25, Harpunengewehr 26, Laserkanone 26, Suchergewehr 27. '
     'Trick: speichern, Knoten aus RIG/Stase in die vierte Waffe umstecken, danach laden. Oder Endlos-Glitch in Kapitel 14.', 'Ausrüstung', H, False, False),
    ('Erste Hilfe', 'bronze', 'Nutze zehnmal Schnelle Heilung.', 'Keine.', 'Verletzt Kreis drücken.', 'Ausrüstung', H, False, False),
    ('Trampeltier', 'bronze', 'Zertrete zehn Container.', 'Keine.', 'Container mit vier weiß/grün leuchtenden LEDs auf dem Deckel.', 'Zähler', H, False, False),
    # Kampf/Zähler
    ('Staubsauger', 'bronze', 'Lass 20 Necromorphs ins All saugen, ohne selbst hinausgezogen zu werden.', 'Dekompressionsfenster.',
     'Gegner am Fenster sammeln und es zerschießen, rechtzeitig das rote Dreieck darüber treffen. Kapitel 7, großer Raum mit Sprengfallen: Stase und Sprengfässer am Fenster, dann aus dem Nebenraum schießen. ' + NG, 'Zähler', H, True, False),
    ('… Und unten bleiben!', 'bronze', 'Zertrete 25 kriechende Gegner.', 'Keine.', 'Erst die Beine abschießen, dann mit R2 zertreten. Stase hilft.', 'Zähler', H, False, False),
    ('Schnelldenker', 'bronze', 'Töte 30 Necromorphs mit Kinese-Objekten.', 'Keine.', 'Mit L1 anvisieren, Kreis aufnehmen, R1 schleudern – Stangen und Klingen eignen sich.', 'Zähler', H, False, False),
    ('Die Nanny', 'bronze', 'Töte 30 Crawler, ohne dass sie explodieren.', 'Crawler (ab „Spieleland“).', 'Nicht auf den gelben Körper zielen. Plasmacutter oder Energiekanone. ' + NG, 'Zähler', H, True, False),
    ('Eingefroren in der Zeit', 'bronze', 'Töte 50 Necromorphs, während sie in Stase sind.', 'Keine.', 'Stase (Dreieck) und sofort töten. ' + NG, 'Zähler', H, True, False),
    ('Schieß auf die Gliedmaßen!', 'bronze', 'Trenne 25 Gliedmaßen ab.', 'Keine.', 'Plasmacutter oder Strahlenkanone.', 'Zähler', H, False, False),
    ('Epische Verstümmelung', 'silber', 'Trenne 2.500 Gliedmaßen ab.', 'Über Durchgänge.', 'Nach dem Töten weiter auf die Leiche treten, bis nichts mehr abfällt.', 'Zähler', H, False, False),
    ('Alleskönner', 'bronze', 'Töte mit jeder Waffe einen Necromorph.', 'Alle 10 Waffen.', 'Plasmacutter, Strahlenkanone, Impulsgewehr, Harpunengewehr, Flammenwerfer, Suchergewehr, Detonator, Energiekanone, Laserkanone, Ripper. ' + NG, 'Waffen', H, True, False),
    ('Das ist eine Falle!', 'bronze', 'Töte 20 Gegner mit Detonator-Minen.', 'Detonator (Schaltplan Kapitel 5).', NG, 'Waffen', H, True, False),
    ('Flambierte Nekros', 'bronze', 'Töte 50 Gegner mit dem Flammenwerfer.', 'Flammenwerfer.', 'Ende Kapitel 12 beim Reparieren des Bohrers: Solange du nicht hochkletterst, kommen endlos Gegner in Zweier- bis Vierergruppen. ' + NG, 'Waffen', H, True, False),
    ('Mein Zauberstab', 'bronze', 'Töte sechs Gegner gleichzeitig mit dem Sekundärfeuer der Strahlenkanone.', 'Strahlenkanone (ab Kapitel 2).', 'Gegner sammeln lassen, mit Stase verlangsamen, Mine mitten hinein. Die Baby-Horden in Kapitel 3 eignen sich. Mehrere Versuche einplanen.', 'Waffen', H, True, False),
    ('Ein sauberer Schnitt', 'bronze', 'Trenne alle drei Tentakel eines Lurkers mit einem Primärschuss der Strahlenkanone ab.', 'Lurker (ab Kapitel 5).', 'Mit Stase verlangsamen, warten bis er nah ist und von der Seite schießen – nie von vorn.', 'Waffen', H, True, False),
    ('Schocktherapie', 'bronze', 'Spieße einen Gegner mit dem Harpunengewehr auf und töte drei weitere mit dem Sekundärfeuer.', 'Harpunengewehr (ab Kapitel 2).', 'Gute Stellen: Anfang Kapitel 3 und die Kapelle in Kapitel 4.', 'Waffen', H, True, False),
    ('Bis zum bitteren Ende', 'bronze', 'Nagle einen Gegner 17 m weit an Wand oder Decke.', 'Harpune oder Kinese-Spieß.',
     'Kapitel 4, Kirche: nach dem großen Tripod und den Kinderwellen rechts den langen Gang hoch; einen aus der Wand springenden Gegner über die ganze Gangbreite an die hintere Wand nageln. Stase hilft. (Alternativ Kapitel 2 an der Rolltreppe.)', 'Waffen', H, True, False),
    ('Der Rasenmähermann', 'bronze', 'Töte vier Gegner mit derselben Ripper-Klinge.', 'Ripper (Schaltplan Kapitel 5).', 'In der großen Halle von Kapitel 5 Primärfeuer halten und die Babys in die Klinge laufen lassen.', 'Waffen', H, True, False),
    ('Kuckuck!', 'bronze', 'Töte einen Stalker im Zoom-Modus des Suchergewehrs.', 'Suchergewehr (Schaltplan Kapitel 6).', 'Ersten Stalker mit Stase festhalten, Sekundärfeuer zum Zoomen, Primärfeuer auf den Kopf.', 'Waffen', H, True, False),
    ('Kaiserschnitt', 'bronze', 'Wirf einen Gegner mit dem Sekundärfeuer der Laserkanone um und töte ihn mit dem Primärfeuer, bevor er aufsteht.', 'Laserkanone (Schaltplan Kapitel 7, Knotenraum).', 'Stase hilft.', 'Waffen', H, True, False),
    ('Schmecke deine eigene Medizin', 'bronze', 'Spieße einen lebenden Slasher mit einem Slasher-Arm auf.', 'Kinese.', 'Arm abtrennen, mit Kinese auf einen Slasher werfen – er muss an der Wand hängen bleiben. Stase hilft.', 'Kampf', H, True, False),
    ('Spieß im All', 'bronze', 'Nagle einen Gegner an ein Dekompressionsfenster, sodass es birst.', 'Kapitel 3+.', 'Mit Harpune oder Kinese-Spieß – vorher auf das rote Dreieck über dem Fenster achten, sonst stirbst du.', 'Kampf', H, True, False),
    ('Auch du, Brutus?', 'bronze', 'Töte einen Brute, ohne Schaden zu nehmen.', 'Brute (z. B. Kapitel 6).', 'Auf „Leicht“: per Kinese einen Stase-Behälter auf ihn werfen, Arm an den gelben Schultern abschießen, Säulen als Deckung.', 'Kampf', H, True, False),
    ('Bumerang', 'bronze', 'Töte eine Zyste mit ihrer eigenen Mine.', 'Zysten (ab Kapitel 6).', 'Mine per Kinese fangen und zurückwerfen; Stase gibt mehr Zeit.', 'Kampf', H, True, False),
    # Severed
    ('Der Verrat', 'silber', 'Schließe Kapitel 1 von „Severed“ ab.', 'DLC „Severed“.', AUTO, 'Severed', SV, False, False),
    ('Das Opfer', 'silber', 'Schließe Kapitel 2 von „Severed“ ab.', 'Severed.', 'Kommt nach dem Abspann.', 'Severed', SV, False, False),
    ('Der Veteran', 'silber', 'Schließe „Severed“ auf „Fanatiker“ ab.', 'Severed.', 'Kein Neues Spiel+. Nach Hardcore im Hauptspiel ist der Peng-Handschuh schon im ersten Shop nutzbar.', 'Severed', SV, False, False),
    ('Schiffsgestalt', 'silber', 'Zerstöre das Raumshuttle innerhalb von 30 Sekunden.', 'Ende Kapitel 1.', 'Sprengcontainer per Kinese – zwei liegen nah, weitere am Apparat an der Wand. Auf Fanatiker reichen drei gute Treffer.', 'Severed', SV, True, False),
    ('Fleischwolf', 'bronze', 'Lass einen Gegner im Häcksler sterben.', 'Anfang Kapitel 1.', 'Mit Stase lähmen und in die Häckslermaschine schieben.', 'Severed', SV, True, False),
    ('Der Größte', 'bronze', 'Verteidige die Steinbruch-Plattform, bis sich die Tür öffnet.', 'Kapitel 1.', 'Direkt nach dem Häckslerraum – die Plattform nicht verlassen.', 'Severed', SV, True, False),
    ('Rache für Alamo', 'bronze', 'Töte in der letzten Kampfsequenz von Kapitel 2 mindestens 16 Gegner.', 'Kapitel 2.', 'Die Sequenz endet mit dem vierten zerstörten Türverschluss – erst die Gegner erledigen.', 'Severed', SV, True, False),
    ('Peng mich nochmal', 'bronze', 'Finde den Peng-Schatz in „Severed“.', 'Kapitel 2.', 'Im Heizungsraum nahe dem ersten Wartungszugang, durch den Isaac aus dem Titan-Krankenhaus floh.', 'Severed', SV, True, False),
]
TR = []
for n, (a, b, c, d, e, f, g, v, geh) in enumerate(T):
    t = {'id': f'd2_{n:02d}', 'psn_id': None, 'name': a, 'stufe': b, 'gs': None, 'beschreibung': c, 'voraussetzung': d, 'tipp': e, 'kategorie': f, 'gruppe': g, 'verpassbar': v}
    if geh:
        t['geheim'] = True
    TR.append(t)
hz = {s: sum(1 for t in TR if t['stufe'] == s and t['gruppe'] == H) for s in ('platin', 'gold', 'silber', 'bronze')}
assert hz == {'platin': 1, 'gold': 3, 'silber': 4, 'bronze': 43}, hz
assert sum(1 for t in TR if t['gruppe'] == SV) == 8

ROADMAP = [
    {'titel': '1. Durchgang – Fanatiker', 'text': 'Story auf „Fanatiker“ (eigene Trophäe!). Logs (100), Schaltpläne, Peng, Lightspeed-Statue und möglichst viele Kampf-Trophäen mitnehmen. Immer einen Energieknoten für Knotenräume behalten. Vintage-Anzug gibt 10 % Rabatt.'},
    {'titel': '2. Durchgang – Hardcore', 'text': 'Neues Spiel auf Hardcore, höchstens drei Speicherungen (Kapitel 7, 11, 13). Belohnung: Ein-Schuss-Waffe für Aufräumarbeiten.'},
    {'titel': '3. Durchgang – Neues Spiel+', 'text': 'Restliche Waffen-/Kampf-Trophäen, Aufwertungen (Endlos-Glitch Kapitel 14) und Halbleiter. Kill-Zähler laufen weiter.'},
    {'titel': '4. DLC „Severed“', 'text': 'Ein Durchgang auf Fanatiker reicht; die verpassbaren Stellen stehen bei den Trophäen.'},
]
HINWEISE = ['51 Trophäen (1 Platin, 3 Gold, 4 Silber, 43 Bronze), offline. DLC „Severed“: 8 weitere (nur internationale Version).',
            'Doppel-Platin möglich: Die internationale und die deutsche PS3-Version haben getrennte Trophäenlisten – beide lassen sich platinieren (Spielstände sind nicht austauschbar).',
            '24 Trophäen gelten als verpassbar – Kill-Zähler laufen im Neuen Spiel+ weiter. Es gibt keine Kapitelauswahl.',
            'Auf alles am Boden treten (R2): Munition, Medizin und Credits. Ingame-Trophäenliste (Start → Trophäen) zeigt Fortschritte.']
json.dump({'spiel': 'deadspace2', 'psn_suche': 'Dead Space 2', 'forum_url': FORUM, 'standard_version': 'ps3',
           'zusammenfassung': '51 Trophäen · 1 Platin · 3 Gold · 4 Silber · 43 Bronze · dazu 8 DLC-Trophäen · offline',
           'gruppen': [{'id': H, 'name': 'Hauptspiel', 'psn': 'default'}, {'id': SV, 'name': 'DLC: Severed', 'psn': '001'}],
           'roadmap': ROADMAP, 'hinweise': HINWEISE, 'trophaeen': TR}, open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

KNOTEN = {
    1: ['Empfangstheke des Krankenhauses.', 'Leichenhalle, wo die Puker zum ersten Mal auftauchen.', 'Tisch gegenüber dem Tisch mit den Partyballons.', 'Nahe dem Speicherpunkt.', 'Vakuumraum zwischen Shop und Bossraum.'],
    2: ['Gang nach dem Speicherpunkt, vor der Knotentür.'],
    3: ['Ecke des Lagerbereichs am Anfang.', 'Ende des Gangs hinter dem Speicherpunkt.', 'Raum in der Ecke unter der Kontrollkabine der Müllpresse.', 'Links beim Verlassen des Batterie-Aufzugs.'],
    4: ['Lesesaal neben dem Geschenkeladen.', 'Balkon bei der Leiche in der Stalker-Arena (nach dem Kampf).', 'Verwaltungsbüro nach dem Wartungstunnel und der zuschlagenden Tür.'],
    5: ['Raum des Gravitationsmoduls neben dem Hack-Panel.', 'Büro der Kirchenleitung mit Speicherpunkt.'],
    6: ['In einem der Schlafsäle nahe dem Start.', 'Neben dem Speicherpunkt.', 'In einem Spind im großen Containerraum mit den Stalkern.', 'Nahe dem Eingang des Kinderbekleidungsladens.', 'In der Rakete beim Karussell auf dem Spielplatz.'],
    7: ['Abgesenkter Bereich der Kapsel.', 'Neben dem Getränkeautomaten beim Shop.', 'Gang nahe der Werkbank.', 'Peng-Raum hinter dem Großrechner (meist 2 Knoten).'],
    8: ['Dunkler, zerstörter Gang nach Speicherpunkt und Shop.', 'Knotenraum: erster von zwei Knoten.', 'Knotenraum: zweiter Knoten.', 'Operationszentrum, wo die Marker-Halluzination stattfindet.', 'Kontrollraum, in dem vorher Langford und Stross waren.'],
    9: ['Ausblas-Raum nach dem Parasiten-Kampf.', 'Links beim Betreten des Stalker-Raums von der Bahn aus.'],
    10: ['Toilette nahe der Flug-Lounge.', 'Ende der Bahnstrecke, wo die zwei Brutes erscheinen.', 'Ende des Gangs nach dem Dekontaminationsraum.', 'UV-Raum im Medlab neben dem Stase-Paket.',
         'Monitorraum mit Nicoles Nachricht in Schleife.', 'Raum neben dem Aufzug in den Stase-Buchten.', 'Schwereloser Gang auf den Bahnschienen mit den Lurkern.'],
    11: ['Grüne Kiste auf der anderen Seite des Abgrunds.', 'Nahe dem Ausgang der Bergbauplattform zum Lager.', 'Rand der schwerelosen Zone.', 'Obere Bergbauplattform nach der schwerelosen Zone.', 'Gegenüber am großen Aufzug, vor dem Aufstieg.'],
    12: ['Hinter dem stehenden Bohrer, bevor du einsteigst.'],
    13: ['Oberer Gang vor der Tür zu Ellie.', 'Zerstörter Gang nahe der Absturzstelle.', 'Stalker-Raum mit der Batterie an der Decke.', 'Laborabteil in der Laserzentrifuge.'],
    14: ['Direkt nach der gehackten Tür rechts.', 'Hinterer Gang, der ein Sicherheits-RIG zum Öffnen braucht.', 'Neben der verschlossenen Tür im dritten Gang (erster von zwei).', 'Dieselbe Stelle (zweiter Knoten).', 'Raum nach dem Knotenschloss in der Strahlungsisolation.'],
}
SCHEMA = [(1, 'Elite-Ingenieursanzug', 'Nur im Neuen Spiel+.'), (2, 'Energieknoten', 'Im Knotenraum am Gang mit dem ersten Speicherpunkt.'), (2, 'Stase-Paket', 'Auf der leeren Bahnplattform.'),
          (3, 'Impulsgewehr', 'Im Regal des Lagerraums.'), (3, 'Harpunen-Speere', 'Neben dem Sofa am Aussichtsfenster des Platzes.'), (4, 'Sicherheitsanzug', 'Im Lagerraum neben der Luke.'),
          (5, 'Ripper', 'Am Rand des Gravitationsgenerator-Raums, unteres Stockwerk.'), (5, 'Mittleres Medipack', 'Wo im Shunt die Schwerkraft wieder eingeschaltet wird.'),
          (5, 'Strahlenkanonen-Munition', 'Im Lagerraum hinter einer Unitologen-Statue.'), (5, 'Detonator', 'Im Raum mit dem Speicherpunkt.'),
          (6, 'Suchergewehr', 'Auf dem Balkon gegenüber der Wäscherei.'), (6, 'Impulsgewehr-Munition', 'Nahe der Lightspeed-Boy-Statue.'), (6, 'Flammenwerfer', 'Im letzten Klassenzimmer vor dem Spielplatz.'),
          (6, 'Elite-Vintage-Anzug', 'Neben der Raumanzug-Statue – nur im Neuen Spiel+.'), (7, 'Ripper-Klingen', 'Am Rand des abgesenkten Kapselbereichs.'),
          (7, 'Energiekanone', 'In einem Schrank am oberen Ende des Kapsel-Aufstiegs.'), (7, 'Laserkanone', 'Hinter einer Knotentür (Energieknoten nötig).'),
          (8, 'Vintage-Anzug', 'Im Knotenraum.'), (8, 'Detonator-Minen', 'Im Raum mit der Werkbank.'), (8, 'Großes Medipack', 'Im Speicherraum am Kapitelende.'),
          (9, 'Flammenwerfer-Treibstoff', 'Im Ausblas-Raum nach dem Parasiten-Kampf.'), (9, 'Suchergewehr-Munition', 'Hinter dem Guardian am Ausgang.'),
          (10, 'Energiekanonen-Energie', 'In der Zentrifuge (schwerelos).'), (11, 'Laserkanonen-Energie', 'Am Fuß der Luftröhre zu den Minen.'), (11, 'Erweiterter Anzug', 'Im Knotenraum – Trophäe „Sieht toll aus“.')]
assert len(SCHEMA) == 25
KRAUM = [(2, 'Gang mit dem ersten Speicherpunkt'), (3, 'Nach dem schwerelosen Müllzugang, nahe der Batterie'), (6, 'Gang voller Zysten'), (6, 'Ende desselben Gangs, nahe der Werkbank'),
         (7, 'Balkon über dem Raum von Wachmann Phillips, vor dem Luftschacht'), (8, 'Erste Hälfte des Operationszentrums, hinter dem zerstörten Gang'), (10, 'Stase-Buchten im Medlab, neben der Werkbank'),
         (11, 'Raum nach der oberen Bergbauplattform, vor dem Treffen mit Stross'), (13, 'Werkbank im Regierungssektor (löst einen Kampf aus)'), (14, 'Raum nach der schwerelosen Zone – Endlos-Glitch!')]
HALB = [(1, 'Nach dem Brute-Kampf (im Shop verkaufen).'), (8, 'Auf der Kurve des Laufstegs zum Ladebereich – nach oben und hinter dich schauen.'), (9, 'Im Schacht des Ausblas-Raums.'),
        (9, 'Hinter dem Guardian am Ausgang (mit Stase und Explosivem).'), (14, 'Belohnung für den Lobber in der schwerelosen Zone – nur wenn du kämpfst.'),
        (14, 'Endlos-Glitch: Knotenraum vor dem letzten Speicherpunkt öffnen, speichern, beenden, laden – Knoten und Halbleiter erscheinen neu.')]
LOGS = {1: 5, 2: 3, 3: 4, 4: 4, 5: 2, 6: 3, 7: 3, 8: 2, 9: 3, 10: 5, 11: 3, 13: 7, 14: 2, 15: 1}
WAFFEN = ['Plasmacutter', 'Strahlenkanone', 'Impulsgewehr', 'Harpunengewehr', 'Flammenwerfer', 'Suchergewehr', 'Detonator', 'Energiekanone', 'Laserkanone', 'Ripper']
VERP = [('Lightspeed-Boy-Statue', 'Kapitel 3 (oder 6)', 'Junge von Milo'), ('Peng-Schatz', 'Kapitel 7', 'Sammle Peng ein'), ('Tripods im Aufzug', 'Kapitel 7', 'Action im Aufzug'),
        ('Erweiterter Anzug (Schaltplan)', 'Kapitel 11, Knotenraum', 'Sieht toll aus'), ('100 Logs', 'ein Durchgang', 'Der Bibliothekar'),
        ('Severed: Häcksler', 'Kapitel 1', 'Fleischwolf'), ('Severed: Steinbruch-Plattform', 'Kapitel 1', 'Der Größte'), ('Severed: Shuttle in 30 s', 'Ende Kapitel 1', 'Schiffsgestalt'),
        ('Severed: 16 Kills am Tor', 'Kapitel 2', 'Rache für Alamo'), ('Severed: Peng', 'Kapitel 2', 'Peng mich nochmal')]
KAT = [
    {'id': 'knoten', 'name': 'Energieknoten', 'kurz': '◈', 'farbe': '#4fd3ff', 'trophaee': 'Komplett ausgestattet · Bis an die Zähne bewaffnet', 'quelle': 'criticalhits.com.br, übersetzt',
     'beschreibung': 'Freie Knoten je Kapitel. Immer einen für Knotenräume behalten.',
     'eintraege': [{'id': f'en_{k:02d}_{i}', 'name': f'Kapitel {k} – Knoten {i}', 'region': f'Kapitel {k}', 'ort': o, 'hinweis': ''} for k, l in KNOTEN.items() for i, o in enumerate(l, 1)]},
    {'id': 'schaltplaene', 'name': 'Schaltpläne', 'kurz': 'S', 'farbe': '#ffb347', 'trophaee': 'Der Mechaniker', 'quelle': 'powerpyx.com / criticalhits.com.br', 'beschreibung': '25 Schaltpläne – 10 einlösen reicht.',
     'eintraege': [{'id': f'sp_{i:02d}', 'name': f'Kapitel {k} – {n}', 'region': f'Kapitel {k}', 'ort': o, 'hinweis': ''} for i, (k, n, o) in enumerate(SCHEMA, 1)]},
    {'id': 'knotenraeume', 'name': 'Knotenräume', 'kurz': '▣', 'farbe': '#9ad0e0', 'trophaee': None, 'quelle': 'criticalhits.com.br', 'beschreibung': 'Kosten einen Knoten – enthalten oft Logs, Knoten, Halbleiter oder Schaltpläne.',
     'eintraege': [{'id': f'kr_{i:02d}', 'name': f'Kapitel {k}', 'region': f'Kapitel {k}', 'ort': o, 'hinweis': ''} for i, (k, o) in enumerate(KRAUM, 1)]},
    {'id': 'halbleiter', 'name': 'Halbleiter', 'kurz': '◆', 'farbe': '#e0c04f', 'trophaee': 'Der Elektriker', 'quelle': 'criticalhits.com.br / powerpyx.com', 'beschreibung': 'Bekannte feste Fundorte; weitere liegen in Knotenräumen.',
     'eintraege': [{'id': f'hl_{i}', 'name': f'Kapitel {k}', 'region': f'Kapitel {k}', 'ort': o, 'hinweis': ''} for i, (k, o) in enumerate(HALB, 1)]},
    {'id': 'logs', 'name': 'Logs je Kapitel', 'kurz': 'L', 'typ': 'zaehler', 'farbe': '#7fe08a', 'trophaee': 'Der Bibliothekar', 'quelle': 'powerpyx.com', 'beschreibung': '47 aufhebbare Logs; Gespräche zählen zusätzlich bis 100.',
     'eintraege': [{'id': f'lg_{k:02d}', 'name': f'Kapitel {k}', 'ziel': n, 'ort': 'Aufhebbare Logs', 'hinweis': ''} for k, n in LOGS.items()]},
    {'id': 'verpassbar', 'name': 'Verpassbares', 'kurz': '!', 'farbe': '#ff5c5c', 'trophaee': None, 'quelle': 'trophies.de', 'beschreibung': 'Stellen, die nur einmal vorkommen.',
     'eintraege': [{'id': f'vp_{i}', 'name': n, 'ort': o, 'hinweis': 'Trophäe: ' + t} for i, (n, o, t) in enumerate(VERP, 1)]},
    {'id': 'waffen', 'name': 'Ein Kill je Waffe', 'kurz': 'W', 'farbe': '#c0c8d0', 'trophaee': 'Alleskönner', 'quelle': 'trophies.de', 'beschreibung': 'Mit jeder der zehn Waffen einen Necromorph töten.',
     'eintraege': [{'id': f'wf_{i}', 'name': n, 'ort': '1 Kill', 'hinweis': ''} for i, n in enumerate(WAFFEN, 1)]},
    {'id': 'zaehler', 'name': 'Zähler', 'kurz': '#', 'typ': 'zaehler', 'farbe': '#95a5a6', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Laufen im Neuen Spiel+ weiter.',
     'eintraege': [{'id': i, 'name': n, 'ziel': z, 'ort': t, 'hinweis': ''} for i, n, z, t in [
         ('z_glied', 'Abgetrennte Gliedmaßen', 2500, 'Schieß auf die Gliedmaßen! · Epische Verstümmelung'), ('z_logs', 'Logs (ein Durchgang)', 100, 'Der Bibliothekar'),
         ('z_schema', 'Eingelöste Schaltpläne', 10, 'Der Mechaniker'), ('z_halb', 'Halbleiter', 10, 'Der Elektriker'), ('z_cont', 'Zertretene Container', 10, 'Trampeltier'),
         ('z_all', 'Ins All gesaugt', 20, 'Staubsauger'), ('z_kriech', 'Kriechende Gegner zertreten', 25, '… Und unten bleiben!'), ('z_kinese', 'Kinese-Kills', 30, 'Schnelldenker'),
         ('z_crawler', 'Crawler ohne Explosion', 30, 'Die Nanny'), ('z_stase', 'Kills in Stase', 50, 'Eingefroren in der Zeit'), ('z_heal', 'Schnelle Heilung', 10, 'Erste Hilfe'),
         ('z_minen', 'Detonator-Kills', 20, 'Das ist eine Falle!'), ('z_flamme', 'Flammenwerfer-Kills', 50, 'Flambierte Nekros')]]},
]
json.dump({'spiel': 'deadspace2', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
nk = sum(len(l) for l in KNOTEN.values())
SPIEL = {
    'id': 'deadspace2', 'titel': 'Dead Space 2', 'kurztitel': 'Dead Space 2', 'theme': 'deadspace2', 'genre': 'Survival-Horror (Third Person)',
    'entwickler': 'Visceral Games · Publisher Electronic Arts', 'release': '2011', 'plattformen': ['PS3', 'Xbox 360', 'PC'],
    'beschreibung': 'Drei Jahre nach der Ishimura erwacht Isaac Clarke auf der Raumstation „Sprawl“ auf Titan – mitten in einem neuen Necromorph-Ausbruch und verfolgt von Visionen von Nicole und dem Marker.',
    'kennzahlen_liste': [['Trophäen', 51, '1 Platin · 3 Gold · 4 Silber · 43 Bronze'], ['Platin', 2, 'INT + DE möglich'], ['DLC-Trophäen', 8, 'Severed (INT)'], ['Kapitel', 15], ['Schaltpläne', 25, '10 für Trophäe']],
    'hinweis': 'Doppel-Platin über die internationale und die deutsche PS3-Version möglich. „Fanatiker“ und „Hardcore“ sind zwei getrennte Trophäen – Hardcore schaltet Fanatiker NICHT mit frei. Auf Hardcore darfst du nur dreimal speichern.',
    'cover': {'steam_appid': 47780, 'igdb_suche': 'Dead Space 2'}, 'igdb_suche': 'Dead Space 2',
    'versionen': [{'id': 'ps3', 'name': 'PS3 (international)', 'info': '51 Trophäen inkl. Platin + 8 DLC (Severed)', 'art': 'platin'},
                  {'id': 'ps3de', 'name': 'PS3 (deutsche Version)', 'info': 'Eigene Trophäenliste – 51 Trophäen inkl. Platin, kein DLC', 'art': 'platin'}, {'id': 'x360', 'name': 'Xbox 360', 'info': 'Erfolge', 'art': 'erfolge'},
                  {'id': 'pc', 'name': 'PC', 'info': 'Erfolge (Steam/EA)', 'art': 'erfolge'}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Platin-Leitfaden', 'kicker': 'Leitfaden', 'text': 'Deutscher Leitfaden mit Roadmap (Fanatiker, Hardcore, NG+) und allen 51 Hauptspiel- plus 8 Severed-Trophäen samt Voraussetzungen – Fortschritt aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Platin-Checkliste', 'kicker': 'Checkliste', 'text': f'{nk} Energieknoten, 25 Schaltpläne, Knotenräume, Halbleiter mit Endlos-Glitch, Logs je Kapitel, Verpassbares und 13 Zähler.', 'url': 'sammeln.html'},
    ],
    'links': [['Trophäen-Leitfaden (trophies.de)', FORUM], ['Trophy Guide (powerpyx.com)', PPX], ['Kapitel-Übersicht (criticalhits.com.br)', CH]],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), '· Checkliste', {k['id']: len(k['eintraege']) for k in KAT})
