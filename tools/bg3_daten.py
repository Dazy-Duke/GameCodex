"""Baldur's Gate 3 – deutsche Bezeichnungen und Kurztexte (eigene Worte) für Kodex und Build-Planer.
Copyright (c) 2026 by: Sascha Pick
"""
SELTEN = {'common': 'Gewöhnlich', 'uncommon': 'Ungewöhnlich', 'rare': 'Selten', 'very rare': 'Sehr selten', 'legendary': 'Legendär',
          'story': 'Story', 'story item': 'Story', 'unknown': 'Unbekannt'}
SELTEN_ORD = ['common', 'uncommon', 'rare', 'very rare', 'legendary', 'story']
SCHADEN = {'Slashing': 'Hieb', 'Piercing': 'Stich', 'Bludgeoning': 'Wucht', 'Fire': 'Feuer', 'Cold': 'Kälte', 'Lightning': 'Blitz',
           'Thunder': 'Donner', 'Acid': 'Säure', 'Poison': 'Gift', 'Necrotic': 'Nekrotisch', 'Radiant': 'Gleißend', 'Force': 'Energie',
           'Psychic': 'Psychisch'}
TYP = {
    'Camp Clothing': 'Lagerkleidung', 'Helmets': 'Helme', 'Rings': 'Ringe', 'Gloves': 'Handschuhe', 'Amulets': 'Amulette', 'Boots': 'Stiefel',
    'Medium Armour': 'Mittelschwere Rüstung', 'Shields': 'Schilde', 'Camp Shoes': 'Lagerschuhe', 'Clothing': 'Kleidung',
    'Quarterstaves': 'Kampfstäbe', 'Daggers': 'Dolche', 'Shortswords': 'Kurzschwerter', 'Longswords': 'Langschwerter',
    'Light Armour': 'Leichte Rüstung', 'Heavy Armour': 'Schwere Rüstung', 'Underwear': 'Unterwäsche', 'Cloaks': 'Umhänge',
    'Scimitars': 'Krummsäbel', 'Greatswords': 'Zweihandschwerter', 'Clubs': 'Knüppel', 'Maces': 'Streitkolben', 'Warhammers': 'Kriegshämmer',
    'Spears': 'Speere', 'Musical Instruments': 'Musikinstrumente', 'Flails': 'Flegel', 'Heavy Crossbows': 'Schwere Armbrüste',
    'Rapiers': 'Rapiere', 'Greataxes': 'Zweihandäxte', 'Battleaxes': 'Streitäxte', 'Longbows': 'Langbögen', 'Shortbows': 'Kurzbögen',
    'Light Crossbows': 'Leichte Armbrüste', 'Hand Crossbows': 'Handarmbrüste', 'Glaives': 'Glefen', 'Halberds': 'Hellebarden',
    'Handaxes': 'Handäxte', 'Javelins': 'Wurfspeere', 'Light Hammers': 'Leichte Hämmer', 'Mauls': 'Zweihandhämmer', 'Morningstars': 'Morgensterne',
    'Pikes': 'Piken', 'Sickles': 'Sicheln', 'Tridents': 'Dreizacke', 'War Picks': 'Kriegspicken', 'Greatclubs': 'Zweihandknüppel',
    'Darts': 'Wurfpfeile', 'Slings': 'Schleudern', 'Hats': 'Hüte', 'Circlets': 'Reife', 'Headwear': 'Kopfbedeckung',
}
GRUPPE_TYP = {
    'waffen_nah': ['Kampfstäbe', 'Dolche', 'Kurzschwerter', 'Langschwerter', 'Krummsäbel', 'Zweihandschwerter', 'Knüppel', 'Streitkolben',
                   'Kriegshämmer', 'Speere', 'Flegel', 'Rapiere', 'Zweihandäxte', 'Streitäxte', 'Glefen', 'Hellebarden', 'Handäxte',
                   'Wurfspeere', 'Leichte Hämmer', 'Zweihandhämmer', 'Morgensterne', 'Piken', 'Sicheln', 'Dreizacke', 'Kriegspicken', 'Zweihandknüppel'],
    'waffen_fern': ['Langbögen', 'Kurzbögen', 'Leichte Armbrüste', 'Schwere Armbrüste', 'Handarmbrüste', 'Wurfpfeile', 'Schleudern'],
    'ruestung': ['Leichte Rüstung', 'Mittelschwere Rüstung', 'Schwere Rüstung', 'Kleidung'],
    'schilde': ['Schilde'], 'kopf': ['Helme', 'Hüte', 'Reife', 'Kopfbedeckung'], 'umhaenge': ['Umhänge'], 'haende': ['Handschuhe'],
    'fuesse': ['Stiefel'], 'amulette': ['Amulette'], 'ringe': ['Ringe'], 'instrumente': ['Musikinstrumente'],
    'lager': ['Lagerkleidung', 'Lagerschuhe', 'Unterwäsche'],
}
GRUPPEN_ITEMS = {'waffen_nah': 'Nahkampfwaffen', 'waffen_fern': 'Fernkampfwaffen', 'ruestung': 'Rüstungen', 'schilde': 'Schilde',
                 'kopf': 'Kopf', 'umhaenge': 'Umhänge', 'haende': 'Handschuhe', 'fuesse': 'Stiefel', 'amulette': 'Amulette', 'ringe': 'Ringe',
                 'instrumente': 'Instrumente', 'lager': 'Lagerkleidung', 'sonst': 'Sonstiges'}
