"""Erzeugt die Inhalte für Dragon Age: Origins (PS3) – content/dao.

Trophäen: eigener deutscher Leitfaden nach trophies.de (Thema 23642) inkl. aller DLC-Trophäen.
Checklisten: Herkünfte, Gefährten, Romanzen, Entscheidungen, „Reisender“-Orte (trophies.de), Liebesbriefe, Orte der Macht und
Rucksäcke (gamepressure.com, übersetzt), Geschenke je Gefährte (Dragon-Age-Wiki, übersetzt, mit Symbolen).
Kodex: Unique-Ausrüstung und Rüstungssets (Dragon-Age-Wiki, übersetzt).
Aufruf: DAOFD=/pfad/fandom-kopie python3 tools/dao_inhalt.py
Copyright (c) 2026 by: Sascha Pick
"""
import json, os, pathlib, re, shutil, sys

HIER = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import dao_daten as DD

OUT = HIER.parent / 'content' / 'dao'
OUT.mkdir(parents=True, exist_ok=True)
FD = pathlib.Path(os.environ.get('DAOFD', '/home/claude/dao/fd'))
FORUM = 'https://www.trophies.de/forum/thema/23642-troph%C3%A4en-leitfaden-dragon-age-origins/'

H, WF, SP, RO, AW, DC, LS, GA, HJ = 'haupt', 'waechter', 'stein', 'ostagar', 'awakening', 'chroniken', 'leliana', 'golems', 'hexenjagd'
KILL = ('Nur Tötungen deines Hauptcharakters zählen, und die Trophäe muss vor dem Endboss kommen. Bekannter Fehler: Verlässt du das Spiel über die PS-Taste statt über „Spiel beenden“, '
        'kann der Zähler zurückgesetzt werden. Gut farmen lässt es sich in „Der letzte Ansturm“ (Elfenviertel Denerim) oder „Der letzte Strohhalm“ (Palastviertel) – speichern, '
        '„Position halten“ und Fernkampf helfen.')
STUFE20 = 'Abkürzung: In „Die Golems von Amgarrak“ (und Awakening/Hexenjagd) startest du direkt auf Stufe 20 – das spart ganze Durchgänge.'
ROMANZE = 'Romanzen lassen sich über mehrere Durchgänge verteilen. Geschenke helfen beim Vertrauen – siehe Platin-Checkliste „Geschenke“.'

