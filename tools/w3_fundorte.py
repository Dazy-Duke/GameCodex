"""Fundorte der Gwint-Karten (The Witcher 3) → content/witcher3/gwint/fundorte.json
Quelle der Fundortdaten: Witcher Wiki (witcher.fandom.com, CC BY-SA 3.0) über gwentcards.github.io /
MutaiT/gwent-collection (src/data/cards.json). Übersetzung und Zuordnung zu den Kartenmarkern: eigene.
Copyright (c) 2026 by: Sascha Pick
"""
import json, re, sys, pathlib
B = pathlib.Path(__file__).resolve().parent.parent / 'content' / 'witcher3'
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/ext/gwent-collection/src/data/cards.json'

ART = {'Buy from Trader': 'Kaufen', 'Win from NPC': 'Im Gwint gewinnen', 'Win From NPC': 'Im Gwint gewinnen', 'Base Deck': 'Startdeck',
       'Gwent Quest': 'Gwint-Quest', 'Secondary Quest': 'Nebenquest', 'Gwent Quest OR Loot': 'Gwint-Quest oder Fundstück',
       'Secondary Quest OR Loot': 'Nebenquest oder Fundstück', 'Win from Gwent Teacher': 'Vom Gwint-Lehrer gewinnen', 'Loot': 'Fundstück',
       'Win from NPC OR Loot': 'Im Gwint gewinnen oder Fundstück'}