AKTION = {
    'Pommel Strike': 'Knaufhieb', 'Lacerate': 'Zerfleischen', 'Rush Attack': 'Sturmangriff', 'Cleave': 'Spalten', 'Topple': 'Umstoßen',
    'Piercing Strike': 'Durchbohrender Stoß', 'Concussive Smash': 'Erschütternder Schlag', 'Heartstopper': 'Herzstillstand',
    'Prepare': 'Vorbereiten', 'Backbreaker': 'Rückenbrecher', 'Weakening Strike': 'Schwächender Schlag', 'Disarming Strike': 'Entwaffnender Schlag',
    'Tenacity': 'Hartnäckigkeit', 'Brace (Melee)': 'Abstützen (Nahkampf)', 'Brace (Ranged)': 'Abstützen (Fernkampf)', 'Hamstring Shot': 'Lähmschuss',
    'Mobile Shot': 'Beweglicher Schuss', 'Piercing Shot': 'Durchbohrender Schuss', 'Flourish': 'Schwungvoller Hieb', 'Lacerate (Melee)': 'Zerfleischen',
    'Crippling Strike': 'Verkrüppelnder Schlag', 'Shield Bash': 'Schildschlag', 'Pommel Strike (Off-Hand)': 'Knaufhieb (Nebenhand)',
}
ART = {'martial': 'Kriegswaffe', 'simple': 'Einfache Waffe'}
HAND = {'one-handed': 'Einhändig', 'two-handed': 'Zweihändig', 'versatile': 'Vielseitig'}
PROF = {'Light Armour': 'Leichte Rüstung', 'Medium Armour': 'Mittelschwere Rüstung', 'Heavy Armour': 'Schwere Rüstung', 'Shields': 'Schilde'}

SCHULE = {'Evocation': 'Hervorrufung', 'Conjuration': 'Beschwörung', 'Transmutation': 'Verwandlung', 'Illusion': 'Illusion',
          'Necromancy': 'Nekromantie', 'Abjuration': 'Bannmagie', 'Enchantment': 'Verzauberung', 'Divination': 'Erkenntnismagie'}
GRAD = {'Cantrip': 'Zaubertrick', '1st level': 'Grad 1', '2nd level': 'Grad 2', '3rd level': 'Grad 3', '4th level': 'Grad 4',
        '5th level': 'Grad 5', '6th level': 'Grad 6'}
KREATUR = {'Undead': 'Untote', 'Beast': 'Tiere', 'Humanoid': 'Humanoide', 'Fiend': 'Unholde', 'Construct': 'Konstrukte', 'Elemental': 'Elementare',
           'Aberration': 'Aberrationen', 'Plant': 'Pflanzen', 'Monstrosity': 'Monstrositäten', 'Fey': 'Feenwesen', 'Giant': 'Riesen',
           'Ooze': 'Schleime', 'Celestial': 'Himmlische', 'Dragon': 'Drachen'}
AKT = {'Prologue': 'Prolog', 'Act One': 'Akt 1', 'Act Two': 'Akt 2', 'Act Three': 'Akt 3', 'prologue': 'Prolog', 'one': 'Akt 1',
       'two': 'Akt 2', 'three': 'Akt 3', 'Act 1': 'Akt 1', 'Act 2': 'Akt 2', 'Act 3': 'Akt 3'}
WARE = {
    'General': 'Allgemeine Waren', 'Camp supplies': 'Lagervorräte', 'Camp Supplies': 'Lagervorräte', 'Consumables': 'Verbrauchsgüter',
    'Weapons and armour': 'Waffen und Rüstungen', 'Alchemy': 'Alchemie', "Baldur's Mouth Gazette": 'Zeitung „Baldurs Mund“',
    'Camp clothing and dyes': 'Lagerkleidung und Färbemittel', 'Weapons, armour and rare scrolls': 'Waffen, Rüstungen und seltene Schriftrollen',
    "Baldur's Mouth Gazette, Junk": 'Zeitung „Baldurs Mund“, Krimskrams', 'Junk': 'Krimskrams', 'General, alchemy': 'Allgemeine Waren, Alchemie',
    'Weapons': 'Waffen', 'Consumables, armour': 'Verbrauchsgüter, Rüstungen', 'Potions and alchemy': 'Tränke und Alchemie', 'Fish': 'Fisch',
    'Grenades': 'Wurfgeschosse', 'Boots and shoes': 'Stiefel und Schuhe', 'Various alcohol and water': 'Alkohol und Wasser',
    'Non-magical jewelry': 'Nichtmagischer Schmuck', 'Armour, scrolls': 'Rüstungen, Schriftrollen', 'Books and rare scrolls': 'Bücher und seltene Schriftrollen',
    'Potions and lotions and alchemy': 'Tränke, Salben und Alchemie', 'Grenades, weapons, and armour (Zhentarim only)': 'Wurfgeschosse, Waffen und Rüstungen (nur Zhentarim)',
    'Loot[2]': 'Beute', 'Scrolls and potions': 'Schriftrollen und Tränke', 'Weapons and armour, alchemy': 'Waffen, Rüstungen, Alchemie', 'Special': 'Besonderes',
    'Alcohol': 'Alkohol', 'Potions, alchemy': 'Tränke, Alchemie', 'Scrolls, gemstones': 'Schriftrollen, Edelsteine', 'Dyes and disguise kits': 'Färbemittel und Verkleidungen',
    'Grenades and Tools': 'Wurfgeschosse und Werkzeug', 'Paintings and dyes': 'Gemälde und Färbemittel', 'Armours': 'Rüstungen',
    'Alchemy and scrolls, weapons and armour': 'Alchemie, Schriftrollen, Waffen und Rüstungen', 'Flowers': 'Blumen', 'Sharran Literature': 'Sharranische Literatur',
    'Potions and scrolls': 'Tränke und Schriftrollen', 'Food': 'Essen', 'Consumables, junk': 'Verbrauchsgüter, Krimskrams', 'Instruments': 'Instrumente',
    'Weapons, armour, consumables, scrolls': 'Waffen, Rüstungen, Verbrauchsgüter, Schriftrollen', 'Armour': 'Rüstungen',
    'Weapons and armour, consumables': 'Waffen, Rüstungen, Verbrauchsgüter',
}