# (Name, Stufe, Beschreibung, Voraussetzung, Tipp, Kategorie, Gruppe, verpassbar)
T = [
    ('Die Ultimative Belohnung', 'platin', 'Erhalte alle Bronze-, Silber- und Gold-Trophäen des Hauptspiels.', 'Alle 50 Hauptspiel-Trophäen (ohne DLC).', 'Kommt automatisch mit der letzten Trophäe.', 'Platin', H, False),
    ('Der Letzte deiner Linie', 'bronze', 'Schließe die Herkunft „Menschlicher Adeliger“ ab.', 'Herkunft Menschlicher Adeliger.', 'Quest „Die Schatzkammer der Couslands“ abschließen. Schurke wird empfohlen.', 'Herkünfte', H, True),
    ('Verderbt', 'bronze', 'Schließe die Herkunft „Dalish-Elf“ ab.', 'Herkunft Dalish-Elf.', 'Quest „Verlorene Geheimnisse der Ahnen“ spielen. Hinter dem Spiegel liegen wertvolle Gegenstände.', 'Herkünfte', H, True),
    ('Zwangsverpflichtet', 'bronze', 'Schließe die Herkunft „Stadtelf“ ab.', 'Herkunft Stadtelf.', 'Quest „Tag der Freude“ abschließen. Weiblich ist es etwas einfacher.', 'Herkünfte', H, True),
    ('Gequält', 'bronze', 'Schließe die Herkunft „Magier“ ab.', 'Herkunft Magier.', 'Jowans Flucht in „Gebunden durch Blut und Magie“ abschließen. Rasse und Geschlecht egal.', 'Herkünfte', H, True),
    ('Kastenlos', 'bronze', 'Schließe die Herkunft „Bürgerlicher Zwerg“ ab.', 'Herkunft Bürgerlicher Zwerg.', 'Quest „Berahts Gunst“ abschließen.', 'Herkünfte', H, True),
    ('Königsmörder', 'bronze', 'Schließe die Herkunft „Adeliger Zwerg“ ab.', 'Herkunft Adeliger Zwerg.', 'Kommt nach der Quest „Verbannung“. Unterwegs Gegenstände einsammeln.', 'Herkünfte', H, True),
    ('Der letzte Wächter', 'bronze', 'Meistere Ostagar.', 'Story.', 'Automatisch, wenn Duncan am Turm von Ishal fällt. Nach dem Ritual in der Korcari-Wildnis gibt es kein Zurück nach Ostagar.', 'Story', H, False),
    ('Standartenträger', 'bronze', 'Rekrutiere alle Verbündeten per Vertrag.', 'Menschen, Elfen und Zwerge rekrutiert.', 'Alle Vertragsverbündeten rekrutieren und danach in Denerim mit dem Arl das Gespräch mit Loghain beenden.', 'Story', H, False),
    ('Held von Redcliffe', 'bronze', 'Rette den Arl von Redcliffe.', 'Urne der heiligen Asche.', 'Die heilige Asche zu Bann Teagan bringen.', 'Story', H, False),
    ('Aufwiegler', 'bronze', 'Schließe die Hauptquest „Das Landthing“ ab.', 'Story.', 'Teil der Hauptquest. Loghain hier verschonen, falls du ihn für „Rekrutierer“ brauchst.', 'Story', H, False),
    ('Söldner', 'bronze', 'Erfülle 15 Aufträge vom Anschlagbrett.', 'Ein Durchgang.', 'Alle 15 im selben Durchgang. Sofort in Lothering beginnen, bevor die Dunkle Brut angreift; weitere Bretter in Denerim und Redcliffe.', 'Sonstiges', H, True),
    ('Rekrutierer', 'bronze', 'Rekrutiere alle Gruppenmitglieder.', 'Über mehrere Durchgänge möglich.',
     'Alistair, Morrigan, Hund, Leliana, Sten, Wynne, Oghren, Zevran und Loghain. Shale (DLC) wird nicht gebraucht. Loghain und Alistair schließen sich gegenseitig aus – über zwei Durchgänge verteilen.', 'Gefährten', H, True),
    ('Hoffnungsloser Romantiker', 'bronze', 'Erlebe alle möglichen Romanzen.', 'Alistair, Morrigan, Leliana und Zevran.', 'Über mehrere Durchgänge verteilbar (männlich und weiblich nötig). ' + ROMANZE, 'Romanzen', H, True),
    ('Perfektionist', 'bronze', 'Sieh alle vier Enden.', 'Mehrere Durchgänge.', 'Enden: Selbstopfer, Morrigans Ritual, Alistair opfert sich, Loghain opfert sich. Schaltet sich oft schon nach weniger Enden frei.', 'Enden', H, True),
    ('Gebildet', 'bronze', 'Verbessere ein Attribut, Talent oder einen Zauber per Buch.', 'Ein Buch.', 'Bücher gibt es bei Händlern unter Tränke/Verbände, z. B. beim Zwergenhändler Bodahn im Lager. Einmal benutzen reicht.', 'Sonstiges', H, True),
    ('Freund der Magie', 'bronze', 'Unterstütze im „Zerbrochenen Zirkel“ die Magier.', 'Turm des Zirkels.', 'Cullens Vorschlag ablehnen, Wynne unterstützen und Irving retten. Verwandelt Uldred Irving, ist die Trophäe weg.', 'Entscheidungen', H, True),
    ('Templergünstling', 'bronze', 'Unterstütze im „Zerbrochenen Zirkel“ die Templer.', 'Turm des Zirkels.', 'Das Recht der Auflösung vollstrecken oder Irving nicht retten.', 'Entscheidungen', H, True),
    ('Bestie', 'bronze', 'Unterstütze bei „Das Wesen der Bestie“ die Werwölfe.', 'Brecilianwald.', 'Den Werwölfen helfen (nicht Schattenreißer). Für den Weg über Windläufer: Überreden auf Expertenstufe 3, Klugheit 14.', 'Entscheidungen', H, True),
    ('Wilderer', 'bronze', 'Unterstütze bei „Das Wesen der Bestie“ die Elfen.', 'Brecilianwald.', 'Nach dem Teil mit Schattenreißer Zathrian im Dalish-Lager ansprechen und ihn überreden oder zwingen, den Fluch aufzuheben (danach Kampf).', 'Entscheidungen', H, True),
    ('Frevlerisch', 'bronze', 'Unterstütze den Andraste-Kult (Urne).', 'Urne der heiligen Asche.', 'Vater Kolgrim sagen, dass du die Asche zerstörst, Drachenblut auf die Asche gießen und den Wächter besiegen.', 'Entscheidungen', H, True),
    ('Zeremonienmeister', 'bronze', 'Trotze dem Andraste-Kult (Urne).', 'Urne der heiligen Asche.', 'Kolgrim sagen, dass du die Asche nicht zerstörst, und nach dem Erreichen der Asche die Gabe nehmen.', 'Entscheidungen', H, True),
    ('Bhelens Verbündeter', 'bronze', 'Unterstütze in „Ein Paragon der anderen Art“ Bhelen.', 'Orzammar.', 'Bhelen zum König krönen. Die Turnierseite ist egal.', 'Entscheidungen', H, True),
    ('Harrowmonts Verbündeter', 'bronze', 'Unterstütze in „Ein Paragon der anderen Art“ Harrowmont.', 'Orzammar.', 'Harrowmont zum König krönen. Die Turnierseite ist egal.', 'Entscheidungen', H, True),
    ('Befreier', 'bronze', 'Zerstöre den Amboss der Leere.', 'Tiefe Wege.', 'Caridins Seite wählen und den Amboss zerstören. Danach schwerer Kampf gegen Branka; Oghren mag das nicht.', 'Entscheidungen', H, True),
    ('Pragmatiker', 'bronze', 'Bewahre den Amboss der Leere.', 'Tiefe Wege.', 'Brankas Seite wählen und den Amboss bewahren. Gefährten sind dagegen; danach Kampf gegen Caridin.', 'Entscheidungen', H, True),
    ('Schläger', 'bronze', 'Füge mit dem Hauptcharakter mit einem Schlag 250 Schaden zu.', 'Passende Fähigkeit.',
     'Magier: Manastoß (mehr Schaden, je mehr Mana dem Gegner fehlt). Schurke: Pfeil der Vernichtung mit hoher Geschicklichkeit. Krieger: Letzter Streich mit hoher Ausdauer. In den DLCs mit hoher Stufe leichter.', 'Sonstiges', H, True),
    ('Blutbefleckt', 'bronze', 'Schließe eine Herkunft ab, ohne dass dein Held im Kampf fällt.', 'Eine Herkunft.', 'Den Helden in der Herkunftsgeschichte am Leben halten – auf normal meist einfach.', 'Herkünfte', H, True),
    ('Reisender', 'bronze', 'Besuche alle Gebiete.', 'Ein Durchgang.',
     'Alle Orte des Hauptspiels in einem Durchgang besuchen – jeder einzelne Raum zählt; DLC- und Herkunftsorte zählen nicht. Die oft vergessenen Orte stehen in der Platin-Checkliste.', 'Erkundung', H, True),
    ('Pilger', 'bronze', 'Erfülle eine Aufgabe vom Anschlagbrett der Kirche.', 'Keine.', 'Das Brett der Kirche steht im ersten Dorf nach Morrigans Beitritt (Lothering), rechts unten vor der Kirche.', 'Sonstiges', H, True),
    ('Grauer Wächter', 'bronze', 'Vernichte 100 Dunkle Brut.', 'Keine.', 'Verbuggt. ' + KILL, 'Dunkle Brut', H, False),
    ('Bastler', 'bronze', 'Stelle einen Gegenstand her.', 'Kräuterkunde oder Morrigan.', 'Morrigan kann Tränke brauen: Fertigkeit auf eine Taste legen, Kräuter aus der Umgebung und eine Flasche vom Händler.', 'Sonstiges', H, True),
    ('Überzeuger', 'bronze', 'Bestehe fünf schwierige Überzeugungsversuche.', 'Fertigkeit Überreden; ein Durchgang.', 'Fertigkeit Überreden lernen und immer die Überreden-Option wählen. Hohe Stufe braucht Klugheit 18. Im selben Durchgang.', 'Dialoge', H, True),
    ('Silberzunge', 'bronze', 'Bestehe 25 schwierige Überzeugungsversuche.', 'Fertigkeit Überreden; ein Durchgang.', 'Wie „Überzeuger“, nur 25 Erfolge im selben Durchgang. Überreden-Proben sind häufig.', 'Dialoge', H, True),
    ('Rüpel', 'bronze', 'Bestehe fünf schwierige Einschüchterungsversuche.', 'Ein Durchgang.', 'Krieger nutzen Stärke, Magier Magie; Klugheit hilft. Einschüchtern ist seltener und hat härtere Folgen.', 'Dialoge', H, True),
    ('Bedrohlich', 'bronze', 'Bestehe 10 schwierige Einschüchterungsversuche.', 'Ein Durchgang.', 'Wie „Rüpel“, mit 10 Erfolgen im selben Durchgang.', 'Dialoge', H, True),
    ('Erster Ritter', 'bronze', 'Erlebe die Romanze mit Alistair.', 'Weiblicher Held.', 'Alistair oft in der Gruppe haben, respektvoll über Duncan sprechen und in seiner Nähe nichts Unmoralisches tun (z. B. die Ehrwürdige Mutter bedrohen, die Asche entweihen). ' + ROMANZE, 'Romanzen', H, True),
    ('Wildgewordene Hexe', 'bronze', 'Erlebe die Romanze mit Morrigan.', 'Männlicher Held.', 'Im Lager über ihre Kindheit und Kräfte reden. Nach dem schwarzen Grimoire aus dem Zirkel und nach Flemeth folgen weitere Gespräche. Wichtig: Steigt ihre Zuneigung über 90, ist die Option weg. ' + ROMANZE, 'Romanzen', H, True),
    ('Lässiger Liebhaber', 'bronze', 'Erlebe die Romanze mit Zevran.', 'Beliebiges Geschlecht.', 'Auf seine Andeutungen eingehen, dann kommt die Einladung ins Zelt. Bei zu hoher Zuneigung wird daraus ernste Liebe ohne Zeltangebot. Dreier zählen nicht. ' + ROMANZE, 'Romanzen', H, True),
    ('Wein, Weib und Gesang', 'bronze', 'Erlebe die Romanze mit Leliana.', 'Beliebiges Geschlecht (männlich leichter).', 'Gute Taten in ihrer Nähe, Verständnis für ihre Vergangenheit. Weiblich zuerst 50 Vertrauen. Nach ihrer Quest „Marjolaine“ wieder reden; fürs Zelt braucht es Vertrauen 100. ' + ROMANZE, 'Romanzen', H, True),
    ('Veteran', 'bronze', 'Erlerne eine Spezialisierung.', 'Stufe 7.', 'Punkte gibt es auf Stufe 7 und 14. Freischalten per Handbuch vom Händler oder hohes Vertrauen beim Lehrer (Alistair: Templer, Wynne: Geistheiler, Leliana: Barde).', 'Sonstiges', H, True),
    ('Elite', 'bronze', 'Erlerne zwei Spezialisierungen.', 'Stufe 14.', 'Magier: Arkaner Krieger, Blutmagier, Formwandler, Geistheiler. Krieger: Berserker, Templer, Plünderer, Champion. Schurke: Barde, Duellant, Assassine, Waldläufer.', 'Sonstiges', H, True),
    ('Verteidiger', 'bronze', 'Rette in „Die letzte Schlacht“ mindestens die Hälfte deiner Truppen.', 'Finale.', 'Die Verbündeten sind schwach – auf niedrigerem Schwierigkeitsgrad spielen und Verluste im Blick behalten.', 'Story', H, True),
    ('Waffenmeister', 'silber', 'Bringe einen Krieger auf Stufe 20.', 'Krieger.', 'Viel Stärke und Ausdauer, etwas Geschicklichkeit (vor allem bei zwei Waffen). ' + STUFE20, 'Klassen', H, True),
    ('Schatten', 'silber', 'Bringe einen Schurken auf Stufe 20.', 'Schurke.', 'Stärke und Klugheit, dazu Geschicklichkeit und etwas Ausdauer. ' + STUFE20, 'Klassen', H, True),
    ('Erzmagier', 'silber', 'Bringe einen Magier auf Stufe 20.', 'Magier.', 'Magie und Willenskraft; als Arkaner Krieger zusätzlich Stärke, etwas Ausdauer. ' + STUFE20, 'Klassen', H, True),
    ('Meisterwächter', 'silber', 'Vernichte 500 Dunkle Brut.', 'Ein Durchgang.', 'Verbuggt. ' + KILL, 'Dunkle Brut', H, True),
    ('Drachentöter', 'silber', 'Besiege den Hohen Drachen an der Urne.', 'Asche bewahrt.', 'Der Drache skaliert nicht mit deiner Stufe – erst auf Stufe 20 angehen. Nach dem Tempel den Gong schlagen (nur wenn du die Asche bewahrst). Wynne zum Wiederbeleben mitnehmen.', 'Story', H, True),
    ('Verderbnis-Bezwinger', 'gold', 'Vernichte 1000 Dunkle Brut.', 'Ein Durchgang.', 'Verbuggt. ' + KILL, 'Dunkle Brut', H, True),
    ('Das Ultimative Opfer', 'gold', 'Opfere dich für die Verteidigung Fereldens.', 'Finale.', 'Morrigans Angebot ablehnen und dich selbst, Alistair oder Loghain opfern. Lässt sich mit „Ein dunkles Versprechen“ kombinieren.', 'Enden', H, True),
    ('Ein dunkles Versprechen', 'gold', 'Besiege den Erzdämon und überlebe dank Morrigans Ritual.', 'Finale.', 'Am Abend vor der Schlacht Morrigans Ritual zustimmen. Morrigan muss in der Gruppe sein und dein Held den Erzdämon töten.', 'Enden', H, True),
    # DLC
    ('Meister des Gipfels', 'bronze', 'Schließe „Soldatengipfel“ ab.', 'DLC „Wächter-Festung“.', 'Levi Dryden im Lager ansprechen und Hilfe zusagen. Die Trophäe kommt nach der Entscheidung über Avernus und dem Schließen des Risses.', 'Wächter-Festung', WF, False),
    ('Diabolist', 'bronze', 'Nutze Avernus’ Forschung zu deinem Vorteil.', 'DLC „Wächter-Festung“.', 'Kurz vor dem Forschungsbereich steht eine Flasche mit bearbeitetem Blut der Dunklen Brut – trinken.', 'Wächter-Festung', WF, False),
    ('Fels in der Brandung', 'bronze', 'Schließe „Der Golem in Honnleath“ ab.', 'DLC „In Stein gefangen“.', 'Kontrollstab beim Händler am Sulcher Pass kaufen, die Questreihe in Honnleath beenden und das Aktivierungswort benutzen.', 'In Stein gefangen', SP, False),
    ('Wehklage des Steins', 'bronze', 'Schließe „Die Erinnerungen eines Golems“ ab.', 'Shale in der Gruppe.', 'Shale mit zu Caridin nehmen oder nach Orzammar ihr Vertrauen gewinnen. Ist Shale beim Amboss der Leere dabei, muss der Amboss zerstört werden.', 'In Stein gefangen', SP, True),
    ('Siegreich im Krieg', 'bronze', 'Besiege den Oger, der König Cailan getötet hat.', 'DLC „Rückkehr nach Ostagar“.', 'Gegen Ende den Genlock-Nekromanten besiegen, der den Oger wiederbelebt.', 'Rückkehr nach Ostagar', RO, False),
    ('Die Erweckung', 'gold', 'Schließe Awakening ab.', 'DLC „Awakening“.', 'Kommt nach dem Sieg über „die Mutter“ am Ende.', 'Awakening', AW, False),
    ('Die standhafte Wacht', 'bronze', 'Erwirb alle Aufwertungen für Vigils Wacht.', 'Awakening.', 'Zusagen, die Mauern auszubauen, Granit im Wending-Wald holen, Erze und Silberit besorgen. Die Silberit-Mine ist nach dem Story-Ende nicht mehr voll betretbar.', 'Awakening', AW, True),
    ('Kommandant der Grauen Wächter', 'bronze', 'Bringe den Hauptcharakter auf Stufe 30.', 'Awakening.', 'Bekannte Schleife bei den Schmugglern in Amaranthine bringt wiederholt 15 Gold und 500 EP. Die Quest bleibt bis zur Verteidigung offen.', 'Awakening', AW, False),
    ('Retter von Kal’Hirol', 'bronze', 'Vernichte die Brutmütter.', 'Awakening.', 'Auf die Ketten an den Rändern der Grube zielen, nicht auf die Tentakel. Das Kreismenü hilft beim Anvisieren.', 'Awakening', AW, False),
    ('Blinde Rache', 'bronze', 'Entkomme aus den Silberitminen.', 'Awakening.', 'Durch die Minen kämpfen und am Ende die beiden Drachen besiegen.', 'Awakening', AW, False),
    ('Hochmut kommt vor dem Fall', 'bronze', 'Besiege die Baronin.', 'Awakening.', 'In den Schwarzmarschen bis zur Baronin vordringen, sie zur Rückkehr zwingen und in Dämonengestalt besiegen.', 'Awakening', AW, False),
    ('Amaranthines letzte Hoffnung', 'bronze', 'Rette die Stadt Amaranthine.', 'Awakening, Finale.', 'Am Ende Amaranthine statt Vigils Wacht unterstützen.', 'Awakening', AW, True),
    ('Hüter der Wacht', 'bronze', 'Rette Vigils Wacht.', 'Awakening, Finale.', 'Am Ende Vigils Wacht statt Amaranthine unterstützen (zweiter Durchgang oder Speicherstand).', 'Awakening', AW, True),
    ('Der Untergang von Thedas', 'bronze', 'Erschlage den letzten Grauen Wächter Fereldens.', 'DLC „Die Chroniken der Dunklen Brut“.', 'Kommt automatisch im Spielverlauf.', 'Chroniken der Dunklen Brut', DC, False),
    ('Herr der Knechte', 'bronze', 'Gewinne maximales Vertrauen bei allen Knecht-Arten.', 'Chroniken der Dunklen Brut.', 'Pro Durchlauf höchstens drei Knechte gleichzeitig. Geschenke und der Marktplatz in Denerim beschleunigen es.', 'Chroniken der Dunklen Brut', DC, True),
    ('Beschützer des Ogers', 'silber', 'Halte den ersten Oger während des ganzen Moduls am Leben.', 'Chroniken der Dunklen Brut.', 'Der Oger verlässt die Gruppe zeitweise – später an einem Tor wieder anwerben. Ein Hurlock-Gesandter mit Heilzauber hilft.', 'Chroniken der Dunklen Brut', DC, False),
    ('Wendepunkt', 'bronze', 'Höre Lelianas Version des Verrats.', 'DLC „Lelianas Lied“.', 'Kommt automatisch nach Abschluss.', 'Lelianas Lied', LS, False),
    ('Provokateur', 'bronze', 'Finde alle sechs Teile der Kampfrüstung.', 'Lelianas Lied.', 'Fundorte: Marktplatz, Anwesen des Adeligen, Kerker und Kirche.', 'Lelianas Lied', LS, True),
    ('Rachefeldzug', 'bronze', 'Ruiniere die Karriere von Hauptmann Emas.', 'Lelianas Lied.', 'Gleich am Anfang fünf markierte Gegenstände Emas, dem Hauptmann der Wache, unterjubeln.', 'Lelianas Lied', LS, True),
    ('Schnitter', 'bronze', 'Besiege den Ernter.', 'DLC „Die Golems von Amgarrak“.', 'Der härteste Boss des Spiels. Empfohlen: Magier als Arkaner Krieger mit Tank-Ausrichtung.', 'Golems von Amgarrak', GA, False),
    ('Sensenmann', 'bronze', 'Besiege den Ernter auf „Schwer“ oder „Albtraum“.', 'Golems von Amgarrak.', 'Schwierigkeit beim Betreten der Schmiede vor dem Kampf umstellen, sonst neu laden.', 'Golems von Amgarrak', GA, False),
    ('Bruchstücke eines Geheimnisses', 'bronze', 'Sammle alle Forschungsnotizen in Amgarrak.', 'Golems von Amgarrak.',
     'Die Notizen liegen in vier „Welten“, zwischen denen du per Schalter wechselst: blaue Welt – zwei in der ersten Kammer, in die du dem Ernter folgst; grüne Welt – zwei in der grünen Kammer; '
     'rote Welt – rechts neben der Schmiede führt ein Gang zur Notiz; reale Welt – eine weitere (Ort im Leitfaden nicht genannt). Jede Notiz gibt dem Golem neue Fertigkeiten.', 'Golems von Amgarrak', GA, False),
    ('Varterrals Sturz', 'bronze', 'Besiege den Varterral auf „Schwer“ oder „Albtraum“.', 'DLC „Hexenjagd“.', 'Schwierigkeit kurz vor dem großen Platz umstellen, nachdem die Kultisten tot sind. Ein importierter starker Charakter hilft.', 'Hexenjagd', HJ, False),
    ('Hexenjäger', 'bronze', 'Schließe Hexenjagd ab.', 'Hexenjagd.', 'Kommt automatisch am Ende.', 'Hexenjagd', HJ, False),
    ('Eine Zeit aus Holz und Stein', 'bronze', 'Finde alle vier Einträge des Kodex „Briefe aus der Vergangenheit“.', 'Hexenjagd, Cadash-Thaig.',
     '1: Kiste hinter dem grünen Hügel links vom ersten Artefakt (nach dem Kampf am zweiten magischen Wirbel). 2: Knochenberg in einer Sackgasse rechts zwischen zweitem und drittem Artefakt. '
     '3: Knochenberg rechts im Wirbel vor dem dritten Artefakt. 4: Papierfetzen an einem Holzpfahl rechts nach der Brücke hinter dem dritten Artefakt.', 'Hexenjagd', HJ, True),
    ('Hinter dem Spiegel', 'bronze', 'Schließe das Wahrsageritual im Cadash-Thaig ab.', 'Alle Artefakte gefunden.', 'Ritual starten und alle erscheinenden niederen Schatten besiegen – die Trophäe kommt mit dem letzten. Belohnung u. a. der Bogen „Die Sorgen von Arlathan“.', 'Hexenjagd', HJ, False),
]
TR = [{'id': f'da_{n:02d}', 'psn_id': None, 'name': a, 'stufe': b, 'gs': None, 'beschreibung': c, 'voraussetzung': d, 'tipp': e, 'kategorie': f, 'gruppe': g, 'verpassbar': v}
      for n, (a, b, c, d, e, f, g, v) in enumerate(T)]
