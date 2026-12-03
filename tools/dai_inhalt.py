"""Erzeugt die Inhalte für Dragon Age: Inquisition – content/dai (Trophäen, Platin-Checkliste, spiel.json).

Eigener deutscher 100-%-Platin-Leitfaden nach trophies.de (Thema 101601), in eigenen Worten, inkl. DLC-Trophäen
(Hakkons Fänge, Der Abstieg, Eindringling). Der Ausrüstungs-Kodex kommt aus tools/dai_kodex.py.
Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib

HIER = pathlib.Path(__file__).resolve().parent
OUT = HIER.parent / 'content' / 'dai'
OUT.mkdir(parents=True, exist_ok=True)
FORUM = 'https://www.trophies.de/forum/thema/101601-troph%C3%A4en-leitfaden-dragon-age-inquisition/'
H, HF, AB, EI = 'haupt', 'hakkon', 'abstieg', 'eindringling'

OPT = ('Schwierigkeit gleich bei der Charaktererstellung festlegen und NIE „Auf Standard zurücksetzen“ in den Optionen drücken – das stellt auf „Normal“ zurück und die Trophäe ist für den Durchgang weg. '
       'Herabstufen ist ebenfalls verboten. Schwer und Alptraum lassen sich in einem Durchgang kombinieren (auf Alptraum spielen).')
DRACHE = ('Hohe Drachen skalieren nicht – erst auf ihrer Stufe angehen. Sie sind immun gegen ihr eigenes Element: Waffen/Runen passend wählen. Heiltrankreserve der Gefährten auf „Alle“, '
          'Regenerationstrank beim Apotheker in Haven, Inquisitionsbonus für 12 statt 8 Tränke (Kartentisch, „Kämpfe“).')
PRUEF = 'Prüfungen schaltest du unter „Optionen → Prüfungen“ ein (neues Spiel mit individuellem Schwierigkeitsgrad).'

# (Name, Stufe, Beschreibung, Voraussetzung, Tipp, Kategorie, Gruppe, verpassbar)
T = [
    ('Dragon Age: Inquisition – Platin', 'platin', 'Erhalte alle anderen Trophäen.', 'Alle 50 Hauptspiel-Trophäen (ohne DLC).', 'Kommt automatisch mit der letzten Trophäe.', 'Platin', H, False),
    # Story
    ('Des Himmels Zorn', 'bronze', 'Schließe den Prolog ab.', 'Story.', 'Automatisch nach dem Dämon des Stolzes und dem Erwachen in Haven.', 'Story', H, False),
    ('Gegensätzlichkeit in allem', 'bronze', 'Schließe die Bresche.', 'Story.', 'Automatisch, egal ob mit Magiern oder Templern.', 'Story', H, False),
    ('Es möge brennen in deinem Herzen', 'bronze', 'Überlebe den Angriff auf Haven.', 'Story.', 'Automatisch mit der Hauptquest.', 'Story', H, False),
    ('Böse Augen und böse Herzen', 'bronze', 'Beeindrucke den orlaisianischen Hof.', 'Story.', 'Automatisch mit der Hauptquest.', 'Story', H, False),
    ('Hier wartet der Abgrund', 'bronze', 'Stelle dich deinen Ängsten im Nichts.', 'Story.', 'Automatisch mit der Hauptquest.', 'Story', H, False),
    ('Die Folgen des Hochmuts', 'bronze', 'Erreiche die alte Ruine vor deinen Feinden.', 'Story.',
     'Automatisch. Gegen Samson (Templer bekämpft) hilft Cullens Questreihe (Rune); den Kampf gegen Calpernia (Magier bekämpft) umgehst du, wenn Lelianas Quest „Unter ihrer Haut“ vorher erledigt ist.', 'Story', H, False),
    ('Auf brennenden Schwingen', 'bronze', 'Rekrutiere einen mächtigen Verbündeten.', 'Im Mythal-Tempel selbst aus der Quelle trinken.', 'Dann wird der Kampf gegen den Wächterdrachen etwa zur Hälfte abgebrochen und der Drache verbündet sich.', 'Story', H, True),
    ('Sprecht nur das Wort', 'bronze', 'Erhalte Zugang zu einer bedeutenden Stadt.', 'Story.', 'Automatisch beim ersten Besuch in Val Royeaux.', 'Story', H, False),
    ('Verderben über die Welt', 'gold', 'Schließe die Hauptquest „Verderben über die Welt“ ab.', 'Story, beliebige Schwierigkeit.', 'Danach geht es in der freien Welt weiter.', 'Story', H, False),
    # Schwierigkeit
    ('Herold', 'silber', 'Schließe die Kampagne auf „Schwer“ oder höher ab, ohne herabzustufen.', 'Ein Durchgang.', OPT, 'Schwierigkeit', H, True),
    ('Inquisitor', 'gold', 'Schließe die Kampagne auf „Alptraum“ ab, ohne herabzustufen.', 'Ein Durchgang.', OPT, 'Schwierigkeit', H, True),
    # Gefährten
    ('Die, die entgegentreten', 'bronze', 'Rekrutiere einen weiteren Gefährten.', 'Keine.', 'Cassandra, Varric, Solas, Dorian und Cole zählen nicht – z. B. Sera, Vivienne, Eiserner Bulle oder Blackwall.', 'Gefährten', H, False),
    ('Die Klügsten ihrer Zeit', 'silber', 'Rekrutiere alle möglichen Gefährten.', 'Alle neun; niemanden ablehnen.', 'Liste mit Fundort in der Platin-Checkliste. Wer einen Gefährten ablehnt, braucht einen alten Speicherstand.', 'Gefährten', H, True),
    ('Geliebt und geschätzt', 'bronze', 'Gehe eine Liebesbeziehung ein.', 'Vor „Verderben über die Welt“.', 'Regelmäßig flirten; nach einigen Gefährtenquests geht es in die Gemächer. Wer mit wem: siehe Platin-Checkliste.', 'Gefährten', H, True),
    ('Gesellig', 'bronze', 'Freunde dich mit mindestens drei Mitgliedern des inneren Zirkels an.', 'Vor dem Ende der Hauptstory.',
     'Zuneigung wird nicht angezeigt – auf Meldungen „… stimmt zu“ achten. Drei Gefährten, die du oft mitnimmst, konsequent bedienen und ihre Quests machen.', 'Gefährten', H, True),
    ('Spezialisiert', 'bronze', 'Wähle eine Klassenspezialisierung.', 'Kartentisch-Mission „Spezialisierung des Inquisitors“.',
     'Drei Lehrer erscheinen in der Himmelsfeste, jeder will eine Nebenquest mit Buch und Material. Schurke: Varric (Handwerker), Cole (Assassine), Sera (Sturmweber). Krieger: Blackwall (Champion), Bulle (Plünderer), Cassandra (Templer). '
     'Magier: Vivienne (Verzauberer), Dorian (Nekromant), Solas (Rissmagier). Nur eine ist möglich.', 'Charakter', H, False),
    # Charakter / Kampf
    ('Fähig', 'bronze', 'Werte eine bereits erlernte Fähigkeit auf.', 'Keine.', 'Punkt in das kleine Kästchen der Fähigkeit setzen – passive Kreise zählen nicht.', 'Charakter', H, False),
    ('Fokussiert', 'bronze', 'Investiere 10 Punkte in einen Fähigkeitenbaum.', 'Keine.', 'Geht auch mit einem Gefährten.', 'Charakter', H, False),
    ('Veteran', 'silber', 'Erreiche im Einzelspieler Stufe 20.', 'Keine.', 'Verbuggt (kann ausbleiben). Kartentisch-Boni (+5 % EP für Gegner, +50 % für Kodex) helfen; ohne Boni landet man meist bei 22–24.', 'Charakter', H, False),
    ('Synergie', 'bronze', 'Löse eine klassenübergreifende Kombo aus.', 'Keine.', 'Zwei passende Fähigkeiten auf denselben Gegner, z. B. einfrieren und dann zerschmettern. Er muss nicht sterben.', 'Kampf', H, False),
    ('Harter Schläger', 'bronze', 'Verursache mit einem Treffer über 1.000 Schaden.', 'Keine.', 'Statuseffekte zählen nicht; direkt gesteuerte Gefährten zählen. Kritische Trefferchance hilft.', 'Kampf', H, False),
    ('Drachentöter', 'bronze', 'Töte im Einzelspieler deinen ersten Hohen Drachen.', 'Ein Drache.', DRACHE, 'Drachen', H, False),
    ('Fluch der Drachen', 'silber', 'Töte im Einzelspieler 10 Hohe Drachen.', 'Alle 10 Drachen – Vinsomer nur vor dem Ende der Hauptstory.',
     'Liste in der Platin-Checkliste. Zähler verbuggt: nach dem letzten Kill eine Minute ins Optionsmenü oder alten Stand laden und einen Drachen erneut töten. ' + DRACHE, 'Drachen', H, True),
    ('Dämonenschlächter', 'bronze', 'Töte 1.000 Dämonen.', 'Keine.', 'Zählen auch Rote Templer und Gegner im Nichts. Farm: In der Fauchenden Ödnis ein Grab mit vier Schleierfeuern in falscher Reihenfolge anzünden – dann erscheinen immer wieder 4–6 Dämonen.', 'Zähler', H, False),
    ('Unbesiegbar', 'bronze', 'Töte 2.500 Gegner.', 'Keine.', 'Farm: Im Fahlbruch im Wasser stehen – dort tauchen ständig neue Gegner auf.', 'Zähler', H, False),
    # Inquisition
    ('Befehlshaber', 'bronze', 'Schließe eine zeitgesteuerte Kartentisch-Mission ab.', 'Keine.', 'Cullen, Leliana oder Josephine schicken. Echtzeit; Story-Missionen zählen nicht. Belohnung am Kartentisch abholen.', 'Inquisition', H, False),
    ('Oberbefehlshaber', 'bronze', 'Schließe 50 Kartentisch-Missionen ab.', 'Keine.', 'Alle Missionen zählen, auch wiederholbare Gold-/Material-Missionen.', 'Zähler', H, False),
    ('Majestätisch', 'bronze', 'Werte einen Thron vollständig auf.', 'Zufallsbelohnungen.', 'Upgrades kommen zufällig aus Gold-/Ressourcenmissionen. Empfehlung: Inquisitionsthron – die Gold-Mission auf fereldischer Seite wiederholen, bis Upgrade 2 kommt.', 'Inquisition', H, False),
    ('Überzeugend', 'bronze', 'Gewinne zehn Emissäre.', 'Diverse Quests; teils entscheidungsabhängig.', 'Verbuggt – kommt manchmal erst nach dem 11.–15. Emissär. Liste in der Platin-Checkliste.', 'Inquisition', H, True),
    ('Unvergleichlich', 'silber', 'Erreiche Inquisitionsrang 10.', 'Keine.', 'Einfluss aus Quests, Rissen, Emissären, Kartentisch, Lagern, Sehenswürdigkeiten, Steinbrüchen, Briefen beim Händler am Haupttor der Himmelsfeste und Requirierungen.', 'Inquisition', H, False),
    ('Quartiermeister', 'bronze', 'Erfülle in einem Durchgang 20 Requirierungsanfragen.', 'Ein Durchgang.', 'Anfragen gibt es nur in den Lagern der Wildnisgebiete. Gern bis zum Spielende warten – die Materialien braucht man vorher.', 'Zähler', H, False),
    ('Befreier', 'bronze', 'Befreie drei Festen.', 'Story-Fortschritt.', 'Caer Bronach (Kammwald), Griffonflügel-Feste (Westgrate), Suledin-Feste (Emprise du Lion).', 'Erkundung', H, False),
    # Erkundung
    ('Kavalier', 'bronze', 'Erhalte ein Reittier.', 'Keine.', 'Hinterlande: Seanna links neben Dennets Haus ansprechen, Wettrennen annehmen, aufsitzen.', 'Erkundung', H, False),
    ('Gesattelt', 'bronze', 'Erwirb fünf verschiedene Reittiere.', 'Gold.', 'Ställe in Haven und der Himmelsfeste. In Val Royeaux gibt es für 10.000 Gold eine Kiste mit einer Nug-Mission. DLC-Reittiere am Kartentisch nach Dennets Quest.', 'Erkundung', H, False),
    ('Pionier', 'bronze', 'Errichte in einem Wildnisgebiet ein Lager.', 'Keine.', 'Zeltsymbol auf der Karte der Hinterlande ansteuern und Lagerfeuer/Kochtopf benutzen.', 'Erkundung', H, False),
    ('Wegfinder', 'bronze', 'Errichte in jedem der zehn Wildnisgebiete mindestens ein weiteres Lager.', 'Zwei Lager pro Gebiet.', 'Verbuggt. Hilft: Stand vor den letzten Gebieten neu laden oder eine unabhängige Tagebuchmission markieren.', 'Erkundung', H, False),
    ('Scharfsichtig', 'bronze', 'Finde die erste Scherbe mit einem Okularum.', 'Keine.', 'Totenkopf auf dem Holzpfahl in den Hinterlanden benutzen und nach leuchtenden Punkten suchen.', 'Erkundung', H, False),
    ('Schlüsselmeister', 'bronze', 'Betritt das Herz des Solasan-Tempels.', 'Magier in der Gruppe; alle 114 Scherben; vier Machtpunkte für die Verbotene Oase.',
     'Scherben je Gebiet in der Platin-Checkliste. Das Herz liegt nahe dem Eingang hinter der Tür mit den leuchtenden Quadraten; die Gegner muss man nicht besiegen.', 'Erkundung', H, True),
    ('Sterngucker', 'bronze', 'Schalte alle 15 Astrarien frei.', 'Je 3 in fünf Gebieten.', 'Sternbild ohne Absetzen nachzeichnen. Je abgeschlossenes Gebiet öffnet sich ein geheimer Ort.', 'Erkundung', H, False),
    ('Zu Großem berufen', 'silber', 'Schließe in einem Durchgang 75 Risse.', 'Ein Durchgang.', 'Es gibt etwa 80–85 Risse, rund 70 davon in Wildnisgebieten. Wird manchmal früher gewertet.', 'Zähler', H, False),
    ('Belesen', 'bronze', 'Entdecke eine Schleierfeuer-Rune.', 'Schleierfeuer-Fackel.',
     'Nur mit grüner Fackel sichtbar. Fundorte u. a.: Solas-Höhle (Hinterlande), vierter Leuchtturm (Fahlbruch), „Verstreute Glyphen“ (Erhabene Ebenen), „Das Grab der Ritter“ (Smaragdgräber).', 'Erkundung', H, False),
    ('Meister des Wissens', 'bronze', 'Sammle in einem Durchgang 250 Kodexeinträge.', 'Ein Durchgang.', 'Verbuggt (kann früher kommen). Bücher, Schilder, Gespräche, erste Tötungen/Aktivitäten. Verpasste Bücher beim Buchhändler in Val Royeaux.', 'Zähler', H, False),
    ('Ballkönigin', 'bronze', 'Erreiche volles Ansehen am orlaisianischen Hof.', 'Nur während „Böse Augen und böse Herzen“.',
     'Vorher eigenen Speicherstand anlegen. Start bei etwa 30; richtige Antworten +5 bis +10, Caprice-Münzen in den Brunnen je +1. Nötig: mindestens 85 und die Großherzogin bloßstellen.', 'Story', H, True),
    # Handwerk
    ('Gut vorbereitet', 'bronze', 'Stelle im Einzelspieler eine Waffe oder ein Rüstungsteil her.', 'Ein Bauplan.', 'Erster Bauplan (Schülerharnisch) vom Schmied in Haven über „Die Besten und Klügsten in Haven“.', 'Handwerk', H, False),
    ('Angepasst', 'bronze', 'Verzaubere oder werte ein Ausrüstungsteil auf.', 'Keine.', 'Z. B. Bianca beim Waffenhändler in Haven aufwerten, Einbau an „Waffe modifizieren“. Aufwertungen lassen sich verlustfrei entfernen, Runen nicht.', 'Handwerk', H, False),
    ('Meisterhandwerker', 'bronze', 'Stelle etwas mit Stufe-4-Material in allen nicht-meisterhaften Plätzen her.', 'Stufe-4-Materialien (nur von Hohen Drachen).',
     'Etwa 2–3 Drachen. Einfachste Variante: Verteidiger-Harnisch-Beinschutz (4 Leder wie Drachenschuppen, 2 Metall wie Drachenknochen). Vorher speichern.', 'Handwerk', H, True),
    ('Botaniker', 'bronze', 'Ernte in einem Durchgang 50 Pflanzen im Garten der Himmelsfeste.', 'Ein Durchgang.',
     'Quest „Der grüne Garten“ (je 30 Elfenwurzel, Spindelkraut, Butlotus; Holzschlag beanspruchen; Aufwertung am Requirierungstisch). Kräutergarten (6 Töpfe) ist besser als Kirchengarten.', 'Handwerk', H, False),
    ('Meisteralchemist', 'bronze', 'Werte 30-mal Tränke, Sprengfeuer oder Elixiere auf.', 'Rezepte und Pflanzen.', 'Garten zum Kräutergarten ausbauen und früh den Bonus „Perfekte Stecklinge“ (Geheimnisse) wählen.', 'Handwerk', H, False),
    ('Dekorateur', 'bronze', 'Kaufe ein Dekorationselement in Val Royeaux.', 'Keine.', 'Der Händler ist verbuggt: Name nicht sichtbar, manchmal nicht ansprechbar – dann später erneut versuchen.', 'Handwerk', H, False),
    ('Betucht', 'bronze', 'Verdiene insgesamt 50.000 Gold.', 'Keine.', 'Verdient, nicht besessen – über alle Einzelspieler-Durchgänge. Kommt meist im ersten.', 'Zähler', H, False),
    # DLC Hakkons Fänge
    ('Brandstifter', 'bronze', 'Zerstöre alle Winterscherben und entzünde alle Feuer im Alten Tempel.', 'DLC „Hakkons Fänge“, Quest „Ameridans Ende“.', 'Die verschlossene Tür öffnet der Bonus „Geschickte Hände, gute Werkzeuge“. Man kann jederzeit zurück.', 'Hakkons Fänge', HF, False),
    ('Ein Name in den Legenden', 'silber', 'Gewinne das Vertrauen des Steinbären-Stammes.', 'Hakkons Fänge, nach Hakkons Tod.', 'Quest „Gäste des Stammes“, Ansehen über Avvar-Quests steigern; maximal zwei Punkte über Kartentisch-Einsätze.', 'Hakkons Fänge', HF, False),
    ('Historiker', 'silber', 'Sprich mit Inquisitor Ameridan.', 'Hakkons Fänge.', 'Automatisch nach dem Sieg über Grud Harofsen in „Ameridans Ende“.', 'Hakkons Fänge', HF, False),
    ('Ende des Winters', 'gold', 'Besiege den Hohen Drachen Hakkon.', 'Hakkons Fänge.', 'Hakkon hat feste Stufe 25, ist anfällig für Feuer und immun gegen Kälte.', 'Hakkons Fänge', HF, False),
    # DLC Der Abstieg
    ('Tiefe-Wege-Kommandant', 'bronze', 'Schließe eine Mission am Expeditionstisch ab.', 'DLC „Der Abstieg“ (nur PS4).', 'Tisch im ersten selbst errichteten Lager der Legion der Toten.', 'Der Abstieg', AB, False),
    ('Riesenbezwinger', 'silber', 'Besiege einen Oger-Alpha.', 'Der Abstieg.', 'Der erste kommt früh in der Story.', 'Der Abstieg', AB, False),
    ('Wahrheitsfinder', 'silber', 'Hilf Bewahrerin Valta, die zwergische Geschichte zu entschlüsseln.', 'Der Abstieg.', 'Automatisch nach der letzten alten Schrift kurz vor dem Endkampf.', 'Der Abstieg', AB, False),
    ('Former des Steins', 'gold', 'Stoppe die Erdbeben.', 'Der Abstieg.', 'Automatisch nach dem Sieg über den Wächter im Titan.', 'Der Abstieg', AB, False),
    # DLC Eindringling
    ('Prüfung des Eremiten', 'bronze', 'Töte 10 Großbären, die durch „Tödliche Pranken“ gestärkt sind.', 'Prüfung aktiv.', PRUEF + ' Großbären gibt es in Emprise du Lion und den Smaragdgräbern.', 'Eindringling', EI, False),
    ('Prüfung der Mäßigkeit', 'bronze', 'Nimm die Suledin-Feste ein, ohne „Erholsamer Schlaf“ zu deaktivieren.', 'Prüfung vor Betreten von Emprise du Lion aktiv.', PRUEF, 'Eindringling', EI, True),
    ('Prüfung des Magiers', 'bronze', 'Schließe „Das gedämpfte Flüstern“ mit „Mit leichtem Gepäck“ ab.', 'Magier-Weg an der Bresche.', PRUEF, 'Eindringling', EI, True),
    ('Prüfung des Turms', 'bronze', 'Töte den Hivernal mit aktiver Prüfung „Das heilt von selbst“.', 'Prüfung aktiv.', PRUEF + ' Hivernal ist anfällig für Feuer.', 'Eindringling', EI, True),
    ('Prüfung des Herrschers', 'bronze', 'Töte 20 Gegner, die durch „Ganz vorsichtig“ gestärkt sind.', 'Prüfung aktiv.', PRUEF + ' Im Fahlbruch am Wasser erscheinen Skelett-Bogenschützen (gestärkt etwa 14.000 statt 3.400 TP).', 'Eindringling', EI, False),
    ('Prüfung der Herrscherin', 'bronze', 'Töte einen Fereldischen Frostrücken (Stufe 16+) mit „Auf Augenhöhe“.', 'Prüfung aktiv.', PRUEF + ' Feuerdrache in den Hinterlanden, anfällig für Eis.', 'Eindringling', EI, True),
    ('Prüfung des Narren', 'bronze', 'Erreiche die Himmelsfeste auf Stufe 5 oder darunter mit „Ganz langsam“.', 'Prüfung ab Spielstart.', PRUEF + ' Bis zur Himmelsfeste keine Nebenquests, keine Schriften, keine EP-Boni.', 'Eindringling', EI, True),
    ('Prüfung der Liebenden', 'bronze', 'Erreiche Halamshiral mit allen Begleitern, ohne „Schönwetterfreunde“ zu deaktivieren.', 'Alle Begleiter vor „Böse Augen und böse Herzen“ rekrutiert.', PRUEF, 'Eindringling', EI, True),
    ('Querdenker', 'bronze', 'Öffne alle Lager, die von uralten Statuen bewacht werden.', 'Letzter Abschnitt von „Eindringling“.',
     'Bei allen vier Wolfsstatuen von Fen’Harel ein Schleierfeuer in ihrem Blickfeld entzünden – dann öffnet sich die Truhe davor. Verbuggt: notfalls Stand laden und wiederholen.', 'Eindringling', EI, True),
    ('Leichenbeschauer', 'bronze', 'Finde alle Teile von „Die gewählte Gestalt“.', 'Letzter Abschnitt von „Eindringling“.', 'Alle Teile gibt es nur im letzten Abschnitt.', 'Eindringling', EI, True),
    ('Auf ewig gekennzeichnet', 'silber', 'Schließe „Eindringling“ ab.', 'Nach der Hauptstory.', 'Automatisch. Achtung: Nach dem Start der letzten Phase gibt es kein freies Spiel mehr – vorher alles andere erledigen.', 'Eindringling', EI, False),
]
TR = [{'id': f'di_{n:02d}', 'psn_id': None, 'name': a, 'stufe': b, 'gs': None, 'beschreibung': c, 'voraussetzung': d, 'tipp': e, 'kategorie': f, 'gruppe': g, 'verpassbar': v}
      for n, (a, b, c, d, e, f, g, v) in enumerate(T)]
hz = {s: sum(1 for t in TR if t['stufe'] == s and t['gruppe'] == H) for s in ('platin', 'gold', 'silber', 'bronze')}
assert hz == {'platin': 1, 'gold': 2, 'silber': 6, 'bronze': 42}, hz
assert sum(1 for t in TR if t['gruppe'] == EI) == 11

ROADMAP = [
    {'titel': '1. Vor dem Start', 'text': 'Auf „Alptraum“ (oder mindestens „Schwer“) starten, Optionen einstellen und nie „Auf Standard zurücksetzen“. Für die Eindringling-Prüfungen ggf. gleich passende Prüfungen aktivieren.'},
    {'titel': '2. Frühes Spiel', 'text': 'Alle Gefährten rekrutieren (Sera, Vivienne, Bulle und Blackwall vor „Hier wartet der Abgrund“), Romanze und Gefährtenquests früh beginnen, drei Gefährten konsequent für „Gesellig“ bedienen. Vor dem Ball eigenen Speicherstand.'},
    {'titel': '3. Mitte', 'text': 'Astrarien, alle 114 Scherben, drei Festen, Spezialisierung (nur eine), Garten ausbauen, Emissäre sammeln, im Mythal-Tempel selbst aus der Quelle trinken.'},
    {'titel': '4. Vor „Verderben über die Welt“', 'text': 'Vinsomer (Sturmküste) töten – ist danach weg. Romanze und Freundschaften müssen stehen.'},
    {'titel': '5. Nach der Story', 'text': 'Restliche Hohe Drachen (Speicherstand vor jedem Kampf), Stufe-4-Materialien für „Meisterhandwerker“, Requirierungen, Zähler. Danach DLCs; „Eindringling“ zuletzt.'},
]
HINWEISE = ['Hauptspiel: 51 Trophäen (1 Platin, 2 Gold, 6 Silber, 42 Bronze), offline. Platin in einem Durchgang möglich. DLCs: Hakkons Fänge 4, Der Abstieg 4 und Eindringling 11 (die letzten beiden nur PS4).',
            '11 Trophäen sind verpassbar, 5 gelten als verbuggt – mehrere Speicherstände anlegen.',
            'Gebiete brauchen Machtpunkte – nur die Hauptquests zu spielen reicht nicht.']
json.dump({'spiel': 'dai', 'psn_suche': 'Dragon Age: Inquisition', 'forum_url': FORUM, 'standard_version': 'ps4',
           'zusammenfassung': '51 Trophäen im Hauptspiel · 1 Platin · 2 Gold · 6 Silber · 42 Bronze · dazu 19 DLC-Trophäen · offline',
           'gruppen': [{'id': H, 'name': 'Hauptspiel', 'psn': 'default'}, {'id': HF, 'name': 'DLC: Hakkons Fänge', 'psn': '001'}, {'id': AB, 'name': 'DLC: Der Abstieg (PS4)', 'psn': '002'},
                       {'id': EI, 'name': 'DLC: Eindringling (PS4)', 'psn': '003'}],
           'roadmap': ROADMAP, 'hinweise': HINWEISE, 'trophaeen': TR}, open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def E(p, rows):
    return [{'id': f'{p}_{i:02d}', 'name': r[0], 'ort': r[1], 'hinweis': r[2] if len(r) > 2 else '', **({'region': r[3]} if len(r) > 3 else {})} for i, r in enumerate(rows, 1)]


GEF = [('Cassandra', 'Automatisch (Prolog).'), ('Varric', 'Automatisch (Prolog).'), ('Solas', 'Automatisch (Prolog).'),
       ('Sera', 'Val Royeaux: nach der Zwischensequenz der Pfeil-Spur folgen (Schnitzeljagd).'), ('Vivienne', 'Val Royeaux: Einladung zu ihrer Feier annehmen.'),
       ('Der Eiserne Bulle', 'Nach „Die Bedrohung bleibt bestehen“: Sturmbulle vor der Kirche in Haven, dann Sturmküste.'), ('Blackwall', 'Hinterlande – vor „Hier wartet der Abgrund“.'),
       ('Dorian', 'Haven – je nach Magier-/Templer-Weg früher oder später.'), ('Cole', 'Haven – je nach Magier-/Templer-Weg früher oder später.')]
ROM = [('Cassandra', 'Männliche Inquisitoren.'), ('Solas', 'Nur weibliche Elfen.'), ('Sera', 'Weibliche Inquisitoren.'), ('Der Eiserne Bulle', 'Alle.'), ('Blackwall', 'Weibliche Inquisitoren.'),
       ('Dorian', 'Männliche Inquisitoren.'), ('Josephine', 'Alle.'), ('Cullen', 'Weibliche Elfen oder Menschen.')]
DRA = [('Fereldischer Frostrücken', 'Hinterlande – Lady Shaynas Tal', 'Stufe 12 · Feuer'), ('Nordjäger', 'Kammwald – nach „Stille Wasser“', 'Stufe 13 · Blitz'),
       ('Abyssischer Hochdrache', 'Westgrate – Frederic-Questreihe', 'Stufe 15 · Feuer'), ('Garmordanischer Sturmreiter', 'Erhabene Ebenen – Westen', 'Stufe 15 · Blitz'),
       ('Höherer Mistral', 'Smaragdgräber', 'Stufe 17 · Frost'), ('Vinsomer', 'Sturmküste', 'Stufe 19 · Blitz · ⚠ nur vor dem Ende der Hauptstory'),
       ('Sandheuler', 'Fauchende Ödnis', 'Stufe 20 · Feuer'), ('Hivernal', 'Emprise du Lion – über „Instandsetzung von Judicaels Übergang“', 'Stufe 19 · Frost'),
       ('Kaltenzahn', 'Emprise du Lion', 'Stufe 21 · Eis'), ('Hochland-Wüter', 'Emprise du Lion', 'Stufe 23 · Feuer')]
SCH = [('Hinterlande', 22), ('Sturmküste', 13), ('Smaragdgräber', 13), ('Westgrate', 14), ('Verbotene Oase', 15), ('Erhabene Ebenen', 16), ('Emprise du Lion', 13), ('Fauchende Ödnis', 8)]
assert sum(z for _, z in SCH) == 114
GEBIETE = ['Hinterlande', 'Sturmküste', 'Kammwald', 'Fahlbruch', 'Westgrate', 'Fauchende Ödnis', 'Erhabene Ebenen', 'Smaragdgräber', 'Verbotene Oase', 'Emprise du Lion']
EMI = [('Dennet', 'Hinterlande – nach der Hilfe fürs Dorf.'), ('Berand', 'Nach „Liebe ist geduldig“.'), ('Ritts', 'Nur als Zwerg oder mit Varric.'), ('Clemence', 'Redcliffe-Taverne.'),
       ('Anais', 'Nach dem Riss im Hof.'), ('Ellendra', 'Mit Vivienne oder als Magier, nach „Mein liebstes Phylakterium“.'), ('Vale', 'Nach der Flüchtlingshilfe.'),
       ('Sternenbeobachter', 'Fahlbruch – nach dem Riss und dem Avvar-Anführer.'), ('Tannar', 'Mit Cassandra, Redcliffe.'), ('Belle', 'Val Royeaux, erster Besuch.'),
       ('Klingen von Hessarian', 'Sturmküste – „Hausputz“.'), ('Fairbanks', 'Smaragdgräber – Beweise übergeben.'), ('Frederic', 'Westgrate – nach seiner Questreihe.'),
       ('Loranil', 'Erhabene Ebenen – nach den Dalish-Quests.'), ('Michel', 'Emprise du Lion – Imshael töten.')]
WOLF = [('Wolfsstatue 1',), ('Wolfsstatue 2',), ('Wolfsstatue 3',), ('Wolfsstatue 4',)]

KAT = [
    {'id': 'gefaehrten', 'name': 'Gefährten', 'kurz': 'G', 'farbe': '#d4a24c', 'trophaee': 'Die Klügsten ihrer Zeit', 'quelle': 'trophies.de, zusammengefasst', 'beschreibung': 'Alle neun – niemanden ablehnen.', 'eintraege': E('gf', GEF)},
    {'id': 'romanzen', 'name': 'Romanzen', 'kurz': '♥', 'farbe': '#e74c3c', 'trophaee': 'Geliebt und geschätzt', 'quelle': 'trophies.de', 'beschreibung': 'Eine genügt. Vor „Verderben über die Welt“ beginnen.', 'eintraege': E('ro', ROM)},
    {'id': 'drachen', 'name': 'Hohe Drachen', 'kurz': 'D', 'farbe': '#c0392b', 'trophaee': 'Drachentöter · Fluch der Drachen', 'quelle': 'trophies.de', 'beschreibung': 'Element = Immunität. Vor jedem Kampf speichern.',
     'eintraege': [{'id': f'dr_{i:02d}', 'name': n, 'ort': o, 'hinweis': h} for i, (n, o, h) in enumerate(DRA, 1)]},
    {'id': 'scherben', 'name': 'Scherben je Gebiet', 'kurz': '#', 'typ': 'zaehler', 'farbe': '#1abc9c', 'trophaee': 'Schlüsselmeister', 'quelle': 'trophies.de', 'beschreibung': '114 Scherben für den Solasan-Tempel.',
     'eintraege': [{'id': f'sc_{i}', 'name': n, 'ziel': z, 'ort': n, 'hinweis': ''} for i, (n, z) in enumerate(SCH, 1)]},
    {'id': 'astrarien', 'name': 'Astrarien', 'kurz': '★', 'farbe': '#3498db', 'trophaee': 'Sterngucker', 'quelle': 'trophies.de', 'beschreibung': 'Je drei in fünf Gebieten.',
     'eintraege': [{'id': f'as_{g[:3].lower()}_{i}', 'name': f'{g} – Astrarium {i}', 'region': g, 'ort': g, 'hinweis': ''} for g in ['Kammwald', 'Sturmküste', 'Westgrate', 'Hinterlande', 'Smaragdgräber'] for i in (1, 2, 3)]},
    {'id': 'lager', 'name': 'Zweites Lager je Gebiet', 'kurz': 'L', 'farbe': '#27ae60', 'trophaee': 'Wegfinder', 'quelle': 'trophies.de', 'beschreibung': 'In jedem Wildnisgebiet ein weiteres Lager (das erste zählt nicht).',
     'eintraege': [{'id': f'lg_{i:02d}', 'name': g, 'ort': 'Mindestens zwei Lager.', 'hinweis': ''} for i, g in enumerate(GEBIETE, 1)]},
    {'id': 'festen', 'name': 'Festen', 'kurz': 'F', 'farbe': '#7f8c8d', 'trophaee': 'Befreier', 'quelle': 'trophies.de',
     'beschreibung': 'Drei Festen befreien.', 'eintraege': E('fe', [('Caer Bronach', 'Kammwald – „Stille Feste“.'), ('Griffonflügel-Feste', 'Westgrate – Nordwesten.'), ('Suledin-Feste', 'Emprise du Lion – Rückeroberung.')])},
    {'id': 'emissaere', 'name': 'Emissäre', 'kurz': 'E', 'farbe': '#8e44ad', 'trophaee': 'Überzeugend', 'quelle': 'trophies.de', 'beschreibung': 'Zehn reichen – die Trophäe kommt manchmal erst später.', 'eintraege': E('em', EMI)},
    {'id': 'zaehler', 'name': 'Zähler', 'kurz': 'Σ', 'typ': 'zaehler', 'farbe': '#95a5a6', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': '„In einem Durchgang“ beachten.',
     'eintraege': [{'id': i, 'name': n, 'ziel': z, 'ort': t, 'hinweis': ''} for i, n, z, t in [
         ('z_risse', 'Geschlossene Risse (ein Durchgang)', 75, 'Zu Großem berufen'), ('z_karte', 'Kartentisch-Missionen', 50, 'Oberbefehlshaber'),
         ('z_req', 'Requirierungen (ein Durchgang)', 20, 'Quartiermeister'), ('z_daemon', 'Dämonen', 1000, 'Dämonenschlächter'), ('z_gegner', 'Gegner', 2500, 'Unbesiegbar'),
         ('z_kodex', 'Kodexeinträge (ein Durchgang)', 250, 'Meister des Wissens'), ('z_garten', 'Geerntete Pflanzen (ein Durchgang)', 50, 'Botaniker'),
         ('z_alch', 'Trank-Aufwertungen', 30, 'Meisteralchemist'), ('z_reit', 'Reittiere', 5, 'Gesattelt'), ('z_emi', 'Emissäre', 10, 'Überzeugend'), ('z_rang', 'Inquisitionsrang', 10, 'Unvergleichlich')]]},
    {'id': 'wolf', 'name': 'DLC Eindringling: Wolfsstatuen', 'kurz': 'W', 'farbe': '#2c3e50', 'trophaee': 'Querdenker', 'quelle': 'trophies.de',
     'beschreibung': 'Letzter Abschnitt: Schleierfeuer im Blickfeld jeder Statue entzünden, Truhe öffnen.', 'eintraege': E('wo', [(n, 'Letzter Abschnitt von „Eindringling“.') for (n,) in WOLF])},
]
json.dump({'spiel': 'dai', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

ko = json.load(open(OUT / 'kodex' / 'index.json', encoding='utf-8'))['kategorien']
n = {k['id']: k['anzahl'] for k in ko}
SPIEL = {
    'id': 'dai', 'titel': 'Dragon Age: Inquisition', 'kurztitel': 'Inquisition', 'theme': 'dai', 'genre': 'Action-Rollenspiel (Open World, Dark Fantasy)',
    'entwickler': 'BioWare · Publisher Electronic Arts', 'release': '2014', 'plattformen': ['PS4', 'PS3', 'Xbox One', 'Xbox 360', 'PC'],
    'beschreibung': 'Ein Riss am Himmel spuckt Dämonen nach Thedas. Als Herold Andrastes gründest du die Inquisition neu, schließt Risse, sammelst Verbündete und stellst dich Corypheus.',
    'kennzahlen_liste': [['Trophäen', 51, '1 Platin · 2 Gold · 6 Silber · 42 Bronze'], ['DLC-Trophäen', 19, 'Hakkon · Abstieg · Eindringling'], ['Durchgänge', 1, 'auf Alptraum'],
                         ['Verpassbar', 11, '5 verbuggt'], ['Kodex', n['ruestungen'] + n['helme'] + n['waffen'], 'Rüstungen, Helme, Waffen']],
    'hinweis': 'Nie „Auf Standard zurücksetzen“ in den Optionen drücken – das stellt den Schwierigkeitsgrad auf Normal und „Herold“/„Inquisitor“ sind für den Durchgang weg.',
    'cover': {'steam_appid': 1222690, 'igdb_suche': 'Dragon Age: Inquisition'}, 'igdb_suche': 'Dragon Age: Inquisition',
    'versionen': [{'id': 'ps4', 'name': 'PS4', 'info': '51 Trophäen inkl. Platin + 19 DLC', 'art': 'platin'}, {'id': 'ps3', 'name': 'PS3', 'info': '51 Trophäen inkl. Platin + Hakkons Fänge', 'art': 'platin'},
                  {'id': 'xone', 'name': 'Xbox One', 'info': 'Erfolge', 'art': 'erfolge'}, {'id': 'pc', 'name': 'PC', 'info': 'Erfolge (Steam/EA)', 'art': 'erfolge'}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Platin-Leitfaden', 'kicker': 'Leitfaden', 'text': 'Deutscher Leitfaden mit Roadmap und allen 51 Hauptspiel- plus 19 DLC-Trophäen samt Voraussetzungen – Fortschritt aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Platin-Checkliste', 'kicker': 'Checkliste', 'text': 'Gefährten, Romanzen, 10 Hohe Drachen, 114 Scherben, Astrarien, Lager, Festen, Emissäre, Zähler und Wolfsstatuen.', 'url': 'sammeln.html'},
        {'id': 'kodex', 'titel': 'Ausrüstungs-Kodex', 'kicker': 'Kodex', 'text': f'{n["ruestungen"]} Rüstungen und {n["helme"]} Helme/Vitaar mit Bild, Werten und Fundort sowie {n["waffen"]} Waffen – alles auf Deutsch.', 'url': 'kodex.html'},
    ],
    'links': [['Trophäen-Leitfaden (trophies.de)', FORUM], ['Dragon-Age-Wiki: Rüstungen (Inquisition)', 'https://dragonage.fandom.com/de/wiki/R%C3%BCstungen_(Inquisition)'],
              ['Dragon-Age-Wiki: Waffen (Inquisition)', 'https://dragonage.fandom.com/de/wiki/Waffen_(Inquisition)']],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), '· Checkliste', {k['id']: len(k['eintraege']) for k in KAT})