# Englischer Fundort-Text → (deutscher Text, [Marker-IDs der interaktiven Karte])
T = {
 "Ard Skellig, Kaer Trolde Harbor, New Port Inn, Innkeeper OR Included at start of game": ("Im Startdeck enthalten – sonst Wirt im Gasthaus „Zum Neuen Hafen“, Hafen von Kaer Trolde (Ard Skellig)", ['skellige:innkeep:5:0']),
 "A Dangerous Game, Golden Sturgeon Tavern, Ravvy OR Prison Warden body during The Great Escape": ("Quest „Ein gefährliches Spiel“: Ravvy in der Taverne „Zum Goldenen Stör“ (Novigrad) – oder bei der Leiche des Gefängniswärters während „Die große Flucht“", ['velen:innkeep:0:0']),
 "A Dangerous Game, Hierarch Square, Caesar Bilzen's house OR Prison Warden body during The Great Escape": ("Quest „Ein gefährliches Spiel“: Haus von Caesar Bilzen am Hierarchenplatz (Novigrad) – oder bei der Leiche des Gefängniswärters während „Die große Flucht“", []),
 "A Dangerous Game, Zed's home OR Prison Warden body during The Great Escape": ("Quest „Ein gefährliches Spiel“: Zeds Wohnung (Novigrad) – oder bei der Leiche des Gefängniswärters während „Die große Flucht“", []),
 "Golden Sturgeon, Innkeeper": ("Wirt der Taverne „Zum Goldenen Stör“, Hierarchenplatz (Novigrad)", ['velen:innkeep:0:0']),
 "Gwent: Big City Players, Bathhouse, Sigismund Dijkstra OR automatically received if he dies": ("Gwint-Quest „Großstadt-Spieler“: Sigismund Dijkstra im Badehaus (Novigrad) – oder automatisch, falls er stirbt", []),
 "Gwent: Big City Players, Hierarch Square, Bank of Vivaldi, Vimme Vivaldi": ("Gwint-Quest „Großstadt-Spieler“: Vimme Vivaldi in der Bank am Hierarchenplatz (Novigrad)", ['velen:shopkeeper:3:0']),
 "Gwent: Big City Players, Passiflora, Marquise Serenity": ("Gwint-Quest „Großstadt-Spieler“: Marquise Serenity im Passiflora (Novigrad)", ['velen:brothel:1:0']),
 "Gwent: Big City Players, reward for completing the quest": ("Belohnung für den Abschluss der Gwint-Quest „Großstadt-Spieler“ (Novigrad)", []),
 "Gwent: Old Pals OR Gwent: Play Thaler, The Seven Cats Inn, Thaler OR Seven Cats Inn, top of a crate at the end of the side dining hall (no objective, use witcher senses)": ("Gwint-Quest „Alte Freunde“ bzw. „Spiel gegen Thaler“: Thaler im Gasthaus „Zu den Sieben Katzen“ – oder dort auf einer Kiste am Ende des Nebenspeisesaals (Hexersinne)", ['velen:innkeep:4:0']),
 "Gwent: Old Pals, Rosemary and Thyme, Zoltan": ("Gwint-Quest „Alte Freunde“: Zoltan im „Rosmarin und Thymian“ (Novigrad)", ['velen:innkeep:3:0']),
 "Gwent: Old Pals, The Nowhere Inn OR at Kaer Morhen, Lambert OR find at Kaer Morhen (has objective)": ("Gwint-Quest „Alte Freunde“: Lambert im Gasthaus „Nirgendwo“ (Novigrad) – oder in Kaer Morhen (gegen Lambert bzw. als Fundstück)", ['velen:innkeep:2:0']),
 "Gwent: Playing Innkeeps, Kingfisher Inn, Olivier OR Kingfisher Inn, room next to the bar (has objective)": ("Gwint-Quest „Gwint gegen Wirte“: Olivier im „Eisvogel“ (Novigrad) – oder im Raum neben der Theke", ['velen:innkeep:5:0']),
 "High Stakes, Passiflora, Bernard Tulle": ("Gwint-Turnier „Hoher Einsatz“ im Passiflora: Bernard Tulle – verpassbar!", ['velen:brothel:1:0']),
 "High Stakes, Passiflora, Count Tybalt": ("Gwint-Turnier „Hoher Einsatz“ im Passiflora: Graf Tybalt – verpassbar!", ['velen:brothel:1:0']),
 "High Stakes, Passiflora, Finneas": ("Gwint-Turnier „Hoher Einsatz“ im Passiflora: Finneas – verpassbar!", ['velen:brothel:1:0']),
 "High Stakes, Passiflora, Sasha": ("Gwint-Turnier „Hoher Einsatz“ im Passiflora: Sasha – verpassbar!", ['velen:brothel:1:0']),
 "Kingfisher Inn, Olivier OR Innkeep": ("Olivier, Wirt im „Eisvogel“, Hierarchenplatz (Novigrad)", ['velen:innkeep:5:0']),
 "Passiflora, Marquise Serenity": ("Marquise Serenity im Passiflora (Novigrad)", ['velen:brothel:1:0']),
 "Passiflora, Marquise Serenity (note: card could be missing)": ("Marquise Serenity im Passiflora (Novigrad) – Karte fehlt manchmal im Angebot", ['velen:brothel:1:0']),
 "Brunwich, Barn, Top floor": ("Brunwich: im oberen Stockwerk der Scheune (Hearts of Stone)", []),
 "Upper Mill, Dulla kh'Amanni": ("Obermühle: Dulla kh'Amanni (Hearts of Stone)", []),
 "Cunny of the Goose, Innkeeper": ("Wirt im „Zur Gänsemöse“ (Novigrad, Grassy Knoll)", ['velen:innkeep:6:0']),
 "Gwent: Big City Players, Novigrad Forest Camp, Scoia'Tael merchant": ("Gwint-Quest „Großstadt-Spieler“: Scoia'tael-Händler im Waldlager bei Novigrad", []),
 "A Matter of Life and Death, Vegelbud Estate, Gomo Seeling (second round)": ("Quest „Eine Frage von Leben und Tod“ (Maskenball, Anwesen Vegelbud): Gomo Seeling – zweite Runde, verpassbar!", []),
 "A Matter of Life and Death, Vegelbud Estate, Marius Florin (final round)": ("Quest „Eine Frage von Leben und Tod“ (Anwesen Vegelbud): Marius Florin – Finalrunde, verpassbar!", []),
 "A Matter of Life and Death, Vegelbud Estate, Vladimir de Cret (first round)": ("Quest „Eine Frage von Leben und Tod“ (Anwesen Vegelbud): Vladimir de Cret – erste Runde, verpassbar!", []),
 "Circus Camp near Carsten, Merchant": ("Händler im Zirkuslager bei Carsten (Hearts of Stone)", []),
 "Gwent: Old Pals, Temerian Resistance Camp, Vernon Roche OR box located at Roche's hideout (has objective)": ("Gwint-Quest „Alte Freunde“: Vernon Roche im Lager des temerischen Widerstands – oder in einer Kiste in Roches Versteck", []),
 "Seven Cats Inn, Innkeeper": ("Wirt im Gasthaus „Zu den Sieben Katzen“", ['velen:innkeep:4:0']),
 "Seven Cats Inn, Innkeeper (note: card could be missing)": ("Wirt im Gasthaus „Zu den Sieben Katzen“ – Karte fehlt manchmal im Angebot", ['velen:innkeep:4:0']),
 "Gwent: Playing Innkeeps, Oxenfurt, The Alchemy Inn, Stjepan": ("Gwint-Quest „Gwint gegen Wirte“: Stjepan im Gasthaus „Zur Alchemie“ (Oxenfurt)", ['velen:innkeep:7:0']),
 "Olgierd von Everec OR on the table in The Alchemy inn": ("Gegen Olgierd von Everec gewinnen – oder auf dem Tisch im Gasthaus „Zur Alchemie“ (Oxenfurt, Hearts of Stone)", ['velen:innkeep:7:0']),
 "Open Sesame!, Borsodi Brothers' Auction House, Robert Hilbert": ("Quest „Sesam, öffne dich!“: Robert Hilbert im Auktionshaus der Borsodys (Oxenfurt, Hearts of Stone) – verpassbar!", []),
 "Open Sesame!, Borsodi Brothers' Auction House, Robert Hilber": ("Quest „Sesam, öffne dich!“: Robert Hilbert im Auktionshaus der Borsodys (Oxenfurt, Hearts of Stone) – verpassbar!", []),
 "Oxenfurt, The Alchemy Inn, Stjepan": ("Stjepan, Wirt im Gasthaus „Zur Alchemie“ (Oxenfurt)", ['velen:innkeep:7:0']),
 "Oxenfurt, The Alchemy Inn, Stjepan OR Randomly earned": ("Stjepan im Gasthaus „Zur Alchemie“ (Oxenfurt) – oder zufällig bei einem Gwint-Spieler", ['velen:innkeep:7:0']),
 "Shani OR second floor of Shani's Clinic in Oxenfurt": ("Gegen Shani gewinnen – oder im ersten Stock von Shanis Praxis in Oxenfurt (Hearts of Stone)", []),
 "Vizima Palace Couryard, Nilfgaardian Nobleman": ("Nilfgaardischer Adliger im Hof des Palasts von Wyzima – nur zu Beginn, verpassbar!", []),
 "An Skellig, Urialla Village, Innkeeper": ("Wirt im Hafengasthaus Urialla (An Skellig)", ['skellige:innkeep:2:0']),
 "An Skellig, Urialla Village, Innkeeper (note: card could be missing)": ("Wirt im Hafengasthaus Urialla (An Skellig) – Karte fehlt manchmal im Angebot", ['skellige:innkeep:2:0']),
 "Ard Skellig, Arinbjorn, Innkeeper": ("Wirt im Gasthaus Arinbjorn (Ard Skellig)", ['skellige:innkeep:4:0']),
 "Ard Skellig, Kaer Trolde Harbor, New Port Inn, Innkeeper": ("Wirt im Gasthaus „Zum Neuen Hafen“, Hafen von Kaer Trolde (Ard Skellig)", ['skellige:innkeep:5:0']),
 "Ard Skellig, Kaer Trolde Harbor, New Port Inn, Innkeeper (can appear a 2nd time after inventory refresh)": ("Wirt im Gasthaus „Zum Neuen Hafen“, Hafen von Kaer Trolde – kann nach Auffüllen des Angebots ein zweites Mal erscheinen", ['skellige:innkeep:5:0']),
 "Faroe, Harviken tavern, Innkeeper": ("Wirt im Gasthaus Harviken (Faroe)", ['skellige:innkeep:0:0']),
 "Following the Thread, Faroe, Trottheim, loot Hammonds corpse": ("Quest „Dem Faden folgen“: bei Hammonds Leiche in Trottheim (Faroe)", []),
 "Gwent: Skellige Style, Ard Skellig, Gedyneith, Ermion": ("Gwint-Quest „Gwint auf Skellige-Art“: Ermion in Gedyneith (Ard Skellig)", ['skellige:alchemy:2:0']),
 "Gwent: Skellige Style, Ard Skellig, Gedyneith, Gremist": ("Gwint-Quest „Gwint auf Skellige-Art“: Gremist in Gedyneith (Ard Skellig)", ['skellige:alchemy:2:0']),
 "Gwent: Skellige Style, Ard Skellig, Kaer Muire, Jarl Madman Lugos OR search Lugos' room (has objective)": ("Gwint-Quest „Gwint auf Skellige-Art“: Jarl Lugos der Irre in Kaer Muire – oder in Lugos' Zimmer", ['skellige:armourer:2:0']),
 "Gwent: Skellige Style, Ard Skellig, Kaer Trolde Harbor, Sjusta the Tailor": ("Gwint-Quest „Gwint auf Skellige-Art“: Schneider Sjusta im Hafen von Kaer Trolde", ['skellige:shopkeeper:14:0']),
 "Gwent: Skellige Style, Ard Skellig, Kaer Trolde, Crach an Craite OR automatically received (if not played before On Thin Ice starts)": ("Gwint-Quest „Gwint auf Skellige-Art“: Crach an Craite in Kaer Trolde – oder automatisch, falls vor „Auf dünnem Eis“ nicht gespielt", ['skellige:armourer:3:0']),
 "Gwent: Skellige Style, reward for completing the quest": ("Belohnung für den Abschluss der Gwint-Quest „Gwint auf Skellige-Art“", []),
 "Shock Therapy, Ard Skellig, Gedyneith": ("Quest „Schocktherapie“: in Gedyneith (Ard Skellig)", ['skellige:alchemy:2:0']),
 "Spikeroog, Svorlag, Innkeeper": ("Wirt im Gasthaus Svorlag (Spikeroog)", ['skellige:innkeep:3:0']),
 "Beauclair Port, Butcher": ("Metzger am Hafen von Beauclair (Blood and Wine)", ['toussaint:gwent:0:10']),
 "Beauclair Port, The Belles of Beauclair, Madame Isabelle": ("Madame Isabelle in „Die Glocken von Beauclair“ (Blood and Wine)", ['toussaint:innkeep:7:0']),
 "Beauclair, Ducal Camerlengo": ("Herzoglicher Kämmerer in Beauclair (Blood and Wine)", []),
 "Beauclair, Hauteville, Dupont & Sons, Merchant": ("Händler bei „Dupont & Söhne“, Hauteville (Beauclair, Blood and Wine)", []),
 "Beauclair, Hauteville, Herb Store, Herbalist": ("Kräuterkundige im Kräuterladen, Hauteville (Beauclair, Blood and Wine)", []),
 "Beauclair, Hauteville, Perfumery, Merchant": ("Händler in der Parfümerie, Hauteville (Beauclair, Blood and Wine)", []),
 "Beauclair, Tailor's Workshop, Pierre": ("Pierre in der Schneiderwerkstatt (Beauclair, Blood and Wine)", []),
 "Beauclair, The Adder and Jewels Winery, Sommelier": ("Sommelier im Weingut „Natter und Juwelen“ (Beauclair, Blood and Wine)", []),
 "Castel Ravello Vineyard, Herbalist": ("Kräuterkundige im Weingut Castel Ravello (Blood and Wine)", ['toussaint:herbalist:0:0']),
 "Francollarts, Armorer": ("Rüstungsschmied in Francollarts (Blood and Wine)", ['toussaint:armourer:0:0']),
 "Francollarts, Innkeep": ("Wirt in Francollarts (Blood and Wine)", ['toussaint:innkeep:3:0']),
 "The Barrel and Bung Inn, Innkeep": ("Wirt im Gasthaus „Fass und Zapfen“ (Blood and Wine)", ['toussaint:innkeep:5:0']),
 "The Cockatrice Inn, Innkeep": ("Wirt im Gasthaus „Zum Gorgo“ (Blood and Wine)", ['toussaint:innkeep:0:0']),
 "The Pheasantry, Innkeep": ("Wirt in „Die Fasanerie“ (Blood and Wine)", ['toussaint:innkeep:2:0']),
 "Tourney Grounds, Armorer": ("Rüstungsschmied am Turnierplatz (Blood and Wine)", ['toussaint:armourer:0:1']),
 "Tourney Grounds, Barber": ("Barbier am Turnierplatz (Blood and Wine)", ['toussaint:barber:0:0']),
 "Tourney Grounds, Blacksmith": ("Schmied am Turnierplatz (Blood and Wine)", ['toussaint:blacksmith:0:1']),
 "Tourney Grounds, Innkeep": ("Wirt am Turnierplatz (Blood and Wine)", ['toussaint:innkeep:1:0']),
 "Claywich Village, Trader (first rescue at persons in distress marker on the large island to the east of Oreton)": ("Händler in Claywich – vorher die Person in Not auf der großen Insel östlich von Oreton retten", ['velen:shopkeeper:35:0']),
 "Crow's Perch, Quartermaster's Baron's Store": ("Quartiermeister auf Krähenfels (Velen)", ['velen:shopkeeper:32:0']),
 "Crow's Perch, Quartermaster's Baron's Store (can appear a 2nd time after inventory refresh)": ("Quartiermeister auf Krähenfels – kann nach Auffüllen des Angebots ein zweites Mal erscheinen", ['velen:shopkeeper:32:0']),
 "Crow's Perch, Trader": ("Händler auf Krähenfels (Velen)", ['velen:shopkeeper:29:0']),
 "Gwent: Playing Innkeeps, Inn at the Crossroads, Innkeeper": ("Gwint-Quest „Gwint gegen Wirte“: Wirt im Gasthaus am Kreuzweg (Velen)", ['velen:innkeep:8:0']),
 "Gwent: Velen Players, Benek, Old Sage": ("Gwint-Quest „Gwint-Spieler in Velen“: der alte Weise in Benek", []),
 "Gwent: Velen Players, Crow's Perch, Phillip Strenger (Bloody Baron) OR search Baron's office (has objective)": ("Gwint-Quest „Gwint-Spieler in Velen“: der Blutige Baron auf Krähenfels – oder in seinem Arbeitszimmer", ['velen:gwent:35:0']),
 "Gwent: Velen Players, Midcopse, Haddy": ("Gwint-Quest „Gwint-Spieler in Velen“: Haddy in Mittelhain", ['velen:shopkeeper:30:0']),
 "Gwent: Velen Players, Oreton, Boatwright": ("Gwint-Quest „Gwint-Spieler in Velen“: Bootsbauer in Oreton", ['velen:shopkeeper:34:0']),
 "Gwent: Velen Players, reward for completing the quest": ("Belohnung für den Abschluss der Gwint-Quest „Gwint-Spieler in Velen“", []),
 "Inn at the Crossroads, Innkeeper": ("Wirt im Gasthaus am Kreuzweg (Velen)", ['velen:innkeep:8:0']),
 "Inn at the Crossroads, Innkeeper (can appear a 2nd time after inventory refresh)": ("Wirt im Gasthaus am Kreuzweg – kann nach Auffüllen des Angebots ein zweites Mal erscheinen", ['velen:innkeep:8:0']),
 "Lindenvale, Merchant": ("Händler in Lindental (Velen)", ['velen:shopkeeper:41:0']),
 "Midcopse, Shopkeeper": ("Händler in Mittelhain (Velen)", ['velen:shopkeeper:30:0']),
 "White Orchard Tavern, Aldert Geert OR found under the Hanged Man's Tree after prologue": ("Gwint-Lehrer Aldert Geert im Gasthaus Weißgarten – oder nach dem Prolog unter dem Galgenbaum", ['white_orchard:innkeep:0:0']),
 "White Orchard Tavern, Innkeeperess (or Trader outside after prologue)": ("Wirtin im Gasthaus Weißgarten (nach dem Prolog: Händler davor)", ['white_orchard:innkeep:0:0', 'white_orchard:shopkeeper:0:0']),
 "White Orchard Tavern, Innkeeperess (or Trader outside)": ("Wirtin im Gasthaus Weißgarten (oder Händler davor)", ['white_orchard:innkeep:0:0', 'white_orchard:shopkeeper:0:0']),
 "Included at start of game": ("Im Startdeck enthalten", []),
 "Included at start of game OR Randomly earned": ("Im Startdeck enthalten – sonst zufällig bei einem Gwint-Spieler gewinnbar", []),
 "Included at start of game (bug: sometimes you start with just one)": ("Im Startdeck enthalten (Fehler im Spiel: manchmal startet man nur mit einer Kopie)", []),
 "Included at start of game OR Kaer Trolde Harbor, New Port Inn, Innkeeper": ("Im Startdeck enthalten – sonst Wirt im Gasthaus „Zum Neuen Hafen“, Hafen von Kaer Trolde", ['skellige:innkeep:5:0']),
 "Randomly earned": ("Zufällig bei einem Gwint-Spieler gewinnbar – siehe Gwint-Spieler auf der Karte", []),
 "Received from Count Monnier": ("Skellige-Deck von Graf Monnier (Blood and Wine, Quest „Gwint: Die Kunst des Spiels“)", []),
}
DLC = {  # deutsche Karten-ID → englischer Name (Witcher Wiki)
 'HOS-01-1': 'Eredin Bréacc Glas: The Treacherous', 'HOS-02-1': 'Foltest: Son of Medell', 'HOS-03-1': 'Emhyr var Emreis: Invader of the North',
 'HOS-04-1': 'Francesca Findabair: Hope of the Aen Seidhe', 'HOS-05-1': 'Toad', 'HOS-06-1': 'Schirrú', 'HOS-07-1': 'Olgierd von Everec',
 'HOS-08-1': "Gaunter O'Dimm", 'HOS-09-1': "Gaunter O'Dimm: Darkness", 'HOS-10-1': 'Cow',
 'SKE-01-1': 'Crach an Craite', 'SKE-02-1': 'King Bran', 'SKE-03-1': 'Skellige Storm', 'SKE-04-1': 'Mardroeme', 'SKE-05-1': 'Olaf', 'SKE-06-1': 'Hjalmar',
 'SKE-07-1': 'Cerys', 'SKE-09-1': 'Madman Lugos', 'SKE-10-1': 'Blueboy Lugos', 'SKE-11-1': 'Clan an Craite Warrior', 'SKE-12-1': 'War Longship',
 'SKE-13-1': 'Clan Brokvar Archer', 'SKE-14-1': 'Clan Dimun Pirate', 'SKE-15-1': 'Holger Blackhand', 'SKE-16-1': 'Donar an Hindar', 'SKE-17-1': 'Udalryk',
 'SKE-18-1': 'Svanrige', 'SKE-19-1': 'Berserker', 'SKE-21-1': 'Clan Tordarroch Armorsmith', 'SKE-22-1': 'Clan Heymaey Skald', 'SKE-23-1': 'Light Longship',
 'SKE-24-1': 'Clan Drummond Shield Maiden', 'SKE-24-2': 'Clan Drummond Shield Maiden', 'SKE-24-3': 'Clan Drummond Shield Maiden',
 'SKE-25-1': 'Draig Bon-Dhu', 'SKE-26-1': 'Birna Bran', 'SKE-27-1': 'Young Berserker', 'SKE-29-1': 'Kambi', 'SKE-30-1': 'Hemdall',
 'HOS-11-1': None, 'SKE-08-1': 'Ermion', 'SKE-20-1': None, 'SKE-28-1': None,
}
def n(s): return re.sub(r'[^a-z0-9]', '', s.lower().translate(str.maketrans('éëáíúóö', 'eeaiuoo')))
cards = json.load(open(SRC))['cards']
idx = {}
for c in cards:
    m = re.match(r'(.*?) \((\d+) of (\d+)\)$', c['name'])
    base, i = (m.group(1), int(m.group(2))) if m else (c['name'], 1)
    idx.setdefault(n(base), {})[i] = c
