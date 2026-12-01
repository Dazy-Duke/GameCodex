"""Erzeugt die Inhalte für The Elder Scrolls V: Skyrim (spiel.json, trophaeen.json, sammeln.json, karte_orte.json).
Quellen der Recherche (Stand Dez. 2026): trophies.de-Leitfaden (Trophäenliste, Verpassbares – Tipps in eigenen Worten),
GIGA (Daedra-Artefakte, Drachenpriester-Masken), The Elder Scrolls Wiki/fandom (Einzigartige Gegenstände, CC BY-SA 3.0),
UESP, gamerguides, eXputer (Schwarze Bücher), TheGamer/segmentnext (Findlinge).
Karten: vom Nutzer bereitgestellte Himmelsrand- und Solstheim-Karte, vierfach hochskaliert.
Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / 'content' / 'skyrim'
OUT.mkdir(parents=True, exist_ok=True)

# Positionen: Pixel in der 1600×1234-Vorschau der Himmelsrand-Karte bzw. 1240×1131 der Solstheim-Karte
def H(x, y): return {'k': 'himmelsrand', 'x': round(x / 1600, 4), 'y': round(y / 1234, 4), 'ca': True}
def S(x, y): return {'k': 'solstheim', 'x': round(x / 1240, 4), 'y': round(y / 1131, 4), 'ca': True}

# Wichtige Orte (Pixel Vorschau)
P = {
    'einsamkeit': (548, 118), 'daemmerstern': (862, 128), 'winterfeste': (1150, 122), 'morthal': (622, 250), 'windhelm': (1232, 350),
    'markarth': (172, 462), 'weisslauf': (788, 492), 'drachenfeste': (856, 470), 'rifton': (1440, 818), 'falkenring': (628, 790),
    'flusswald': (812, 645), 'ivarstatt': (1060, 690), 'helgen': (836, 760), 'rorikstatt': (474, 452), 'karthwasten': (318, 352),
    'drachenbruegge': (420, 200), 'hoher_hrothgar': (960, 600), 'akademie': (1185, 140),
}

# ------------------------------------------------------------------ spiel.json
spiel = {
    'id': 'skyrim', 'titel': 'The Elder Scrolls V: Skyrim', 'kurztitel': 'Skyrim', 'theme': 'skyrim',
    'genre': 'Open-World-Rollenspiel', 'entwickler': 'Bethesda Game Studios · Bethesda Softworks',
    'release': 'Erschienen am 11.11.2011 · Special Edition 2016 · Anniversary Edition 2021',
    'plattformen': ['PS3', 'PS4', 'PS5', 'Xbox 360', 'Xbox One', 'Xbox Series X|S', 'PC', 'Switch'],
    'dlc': ['Dawnguard', 'Hearthfire', 'Dragonborn'],
    'beschreibung': 'Himmelsrand steht am Rand eines Bürgerkriegs – und die Drachen kehren zurück. Als Drachenblut verschlingst du ihre Seelen, lernst die Schreie der Stimme und stellst dich Alduin, dem Weltenfresser. Dazwischen warten Gefährten, Akademie, Diebesgilde, Dunkle Bruderschaft, Daedra-Fürsten und über 300 Orte. Die Erweiterungen bringen Vampire (Dawnguard), Hausbau (Hearthfire) und die Insel Solstheim (Dragonborn).',
    'kennzahlen_liste': [
        ['Trophäen', 76, 'Hauptspiel 51 inkl. Platin · DLC 25'],
        ['Xbox-Erfolge', 75, '1550 Gamerscore (SE/AE)'],
        ['Durchgänge', 1, 'alles in einem Spielstand möglich'],
        ['Verpassbar', 6, '+ 1 Dawnguard · 2 Hearthfire · 1 Dragonborn'],
        ['Spielzeit', '100+ Std.', 'für Platin inkl. DLC deutlich mehr'],
        ['Online', 0],
    ],
    'hinweis': 'Ein Durchgang reicht, aber speichere oft und in mehreren Plätzen: Dunkle Bruderschaft (Ciceros Schicksal), Bürgerkrieg (nur eine Seite), „Eins mit den Schatten“ und die Daedra-Artefakte (einige schließen sich gegenseitig aus) sind verpassbar. Werwolf- und Vampir-Talente brauchen getrennte Spielstände.',
    'cover': {'steam_appid': 489830, 'igdb_suche': 'The Elder Scrolls V: Skyrim Special Edition'},
    'igdb_suche': 'The Elder Scrolls V: Skyrim',
    'versionen': [
        {'id': 'ps3', 'name': 'PS3', 'info': 'Original · 51 Trophäen inkl. Platin + DLC', 'art': 'platin'},
        {'id': 'ps4', 'name': 'PS4 Special Edition', 'info': 'Eigene Liste · 75 Trophäen inkl. Platin', 'art': 'platin'},
        {'id': 'ps4vr', 'name': 'PS4 Skyrim VR', 'info': 'Eigene Liste · VR-Fassung', 'art': 'platin'},
        {'id': 'ps5', 'name': 'PS5 Anniversary Edition', 'info': 'Eigene Liste · native PS5-Fassung', 'art': 'platin'},
        {'id': 'x360', 'name': 'Xbox 360', 'info': 'Original · 1000 G + DLC-Erfolge', 'art': 'erfolge', 'gamerscore': 1550},
        {'id': 'xone', 'name': 'Xbox One / Series X|S', 'info': 'Special/Anniversary Edition · 75 Erfolge · 1550 G', 'art': 'erfolge', 'gamerscore': 1550},
    ],
    'bildkarten': [
        {'id': 'himmelsrand', 'name': 'Himmelsrand'},
        {'id': 'solstheim', 'name': 'Solstheim (Dragonborn)'},
    ],
    'module': [
        {'id': 'trophaeen', 'titel': 'Trophäenleitfaden', 'kicker': 'Leitfaden', 'text': 'Roadmap und alle 76 Trophäen von Hauptspiel, Dawnguard, Hearthfire und Dragonborn – Fortschritt automatisch aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Sammelobjekte', 'kicker': 'Checkliste', 'text': 'Findlinge, Daedra-Artefakte, Drachenpriester-Masken, Schwarze Bücher, einzigartige Waffen und Rüstungen sowie Zähler für die Fleiß-Trophäen.', 'url': 'sammeln.html'},
        {'id': 'bildkarte', 'titel': 'Interaktive Karte', 'kicker': 'Karte', 'text': 'Himmelsrand und Solstheim als zoombare Karten – Städte, Findlinge, Artefakte und Masken vorplatziert, eigene Marker setzen und abhaken.', 'url': 'karte.html'},
    ],
}

# ------------------------------------------------------------------ Trophäen
T = []
def t(name, stufe, besch, tipp, kat, gruppe='haupt', verp=False, sammeln=None):
    e = {'id': f'sky_{len(T):02d}', 'psn_id': None, 'name': name, 'stufe': stufe, 'gs': None,
         'beschreibung': besch, 'tipp': tipp, 'kategorie': kat, 'gruppe': gruppe, 'verpassbar': verp}
    if sammeln: e['sammeln'] = sammeln
    if stufe == 'platin': e['nur_ps'] = True
    T.append(e)

t('Platin-Trophäe', 'platin', 'Erhalte alle anderen Trophäen des Hauptspiels.', 'Die DLC-Trophäen zählen nicht für Platin.', 'Platin')
t('Drachentöter', 'gold', 'Schließe die Hauptquest „Drachentöter“ ab.', 'Letzte Hauptquest – Alduin in Sovngarde besiegen.', 'Story')
# Silber
t('Zu Ehren der Toten', 'silber', 'Schließe die Quest „Zu Ehren der Toten“ ab.', 'Letzte Quest der Gefährten (Jorrvaskr, Weißlauf).', 'Fraktion')
t('Das Auge von Magnus', 'silber', 'Schließe die Quest „Das Auge von Magnus“ ab.', 'Letzte Quest der Akademie von Winterfeste.', 'Fraktion')
t('Eins mit den Schatten', 'silber', 'Verhilf der Diebesgilde wieder zu altem Glanz.', 'Nach der Hauptreihe der Diebesgilde die Sonderaufträge von Delvin und Vex erledigen (je fünf in vier Städten), bis die Gilde vollständig wiederhergestellt ist. Wird die Gilde vor Abschluss verärgert oder Brynjolf getötet, ist die Trophäe verloren.', 'Fraktion', verp=True)
t('Heil Sithis!', 'silber', 'Schließe die Quest „Heil Sithis!“ ab.', 'Ende der Dunklen Bruderschaft. Wer die Bruderschaft vernichtet (Quest „Vernichtet die Dunkle Bruderschaft!“), verliert die Trophäe.', 'Fraktion', verp=True)
t('Held von Himmelsrand', 'silber', 'Erobere Einsamkeit oder Windhelm.', 'Ende des Bürgerkriegs auf einer der beiden Seiten.', 'Bürgerkrieg')
t('Langfinger', 'silber', 'Knacke 50 Schlösser und stiehl aus 50 Taschen.', 'Taschendiebstahl: wertlose Gegenstände bei schlafenden NPCs stehlen geht schnell. Schlösser zählen jedes geknackte Schloss.', 'Fleiß', sammeln='zaehler')
t('Findlinge', 'silber', 'Finde 13 Findlinge.', 'Alle 13 Findlinge aktivieren – die Wächtersteine bei Flusswald zählen als drei. Siehe Sammelobjekte und Karte.', 'Sammeln', sammeln='findlinge')
t('Goldhamster', 'silber', 'Besitze 100.000 Goldstücke.', 'Schmieden und Verzaubern verkaufen bringt am meisten. Gold muss gleichzeitig im Inventar sein.', 'Fleiß', sammeln='zaehler')
t('Höhlenforscher', 'silber', 'Schließe 50 Dungeons ab.', 'Ein Dungeon gilt als abgeschlossen, wenn auf der Karte „Abgeschlossen“ steht – meist nach Boss oder Schatztruhe.', 'Fleiß', sammeln='zaehler')
t('Meisterlich', 'silber', 'Erhöhe eine Fertigkeit auf 100.', 'Schmieden (Eisendolche) oder Alchemie ist am schnellsten; Trainer und Lehrbücher helfen.', 'Fleiß')
t('Weltenbummler', 'silber', 'Entdecke 100 Orte.', 'Kommt beim Erkunden von selbst. Zählt nur Orte mit Kartensymbol.', 'Fleiß', sammeln='zaehler')
t('Schnapp\' sie dir alle', 'silber', 'Sammle 15 daedrische Artefakte.', 'Es gibt mehr Artefakte als nötig, aber manche schließen sich aus (Azuras Stern/Schwarzer Stern, Maske/Bedauernsaxt, Ring/Haut des Hircine zählt beides). Artefakte nicht verkaufen – die Statistik zählt nur einmal erhaltene. Siehe Sammelobjekte.', 'Sammeln', verp=True, sammeln='artefakte')
t('Meister des Thu\'um', 'silber', 'Lerne 20 Schreie.', 'Gezählt werden Worte der Macht (freigeschaltet mit Drachenseelen), nicht komplette Schreie. Wortwände auf der Karte abklappern.', 'Fleiß', sammeln='zaehler')
t('Meister', 'silber', 'Erreiche Stufe 50.', 'Kommt mit der Zeit – Schmieden/Verzaubern/Alchemie beschleunigen.', 'Stufe')
# Bronze Story
t('Entfesselt', 'bronze', 'Schließe „Entfesselt“ ab.', 'Prolog in Helgen – automatisch.', 'Story')
t('Ödsturzhügelgrab', 'bronze', 'Schließe „Ödsturzhügelgrab“ ab.', 'Hauptquest – den Drachenstein aus dem Ödsturzhügelgrab bei Flusswald holen.', 'Story')
t('Der Weg der Stimme', 'bronze', 'Schließe „Der Weg der Stimme“ ab.', 'Hauptquest – bei den Graubärten auf Hoch-Hrothgar.', 'Story')
t('Diplomatische Immunität', 'bronze', 'Schließe „Diplomatische Immunität“ ab.', 'Hauptquest – Thalmor-Botschaft.', 'Story')
t('Alduins Mauer', 'bronze', 'Schließe „Alduins Mauer“ ab.', 'Hauptquest – Himmelstempel.', 'Story')
t('Das Wissen der Alten', 'bronze', 'Schließe „Das Wissen der Alten“ ab.', 'Hauptquest – Schriftrolle der Alten in Schwarzweite holen.', 'Story')
t('Der Gefallene', 'bronze', 'Schließe „Der Gefallene“ ab.', 'Hauptquest – Odahviing in der Drachenfeste fangen.', 'Story')
# Fraktionen
t('Zu den Waffen', 'bronze', 'Tritt den Gefährten bei.', 'Jorrvaskr in Weißlauf, mit Kodlak Weißmähne sprechen.', 'Fraktion')
t('Blutschwur', 'bronze', 'Werde Mitglied des Zirkels.', 'Gefährten-Quest „Die Silberne Hand“ – Werwolf-Blut.', 'Fraktion')
t('Torwächter', 'bronze', 'Tritt der Akademie von Winterfeste bei.', 'Vor Winterfeste mit Faralda sprechen und einen Zauber vorführen.', 'Fraktion')
t('Enthüllung des Ungesehenen', 'bronze', 'Schließe „Enthüllung des Ungesehenen“ ab.', 'Akademie-Questreihe (Mzinchaleft).', 'Fraktion')
t('Geschäft ist Geschäft', 'bronze', 'Tritt der Diebesgilde bei.', 'Rifton – Brynjolf auf dem Marktplatz ansprechen.', 'Fraktion')
t('Die Rückkehr der Finsternis', 'bronze', 'Schließe „Die Rückkehr der Finsternis“ ab.', 'Diebesgilde – Nachtigallen-Quest an Nocturnals Schrein.', 'Fraktion')
t('Wer solche Freunde hat ...', 'bronze', 'Tritt der Dunklen Bruderschaft bei.', 'Quest „Unschuld verloren“ (Waisenhaus Rifton) bzw. „Mit Freunden wie diesen“. Nicht Astrid angreifen, sonst ist die Bruderschaft weg.', 'Fraktion', verp=True)
t('Bis dass der Tod euch scheidet', 'bronze', 'Schließe „Bis dass der Tod euch scheidet“ ab.', 'Dunkle Bruderschaft – die Hochzeit in Einsamkeit (Vittoria Vici).', 'Fraktion', verp=True)
t('Parteiisch', 'bronze', 'Tritt den Sturmmänteln oder der kaiserlichen Armee bei.', 'Ulfric in Windhelm oder Legat Rikke / General Tullius in Einsamkeit.', 'Bürgerkrieg')
t('Kriegsheld', 'bronze', 'Erobere Festung Sonnwacht oder Festung Grünwall.', 'Bürgerkrieg – die erste Festungsschlacht. Wird der Bürgerkrieg über „Die Verhandlungen“ der Hauptquest pausiert und anders entschieden, kann die Schlacht entfallen.', 'Bürgerkrieg', verp=True)
# Fleiß/Sonstiges
t('Auf Seitenwegen', 'bronze', 'Schließe 10 Nebenquests ab.', 'Nebenquests (Tagebuch-Reiter „Sonstiges“ zählt nicht). Kommt nebenbei.', 'Fleiß', sammeln='zaehler')
t('Held des Volkes', 'bronze', 'Schließe 50 sonstige Ziele ab.', 'Kleine Aufträge aus dem Reiter „Sonstiges“ – Botengänge, Gegenstände bringen.', 'Fleiß', sammeln='zaehler')
t('Harte Arbeit', 'bronze', 'Hacke Holz, baue Erz ab und koche Essen.', 'Am Hackklotz in Flusswald, an einer Erzader und an einem Kochtopf – direkt nach dem Prolog.', 'Sonstiges')
t('Schlangenzunge', 'bronze', 'Überrede, besteche und schüchtere jemanden erfolgreich ein.', 'Alle drei Dialogoptionen je einmal erfolgreich nutzen – z. B. bei Stadtwachen oder Questgebern.', 'Sonstiges')
t('Gesegnet', 'bronze', 'Wähle den Segen eines Findlings aus.', 'Die Wächtersteine bei Flusswald direkt nach dem Prolog.', 'Sonstiges')
t('Bürger', 'bronze', 'Kaufe ein Haus.', 'Günstigstes Haus: Brisenheim in Weißlauf (5.000 Gold) nach Quest des Jarls.', 'Sonstiges')
t('Steckbrieflich gesucht', 'bronze', 'Brich aus dem Gefängnis aus.', 'Kleines Verbrechen, verhaften lassen, mit einem Dietrich aus der Zelle ausbrechen.', 'Sonstiges')
t('Ab in die Flitterwochen', 'bronze', 'Heirate jemanden.', 'Amulett von Mara (Maramal im Tempel von Rifton) tragen und einen heiratsfähigen NPC ansprechen.', 'Sonstiges')
t('Kunst kommt von Können', 'bronze', 'Stelle einen geschmiedeten Gegenstand, einen verzauberten Gegenstand und einen Zaubertrank her.', 'Schmiede, Verzauberungstisch und Alchemietisch in der Drachenfeste bzw. Weißlauf je einmal nutzen.', 'Sonstiges')
t('Schwerverbrecher', 'bronze', 'Kopfgeld von 1.000 Goldstücken in allen neun Fürstentümern.', 'In jedem Fürstentum ein Kopfgeld von mindestens 1.000 Gold aufbauen (z. B. Pferde stehlen) – ideal am Ende, danach Kopfgeld bezahlen.', 'Sonstiges')
t('Leseratte', 'bronze', 'Lies 50 Lehrbücher.', 'Lehrbücher erhöhen eine Fertigkeit beim ersten Lesen – Büchereien in der Akademie und Händler.', 'Fleiß', sammeln='zaehler')
t('Jäger und Sammler', 'bronze', 'Erbeute ein daedrisches Artefakt.', 'Kommt mit dem ersten Artefakt – siehe Sammelobjekte.', 'Sammeln', sammeln='artefakte')
t('Drachenseele', 'bronze', 'Nimm eine Drachenseele in dir auf.', 'Hauptquest „Drachenaufstieg“ am Westlichen Wachturm.', 'Story')
t('Drachenjäger', 'bronze', 'Nimm 20 Drachenseelen in dir auf.', 'Drachen spawnen nach der Hauptquest regelmäßig; Drachenhügel und Drachenhorte abklappern.', 'Fleiß', sammeln='zaehler')
t('Worte der Macht', 'bronze', 'Lerne alle drei Worte eines Schreis.', 'Spätestens mit „Unerbittliche Macht“ über die Hauptquest.', 'Story')
t('Lehrling', 'bronze', 'Erreiche Stufe 5.', '', 'Stufe')
t('Adept', 'bronze', 'Erreiche Stufe 10.', '', 'Stufe')
t('Experte', 'bronze', 'Erreiche Stufe 25.', '', 'Stufe')
# Dawnguard
t('Ein vertrautes Urteil', 'silber', 'Schließe „Ein vertrautes Urteil“ ab.', 'Letzte Dawnguard-Hauptquest – Harkon besiegen.', 'Dawnguard', 'dawnguard')
t('Verloren in der Vergangenheit', 'silber', 'Schließe „Verloren in der Vergangenheit“ ab.', 'Dawnguard-Hauptquest im Seelengrab.', 'Dawnguard', 'dawnguard')
t('Legende', 'silber', 'Besiege einen legendären Drachen.', 'Legendäre Drachen erscheinen erst ab Stufe 78 – an Drachenhorten oder zufällig.', 'Dawnguard', 'dawnguard')
t('Erwachen', 'bronze', 'Schließe „Erwachen“ ab.', 'Erste Quest: Serana aus der Gruft (Dimhollow) befreien.', 'Dawnguard', 'dawnguard')
t('Jenseits des Todes', 'bronze', 'Schließe „Jenseits des Todes“ ab.', 'Dawnguard-Hauptquest.', 'Dawnguard', 'dawnguard')
t('Seelenreißer', 'bronze', 'Lerne alle drei Worte von Seelenreißer.', 'Drei Wortwände im Seelengrab – während der Hauptquest.', 'Dawnguard', 'dawnguard')
t('Auriels Bogen', 'bronze', 'Setze die spezielle Kraft von Auriels Bogen ein.', 'Mit Sonnenhimmelspfeil oder Blutpfeil in die Sonne schießen.', 'Dawnguard', 'dawnguard')
t('Meisterwerwolf', 'bronze', 'Erlange 11 Werwolftalente.', 'Talente durch das Fressen von Leichen in Werwolfgestalt. Nicht vom Werwolf-Fluch heilen, bevor die 11 Talente stehen – mit Vampirlord-Weg getrennt speichern.', 'Dawnguard', 'dawnguard', verp=True)
t('Meistervampir', 'bronze', 'Erlange 11 Vampirtalente.', 'Als Vampirlord mit Lebensentzug töten. Eigener Spielstand empfohlen.', 'Dawnguard', 'dawnguard')
t('Ein neues Ich', 'bronze', 'Lasse dein Gesicht verändern.', 'Bei Ababael in Burg Volkihar oder beim Chirurgen in Rifton.', 'Dawnguard', 'dawnguard')
# Hearthfire
t('Elterlicher Stolz', 'bronze', 'Adoptiere ein Kind.', 'Benötigt ein eigenes Haus mit Kinderzimmer – Waisenhaus Rifton oder Straßenkinder.', 'Hearthfire', 'hearthfire')
t('Landbesitzer', 'bronze', 'Kaufe ein Grundstück.', 'Beim Verwalter von Falkenring, Hjaalmarsch oder Pale.', 'Hearthfire', 'hearthfire')
t('Architekt', 'bronze', 'Baue ein kleines Haus.', 'Am Zeichentisch das kleine Haus errichten.', 'Hearthfire', 'hearthfire')
t('Großgrundbesitzer', 'bronze', 'Besitze alle drei Grundstücke.', 'Alle drei Grundstücke kaufen – sie sind nur über die Jarls/Verwalter erhältlich; im Bürgerkrieg kann ein Jarl-Wechsel den Kauf verzögern.', 'Hearthfire', 'hearthfire', verp=True)
t('Meisterarchitekt', 'bronze', 'Baue alle Anbauten eines Hauses.', 'Alle drei Flügel und alle Einrichtungen eines Grundstücks bauen.', 'Hearthfire', 'hearthfire', verp=True)
# Dragonborn
t('Fremdling', 'bronze', 'Schließe „Dragonborn“ ab.', 'Erste Quest – in Einsamkeit oder Windhelm per Schiff nach Solstheim.', 'Dragonborn', 'dragonborn')
t('Der Tempel von Miraak', 'bronze', 'Schließe „Der Tempel von Miraak“ ab.', 'Dragonborn-Hauptquest.', 'Dragonborn', 'dragonborn')
t('Der Weg des Wissens', 'bronze', 'Schließe „Der Weg des Wissens“ ab.', 'Mit Neloth nach Nchardak – Schwarzes Buch „Epistolare Erkenntnis“.', 'Dragonborn', 'dragonborn')
t('Verborgenes Wissen', 'bronze', 'Lies 5 Schwarze Bücher.', 'Zwei kommen über die Hauptquest – siehe Sammelobjekte „Schwarze Bücher“.', 'Dragonborn', 'dragonborn', sammeln='schwarze_buecher')
t('Drachenreiter', 'bronze', 'Reite einen Drachen.', 'Schrei „Drachenbezwinger“ (Hauptquest) auf einen Drachen anwenden.', 'Dragonborn', 'dragonborn')
t('Rabenfels-Eigentümer', 'bronze', 'Kaufe das Haus in Rabenfels.', 'Severin-Gut nach der Quest „Ein Ort zum Wohnen“ (Ratsherr Morvayn).', 'Dragonborn', 'dragonborn')
t('Solstheim-Entdecker', 'bronze', 'Entdecke 30 Orte auf Solstheim.', 'Kommt beim Erkunden – die Insel ist klein.', 'Dragonborn', 'dragonborn', sammeln='zaehler')
t('Auf dem Gipfel von Apocrypha', 'silber', 'Schließe „Auf dem Gipfel von Apocrypha“ ab.', 'Letzte Dragonborn-Hauptquest – Miraak besiegen.', 'Dragonborn', 'dragonborn')
t('Drachenform', 'silber', 'Lerne alle drei Worte von Drachenaspekt.', 'Drei Wortwände auf Solstheim bzw. im Story-Verlauf – jedes Wort mit einer Drachenseele freischalten.', 'Dragonborn', 'dragonborn')
t('Stahlrimhandwerker', 'silber', 'Schmiede einen Stahlrim-Gegenstand.', 'Stahlrim-Schmieden erst nach Baldor Eisenschnitzers Quest im Skaal-Dorf. Wird Baldor nicht gerettet oder die Quest blockiert, ist die Trophäe gefährdet.', 'Dragonborn', 'dragonborn', verp=True)

trophaeen = {
    'spiel': 'skyrim', 'psn_suche': 'Skyrim',
    'forum_url': 'https://www.trophies.de/forum/thema/71941-troph%C3%A4en-leitfaden-the-elder-scrolls-v-skyrim/',
    'standard_version': 'ps4',
    'zusammenfassung': '51 Trophäen Hauptspiel · 1 Platin · 1 Gold · 14 Silber · 35 Bronze · DLC: 25 weitere',
    'gruppen': [
        {'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'},
        {'id': 'dawnguard', 'name': 'Dawnguard', 'psn': '001'},
        {'id': 'hearthfire', 'name': 'Hearthfire', 'psn': '002'},
        {'id': 'dragonborn', 'name': 'Dragonborn', 'psn': '003'},
    ],
    'roadmap': [
        {'titel': 'Schritt 1 – Hauptquest bis Hoch-Hrothgar', 'text': 'Prolog, Flusswald (Harte Arbeit, Gesegnet), Ödsturzhügelgrab, Drachenseele und Graubärte. Nebenbei Lehrbücher lesen, Orte entdecken, Schlösser knacken und taschendiebstehlen.'},
        {'titel': 'Schritt 2 – Gilden', 'text': 'Gefährten, Akademie, Diebesgilde (bis „Eins mit den Schatten“ mit allen Sonderaufträgen) und Dunkle Bruderschaft – vor den verpassbaren Entscheidungen einen eigenen Spielstand anlegen.'},
        {'titel': 'Schritt 3 – Daedra und Sammelobjekte', 'text': 'Daedra-Quests für 15 Artefakte, alle 13 Findlinge, 20 Worte der Macht, Haus kaufen und heiraten.'},
        {'titel': 'Schritt 4 – Bürgerkrieg und Hauptquest', 'text': 'Eine Seite wählen, Festung erobern, Hauptstadt einnehmen; dann Alduin besiegen. Am Ende Kopfgelder in allen neun Fürstentümern und 100.000 Gold.'},
        {'titel': 'Schritt 5 – DLCs', 'text': 'Dawnguard (Werwolf- und Vampir-Talente in getrennten Spielständen, legendärer Drache ab Stufe 78), Hearthfire (drei Grundstücke) und Dragonborn (Solstheim, Schwarze Bücher, Stahlrim).'},
    ],
    'hinweise': [
        'Speicherstände: vor jeder Fraktionsentscheidung einen eigenen Platz anlegen – das Spiel überschreibt sonst schnell.',
        'Verpassbar: Wer solche Freunde hat …, Bis dass der Tod euch scheidet, Heil Sithis!, Kriegsheld, Eins mit den Schatten, Schnapp\' sie dir alle; DLC: Meisterwerwolf, Großgrundbesitzer, Meisterarchitekt, Stahlrimhandwerker.',
        'Namen und Texte kommen nach der PSN-Verknüpfung direkt aus deiner PSN API. Tipps in eigenen Worten nach dem trophies.de-Leitfaden und weiteren Quellen – ohne Gewähr.',
    ],
    'trophaeen': T,
}

# ------------------------------------------------------------------ Sammelobjekte
def E(id, name, ort='', hinweis='', region=None, pos=None, marker=True, **kw):
    d = {'id': id, 'name': name, 'ort': ort, 'hinweis': hinweis, 'marker': marker}
    if region: d['region'] = region
    if pos: d['pos'] = pos; d['karte'] = pos['k']
    elif marker: d['karte'] = 'solstheim' if region == 'Solstheim' else 'himmelsrand'
    d.update(kw)
    return d

findlinge = [
    E('fl_krieger', 'Der Kriegerstein', 'Wächtersteine südlich von Flusswald – am Weg nach Helgen.', 'Kampffertigkeiten steigen 20 % schneller.', 'Falkenring', H(735, 683)),
    E('fl_magier', 'Der Magierstein', 'Wächtersteine südlich von Flusswald.', 'Magiefertigkeiten steigen 20 % schneller.', 'Falkenring', H(729, 690)),
    E('fl_dieb', 'Der Diebesstein', 'Wächtersteine südlich von Flusswald.', 'Diebesfertigkeiten steigen 20 % schneller.', 'Falkenring', H(741, 690)),
    E('fl_lehrling', 'Der Lehrlingsstein', 'Sumpf westlich von Morthal, nördlich der Festung Schneefalke.', 'Magicka regeneriert schneller, dafür anfälliger für Magie.', 'Hjaalmarsch', H(569, 206)),
    E('fl_atronach', 'Der Atronachstein', 'Ostmarsch, südlich von Windhelm zwischen den heißen Quellen.', 'Mehr Magicka und Zauberabsorption, langsamere Regeneration.', 'Ostmarsch', H(1215, 564)),
    E('fl_fuerst', 'Der Fürstenstein', 'Auf einem Berg östlich von Morthal, nordöstlich des Schreins von Mehrunes Dagon.', 'Mehr Rüstung und Magieresistenz.', 'Hjaalmarsch', H(760, 268)),
    E('fl_fuerstin', 'Der Fürstinnenstein', 'Kleine Insel im Ilinalta-See, nördlich von Falkenring.', 'Gesundheit und Ausdauer regenerieren schneller.', 'Falkenring', H(642, 665)),
    E('fl_liebende', 'Der Liebendenstein', 'Nordöstlich von Markarth, nahe der Liebendenquelle.', 'Alle Fertigkeiten steigen 15 % schneller.', 'Reach', H(256, 407)),
    E('fl_ritual', 'Der Ritualstein', 'Östlich von Weißlauf auf einem Hügel – auch per Weg vom Stall aus.', 'Einmal am Tag Tote in der Nähe erheben.', 'Weißlauf', H(952, 495)),
    E('fl_schlange', 'Der Schlangenstein', 'Auf einer Eisscholle östlich der Akademie von Winterfeste.', 'Einmal am Tag Gift-Lähmungszauber.', 'Winterfeste', H(1282, 87)),
    E('fl_schatten', 'Der Schattenstein', 'Südlich von Rifton, über einen Pfad südwestlich der Stadt.', 'Einmal am Tag lange unsichtbar werden.', 'Rift', H(1405, 888)),
    E('fl_ross', 'Der Rossstein', 'In den Bergen nördlich von Drachenbrügge, nordwestlich der Meridiastatue.', 'Mehr Tragkraft, Rüstung bremst nicht.', 'Haafingar', H(395, 108)),
    E('fl_turm', 'Der Turmstein', 'Auf einer Klippe zwischen Dämmerstern und Winterfeste, westlich der Akademie.', 'Einmal am Tag ein Schloss bis „Experte“ öffnen.', 'Winterfeste', H(1005, 128)),
]

artefakte = [
    E('da_azura', 'Azuras Stern', 'Quest „Der Schwarze Stern“ – Aranea Ienith am Schrein von Azura (südlich von Winterfeste).', 'Belohnung, wenn du den Stern Azura zurückgibst. Schließt den Schwarzen Stern aus.', 'Winterfeste', H(1163, 193)),
    E('da_schwarzer_stern', 'Der Schwarze Stern', 'Gleiche Quest – den Stern Nelacar in der Akademie übergeben.', 'Alternative zu Azuras Stern; zählt für die Trophäe genauso einmal.', 'Winterfeste', H(1185, 140)),
    E('da_clavicus', 'Maske von Clavicus Vile', 'Quest „Der beste Freund eines Daedra“ – beginnt in Falkenring (Wache/Schmied Lod, ab Stufe 10).', 'Am Ende Barbas zurückgeben → Maske. Schließt die Bedauernsaxt aus.', 'Falkenring', H(628, 790)),
    E('da_axt', 'Die Bedauernsaxt (Rueful Axe)', 'Gleiche Quest – Barbas’ Bitte erfüllen.', 'Alternative zur Maske.', 'Falkenring', H(640, 798)),
    E('da_ebenerzklinge', 'Ebenerzklinge', 'Quest „Die Flüstertür“ – nach Gesprächen in der Drachenfeste von Weißlauf (ab Stufe 20, Jarl Balgruuf).', 'Mephala.', 'Weißlauf', H(856, 470)),
    E('da_molag', 'Streitkolben von Molag Bal', 'Quest „Das Haus des Schreckens“ – verlassenes Haus in Markarth (Wächter Tyranus, ab Stufe 20).', '', 'Reach', H(172, 462)),
    E('da_boethiah', 'Ebenerzharnisch', 'Quest „Boethiahs Ruf“ – Buch „Boethiahs Beweis“ lesen oder Anhänger ansprechen; Schrein im Osten (ab Stufe 30).', 'Ein Gefährte muss geopfert werden.', 'Pale'),
    E('da_namira', 'Ring der Namira', 'Quest „Der Geschmack des Todes“ – Bruder Verulus in der Halle der Toten in Markarth.', 'Kannibalismus-Quest; kein Mindestlevel.', 'Reach', H(180, 470)),
    E('da_daemmerbrecher', 'Dämmerbrecher', 'Quest „Im Morgengrauen“ – Meridiastatue westlich von Einsamkeit (ab Stufe 12).', 'Leuchtfeuer von Meridia vorher in einer Truhe finden.', 'Haafingar', H(442, 137)),
    E('da_mehrunes', 'Mehrunes’ Klinge', 'Quest „Bruchstücke der Vergangenheit“ – Silus Vesuius in Dämmerstern (ab Stufe 20), Schrein östlich von Morthal.', 'Silus töten, wenn Mehrunes Dagon es verlangt.', 'Pale', H(700, 295)),
    E('da_vaermina', 'Schädel der Verderbnis', 'Quest „Ein lebendiger Albtraum“ – Erandur in Dämmerstern (Taverne „Zum Windigen Gipfel“).', 'Erandur am Ende töten. Lässt du ihn leben, bekommst du stattdessen einen Gefährten.', 'Pale', H(862, 128)),
    E('da_peryite', 'Zauberbrecher', 'Quest „Die Rückkehr der Finsternis“ (Peryite) – Kesh der Reine am Peryiteschrein westlich von Karthwasten (ab Stufe 12).', '', 'Reach', H(317, 348)),
    E('da_hircine_ring', 'Ring des Hircine', 'Quest „Schicksalstreffen im Mondschein“ – Sinding im Gefängnis von Falkenring.', 'Sinding verschonen.', 'Falkenring', H(628, 780)),
    E('da_hircine_haut', 'Haut des Erretters', 'Gleiche Quest – Sinding töten.', 'Mit einem Trick bekommst du beides: zuerst Ring, später Sinding töten. Beide zählen.', 'Falkenring', H(618, 784)),
    E('da_malacath', 'Volendrung', 'Quest „Der verfluchte Stamm“ – Atub vor der Orkfestung Largashbur südwestlich von Rifton (ab Stufe 9).', '', 'Rift', H(1262, 862)),
    E('da_sanguine', 'Sanguines Rose', 'Quest „Eine denkwürdige Nacht“ – Sam Guevenne in einer Taverne (z. B. „Die Beflaggte Mähre“ in Weißlauf, ab Stufe 14).', '', 'Weißlauf', H(796, 500)),
    E('da_wabbajack', 'Wabbajack', 'Quest „Der Geist des Wahnsinns“ – Dervenin im Blauen Palast von Einsamkeit (Nachmittag).', '', 'Haafingar', H(548, 118)),
    E('da_oghma', 'Oghma Infinium', 'Quest „Die Entschlüsselung des Übernatürlichen“ – Septimus Signus’ Außenposten auf dem Eis nördlich von Winterfeste (ab Stufe 15).', 'Buch nicht sofort lesen, sonst verschwindet es aus dem Inventar – zählt aber trotzdem.', 'Winterfeste', H(1163, 22)),
]

masken = [
    E('dm_holz', 'Holzmaske', 'Labyrinthion, Hjaalmarsch – im Heiligtum von Bromjunaar neben einem Skelett.', 'Öffnet den Drachenpriesterschrein in der Vergangenheit.', 'Hjaalmarsch', H(690, 300)),
    E('dm_morokei', 'Morokei', 'Labyrinthion – Endboss im Inneren.', '', 'Hjaalmarsch', H(698, 306)),
    E('dm_krosis', 'Krosis', 'Schurspitze, Pale – Drachenpriester zusammen mit einem Drachen.', '', 'Pale', H(800, 245)),
    E('dm_hevnoraak', 'Hevnoraak', 'Valthume, Reach – Quest „Böses im Wartestand“.', '', 'Reach', H(383, 583)),
    E('dm_otar', 'Otar', 'Ragnvald, Reach – im Inneren des Grabes.', '', 'Reach', H(187, 382)),
    E('dm_rahgot', 'Rahgot', 'Forelhost, Rift – nordöstlich von Rifton in den Bergen.', 'Quest „Zerstörung des Drachenkults“.', 'Rift'),
    E('dm_vokun', 'Vokun', 'Hochtorruinen westlich von Dämmerstern.', '', 'Pale', H(760, 110)),
    E('dm_volsung', 'Volsung', 'Volskygge, Haafingar – auf dem Gipfel außen.', '', 'Haafingar'),
    E('dm_nahkriin', 'Nahkriin', 'Skuldafn – Hauptquest „Die Wachen des Weltenfressers“.', 'Skuldafn ist nur während der Hauptquest erreichbar – Maske unbedingt mitnehmen.', 'Hauptquest', marker=False),
    E('dm_konahrik', 'Konahrik', 'Labyrinthion – alle acht Masken in der Vergangenheit auf die Büsten legen.', 'Benötigt die Holzmaske und alle acht benannten Masken.', 'Hjaalmarsch', H(686, 294)),
    E('dm_ahzidal', 'Ahzidal', 'Kolbjorn-Hügelgrab, Solstheim – Quest „Ausgegraben“.', 'Dragonborn.', 'Solstheim'),
    E('dm_dukaan', 'Dukaan', 'Weißkamm-Hügelgrab (White Ridge Barrow), Solstheim.', 'Dragonborn.', 'Solstheim'),
    E('dm_zahkriisos', 'Zahkriisos', 'Blutskal-Hügelgrab, Solstheim – Rabenfels-Mine.', 'Dragonborn.', 'Solstheim', S(930, 820)),
    E('dm_miraak', 'Miraaks Maske', 'Apocrypha – nach dem Kampf gegen Miraak.', 'Dragonborn, Hauptquest.', 'Apocrypha', marker=False),
]

buecher = [
    E('sb_wachtraeume', 'Wachträume (Waking Dreams)', 'Tempel des Miraak – Hauptquest.', 'Belohnung: einen Talentbaum gegen eine Drachenseele zurücksetzen.', 'Solstheim', S(615, 470)),
    E('sb_epistolar', 'Epistolare Erkenntnis (Epistolary Acumen)', 'Nchardak – Hauptquest „Der Weg des Wissens“ mit Neloth.', 'Belohnung: Drachenblut-Kraft, -Flamme oder -Frost.', 'Solstheim'),
    E('sb_filament', 'Faden und Filigran (Filament and Filigree)', 'Kolbjorn-Hügelgrab – Quest „Ausgegraben“ (Ralis Sedarys).', 'Belohnung: Geheimnis der Arkana, des Schutzes oder der Stärke.', 'Solstheim'),
    E('sb_zwielicht', 'Das verborgene Zwielicht (The Hidden Twilight)', 'Tel Mithryn – neben dem Stabverzauberer (Quest „Widerwilliger Verwalter“).', 'Belohnung: Moras Qual, Moras Segen oder Moras Griff.', 'Solstheim', S(1085, 660)),
    E('sb_regent', 'Der fahle Regent (The Sallow Regent)', 'Weißkamm-Hügelgrab (White Ridge Barrow).', 'Belohnung: Sucher der Macht, der Schatten oder der Zauberei.', 'Solstheim'),
    E('sb_wandel', 'Die Winde des Wandels (The Winds of Change)', 'Blutskal-Hügelgrab bei Rabenfels.', 'Belohnung: Einsicht des Gefährten, des Liebenden oder des Gelehrten.', 'Solstheim', S(940, 830)),
    E('sb_legenden', 'Unerzählte Legenden (Untold Legends)', 'Benkongerike.', 'Belohnung: Bardenwissen, Schwarzmarkt oder Geheimer Diener.', 'Solstheim'),
]

waffen = [
    E('uw_klinge_wehklagen', 'Klinge des Wehklagens (Blade of Woe)', 'Astrid, Dunkle Bruderschaft – Zuflucht bei Falkenring.', '', 'Falkenring', marker=False),
    E('uw_drachenfluch', 'Drachenfluch (Dragonbane)', 'Himmelstempel, Reach – Hauptquest „Alduins Mauer“, Altar im Tempel.', '', 'Reach', marker=False),
    E('uw_geisterklinge', 'Geisterklinge (Ghostblade)', 'Ilinaltas Tiefe am Ilinalta-See.', '', 'Falkenring', H(619, 645)),
    E('uw_wuuthrad', 'Wuuthrad', 'Gefährten – Ysgramors Grab („Zu Ehren der Toten“).', '', 'Winterfeste', marker=False),
    E('uw_valdr', 'Valdrs Glücksdolch', 'Moosmutterhöhle bei Flusswald – Valdr retten.', '', 'Falkenring'),
    E('uw_gauldur', 'Amulett des Gauldur', 'Quest „Gefallene Größe“ – Fragmente in Folgunthur, Saarthal und Geirmunds Halle, Abschluss in Reichwasserfels.', 'Dazu Gauldur-Schwarzklinge, -Schwarzbogen und -Zorn.', 'Reach', marker=False),
    E('uw_nachtigall', 'Nachtigallklinge und -bogen', 'Diebesgilde – „Trinität wiederhergestellt“/„Blindflug“ (Wahl am Ende).', '', 'Rift', marker=False),
    E('uw_chillrend', 'Kühlbrand (Chillrend)', 'Diebesgilde – Mercer Freys Haus „Riftweald“ in Rifton, Quest „Der Trick“.', '', 'Rift', H(1446, 812)),
    E('uw_magnus', 'Stab von Magnus', 'Akademie von Winterfeste – Mzulft, Quest „Der Stab von Magnus“.', '', 'Ostmarsch', marker=False),
    E('uw_melka', 'Auge von Melka', 'Hexenturm/„Die Rote Welle“ – Quest von Melka? siehe Wiki.', 'Fundort laut Quelle prüfen.', marker=False),
    E('uw_harkon', 'Harkons Schwert', 'Dawnguard – Harkon in der Kathedrale von Burg Volkihar.', '', 'Dawnguard', marker=False),
    E('uw_auriel', 'Auriels Bogen', 'Dawnguard – Hauptquest im Kapelle des Auri-El.', '', 'Dawnguard', marker=False),
    E('uw_zephyr', 'Zephyr', 'Dawnguard – Arkngthamz (Dwemer-Ruine im Reach).', '', 'Dawnguard', marker=False),
    E('uw_bloodskal', 'Blutskal-Klinge', 'Dragonborn – Blutskal-Hügelgrab.', '', 'Solstheim', S(935, 826)),
    E('uw_miraak', 'Miraaks Schwert und Stab', 'Dragonborn – Apocrypha nach Miraaks Tod.', '', 'Solstheim', marker=False),
]
# Auge von Melka: ohne gesicherten Fundort lieber weglassen
waffen = [w for w in waffen if w['id'] != 'uw_melka']
waffen = [dict(w, ort=w['ort'].replace('im Kapelle', 'in der Kapelle')) for w in waffen]

ruestungen = [
    E('ur_alte_goetter', 'Rüstung der Alten Götter', 'Cidhna-Mine in Markarth – Quest „Niemand entkommt der Cidhna-Mine“, wenn Madanach entkommt.', '', 'Reach', H(160, 470)),
    E('ur_antik_bruderschaft', 'Antike Rüstung der Dunklen Bruderschaft', 'Tiefenwald-Schanze – nach Olavas Lesung (Bonus von „Sicherheit durchbrechen“).', '', 'Reach'),
    E('ur_cicero', 'Ciceros Gewand', 'Cicero – am Ende der Dunklen Bruderschaft, oder per Taschendiebstahl mit „Perfekte Berührung“.', '', marker=False),
    E('ur_narr', 'Narrengewand', 'Zuflucht von Dämmerstern (Tisch) oder Ciceros Zimmer in der Zuflucht bei Falkenring.', '', 'Pale', marker=False),
    E('ur_falmer', 'Falmer-Rüstung', 'Mzinchaleft-Ruinen.', '', 'Hjaalmarsch', marker=False),
    E('ur_gildenmeister', 'Gildenmeister-Rüstung', 'Diebesgilde – Abschluss von „Unter neuer Führung“.', '', 'Rift', marker=False),
    E('ur_linwe', 'Linwes Rüstung', 'Linwes Leiche – Sonderauftrag der Diebesgilde.', '', marker=False),
    E('ur_nachtigall', 'Nachtigallrüstung', 'Beginn von „Trinität wiederhergestellt“.', '', 'Rift', marker=False),
    E('ur_bruderschaft', 'Rüstung der Dunklen Bruderschaft', 'Nach „Zuflucht“ oder von benannten Mitgliedern.', '', marker=False),
    E('ur_diebesgilde', 'Diebesgildenrüstung', 'Beginn von „Laut und deutlich“ oder von benannten Gildenmitgliedern.', 'Tonilia kann sie nach „Narrenstreich“ verbessern.', 'Rift', marker=False),
    E('ur_alt_falmer', 'Uralte Falmer-Rüstung', 'Dawnguard – Erzkurat Vyrthur nach „Den Himmel berühren“.', '', 'Dawnguard', marker=False),
    E('ur_blackguard', 'Blackguard-Rüstung', 'Dragonborn – Vitrine im Keller von Glover Mallorys Haus nach „Bezahlt“.', '', 'Solstheim', marker=False),
]

kategorien = [
    {'id': 'findlinge', 'name': 'Findlinge', 'kurz': 'F', 'farbe': '#7fc8ff', 'trophaee': 'Findlinge', 'quelle': 'TheGamer, segmentnext, Kartenbeschriftung',
     'beschreibung': '13 Findlinge – alle aktivieren. Die drei Wächtersteine bei Flusswald zählen einzeln.', 'eintraege': findlinge},
    {'id': 'artefakte', 'name': 'Daedra-Artefakte', 'kurz': 'D', 'farbe': '#e05c5c', 'trophaee': 'Schnapp\' sie dir alle', 'quelle': 'GIGA, The Elder Scrolls Wiki (CC BY-SA)',
     'beschreibung': '15 Artefakte für die Trophäe. Die Marker zeigen den Questbeginn bzw. Schrein. Paare mit Wahl: Azuras Stern/Schwarzer Stern und Maske/Bedauernsaxt (je nur eins), Hircine: beide möglich.', 'eintraege': artefakte},
    {'id': 'masken', 'name': 'Drachenpriester-Masken', 'kurz': 'M', 'farbe': '#d6b25e', 'trophaee': None, 'quelle': 'GIGA, UESP',
     'beschreibung': 'Acht benannte Masken plus Holzmaske ergeben Konahrik; Dragonborn bringt vier weitere.', 'eintraege': masken},
    {'id': 'schwarze_buecher', 'name': 'Schwarze Bücher', 'kurz': 'B', 'farbe': '#9b7bd6', 'trophaee': 'Verborgenes Wissen', 'quelle': 'gamerguides, eXputer, UESP',
     'beschreibung': 'Dragonborn: Fünf von sieben Büchern lesen. Deutsche Titel teils sinngemäß, Originalname in Klammern.', 'eintraege': buecher},
    {'id': 'waffen', 'name': 'Einzigartige Waffen', 'kurz': 'W', 'farbe': '#c9d1d9', 'trophaee': None, 'quelle': 'The Elder Scrolls Wiki (CC BY-SA 3.0)',
     'beschreibung': 'Auswahl bekannter Unikate. Deutsche Namen teils sinngemäß, Originalname in Klammern.', 'eintraege': waffen},
    {'id': 'ruestungen', 'name': 'Einzigartige Rüstungen', 'kurz': 'R', 'farbe': '#8fb39a', 'trophaee': None, 'quelle': 'The Elder Scrolls Wiki – „Unique Items (Skyrim)“ (CC BY-SA 3.0)',
     'beschreibung': 'Rüstungssets in der Reihenfolge, in der man sie bekommen kann.', 'eintraege': ruestungen},
    {'id': 'zaehler', 'name': 'Zähler', 'typ': 'zaehler', 'untertitel': 'Fleiß-Trophäen hochzählen',
     'beschreibung': 'Für Trophäen mit Zielwert – mit + und − mitzählen. Den genauen Stand zeigt das Spiel unter Menü → Allgemeine Statistik.',
     'eintraege': [
        {'id': 'z_orte', 'name': 'Weltenbummler – Orte entdeckt', 'ziel': 100},
        {'id': 'z_dungeons', 'name': 'Höhlenforscher – Dungeons abgeschlossen', 'ziel': 50},
        {'id': 'z_schloss', 'name': 'Langfinger – Schlösser geknackt', 'ziel': 50},
        {'id': 'z_tasche', 'name': 'Langfinger – Taschendiebstähle', 'ziel': 50},
        {'id': 'z_buecher', 'name': 'Leseratte – Lehrbücher gelesen', 'ziel': 50},
        {'id': 'z_neben', 'name': 'Auf Seitenwegen – Nebenquests', 'ziel': 10},
        {'id': 'z_sonstiges', 'name': 'Held des Volkes – sonstige Ziele', 'ziel': 50},
        {'id': 'z_seelen', 'name': 'Drachenjäger – Drachenseelen', 'ziel': 20},
        {'id': 'z_worte', 'name': 'Meister des Thu\'um – Worte der Macht', 'ziel': 20},
        {'id': 'z_kopfgeld', 'name': 'Schwerverbrecher – Fürstentümer mit 1.000 Kopfgeld', 'ziel': 9},
        {'id': 'z_gold', 'name': 'Goldhamster – Gold (in Tausend)', 'ziel': 100},
        {'id': 'z_solstheim', 'name': 'Solstheim-Entdecker – Orte', 'ziel': 30},
    ]},
]
sammeln = {'spiel': 'skyrim', 'kategorien': kategorien}

# ------------------------------------------------------------------ Orte für die Karte
def O(id, name, text='', region='', pos=None):
    d = {'id': id, 'name': name, 'text': text, 'region': region}
    if pos: d['pos'] = pos; d['karte'] = pos['k']
    return d
orte = {'kategorien': [
    {'id': 'staedte', 'name': 'Hauptstädte', 'kurz': '♜', 'farbe': '#f2efe6', 'orte': [
        O('o_einsamkeit', 'Einsamkeit', 'Hauptstadt von Haafingar – Blauer Palast, Bardenakademie, kaiserliche Legion.', 'Haafingar', H(*P['einsamkeit'])),
        O('o_windhelm', 'Windhelm', 'Hauptstadt von Ostmarsch – Palast der Könige, Ulfric Sturmmantel.', 'Ostmarsch', H(*P['windhelm'])),
        O('o_weisslauf', 'Weißlauf', 'Hauptstadt von Weißlauf – Drachenfeste, Jorrvaskr (Gefährten).', 'Weißlauf', H(*P['weisslauf'])),
        O('o_markarth', 'Markarth', 'Hauptstadt des Reach – Festung Unterstein, Cidhna-Mine.', 'Reach', H(*P['markarth'])),
        O('o_rifton', 'Rifton', 'Hauptstadt des Rift – Diebesgilde in der Zisterne, Tempel der Mara.', 'Rift', H(*P['rifton'])),
        O('o_winterfeste', 'Winterfeste', 'Hauptstadt von Winterfeste – Akademie von Winterfeste.', 'Winterfeste', H(*P['winterfeste'])),
        O('o_daemmerstern', 'Dämmerstern', 'Hauptstadt des Pale – Hafenstadt, Zuflucht der Dunklen Bruderschaft.', 'Pale', H(*P['daemmerstern'])),
        O('o_morthal', 'Morthal', 'Hauptstadt von Hjaalmarsch – Sumpfstadt.', 'Hjaalmarsch', H(*P['morthal'])),
        O('o_falkenring', 'Falkenring', 'Hauptstadt von Falkenring – Friedhof, Zuflucht der Dunklen Bruderschaft in der Nähe.', 'Falkenring', H(*P['falkenring'])),
    ]},
    {'id': 'doerfer', 'name': 'Dörfer & Orte', 'kurz': '⌂', 'farbe': '#c9b98f', 'orte': [
        O('o_flusswald', 'Flusswald', 'Erstes Dorf nach dem Prolog – Harte Arbeit, Alvor und Gerdur.', 'Weißlauf', H(*P['flusswald'])),
        O('o_helgen', 'Helgen', 'Startpunkt (Entfesselt).', 'Falkenring', H(*P['helgen'])),
        O('o_ivarstatt', 'Ivarstatt', 'Start der 7.000 Stufen nach Hoch-Hrothgar.', 'Rift', H(*P['ivarstatt'])),
        O('o_hrothgar', 'Hoch-Hrothgar', 'Sitz der Graubärte am Hals der Welt.', 'Weißlauf', H(*P['hoher_hrothgar'])),
        O('o_rorikstatt', 'Rorikstatt', 'Handelsdorf zwischen Weißlauf und Markarth.', 'Weißlauf', H(*P['rorikstatt'])),
        O('o_karthwasten', 'Karthwasten', 'Minendorf im Reach.', 'Reach', H(*P['karthwasten'])),
        O('o_drachenbruegge', 'Drachenbrügge', 'Dorf an der Brücke südlich von Einsamkeit.', 'Haafingar', H(*P['drachenbruegge'])),
        O('o_akademie', 'Akademie von Winterfeste', 'Magiergilde – Torwächter, Das Auge von Magnus.', 'Winterfeste', H(*P['akademie'])),
    ]},
    {'id': 'solstheim', 'name': 'Solstheim', 'kurz': 'S', 'farbe': '#a9d4c4', 'orte': [
        O('o_rabenfels', 'Rabenfels', 'Hafenstadt – Ankunft auf Solstheim, Severin-Gut (Rabenfels-Eigentümer).', 'Solstheim', S(1000, 875)),
        O('o_tempel_miraak', 'Tempel des Miraak', 'Dragonborn-Hauptquest, Schwarzes Buch „Wachträume“.', 'Solstheim', S(615, 470)),
        O('o_tel_mithryn', 'Tel Mithryn', 'Neloths Pilzturm.', 'Solstheim', S(1085, 660)),
        O('o_skaal', 'Skaal-Dorf', 'Baldor Eisenschnitzer – Stahlrim-Schmieden.', 'Solstheim', S(830, 330)),
    ]},
]}

def write(name, data):
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=1), 'utf-8')

write('spiel.json', spiel); write('trophaeen.json', trophaeen); write('sammeln.json', sammeln); write('karte_orte.json', orte)
print('Skyrim:', len(T), 'Trophäen,', sum(len(k['eintraege']) for k in kategorien), 'Sammeleinträge')
