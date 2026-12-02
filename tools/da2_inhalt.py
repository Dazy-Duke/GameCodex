"""Erzeugt die Inhalte für Dragon Age II (PS3) – content/da2.

Eigener deutscher 100-%-Platin-Leitfaden inkl. DLCs (Der verbannte Prinz, Das Vermächtnis, Das Zeichen der Assassinin).
Grundlagen (eigene Worte): trophies.de-Leitfaden (Thema 56087) und „Trophy Guide and Road Map with DLC“ von playstationtrophies.org
(SiteForge-Kopie), Rüstungserweiterungen und Geschenke nach dem deutschen Dragon-Age-Wiki (CC BY-SA). Alles ohne Gewähr. Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib, re

HIER = pathlib.Path(__file__).resolve().parent
OUT = HIER.parent / 'content' / 'da2'
OUT.mkdir(parents=True, exist_ok=True)
FORUM = 'https://www.trophies.de/forum/thema/56087-troph%C3%A4en-leitfaden-dragon-age-ii/'
PST = 'https://www.playstationtrophies.org/forum/topic/88722-dragon-age-ii-trophy-guide-and-road-map-with-dlc/'
H, VP, VM, ZA = 'haupt', 'prinz', 'vermaechtnis', 'assassinin'

AKT = ('Akt-Grenzen: Akt 1 endet mit „Die Expedition in die Tiefen Wege“, Akt 2 mit „Anforderungen des Qun“ (Aveline), Akt 3 mit „Der letzte Strohhalm“ (Brief am Schreibtisch, '
       'Betreten der Galgenburg). Danach sind offene Nebenquests des Akts weg.')
FREUND = 'Freundschaft/Feindschaft je Gefährte – Vorlieben stehen in der Platin-Checkliste „Gefährten“. Geschenke geben einen großen Schub. Vor wichtigen Entscheidungen speichern.'
MAGIER = 'Alle 8 Entscheidungen stehen in der Platin-Checkliste. Beide Trophäen in einem Durchgang: je dreimal für jede Seite, die letzten zwei für eine Seite – ansonsten auf zwei Durchgänge verteilen.'

# (Name DE, Name EN, Stufe, Beschreibung, Voraussetzung, Tipp, Kategorie, Gruppe, verpassbar, geheim)
T = [
    ('Die ultimative Belohnung', 'The Ultimate Reward', 'platin', 'Erhalte alle Bronze-, Silber- und Gold-Trophäen.', 'Alle 50 Hauptspiel-Trophäen (ohne DLC).', 'Kommt automatisch mit der letzten Trophäe.', 'Platin', H, False, False),
    # Story
    ('Geschichte in der Geschichte', 'Tale Within a Tale', 'bronze', 'Höre zu, wie Varric die Geschichte des Champions beginnt.', 'Keine.', 'Automatisch im Prolog.', 'Story', H, False, False),
    ('Massenflucht', 'Mass Exodus', 'bronze', 'Erreiche Kirkwall mit jeder Klasse.', 'Drei Durchgänge (Krieger, Schurke, Magier) bis zur Ankunft in Kirkwall.', 'Nur jeweils den Prolog bis zu den Docks von Kirkwall spielen. Nach Ankunft speichern.', 'Story', H, False, False),
    ('Söldner', 'Mercenary', 'bronze', 'Verbünde dich bei der Ankunft mit den Söldnern.', 'Prolog.', 'Den Auftrag der Söldner (Friedrich ausschalten) erledigen. Schließt „Schändlich“ aus – vorher separat speichern und beide Wege spielen.', 'Story', H, True, False),
    ('Schändlich', 'Nefarious', 'bronze', 'Verbünde dich bei der Ankunft mit den Schmugglern.', 'Prolog.', 'Den Auftrag der Schmuggler (Geld bei einem Händler eintreiben) erledigen. Schließt „Söldner“ aus – Speicherstand nutzen.', 'Story', H, True, False),
    ('Einwanderer', 'Immigrant', 'bronze', 'Werde Bürger von Kirkwall.', 'Prolog.', 'Automatisch nach Söldnern/Schmugglern beim Betreten der Stadt.', 'Story', H, False, False),
    ('Volles Haus', 'Full House', 'bronze', 'Rekrutiere vier Gruppenmitglieder.', 'Akt 1.', 'Automatisch über die Hauptquests „Ein langer Heimweg“ oder „Ruhe“.', 'Story', H, False, False),
    ('Geldgeber', 'Financier', 'bronze', 'Werde Partner der Expedition in die Tiefen Wege.', 'Akt 1: 50 Sovereigns.',
     '50 Sovereigns an Bartrand zahlen, ohne von Dougal finanziert zu werden. Trick: zahlen, Trophäe holen, laden. Mit genug Geld darf man Dougals Angebot auch annehmen.', 'Story', H, True, False),
    ('Eroberer der Tiefe', 'Delver of the Deep', 'bronze', 'Erkunde die Tiefen Wege.', 'Ende Akt 1.', 'Automatisch, wenn du auf der Expedition das Idol findest.', 'Story', H, False, False),
    ('Kalt wie Stein', 'Stone Cold', 'bronze', 'Besiege den Felsgeist auf der Expedition.', 'Ende Akt 1.',
     'Automatisch. Kampf: Bei seinen Flächenangriffen in eine Ecke hinter eine Säule laufen, danach die beschworenen Helfer töten.', 'Story', H, False, True),
    ('Freunde in wichtigen Positionen', 'Friends in High Places', 'bronze', 'Triff Elthina, Vicomte Dumar, Meredith und Orsino.', 'Story.', 'Elthina und Dumar in Akt 1, Meredith und Orsino im Finale von Akt 2 – automatisch.', 'Story', H, False, False),
    ('König des Hügels', 'King of the Hill', 'bronze', 'Besiege den Arishok.', 'Finale Akt 2, kein friedlicher Ausgang.',
     'Mit Isabela: hohe Freundschaft, ihre Quest erledigt, sie kehrt in der Feste zurück – nicht ausliefern, Duell annehmen oder ablehnen. Mit Fenris: Er schlägt ein Duell vor. '
     'Wer Isabela vorher ausliefert, verliert die Trophäe.', 'Story', H, True, True),
    ('Ein würdiger Gegner', 'A Worthy Rival', 'silber', 'Verdiene dir den Respekt des Arishok.', 'Mehrere Gespräche in Akt 1 und 2.',
     'Alle 7 Schritte stehen in der Platin-Checkliste. Immer ehrlich antworten und die Aufgaben vor „Anforderungen des Qun“ erledigen.', 'Story', H, True, False),
    ('Eroberer', 'Conqueror', 'bronze', 'Besiege Meredith, die Ritter-Kommandantin der Templer.', 'Endkampf.',
     'Automatisch. Langer Kampf: Bei 75 % und 50 % zieht sie sich zurück und belebt Statuen – erst alle Statuen zerstören.', 'Story', H, False, True),
    ('Krönende Leistung', 'Crowning Glory', 'silber', 'Werde Vicomte von Kirkwall.', 'Finale Akt 3.', 'In „Der letzte Strohhalm“ Meredith (Templer) wählen und das Spiel beenden.', 'Story', H, True, False),
    ('Champion von Kirkwall', 'Champion of Kirkwall', 'silber', 'Beende Dragon Age II.', 'Ein Durchgang.', 'Automatisch.', 'Story', H, False, False),
    ('Episch', 'Epic', 'gold', 'Beende Dragon Age II zweimal oder einmal mit importiertem Origins-Spielstand.', 'Origins-Import oder zwei Durchgänge.',
     'Verbuggt: Nach zwei Durchgängen kommt sie nicht immer, mit Origins-Import (Stand im Epilog, auch kurz angespielt) zuverlässig. Den Import beim ersten Start wählen.', 'Story', H, False, False),
    ('Arkaner Verteidiger', 'Arcane Defender', 'silber', 'Stelle dich fünfmal auf die Seite der Magier.', 'Entscheidungen in allen Akten.', MAGIER, 'Entscheidungen', H, True, True),
    ('Magierjäger', 'Mage Hunter', 'silber', 'Stelle dich fünfmal auf die Seite der Templer.', 'Entscheidungen in allen Akten.', MAGIER, 'Entscheidungen', H, True, True),
    # Quests
    ('Geburtsrecht', 'Birthright', 'bronze', 'Vertreibe die Sklavenhändler aus dem Familienanwesen.', 'Nur Akt 1.', 'In Gamlens Haus mit der Mutter über das Anwesen sprechen → Quest „Geburtsrecht“. Vor den Tiefen Wegen erledigen.', 'Quests', H, True, False),
    ('Das Ding hat Beine', 'That Thing Has Legs', 'bronze', 'Finde und töte ein Varterral.', 'Akt 2 oder 3.',
     'Akt 2: Merrills Quest „Spiegelbild“. Akt 3: „Krähenmord“ (fehlt, wenn Zevran im importierten Origins-Stand tot ist). Kampf: nicht im Schleim stehen.', 'Quests', H, True, False),
    ('Exorzist', 'Exorcist', 'bronze', 'Finde und töte die unsterbliche Xebenkeck.', 'Akt 2, Quest „Verbotenes Wissen“.',
     'Fünf Bücher des Bösen sofort ZERSTÖREN (nicht lesen/mitnehmen) – Fundorte in der Platin-Checkliste. Danach in Dunkelstadt das „Böse Loch“ betreten, das Teuflische Buch lesen und Xebenkeck besiegen.', 'Quests', H, True, False),
    ('Dämonentöter', 'Demon Slayer', 'silber', 'Finde und töte den uralten Dämon Hybris.', 'Akt 3: drei awierganische Schriftrollen.',
     'Schriftrollen und ihre Verstecke in der Platin-Checkliste. Danach das Versteck vor Anders’ Klinik in Dunkelstadt betreten. Heiler mitnehmen.', 'Quests', H, True, False),
    ('Drachentöter', 'Dragon Slayer', 'silber', 'Finde und töte einen Hohen Drachen.', 'Akt 3, Quest „Minenmassaker“ (Hubert/Knochengrube).',
     'Bei 75/50/25 % fliegt er auf einen Vorsprung und schickt Drachlinge/Drachen. Einen Magier oder Bogenschützen dabeihaben, falls er nicht herunterkommt. Auf leicht spielen hilft.', 'Quests', H, True, False),
    # Sammeln
    ('Archäologe', 'Archeologist', 'silber', 'Finde in jedem Jahr drei geheime Nachrichten der Gruppe der Drei.', 'Je Akt 3 von 4 „Rätsel von Kirkwall“-Einträgen.',
     'Fundorte je Akt in der Platin-Checkliste. Akt 3 ist am schwersten – alle liegen in Quests.', 'Sammeln', H, True, False),
    ('Kirchen-Historiker', 'Chantry Historian', 'silber', 'Finde alle vier Kapitel der „Geschichte der Kirche“ von Bruder Genitivi.', 'Akt 1–3.',
     'Kapitel 3 gibt es nur nachts während „Dem Qun folgen“, direkt nach der Seamus-Sequenz am Rednerpult – sehr kurzes Zeitfenster, vorher speichern.', 'Sammeln', H, True, False),
    ('Lieferant', 'Supplier', 'silber', 'Finde alle Arten von Handwerks-Rohstoffen.', '66 Rohstoff-Fundorte über alle Akte.',
     'Viele liegen in Quest-Gebieten, die danach schließen. Liste in der Platin-Checkliste. Teils verbuggt – das Schwarze Emporion (DLC) hilft.', 'Sammeln', H, True, False),
    ('Handwerker', 'Craftsman', 'bronze', 'Erhalte dein erstes Rezept.', 'Keine.', 'Rezepte kaufen oder finden – z. B. mit Worthy in der Oberstadt sprechen.', 'Sammeln', H, False, False),
    ('Handwerksmeister', 'Master Craftsman', 'silber', 'Stelle alle Gegenstände eines Handwerksbaums her.', 'Alle Rezepte und Rohstoffe eines Baums.',
     'Tränke ist der kürzeste Baum. Rezepte gibt es teils nur bis Aktende. Ohne die Rohstoffe aus „Lieferant“ klappt es nicht.', 'Sammeln', H, True, False),
    ('Gebildet', 'Knowledgeable', 'bronze', 'Schalte 100 Kodex-Einträge frei.', 'Keine.', 'Alles untersuchen – kommt nebenbei.', 'Sammeln', H, False, False),
    ('Schatzjäger', 'Treasure Hunter', 'silber', 'Öffne 50 Truhen.', 'Keine.', 'Alles durchsuchen. Ein Schurke mit Klugheit 40 öffnet alle Schlösser.', 'Sammeln', H, False, False),
    ('Ein Freund in Not', 'A Friend in Need', 'bronze', 'Verbessere die Rüstung eines Gefährten.', 'Eine Gefährten-Verbesserung.', 'Verbesserungen wirken schon beim Aufheben. Liste in der Platin-Checkliste.', 'Gefährten', H, True, False),
    ('Die Sicherheit anderer', 'I Got Your Back', 'bronze', 'Verbessere die Rüstung eines Gefährten vollständig.', 'Alle 4 Verbesserungen eines Gefährten.',
     'Nicht mit Bethany/Carver. Einfach sind Anders, Isabela, Merrill oder Fenris. Avelines „Bewegliche Gelenke“ fehlen manchmal; Varrics Drachenleder-Beinschienen brauchen einen Awakening-Import mit Nathaniel.', 'Gefährten', H, True, False),
    # Gefährten
    ('Schenkender', 'Gift Giver', 'bronze', 'Mache einem Gefährten ein Geschenk.', 'Ein Geschenk.', 'Geschenke mit Fundort in der Platin-Checkliste.', 'Gefährten', H, False, False),
    ('Freund', 'Friend', 'bronze', 'Gewinne die Freundschaft eines Gefährten.', '100 % Freundschaft.', FREUND, 'Gefährten', H, True, False),
    ('Feind', 'Rival', 'bronze', 'Gewinne die Feindschaft eines Gefährten.', '100 % Feindschaft.',
     FREUND + ' Einfach: Fenris als Magier, Anders mit Templer-Entscheidungen, oder Merrill – jedes zerstörte Buch bei „Verbotenes Wissen“ ärgert sie.', 'Gefährten', H, True, False),
    ('Große Geister denken gleich', 'Great Minds Think Alike', 'silber', 'Gewinne die Freundschaft oder Feindschaft von vier Gefährten.', 'Vier Gefährten auf demselben Extrem.', 'Nicht mischen: vier Freunde ODER vier Feinde. ' + FREUND, 'Gefährten', H, True, False),
    ('Kokett', 'Flirtatious', 'bronze', 'Flirte mit einem Gefährten und beginne eine Romanze.', 'Herz-Dialogoptionen.', 'Herz-Optionen wählen; Mitte Akt 2 kommt der Gefährte ins Anwesen.', 'Gefährten', H, True, False),
    ('Romantisch', 'Romantic', 'bronze', 'Schließe eine Romanze ab.', 'Merrill, Isabela, Fenris, Anders (Sebastian nur weiblich, nicht sexuell).',
     'Freundschaft hoch halten, flirten, Gefährtenquests machen. Vor dem Endkampf („Der letzte Strohhalm“) mit dem Partner sprechen – dann kommt die Trophäe. Aveline nur Flirt, Varric gar nicht.', 'Gefährten', H, True, False),
    # Sonstiges
    ('Talentiert', 'Talented', 'bronze', 'Verbessere einen Zauber oder ein Talent.', 'Stufenaufstieg.', 'Fähigkeit lernen, dann einen Punkt in deren kleines Upgrade-Symbol setzen.', 'Sonstiges', H, False, False),
    ('Gruppenkämpfer', 'Tag Team', 'bronze', 'Führe eine klassenübergreifende Kombo aus.', 'Passende Fähigkeiten.',
     'Gegner spröde/taumelnd/desorientiert machen und mit einer passenden Fähigkeit nachlegen. Beispiel: Magier „Wintergriff“ (Explosions-Upgrade), dann Krieger „Mächtiger Schlag“ (Zerschmettern-Upgrade).', 'Sonstiges', H, False, False),
    ('Waffenmeister', 'Weapon Master', 'bronze', 'Meistere einen Waffenstil.', 'Alle 10 Fähigkeiten/Upgrades eines Baums.', 'Auch über einen Gefährten möglich.', 'Sonstiges', H, False, False),
    ('Spezialisiert', 'Specialized', 'bronze', 'Wähle zwei Klassen-Spezialisierungen.', 'Stufe 7 und 14.', 'Je ein Punkt auf Stufe 7 und 14 – nur Hawke.', 'Sonstiges', H, False, False),
    ('Engagiert', 'Dedicated', 'bronze', 'Erreiche Stufe 10.', 'Keine.', 'Kommt meist vor den Tiefen Wegen.', 'Sonstiges', H, False, False),
    ('Legendär', 'Legendary', 'silber', 'Erreiche Stufe 20.', 'Ein Durchgang mit allen Quests.', 'Alle Quests und Kämpfe mitnehmen; meist vor dem „Punkt ohne Wiederkehr“ in Akt 3. Es gibt einen bekannten EP-/Gold-Glitch.', 'Sonstiges', H, False, False),
    ('Verzauberer', 'Enchanter', 'bronze', 'Verzaubere einen Gegenstand.', 'Rune + Ausrüstung mit freiem Runenplatz.', 'Bei Sandal (ab Akt 2 im Anwesen) die Rune einsetzen.', 'Sonstiges', H, False, False),
    ('Goldkind', 'Mogul', 'bronze', 'Besitze 100 Sovereigns oder mehr.', 'Keine.', 'Unnötiges verkaufen, alle Quests erledigen, sparsam sein. Klappt spätestens in Akt 2.', 'Sonstiges', H, False, False),
    ('Einbruch der Dunkelheit', 'Darkness Falls', 'bronze', 'Wechsle auf der Karte zwischen Tag und Nacht.', 'Keine.', 'Auf der Kirkwall-Karte die Tag/Nacht-Taste drücken.', 'Sonstiges', H, False, False),
    ('Entdecker', 'Explorer', 'bronze', 'Verlasse Kirkwall und erkunde die Umgebung.', 'Keine.', 'Ein Gebiet außerhalb der Stadt besuchen.', 'Sonstiges', H, False, False),
    ('Höhlenforscher', 'Spelunker', 'bronze', 'Besuche 10 Höhlen.', 'Quest-Höhlen.', 'Es gibt 12 Höhlen über alle Akte – Liste in der Platin-Checkliste.', 'Sonstiges', H, True, False),
    ('Unbezwingbar', 'Unstoppable', 'silber', 'Verbringe ein ganzes Jahr ohne bewusstlose Gruppenmitglieder.', 'Ein ganzer Akt.',
     'Akt 1 auf „Gelegenheitsspieler“ spielen, Taktiken mit Heiltränken einstellen, oft speichern und bei jedem K.o. neu laden. Kommt bei Varrics Erzählung zwischen den Akten.', 'Sonstiges', H, True, False),
    # DLC Der verbannte Prinz
    ('Vergeltung', 'Retribution', 'bronze', 'Rechne mit den Söldnern ab, die die Familie Vael getötet haben.', 'DLC „Der verbannte Prinz“, Akt 1 oder 2.',
     'Szene vor der Kirche ansehen, Aushang am Brett nehmen → Quest „Pflicht“ abschließen. Sebastian ist ab Akt 3 nicht mehr rekrutierbar.', 'Der verbannte Prinz', VP, True, True),
    ('Gerächt', 'Avenged', 'bronze', 'Stelle den Schuldigen am Mord an den Vaels.', 'Akt 2, Quest „Buße“ (nach „Pflicht“).', 'Am Ende den Verlangensdämon besiegen. Im Weinkeller den Starkhaven-Langbogen mitnehmen! Hier liegt auch Sebastians Erweiterung „Ketten-Untertunika“.', 'Der verbannte Prinz', VP, True, False),
    ('Andenken', 'Memento', 'bronze', 'Gib Sebastian ein Familienerbstück.', 'Starkhaven-Langbogen.', 'Im Weinkeller des Harimann-Anwesens bei der Leiche eines Flint-Söldners – danach in der Kirche schenken.', 'Der verbannte Prinz', VP, True, False),
    ('Nacht und Nebel', 'Cloak and Dagger', 'bronze', 'Triff heimlich den Agenten der Göttlichen.', 'Akt 3, Quest „Glauben“.', 'Kommt nach dem Gespräch von Sebastian mit der Großklerikerin.', 'Der verbannte Prinz', VP, False, False),
    ('Loyalität des Prinzen', 'Loyalty of the Prince', 'bronze', 'Gewinne Sebastians Freundschaft oder Feindschaft.', 'Sebastian ab Akt 2.',
     'Er ist kirchentreu: Gnadenlosigkeit, Blutmagie, Magierflucht und Drängen auf Rückeroberung erhöhen die Feindschaft.', 'Der verbannte Prinz', VP, True, False),
    # DLC Das Vermächtnis
    ('Tiefe Wege-Safari', 'Deep Roads Safari', 'bronze', 'Besiege in den Vimmark-Bergen jede Art Dunkle Brut.', 'DLC „Das Vermächtnis“.', 'Genlock, Genlock-Alpha, Hurlock-Alpha, Bronto und Tiefenlauerer – alle erscheinen im Verlauf.', 'Das Vermächtnis', VM, False, False),
    ('Familienausflug', 'Family Outing', 'bronze', 'Nimm Bethany oder Carver mit und behalte sie bis zum Ende.', 'Bruder/Schwester lebt.', 'Gleich zu Beginn in die Gruppe nehmen und nicht tauschen. Trophäe nach der Rückkehr nach Kirkwall.', 'Das Vermächtnis', VM, True, False),
    ('Vollender', 'Conductor', 'silber', 'Besiege ein uraltes Übel in den Vimmark-Bergen.', 'Das Vermächtnis.', 'Nach dem letzten Siegel den Endboss besiegen.', 'Das Vermächtnis', VM, False, False),
    ('Vermächtnis der Familie', 'Family Legacy', 'silber', 'Brich alle Siegel und übertrage jedes Mal eine Verbesserung auf den Schlüssel.', 'Das Vermächtnis.', 'Kommt mit der letzten Übertragung nach dem dritten Siegel.', 'Das Vermächtnis', VM, False, False),
    ('Turm-Abräumer', 'Prison Break', 'silber', 'Schließe alle Nebenquests im Gefängnisturm ab.', 'Das Vermächtnis.', 'Drei Nebenquests – Schritte in der Platin-Checkliste.', 'Das Vermächtnis', VM, True, False),
    # DLC Das Zeichen der Assassinin
    ('Ein neuer Tag', 'A New Day', 'bronze', 'Tallis schließt sich der Gruppe an.', 'DLC „Das Zeichen der Assassinin“.', 'Automatisch nach dem ersten Kampf.', 'Das Zeichen der Assassinin', ZA, False, False),
    ('Gefährliches Spiel', 'Blackjack Subtle', 'bronze', 'Umgehe die Sicherheit der Schatzkammer im Chateau Haine.', 'Schleichabschnitt.', 'Unbemerkt bleiben, Wachen mit den zwei Spezialfähigkeiten ablenken/betäuben, das Gitterrätsel lösen.', 'Das Zeichen der Assassinin', ZA, True, False),
    ('Jagd auf die Beute', 'Chasing the Game', 'silber', 'Locke einen Alpha-Wyvern an und töte ihn.', 'Fünf Köder im Jagdgebiet.',
     'Köder in der Platin-Checkliste. Im nördlichsten Teil auslegen und „Setzt alles Gefundene auf einmal ein“ wählen.', 'Das Zeichen der Assassinin', ZA, True, False),
    ('Der Raubzug', 'The Take', 'silber', 'Entschärfe die Feuerfallen in den Schatzkammern.', 'Chateau Haine.',
     'Nach der Zwischensequenz in den Verliesen sofort zurück in die Schatzkammern (später kein Weg zurück). Die drei Feuerringe über 3×5-Kachelfelder abschalten – Muster aus den Assassinen-Gesichtern der Gemälde, die man durch drei Rätsel im hinteren Raum sichtbar macht.', 'Das Zeichen der Assassinin', ZA, True, False),
    ('Das Zeichen der Assassinin', 'Mark of the Assassin', 'silber', 'Besiege Herzog Prosper, mit oder ohne Tallis.', 'Das Zeichen der Assassinin.', 'Automatisch mit dem Abschluss des DLC.', 'Das Zeichen der Assassinin', ZA, False, True),
]
TR = []
for n, (a, b, s, c, d, e, k, g, v, geh) in enumerate(T):
    t = {'id': f'd2_{n:02d}', 'psn_id': None, 'name': a, 'name_en': b, 'stufe': s, 'gs': None, 'beschreibung': c, 'voraussetzung': d, 'tipp': e, 'kategorie': k, 'gruppe': g, 'verpassbar': v}
    if geh:
        t['geheim'] = True
    TR.append(t)
hz = {s: sum(1 for t in TR if t['stufe'] == s and t['gruppe'] == H) for s in ('platin', 'gold', 'silber', 'bronze')}
assert hz == {'platin': 1, 'gold': 1, 'silber': 15, 'bronze': 34}, hz

ROADMAP = [
    {'titel': '1. Durchgang – mit Origins-Import', 'text': 'Origins-Stand importieren (sichert „Episch“). Alle Quests jedes Akts erledigen, bevor du die Akt-Abschlussquest startest. '
     'Verpassbares hier holen: Geburtsrecht, Arishok-Respekt & König des Hügels, Exorzist, Dämonentöter, Drachentöter, Archäologe, Kirchen-Historiker, Lieferant, Rüstungsverbesserungen, Romanze, eine Seite Magier/Templer.'},
    {'titel': '2. Durchgang – andere Klasse', 'text': 'Andere Seite wählen (Schmuggler statt Söldner usw.) und die andere Magier/Templer-Trophäe holen. Mit Import und „Episch“ reicht es bis zur fünften Entscheidung.'},
    {'titel': '3. Durchgang – dritte Klasse', 'text': 'Nur den Prolog bis Kirkwall für „Massenflucht“ – oder Reste aufräumen.'},
    {'titel': '4. DLCs', 'text': 'Der verbannte Prinz läuft in allen Akten mit (ab Akt 1, Sebastian bis Akt 2 rekrutieren). Das Vermächtnis und Das Zeichen der Assassinin über die Statue/Brief im Anwesen.'},
]
HINWEISE = ['Hauptspiel: 51 Trophäen (1 Platin, 1 Gold, 15 Silber, 34 Bronze), komplett offline. DLCs: 15 weitere Trophäen. Schwierigkeit beeinflusst keine Trophäe.',
            AKT, 'Viele Trophäen sind verpassbar. Vor Entscheidungen speichern; das Spiel legt außerdem temporäre Stände an.',
            'Isabela und Fenris lassen sich komplett verpassen, wenn man sie nicht rechtzeitig rekrutiert; Fenris kann bei offenen Quests dauerhaft gehen.']
json.dump({'spiel': 'da2', 'psn_suche': 'Dragon Age II', 'forum_url': FORUM, 'standard_version': 'ps3',
           'zusammenfassung': '51 Trophäen im Hauptspiel · 1 Platin · 1 Gold · 15 Silber · 34 Bronze · dazu 15 DLC-Trophäen · offline',
           'gruppen': [{'id': H, 'name': 'Hauptspiel', 'psn': 'default'}, {'id': VP, 'name': 'DLC: Der verbannte Prinz', 'psn': '001'},
                       {'id': VM, 'name': 'DLC: Das Vermächtnis', 'psn': '002'}, {'id': ZA, 'name': 'DLC: Das Zeichen der Assassinin', 'psn': '003'}],
           'roadmap': ROADMAP, 'hinweise': HINWEISE, 'trophaeen': TR}, open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def E(prefix, rows, **kw):
    return [{'id': f'{prefix}_{i:02d}', 'name': r[0], 'ort': r[1], 'hinweis': r[2] if len(r) > 2 else '', **({'region': r[3]} if len(r) > 3 else {})} for i, r in enumerate(rows, 1)]


MT = [('Akt 1 – „Der eigensinnige Sohn“ (Feynriel)', 'Templer: zum Zirkel schicken · Magier: tun lassen, was er für richtig hält'),
      ('Akt 1 – „Akt der Gnade“ (Thrask)', 'Templer: Magier ausliefern · Magier: Magier freilassen'),
      ('Akt 1 – „Feinde unter uns“ (Keran)', 'Templer: Keran rauswerfen lassen · Magier: für Keran bürgen'),
      ('Akt 2 – „Nächtliche Schrecken“ (Feynriel im Nichts)', 'Templer: Feynriel im Nichts töten · Magier: ihm raten, seine Kraft zu meistern', 'Nur wenn „Der eigensinnige Sohn“ erledigt ist.'),
      ('Akt 3 – Beginn (nach dem Arishok)', 'Templer: Meredith zustimmen · Magier: Orsino zustimmen'),
      ('Akt 3 – „Auf freiem Fuß“ (Emile)', 'Templer: dem Zirkel übergeben · Magier: laufen lassen und Meredith sagen, er sei tot'),
      ('Akt 3 – „Am besten kalt serviert“ (Cullen)', 'Templer: alle töten · Magier: Samson eine zweite Chance geben'),
      ('Akt 3 – „Der letzte Strohhalm“', 'Templer: Meredith · Magier: Orsino')]
ARI = [('Akt 1 – „Schwarzpulver-Versprechen“', 'Beim Treffen von Javaris und dem Arishok „zukünftige Gewinne“ ansprechen.'),
       ('Akt 1 – nach „Wölfe hüten“', 'Dem Arishok berichten, dass die Saarebas und die Qunari tot sind, und zugeben, sie getötet zu haben.'),
       ('Akt 2 – „Angeboten und verloren“', 'Bevor du losziehst, zum Arishok an die Docks: „Euer Gesandter wird vermisst.“'),
       ('Akt 2 – Ser Varnells Zuflucht', 'Vicomte Dumar raten: „Verbergt es nicht, er wird es wissen.“'),
       ('Akt 2 – nach „Angeboten und verloren“', 'Dem Arishok vom Schicksal seines Gesandten berichten.'),
       ('Akt 2 – „Dem Qun folgen“', 'Falls Isabela dabei war: zugeben, dass du von ihrer Beteiligung am Diebstahl weißt.'),
       ('Akt 2 – „Dem Qun folgen“', 'Zu den Elfen sagen, dass sie recht hatten und du sie behalten würdest.')]
BUECHER = [('Kirche', 'Treppe an der Südwand, südlicher Raum – auf einem Tisch.'), ('Feste des Vicomte', 'Hinterer, in Akt 1 verschlossener Bereich – Bank an der Nordseite des quadratischen Raums.'),
           ('Knochengrube', 'Ganz im Osten Eingang zu einer „Höhle“.'), ('Verwundete Küste', 'Nördlicher Weg, an der dritten Abzweigung nach Süden links – „Feuchte Höhle“ in der Felswand.'),
           ('Sunderhügel', 'Hinter dem Dalish-Lager den westlichen Weg – „Kürzlich geöffneter Durchgang“.')]
ROLLEN = [('Schriftrolle: Erster Aspekt', 'Verwundete Küste: erste südliche Abzweigung, Sackgasse. Versteck: südlicher Weg nach Westen – Leichen und „Medan“.'),
          ('Schriftrolle: Dritter Aspekt', 'Sunderhügel: vor dem Dalish-Lager die südliche Abzweigung, offen auf dem Boden. Versteck: hinter dem Lager den Bergweg – Schatten und ein Arkaner Schrecken.'),
          ('Schriftrolle: Zweiter Aspekt', 'Sunderhügel: Bergweg, Lichtung mit Lagerfeuer hinter einer kleinen Mauer. Versteck: weiter durch die Höhlen am Schrein vorbei – Bysmor, Beacon und Girfe.'),
          ('Hybris', 'Danach das Versteck direkt vor Anders’ Klinik in Dunkelstadt.')]
RAETSEL = [('Akt 1 · Unterstadt (nachts)', 'Abwassergitter im Gesindeviertel.', '', 'Akt 1'), ('Akt 1 · Galgenburg', 'Nördlicher Platz, am östlichen Tor suchen.', '', 'Akt 1'),
           ('Akt 1 · Feste des Vicomte', 'Raum ganz im Nordwesten: Vase zwischen den zwei Bildern (Markierung erscheint nicht – Taste mehrfach drücken).', '', 'Akt 1'),
           ('Akt 1 · Knochengrube', 'Sackgasse ganz im Südosten.', '', 'Akt 1'),
           ('Akt 2 · Dunkelstadt', 'Südwestecke, ganz nah am westlichen Ausgang.', '', 'Akt 2'), ('Akt 2 · Kirche', 'Oberstes Stockwerk, Ostseite: Buch auf dem Tisch beim Kamin.', '', 'Akt 2'),
           ('Akt 2 · Docks', 'Im Qunari-Areal die Treppe hoch, links auf Schutt.', '', 'Akt 2'), ('Akt 2 · Kerker der Galgenburg („Unstimmigkeiten“)', 'Nach Ser Alrik die Treppe hoch, ganz in der Westecke.', '', 'Akt 2'),
           ('Akt 3 · Kanalisation („Gerechtigkeit“)', 'Kleine Nische im südöstlichen Raum.', '', 'Akt 3'), ('Akt 3 · Templerhalle („Auf freiem Fuß“)', 'Westlicher Flur, zweiter Raum rechts: Fackel links neben dem Eingang.', '', 'Akt 3'),
           ('Akt 3 · Smettys Fischverarbeitung („Gamlens größter Schatz“)', 'Auf dem Steg neben Lieferung 1039. Quest: Notiz auf Gamlens Tisch lesen und ihn ansprechen.', '', 'Akt 3'),
           ('Akt 3 · Docks („Der letzte Strohhalm“)', 'An der großen Statue rechts, bei den gestapelten Kisten.', '', 'Akt 3')]
GENI = [('Kapitel 1 (Akt 1)', 'Kirche, tagsüber: rechte äußere Treppe hoch, im Korridor rechts auf einem Tisch beim Kamin.'),
        ('Kapitel 2 (Akt 2)', 'Kirche, tagsüber: vor der großen Andraste-Statue neben dem kleinen Rednerpult auf dem Boden.'),
        ('Kapitel 3 (Akt 2)', 'Kirche, nachts während „Dem Qun folgen“: direkt nach der Seamus-Sequenz am Rednerpult – nur kurz verfügbar!', '⚠ Verpassbar'),
        ('Kapitel 4 (Akt 3)', 'Kirche, tagsüber: linke äußere Treppe hoch, im Korridor links auf den Lagerkisten.')]
HOEHLEN = [('Sunderhügel-Durchgang', 'Akt 1 – „Ein langer Heimweg“'), ('Tal-Vashoth-Höhle (Verwundete Küste)', 'Akt 1 – „Schwarzpulver-Versprechen“'), ('Minen der Knochengrube', 'Akt 1 – „Die Knochengrube“'),
           ('Sklavenhändler-Höhlen (Verwundete Küste)', 'Akt 1 – „Der eigensinnige Sohn“'), ('Höhle der Flüchtigen', 'Akt 2 – „Akt der Gnade“'), ('Varterral-Jagdgebiet (Sunderhügel)', 'Akt 2 – „Spiegelbild“'),
           ('Verlassenes Sklavenhändlerversteck', 'Akt 2 – „Eine bittere Pille“'), ('Kürzlich geöffneter Durchgang (Sunderhügel)', 'Akt 2 – „Verbotenes Wissen“'), ('Feuchte Höhle (Verwundete Küste)', 'Akt 2 – „Verbotenes Wissen“'),
           ('Höhle (Knochengrube)', 'Akt 2 – „Verbotenes Wissen“'), ('Drachenstein-Mine (Knochengrube)', 'Akt 3 – „Gerechtigkeit“'), ('Ende des Stolzes (Sunderhügel)', 'Akt 3 – „Ein neuer Weg“')]
GESCH = [('Jugendporträt von Leandra', 'Akt 1 – „Geburtsrecht“, Truhe im Lagerraum des Amell-Anwesens.', 'Bethany (nur wenn sie den Prolog überlebt)'),
         ('Tobrius’ Dokumente', 'Akt 1 – „Geburtsrecht“ (Amell-Anwesen); Brief zu Tobrius in die Galgenburg bringen.', 'Carver'),
         ('Hölzerne Halla', 'Akt 2 – kaufen bei Meister Ilen (Sunderhügel).', 'Merrill'), ('Ring aus Sylvanholz', 'Akt 3 – „Krähenmord“, beim Anführer der Diebe (Sunderhügel).', 'Merrill'),
         ('Siegelring des Hauses Tethras', 'Akt 2 – kaufen bei „Wunderwelt des Schmucks“ (Unterstadt).', 'Varric'),
         ('Flaschenschiff', 'Akt 2 – „Schwarzpulver-Gefälligkeit“, Schmugglerstieg, Truhe südlich des Ausgangs.', 'Isabela'), ('Talisman von Rivain', 'Akt 3 – Stillgelegter Gang (Docks, nachts).', 'Isabela'),
         ('Kirchenamulett von Tevinter', 'Akt 2 – „Eine bittere Pille“, verlassenes Sklavenhändlerversteck, Truhe im Nordwesten des Mittelraums.', 'Anders'),
         ('Schild der ersten Ritterin', 'Akt 2 – Ser Varnells Zuflucht („Angeboten und verloren“), Kiste am Ausgang.', 'Aveline'),
         ('Das Buch von Shartan', 'Akt 2 – Gesindeviertel bei Nacht.', 'Fenris'), ('Gnadenklinge', 'Akt 3 – „Am besten kalt serviert“, geheimer Treffpunkt an den Docks, Truhe im Erdgeschoss.', 'Fenris'),
         ('Starkhaven-Langbogen', 'Akt 2 – „Buße“, Harimann-Anwesen, Leiche eines Flint-Söldners im Weinkeller.', 'Sebastian (DLC)')]
# Rüstungserweiterungen nach dem deutschen Dragon-Age-Wiki (Rüstungserweiterungen (Dragon Age II), CC BY-SA): (Name, Fundort, Effekt)
UPG = {'Anders': [('Rüstungsbänder', 'Akt 2 – kaufen: Lirenes fereldische Importwaren, Unterstadt', '+10 % Rüstung'), ('Lyriumgewebe', 'Akt 2 – kaufen: Waren für Magier, Galgenburg', '+0,5 Attacke'),
                  ('Geistesessenz', 'Akt 2 – „Unstimmigkeiten“, Kerker der Galgenburg', '+10 % Magieresistenz'), ('Siegel der Untergrundbewegung', 'Akt 3 – „Am besten kalt serviert“, geheimer Treffpunkt', 'Runenplatz')],
       'Aveline': [('Polsterung', 'Akt 1 – kaufen: Rüstungshändler, Unterstadt', '+0,5 Attacke'), ('Wucht-Panzerung', 'Akt 2 – kaufen: Rüstungshändler, Unterstadt', '+10 % Rüstung'),
                   ('Biegsame Ketten', 'Akt 2 – „Seeräuber auf den Klippen“, Verwundete Küste', 'Runenplatz'), ('Bewegliche Gelenke', 'Akt 3 – „Gefälligkeiten und Schuld“, bei Jeven (erscheint nicht immer)', '+0,25 Verteidigung')],
       'Bethany': [('Schutzsiegel-Erbstück', 'Akt 1 – „Geburtsrecht“, Keller des Amell-Anwesens', '+10 % Magieresistenz – nur diese eine Erweiterung')],
       'Carver': [('Fereldische Gurtpanzerung', 'Akt 1 – „Geburtsrecht“, Keller des Amell-Anwesens', '+10 % Rüstung – nur diese eine Erweiterung')],
       'Fenris': [('Tevinter-Geistsymbol', 'Akt 2 – kaufen: Roben von Jean Luc, Oberstadt', 'Runenplatz'), ('Lyriumschuppen', 'Akt 2 – kaufen: Zwielichtige Ware, Docks', 'Runenplatz'),
                  ('Verstärkte Riemen', 'Akt 2 – „Eine bittere Pille“, Sklavenhändlerversteck', '+0,5 Attacke'), ('Verzaubertes Harz', 'Akt 3 – „Minenmassaker“, Beute vom Hohen Drachen', 'Runenplatz')],
       'Isabela': [('Feste Verschnürung', 'Akt 2 – kaufen: Bekleidungsgeschäft, Unterstadt', '+0,25 Verteidigung'), ('Stützende Korsage', 'Akt 2 – kaufen: Roben von Jean Luc, Oberstadt', 'Runenplatz'),
                   ('Innensohlen aus Lammwolle', 'Akt 2 – „Auf der Jagd nach einem Dieb“, Gießerei', '+2 % kritische Trefferchance'), ('Gesiedete Lederplatten', 'Akt 3 – „Krähenmord“, Berghöhle, Knochenberg', 'Runenplatz')],
       'Merrill': [('Samitfutter', 'Akt 2 – kaufen: Roben von Jean Luc, Oberstadt', 'Runenplatz'), ('Geschnitzte Knöpfe aus Eisenborke', 'Akt 2 – kaufen: Ilens Handwerkswaren, Sunderhügel', '+10 Gesundheit'),
                   ('Silberdurchsetzte Dalish-Stickereien', 'Akt 2 – Sunderhügel, Gipfel (Knochenberg am Ende des Pfads vom Berg-Friedhof)', '+20 Gesundheitsregeneration'), ('Verschlüsse aus Halla-Horn', 'Akt 3 – „Ein neuer Weg“, Ende des Stolzes', 'Runenplatz')],
       'Sebastian (DLC)': [('Verstärkte Armschützer', 'Akt 2 – kaufen: Rüstungsladen, Galgenburg', '+0,5 Attacke'), ('Verbesserte Scharniere', 'Akt 2 – kaufen: Olafs Waffenkammer, Oberstadt', 'Runenplatz'),
                           ('Ketten-Untertunika', 'Akt 2 – „Buße“', '+2 % kritische Trefferchance'), ('Schutz des Glaubens', 'Akt 3 – „Am besten kalt serviert“', 'Runenplatz')],
       'Varric': [('Beschrifteter Lederharnisch', 'Akt 1 – kaufen: Bekleidungsgeschäft, Unterstadt', 'Runenplatz'), ('Mantelfutter mit verborgenen Taschen', 'Akt 2 – kaufen: Zwielichtige Ware, Docks', '+0,5 Attacke'),
                  ('Silberitverstärkte Verschlüsse', 'Akt 2 – „Familienangelegenheit“, Bartrands Anwesen', 'Runenplatz'), ('Drachenleder-Beinschienen', 'Akt 3 – „Suche nach Nathaniel“, Tiefe Wege (nur mit Awakening-Import)', 'Runenplatz'),
                  ('Lyriumsplitter', 'Akt 3 – „Spuk“', 'Runenplatz für Bianca (zählt nicht zu den vier Rüstungserweiterungen)')]}
GEF = [('Anders', 'Mag: Magier, Nettigkeit · Hasst: Templer, Blutmagie', 'Gut mit Aveline, Bethany, Isabela, Varric, Sebastian'),
       ('Aveline', 'Mag: Recht, Ordnung, Nettigkeit · Hasst: Böses, Korruption, Blutmagie, Mord, kriminelle Quests', 'Kommt mit fast allen aus'),
       ('Bethany', 'Mag: Magier, Nettigkeit · Hasst: Templer, Blutmagie, Gemeinheit', 'Gut mit Anders, Aveline, Isabela, Varric, Sebastian'),
       ('Carver', 'Mag: Gemeinheit, Templer · Hasst: Magier, Blutmagie', 'Gut mit Aveline, Fenris, Isabela, Varric, Sebastian'),
       ('Fenris', 'Mag: Templer, Qun, seinen Willen (lass ihn töten) · Hasst: Magier, Sklaverei, Hawke als Magier', 'Feindschaft als Magier-Hawke am leichtesten'),
       ('Isabela', 'Mag: Freiheit, Nettigkeit · Hasst: Bindung, Gemeinheit', 'Pflegeleicht'),
       ('Merrill', 'Mag: Magier, Blutmagie, Dämonen · Hasst: Templer, Unterdrückung von Magiern', 'Verbotenes Wissen: jedes zerstörte Buch → Feindschaft'),
       ('Varric', 'Mag: Witze, Gelassenheit, Nettigkeit · Hasst: Gemeinheit', 'Pflegeleicht'),
       ('Sebastian (DLC)', 'Mag: alles Kirchliche · Hasst: alles gegen die Kirche, Blutmagie, Magierflucht', 'Mag Anders, aber nicht Gerechtigkeit')]
ROH = [('Elfenwurzel', 9, 'A1: Knochengrube („So wie es sein sollte“), 2× Verwundete Küste, 2× Sunderhügel · A2: Sunderhügel, Verwundete Küste · A3: Verwundete Küste'),
       ('Lyrium', 9, 'A1: Mine der Knochengrube, Höhle „Akt der Gnade“, Tal-Vashoth-Höhle, 2× Tiefe Wege · A2: Mine der Knochengrube („Höhlenkrabbler“), Feuchte Höhle, Modrige Höhle („Verbotenes Wissen“) · A3: Sunderhügel-Weg'),
       ('Tiefenpilz', 9, 'A1: Sunderhügel (Berg-Friedhof), Mine der Knochengrube, Sklavenhändler-Höhle, 2× Tiefe Wege · A2: Schmugglerversteck, Galgenburg-Kerker, Varterral-Jagdgebiet · A3: Drachenstein-Mine („Gerechtigkeit“)'),
       ('Todeswurzel', 6, 'A1: Docks (stillgelegter Gang, nachts), Dunkelstadt, Zuflucht („Feinde unter uns“) · A2: Dunkelstadt (vor Anders’ Klinik), Knochengrube · A3: Dunkelstadt'),
       ('Embrium', 6, 'A1: Verwundete Küste (Pass des toten Mannes) · A2: Sunderhügel (Berg-Friedhof), 2× Verwundete Küste, Befestigte Höhlen („Eine bittere Pille“) · A3: Verwundete Küste'),
       ('Glitzerstaub', 6, 'A1: Verwundete Küste · A2: Sunderhügel, Knochengrube (vor der zweiten Höhle), Varterral-Jagdgebiet, Befestigte Höhlen · A3: Sunderhügel (Berg-Friedhof)'),
       ('Silberit', 6, 'A1: Sunderhügel-Weg, Tiefe Wege, Tal-Vashoth-Höhle, Vimmark-Gebirgspass („Wölfe hüten“) · A2: Sunderhügel-Weg, Schmugglerversteck'),
       ('Spindelkraut', 6, 'A1: Unterstadt (Gießereienviertel, tags), Verwundete Küste, Sklavenhändler-Höhle · A2: Unterstadt (tags), Galgenburg-Kerker · A3: Unterstadt (tags)'),
       ('Orichalcum', 6, 'A1: Tiefe Wege (urzeitliche Ruine) · A2: 2× Sunderhügel-Weg, Varterral-Jagdgebiet, Versteck des Mörders („Alles, was bleibt“) · A3: Sunderhügel-Weg'),
       ('Drachenblut', 1, 'A3: Knochengrube – vom Hohen Drachen („Minenmassaker“)'), ('Felandaris', 1, 'A3: Ende des Stolzes (Merrills „Ein neuer Weg“)'),
       ('Ambrosia', 1, 'A3: Castillons Anlegestelle (Isabelas „Keine Pause für die Verruchten“)')]
TURM = [('Dumats Altar', 'Vier Opfergaben finden (je eine in den ersten beiden Etagen, zwei in der untersten) und auf den Altar in der untersten Etage legen.'),
        ('Malcolms Testament', 'In jeder Etage einen Geist befreien und besiegen: Perlen aus den zwei Wächter-Wappen nehmen, zum Gefängnis zurück und öffnen.'),
        ('Das Erbe des Paragon', 'Drei Leichen der Legion der Toten mit Zetteln in der untersten Etage – danach den markierten toten Paragon ansprechen.')]
KOEDER = [('Drachenjungen-Kadaver', 'Jagdgebiet West: nach dem Drachenkampf auf dem Weg nach Norden.'), ('Blut', 'Jagdgebiet West: ganz im Westen.'),
          ('Wyvern-Balzruf', 'Jagdgebiet West: etwa Kartenmitte (Abzweig nach Norden ist eine Sackgasse).'), ('Überreste', 'Jagdgebiet Ost: Südwesten der großen Lichtung.'),
          ('Nug-Schrei', 'Jagdgebiet Ost: nördlicher Weg kurz vor dem Kampfplatz.')]

upg = [{'id': f'up_{re.sub(r"[^a-z]", "", g.lower())}_{i}', 'name': n, 'region': g, 'ort': o, 'hinweis': 'Effekt: ' + e} for g, l in UPG.items() for i, (n, o, e) in enumerate(l, 1)]
KAT = [
    {'id': 'entscheidungen', 'name': 'Magier oder Templer', 'kurz': 'M', 'farbe': '#8e44ad', 'trophaee': 'Arkaner Verteidiger / Magierjäger', 'quelle': 'playstationtrophies.org, übersetzt',
     'beschreibung': 'Acht Entscheidungen – 5× eine Seite pro Trophäe.', 'eintraege': E('mt', MT)},
    {'id': 'arishok', 'name': 'Respekt des Arishok', 'kurz': 'A', 'farbe': '#c0392b', 'trophaee': 'Ein würdiger Gegner', 'quelle': 'playstationtrophies.org, übersetzt',
     'beschreibung': 'Alle Schritte in der richtigen Reihenfolge.', 'eintraege': E('ar', ARI)},
    {'id': 'gefaehrten', 'name': 'Gefährten (Freundschaft/Feindschaft)', 'kurz': 'G', 'farbe': '#d4a24c', 'trophaee': 'Freund · Feind · Große Geister denken gleich', 'quelle': 'playstationtrophies.org, übersetzt',
     'beschreibung': 'Abhaken, wenn 100 % erreicht – für „Große Geister“ vier auf derselben Seite.', 'eintraege': E('gf', GEF)},
    {'id': 'geschenke', 'name': 'Geschenke', 'kurz': '♥', 'farbe': '#e74c3c', 'trophaee': 'Schenkender', 'quelle': 'Dragon-Age-Wiki (de) / trophies.de / playstationtrophies.org',
     'beschreibung': 'Persönliche Geschenke mit Fundort (Namen wie in der deutschen Version).', 'eintraege': [{'id': f'gs_{i:02d}', 'name': n, 'region': g, 'ort': o, 'hinweis': ''} for i, (n, o, g) in enumerate(GESCH, 1)]},
    {'id': 'ruestung', 'name': 'Rüstungsverbesserungen', 'kurz': 'R', 'farbe': '#5dade2', 'trophaee': 'Ein Freund in Not · Die Sicherheit anderer', 'quelle': 'Dragon-Age-Wiki (de, CC BY-SA) / trophies.de',
     'beschreibung': 'Vier Erweiterungen bei einem Gefährten reichen. Bethany und Carver haben nur je eine.', 'eintraege': upg},
    {'id': 'raetsel', 'name': 'Rätsel von Kirkwall', 'kurz': '?', 'farbe': '#27ae60', 'trophaee': 'Archäologe', 'quelle': 'playstationtrophies.org / trophies.de',
     'beschreibung': 'Je Akt 3 von 4 nötig.', 'eintraege': E('rk', RAETSEL)},
    {'id': 'genitivi', 'name': 'Geschichte der Kirche', 'kurz': 'K', 'farbe': '#f1c40f', 'trophaee': 'Kirchen-Historiker', 'quelle': 'trophies.de / playstationtrophies.org', 'beschreibung': 'Vier Kapitel von Bruder Genitivi.', 'eintraege': E('gk', GENI)},
    {'id': 'buecher', 'name': 'Bücher des Bösen', 'kurz': 'B', 'farbe': '#7f8c8d', 'trophaee': 'Exorzist', 'quelle': 'playstationtrophies.org, übersetzt',
     'beschreibung': 'Akt 2: alle fünf sofort zerstören. Start per Brief am Schreibtisch (wenn Tarohne verschont) oder durch Untersuchen eines Buchs.', 'eintraege': E('bb', BUECHER)},
    {'id': 'hybris', 'name': 'Awierganische Schriftrollen', 'kurz': 'S', 'farbe': '#e67e22', 'trophaee': 'Dämonentöter', 'quelle': 'playstationtrophies.org, übersetzt', 'beschreibung': 'Akt 3.', 'eintraege': E('aw', ROLLEN)},
    {'id': 'hoehlen', 'name': 'Höhlen', 'kurz': 'H', 'farbe': '#a0785a', 'trophaee': 'Höhlenforscher', 'quelle': 'playstationtrophies.org, übersetzt', 'beschreibung': '10 von 12 nötig.', 'eintraege': E('hl', HOEHLEN)},
    {'id': 'rohstoffe', 'name': 'Rohstoffe', 'kurz': '#', 'typ': 'zaehler', 'farbe': '#95a5a6', 'trophaee': 'Lieferant', 'quelle': 'trophies.de, zusammengefasst',
     'beschreibung': '66 Fundorte in 12 Rohstoffarten. Zähler je Rohstoff.', 'eintraege': [{'id': f'rs_{i:02d}', 'name': n, 'ziel': z, 'ort': o, 'hinweis': ''} for i, (n, z, o) in enumerate(ROH, 1)]},
    {'id': 'vermaechtnis', 'name': 'DLC Vermächtnis: Gefängnisturm', 'kurz': 'V', 'farbe': '#16a085', 'trophaee': 'Turm-Abräumer', 'quelle': 'trophies.de, zusammengefasst', 'beschreibung': 'Drei Nebenquests.', 'eintraege': E('vt', TURM)},
    {'id': 'koeder', 'name': 'DLC Assassinin: Wyvern-Köder', 'kurz': 'W', 'farbe': '#2c3e50', 'trophaee': 'Jagd auf die Beute', 'quelle': 'trophies.de, zusammengefasst', 'beschreibung': 'Fünf Köder, dann im Norden alle auf einmal auslegen.', 'eintraege': E('wk', KOEDER)},
]
assert sum(z for _, z, _ in ROH) == 66
json.dump({'spiel': 'da2', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

SPIEL = {
    'id': 'da2', 'titel': 'Dragon Age II', 'kurztitel': 'Dragon Age II', 'theme': 'da2', 'genre': 'Action-Rollenspiel (Dark Fantasy)',
    'entwickler': 'BioWare · Publisher Electronic Arts', 'release': '2011', 'plattformen': ['PS3', 'Xbox 360', 'PC'],
    'beschreibung': 'Zehn Jahre in Kirkwall: Als Flüchtling vor der Verderbnis steigst du zum Champion der Stadt auf – zwischen Qunari, Templern und Magiern. Varric erzählt die Geschichte in drei Akten.',
    'kennzahlen_liste': [['Trophäen', 51, '1 Platin · 1 Gold · 15 Silber · 34 Bronze'], ['DLC-Trophäen', 15, '3 Erweiterungen'], ['Akte', 3], ['Durchgänge', '2–3', 'plus Origins-Import'], ['Verpassbar', 'viele', 'Akt-Grenzen beachten']],
    'hinweis': 'Mit dem Start von „Expedition in die Tiefen Wege“, „Anforderungen des Qun“ und „Der letzte Strohhalm“ verfallen offene Quests des Akts. Origins-Spielstand importieren sichert „Episch“.',
    'cover': {'steam_appid': 1238040, 'igdb_suche': 'Dragon Age II'}, 'igdb_suche': 'Dragon Age II',
    'versionen': [{'id': 'ps3', 'name': 'PS3', 'info': '51 Trophäen inkl. Platin + 15 DLC', 'art': 'platin'}, {'id': 'x360', 'name': 'Xbox 360', 'info': 'Erfolge', 'art': 'erfolge'},
                  {'id': 'pc', 'name': 'PC', 'info': 'Erfolge (Steam/EA)', 'art': 'erfolge'}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Platin-Leitfaden', 'kicker': 'Leitfaden', 'text': 'Deutscher Leitfaden mit Roadmap, Akt-Fallen und allen 51 Hauptspiel- plus 15 DLC-Trophäen samt Voraussetzungen – Fortschritt aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Platin-Checkliste', 'kicker': 'Checkliste', 'text': 'Magier/Templer-Entscheidungen, Arishok-Respekt, Gefährten, Geschenke, Rüstungsverbesserungen, Rätsel von Kirkwall, Genitivi, Bücher, Schriftrollen, Höhlen, Rohstoffe und DLC-Listen.', 'url': 'sammeln.html'},
    ],
    'links': [['Trophäen-Leitfaden (trophies.de)', FORUM], ['Trophy Guide & Roadmap (playstationtrophies.org)', PST]],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), '· Checkliste', {k['id']: len(k['eintraege']) for k in KAT})
