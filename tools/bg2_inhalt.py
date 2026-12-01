"""Erzeugt die Inhalte für Baldur's Gate II: Enhanced Edition (spiel.json, trophaeen.json, sammeln.json, loesung.json).
Quellen (Stand Dez. 2026): Steam-Erfolgsleitfaden von DrakeGamer85 (ID 746093376), mit der Trophäenliste des
trophies.de-Leitfadens (PS4, 58 Trophäen) abgeglichen; Komplettlösung rpguides.de (Kapitelstruktur).
Alle Texte in eigenen Worten – ohne Gewähr. Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / 'content' / 'baldurs_gate_2'
OUT.mkdir(parents=True, exist_ok=True)
RPG = 'https://www.rpguides.de/baldurs-gate-2/komplettloesung/kapitel-{}.html'

spiel = {
    'id': 'baldurs_gate_2', 'titel': "Baldur's Gate II: Enhanced Edition", 'kurztitel': "Baldur's Gate II", 'theme': 'baldur',
    'genre': 'Rollenspiel (D&D, Echtzeit mit Pause)', 'entwickler': 'Beamdog · BioWare (Original) · Skybound Games',
    'release': 'Original 2000 · Thron des Bhaal 2001 · Enhanced Edition 2013 · Konsolen 15.10.2019',
    'plattformen': ['PS4', 'Xbox One', 'Switch', 'PC'],
    'dlc': ['Schatten von Amn', 'Thron des Bhaal (enthalten)'],
    'beschreibung': 'Kurz nach den Ereignissen von Baldurs Tor erwachst du in einem Käfig: Der Magier Jon Irenicus experimentiert mit deinem göttlichen Erbe. Nach der Flucht in die Handelsmetropole Athkatla jagst du ihm hinterher – über die Insel Brynnlaw und die Zauberfeste bis ins Unterreich und nach Suldanessellar. In „Thron des Bhaal“ entscheidet sich schließlich das Schicksal aller Kinder des Bhaal.',
    'kennzahlen_liste': [
        ['Trophäen', 58, '1 Platin · 2 Gold · 3 Silber · 52 Bronze'],
        ['Geheim', 29, 'Story-Trophäen'],
        ['Durchgänge', 'mind. 2', 'zweiter Durchgang für „True Lord of Murder“'],
        ['Kapitel', 10, '7 Schatten von Amn · 3 Thron des Bhaal'],
        ['Online', 0],
    ],
    'hinweis': 'Nebenquests und Begleiter-Quests lassen sich nur in den Kapiteln 2, 3, 6 und 7 abschließen – spätestens vor dem Ende von Kapitel 7. Viele Trophäen kommen paarweise (Schattendiebe/Bodhi, Portal/Saemon, Double/Triple Cross, Thron annehmen/ablehnen): vorher manuell speichern. Den Helm des Balduran unbedingt in Kapitel 1 mitnehmen.',
    'cover': {'steam_appid': 257350, 'igdb_suche': "Baldur's Gate II: Enhanced Edition"},
    'igdb_suche': "Baldur's Gate II: Enhanced Edition",
    'versionen': [
        {'id': 'ps4', 'name': 'PS4', 'info': 'Eigene Trophäenliste · 58 Trophäen inkl. Platin (auch auf PS5 spielbar)', 'art': 'platin'},
        {'id': 'xone', 'name': 'Xbox One / Series X|S', 'info': 'Eigene Erfolgsliste · 1000 G', 'art': 'erfolge', 'gamerscore': 1000},
    ],
    'module': [
        {'id': 'trophaeen', 'titel': 'Trophäenleitfaden', 'kicker': 'Leitfaden', 'text': 'Alle 58 Trophäen mit Roadmap, Entscheidungs-Paaren, Zeitfenstern und Tipps – Fortschritt automatisch aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'loesung', 'titel': 'Lösungsweg', 'kicker': 'Komplettlösung', 'text': 'Alle zehn Kapitel Schritt für Schritt zum Abhaken – mit Link zur ausführlichen Komplettlösung auf rpguides.de.', 'url': 'loesung.html'},
        {'id': 'sammeln', 'titel': 'Begleiter & Sammelobjekte', 'kicker': 'Checkliste', 'text': 'Begleiter mit Fundort, Begleiter-Quests, Festungen je Klasse, Drachen, legendäre Gegenstände und Nebenquests mit Trophäe.', 'url': 'sammeln.html'},
        {'id': 'werkzeuge', 'titel': 'Charakterplaner & Tabellen', 'kicker': 'Werkzeuge', 'text': 'Charakterplaner, Attribut- und Rufauswirkungen, Klassentabellen und Schwächen-Tabelle (gemeinsam mit Baldur\'s Gate).', 'url': '/spiel/baldurs_gate/werkzeuge.html'},
    ],
}

T = []
def t(name, stufe, besch, tipp, kat, verp=False, geheim=False, kap=None):
    e = {'id': f'bg2_{len(T):02d}', 'psn_id': None, 'name': name, 'stufe': stufe, 'gs': None, 'beschreibung': besch, 'tipp': tipp,
         'kategorie': kat, 'gruppe': 'tob' if kap and kap >= 8 else 'haupt', 'verpassbar': verp}
    if geheim: e['geheim'] = True
    if stufe == 'platin': e['nur_ps'] = True
    T.append(e)

t('The Ultimate Adventurer', 'platin', 'Erhalte alle anderen Trophäen.', 'Kommt automatisch nach allen anderen Trophäen.', 'Platin')
t('To Hell and Back', 'gold', 'Besiege Jon Irenicus und hole dir deine Seele zurück.', 'Ende von Kapitel 7 (Schatten von Amn).', 'Story', kap=7)
t('True Lord of Murder', 'gold', 'Schließe das Spiel auf „Vermächtnis des Bhaal“ ab.', 'Eigener Durchgang auf der höchsten Stufe ab Spielbeginn. Einen starken Charakter aus Baldur\'s Gate importieren hilft.', 'Schwierigkeit')
t("In Balduran's Image", 'silber', 'Rüste Schwert, Schild, Helm und Plattenpanzer des Balduran aus.', 'Alle vier Teile am Gruppenanführer. Der Helm liegt in Irenicus\' Verlies (Kapitel 1) – vor der Flucht mitnehmen!', 'Sammeln', verp=True)
t('The Fifth Challenge', 'silber', 'Besiege den Verwüster.', 'Fünfte Prüfung in der Taschenebene – erst nach Balthazars Tod (Kapitel 9).', 'Story', kap=9)
t('Welcome, Brother', 'silber', 'Nimm Sarevok in die Gruppe auf.', 'Beim ersten Besuch der Taschenebene (Kapitel 8) zustimmen, Sarevok wiederzuerwecken, und ihn aufnehmen.', 'Gruppe', kap=8)
# Bronze – Nebenquests
t('Picking Sides', 'bronze', 'Sammle genug Gold, um dir Hilfe zu kaufen.', 'Ende von Kapitel 2: 15.000 Gold für Gaelan Bayle (Schattendiebe) oder Bodhi zusammenbringen.', 'Story', kap=2)
t('Wand Collector', 'bronze', 'Entschärfe die Fallen auf der unteren Ebene des Magierverlieses.', 'Kapitel 1: alle sechs Zauberstab-Fallen auf Ebene 2 von Irenicus\' Verlies entschärfen, bevor du gehst. Schlüssel: beim Otyugh und im Schlafzimmer dahinter (Ebene 1), drei in Khalids Raum und einer beim Ellesime-Klon (Ebene 2).', 'Nebenquest', verp=True, kap=1)
t('The Great Detective', 'bronze', 'Kläre die Häutermorde auf.', 'Brückenbezirk – startet beim ersten Betreten.', 'Nebenquest', kap=2)
t('Best Friends', 'bronze', 'Bringe Wellyn seinen verlorenen Bären zurück.', 'Friedhofsbezirk, nachts: der Geist des Kindes Wellyn.', 'Nebenquest', kap=2)
t('New Ownership', 'bronze', 'Setze Hendak als Besitzer der Kupferkrone ein.', 'Kupferkrone (Elendsviertel): Hendak und die Sklaven befreien – Zugang über Lehtinan.', 'Nebenquest', kap=2)
t('Heart of the Abyss', 'bronze', 'Lüfte die Geheimnisse der Planaren Sphäre.', 'Elendsviertel. Setzt die Quest „Die Jagd auf Valygar Corthala“ voraus.', 'Nebenquest', kap=2)
t('Close the Eye', 'bronze', 'Zerschlage den Kult des Unsehenden Auges.', 'Tempelbezirk – startet nach einer Szene vor dem Tempel des Lathander.', 'Nebenquest', kap=2)
t('Trade Must Flow', 'bronze', 'Brich das Handelsmonopol in Handelstreff.', 'Flydian an den Stadttoren schaltet Handelstreff frei – Quest um die Dschinn-Händler.', 'Nebenquest', kap=2)
t('Fang and Claw', 'bronze', 'Beende die Tierangriffe in Handelstreff.', 'Quest „Tierplage in Handelstreff“ – führt zu Faldorns Hain.', 'Nebenquest', kap=2)
t('Light in Darkness', 'bronze', 'Finde die Quelle des Bösen in den Ruinen hinter den Umar-Hügeln.', 'Delon im Regierungsbezirk ansprechen (oder er spricht Minsc an) – „Die Todesfälle in den Umar-Hügeln“.', 'Nebenquest', kap=2)
t('No Child Left Behind', 'bronze', 'Finde Garren Windspeers verschwundenes Kind und bringe es zurück.', 'Windspeer-Hügel: Iltha im Verlies befreien – Firkraag muss dafür nicht sterben.', 'Nebenquest', kap=2)
t('Freedom', 'bronze', 'Befreie den Magier Vithal im Unterreich.', 'Kapitel 5: „Freiheit“ auf Vithal nördlich des Duergar-Lagers wirken – die Schriftrolle gibt es im Lager zu kaufen.', 'Nebenquest', verp=True, kap=5)
t('A Battle for the Ages', 'bronze', 'Besiege den Demilich Kangaxx.', 'Hafenbezirk, Gebäude zwischen „Seegaben“ und Mae\'Vars Gildenhalle: „Kangaxx\' Körper wiederherstellen“.', 'Nebenquest', kap=2)
# Begleiter-Quests
t('I Dub Thee', 'bronze', 'Sieh zu, wie Anomen in den Orden des Strahlenden Herzens aufgenommen wird.', 'Ruf über 16 halten und Anomen nach dem Tod seiner Schwester zu Gerechtigkeit statt Rache raten; etwa zehn Spieltage später zum Orden bringen.', 'Begleiter', verp=True)
t('Reunited', 'bronze', 'Vereine Cernd mit seiner Familie.', 'Cernd in Handelstreff aufnehmen, dann in einem Bezirk von Athkatla (nicht Stadttore) „Cernds Kind“ – Cernd beim Drohen gegen Deril unterstützen.', 'Begleiter', verp=True)
t('The Nether Scroll', 'bronze', 'Hilf Edwin, die Nether-Schriftrolle aufzuspüren.', 'Edwin über „Beweise für Mae\'Vars Verrat“ aufnehmen und in den Friedhofsbezirk bringen.', 'Begleiter')
t('Planehopper', 'bronze', "Rette Haer'Dalis vor einem schrecklichen Schicksal.", 'Erst Haer\'Dalis aus Mekraths Gefangenschaft befreien, dann „Raelis und Haer\'Dalis aus dem planaren Gefängnis retten“.', 'Begleiter')
t('Restored', 'bronze', 'Finde einen Weg, Jaheiras Fluch zu brechen.', '„Jaheira von Baron Ployers Fluch befreien“ – startet mit Jaheira in der Gruppe in der „Seegaben“-Taverne.', 'Begleiter')
t('Homecoming', 'bronze', 'Hilf Jans Liebsten.', 'Jan im Regierungsbezirk beistehen; 15–18 Spieltage später startet „Jan Jansen kehrt heim“.', 'Begleiter')
t('Family Matters', 'bronze', 'Hilf Keldorn, die Dinge mit seiner Familie zu klären.', 'Keldorn aufnehmen und in den Regierungsbezirk bringen.', 'Begleiter')
t('The Book of Kaza', 'bronze', 'Spüre das Buch von Kaza für Korgan auf.', 'Korgan muss in der Gruppe sein, um die Quest zu beginnen und abzuschließen.', 'Begleiter')
t('Sisters', 'bronze', 'Hilf Mazzy Fentans Schwester.', 'Mazzy in oder nach den Umar-Hügeln aufnehmen, „Mazzys Schwester Pala retten“. Die erste Aufgabe zügig erledigen, sonst geht Mazzy.', 'Begleiter', verp=True)
t('Absolute Power', 'bronze', 'Hilf Nalia, die Korruption der Familie Roenall aufzudecken.', 'De\'Arnise-Feste befreien, Nalia aufnehmen, auf ihre Bitte in den Friedhofsbezirk – einige Tage später verschwindet sie und die Quest startet.', 'Begleiter')
# Geheime Story-Trophäen
t('A Daring Escape', 'bronze', 'Entkomme aus dem Verlies des Magiers.', 'Kapitel 1 – Waukeens Promenade erreichen.', 'Story', geheim=True, kap=1)
t('Across the Sea', 'bronze', 'Setze die Segel Richtung Zauberfeste.', 'Ende von Kapitel 3.', 'Story', geheim=True, kap=3)
t('Inmates Running the Asylum', 'bronze', 'Rette eine alte Freundin aus der Zauberfeste.', 'Ende von Kapitel 4 – Imoen retten.', 'Story', geheim=True, kap=4)
t('Return to the Surface', 'bronze', 'Überlebe das Unterreich.', 'Ende von Kapitel 5.', 'Story', geheim=True, kap=5)
t('Staked', 'bronze', 'Besiege die Vampirkönigin Bodhi und bringe die Laterne zurück.', 'Ende von Kapitel 6 – Rhynn-Laterne zurückbringen.', 'Story', geheim=True, kap=6)
t('Shadow Ally', 'bronze', 'Verbünde dich mit den Schattendieben.', 'Kapitel 2 mit Gaelan Bayle/Aran Linvail abschließen und deren Aufträge vor Brynnlaw erledigen.', 'Entscheidung', geheim=True, kap=2)
t('Friend of Darkness', 'bronze', 'Verbünde dich mit der Vampirgilde von Athkatla.', 'Beim Treffen mit Bodhi nachts im Friedhofsbezirk ihr Angebot annehmen. Die Wahl gibt es nur einmal – vor 15.000 Gold speichern, beide Wege per Neuladen holen.', 'Entscheidung', verp=True, geheim=True, kap=2)
t('Unknown Risks', 'bronze', 'Betritt das geheimnisvolle Portal in der Zauberfeste.', 'Kapitel 4: Portal in der oberen Ebene der Anstalt mit dem passenden Schlüssel benutzen. Gegenstück zu „Took a Chance“ – vorher speichern.', 'Entscheidung', geheim=True, kap=4)
t('Took a Chance', 'bronze', 'Lass dich noch einmal auf Saemon Havarian ein.', 'Nach der Flucht aus der Anstalt zurück nach Brynnlaw und Saemons Schiffsauftrag annehmen.', 'Entscheidung', geheim=True, kap=4)
t("Hell's Pocket", 'bronze', 'Erreiche die Taschenebene.', 'Kapitel 8 – Illasera im Hain der Alten besiegen.', 'Story', geheim=True, kap=8)
t('Felling the Giant', 'bronze', 'Besiege den Feuerriesen-Bhaalsprössling Yaga-Shura.', 'Kapitel 8.', 'Story', geheim=True, kap=8)
t("Dragon's Demise", 'bronze', 'Erschlage den blauen Drachen Abazigal.', 'Kapitel 9.', 'Story', geheim=True, kap=9)
t('The Seven Statues', 'bronze', 'Überwältige die Drow-Bhaalsprössling Sendai.', 'Kapitel 9.', 'Story', geheim=True, kap=9)
t('Solar Supremacy', 'bronze', 'Besiege den Mönch-Bhaalsprössling Balthazar.', 'Kapitel 9.', 'Story', geheim=True, kap=9)
t('Sieze the Throne', 'bronze', 'Vernichte Amelyssan und nimm ihren Platz als Gottheit ein.', 'Im letzten Gespräch mit der Solar die Göttlichkeit annehmen. Vor dem Endkampf speichern.', 'Entscheidung', geheim=True, kap=10)
t('Heavy Is the Head', 'bronze', 'Vernichte Amelyssan und lehne Bhaals Macht ab.', 'Im letzten Gespräch die Göttlichkeit ablehnen.', 'Entscheidung', geheim=True, kap=10)
t('Twisted Victory', 'bronze', 'Finde und besiege die Verdrehte Rune.', 'Kapitel 2–3 oder 5–7: Ein Schurkenstein öffnet die verschlossene Tür nahe Delosars Gasthaus. Kampf gewinnen, Betrachterauge am Kessel einsetzen, mit der Maschine an der Nordwand hinaus.', 'Nebenquest', geheim=True)
t('Double Cross', 'bronze', 'Verrate die Oberin Ardulace in Ust Natha.', 'Kapitel 5 als Drow verkleidet: keine Eier stehlen, mit Solaufein und Phaere arbeiten, Solaufein verschonen. Vor dem Tempel speichern – echte Eier gegen Phaeres Fälschungen tauschen und ihr die echten geben.', 'Entscheidung', geheim=True, kap=5)
t('Triple Cross', 'bronze', 'Verrate Phaere in Ust Natha.', 'Wie oben, aber Phaere Solaufeins Fälschungen geben.', 'Entscheidung', geheim=True, kap=5)
t("Don't Mind Us", 'bronze', 'Finde und zerstöre ein verborgenes Gedankenschinder-Nest.', 'Tazok lässt in den Windspeer-Hügeln einen Schlüssel fallen – damit die Geheimtür in der Kanalisation des Tempelbezirks öffnen.', 'Nebenquest', geheim=True)
t('To the Limit', 'bronze', 'Wirke „Begrenzter Wunsch“ und lebe mit den Folgen.', '„Der Gong von Dennis\' Mutter“ abschließen, dann „Begrenzter Wunsch“ wirken und die Dschinn-Option zum unvergesslichen Abenteuer wählen.', 'Nebenquest', geheim=True)
t('Friends Like These', 'bronze', 'Decke einen Verräter in deinen Reihen auf.', 'Yoshimo bis Kapitel 4 in der Gruppe behalten und in der Zauberfeste besiegen. Sein Herz mitnehmen!', 'Begleiter', verp=True, geheim=True, kap=4)
t('Peace At Last', 'bronze', 'Lass Yoshimos Seele zur Ruhe kommen.', 'Kapitel 6: Yoshimos Herz zum Tempel des Ilmater (Elendsviertel oder Promenade) bringen.', 'Begleiter', verp=True, geheim=True, kap=6)
t("A Sister's Sacrifice", 'bronze', 'Überzeuge Imoen, Sarevok mit ihrer Seele wiederherzustellen.', 'Kapitel 8 mit Imoen in der Gruppe beginnen und sie beim Treffen mit Sarevok überzeugen.', 'Gruppe', verp=True, geheim=True, kap=8)
t('Red Dragon Slayer', 'bronze', 'Erschlage den roten Drachen Firkraag.', 'Windspeer-Hügel.', 'Drachen', geheim=True)
t('Shadow Dragon Slayer', 'bronze', "Erschlage den Schattendrachen Thaxll'ssillyia.", 'Tempelruinen (Umar-Hügel). Vorher den Schatten-Wächterstein ablegen oder den Drachen ansprechen.', 'Drachen', geheim=True)
t('Black Dragon Slayer', 'bronze', "Erschlage den schwarzen Drachen Nizidramanii'yt.", 'Suldanessellar, Kapitel 7 – unverpassbar.', 'Drachen', geheim=True, kap=7)
t('Silver Dragon Slayer', 'bronze', 'Erschlage den Silberdrachen Adalon.', 'Unterreich, Kapitel 5. Adalon ist nicht feindlich – erzwungener Angriff nötig.', 'Drachen', verp=True, geheim=True, kap=5)
t('Green Dragon Saviour', 'bronze', "Befreie den grünen Drachen Fil'Yissetat mit einer Schriftrolle der Umkehrung.", 'Abazigals Hort (Kapitel 9) – die Schriftrolle liegt dort.', 'Drachen', geheim=True, kap=9)

trophaeen = {
    'spiel': 'baldurs_gate_2', 'psn_suche': "Baldur's Gate II",
    'forum_url': 'https://www.trophies.de/forum/thema/163675-troph%C3%A4en-leitfaden-baldur039s-gate-ii/',
    'standard_version': 'ps4',
    'zusammenfassung': '58 Trophäen · 1 Platin · 2 Gold · 3 Silber · 52 Bronze (29 geheim) · offline',
    'gruppen': [{'id': 'haupt', 'name': 'Schatten von Amn', 'psn': 'default'}, {'id': 'tob', 'name': 'Thron des Bhaal', 'psn': 'default'}],
    'roadmap': [
        {'titel': 'Kapitel 1 – nichts liegen lassen', 'text': 'Helm des Balduran einsammeln und alle sechs Zauberstab-Fallen auf Ebene 2 entschärfen (Wand Collector).'},
        {'titel': 'Kapitel 2 & 3 – Athkatla', 'text': 'Möglichst alle Nebenquests und Begleiter-Quests erledigen. Vor 15.000 Gold speichern: einmal Bodhi (Friend of Darkness), einmal Schattendiebe (Shadow Ally). Yoshimo in der Gruppe lassen.'},
        {'titel': 'Kapitel 4 & 5', 'text': 'Vor dem Portal speichern (Unknown Risks / Took a Chance). Yoshimos Herz mitnehmen. Im Unterreich Vithal befreien, Adalon besiegen, Double/Triple Cross per Neuladen.'},
        {'titel': 'Kapitel 6 & 7', 'text': 'Liegengebliebene Quests abschließen, Yoshimos Herz zum Ilmater-Tempel – spätestens vor dem Ende von Kapitel 7.'},
        {'titel': 'Thron des Bhaal (8–10)', 'text': 'Imoen in der Gruppe für „A Sister\'s Sacrifice“, Sarevok aufnehmen, alle fünf Prüfungen, grünen Drachen befreien. Vor dem Finale speichern: Thron annehmen und ablehnen.'},
        {'titel': 'Zweiter Durchgang', 'text': '„True Lord of Murder“ auf „Vermächtnis des Bhaal“ – ab Spielbeginn.'},
    ],
    'hinweise': [
        'Liste nach trophies.de (PS4, 58 Trophäen), Tipps nach dem Steam-Leitfaden von DrakeGamer85 – in eigenen Worten, ohne Gewähr.',
        'Die PC-Erfolge (Festungen, Stufe 30, Attribute usw.) gibt es auf der Konsole nicht.',
        'Trophäentitel erscheinen auf PSN englisch; „Sieze the Throne“ heißt dort tatsächlich so.',
    ],
    'trophaeen': T,
}

# ------------------------------------------------------------------ Checklisten
def E(id, name, ort='', hinweis='', region=None, **kw):
    d = {'id': id, 'name': name, 'ort': ort, 'hinweis': hinweis, 'marker': False}
    if region: d['region'] = region
    d.update(kw); return d

begleiter = [
    E('b_imoen', 'Imoen', 'Kapitel 1 in Irenicus\' Verlies; ab Kapitel 4 wieder (Zauberfeste).', 'Diebin/Magierin · Neutral gut'),
    E('b_minsc', 'Minsc', 'Irenicus\' Verlies – im Käfig nahe dem Start.', 'Waldläufer · Chaotisch gut'),
    E('b_jaheira', 'Jaheira', 'Irenicus\' Verlies – im Käfig nahe dem Start.', 'Kämpferin/Druidin · Wahrhaft neutral'),
    E('b_yoshimo', 'Yoshimo', 'Irenicus\' Verlies, Ebene 1.', 'Kopfgeldjäger · Wahrhaft neutral · Trophäen „Friends Like These“ und „Peace At Last“'),
    E('b_aerie', 'Aerie', 'Waukeens Promenade – Zirkuszelt (Quest im Zelt lösen).', 'Klerikerin/Magierin · Neutral gut'),
    E('b_anomen', 'Anomen', 'Elendsviertel – Kupferkrone.', 'Kämpfer/Kleriker · Trophäe „I Dub Thee“'),
    E('b_korgan', 'Korgan', 'Elendsviertel – Kupferkrone.', 'Berserker · Chaotisch böse · Trophäe „The Book of Kaza“'),
    E('b_nalia', 'Nalia', 'Elendsviertel – Kupferkrone (bittet um Hilfe für die De\'Arnise-Feste).', 'Diebin/Magierin · Trophäe „Absolute Power“'),
    E('b_hexxat', 'Hexxat', 'Elendsviertel – Kupferkrone (Enhanced Edition).', 'Vampirin · Diebin'),
    E('b_keldorn', 'Keldorn', 'Regierungsbezirk – Orden des Strahlenden Herzens.', 'Inquisitor · Trophäe „Family Matters“'),
    E('b_jan', 'Jan Jansen', 'Athkatla (Regierungsbezirk/Elendsviertel).', 'Illusionist/Dieb · Trophäe „Homecoming“'),
    E('b_edwin', 'Edwin', 'Hafenbezirk – im Zuge von „Beweise für Mae\'Vars Verrat“.', 'Beschwörer · Trophäe „The Nether Scroll“'),
    E('b_haerdalis', "Haer'Dalis", 'Quest von Raelis Shai (Gasthaus Fünf Banner, Brückenbezirk) – aus Mekraths Gefangenschaft befreien.', 'Klingensänger · Trophäe „Planehopper“'),
    E('b_viconia', 'Viconia', 'Athkatla – soll verbrannt werden; eingreifen und retten.', 'Klerikerin · Neutral böse'),
    E('b_mazzy', 'Mazzy', 'Umar-Hügel – Tempelruinen (gefangen).', 'Halblings-Kämpferin · Trophäe „Sisters“'),
    E('b_valygar', 'Valygar', 'Umar-Hügel – Hütte (Quest „Die Jagd auf Valygar Corthala“).', 'Pirscher'),
    E('b_cernd', 'Cernd', 'Handelstreff – im Gefängnis.', 'Gestaltwandler · Trophäe „Reunited“'),
    E('b_neera', 'Neera', 'Athkatla (Enhanced Edition).', 'Wilde Magierin'),
    E('b_rasaad', 'Rasaad', 'Athkatla (Enhanced Edition).', 'Mönch'),
    E('b_dorn', 'Dorn', 'Athkatla (Enhanced Edition).', 'Schwarzer Wächter'),
    E('b_wilson', 'Wilson', 'Zauberfeste – Kapitel 4 (Bär).', 'Tiergefährte'),
    E('b_sarevok', 'Sarevok', 'Taschenebene – Kapitel 8.', 'Thron des Bhaal · Trophäe „Welcome, Brother“'),
]
festungen = [
    E('f_kaempfer', 'De\'Arnise-Feste (Kämpfer, Mönch, Barbar)', '„Die De\'Arnise-Feste wurde überfallen“ abschließen und die Feste von Nalia annehmen.', 'Nur mit passender Klasse des Hauptcharakters.'),
    E('f_magier', 'Planare Sphäre (Magier, Hexenmeister)', '„In der Planaren Sphäre“ abschließen und von Lavok annehmen.', ''),
    E('f_dieb', 'Diebesgilde (Dieb)', '„Beweise für Mae\'Vars Verrat“ abschließen und von Renal annehmen.', ''),
    E('f_kleriker', 'Tempel (Kleriker)', 'Kult des Unsehenden Auges zerschlagen und einen Platz im zugehörigen Tempel annehmen.', ''),
    E('f_paladin', 'Orden des Strahlenden Herzens (Paladin)', 'Gerrans Kind von Firkraag retten, dann Prälat Wesslens Angebot annehmen.', ''),
    E('f_waldlaeufer', 'Hütte in den Umar-Hügeln (Waldläufer)', '„Die Todesfälle in den Umar-Hügeln“ abschließen und von Minister Lloyd annehmen.', ''),
    E('f_druide', 'Druidenhain (Druide)', 'Tierplage in Handelstreff lösen, Faldorn besiegen und den Hain übernehmen.', ''),
    E('f_barde', 'Schauspielhaus (Barde)', 'Raelis und Haer\'Dalis aus dem planaren Gefängnis retten – Urkunde im Gasthaus Fünf Banner.', ''),
]
drachen = [
    E('d_firkraag', 'Firkraag (rot)', 'Windspeer-Hügel', 'Trophäe „Red Dragon Slayer“ · Beute: Carsomyr +5'),
    E('d_thax', "Thaxll'ssillyia (Schatten)", 'Tempelruinen, Umar-Hügel', 'Trophäe „Shadow Dragon Slayer“ · Beute: Schriftrolle von Crom Faeyr'),
    E('d_adalon', 'Adalon (silber)', 'Unterreich, Kapitel 5', 'Trophäe „Silver Dragon Slayer“ – nicht feindlich, nur per erzwungenem Angriff'),
    E('d_nizi', "Nizidramanii'yt (schwarz)", 'Suldanessellar, Kapitel 7', 'Trophäe „Black Dragon Slayer“'),
    E('d_abazigal', 'Abazigal (blau)', 'Abazigals Hort, Kapitel 9', 'Trophäe „Dragon\'s Demise“'),
    E('d_fil', "Fil'Yissetat (grün) befreien", 'Abazigals Hort, Kapitel 9', 'Trophäe „Green Dragon Saviour“ – Schriftrolle der Umkehrung'),
]
legenden = [
    E('l_helm', 'Helm des Balduran', 'Irenicus\' Verlies, Kapitel 1', 'Für „In Balduran\'s Image“ – nur in Kapitel 1 erhältlich!'),
    E('l_schwert', 'Schwert des Balduran', 'Athkatla', 'Für „In Balduran\'s Image“'),
    E('l_schild', 'Schild des Balduran', 'Athkatla', 'Für „In Balduran\'s Image“'),
    E('l_platte', 'Plattenpanzer des Balduran', 'Athkatla', 'Für „In Balduran\'s Image“'),
    E('l_crom', 'Crom Faeyr – Schriftrolle', "Thaxll'ssillyia (Tempelruinen)", 'Schmied Cromwell im Hafenbezirk: dazu Hammer der Donnerkeile +3, Gürtel der Frostriesenstärke, Stulpen der Ogerkraft und 10.000 Gold'),
    E('l_hammer', 'Hammer der Donnerkeile +3', 'Gedankenschinder-Nest (Kanalisation Tempelbezirk)', 'Teil von Crom Faeyr'),
    E('l_guertel', 'Gürtel der Frostriesenstärke', 'Dämonenritter im Kuo-Toa-Verlies', 'Teil von Crom Faeyr'),
    E('l_stulpen', 'Stulpen der Ogerkraft', 'Halbling-Krieger in der Planaren Sphäre', 'Teil von Crom Faeyr (alternativ Hände von Takkok)'),
    E('l_carsomyr', 'Carsomyr +5', 'Firkraags Beute', 'Heiliges Schwert der Paladine'),
    E('l_celestial', 'Himmlische Wut +3', 'Bewachtes Gelände, Tempelbezirk', 'Katana'),
    E('l_vecna', 'Robe des Vecna', 'Abenteurermarkt, Waukeens Promenade (kaufen)', ''),
]
nebenquests = [E('n_' + tr['id'], tr['name'], tr['tipp'], tr['beschreibung'], tr['kategorie']) for tr in T if tr['kategorie'] in ('Nebenquest', 'Begleiter')]

sammeln = {'spiel': 'baldurs_gate_2', 'kategorien': [
    {'id': 'begleiter', 'name': 'Begleiter', 'kurz': 'B', 'farbe': '#7fc8ff', 'trophaee': None, 'quelle': 'eigene Zusammenstellung', 'beschreibung': 'Wo du die Begleiter in Schatten von Amn und Thron des Bhaal triffst.', 'eintraege': begleiter},
    {'id': 'quests', 'name': 'Quests mit Trophäe', 'kurz': 'Q', 'farbe': '#e06a5c', 'trophaee': None, 'quelle': 'Steam-Leitfaden (sinngemäß)', 'beschreibung': 'Neben- und Begleiter-Quests, die eine Trophäe geben – nur in den Kapiteln 2, 3, 6 und 7 abschließbar.', 'eintraege': nebenquests},
    {'id': 'drachen', 'name': 'Drachen', 'kurz': 'D', 'farbe': '#d6b25e', 'trophaee': None, 'quelle': 'Steam-Leitfaden', 'beschreibung': 'Die Drachen von Schatten von Amn und Thron des Bhaal.', 'eintraege': drachen},
    {'id': 'legenden', 'name': 'Legendäre Gegenstände', 'kurz': 'L', 'farbe': '#c9a0ff', 'trophaee': "In Balduran's Image", 'quelle': 'Steam-Leitfaden', 'beschreibung': 'Balduran-Set für die Trophäe sowie Crom Faeyr und weitere berühmte Waffen.', 'eintraege': legenden},
    {'id': 'festungen', 'name': 'Festungen', 'kurz': 'F', 'farbe': '#8fb39a', 'trophaee': None, 'quelle': 'Steam-Leitfaden, rpguides.de', 'beschreibung': 'Jede Klasse erhält eine eigene Festung – immer nur eine pro Hauptcharakter.', 'eintraege': festungen},
]}

# ------------------------------------------------------------------ Lösungsweg
def K(nr, titel, schritte, info=''):
    return {'id': f'k{nr}', 'name': f'Kapitel {nr} – {titel}', 'kurz': str(nr), 'farbe': '#d9b46a', 'trophaee': None,
            'quelle': f'rpguides.de – Kapitel {nr}' if nr <= 7 else 'eigene Zusammenstellung',
            'beschreibung': info + (f' Ausführliche Komplettlösung: {RPG.format(nr)}' if nr <= 7 else ''),
            'eintraege': [E(f'k{nr}_{i:02d}', s[0], s[1], s[2] if len(s) > 2 else '') for i, s in enumerate(schritte, 1)]}
loesung = {'spiel': 'baldurs_gate_2', 'kategorien': [
    K(1, "Irenicus' Verlies", [
        ('Aus dem Käfig befreien', 'Imoen öffnet deinen Käfig. Heiltränke und Schlüssel in Schrank und Gemälde suchen.'),
        ('Minsc und Jaheira befreien', 'Minscs Käfig bricht er im Zorn selbst auf, Jaheiras Käfig mit dem Schlüssel öffnen.'),
        ('Schalterraum', 'Wandschalter umlegen, um die Blitzfledermäuse loszuwerden; das Dschinn-Rätsel ist optional.'),
        ('Golem aktivieren', 'Steuerung vom Tisch, Energiezelle von Rielev – der Golem öffnet verschlossene Türen.'),
        ('Bibliothek und Kambion', 'Duergar besiegen, Maschine zweimal aktivieren und den Kambion besiegen.'),
        ('Otyugh', 'Schlüssel im Raum suchen, Otyugh besiegen.', 'Für „Wand Collector“ alle Zauberstab-Schlüssel sammeln.'),
        ('Ebene 2: Zauberstab-Fallen', 'Alle sechs Fallen entschärfen und den Helm des Balduran mitnehmen.', 'Trophäen „Wand Collector“ und Teil von „In Balduran\'s Image“ – nur jetzt möglich!'),
        ('Privatgemächer und Ausgang', 'Mit der Luftelementar-Statue den Nordwestausgang öffnen und nach Waukeens Promenade fliehen.', 'Trophäe „A Daring Escape“'),
    ], 'Flucht aus dem Verlies unter Athkatla.'),
    K(2, 'Athkatla', [
        ('Ziel: 15.000 Gold', 'Gaelan Bayle (Elendsviertel) bietet Hilfe gegen 15.000 Gold – Bodhi macht ein Gegenangebot.', 'Vor Erreichen der Summe speichern (Shadow Ally / Friend of Darkness).'),
        ('Waukeens Promenade', 'Zirkuszelt (Aerie), Abenteurermarkt (Robe des Vecna).'),
        ('Elendsviertel', 'Kupferkrone (Anomen, Korgan, Nalia, Hendak), Planare Sphäre (nach Valygar).'),
        ('Brückenbezirk', 'Häutermorde, Gasthaus Fünf Banner (Raelis, Haer\'Dalis).'),
        ('Tempelbezirk', 'Kult des Unsehenden Auges, Gedankenschinder-Nest in der Kanalisation, Bewachtes Gelände.'),
        ('Hafenbezirk', 'Mae\'Var (Edwin), Kangaxx, Cromwell, Seegaben (Jaheiras Fluch).'),
        ('Regierungsbezirk', 'Orden des Strahlenden Herzens (Keldorn), Delon (Umar-Hügel), Jans Quest.'),
        ('Friedhofsbezirk', 'Wellyn (nachts), Treffen mit Bodhi.'),
        ('Außerhalb', 'De\'Arnise-Feste, Umar-Hügel (Mazzy, Valygar, Tempelruinen), Handelstreff (Cernd), Windspeer-Hügel (Firkraag).'),
        ('Gold übergeben', 'Mit Schattendieben oder Bodhi verbünden.', 'Trophäe „Picking Sides“'),
    ], 'Freie Erkundung der Stadt – jetzt möglichst viele Nebenquests erledigen.'),
    K(3, 'Bündnis', [
        ('Aufträge des Verbündeten', 'Die Aufgaben der Schattendiebe bzw. Bodhis erledigen.', 'Trophäe „Shadow Ally“ oder „Friend of Darkness“'),
        ('Überfahrt nach Brynnlaw', 'Mit Saemon Havarian in See stechen.', 'Trophäe „Across the Sea“'),
    ]),
    K(4, 'Brynnlaw & Zauberfeste', [
        ('Brynnlaw', 'Zugang zur Zauberfeste finden.'),
        ('Anstalt', 'Imoen finden; Yoshimo entpuppt sich als Verräter.', 'Trophäe „Friends Like These“ – Yoshimos Herz mitnehmen!'),
        ('Portal oder Saemon', 'Vor der Entscheidung speichern: Portal in der oberen Ebene oder zurück zu Saemon.', 'Trophäen „Unknown Risks“ / „Took a Chance“'),
        ('Kapitelende', 'Imoen retten.', 'Trophäe „Inmates Running the Asylum“'),
    ]),
    K(5, 'Unterreich', [
        ('Duergar-Lager', 'Vithal mit „Freiheit“ befreien.', 'Trophäe „Freedom“'),
        ('Adalon', 'Die Silberdrachin bittet um ihre Eier – Drow-Verkleidung erhalten.', 'Optional „Silver Dragon Slayer“ in einem eigenen Spielstand'),
        ('Ust Natha', 'Als Drow mit Solaufein und Phaere arbeiten, Solaufein verschonen.', 'Vor dem Tempel speichern: „Double Cross“ / „Triple Cross“'),
        ('Rückkehr an die Oberfläche', '', 'Trophäe „Return to the Surface“'),
    ]),
    K(6, 'Rückkehr nach Athkatla', [
        ('Rhynn-Laterne', 'Die Laterne für die Elfen besorgen.'),
        ('Bodhi', 'Bodhi in ihrem Versteck im Friedhofsbezirk besiegen.', 'Trophäe „Staked“'),
        ('Yoshimo', 'Herz zum Tempel des Ilmater bringen.', 'Trophäe „Peace At Last“'),
    ], 'Offene Neben- und Begleiter-Quests jetzt abschließen.'),
    K(7, 'Suldanessellar', [
        ('Stadt der Elfen', 'Durch Suldanessellar zum Tempel.'),
        ('Nizidramanii\'yt', 'Den schwarzen Drachen besiegen.', 'Trophäe „Black Dragon Slayer“'),
        ('Irenicus und Hölle', 'Irenicus besiegen, in der Hölle die Prüfungen bestehen und ihn endgültig schlagen.', 'Trophäe „To Hell and Back“ – danach keine Nebenquests aus SoA mehr'),
    ]),
    K(8, 'Saradush & Hain der Alten', [
        ('Hain der Alten', 'Illasera besiegen – Zugang zur Taschenebene.', 'Trophäe „Hell\'s Pocket“'),
        ('Sarevok', 'Sarevok wiedererwecken und aufnehmen; mit Imoen: Imoen überzeugen.', 'Trophäen „Welcome, Brother“ / „A Sister\'s Sacrifice“'),
        ('Saradush', 'Belagerte Stadt, Gromnir.'),
        ('Yaga-Shura', 'Den Feuerriesen besiegen.', 'Trophäe „Felling the Giant“'),
    ], 'Beginn von „Thron des Bhaal“.'),
    K(9, 'Amkethran', [
        ('Abazigal', 'Hort des blauen Drachen; Fil\'Yissetat mit der Umkehrungsrolle befreien.', 'Trophäen „Dragon\'s Demise“ und „Green Dragon Saviour“'),
        ('Sendai', 'Die Drow-Bhaalsprössling besiegen.', 'Trophäe „The Seven Statues“'),
        ('Balthazar', 'Den Mönch in Amkethran besiegen.', 'Trophäe „Solar Supremacy“'),
        ('Fünfte Prüfung', 'Den Verwüster in der Taschenebene besiegen.', 'Trophäe „The Fifth Challenge“'),
    ]),
    K(10, 'Thron des Bhaal', [
        ('Finale vorbereiten', 'Vor dem Endkampf manuell speichern.'),
        ('Amelyssan', 'Die Verräterin am Thron des Bhaal besiegen.'),
        ('Entscheidung', 'Göttlichkeit annehmen oder ablehnen – beide per Neuladen.', 'Trophäen „Sieze the Throne“ / „Heavy Is the Head“'),
    ]),
]}

for name, data in [('spiel.json', spiel), ('trophaeen.json', trophaeen), ('sammeln.json', sammeln), ('loesung.json', loesung)]:
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=1), 'utf-8')
print("Baldur's Gate II:", len(T), 'Trophäen')