# Ortsbeschreibungen (Lehoczky-Planer, eigene Übersetzung)
ORT_TEXT = [
    'Ein verlassenes Dorf, inzwischen von Goblins besetzt.', 'Ein heiliger Hain der Druiden und vorübergehende Zuflucht geflohener Tieflinge.',
    'Ein Waldstück westlich des Hains.', 'Ein alter Selûne-Tempel, den der Kult des Absoluten als Stützpunkt nutzt.',
    'Ein Pfad am Rand der Wildnis, der zum Kloster Rosenmorg führt.', 'Eine große Ruine nahe dem Hain mit den Resten einer einstigen Kapelle.',
    'Ein Strand am Chionthar, übersät mit den Trümmern des abgestürzten Nautiloiden.', 'Malerische Feuchtgebiete – bei genauem Hinsehen ein fauliger Sumpf.',
    'Eine lange Straße zwischen Elturel und Baldurs Tor, parallel zum Chionthar.', 'Ein Gasthaus an der Auferstandenen Straße, nach einem Angriff des Absoluten in Flammen.',
    'Ein Pilgerpfad zwischen Wildnis, Kloster Rosenmorg und den schattenverfluchten Landen.', 'Ein abgelegenes Kloster der Mönche Lathanders.',
    'Die Wohnräume des Klosters, umgebaut zu einem Stützpunkt der Githyanki.', 'Ein einsamer Magierturm, geschützt von arkanen Kanonen.',
    'Heimat der Myconiden unter Herrscher Spaw.', 'Ein verlassenes Dorf am Strand des Ebenholzsees.', 'Eine Höhle, in der ein großer Sussurbaum wächst.',
    'Eine versteckte Bucht, Heimat der Anhänger BOOOALs.', 'Ein verlassener Außenposten, einst von Selûne-Anhängern bewohnt.',
    'Ein einsames Lagerhaus mit Aufzug an die Oberfläche.', 'Die legendäre Grymschmiede, einst von Shar-Anhängern erbaut.',
    'Ein fliegendes Illithiden-Schiff im Prolog, unterwegs durch die Höllen.', 'Ein kleiner Ausschnitt der Astralsee.',
    'Ein großes Schlachtfeld aus der Zeit vor dem Schattenfluch.', 'Eine Zuflucht in den schattenverfluchten Landen, besetzt von Harfnern und der Flammenden Faust.',
    'Eine verlassene Stadt, einst Heimat der Selûne-Anhänger und der Familie Thorm.', 'Das Mausoleum der Familie Thorm, Ruhestätte von Melodia Thorm und Eingang zum Panzerhandschuh der Shar.',
    'Sitz und Operationsbasis des Absoluten südlich von Reithwin.', 'Eine Ebene der Schatten, Shars Domäne.',
    'Der südlichste Bezirk von Baldurs Tor am Südufer des Chionthar, südlich von Wyrmfurt.', 'Das Haus des Spielzeugmachers Arfur Gregorio.',
    'Ein außerplanarer Zirkus unter Zirkusdirektor Lucretious.', 'Ein Tempel des Ilmater, der um seinen Oberpriester trauert.',
    'Eine große Scheune, derzeit Lager für beschlagnahmte Flüchtlingsgüter.', 'Kontrollpunkt zwischen Rivington und Wyrmfurt.',
    'Die Post von Rivington – samt Brieftauben.', 'Waffen- und Rüstungsladen von Gyldro Angleiron und seinem Gehilfen Exxvikyap.',
    'Übergang zwischen Rivington und der Unterstadt von Baldurs Tor.', 'Waffen- und Rüstungsladen von Entharl Danthelon – zugleich Tarnung für ein Harfner-Versteck.',
    'Ein Freudenhaus unter Mamzell Amira und Kira.', 'Eine Inselfestung, eines der Hauptquartiere der Flammenden Faust.',
    'Handelszentrum und südlichster Teil der Hafenstadt Baldurs Tor.', 'Druckerei für Flugblätter unter Herausgeber Ettvard.',
    'Kaserne der Flammenden Faust mit dem Gefängnis Heapside.', 'Ein großer Park im Norden der Unterstadt.', 'Ein unscheinbarer Bestattungsladen in einer Seitengasse.',
    'Bank und Lagerhaus an der Südküste der Unterstadt.', 'Ein Kuriositätenladen unter Helsik.', 'Das Haus von Jaheira und ihren Schützlingen mit einer üppigen Kellerhöhle.',
    'Eine bekannte Taverne, beliebt bei Abenteurern.', 'Ein Feuerwerksladen im Südosten der Stadt.', 'Lagerhaus am Hafen, Zugang zur Kanalisation und zum Eisernen Thron.',
    'Eine Schmiede im Freien – womöglich von Dammon betrieben.', 'Friedhof der Unterstadt mit mehreren Mausoleen und einer Leichenhalle.',
    'Ein Heilhaus sharranischer Kultisten, oberirdische Fassade ihres Klosters.', 'Haus von Lady Jannath und ihrem Mann, dem Maler Oskar Fevras.',
    'Ein verfluchtes Schiff am Grauen Hafen.', 'Ein heruntergekommenes Haus, Versteck einer Gruppe Hexen-Überlebender.',
    'Ein Herrenhaus am Wasser, Heim von Mystic Carrion.', 'Fabrik für Gortashs Stahlwacht nahe dem Grauen Hafen.',
    'Ein großer magischer Markt unter dem Magier Lorroakan.', 'Ein Gotteshaus im Nordosten der Stadt.', 'Palast von Cazador Szarr und Heim seiner Vampirbrut.',
    'Eine große Taverne mit dem Bug eines alten Schiffs an der Seite.', 'Ein kleines Fest auf der Veranda der Highberrys, ausgerichtet von Cora Highberry.',
    'Hauptquartier der Gesellschaft der Brillanz hoch über den Docks am Grauen Hafen.', 'Ein Tempel unter freiem Himmel für Umberlee, betreut von Wogenherrin Allandra Grey.',
    'Ein großes Kanalnetz unter der Unterstadt.', 'Reste einer alten Stadt in einer riesigen Höhle unter Baldurs Tor.',
    'Wohlhabender Teil von Baldurs Tor, Heimat der Patriarfamilien.', 'Ein kleiner Ausschnitt der Astralsee.', 'Raphaels Heim in den Höllen.',
]
BEREICH = {'Wilderness': 'Wildnis', 'Rosymorn Monastery Trail': 'Pfad zum Kloster Rosenmorg', 'Underdark': 'Unterreich', 'Other planes': 'Andere Ebenen',
           'Shadow-Cursed Lands': 'Schattenverfluchte Lande', 'Rivington': 'Rivington', "Wyrm's Crossing": 'Wyrmfurt', "Baldur's Gate": 'Baldurs Tor',
           'Underground': 'Untergrund', 'Upper City': 'Oberstadt'}

