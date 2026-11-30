"""Erzeugt content/witcher3/trophaeen.json (Leitfaden). Namen laut GIGA-Übersicht; nach PSN-Verknüpfung zeigt GameCodex die offiziellen Texte aus der PSN API."""
import json, pathlib
T = []
def t(name, stufe, gs, besch, tipp, kat, gruppe='haupt', verp=False, geheim=False, sammeln=None):
    T.append({**({'nur_ps': True} if stufe == 'platin' else {}), 'id': f'w3_{len(T):02d}', 'name': name, 'stufe': stufe, 'gs': gs, 'beschreibung': besch, 'tipp': tipp, 'kategorie': kat,
              'gruppe': gruppe, 'verpassbar': verp, 'geheim': geheim, **({'sammeln': sammeln} if sammeln else {})})
# ---------------- Hauptspiel ----------------
t('Die Grenze des Möglichen', 'platin', 0, 'Sammle alle Trophäen.', 'Wird automatisch freigeschaltet, sobald alle 52 Trophäen des Hauptspiels erspielt sind (die DLC-Trophäen zählen nicht).', 'Platin')
t('Spur geschafft', 'gold', 65, 'Schließe das Spiel auf „Todesmarsch!“ ab.', 'Gleich zu Beginn „Todesmarsch!“ wählen und den Schwierigkeitsgrad NIE senken – schon ein kurzes Absenken macht die Trophäe für diesen Spielstand unerreichbar. Schaltet zusammen mit „Spur abgeschlossen“ frei.\nTipp: Quen-Zeichen früh skillen, Öle gegen den jeweiligen Gegnertyp nutzen und lieber 2–3 Stufen über dem Quest-Level spielen.', 'Story', verp=True)
t('Munchkin', 'gold', 65, 'Erreiche Stufe 35.', 'Ergibt sich in einem gründlichen Durchgang (alle Nebenquests und Aufträge) fast automatisch. In NG+ bzw. mit den DLCs ist Stufe 35 deutlich schneller erreicht.', 'Charakter')
t('Spur abgeschlossen', 'silber', 30, 'Schließe das Spiel auf „Blut, Schweiß und Tränen!“ oder höher ab.', 'Fällt automatisch mit „Spur geschafft“ (Todesmarsch) ab.', 'Story', verp=True)
t('Der König ist tot', 'silber', 30, 'Besiege Eredin.', 'Story – im Finale nicht verpassbar.', 'Story')
t('Seuchenkontrolle', 'silber', 30, 'Zerstöre alle Monsternester in Velen/Novigrad oder auf Skellige.', 'Monsternester nur mit Bomben zerstören (Grünspan, Samum, Drachentraum, Tanzender Stern). Velen/Novigrad hat die meisten Nester; zerstörte Nester verschwinden von der Karte. „Feuerfalle“ fällt nebenbei mit ab.', 'Erkundung')
t('Faire Chancen', 'silber', 30, 'Schließe zwei Hexeraufträge ab, ohne Zeichen, Tränke, Öle, Mutagene oder Bomben zu verwenden.', 'Vor dem Kampf Tränke und Mutagene ablegen (Mutagen-Slots leeren!), dann nur mit dem Schwert kämpfen. Gut geeignet sind leichte Aufträge mit deutlich höherer Stufe als empfohlen – beide Aufträge komplett ohne Hilfsmittel.', 'Kampf')
t('Zu viel des Guten', 'silber', 30, 'Lass 10 Gegner bluten, vergifte sie und töte sie dann durch Verbrennen.', 'Gegner zuerst mit einer Klinge bluten lassen (Öl mit Blutungs-Effekt oder schwere Angriffe), Gift über Öl/Bombe (Grünspan) und dann Igni bzw. Drachentraum. Am einfachsten gegen schwache Banditen in Velen.', 'Kampf')
t('Schlächter von Blaviken', 'silber', 30, 'Töte 5 Gegner in weniger als 10 Sekunden.', 'Gegen eine Gruppe schwacher Gegner (Ertrunkene/Ghule) mit Wirbel-Fähigkeit oder Samum-Bombe + Kopfschüsse. Sehr gut am Ende von Nestern oder bei Banditen-Lagern.', 'Kampf')
t('Schlägertyp', 'silber', 30, 'Besiege Olaf im Faustkampf.', 'Teil der Faustkampf-Questreihe auf Skellige. Olaf ist stark – vorher Vitalität skillen und viel Essen mitnehmen.', 'Nebenquest')
t('Gefährlich gerüstet', 'silber', 30, 'Lege alle Teile eines Hexer-Rüstungssets an.', 'Ein komplettes Set einer Schule (Rüstung, Handschuhe, Hose, Stiefel, Stahl- und Silberschwert) – z. B. Greifen-Set aus den Schatzsuchen „Ausrüstung der Greifenschule“ ab Weißgarten.', 'Ausrüstung')
t('Geralt und Freunde', 'bronze', 15, 'Gewinne eine Gwint-Runde, in der du nur neutrale Karten nutzt.', 'Eine Runde (nicht die Partie) gewinnen, in der nur neutrale Karten (Wetter, Lockvogel, Geralt, Ciri, Yennefer, Triss …) ausgespielt wurden. Einfach gegen schwache Händler.', 'Gwint')
t('Gwintmeister', 'bronze', 15, 'Gewinne das Gwint-Turnier in Passiflora und besiege Tybalt.', 'Gwint-Turnier im Passiflora (Novigrad). Wichtig für „Kartensammler“: im Turnier gibt es einmalige Karten – nicht überspringen.', 'Gwint', verp=True, sammeln='gwint.html')
t('Goggelmoggel', 'bronze', 15, 'Stoße 10 Gegner mit Aard in den Abgrund oder in den Tod.', 'Auf Skellige an Klippen kämpfen und Gegner mit Aard über die Kante stoßen. Banditen-Lager an Steilküsten eignen sich besonders.', 'Kampf')
t('Geralt – Der Profi', 'bronze', 15, 'Schließe alle Hexeraufträge ab.', 'Alle Hexeraufträge von den Anschlagtafeln (Velen, Novigrad, Skellige). Einige sind verpassbar, wenn bestimmte Hauptquests voranschreiten – Aufträge erledigen, sobald sie verfügbar sind.', 'Aufträge', verp=True)
t('Kreischling', 'bronze', 15, 'Schließe den Hexerauftrag „Der Kreischling“ ab.', 'Hexerauftrag in Velen (Anschlagtafel). Lässt sich gut mit „Faire Chancen“ verbinden.', 'Aufträge')
t('Faustkampfmeister', 'bronze', 15, 'Gewinne alle Faustkämpfe in Velen, Novigrad und auf Skellige.', 'Die Faustkampf-Questreihen in Velen, Novigrad und auf Skellige komplett abschließen. Einige Gegner sind nur in bestimmten Story-Phasen da – rechtzeitig erledigen.', 'Nebenquest', verp=True)
t('Was war das?', 'bronze', 15, 'Führe innerhalb von 4 Sekunden einen Angriff, einen Konter, ein Zeichen und eine Bombe aus.', 'Gegen einen schwachen Gegner: Bombe werfen, Zeichen wirken, Schlag ausführen und dann einen Angriff kontern – Reihenfolge egal, nur unter 4 Sekunden.', 'Kampf')
t('Meisterschütze', 'bronze', 15, 'Töte 50 menschliche oder nichtmenschliche Gegner per Kopfschuss mit der Armbrust.', 'Armbrust-Schüsse auf ungepanzerte Banditen; mit Armbrust-Skills und Bolzen-Upgrades geht es schneller. Zählt über den ganzen Spielstand.', 'Kampf')
t('Xenonaut', 'bronze', 15, 'Besuche Tir ná Lia und überzeuge Ge\'els, Eredin zu verraten.', 'Story-Quest „Durch Zeit und Raum“ – automatisch.', 'Story', geheim=True)
t('Weltenbummler', 'bronze', 15, 'Entdecke 100 Schnellreisepunkte (Wegweiser).', 'Wegweiser in allen Regionen entdecken – Skellige hat viele, auch die kleinen Inseln (per Boot) mitnehmen.', 'Erkundung')
t('Flott und furios', 'bronze', 15, 'Gewinne alle Pferderennen.', 'Rennen in Velen (Kreuzweg), Novigrad und Skellige (Questreihe „Pferderennen“). Plötze mit gutem Sattel ausrüsten; manche Rennen sind nach Story-Fortschritt weg.', 'Nebenquest', verp=True)
t('Volles Haus', 'bronze', 15, 'Versammle alle möglichen Verbündeten in Kaer Morhen.', 'Vor „Die Schlacht von Kaer Morhen“ alle Verbündeten-Quests abschließen: Ermion, Hjalmar, Ves/Roche, Lambert (Abgabe-Quest), Keira (nach Lambert-Verbündeten), Zoltan, Rittersporn (Trolle/Freier), Eskel, Letho. Sehr leicht verpassbar!', 'Story', verp=True)
t('Freund oder Feind?', 'bronze', 15, 'Schließe den Hexerauftrag zum Morvudd ab.', 'Hexerauftrag auf Skellige, in dem der Teufel Morvudd gejagt wird – Anschlagtafeln auf Skellige prüfen.', 'Aufträge')
t('Freunde mit gewissen Vorzügen', 'bronze', 15, 'Schließe die Nebenquest mit Keira Metz ab.', 'Komplette Questreihe mit Keira Metz in Velen. Verpassbar, wenn Keira im Laufe der Questreihe getötet wird.', 'Nebenquest', verp=True)
t('Bücherwurm', 'bronze', 15, 'Lies 30 Bücher, Tagebücher oder andere Dokumente.', 'Alle Bücher bei Händlern kaufen und lesen (blauer Text = noch ungelesen). Notizen und Briefe zählen ebenfalls.', 'Sammeln')
t('Mutant', 'bronze', 15, 'Fülle alle Mutagen-Slots.', 'Alle 4 Mutagen-Plätze freischalten (Charakterstufe) und je ein Mutagen einsetzen.', 'Charakter')
t('Etwas mehr', 'bronze', 15, 'Finde Ciri.', 'Story – automatisch.', 'Story')
t('Dendrologe', 'bronze', 15, 'Lerne alle Fähigkeiten eines Fertigkeitenbaums.', 'Einen der Bäume (Kampf, Zeichen, Alchemie, Allgemein) komplett skillen – mit Orten der Macht und Stufe 35 machbar. Mit Trank der Läuterung lassen sich Punkte umverteilen.', 'Charakter')
t('Ausbildung alter Schule', 'bronze', 15, 'Kontere 10 Angriffe nacheinander, ohne getroffen zu werden oder zu parieren.', 'Gegen einen Gegner, der viel angreift (z. B. Faustkampf oder Wolf). Nur kontern – nicht blocken/parieren und keinen Treffer kassieren.', 'Kampf')
t('Dreifache Gefahr', 'bronze', 15, 'Töte in einem Kampf 3 Gegner auf jeweils unterschiedliche Weise.', 'Z. B. einer mit Schwert, einer mit Igni, einer mit Bombe oder Armbrust. Banditengruppen eignen sich gut.', 'Kampf')
t('Asche zu Asche', 'bronze', 15, 'Schließe den Hexerauftrag „Therazane“ ab.', 'Hexerauftrag auf Skellige – Therazane ist ein Untoter in der Nähe von Fayrlund.', 'Aufträge')
t('Feuerfalle', 'bronze', 15, 'Zerstöre 10 Monsternester mit Bomben.', 'Fällt bei „Seuchenkontrolle“ nebenbei ab.', 'Erkundung')
t('Königsmörder', 'bronze', 15, 'Wirke an der Ermordung König Radovids mit.', 'Questreihe mit Roche, Ves und Thaler in Novigrad (nach der Schlacht um Kaer Morhen). Verpassbar, wenn man die vorbereitenden Quests mit Roche nicht erledigt.', 'Story', verp=True)
t('Ein Freund in Not', 'bronze', 15, 'Finde und rette Rittersporn.', 'Story in Novigrad – automatisch.', 'Story')
t('Königsmacher', 'bronze', 15, 'Schließe die Questreihe um die Thronfolge auf Skellige ab.', 'Hauptquest „Königsmacher“ auf Skellige – automatisch, egal wer König wird.', 'Story')
t('Der Feind meines Feindes', 'bronze', 15, 'Wirke 20-mal Axii, sodass sich Gegner gegenseitig töten.', 'Mit Axii (Delusion) einen Gegner verzaubern, der dann einen anderen Gegner tötet. Ab Stufe 3 von „Delusion“ besonders zuverlässig.', 'Kampf')
t('Furchtloser Vampirjäger', 'bronze', 15, 'Schließe den Hexerauftrag zur Bruxa/Katakan (Sarasti) ab.', 'Hexerauftrag um den Vampir Sarasti (Anschlagtafel). Vampiröl und den Absud „Schwarzes Blut“ vorbereiten.', 'Aufträge')
t('Das größte Übel ...', 'bronze', 15, 'Entzünde 10-mal das Gas einer Drachentraum-Bombe mit einem brennenden Gegner.', 'Drachentraum werfen und einen brennenden Gegner (Igni vorher) in die Gaswolke treiben – oder Igni direkt in die Wolke.', 'Kampf')
t('Familienberatung', 'bronze', 15, 'Finde die Frau und Tochter des Barons.', 'Story in Velen („Familienangelegenheiten“) – automatisch.', 'Story')
t('Artillerist', 'bronze', 15, 'Sammle Rezepte von mindestens 6 verschiedenen Bomben.', 'Bomben-Formeln bei Kräuterkundlern in Velen und Novigrad kaufen.', 'Sammeln')
t('Kartensammler', 'bronze', 15, 'Sammle alle Gwint-Karten des Hauptspiels.', 'Alle Karten aus dem Hauptspiel (ohne DLC). Mehrere Karten sind verpassbar (Gegner nur einmal, Turnier in Passiflora, Questkarten) – die Checkliste im Modul „Gwint-Karten“ nutzen. Bekannter Bug: wenn die Trophäe nicht kommt, eine weitere Gwint-Karte kaufen.', 'Gwint', verp=True, sammeln='gwint.html')
t('Flieder und Stachelbeeren', 'bronze', 15, 'Finde Yennefer.', 'Story in Weißgarten – automatisch.', 'Story')
t('Umweltunfreundlich', 'bronze', 15, 'Töte 50 Gegner mit Umgebungselementen.', 'Bienenstöcke mit Igni/Armbrust auf Gegner fallen lassen, Sumpfgas entzünden oder Gegner in Fallen locken. Am schnellsten: Gaswolken in Velen mit Igni.', 'Kampf')
t('Finesse', 'bronze', 15, 'Töte 5 Gegner in einem Kampf, ohne Schaden zu nehmen (ohne Quen).', 'Gegen schwache Ertrunkene oder Wölfe auf hoher Stufe; Gift erlaubt, Quen nicht.', 'Kampf')
t('Trankmeister', 'bronze', 15, 'Lerne 12 Trankrezepte.', 'Rezepte bei Kräuterkundlern kaufen bzw. in Schatzkisten finden.', 'Sammeln')
t('Nekromant', 'bronze', 15, 'Hilf Yennefer, Skjalls Leiche zu befragen.', 'Hauptquest auf Skellige mit Yennefer – automatisch.', 'Story')
t('Faust des Südsterns', 'bronze', 15, 'Gewinne einen Faustkampf, ohne Schaden zu nehmen.', 'Gegen einen schwachen Gegner (z. B. Faustkampf in Weißgarten/Velen) nur kontern.', 'Kampf')
t('Überwältigende Macht', 'bronze', 15, 'Habe die Boni aller Orte der Macht gleichzeitig aktiv.', 'Alle fünf Arten (Aard, Axii, Igni, Quen, Yrden) nacheinander aktivieren – die Boni halten ca. 30 Minuten (bzw. bis zum Meditieren). Gut in Skellige, wo die Orte nah beieinander liegen.', 'Erkundung')
t('Prüfung bestanden', 'bronze', 15, 'Schließe das Spiel ab.', 'Story – automatisch (vor NG+ Spielstand sichern).', 'Story')
t('Der Doppler-Effekt', 'bronze', 15, 'Löse das Doppler-Problem in Novigrad.', 'Questreihe um den Doppler Dudu in Novigrad. Dudu muss am Leben bleiben.', 'Nebenquest', verp=True)
t('Geh aufs Ganze', 'bronze', 15, 'Spiele in einer Gwint-Partie 3 Heldenkarten aus und gewinne.', 'Drei Heldenkarten (z. B. Geralt, Ciri, Yennefer) in derselben Partie ausspielen und gewinnen.', 'Gwint')
t('Geist des Waldes', 'bronze', 15, 'Schließe den Hexerauftrag zum Waldgeist (Leschij) ab.', 'Hexerauftrag mit dem Leschij in Velen.', 'Aufträge')
# ---------------- Hearts of Stone ----------------
H = 'hos'
t('Zurück an den Absender', 'bronze', 35, 'Töte 3 Gegner mit ihren eigenen Pfeilen.', 'Pfeile mit der Kampf-Fähigkeit zum Ablenken von Geschossen zurückschlagen – Banditen mit Bögen eignen sich.', 'Kampf', H)
t('Ich kann jederzeit aufhören', 'bronze', 35, 'Stehe gleichzeitig unter dem Einfluss von 7 Tränken oder Absuden.', 'Hohe Toxizitätsgrenze nötig (Alchemie-Fähigkeiten, Mutagene); Tränke und Absude mit niedriger Toxizität zuerst trinken.', 'Charakter', H)
t('Entdornte Wildrose', 'bronze', 35, 'Besiege alle gefallenen Ritter und durchsuche ihre Verstecke.', 'Die Lager der Ritter vom Orden der Flammenden Rose (Fragezeichen in Velen/Oxenfurt) – Kartenmarker im Nordosten.', 'Erkundung', H)
t('Ich trug Ophiri, bevor es in Mode kam', 'bronze', 50, 'Sammle alle Teile der ophirischen Rüstung, Pferdeausrüstung und ein ophirisches Schwert.', 'Beim ofirischen Händler (Hearts of Stone) Rüstungsteile und Pferdeausrüstung kaufen und ein ofirisches Schwert besorgen – genug Kronen sparen.', 'Sammeln', H)
t('Mörderblatt', 'bronze', 50, 'Gewinne eine Gwint-Partie mit einer Stärke von mindestens 187.', 'Starkes Deck (Nördliche Königreiche mit Engstbund + Kommandohorn) gegen einen schwachen Gegner, alle Karten in einer Runde ausspielen.', 'Gwint', H)
t('Das Ding küsse ich nicht', 'bronze', 35, 'Töte den Prinzen in Krötengestalt.', 'Hexerauftrag „Der Krötenprinz von Oxenfurt“ – den Prinzen bekämpfen statt zu retten.', 'Aufträge', H)
t('Genießen wir die gute Zeit!', 'bronze', 35, 'Nimm an allen Aktivitäten auf der Hochzeit teil.', 'Bei der Hochzeit mit Vlodimir alle Aktivitäten mitmachen, bevor die Feier endet. Verpassbar – vorher speichern!', 'Story', H, verp=True)
t('Kaufrausch', 'bronze', 35, 'Ersteige alle Gegenstände bei der Auktion der Borsodys.', 'Bei der Versteigerung im Auktionshaus der Borsodys (DLC-Hauptquest) alle Posten ersteigern – viel Geld mitbringen und vorher speichern.', 'Story', H, verp=True)
t('Kurator der Albträume', 'bronze', 35, 'Stelle alle Albträume von Iris in der Gemalten Welt wieder her.', 'In der Gemalten Welt (Haus der Iris) alle Albträume und Erinnerungen aufdecken.', 'Story', H, verp=True)
t('Pacta Sunt Servanda', 'bronze', 35, 'Schließe Hearts of Stone ab.', 'Story-Ende des DLC – automatisch.', 'Story', H)
t('Einer gegen alle', 'bronze', 50, 'Provoziere alle Albträume von Iris gleichzeitig und besiege sie.', 'In der Gemalten Welt alle Albträume gleichzeitig angreifen – vorher speichern, Quen und Tränke nutzen.', 'Kampf', H, verp=True)
t('Muuhrd und Totschlag', 'bronze', 35, 'Töte 20 Kühe.', 'Kühe außerhalb von Siedlungen töten (Wachen beobachten!), z. B. auf Weiden in Velen. Pro Kuh kann Unwillen entstehen – abseits der Wachen.', 'Sonstiges', H, geheim=True)
t('Geiler Stil, Alter!', 'bronze', 35, 'Rutsche mindestens 10 Sekunden am Stück einen Abhang hinunter.', 'Auf Skellige einen langen, steilen Berg hinunterrutschen (z. B. vom Hang bei Kaer Trolde).', 'Sonstiges', H, geheim=True)
# ---------------- Blood and Wine ----------------
B = 'bw'
t('Der Hexer im Süden', 'bronze', 35, 'Reise ins Herzogtum Toussaint.', 'Automatisch zu Beginn von Blood and Wine.', 'Story', B)
t('Der Held von Toussaint', 'bronze', 35, 'Erhalte den Orden der Vitis Vinifera.', 'Story-Abschluss mit dem guten Ende – automatisch.', 'Story', B)
t('Verurteilt in Toussaint', 'bronze', 35, 'Lass dich in Toussaint einsperren.', 'Eine Wache in Beauclair angreifen und sich festnehmen lassen.', 'Sonstiges', B)
t('Ein denkwürdiger Ritter', 'bronze', 35, 'Gewinne alle Disziplinen des Ritterturniers fehlerfrei.', 'Großes Ritterturnier in Beauclair: alle Disziplinen ohne Fehler gewinnen – vorher speichern.', 'Story', B, verp=True)
t('Inbild der fünf Rittertugenden', 'bronze', 35, 'Erhalte Aerondight von der Dame vom See.', 'In der Questreihe um die Ritterlichkeit in allen Gesprächen und Taten ritterlich handeln, dann am See Aerondight erhalten.', 'Nebenquest', B, verp=True)
t('Zu Hause ist es am schönsten', 'bronze', 35, 'Schöpfe alle Möglichkeiten zum Ausbau von Corvo Bianco aus.', 'Alle Ausbauten beim Majordomus Barnabas-Basil in Auftrag geben (Gemälde, Rüstungsständer, Garten …). Viel Geld nötig.', 'Sammeln', B)
t('Jeden Stein umgedreht', 'bronze', 50, 'Finde alle Großmeister-Schemata aller Hexerschulen.', 'Schatzsuchen „Großmeister-Ausrüstung“ für Greif, Katze, Bär, Mantikor (Toussaint, inkl. Mantikor-Set im DLC-Gebiet).', 'Sammeln', B)
t('Ein Gwint-Problem', 'bronze', 50, 'Sammle alle Karten des Skellige-Decks.', 'Alle Karten der Skellige-Fraktion aus Blood and Wine – siehe Gwint-Modul, Kategorie „Skellige-Deck“.', 'Gwint', B, sammeln='gwint.html')
t('Blut und Wein', 'bronze', 35, 'Versöhne die verfeindeten Weingüter und lass einen Wein nach dir benennen.', 'Fehde der Weingüter: Belgaard, Coronata und Vermentino versöhnen und am Ende einen Wein nach Geralt benennen lassen.', 'Nebenquest', B)
t('Volle Synergie', 'bronze', 35, 'Schalte den Bonus für das Tragen aller Teile einer Hexerschule frei.', 'Komplettes Großmeister-Set (inkl. Schwerter) einer Schule anlegen.', 'Ausrüstung', B)
t('Waffe „H“', 'bronze', 35, 'Entwickle eine Mutation.', 'Im Laufe der Story mit Regis das Mutations-Labor freischalten und eine Mutation erforschen.', 'Charakter', B)
t('Hasta la Vista', 'bronze', 50, 'Töte einen eingefrorenen Gegner mit einem Armbrustbolzen.', 'Nordwind-Bombe werfen und einen eingefrorenen Gegner mit Armbrust erledigen.', 'Kampf', B)
t('David und Golyat', 'bronze', 35, 'Triff Golyat mit einem Armbrustbolzen ins Auge.', 'Im Kampf gegen den Riesen Golyat (Questgebiet Toussaint) das Auge mit der Armbrust treffen.', 'Kampf', B)

