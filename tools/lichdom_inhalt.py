"""Erzeugt die Inhalte für Lichdom: Battlemage (content/lichdom).

Eigener deutscher 100-%-Platin-Leitfaden. Trophäennamen englisch (wie auf der PS4), alles andere auf Deutsch.
Grundlagen (eigene Worte): Trophäenliste trophies.de, Trophy-Guide playstationtrophies.org, Steam-Erfolgsleitfaden
(ID 2836147336), Patch-Notizen 1.2 von Xaviant (Schwierigkeitsgrade Casual/Explorer/Battlemage/Badass).
Alles ohne Gewähr. Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib

HIER = pathlib.Path(__file__).resolve().parent
OUT = HIER.parent / 'content' / 'lichdom'
OUT.mkdir(parents=True, exist_ok=True)
FORUM = 'https://www.trophies.de/forum/thema/132744-troph%C3%A4en-leitfaden-lichdom-battlemage/'

BADASS_TIPP = ('Schwierigkeit jederzeit im Pausenmenü umstellbar – kurz vor dem Boss auf „Badass“ stellen (mit „Übernehmen“ bestätigen) '
               'und danach wieder zurück. Badass schaltet auch die Battlemage- und die normale Boss-Trophäe frei.')
BOSS_WDH = 'Bosse lassen sich wiederholen: per Schnellreise zur letzten Reliquie (Checkpoint) vor dem Boss und den Bossraum erneut betreten.'
SIGIL_TIPP = ('Grind-Trophäe. Jede Siegelstufe hat ein eigenes Ziel (im Menü beim Siegel ablesen): Gegner töten, Gegner „überkillen“ '
              '(mehr Schaden als nötig) oder eine Menge Schaden verursachen. Jeder Effekt des Siegels zählt – auch Kontrolle und Meisterschaft.\n'
              'Bester Ort: Zasad-Außenbezirke (Zasad Outskirts). Neben der Schnellreise-Reliquie steht ein kleines Gebäude als Engpass. '
              'Fliegende bzw. teleportierende Beschwörer am Leben lassen – sie rufen ständig neue Skelette, die du als Futter nutzt.\n'
              'Immer drei Siegel gleichzeitig ausgerüstet leveln und NICHT auf „Badass“ spielen: Dort fallen nicht fokussierte Siegel beim Abwählen auf Stufe 1 zurück.')

# (Name, Stufe, deutsche Beschreibung, Voraussetzung, Tipp, Kategorie)
T = [
    ('I am the Battlemage', 'platin', 'Schalte alle Trophäen von Lichdom: Battlemage frei.', 'Alle 39 anderen Trophäen.',
     'Kommt automatisch nach der letzten Trophäe – meist einem Siegel- oder Crafting-Grind.', 'Platin'),
    # Siegel
    ('Pyrosmith', 'bronze', 'Bringe dein Feuer-Siegel auf Stufe 16.', 'Feuer-Siegel freigeschaltet (früh in der Story).', SIGIL_TIPP, 'Siegel'),
    ('Cryosmith', 'bronze', 'Bringe dein Eis-Siegel auf Stufe 16.', 'Eis-Siegel – dein erstes wählbares Siegel an der ersten Reliquie.', SIGIL_TIPP, 'Siegel'),
    ('Electrosmith', 'bronze', 'Bringe dein Blitz-Siegel auf Stufe 16.', 'Blitz-Siegel im Story-Verlauf an einer Reliquie freigeschaltet.', SIGIL_TIPP, 'Siegel'),
    ('Plaguesmith', 'bronze', 'Bringe dein Verderbnis-Siegel auf Stufe 16.', 'Verderbnis-Siegel (Corruption) im Story-Verlauf freigeschaltet.', SIGIL_TIPP, 'Siegel'),
    ('Corpsesmith', 'bronze', 'Bringe dein Nekromantie-Siegel auf Stufe 16.', 'Nekromantie-Siegel im Story-Verlauf freigeschaltet.', SIGIL_TIPP, 'Siegel'),
    ('Psychosmith', 'bronze', 'Bringe dein Wahn-Siegel auf Stufe 16.', 'Wahn-Siegel (Delirium) im Story-Verlauf freigeschaltet.', SIGIL_TIPP, 'Siegel'),
    ('Forcesmith', 'bronze', 'Bringe dein Kinese-Siegel auf Stufe 16.', 'Kinese-Siegel (Kinesis) im Story-Verlauf freigeschaltet.', SIGIL_TIPP, 'Siegel'),
    ('Phasesmith', 'bronze', 'Bringe dein Phasen-Siegel auf Stufe 16.', 'Phasen-Siegel (Phase) im Story-Verlauf freigeschaltet.', SIGIL_TIPP, 'Siegel'),
    # Story
    ('Apprentice', 'bronze', 'Wähle dein erstes Siegel.', 'Keine – erste Reliquie im Prolog.',
     'Story. Nach dem Feuer-Flächenzauber-Tutorial erreichst du die erste Reliquie und wählst Eis – direkt vor dem ersten Mini-Boss.', 'Story'),
    ('The First of Many', 'bronze', 'Rogiro und seine untote Bestie sind Geschichte.', 'Ende von Old Drivasser.',
     'Story. Erster richtiger Boss. Tipps siehe „The First of Many (Badass)“.', 'Story'),
    ('Under the Rocks', 'bronze', 'Enthülle die Geheimnisse des Maelstroms.', 'Frostclaw im Maelstrom besiegt.',
     'Story. Sollte an der Reliquie direkt nach dem Frostclaw-Kampf kommen. Bekannter Fehler: Kommt sie nicht, per Schnellreise zurück in den Maelstrom, '
     'Frostclaw erneut besiegen und die Reliquie danach wieder benutzen.', 'Story'),
    ('Get the Water Flowing', 'bronze', 'Stelle die Wasserquelle von Zasad wieder her.', 'Wüstengebiet Zasad erreicht.',
     'Story. In Zasad in das verzierte Gebäude hinab in den Untergrund – dort wartet ein Bosskampf und eine Reliquie, die den Wasserfluss blockiert.', 'Story'),
    ('Sacrifice', 'bronze', 'Bringe in Zasad ein Opfer.', 'Ende des Zasad-Kapitels.',
     'Story. Kommt direkt nach dem Boss am Ende von Zasad, während oder kurz nach der Zwischensequenz.', 'Story'),
    ('Bitter Victory', 'bronze', 'Kehre aus dem Grab zurück.', 'Hediras am Ende von Soddentrod.',
     'Story. Kommt nach dem Kapitel auf „Sacrifice“ bzw. am Ende von Soddentrod. Tipps zum Boss siehe „Bitter Victory (Badass)“.', 'Story'),
    ('Into the Darkness', 'bronze', 'Schließe das Kapitel Soddentrod ab.', 'Soddentrod durchgespielt.',
     'Story. Kommt zusammen mit „Bitter Victory“ am Ende des Kapitels.', 'Story'),
    ('I Am the Dragon', 'bronze', 'Beende das Spiel.', 'Endboss Shax besiegt.',
     'Story. Tipps siehe „I Am the Dragon (Badass)“.', 'Story'),
    # Crafting
    ('Truly A Badass', 'bronze', 'Rüste neun einzigartige Zauber aus.', 'Einzigartige (rote) Zauber herstellen können – ab Midgame/NG+ mit genug Material.',
     'Neun einzigartige (rote) Zauber gleichzeitig ausrüsten: pro Siegel je einen Direkt-, Flächen- und Nova-Zauber (3 × 3). '
     'Höchstens drei davon können Synergie-Zauber sein, also mindestens sechs normale einzigartige Muster herstellen.', 'Crafting'),
    ('This better be good...', 'bronze', 'Stelle einen Zauber mit einzigartigem Muster und 4 legendären Verstärkungen her.',
     'Ein legendäres Grundmuster mit 4 Verstärkungs-Slots + 4 legendäre (orange) Verstärkungen.',
     'Zufallsabhängig: Die Zahl der Verstärkungs-Slots hängt vom Grundmuster ab. Ein legendäres Muster mit vier Slots per Synthese zu einem einzigartigen aufwerten '
     'und im letzten Crafting-Schritt vier legendäre Verstärkungen einsetzen. Legendäre Verstärkungen horten, sobald sie droppen.', 'Crafting'),
    ("It's Comin' Outta Me Like Lava!", 'bronze', 'Falle im Maelstrom in die Lava.', 'Maelstrom freigeschaltet.',
     'Per Schnellreise in den Maelstrom und in die Lava springen. Die Trophäe kommt nach der Todesanimation.', 'Sonstiges'),
    ('A Salt Shaker Half Full', 'bronze', 'Zerstöre die Kisten in Soddentrod.', 'Kapitel Soddentrod.',
     'Die besonderen Kisten gibt es nur in Soddentrod – erkennbar an einem leuchtenden blau-violetten Symbol. Eine Kiste zerstören und dabei so nah stehen, '
     'dass dich ihr Gas trifft. Die Kisten lassen keine Beute fallen.', 'Sonstiges'),
    ('Especially When It\'s Waving a Razor-sharp Hunting Knife In Your Eye', 'bronze', 'Sprenge eine Kiste, während ein Gegner direkt daneben steht.', 'Kapitel Soddentrod.',
     'Wie „A Salt Shaker Half Full“, aber ein Gegner muss beim Explodieren direkt neben der Kiste stehen. Gegner zur Kiste locken, dann draufschießen. '
     'Lässt sich gut mit der Salzstreuer-Trophäe kombinieren.', 'Sonstiges'),
    ('Artificer', 'bronze', 'Stelle deinen ersten Zauber her.', 'Erstes Crafting-Material.',
     'Im Inventar unter „Eigene Zauber“ irgendeinen Zauber herstellen – er muss nicht gut sein.', 'Crafting'),
    # NG+
    ('Newb Game Plus', 'bronze', 'Schließe ein beliebiges Vortex-Portal ab.', 'Spiel beendet (Shax besiegt) → NG+-Hub mit sechs Portalen.',
     'Ein beliebiges der sechs Portale im NG+-Hub abschließen. Portaltypen: Gefecht (Ende des Abschnitts erreichen), Jagd (eine Anzahl Gegnergruppen besiegen) '
     'und Ausschalten (Turmverteidigung).', 'New Game Plus'),
    ('Challenge Completed', 'bronze', 'Schließe eine komplette New-Game-Plus-Sequenz ab.', 'NG+-Hub.',
     'Alle sechs Portale desselben Hubs abschließen. Ein Satz dauert etwa 30–60 Minuten. Fertige Portale selbst notieren (Checkliste).', 'New Game Plus'),
    ('Mouthful', 'bronze', 'Schließe eine ganze Serie Vortex-Portale an einem Stück ab.', 'NG+-Hub.',
     'Alle sechs Portale abschließen, ohne den Bereich zu verlassen oder das Spiel zu beenden. Am besten im Hauptmenü „Hub-Portale zurücksetzen“ wählen '
     'und direkt nach dem Laden alle sechs nacheinander spielen. Kommt meist zusammen mit „Challenge Completed“.', 'New Game Plus'),
    ('Surf and Turf', 'bronze', 'Besiege Frostclaw.', 'Maelstrom (Story).', 'Story. Tipps siehe „Surf and Turf (Badass)“.', 'Story'),
    ('Dust In The Wind', 'bronze', 'Besiege den Uralten Golem.', 'Story.', 'Story. Tipps siehe „Dust In The Wind (Badass)“.', 'Story'),
    ('It does not get any better than this', 'bronze', 'Rüste ausschließlich Zauber der Stufe 20 aus.', 'Spiel beendet; NG+-Portale bis Stufe (Tier) 20 gespielt.',
     'Zehn Zauber der Stufe 20 gleichzeitig ausrüsten: je drei pro Siegel plus Schild. Die Stufe ist die obere Zahl des Grundmusters. Jedes Gebiet bzw. jede '
     'NG+-Runde hebt die Material-Stufe um 1, die Portalnamen zeigen ihre Stufe. Ab Stufe-20-Portalen droppen Stufe-20-Teile. '
     'Steigt die Portalstufe nicht, einen neuen Zauber herstellen – das erzwingt eine Speicherung und aktualisiert die Portale.', 'Crafting'),
    ('A need to acquire every permutation', 'bronze', 'Stelle jeden verfügbaren Synergie-Zauber her.', 'Legendäre Muster aller Formen + mehrere Siegel.',
     'Es gibt zwölf Synergie-Formen. Synergie-Zauber brauchen ein Grund-Element und ein unterstützendes zweites Element. Beim Aufwerten von legendär zu einzigartig '
     '(Synthese → Aufwerten) „Synergie“ wählen. Das Tagebuch (Steuerkreuz unten → Synergien) zeigt, welche du schon hast. Sicherheitshalber jeden einmal ausrüsten.', 'Crafting'),
    # Badass (Silber)
    ('Dust In The Wind (Badass)', 'silber', 'Besiege den Uralten Golem auf „Badass“.', 'Story bis zum Golem; Schwierigkeit „Badass“.',
     'Du kämpfst zusammen mit Hedaro, beide auf Distanz. Teleport und Block nutzen und den Golem zuerst ausschalten. ' + BADASS_TIPP, 'Schwierigkeit'),
    ('Surf and Turf (Badass)', 'silber', 'Besiege Frostclaw auf „Badass“.', 'Story bis zum Maelstrom; Schwierigkeit „Badass“.',
     'Auf Distanz bleiben, die Krabben-Diener mit Kontrollzaubern festhalten und den Fernwürfen ausweichen. Den grünen Wutbalken beobachten: Ist er voll, '
     'stürmt Frostclaw in den Nahkampf – dann wegteleportieren. ' + BADASS_TIPP, 'Schwierigkeit'),
    ('The First of Many (Badass)', 'silber', 'Besiege Rogiro und seinen untoten Koloss auf „Badass“.', 'Ende von Old Drivasser; Schwierigkeit „Badass“.',
     'Erster echter Boss. Nicht in den Nahkampf lassen, wegteleportieren, Projektile blocken. Meisterschaft (Schaden erhöhen) und Kontrolle kombinieren. ' + BADASS_TIPP, 'Schwierigkeit'),
    ('I Am the Dragon (Badass)', 'silber', 'Beende das Spiel auf „Badass“.', 'Endboss Shax; Schwierigkeit „Badass“.',
     'Shax kämpft mit zwei Leutnants – die Leutnants zuerst töten. Immer mindestens eine Teleport-Ladung zum Ausweichen aufheben. '
     'Die Trophäe kommt kurz nach der Zwischensequenz. ' + BADASS_TIPP, 'Schwierigkeit'),
    ('Bitter Victory (Badass)', 'silber', 'Kehre auf „Badass“ aus dem Grab zurück.', 'Hediras am Ende von Soddentrod; Schwierigkeit „Badass“.',
     'Hediras fliegt und nutzt angekündigte Fernangriffe. Die Dämonen klein halten und Hediras in den Pausen angreifen. ' + BADASS_TIPP, 'Schwierigkeit'),
    # Battlemage (Gold)
    ('Dust In The Wind (Battlemage)', 'gold', 'Besiege den Uralten Golem auf „Battlemage“.', 'Siehe Badass-Variante.',
     'Kommt zusammen mit „Dust In The Wind (Badass)“, wenn du auf Badass spielst. Sonst auf Battlemage oder höher besiegen.', 'Schwierigkeit'),
    ('Surf and Turf (Battlemage)', 'gold', 'Besiege Frostclaw auf „Battlemage“.', 'Siehe Badass-Variante.',
     'Kommt zusammen mit „Surf and Turf (Badass)“. ' + BOSS_WDH, 'Schwierigkeit'),
    ('The First of Many (Battlemage)', 'gold', 'Besiege Rogiro und seinen untoten Koloss auf „Battlemage“.', 'Siehe Badass-Variante.',
     'Kommt zusammen mit „The First of Many (Badass)“. ' + BOSS_WDH, 'Schwierigkeit'),
    ('I Am the Dragon (Battlemage)', 'gold', 'Beende das Spiel auf „Battlemage“.', 'Siehe Badass-Variante.',
     'Kommt zusammen mit „I Am the Dragon (Badass)“.', 'Schwierigkeit'),
    ('Bitter Victory (Battlemage)', 'gold', 'Kehre auf „Battlemage“ aus dem Grab zurück.', 'Siehe Badass-Variante.',
     'Kommt zusammen mit „Bitter Victory (Badass)“. ' + BOSS_WDH, 'Schwierigkeit'),
]
TR = []
for n, (name, stufe, besch, vor, tipp, kat) in enumerate(T):
    TR.append({'id': f'lb_{n:02d}', 'psn_id': None, 'name': name, 'stufe': stufe, 'gs': None, 'beschreibung': besch, 'voraussetzung': vor,
               'tipp': tipp, 'kategorie': kat, 'gruppe': 'haupt', 'verpassbar': False})
z = {s: sum(1 for t in TR if t['stufe'] == s) for s in ('platin', 'gold', 'silber', 'bronze')}
assert len(TR) == 40 and z == {'platin': 1, 'gold': 5, 'silber': 5, 'bronze': 29}, z

ROADMAP = [
    {'titel': '0. Vorbereitung', 'text': 'Disc-Version: zuerst Patch 1.01 installieren (ohne ihn ruckelt das Spiel stark, Ladezeiten sind lang). Keine Trophäe ist verpassbar, keine ist online. '
     'Schwierigkeit jederzeit im Pausenmenü änderbar: Casual, Explorer, Battlemage, Badass.'},
    {'titel': '1. Story mit Boss-Trophäen', 'text': 'Story auf einer angenehmen Stufe spielen und nur vor den fünf Bossen (Rogiro, Frostclaw, Uralter Golem, Hediras, Shax) auf „Badass“ '
     'umstellen – das gibt jeweils Bronze, Silber und Gold auf einmal. Nebenbei: Apprentice, Artificer, Lava im Maelstrom, Kisten in Soddentrod. Achtung: Auf Badass '
     'fallen abgewählte Siegel auf Stufe 1 – daher in dieser Phase keine Siegel an der Reliquie tauschen.'},
    {'titel': '2. New Game Plus bis Stufe 20', 'text': 'Nach Shax öffnet sich der NG+-Hub mit sechs Portalen. Einen kompletten Satz am Stück spielen (Newb Game Plus, Challenge Completed, Mouthful). '
     'Dann Portale weiterspielen, bis sie Stufe 20 erreichen – dort droppen Stufe-20-Teile. Hub neu würfeln: Hauptmenü → Portale zurücksetzen oder wegreisen und zurückkommen.'},
    {'titel': '3. Crafting', 'text': 'Mit Stufe-20-Material: zehn Stufe-20-Zauber ausrüsten (3 pro Siegel + Schild), neun einzigartige Zauber ausrüsten, alle zwölf Synergie-Zauber herstellen '
     'und einen einzigartigen Zauber mit vier legendären Verstärkungen bauen (Glückssache – legendäre Verstärkungen sammeln).'},
    {'titel': '4. Siegel-Grind', 'text': 'Alle acht Siegel auf Stufe 16 – der längste Teil. Auf Casual/Explorer in den Zasad-Außenbezirken, immer drei Siegel gleichzeitig, '
     'danach an einer Reliquie die nächsten drei auswählen. Platin kommt mit dem letzten Siegel.'},
]
HINWEISE = [
    'Schwierigkeit: 5/10 · Zeit: ca. 75–100 Stunden (ein Story-Durchgang + viele NG+-Portale + Grind) · 0 verpassbare Trophäen · 0 Online-Trophäen.',
    'Höhere Schwierigkeitsgrade zählen für die niedrigeren mit: Ein Boss auf „Badass“ gibt Normal-, Badass- und Battlemage-Trophäe.',
    'Bosse erscheinen wieder: Schnellreise zur letzten Reliquie vor dem Boss und erneut hineingehen.',
    'Zauberwirkung: Zerstörung (Schaden), Kontrolle (Gegner festsetzen) und Meisterschaft (Gegner nehmen mehr Schaden). Meisterschaft lohnt sich besonders – der Multiplikator steigt im Spielverlauf stark.',
    'Schilde: Der Startschild erlaubt drei Teleports hintereinander, der „Agile“ Schild beliebig viele.',
    'Die PC-Version hat zusätzliche Erfolge (Plaketten, Beutemaschinen, Beute-Kugeln, Portaltypen). Diese gibt es auf der PS4 nicht.',
]
json.dump({'spiel': 'lichdom', 'psn_suche': 'Lichdom: Battlemage', 'forum_url': FORUM, 'standard_version': 'ps4',
           'zusammenfassung': f"{len(TR)} Trophäen · 1 Platin · {z['gold']} Gold · {z['silber']} Silber · {z['bronze']} Bronze · keine verpassbar · offline",
           'gruppen': [{'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'}], 'roadmap': ROADMAP, 'hinweise': HINWEISE, 'trophaeen': TR},
          open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------------------ Platin-Checkliste
SIEGEL = [('feuer', 'Feuer', 'Pyrosmith'), ('eis', 'Eis', 'Cryosmith'), ('blitz', 'Blitz', 'Electrosmith'), ('verderbnis', 'Verderbnis (Corruption)', 'Plaguesmith'),
          ('nekromantie', 'Nekromantie', 'Corpsesmith'), ('wahn', 'Wahn (Delirium)', 'Psychosmith'), ('kinese', 'Kinese (Kinesis)', 'Forcesmith'), ('phase', 'Phase', 'Phasesmith')]
BOSSE = [('rogiro', 'Rogiro & untoter Koloss', 'Old Drivasser', 'The First of Many'), ('frostclaw', 'Frostclaw', 'Maelstrom', 'Surf and Turf'),
         ('golem', 'Uralter Golem', 'mit Hedaro', 'Dust In The Wind'), ('hediras', 'Hediras', 'Ende von Soddentrod', 'Bitter Victory'), ('shax', 'Shax (Endboss)', 'Finale', 'I Am the Dragon')]
KAT = [
    {'id': 'bosse', 'name': 'Bosse auf „Badass“', 'kurz': 'B', 'farbe': '#ff9a3c', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Jeder Boss auf „Badass“ gibt drei Trophäen (normal, Badass, Battlemage). Kurz vorher umstellen, danach zurück.',
     'eintraege': [{'id': 'bo_' + i, 'name': n, 'ort': o, 'hinweis': f'Trophäen: {t} · {t} (Badass) · {t} (Battlemage)'} for i, n, o, t in BOSSE]},
    {'id': 'siegel', 'name': 'Siegel auf Stufe 16', 'kurz': 'S', 'typ': 'zaehler', 'farbe': '#b07cff', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Aktuelle Siegelstufe eintragen. Drei Siegel gleichzeitig leveln – nicht auf „Badass“.',
     'eintraege': [{'id': 'si_' + i, 'name': f'Siegel: {n}', 'ziel': 16, 'ort': f'Trophäe „{t}“', 'hinweis': ''} for i, n, t in SIEGEL]},
    {'id': 'ngplus', 'name': 'New Game Plus', 'kurz': 'N', 'farbe': '#7cc4ff', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Sechs Portale eines Hubs an einem Stück abschließen; danach Portale bis Stufe 20 spielen.',
     'eintraege': [{'id': f'ng_p{i}', 'name': f'Portal {i} des aktuellen Hubs', 'ort': 'NG+-Hub', 'hinweis': 'Alle sechs ohne Unterbrechung → Mouthful'} for i in range(1, 7)]},
    {'id': 'fortschritt', 'name': 'Zähler', 'kurz': '#', 'typ': 'zaehler', 'farbe': '#7cc4ff', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Portalstufe und hergestellte Synergie-Zauber eintragen.',
     'eintraege': [{'id': 'ng_tier', 'name': 'NG+-Portalstufe', 'ziel': 20, 'ort': 'Stufe im Portalnamen ablesen – ab 20 droppen Stufe-20-Teile', 'hinweis': ''},
                   {'id': 'cr_syn', 'name': 'Synergie-Zauber hergestellt', 'ziel': 12, 'ort': 'A need to acquire every permutation – Tagebuch → Synergien', 'hinweis': ''}]},
    {'id': 'crafting', 'name': 'Crafting', 'kurz': 'C', 'farbe': '#ffc98a', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Die Zauber-Trophäen – am besten mit Stufe-20-Material.',
     'eintraege': [
         {'id': 'cr_erst', 'name': 'Ersten Zauber hergestellt', 'ort': 'Artificer', 'hinweis': ''},
         {'id': 'cr_t20', 'name': '10 Zauber der Stufe 20 ausgerüstet (3 pro Siegel + Schild)', 'ort': 'It does not get any better than this', 'hinweis': ''},
         {'id': 'cr_unik', 'name': '9 einzigartige Zauber ausgerüstet (max. 3 Synergien)', 'ort': 'Truly A Badass', 'hinweis': ''},
         {'id': 'cr_4leg', 'name': 'Einzigartiges Muster mit 4 legendären Verstärkungen', 'ort': 'This better be good...', 'hinweis': 'Muster mit 4 Slots nötig'}]},
    {'id': 'sonstiges', 'name': 'Story & Sonstiges', 'kurz': '•', 'farbe': '#d8c8f5', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Kleinigkeiten, die nebenbei kommen.',
     'eintraege': [
         {'id': 'so_lava', 'name': 'In die Lava im Maelstrom gesprungen', 'ort': "It's Comin' Outta Me Like Lava!", 'hinweis': ''},
         {'id': 'so_kiste', 'name': 'Soddentrod-Kiste aus der Nähe zerstört (Gas abbekommen)', 'ort': 'A Salt Shaker Half Full', 'hinweis': ''},
         {'id': 'so_kiste2', 'name': 'Soddentrod-Kiste mit Gegner daneben gesprengt', 'ort': 'Especially When It\'s Waving …', 'hinweis': ''},
         {'id': 'so_rocks', 'name': 'Under the Rocks erhalten (sonst Frostclaw wiederholen)', 'ort': 'Maelstrom', 'hinweis': 'Bekannter Fehler'}]},
]
json.dump({'spiel': 'lichdom', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

SPIEL = {
    'id': 'lichdom', 'titel': 'Lichdom: Battlemage', 'kurztitel': 'Lichdom', 'theme': 'lichdom',
    'genre': 'Action-Rollenspiel (Ego-Perspektive, Magie)', 'entwickler': 'Xaviant · PS4/Xbox-Umsetzung Bigmoon Entertainment',
    'release': 'PC 2014 · PS4/Xbox One 2016 (Maximum Games)', 'plattformen': ['PS4', 'Xbox One', 'PC'],
    'beschreibung': 'Ein Kampfmagier ohne Mana-Grenzen: Du stellst aus Siegeln, Mustern und Verstärkungen eigene Zauber her, kombinierst Feuer, Eis, Blitz, Nekromantie und mehr '
                    'zu Synergien und jagst den Kultführer Shax. Nach dem Abspann wartet ein endloses New Game Plus mit Vortex-Portalen und steigender Beute.',
    'kennzahlen_liste': [['Trophäen', len(TR), f"1 Platin · {z['gold']} Gold · {z['silber']} Silber · {z['bronze']} Bronze"], ['Siegel', 8, 'je auf Stufe 16'],
                         ['Bosse', 5, 'auf „Badass“ = 3 Trophäen'], ['Zeit', '75–100 h', 'Schwierigkeit 5/10'], ['Verpassbar', 0]],
    'hinweis': 'Keine Trophäe ist verpassbar. Achtung beim Schwierigkeitsgrad „Badass“: Abgewählte Siegel fallen dort auf Stufe 1 zurück – Siegel nur auf niedrigeren Stufen tauschen und leveln. '
               'Disc-Version: zuerst Patch 1.01 installieren.',
    'cover': {'steam_appid': 261760, 'igdb_suche': 'Lichdom: Battlemage'}, 'igdb_suche': 'Lichdom: Battlemage',
    'versionen': [{'id': 'ps4', 'name': 'PS4', 'info': f'{len(TR)} Trophäen inkl. Platin', 'art': 'platin'},
                  {'id': 'xone', 'name': 'Xbox One / Series', 'info': 'Erfolge · 1000 G', 'art': 'erfolge', 'gamerscore': 1000},
                  {'id': 'pc', 'name': 'PC (Steam/GOG)', 'info': 'Steam-Erfolge (mehr als auf PS4)', 'art': 'erfolge'}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Platin-Leitfaden', 'kicker': 'Leitfaden', 'text': 'Eigener 100-%-Leitfaden auf Deutsch: Roadmap, alle 40 Trophäen mit Voraussetzungen und Tipps – Fortschritt aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Platin-Checkliste', 'kicker': 'Checkliste', 'text': 'Bosse auf Badass, acht Siegel bis Stufe 16, NG+-Portale bis Stufe 20, Crafting und Kleinigkeiten zum Abhaken.', 'url': 'sammeln.html'},
    ],
    'links': [['Trophäenliste (trophies.de)', FORUM], ['Trophy Guide (playstationtrophies.org)', 'https://www.playstationtrophies.org/game/lichdom-battlemage/guide/'],
              ['Steam-Erfolgsleitfaden', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2836147336']],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), z, '· Checkliste', {k['id']: len(k['eintraege']) for k in KAT})