alias = {'avallach': "avallac'h", 'isengrimfaolitarna': 'isengrimfaoiltiarna'}
karten = json.load(open(B / 'gwint' / 'karten.json'))['karten']
out, fehlt, uebersetzt = {}, [], set()
for k in karten:
    en = DLC.get(k['id'], k['name_en']) if k['dlc'] else k['name_en']
    if not en:
        continue
    key = n(en); key = n(alias.get(key, en)) if key in alias else key
    var = idx.get(key)
    if not var and key == 'avallach':
        var = idx.get(n("Avallac'h"))
    if not var:
        fehlt.append((k['id'], en)); continue
    # DLC-Motive fassen mehrere Kopien zusammen → alle Quellen zeigen
    quellen = [var[i] for i in sorted(var)] if (k['dlc'] and len(var) > 1) else [var.get(k['kopie']) or var[sorted(var)[-1]]]
    eintraege = []
    for c in quellen:
        text, mk = T.get(c['details'], (None, []))
        if text is None:
            fehlt.append((k['id'], c['details'])); text = c['details']
        eintraege.append({'art': ART.get(c['type'], c['type']), 'text': text, 'marker': mk, 'zufall': c['territory'] == 'Random',
                          'start': c['type'] == 'Base Deck' and c['details'].startswith('Included'), 'gebiet': c['territory']})
    out[k['id']] = eintraege
(B / 'gwint' / 'fundorte.json').write_text(json.dumps({'quelle': 'Witcher Wiki (witcher.fandom.com, CC BY-SA 3.0) via gwentcards.github.io; Übersetzung und Kartenzuordnung: GameCodex',
                                                     'fundorte': out}, ensure_ascii=False, indent=1), 'utf-8')
mit = sum(1 for v in out.values() if any(e['marker'] for e in v))
print(len(out), 'Karten mit Fundort,', mit, 'mit Kartenmarker; fehlend:', fehlt)