data = {
  'spiel': 'witcher3', 'psn_suche': 'Witcher 3', 'forum_url': 'https://www.trophies.de/forum/thema/101440-troph%C3%A4en-leitfaden-the-witcher-iii-wild-hunt/', 'standard_version': 'ps4',
  'zusammenfassung': '79 Trophäen (53 Hauptspiel · 13 Hearts of Stone · 13 Blood and Wine) · Platin nur Hauptspiel',
  'gruppen': [{'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'}, {'id': 'hos', 'name': 'Hearts of Stone', 'psn': '001'}, {'id': 'bw', 'name': 'Blood and Wine', 'psn': '002'}],
  'roadmap': [
    {'titel': 'Todesmarsch wählen', 'text': 'Neues Spiel auf „Todesmarsch!“ – nie senken. Hearts of Stone & Blood and Wine im selben Durchgang spielen.'},
    {'titel': 'Gründlicher Durchgang', 'text': 'Alle Hexeraufträge, Faustkämpfe, Pferderennen und Gwint-Karten sofort mitnehmen, sobald sie verfügbar sind.'},
    {'titel': 'Kaer Morhen vorbereiten', 'text': 'Vor der Schlacht um Kaer Morhen alle Verbündeten-Quests abschließen (Volles Haus).'},
    {'titel': 'Aufräumen', 'text': 'Kampf-Trophäen (Kopfschüsse, Axii, Umgebung), Nester, Orte der Macht und Wegweiser nach der Story erledigen.'},
  ],
  'hinweise': ['Namen und Texte kommen nach der PSN-Verknüpfung direkt aus deiner PSN API (offizielle deutsche Texte, Seltenheit, Datum).',
               'Tipps zusammengestellt nach öffentlichen Leitfäden (u. a. GIGA, trophies.de, PC Games) – Angaben ohne Gewähr.'],
  'trophaeen': T,
}
p = pathlib.Path(__file__).resolve().parent.parent / 'content' / 'witcher3' / 'trophaeen.json'
p.write_text(json.dumps(data, ensure_ascii=False, indent=1), 'utf-8')
from collections import Counter
print(len(T), Counter((x['gruppe'], x['stufe']) for x in T), sum(x['gs'] for x in T if x['gruppe']=='haupt'))
