"""Erzeugt die Inhalte für Naughty Bear (PS3, 2010) – content/naughtybear.

Eigener deutscher Platin-Leitfaden nach dem trophies.de-Leitfaden (Thema 36426, Hauptspiel + DLC Episode 9 und 10),
in eigenen Worten. Alles ohne Gewähr. Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib

HIER = pathlib.Path(__file__).resolve().parent
OUT = HIER.parent / 'content' / 'naughtybear'
OUT.mkdir(parents=True, exist_ok=True)
FORUM = 'https://www.trophies.de/forum/thema/36426-troph%C3%A4en-leitfaden-naughty-bear/'

PUNKTE = ('Gemeinheitspunkte zählen über alle Episoden und Herausforderungen zusammen. So gibt es viele Punkte: zu Beginn eines Levels möglichst viel sabotieren, '
          'Bären beim Reparieren erschrecken und erst dann töten – dabei immer einen hohen Multiplikator halten. Ein gefangener Bär, den andere befreien wollen, '
          'liefert oft zwei Ultrakills hintereinander. Kommt beim Pokale-Farmen nebenbei.')
POKAL = ('Jedes der sieben Kapitel besteht aus der Story-Episode und Herausforderungen. Ein höherer Pokal zählt auch für die niedrigeren Stufen '
         '(z. B. 4 Platin-Pokale reichen für „Glänzend!“). Gute Kostüme mit passenden Boni wählen und für Platin auf Ultrakills, Sabotage und Multiplikator setzen. '
         'Video mit den nötigen Punktzahlen pro Level im trophies.de-Leitfaden verlinkt.')
KOSTUEM = 'Klamauk-Kostüm: Das Kostüm gibt es über die Pokale im genannten Kapitel. Im Kostüm-Menü vor der Episode auswählen.'
IRONIE = 'Ironischer Mord: Das Objekt sabotieren, warten bis der Bär es reparieren will, dann am Objekt den Ultrakill auslösen. Geht in der Story-Episode oder in der passenden Herausforderung.'
ONLINE = 'Online-Trophäe: Mehrspieler nötig. Ob die Server noch laufen, ist nicht geprüft – am besten mit Boost-Partnern verabreden.'
DLC_BUG = ('Bekannter Fehler: Wer online einen Platin-Pokal in einer DLC-Episode holt, verhindert die Trophäe (die Statistik wird auf den Server geladen). '
           'Deshalb diese Episode offline spielen.')

H, D9, D10 = 'haupt', 'dlc9', 'dlc10'
# (Name, Stufe, Beschreibung, Voraussetzung, Tipp, Kategorie, Gruppe, online)
T = [
    ('Der absolute Gemeinheitswahn!', 'platin', 'Erhalte alle Trophäen des Hauptspiels.', 'Alle 50 anderen Trophäen des Hauptspiels (ohne DLC).', 'Kommt automatisch mit der letzten Hauptspiel-Trophäe.', 'Platin', H, False),
]
EP = [('Komm raus und spiele', 'Party'), ('Wähle Naughty: Lass dich nicht töten', ''), ('Endlich wieder eine Privatsphäre', ''), ('Das Jammern hat ein Ende', ''),
      ('Oily Moily!', ''), ('Bedrohung eliminiert', '')]
for i, (n, _) in enumerate(EP, 1):
    T.append((n, 'bronze', f'Schließe Episode {i} ab.', 'Keine.' if i == 1 else f'Episode {i - 1}.', 'Story – kommt automatisch.', 'Story', H, False))
for n, z in [('Millionärsklub', '1 Million'), ('Multimillionärsklub', '10 Millionen'), ('Klub der Verrückten', '25 Millionen'), ('Klub der Monster', '50 Millionen'),
             ('Klub der Bettkriecher', '75 Millionen'), ('Klub der Gemeinsten', '100 Millionen')]:
    T.append((n, 'bronze', f'Sammle insgesamt {z} Gemeinheitspunkte.', 'Keine.', PUNKTE, 'Gemeinheitspunkte', H, False))
for n, bär, ep, objekt in [('Partyverderber!', 'Daddles', 1, 'dem Plattenspieler'), ('Die Politik wird ertränkt!', 'Chubby', 2, 'der Disco-Toilette'),
                           ('Sieh mal HIER, Cozy!', 'Cozy', 3, 'dem Fernseher in der Hütte'), ('Immer cool bleiben!', 'Nibbles', 4, 'dem Kühlschrank in der Hütte'),
                           ("Trembles' Energieproblem!", 'Trembles', 5, 'dem Stromkasten'), ('Getriebekopf!', 'Fluffy', 6, 'dem Förderband')]:
    T.append((n, 'bronze', f'Töte {bär} ironisch mit {objekt}.', f'Episode {ep} bzw. die Herausforderung mit {objekt}.', IRONIE, 'Ironische Morde', H, False))
T.append(('Heiß wie die Sonne!', 'bronze', 'Töte Sunbeam ironisch mit dem Lagerfeuer.', 'Episode 7 bzw. die Herausforderung mit dem Lagerfeuer.',
          'Vor allem Glückssache. Sicherer: In der Killer-Herausforderung bis zum letzten Abschnitt spielen, Sunbeam unbemerkt zum Feuer folgen und dort töten. '
          'Dafür ein Kostüm mit der Eigenschaft „unbemerkt unter anderen bewegen“ wählen.', 'Ironische Morde', H, False))
for n, ep, b, t in [
    ('Maximale Sicherheit', 1, 'Rufe vier Polizisten auf die Insel.', 'Bären so lange ängstigen, bis sie Hilfe holen – insgesamt vier Polizisten müssen kommen. Lässt sich mit „In Bärenstadt geht das Böse um“ kombinieren.'),
    ('Harakiri', 2, 'Treibe vier Ninjas in den Wahnsinn, bis sie sich selbst töten.', 'Die Ninjas nicht angreifen, nur erschrecken, bis sie wahnsinnig sind, dann per Ultraschreck zum Selbstmord bringen.'),
    ('Gib mir meinen Frieden!', 3, 'Zerstöre alle Vogelkameras.', 'Revolver oder Uzi nötig. Nah an die Kameras herangehen, dann lassen sie sich treffen.'),
    ('Wettlauf mit dem Tod', 4, 'Verhindere, dass Zombären andere Bären töten.', 'Mit dem Meister-Miyagi-Kostüm spielen. Nibbles so schnell wie möglich töten und danach zur Hütte laufen.'),
    ('Elitetrottel', 5, 'Töte jeden SWAT-Bären mit einem Objekt, ohne entdeckt zu werden.', 'Objekte wie Ölturm, Telefon oder Stromkasten nutzen. Fallen sind erlaubt, nur nicht entdeckt werden.'),
    ('Rebellion', 6, 'Stürze RoboPrime und greife Fluffy an.', 'Im RoboPrime-Kostüm (rote Sehschlitze) spielen. RoboPrime ausschalten, dann Fluffy angreifen – die anderen Roboter halten dich für den Boss und helfen.'),
    ('Auflösung', 7, 'Töte alle Alien-Bären per Ultrakill mit der Strahlenpistole.', 'Das Imperator-Xoon-Kostüm bringt die Strahlenpistole gleich mit. Sonst liegt zu Beginn eine im Wald vor einem der Bootsstege.')]:
    T.append((n, 'bronze', b, f'Episode {ep}.', f'Geheime Mission in Episode {ep}. ' + t, 'Geheime Missionen', H, False))
for n, kost, b, quelle, t in [
    ('Kampf der Zwillinge', 'Wachtmeister Gordon', 'Töte Wachtmeister Gordon per Revolver-Ultrakill.', 'Gold in 1-1, 1-2 und 1-3', 'Episode 1 im Gordon-Kostüm spielen und so lange Verstärkung anlocken, bis Gordon (eckiger Hut) erscheint.'),
    ('Befehlskette', 'Hauptmann Naughty', 'Töte Colonel Ketchup per Uzi-Ultrakill.', 'Bronze in 3-1, 3-2 und 3-3', 'Colonel Ketchup ist im letzten Bereich von Episode 3.'),
    ('In Bärenstadt geht das Böse um', 'Zombär-Oodoo', 'Töte vier Polizisten per Knochen-Ultrakill.', 'Gold in 4-1, 4-2 und 4-3', 'In Episode 1 vier Polizeibären herbeirufen und mit dem Knochen töten – zusammen mit „Maximale Sicherheit“ machbar.'),
    ('Erforschung neuer Technologien', 'Imperator Xoon', 'Töte R0B0-PR1M3 per Strahlenpistolen-Ultrakill.', 'Gold in 7-1, 7-2 und 7-3', 'In Episode 6 spielen.'),
    ('Chi vs Voodoo', 'Meister Miyagi', 'Exekutiere Oodoo per Schwert-Ultrakill.', 'Gold in 2-1, 2-2 und 2-3', 'In Episode 4 spielen.'),
    ('Attentat auf Attentäter', 'E.L.I.T.E Mahoney', 'Töte Miyagi per Ultrakill mit der schallgedämpften Pistole.', 'Gold in 5-1, 5-2 und 5-3', 'Kapitel 2 im Mahoney-Kostüm spielen und die Ninjas erschießen.'),
    ('Laut vs Lautlos', 'R0B0-PR1M3', 'Töte E.L.I.T.E Mahoney per Power-Faust-Ultrakill.', 'Gold in 6-1, 6-2 und 6-3', 'Kapitel 5 im Robo-Kostüm spielen.'),
    ('Rache!', 'Naughtyhorn', 'Besiege Imperator Xoon mit Verhornung.', '100 Millionen Gemeinheitspunkte', 'Kapitel 7 im Einbär-Kostüm spielen und unbewaffnet angreifen, bis ein Ultrakill möglich ist.')]:
    T.append((n, 'bronze', b, f'Kostüm „{kost}“ ({quelle}).', KOSTUEM.replace('über die Pokale im genannten Kapitel', 'für ' + quelle) + ' ' + t, 'Kostüm-Trophäen', H, False))
T += [
    ('Wirklich unsichtbar!', 'bronze', 'Bestehe eine Unsichtbarkeits-Herausforderung, ohne entdeckt zu werden.', 'Unsichtbarkeits-Herausforderung freigeschaltet.',
     'Der Zähler unten links muss auf null bleiben. Am besten die erste verfügbare Unsichtbarkeits-Herausforderung nehmen.', 'Herausforderungen', H, False),
    ('Voller Zorn!', 'bronze', 'Bestehe die Unverwundbarkeits-Herausforderung ohne Waffen.', 'Unverwundbarkeits-Herausforderung freigeschaltet.',
     'Sabotieren, verstecken und reparierende Bären per Ultrakill töten. Schon der kleinste Energieverlust beendet den Versuch – auch durch eigene Fallen.', 'Herausforderungen', H, False),
    ('Töten mit Stil', 'bronze', 'Beende die Killer-Herausforderung ohne Waffe.', 'Killer-Herausforderung freigeschaltet.', 'Nur mit Ultrakills, Objekten und Fallen arbeiten, keine Waffe aufnehmen.', 'Herausforderungen', H, False),
    ('Gnadenreich', 'bronze', 'Bestehe eine Wahnsinns-Herausforderung, ohne jemanden zu töten.', 'Wahnsinns-Herausforderung freigeschaltet.',
     'Bärenfallen auslegen und warten, bis ein Bär hineintappt. Dann den Retter erschrecken und sofort verstecken – wiederholen, bis alle Bären helfen kommen. '
     'Befreit sich der Gefangene selbst, die Falle woanders neu aufstellen.', 'Herausforderungen', H, False),
    ('Falltastisch!', 'bronze', 'Verletze alle Bären in „1-2 Freundlich: Die Friedliche Party“.', 'Herausforderung 1-2.',
     'Zuerst Auto und Boot zerstören, dann alle Telefone. Danach Bären in Fallen locken, erschrecken und verletzen, bis alle humpeln. Wirklich jeder Bär muss betroffen sein.', 'Herausforderungen', H, False),
    ('Ganz schön knapp!', 'bronze', 'Beende eine Tempo-Herausforderung mit einer Sekunde Restzeit.', 'Tempo-Herausforderung freigeschaltet.',
     'Nach der Rückkehr zur Hütte warten, bis nur noch eine Sekunde übrig ist, dann die Taste drücken.', 'Herausforderungen', H, False),
    ('Anführer des Rudels', 'bronze', 'Gewinne eine Mehrspielerpartie und rufe den Gegnern „HASELNUSS!“ zu.', 'Online-Mehrspieler.', ONLINE, 'Online', H, True),
    ('Einbär', 'bronze', 'Töte einen Einbär oder lass ihn platzen.', 'Keine.', 'Geheime Trophäe. Der Einbär erscheint ab und zu von selbst – die Vorschau oben rechts kündigt ihn an. Kein Sammelobjekt, sondern Zufall.', 'Sonstiges', H, False),
    ('Glänzend!', 'silber', 'Gewinne 28 Bronze-, 16 Silber-, 8 Gold- oder 4 Platin-Pokale.', 'Keine.', POKAL, 'Pokale', H, False),
    ('Bravourös!!', 'silber', 'Gewinne 28 Silber-, 16 Gold- oder 8 Platin-Pokale.', 'Keine.', POKAL, 'Pokale', H, False),
    ('Oh, mein GOLD!!!', 'silber', 'Gewinne 28 Gold- oder 16 Platin-Pokale.', 'Keine.', POKAL, 'Pokale', H, False),
    ('Voller Kleiderschrank', 'silber', 'Schalte alle Kostüme frei.', 'Kapitel 1–7, Gold-Ränge, 100 Millionen Punkte, Gold in allen Top-Hat-Herausforderungen.',
     'Die Kostüme gibt es für: Abschluss der Kapitel 1–7, Gold in den Episoden 1–7, Bronze- bzw. Gold-Ränge in den Kapitel-Sets, 100 Millionen Gemeinheitspunkte und Gold in allen Top-Hat-Herausforderungen. '
     'Kommt mit den Pokal-Trophäen und dem Punkte-Grind von selbst.', 'Pokale', H, False),
    ('Glorreich!', 'silber', 'Gewinne eine Angriffspartie, ohne eine Einbärstatue zu verlieren.', 'Online-Mehrspieler (Angriff).', ONLINE, 'Online', H, True),
    ('Runter von meinem Planeten!', 'gold', 'Schließe Episode 7 ab.', 'Episode 6.', 'Story – kommt automatisch.', 'Story', H, False),
    ('Spinner!!!!!', 'gold', 'Gewinne 28 Platin-Pokale.', 'Alle Episoden und Herausforderungen frei.', POKAL + ' Die schwerste Trophäe des Hauptspiels.', 'Pokale', H, False),
    ('Klub der Allergemeinsten', 'gold', 'Sammle insgesamt 250 Millionen Gemeinheitspunkte.', 'Keine.', PUNKTE + ' Meist die letzte Trophäe.', 'Gemeinheitspunkte', H, False),
    # DLC Episode 9
    ('Der Schatz ist mein!', 'bronze', 'Beende Episode 9.', 'DLC „Der Schatz von Bärbart“.', 'Story – kommt automatisch.', 'DLC Episode 9', D9, False),
    ('Der Schatz liegt auf einer anderen Insel', 'bronze', 'Zerstöre alle Schatztruhen in Episode 9.', 'DLC Episode 9.',
     'Geht in der Episode oder den Herausforderungen. Die Truhen im Wald sind schwer zu sehen – und die großen Truhen im Wasser nicht vergessen.', 'DLC Episode 9', D9, False),
    ('Wer lacht jetzt?!', 'bronze', 'Töte Giggles ironisch mit der Spielzeugkiste aus der Disco.', 'DLC Episode 9.',
     'Kiste sabotieren, nachdem Giggles vorbeigelaufen ist. Dann das Fenster am Bootshaus einschlagen, damit er zurückkommt und die Kiste repariert – jetzt zuschlagen.', 'DLC Episode 9', D9, False),
    ('Ein Klassiker kehrt zurück', 'bronze', 'Töte Meister Miyagi in Episode 9 mit dem Piraten-Naughty-Kostüm per Säbel-Ultrakill.', 'DLC Episode 9, Kostüm „Piraten-Naughty“.',
     'Zuerst nur die Piraten angreifen, damit sie um Hilfe rufen. Beim zweiten Hilferuf kommt Miyagi als Verstärkung.', 'DLC Episode 9', D9, False),
    ('Loser 9', 'bronze', 'Beende Episode 9 mit genau neun Punkten.', 'DLC Episode 9.',
     'In der Tempo-Herausforderung zu Beginn die Falle nehmen und dich mehrmals selbst hineinstellen, bis genau 30 Punkte erreicht sind. Dann zum Tor laufen und die Zeit ablaufen lassen – keine anderen Bären erschrecken.', 'DLC Episode 9', D9, False),
    ('Riesenberg Gold', 'gold', 'Hole Gold in Episode 9 und allen ihren Herausforderungen.', 'DLC Episode 9, offline spielen.',
     'Nötige Punkte: Episode 9 – 2.800.000 · 9-1 Killer – 2.900.000 · 9-2 Tempo – 2.000.000 · 9-3 Wahnsinn – 2.477.000 · 9-4 Top Hat – 3.853.305. ' + DLC_BUG +
     ' Kommt sie trotzdem nicht: Level 1 der Episode erneut auf Gold spielen. Hilft das nicht, die Spieldaten (nicht die Speicherdaten) löschen, den DLC neu installieren und eine Folge der Episode spielen.', 'DLC Episode 9', D9, False),
    # DLC Episode 10
    ('Hart wie ein Sargnagel', 'bronze', 'Schließe Episode 10 ab.', 'DLC „Das Vamphorn“.', 'Story – kommt automatisch.', 'DLC Episode 10', D10, False),
    ('Das Geheimnis ist die Liebe', 'bronze', 'Töte Stardust ironisch mit dem Industriemixer.', 'DLC Episode 10.',
     'Mixer sabotieren und warten, bis Stardust ihn repariert – im Abschnitt 3 den Ultrakill auslösen. Vorher keine Bären töten und nichts zerstören, sonst kommt er nicht.', 'DLC Episode 10', D10, False),
    ('Hast du „Steak“ gesagt?', 'bronze', 'Töte das Vamphorn in einem Spiel dreimal mit dem Herd.', 'DLC Episode 10.',
     'Gemeint ist der Grill draußen – einmal pro Abschnitt. Grill sabotieren, im Schrank verstecken und zuschlagen, wenn das Vamphorn repariert.', 'DLC Episode 10', D10, False),
    ('Sonnenimmunität', 'bronze', 'Töte Sunbeam im Vamphorn-Kostüm per Vampir-Ultrakill.', 'DLC Episode 10, Kostüm „Vamphorn“ (nach Installation verfügbar).',
     'Am besten in Abschnitt 2: erst alle anderen Bären töten, dann Sunbeam erschrecken oder schlagen, bis der Ultrakill möglich ist.', 'DLC Episode 10', D10, False),
    ('Nicht ins Sonnenlicht, du Idiot!', 'bronze', 'Lass dich im Vamphorn-Kostüm von Sunbeam töten.', 'DLC Episode 10, Kostüm „Vamphorn“.',
     'Wie bei „Sonnenimmunität“ in Abschnitt 2 erst alle anderen Bären ausschalten und dich dann von Sunbeam erwischen lassen.', 'DLC Episode 10', D10, False),
    ('Pakt mit dem Teufel!', 'bronze', 'Beende eine Vamphorn-Partie mit vier Spielern, ohne ein Leben zu verlieren.', 'Online, 4 Spieler.', ONLINE, 'DLC Episode 10', D10, True),
    ('Tanzbär', 'bronze', 'Gewinne eine Tanzbär-Partie mit vier Spielern mit mehr als einer Minute Vorsprung.', 'Online, 4 Spieler.', ONLINE, 'DLC Episode 10', D10, True),
    ('Ein Haufen Plüsch!', 'bronze', 'Beende eine Entplüschung-Partie mit vier Spielern und Kill-Limit 100.', 'Online, 4 Spieler.', ONLINE, 'DLC Episode 10', D10, True),
    ('So knapp!', 'bronze', 'Beende eine Partie „Dem Ted überlassen“ mit vier Spielern als letzter Überlebender.', 'Online, 4 Spieler.', ONLINE, 'DLC Episode 10', D10, True),
    ('Goldrausch', 'silber', 'Hole Gold in Episode 10 und allen ihren Herausforderungen.', 'DLC Episode 10, offline spielen.',
     'Nötige Punkte: Episode 10 – 5.900.000 · 10-1 Tempo – 4.500.000 · 10-2 Killer – 6.000.000 · 10-3 Unverwundbar – 4.500.000 · 10-4 Top Hat – 6.250.000. '
     'Empfohlene Kostüme: Danger Bear, Meister Miyagi oder Vamphorn. ' + DLC_BUG, 'DLC Episode 10', D10, False),
]
TR = [{'id': f'nb_{n:02d}', 'psn_id': None, 'name': a, 'stufe': b, 'gs': None, 'beschreibung': c, 'voraussetzung': d, 'tipp': e, 'kategorie': f,
       'gruppe': g, 'verpassbar': False, 'online': o, **({'geheim': True} if a == 'Einbär' else {})} for n, (a, b, c, d, e, f, g, o) in enumerate(T)]


def zz(g):
    return {s: sum(1 for t in TR if t['stufe'] == s and t['gruppe'] == g) for s in ('platin', 'gold', 'silber', 'bronze')}


assert zz(H) == {'platin': 1, 'gold': 3, 'silber': 5, 'bronze': 42}, zz(H)
assert zz(D9) == {'platin': 0, 'gold': 1, 'silber': 0, 'bronze': 5} and zz(D10) == {'platin': 0, 'gold': 0, 'silber': 1, 'bronze': 9}

ROADMAP = [
    {'titel': '1. Story', 'text': 'Episoden 1–7 durchspielen. Nebenbei die ironischen Morde und die geheimen Missionen der Episoden mitnehmen, wo es sich anbietet.'},
    {'titel': '2. Herausforderungen & Pokale', 'text': 'Alle Herausforderungen spielen und Pokale hochziehen – Ziel sind 28 Platin-Pokale („Spinner!!!!!“), die übrigen Pokal-Trophäen kommen mit. '
     'Dabei die Sonderaufgaben erledigen: unsichtbar, waffenlos, ohne Kills, alle in 1-2 verletzen, eine Sekunde Restzeit.'},
    {'titel': '3. Kostüme', 'text': 'Mit den Pokalen schaltest du die Klamauk-Kostüme frei. Mit jedem Kostüm die passende Ultrakill-Trophäe holen. Gold in allen Top-Hat-Herausforderungen für „Voller Kleiderschrank“.'},
    {'titel': '4. Gemeinheitspunkte', 'text': '250 Millionen Punkte insgesamt – kommt größtenteils beim Pokale-Farmen. Den Rest in einem ergiebigen Level grinden.'},
    {'titel': '5. Online', 'text': '„Anführer des Rudels“ und „Glorreich!“ mit Boost-Partnern.'},
    {'titel': '6. DLC (optional)', 'text': 'Episode 9 und 10 offline spielen (Fehler bei Online-Platin-Pokalen). Die vier Mehrspieler-Trophäen aus Episode 10 brauchen vier Spieler.'},
]
HINWEISE = [
    'Hauptspiel: 51 Trophäen (1 Platin, 3 Gold, 5 Silber, 42 Bronze). DLC Episode 9: 6 Trophäen, DLC Episode 10: 10 Trophäen. Platin braucht keine DLC-Trophäen.',
    'Online-Trophäen: im Hauptspiel „Anführer des Rudels“ und „Glorreich!“, im DLC 10 vier Mehrspieler-Partien mit vier Spielern.',
    'Keine Sammelobjekte. Der Einbär erscheint zufällig.',
    'DLC-Fehler: Ein online geholter Platin-Pokal in Episode 9/10 kann „Riesenberg Gold“ bzw. „Goldrausch“ verhindern – offline spielen.',
    'Achtung: Der zweite verlinkte Leitfaden (playstationtrophies.org) gehört zum PSN-Nachfolger „Naughty Bear: Panic in Paradise“ – ein anderes Spiel mit eigener Liste.',
]
json.dump({'spiel': 'naughtybear', 'psn_suche': 'Naughty Bear', 'forum_url': FORUM, 'standard_version': 'ps3',
           'zusammenfassung': '51 Trophäen im Hauptspiel · 1 Platin · 3 Gold · 5 Silber · 42 Bronze · dazu 16 DLC-Trophäen · 2 Online-Trophäen im Hauptspiel',
           'gruppen': [{'id': H, 'name': 'Hauptspiel', 'psn': 'default'}, {'id': D9, 'name': 'DLC Episode 9: Der Schatz von Bärbart', 'psn': '001'},
                       {'id': D10, 'name': 'DLC Episode 10: Das Vamphorn', 'psn': '002'}],
           'roadmap': ROADMAP, 'hinweise': HINWEISE, 'trophaeen': TR}, open(OUT / 'trophaeen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

KAT = [
    {'id': 'pokale', 'name': 'Platin-Pokale', 'kurz': 'P', 'farbe': '#ffc23d', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Jedes Kapitel hat die Story-Episode und vier Herausforderungen (die vierte ist Top Hat). Für „Spinner!!!!!“ reichen 28 der 35 Platin-Pokale. Abhaken, sobald ein Level Platin hat.',
     'eintraege': [{'id': f'pk_{k}_{l}', 'name': f'Kapitel {k} · ' + ('Story-Episode' if l == 0 else (f'Herausforderung {k}-4 (Top Hat)' if l == 4 else f'Herausforderung {k}-{l}')),
                    'ort': f'Kapitel {k}', 'hinweis': 'Gold in Top Hat schaltet ein Kostüm für „Voller Kleiderschrank“ frei' if l == 4 else ''} for k in range(1, 8) for l in range(0, 5)]},
    {'id': 'missionen', 'name': 'Morde & Missionen', 'kurz': 'M', 'farbe': '#e3262e', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Ironische Morde, geheime Missionen und Kostüm-Ultrakills.',
     'eintraege': [{'id': 'mm_' + t['id'], 'name': t['name'], 'ort': t['beschreibung'], 'hinweis': t['voraussetzung']} for t in TR if t['kategorie'] in ('Ironische Morde', 'Geheime Missionen', 'Kostüm-Trophäen')]},
    {'id': 'zaehler', 'name': 'Gemeinheitspunkte', 'kurz': '#', 'typ': 'zaehler', 'farbe': '#c9a98c', 'trophaee': None, 'quelle': 'eigener Leitfaden',
     'beschreibung': 'Gesamtpunkte in Millionen eintragen (Statistik im Spiel).',
     'eintraege': [{'id': 'z_punkte', 'name': 'Gemeinheitspunkte (Millionen)', 'ziel': 250, 'ort': 'Klub der Allergemeinsten', 'hinweis': 'Zwischenstufen: 1 · 10 · 25 · 50 · 75 · 100 Mio.'},
                   {'id': 'z_platin', 'name': 'Platin-Pokale', 'ziel': 28, 'ort': 'Spinner!!!!!', 'hinweis': ''}]},
]
json.dump({'spiel': 'naughtybear', 'kategorien': KAT}, open(OUT / 'sammeln.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

SPIEL = {
    'id': 'naughtybear', 'titel': 'Naughty Bear', 'kurztitel': 'Naughty Bear', 'theme': 'naughtybear', 'genre': 'Action (Third Person, schwarzer Humor)',
    'entwickler': 'Artificial Mind and Movement (A2M) · Publisher 505 Games', 'release': '2010', 'plattformen': ['PS3', 'Xbox 360'],
    'beschreibung': 'Auf Perfection Island wird Naughty Bear nicht zur Party eingeladen – also rächt sich der Teddy mit Sabotage, Fallen und „Ultrakills“ an den anderen Plüschbären. '
                    'Sieben Episoden, viele Herausforderungen, Kostüme und Punktejagd.',
    'kennzahlen_liste': [['Trophäen', 51, '1 Platin · 3 Gold · 5 Silber · 42 Bronze'], ['DLC-Trophäen', 16, 'Episode 9 + 10'], ['Episoden', 7],
                         ['Platin-Pokale', 28, 'für „Spinner!!!!!“'], ['Online', 2, 'im Hauptspiel']],
    'hinweis': 'Für Platin zählen nur die Hauptspiel-Trophäen. Zwei davon sind online. Bei den DLC-Episoden offline spielen – ein online geholter Platin-Pokal kann die Gold-Trophäen sperren.',
    'cover': {'igdb_suche': 'Naughty Bear'}, 'igdb_suche': 'Naughty Bear',
    'versionen': [{'id': 'ps3', 'name': 'PS3', 'info': '51 Trophäen inkl. Platin + 16 DLC', 'art': 'platin'},
                  {'id': 'x360', 'name': 'Xbox 360', 'info': 'Erfolge · 1000 G', 'art': 'erfolge', 'gamerscore': 1000}],
    'module': [
        {'id': 'trophaeen', 'titel': 'Platin-Leitfaden', 'kicker': 'Leitfaden', 'text': 'Deutscher Leitfaden mit Roadmap, allen 51 Hauptspiel- und 16 DLC-Trophäen samt Voraussetzungen und Tipps – Fortschritt aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Platin-Checkliste', 'kicker': 'Checkliste', 'text': 'Alle 35 Level für die Platin-Pokale (inkl. Top Hat), ironische Morde, geheime Missionen, Kostüm-Ultrakills und Punktezähler.', 'url': 'sammeln.html'},
    ],
    'links': [['Trophäen-Leitfaden (trophies.de)', FORUM], ['Panic in Paradise – Trophy Guide (playstationtrophies.org)', 'https://www.playstationtrophies.org/game/naughty-bear-panic-in-paradise/guide/']],
}
json.dump(SPIEL, open(OUT / 'spiel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Trophäen', len(TR), '· Checkliste', {k['id']: len(k['eintraege']) for k in KAT})