# Begleiter (eigene Kurztexte)
BEGLEITER = {
    'Astarion': ('Akt 1', 'Am Weg westlich des abgestürzten Nautiloiden – er täuscht einen Hilferuf gegen einen Intellektverschlinger vor.', 'Hochelf · Schurke (Arkaner Betrüger) · Scharlatan'),
    'Gale': ('Akt 1', 'Am Strand nahe dem Nautiloiden: eine leuchtende Rune an einem Steinbogen berühren und ihn herausziehen.', 'Mensch · Magier (Hervorrufung) · Weiser'),
    'Karlach': ('Akt 1', 'Östlich der Auferstandenen Straße, nahe dem Flussufer; zuerst die Paladine von Tyr bzw. Zevlors Geschichte hören.', 'Tiefling · Barbarin (Wildes Herz) · Soldatin'),
    "Lae'zel": ('Akt 1', 'Prolog auf dem Nautiloiden; danach in einem Käfig am Rand der Wildnis, den zwei Tieflinge belagern.', 'Githyanki · Kämpferin (Kampfmeisterin) · Soldatin'),
    'Shadowheart': ('Akt 1', 'Prolog: aus der Kapsel auf dem Nautiloiden befreien; danach am Strand nahe dem Absturz.', 'Halbelfe · Klerikerin (Trickserei) · Akolythin'),
    'Wyll': ('Akt 1', 'Am Tor des Smaragdhains bei der Goblin-Attacke; danach im Hain.', 'Mensch · Hexenmeister (Unholder) · Volksheld'),
    'The Dark Urge': ('Ursprung', 'Nur als Spielfigur wählbar – nicht als Begleiter.', 'Drachengeborener · frei wählbare Klasse · Spukgeplagter'),
    'Halsin': ('Akt 1/2', 'Im Goblinlager (Worg-Zwinger) befreien; nach dem Sieg über die Anführer schließt er sich in Akt 2 an.', 'Waldelf · Druide (Kreis des Mondes) · Eremit'),
    'Jaheira': ('Akt 2', 'Im Gasthaus „Letztes Licht“ – nach dem Fluchbrechen über Isobels Rettung bzw. den Angriff auf die Türme.', 'Halbelfe · Druidin (Kreis des Landes) · Soldatin'),
    'Minsc': ('Akt 3', 'In Baldurs Tor (Unterstadt, Kanalisation) nach der Suche um Jaheiras verschwundenen Freund – ihn nicht töten.', 'Mensch · Waldläufer (Jäger) · Volksheld'),
    'Minthara': ('Akt 1/2', 'Nur auf dem „bösen“ Weg (Hain überfallen) oder in Akt 2 im Gefängnis der Türme befreien (nach K.-o. im Akt 1).', 'Drow · Paladin (Rache) · Adelige'),
}
BEGLEITER_EN = {'The Dark Urge': 'Der Dunkle Drang'}