hz = {s: sum(1 for t in TR if t['stufe'] == s and t['gruppe'] == H) for s in ('platin', 'gold', 'silber', 'bronze')}
assert hz == {'platin': 1, 'gold': 3, 'silber': 5, 'bronze': 42}, hz
assert len(TR) == 51 + 26, len(TR)

GRUPPEN = [{'id': H, 'name': 'Hauptspiel', 'psn': 'default'}, {'id': SP, 'name': 'DLC: In Stein gefangen', 'psn': '001'}, {'id': WF, 'name': 'DLC: Wächter-Festung', 'psn': '002'},
           {'id': RO, 'name': 'DLC: Rückkehr nach Ostagar', 'psn': '003'}, {'id': AW, 'name': 'DLC: Awakening', 'psn': '004'}, {'id': DC, 'name': 'DLC: Die Chroniken der Dunklen Brut', 'psn': '005'},
           {'id': LS, 'name': 'DLC: Lelianas Lied', 'psn': '006'}, {'id': GA, 'name': 'DLC: Die Golems von Amgarrak', 'psn': '007'}, {'id': HJ, 'name': 'DLC: Hexenjagd', 'psn': '008'}]
ROADMAP = [
    {'titel': '1. Durchgang – z. B. Magier (männlich)', 'text': 'Herkunft Magier. Morrigan-Romanze (Zuneigung nicht über 90!), Ende mit Morrigans Ritual + Selbstopfer kombinieren. Entscheidungen A: Magier unterstützen, Werwölfe, Asche bewahren (Drache auf Stufe 20), Bhelen, Amboss zerstören. '
     'In diesem Durchgang auch: 15 Aufträge, „Reisender“ (alle Orte), 25 Überzeugungen, 10 Einschüchterungen, 1000 Dunkle Brut vor dem Endboss, zwei Spezialisierungen.'},
    {'titel': '2. Durchgang – z. B. Schurke (weiblich)', 'text': 'Andere Herkunft (z. B. Menschlicher Adeliger). Alistair-Romanze, Zevran- oder Leliana-Romanze. Entscheidungen B: Templer, Elfen, Asche entweihen, Harrowmont, Amboss bewahren. '
     'Loghain verschonen und rekrutieren (statt Alistair). Ende: Alistair oder Loghain opfert sich.'},
    {'titel': '3. Durchgang – Krieger', 'text': 'Restliche Romanze und Enden, Krieger auf Stufe 20. Wer Awakening, Golems von Amgarrak oder Hexenjagd besitzt, startet dort direkt auf Stufe 20 und spart Durchgänge für die Klassen-Trophäen.'},
    {'titel': '4. Restliche Herkünfte', 'text': 'Alle sechs Herkünfte nur bis zum Ende der Herkunftsgeschichte anspielen (Trophäe kommt dann). „Blutbefleckt“ geht dabei nebenbei.'},
    {'titel': '5. DLCs (optional)', 'text': 'Wächter-Festung, In Stein gefangen und Rückkehr nach Ostagar im Hauptspiel. Awakening, Chroniken, Lelianas Lied, Golems und Hexenjagd separat. Awakening nicht mitten in der Kampagne installieren.'},
]
HINWEISE = [
    'Hauptspiel: 51 Trophäen (1 Platin, 3 Gold, 5 Silber, 42 Bronze), komplett offline. DLCs: 26 weitere Trophäen. Doppel-Platin über die internationale und die japanische Version möglich.',
    'Viele Trophäen sind verpassbar (Entscheidungen, Romanzen, Zähler pro Durchgang). Ideal sind drei Durchgänge plus die übrigen Herkünfte.',
    'Verbuggt: „Grauer Wächter“, „Meisterwächter“, „Verderbnis-Bezwinger“ – Spiel immer über „Spiel beenden“ verlassen, nicht über die PS-Taste.',
    'Je einen Magier, Schurken und Krieger sowie männliche und weibliche Helden spielen – für Stufe-20- und Romanzen-Trophäen.',
]
json.dump({'spiel': 'dao', 'psn_suche': 'Dragon Age: Origins', 'forum_url': FORUM, 'standard_version': 'ps3',
           'zusammenfassung': '51 Trophäen im Hauptspiel · 1 Platin · 3 Gold · 5 Silber · 42 Bronze · dazu 26 DLC-Trophäen · offline',
           'gruppen': GRUPPEN, 'roadmap': ROADMAP, 'hinweise': HINWEISE, 'trophaeen': TR}, open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------------------ Bilder (Geschenk-Symbole) aus der Fandom-Kopie
BILD = OUT / 'bilder'
if BILD.exists():
    shutil.rmtree(BILD)
BILD.mkdir()
IMGS = FD / 'static.wikia.nocookie.net' / 'dragonage' / 'images'
BESTE = {}
if IMGS.exists():
    for p in IMGS.rglob('*'):
        if p.is_file():
            t = p.relative_to(IMGS).parts
            if len(t) >= 4:
                m = re.match(r'(\d+)_', p.name)
                w = int(m.group(1)) if m and 'scale-to-width' in str(p) else 400
                if w > 120:
                    w = 120 - w / 1000
                if t[2] not in BESTE or w > BESTE[t[2]][0]:
                    BESTE[t[2]] = (w, p)


def bild(img, sid):
    if not img:
        return None
    m = re.search(r'/images/./../([^/]+)/', img)
    p = BESTE.get(m.group(1), (0, None))[1] if m else None
    if not p:
        return None
    ziel = BILD / (sid + (p.suffix if p.suffix in ('.png', '.webp', '.jpg') else '.webp'))
    shutil.copyfile(p, ziel)
    return '/inhalt/dao/bilder/' + ziel.name


def slug(s):
    return re.sub(r'[^a-z0-9]+', '_', s.lower().replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')).strip('_')[:38]


GES = json.load(open(HIER / 'dao_geschenke_raw.json', encoding='utf-8'))
geschenke = []
for g in GES:
    sid = 'g_' + slug(g['name'])
    e = {'id': sid, 'name': g['name'], 'region': DD.GEFAEHRTE.get(g['gruppe'], g['gruppe']), 'ort': DD.ORT.get(g['loc'], g['loc']),
         'hinweis': 'Spezielles Geschenk: +10 Zuneigung (mit abnehmender Wirkung).' if 'Plot Item' not in g['loc'] else 'Quest-Geschenk mit besonderer Wirkung.'}
    b = bild(g['img'], sid)
    if b:
        e['bild'] = b
    geschenke.append(e)

REISEN = ['Lothering: Taverne „Danes Zuflucht“', 'Redcliffe: Schmiede', 'Redcliffe: Dwyns Haus', 'Redcliffe: Kaitlyns Haus', 'Redcliffe: Kaitlyns Haus, Obergeschoss', 'Redcliffe: Taverne',
          'Redcliffe: Gemischtwarenladen', 'Haven: Laden', 'Haven: Haus', 'Orzammar: Halle der Bewahrer', 'Orzammar: Figors Laden', 'Orzammar: Janars Rüstungsschmiede', 'Orzammar: Tornai-Gelände',
          'Denerim: Die Perle', 'Denerim: Taverne „Zum Müden Adeligen“', 'Denerim: Wunder von Thedas', 'Denerim: Lagerhaus', 'Denerim: Wades Laden', 'Denerim: Waisenhaus im Gesindeviertel',
          'Denerim: die drei Seitengassen der Aufgabe „Das Gesetz der Gassen“', 'Endkampf: Dach von Fort Drakon']
BRIEFE = [('Wades Laden (Marktviertel Denerim)', 'In einer der Truhen im Laden.'), ('Die Perle (Denerim)', 'Truhe in einem der kleineren Räume.'),
          ('Anwesen von Arl Eamon (Denerim)', 'Truhe im Schlafzimmer.'), ('Dalish-Lager (Brecilianwald)', 'Truhe nahe Varathorn.'),
          ('Obere Ruinen (Brecilianwald)', 'Den südlichen versteckten Gang untersuchen.'), ('Königspalast (Diamantviertel, Orzammar)', 'Verschlossene Truhe in einem kleineren Raum im Ostteil des Palasts.'),
          ('Versteck der Carta (Gemeinviertel, Orzammar)', 'Jarvia besiegen und ihr Büro durchsuchen.'), ('Taverne „Die verwöhnte Prinzessin“ (Calenhad-See)', 'Verschlossene Truhe in der Taverne aufbrechen.'),
          ('Dorf Redcliffe', 'Truhe in der Windmühle auf dem Hügel.'), ('Keller von Schloss Redcliffe', 'Truhe im Kellerbereich zwischen Hauptebene und Burghof.'),
          ('Quartiere der Erfahrenen Magier (Turm des Zirkels)', 'Verschlossene Truhe in einem der östlichen Räume.'), ('Haven', 'Truhe in einer der Hütten.')]
MACHT = [('Grab im Westlichen Brecilianwald', 'Im zentralen Teil des Gebiets.'), ('Sessel in den Lehrlingsquartieren (Turm des Zirkels)', 'Im mittleren Raum. Auf PS3/Xbox 360 manchmal verbuggt – aus einem anderen Winkel versuchen.'),
         ('Altar im Ortan-Thaig', 'Auch Ort der Quest „Zerrissen“ (Orzammar).'), ('Großer Baum im Gesindeviertel (Denerim)', 'Das Gesindeviertel öffnet sich erst im Storyverlauf (nach der Ankunft mit Arl Eamon in Denerim).')]
RUCK = [('Quartiermeister in Ostagar (1)', 'Ersten Rucksack VOR der Abgabe von Duncans Gegenständen aus der Korcari-Wildnis kaufen.', True),
        ('Quartiermeister in Ostagar (2)', 'Zweiten Rucksack NACH dem Ritual, aber VOR dem Turm von Ishal kaufen – später kein Zurück.', True),
        ('Bodahn im Lager', '', False), ('Quartiermeister im Turm des Zirkels', '', False), ('Varathorn im Dalish-Lager', '', False), ('Gorim im Marktviertel von Denerim', '', False)]

KAT = [
    {'id': 'durchgaenge', 'name': 'Herkünfte & Klassen', 'kurz': 'H', 'farbe': '#c0392b', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Alle sechs Herkünfte und alle drei Klassen auf Stufe 20.',
     'eintraege': [{'id': 'h_' + slug(n), 'name': n, 'ort': t, 'hinweis': ''} for n, t in [('Menschlicher Adeliger', 'Der Letzte deiner Linie'), ('Dalish-Elf', 'Verderbt'), ('Stadtelf', 'Zwangsverpflichtet'),
                                                                                         ('Magier', 'Gequält'), ('Bürgerlicher Zwerg', 'Kastenlos'), ('Adeliger Zwerg', 'Königsmörder'),
                                                                                         ('Krieger auf Stufe 20', 'Waffenmeister'), ('Schurke auf Stufe 20', 'Schatten'), ('Magier auf Stufe 20', 'Erzmagier')]]},
    {'id': 'gefaehrten', 'name': 'Gefährten & Romanzen', 'kurz': 'G', 'farbe': '#d4a24c', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Für „Rekrutierer“ und „Hoffnungsloser Romantiker“ – über Durchgänge verteilbar.',
     'eintraege': [{'id': 'r_' + slug(n), 'name': 'Rekrutiert: ' + n, 'ort': 'Rekrutierer', 'hinweis': h} for n, h in [('Alistair', ''), ('Morrigan', ''), ('Hund', ''), ('Leliana', ''), ('Sten', ''), ('Wynne', ''), ('Oghren', ''), ('Zevran', ''), ('Loghain', 'Schließt Alistair aus')]] +
                  [{'id': 'ro_' + slug(n), 'name': 'Romanze: ' + n, 'ort': t, 'hinweis': h} for n, t, h in [('Alistair', 'Erster Ritter', 'Nur weiblich'), ('Morrigan', 'Wildgewordene Hexe', 'Nur männlich, Zuneigung max. 90'),
                                                                                                          ('Zevran', 'Lässiger Liebhaber', ''), ('Leliana', 'Wein, Weib und Gesang', 'Vertrauen 100 nach „Marjolaine“')]]},
    {'id': 'entscheidungen', 'name': 'Entscheidungen & Enden', 'kurz': 'E', 'farbe': '#8e44ad', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Jedes Paar schließt sich in einem Durchgang gegenseitig aus.',
     'eintraege': [{'id': 'e_' + slug(n), 'name': n, 'ort': o, 'hinweis': h} for n, o, h in [
         ('Magier unterstützt', 'Freund der Magie', 'Zerbrochener Zirkel'), ('Templer unterstützt', 'Templergünstling', 'Zerbrochener Zirkel'), ('Werwölfe unterstützt', 'Bestie', 'Wesen der Bestie'),
         ('Elfen unterstützt', 'Wilderer', 'Wesen der Bestie'), ('Asche entweiht', 'Frevlerisch', 'Urne'), ('Asche bewahrt', 'Zeremonienmeister', 'Urne'), ('Bhelen gekrönt', 'Bhelens Verbündeter', 'Orzammar'),
         ('Harrowmont gekrönt', 'Harrowmonts Verbündeter', 'Orzammar'), ('Amboss zerstört', 'Befreier', 'Tiefe Wege'), ('Amboss bewahrt', 'Pragmatiker', 'Tiefe Wege'),
         ('Ende: Selbstopfer', 'Das Ultimative Opfer', ''), ('Ende: Morrigans Ritual', 'Ein dunkles Versprechen', ''), ('Ende: Alistair opfert sich', 'Perfektionist', ''), ('Ende: Loghain opfert sich', 'Perfektionist', '')]]},
    {'id': 'reisender', 'name': 'Reisender – oft vergessene Orte', 'kurz': 'R', 'farbe': '#27ae60', 'trophaee': None, 'quelle': 'trophies.de-Leitfaden (Kurzliste)',
     'beschreibung': 'Alle Gebiete in einem Durchgang – jeder Raum zählt. Diese Orte werden am häufigsten verpasst.',
     'eintraege': [{'id': f'rs_{i:02d}', 'name': n, 'ort': n.split(':')[0], 'hinweis': ''} for i, n in enumerate(REISEN, 1)]},
    {'id': 'zaehler', 'name': 'Zähler', 'kurz': '#', 'typ': 'zaehler', 'farbe': '#95a5a6', 'trophaee': None, 'quelle': 'eigener Leitfaden', 'beschreibung': 'Pro Durchgang eintragen.',
     'eintraege': [{'id': 'z_brut', 'name': 'Dunkle Brut (Hauptcharakter)', 'ziel': 1000, 'ort': 'Grauer Wächter · Meisterwächter · Verderbnis-Bezwinger', 'hinweis': ''},
                   {'id': 'z_brett', 'name': 'Aufträge vom Anschlagbrett', 'ziel': 15, 'ort': 'Söldner', 'hinweis': ''},
                   {'id': 'z_ueber', 'name': 'Schwierige Überzeugungen', 'ziel': 25, 'ort': 'Überzeuger · Silberzunge', 'hinweis': ''},
                   {'id': 'z_einsch', 'name': 'Schwierige Einschüchterungen', 'ziel': 10, 'ort': 'Rüpel · Bedrohlich', 'hinweis': ''},
                   {'id': 'z_spez', 'name': 'Spezialisierungen', 'ziel': 2, 'ort': 'Veteran · Elite', 'hinweis': ''}]},
    {'id': 'geschenke', 'name': 'Geschenke je Gefährte', 'kurz': '♥', 'farbe': '#e74c3c', 'trophaee': None, 'quelle': 'Dragon-Age-Wiki (Gifts (Origins)), übersetzt',
     'beschreibung': 'Persönliche Geschenke bringen viel Zuneigung (Wirkung nimmt mit jedem weiteren Geschenk ab) – wichtig für die Romanzen. Namen englisch wie im Wiki.', 'eintraege': geschenke},
    {'id': 'briefe', 'name': 'Liebesbriefe (Nebenquest)', 'kurz': 'L', 'farbe': '#f39c12', 'trophaee': None, 'quelle': 'gamepressure.com, übersetzt',
     'beschreibung': 'Nebenquest „Korrespondenz-Unterbrechung“ vom Wirt im „Müden Adeligen“ (Denerim): 12 Liebesbriefe, meist in verschlossenen Truhen – Schlossknacken lernen.',
     'eintraege': [{'id': f'lb_{i:02d}', 'name': f'Brief {i}: {o}', 'ort': t, 'hinweis': ''} for i, (o, t) in enumerate(BRIEFE, 1)]},
    {'id': 'macht', 'name': 'Orte der Macht (Nebenquest)', 'kurz': 'M', 'farbe': '#3498db', 'trophaee': None, 'quelle': 'gamepressure.com, übersetzt',
     'beschreibung': 'Nebenquest des Magierkollektivs (Anschlagbrett an den Docks des Calenhad-Sees): vier Orte aufsuchen.',
     'eintraege': [{'id': f'om_{i}', 'name': o, 'ort': t, 'hinweis': ''} for i, (o, t) in enumerate(MACHT, 1)]},
    {'id': 'rucksaecke', 'name': 'Rucksäcke', 'kurz': 'B', 'farbe': '#a0785a', 'trophaee': None, 'quelle': 'gamepressure.com, übersetzt',
     'beschreibung': 'Jeder Rucksack bringt 10 Inventarplätze. Die beiden aus Ostagar sind verpassbar.',
     'eintraege': [{'id': f'rk_{i}', 'name': n, 'ort': t or 'Kaufen.', 'hinweis': '⚠ Verpassbar' if v else ''} for i, (n, t, v) in enumerate(RUCK, 1)]},
]
json.dump({'spiel': 'dao', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

# ------------------------------------------------------------ Kodex: Unique-Ausrüstung & Sets
UN = json.load(open(HIER / 'dao_unique_raw.json', encoding='utf-8'))
GR = {'One-handed': 'Einhandwaffen', 'Two-handed': 'Zweihandwaffen', 'Staff': 'Stäbe', 'Bow': 'Bögen & Armbrüste', 'Clothing': 'Kleidung', 'Light armor': 'Leichte Rüstung',
      'Heavy armor': 'Schwere Rüstung', 'Massive armor': 'Massive Rüstung', 'Accessories': 'Accessoires', 'Light armor sets': 'Sets: leicht', 'Medium armor sets': 'Sets: mittel',
      'Heavy armor sets': 'Sets: schwer', 'Massive armor sets': 'Sets: massiv', 'Miscellaneous item sets': 'Sets: Sonstige', 'Shale-specific item sets': 'Sets: Shale'}
uniq, sets, ids = [], [], set()
for i, (quelle, grp, d) in enumerate(UN):
    roh = re.sub(r'\s+', ' ', d.get('Name', ''))
    req = re.search(r'Requires: ([\d\-]+) (\w+)', roh)
    name = re.split(r' Requires:', roh)[0]
    mat = ''
    for m in sorted(DD.MAT, key=len, reverse=True):
        if name.endswith(' ' + m):
            name, mat = name[: -len(m) - 1], DD.MAT[m]
            break
    sid = slug(name)
    while sid in ids:
        sid += '_2'
    ids.add(sid)
    w = []
    if mat:
        w.append(('Material', mat))
    if req:
        w.append(('Voraussetzung', f'{req.group(1)} {DD.ATTR.get(req.group(2), req.group(2))}'))
    for k, v in d.items():
        if k in ('Name', 'Notes') or not v.strip():
            continue
        w.append((DD.KOPF.get(k, k), DD.wert(k, re.sub(r'\s+', ' ', v))))
    e = {'id': sid, 'name': name, 'g': slug(GR.get(grp, grp)), 'k': GR.get(grp, grp), 'w': w}
    if DD.FUND.get(i):
        e['n'] = [DD.FUND[i]]
    e['wiki'] = 'https://dragonage.fandom.com/wiki/' + ('Unique_equipment_(Origins)' if quelle == 'Unique' else 'Item_sets_(Origins)')
    (uniq if quelle == 'Unique' else sets).append(e)


def gruppen(ein):
    g = {}
    for e in ein:
        g.setdefault(e['g'], e['k'])
    return g


KO = OUT / 'kodex'
KO.mkdir(exist_ok=True)
Q = 'Daten: Dragon-Age-Wiki (dragonage.fandom.com, CC BY-SA), übersetzt. Gegenstandsnamen englisch wie im Wiki.'
json.dump({'titel': 'Unique-Ausrüstung', 'gruppen': gruppen(uniq), 'quelle': Q, 'eintraege': uniq}, open(KO / 'unique.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump({'titel': 'Ausrüstungssets', 'gruppen': gruppen(sets), 'quelle': Q, 'eintraege': sets}, open(KO / 'sets.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump({'kategorien': [{'id': 'unique', 'titel': 'Unique-Ausrüstung', 'anzahl': len(uniq)}, {'id': 'sets', 'titel': 'Ausrüstungssets', 'anzahl': len(sets)}]},
          open(KO / 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

SPIEL = {
    'id': 'dao', 'titel': 'Dragon Age: Origins', 'kurztitel': 'Dragon Age', 'theme': 'dao', 'genre': 'Rollenspiel (taktisch, Dark Fantasy)',
    'entwickler': 'BioWare · Publisher Electronic Arts', 'release': '2009', 'plattformen': ['PS3', 'Xbox 360', 'PC'],
    'beschreibung': 'Ferelden steht vor der Verderbnis: Als einer der letzten Grauen Wächter vereinst du Menschen, Elfen und Zwerge gegen die Dunkle Brut und den Erzdämon. '
                    'Sechs Herkünfte, schwere Entscheidungen, Romanzen und viele Erweiterungen.',
    'kennzahlen_liste': [['Trophäen', 51, '1 Platin · 3 Gold · 5 Silber · 42 Bronze'], ['DLC-Trophäen', 26, '8 Erweiterungen'], ['Herkünfte', 6], ['Durchgänge', '3+', 'plus Herkünfte'],
                         ['Verpassbar', 'viele', 'Entscheidungen & Zähler']],
    'hinweis': 'Viele Trophäen sind an Entscheidungen oder an einen Durchgang gebunden (Zähler, Reisender, Söldner). Die Dunkle-Brut-Zähler sind verbuggt – das Spiel immer über „Spiel beenden“ verlassen.',
    'cover': {'steam_appid': 17450, 'igdb_suche': 'Dragon Age: Origins'}, 'igdb_suche': 'Dragon Age: Origins',
    'versionen': [{'id': 'ps3', 'name': 'PS3', 'info': '51 Trophäen inkl. Platin + 26 DLC', 'art': 'platin'},
                  {'id': 'x360', 'name': 'Xbox 360', 'info': 'Erfolge', 'art': 'erfolge'},
                  {'id': 'pc', 'name': 'PC', 'info': 'Erfolge (Steam/EA)', 'art': 'erfolge'}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Platin-Leitfaden', 'kicker': 'Leitfaden', 'text': 'Deutscher Leitfaden mit Roadmap, allen 51 Hauptspiel- und 26 DLC-Trophäen samt Voraussetzungen und Tipps – Fortschritt aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Platin-Checkliste', 'kicker': 'Checkliste', 'text': f'Herkünfte, Gefährten, Romanzen, Entscheidungen, Reisender-Orte, Zähler, {len(geschenke)} Geschenke mit Symbol, Liebesbriefe, Orte der Macht und Rucksäcke.', 'url': 'sammeln.html'},
        {'id': 'kodex', 'titel': 'Ausrüstungs-Kodex', 'kicker': 'Kodex', 'text': f'{len(uniq)} Unique-Gegenstände und {len(sets)} Rüstungssets mit Werten, Boni und Fundort auf Deutsch.', 'url': 'kodex.html'},
    ],
    'links': [['Trophäen-Leitfaden (trophies.de)', FORUM], ['Dragon-Age-Wiki: Geschenke', 'https://dragonage.fandom.com/wiki/Gifts_(Origins)'],
              ['gamepressure: Sammelobjekte', 'https://www.gamepressure.com/dragonageorigins/collectibles/zd226c']],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), '· Checkliste', {k['id']: len(k['eintraege']) for k in KAT}, '· Kodex', len(uniq), len(sets),
      '· Geschenk-Bilder', sum(1 for g in geschenke if 'bild' in g), f'{sum(p.stat().st_size for p in BILD.iterdir()) / 1e3:.0f} KB')