# Permanente Boni (eigene Kurzbeschreibung + Freischaltung)
BONI = {
    "Auntie Ethel's Hair": ('Akt 1', '+1 auf ein Attribut nach Wahl (auch über 20).', 'Tante Ethel in „Save Mayrina“ besiegen und ihren Handel annehmen (oder erzwingen), um sie zu verschonen.'),
    'Awakened': ('Akt 1', 'Alle Illithidenkräfte als Bonusaktion.', 'Im Zaith\'isk der Krankenstation in der Krippe Y\'llek alle drei Rettungswürfe bestehen – mit der eigenen Figur deutlich leichter als mit Lae\'zel. Fehlschläge senken INT, WEI und KON.'),
    "BOOOAL's Benediction": ('Akt 1', 'Vorteil auf Angriffe gegen blutende Ziele.', 'Faulende Bucht: einen Gefährten an BOOOAL opfern – oder Pooldripp die Sichel stehlen und selbst Auserwählter werden. Geht verloren, wenn alle Kuo-Toa sterben.'),
    'Brand of the Absolute': ('Akt 1', 'Nutzen von Absoluten-Ausrüstung und besondere Dialoge mit Anhängern des Absoluten.', 'Im Goblinlager von Priesterin Gut brandmarken lassen; weitere Figuren danach über Hexenmeister Greez.'),
    'Find Familiar: Scratch': ('Akt 1', 'Kratzer als Vertrauten beschwören – findet vergrabene Schätze.', 'Kratzer den Geruch der Figur geben, damit er ins Lager kommt; später mit seinem Ball spielen und den Ball im Inventar tragen.'),
    'Find Familiar: Cheeky Quasit': ('Akt 1', 'Die Quasit Schaufel (oder Korb, oder Gabel) beschwören.', 'Besondere Schriftrolle in einem Sarg im versteckten Teil des Apothekerkellers unter dem verfallenen Dorf. Magier schreiben sie ab, andere Zauberwirker über Dialog.'),
    'Instrument proficiency': ('Akt 1', 'Übung mit Musikinstrumenten – auch für Gold vor Publikum.', 'Im Smaragdhain Alfira beim Lied helfen und eine der Auftreten-Proben bestehen (Barden haben die Übung schon).'),
    "Loviatar's Love": ('Akt 1', '+2 auf Angriffe und Weisheits-Rettungswürfe bei höchstens 30 % TP.', 'Im Zerschmetterten Heiligtum Abdirak gewähren lassen und eine gute Vorstellung liefern. Geht beim Tod der Figur verloren.'),
    'Necromancy of Thay': ('Akt 1', '„Verbotenes Wissen“: +1 auf Weisheits-Rettungswürfe und -proben, dazu „Mit Toten sprechen“.', 'Das Buch im versteckten Bereich des Apothekerkellers unter dem verfallenen Dorf lesen und alle drei Seiten umblättern – die Rettungswürfe müssen nicht gelingen.'),
    'Paid the Price': ('Akt 1', '+1 auf Einschüchtern, aber Nachteil auf Wahrnehmung und gegen Hexen.', 'Im Teehaus am Fluss Tante Ethels Angebot annehmen, den Parasiten zu entfernen.'),
    'Survival Instinct': ('Akt 1', 'Besondere Illithidenkraft „Überlebensinstinkt“ (heilt eine Kreatur).', 'Im Unterreich die Quest „Help Omeluum Investigate the Parasite“ abschließen.'),
    "Volo's Ersatz Eye": ('Akt 1', 'Dauerhaft „Unsichtbares sehen“ (Auge verändert sich).', 'Volo aus dem Goblinlager retten und ihn im Lager das Auge „operieren“ lassen (Kaulquappe erwähnen).'),
    "Arabella's Shadow Entangle": ('Akt 2', 'Untote oder Schattenwesen verstricken.', 'Arabella in „Find Arabella\'s Parents“ vom Schicksal ihrer Eltern erzählen.'),
    'Improved Bardic Inspiration': ('Akt 2', 'Einmal pro langer Rast eine verbesserte Bardeninspiration (W12).', 'Lebt Alfira, ist sie am Ende von Akt 2 in den Türmen des Mondaufgangs – als Barde mit ihr sprechen.'),
    'Githzerai Mind Barrier': ('Akt 2', 'Vorteil auf Intelligenz-Rettungswürfe.', 'Gedankenschinder-Kolonie: den Wachen Geist in die Geistesarchiv-Schnittstelle stecken und den Geist des schlaffhäutigen Kopfs löschen oder verzehren.'),
    'Consumed Shadow Weave': ('Akt 2', 'Zusätzlicher Schatten-Zauberplatz Grad 3 (nur Gale als Ursprungsfigur).', 'Das Schattengewebe aus der Leiche von Gerringothe, Malus oder Thisobald Thorm aufnehmen.'),
    'Potion of Everlasting Vigour': ('Akt 2', 'Stärke +2 (auch über 20, bleibt beim Umskillen).', 'In den Türmen des Mondaufgangs Astarion überzeugen, Araj Oblodra zu beißen.'),
    'Slayer Form': ('Akt 2', 'Einmal pro langer Rast in den Schlächter verwandeln.', 'Nur „Der Dunkle Drang“: in „The Urge“ Isobel, den Partner oder den Gefährten mit der höchsten Zustimmung töten – oder nach Orins Tod Bhaals Auserwählter werden.'),
    'Summon Us': ('Akt 2', 'Den Intellektverschlinger „Uns“ als Vertrauten beschwören.', 'Im Prolog „Uns“ befreien und am Leben halten, später in der Gedankenschinder-Kolonie aus dem Käfig holen.'),
    'Anointed in Splendour': ('Akt 3', '+2 auf alle Rettungswürfe.', 'Im Sturmküsten-Tabernakel einer Gottheit genug Gold opfern (je nach Stufe) – für jede Figur einzeln.'),
    'Partial Ceremorphosis': ('Akt 3', 'Illithidenkräfte der Stufe 3, Fliegen; alle Stufe-1-Kräfte frei.', 'Die astral berührte Kaulquappe des Imperators verzehren.'),
    'Danse Macabre': ('Akt 3', 'Vier Ghule beschwören (Fluch: KON −5, aufhebbar).', 'Den Tharchiate-Kodex (Ende des Tresorrätsels in Ramaziths Turm) lesen, dann die letzte Seite der Nekromantie von Thay und einen Weisheits-Rettungswurf SG 20 bestehen.'),
    "Tasha's Hideous Laughter/Monk's Hideous Laughter": ('Akt 3', 'Einmal pro langer Rast „Tashas fürchterliches Gelächter“.', 'Das empfindungsfähige Amulett aus der Grymschmiede zum Sarg unter dem Tempel der Offenen Hand bringen und den Fluch selbst annehmen.'),
    'Mirror of Loss': ('Akt 3', '+2 auf ein Attribut nach Wahl, optional +1 Charisma.', 'Haus der Trauer: Erinnerungen am Spiegel opfern. Erst bis zu drei Mal für +1 Charisma, dann zu Shar beten (Religion SG 25) und weiter opfern.'),
    'Slayer Knowledge': ('Akt 3', 'Vorteil gegen Fähigkeiten des Schlächters.', 'Volo bei der Stahlwacht-Gießerei retten, im Lager nach dem Schlächter fragen und das Buch lesen.'),
    'Sweet Stone Features': ('Akt 3', '+1W4 auf Angriffe und Rettungswürfe.', 'Im Zirkus der letzten Tage Boney 5000 Gold für eine Statue zahlen – der Abgebildete erhält den Bonus nach einer langen Rast.'),
    'The Tharchiate Codex: Blessing': ('Akt 3', 'Nach jeder langen Rast 20 temporäre TP.', 'Den Tharchiate-Kodex in Ramaziths Turm als Erster lesen.'),
    'Unstable Blood': ('Akt 3', 'Eigenes Blut wird entzündlich und explodiert bei Feuer.', 'In Akt 2 Araj Oblodra Blut geben und ihr in Akt 3 östlich der Errötenden Meerjungfrau erneut helfen.'),
    'Vampire': ('Akt 3', 'Vampirbiss und Knochenkreis-Bonus.', 'Den romantischen Vampirfürsten Astarion aufsteigen lassen und sich selbst verwandeln lassen.'),
    'Vampire Ascendant': ('Akt 3', 'Astarion: Aufgestiegener Biss, Nebelflucht und +1W10 nekrotischer Schaden.', 'Cazador besiegen (höchstens eine Brut töten) und Astarion das Ritual vollenden lassen.'),
}

# Talente (deutscher Name, eigene Kurzbeschreibung)
TALENTE = [
    ('Ability Improvement', 'Attributswerterhöhung', 'Ein Attribut +2 oder zwei Attribute je +1 (max. 20).'),
    ('Actor', 'Schauspieler', 'Charisma +1, Expertise in Täuschen und Auftreten.'),
    ('Alert', 'Wachsam', '+5 Initiative, kann nicht überrascht werden.'),
    ('Athlete', 'Athlet', 'Stärke oder Geschicklichkeit +1, schneller aufstehen, weiter springen.'),
    ('Charger', 'Stürmer', 'Ansturm-Angriff mit Waffe oder Schulterstoß.'),
    ('Crossbow Expert', 'Armbrustexperte', 'Kein Nachteil im Nahkampf, Durchbohrender Schuss stärker.'),
    ('Defensive Duellist', 'Defensiver Duellant', 'Reaktion: RK im Nahkampf mit Finesse-Waffe erhöhen.'),
    ('Dual Wielder', 'Beidhändiger Kämpfer', '+1 RK beim Beidhändigkämpfen, auch nicht-leichte Waffen möglich.'),
    ('Dungeon Delver', 'Höhlenforscher', 'Vorteil gegen Fallen und beim Entdecken verborgener Objekte.'),
    ('Durable', 'Robust', 'Konstitution +1, nach kurzer Rast volle Heilung.'),
    ('Elemental Adept', 'Elementaradept', 'Schadensart wählen: Resistenzen ignorieren, 1er werden zu 2ern.'),
    ('Great Weapon Master', 'Meister der schweren Waffen', '−5 Angriff für +10 Schaden; Bonusangriff nach Kritisch/Kill.'),
    ('Heavily Armoured', 'Schwer gerüstet', 'Stärke +1, Übung mit schwerer Rüstung.'),
    ('Heavy Armour Master', 'Meister der schweren Rüstung', 'Stärke +1, physischer Schaden um 3 verringert.'),
    ('Lightly Armoured', 'Leicht gerüstet', 'Stärke oder Geschicklichkeit +1, Übung mit leichter Rüstung.'),
    ('Lucky', 'Glückspilz', 'Drei Glückspunkte pro langer Rast für Vorteil.'),
    ('Mage Slayer', 'Magierschlächter', 'Vorteil gegen Zauber aus nächster Nähe, Reaktionsangriff auf Zauberwirker.'),
    ('Magic Initiate', 'Magieeingeweihter', 'Zwei Zaubertricks und ein Zauber Grad 1 aus einer Klassenliste.'),
    ('Martial Adept', 'Kampfadept', 'Zwei Kampfmanöver und ein Überlegenheitswürfel.'),
    ('Medium Armour Master', 'Meister der mittelschweren Rüstung', 'Kein Nachteil auf Heimlichkeit, bis +3 Geschicklichkeit auf RK.'),
    ('Mobile', 'Beweglich', '+3 m Bewegung, schwieriges Gelände beim Sprinten egal.'),
    ('Moderately Armoured', 'Mittelschwer gerüstet', 'Stärke oder Geschicklichkeit +1, mittelschwere Rüstung und Schilde.'),
    ('Performer', 'Darsteller', 'Charisma +1, Übung mit Musikinstrumenten.'),
    ('Polearm Master', 'Meister der Stangenwaffen', 'Bonusangriff mit dem Schaftende, Gelegenheitsangriff beim Annähern.'),
    ('Resilient', 'Unverwüstlich', 'Attribut +1 und Übung in dessen Rettungswurf.'),
    ('Ritual Caster', 'Ritualwirker', 'Zwei Ritualzauber erlernen.'),
    ('Savage Attacker', 'Wilder Angreifer', 'Schaden für Nahkampfwaffen zweimal würfeln, höheres Ergebnis zählt.'),
    ('Sentinel', 'Wachposten', 'Gelegenheitsangriffe stoppen Bewegung, Reaktion bei Angriffen auf Verbündete.'),
    ('Sharpshooter', 'Scharfschütze', '−5 Angriff für +10 Schaden mit Fernkampfwaffen, keine Nachteile durch Höhe.'),
    ('Shield Master', 'Schildmeister', 'Schild-Bonus auf Geschicklichkeits-Rettungswürfe, Reaktion gegen Flächenschaden.'),
    ('Skilled', 'Geübt', 'Übung in drei Fertigkeiten.'),
    ('Spell Sniper', 'Zauberscharfschütze', 'Ein Zaubertrick, kritische Treffer bei 19–20 mit Zaubern.'),
    ('Tavern Brawler', 'Kneipenschläger', 'Stärke oder Konstitution +1, Stärke doppelt bei waffenlosen und Wurfangriffen.'),
    ('Tough', 'Zäh', '+2 TP pro Stufe.'),
    ('War Caster', 'Kriegszauberer', 'Vorteil auf Konzentration, Reaktion mit „Schockgriff“.'),
    ('Weapon Master', 'Waffenmeister', 'Stärke oder Geschicklichkeit +1, Übung mit vier Waffenarten.'),
]

# ---------------- Build-Planer ----------------
ATTR = ['STÄ', 'GES', 'KON', 'INT', 'WEI', 'CHA']
FERT = [['Akrobatik', 1], ['Athletik', 0], ['Arkane Kunde', 3], ['Auftreten', 5], ['Einschüchtern', 5], ['Fingerfertigkeit', 1],
        ['Geschichte', 3], ['Heilkunde', 4], ['Heimlichkeit', 1], ['Mit Tieren umgehen', 4], ['Motiv erkennen', 4], ['Nachforschungen', 3],
        ['Naturkunde', 3], ['Religion', 3], ['Täuschen', 5], ['Überlebenskunst', 4], ['Überzeugen', 5], ['Wahrnehmung', 4]]
# id, Name, TW, Rettungswürfe(Indizes), Hauptattribut, Zauber-Attr, Talent-Stufen, Unterklassen-Stufe, Unterklassen, Fertigkeitswahl, Kurztext
KLASSEN = [
    ['barbar', 'Barbar', 12, [0, 2], 'STÄ', None, [4, 8, 12], 3, ['Berserker', 'Wildes Herz', 'Wilde Magie', 'Riese'], 2, 'Kaum zu stoppende Nahkämpfer mit Kampfrausch.'],
    ['barde', 'Barde', 8, [1, 5], 'CHA', 5, [4, 8, 12], 3, ['Kolleg des Wissens', 'Kolleg der Tapferkeit', 'Kolleg der Schwerter', 'Kolleg des Glanzes'], 3, 'Vielseitige Unterstützer mit Inspiration und Magie.'],
    ['kleriker', 'Kleriker', 8, [4, 5], 'WEI', 4, [4, 8, 12], 1, ['Leben', 'Licht', 'Trickserei', 'Wissen', 'Natur', 'Sturm', 'Krieg', 'Tod'], 2, 'Göttliche Heiler und Kämpfer – Domäne ab Stufe 1.'],
    ['druide', 'Druide', 8, [3, 4], 'WEI', 4, [4, 8, 12], 2, ['Kreis des Landes', 'Kreis des Mondes', 'Kreis der Sporen', 'Kreis der Sterne'], 2, 'Naturmagie und Tiergestalt.'],
    ['kaempfer', 'Kämpfer', 10, [0, 2], 'STÄ/GES', None, [4, 6, 8, 12], 3, ['Kampfmeister', 'Champion', 'Eldritch-Ritter', 'Arkaner Bogenschütze'], 2, 'Waffenexperten mit den meisten Talenten.'],
    ['moench', 'Mönch', 8, [0, 1], 'GES/WEI', None, [4, 8, 12], 3, ['Weg der offenen Hand', 'Weg der vier Elemente', 'Weg des Schattens', 'Weg des betrunkenen Meisters'], 2, 'Waffenlose Kämpfer mit Ki-Punkten.'],
    ['paladin', 'Paladin', 10, [4, 5], 'STÄ/CHA', 5, [4, 8, 12], 1, ['Eid der Hingabe', 'Eid der Alten', 'Eid der Rache', 'Eidbrecher', 'Eid der Krone'], 2, 'Heilige Krieger mit göttlichem Niederstrecken.'],
    ['waldlaeufer', 'Waldläufer', 10, [0, 1], 'GES/WEI', 4, [4, 8, 12], 3, ['Jäger', 'Tiermeister', 'Düsterpirscher', 'Schwarmhüter'], 3, 'Fernkämpfer und Fährtenleser.'],
    ['schurke', 'Schurke', 8, [1, 3], 'GES', None, [4, 8, 10, 12], 3, ['Dieb', 'Arkaner Betrüger', 'Assassine', 'Klingenschwinger'], 4, 'Hinterhältiger Angriff und viele Fertigkeiten.'],
    ['zauberer', 'Zauberer', 6, [2, 5], 'CHA', 5, [4, 8, 12], 1, ['Wilde Magie', 'Drakonische Blutlinie', 'Sturmzauberei', 'Schattenmagie'], 2, 'Angeborene Magie mit Metamagie.'],
    ['hexenmeister', 'Hexenmeister', 8, [4, 5], 'CHA', 5, [4, 8, 12], 1, ['Unholder', 'Großer Alter', 'Erzfee', 'Fluchklinge'], 2, 'Paktmagie mit Schauerlicher Explosion.'],
    ['magier', 'Magier', 6, [3, 4], 'INT', 3, [4, 8, 12], 2, ['Bannmagie', 'Beschwörung', 'Erkenntnismagie', 'Verzauberung', 'Hervorrufung', 'Nekromantie', 'Illusion', 'Verwandlung', 'Klingensang'], 2, 'Größte Zauberauswahl, lernt aus Schriftrollen.'],
]
VOELKER = [
    ['Mensch', ['Mensch'], 9, 'Übung mit Speeren, Piken, Hellebarden, Glefen, leichter Rüstung und Schilden; +50 % Tragkraft.'],
    ['Elf', ['Hochelf', 'Waldelf'], 9, 'Dunkelsicht, Feenblut (Vorteil gegen Bezauberung), Wahrnehmung. Hochelf: Zaubertrick; Waldelf: +1,5 m Bewegung, Heimlichkeit.'],
    ['Drow', ['Lolth-geweihter Drow', 'Seldarine-Drow'], 9, 'Überlegene Dunkelsicht, Feenblut, Feenfeuer und Dunkelheit (ab Stufe 3/5).'],
    ['Halbelf', ['Hochhalbelf', 'Waldhalbelf', 'Drow-Halbelf'], 9, 'Dunkelsicht, Feenblut, Übung mit Waffen der Elfen bzw. Zusatzzauber.'],
    ['Halbork', ['Halbork'], 9, 'Dunkelsicht, Unerbittliche Ausdauer (einmal bei 1 TP bleiben), Wilde Angriffe (stärkere Kritische Treffer).'],
    ['Halbling', ['Leichtfuß-Halbling', 'Robuster Halbling'], 7.5, 'Glück (1er neu würfeln), Tapferkeit; Leichtfuß: Heimlichkeit; Robust: Giftresistenz.'],
    ['Zwerg', ['Goldzwerg', 'Schildzwerg', 'Duergar'], 7.5, 'Dunkelsicht, Zwergische Widerstandskraft (Gift). Gold: +1 TP/Stufe; Schild: mittelschwere Rüstung; Duergar: Vergrößern/Unsichtbarkeit.'],
    ['Gnom', ['Felsgnom', 'Waldgnom', 'Tiefengnom'], 7.5, 'Dunkelsicht, Gnomische List (Vorteil gegen Magie auf INT/WEI/CHA).'],
    ['Tiefling', ['Asmodeus-Tiefling', 'Mephistopheles-Tiefling', 'Zariel-Tiefling'], 9, 'Dunkelsicht, Feuerresistenz, angeborene Zauber je Höllenfürst.'],
    ['Drachengeborener', ['Schwarz', 'Blau', 'Messing', 'Bronze', 'Kupfer', 'Gold', 'Grün', 'Rot', 'Silber', 'Weiß'], 9, 'Odemwaffe und Resistenz je nach Drachenblut.'],
    ['Githyanki', ['Githyanki'], 9, 'Astrales Wissen, Sprung über große Distanzen, Übung mit Kurz-, Lang- und Zweihandschwertern.'],
]
HINTERGRUENDE = [
    ['Akolyth', ['Motiv erkennen', 'Religion']], ['Scharlatan', ['Täuschen', 'Fingerfertigkeit']], ['Krimineller', ['Täuschen', 'Heimlichkeit']],
    ['Unterhaltungskünstler', ['Akrobatik', 'Auftreten']], ['Volksheld', ['Mit Tieren umgehen', 'Überlebenskunst']], ['Gildenhandwerker', ['Motiv erkennen', 'Überzeugen']],
    ['Adeliger', ['Geschichte', 'Überzeugen']], ['Außenseiter', ['Athletik', 'Überlebenskunst']], ['Weiser', ['Arkane Kunde', 'Geschichte']],
    ['Soldat', ['Athletik', 'Einschüchtern']], ['Straßenkind', ['Fingerfertigkeit', 'Heimlichkeit']], ['Spukgeplagter (Dunkler Drang)', ['Einschüchtern', 'Heilkunde']],
]
