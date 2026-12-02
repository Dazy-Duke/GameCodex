"""Dragon Age: Origins – deutsche Übersetzungen für Geschenke (Fundorte) und Unique-Ausrüstung (Fundorte, Boni).

Rohdaten: Dragon-Age-Wiki (dragonage.fandom.com, CC BY-SA) aus der SiteForge-Kopie → dao_geschenke_raw.json / dao_unique_raw.json.
Copyright (c) 2026 by: Sascha Pick
"""
import re

GEFAEHRTE = {'Gifts for Alistair': 'Alistair', 'Gifts for Dog': 'Hund', 'Gifts for Leliana': 'Leliana', 'Gifts for Morrigan': 'Morrigan', 'Gifts for Oghren': 'Oghren',
             'Gifts for Shale': 'Shale (DLC „In Stein gefangen“)', 'Gifts for Sten': 'Sten', 'Gifts for Wynne': 'Wynne', 'Gifts for Zevran': 'Zevran',
             'Gifts for Secret Companion': 'Geheimer Gefährte (Loghain)'}

ORT = {
    '': 'Fundort im Wiki nicht angegeben (Wildblume, u. a. in der Wildnis).',
    'Acquired from the Idle Dwarf in Dust Town. It can be gifted to Leliana.': 'Vom untätigen Zwerg in der Staubstadt (Orzammar).',
    'Found by Dog': 'Findet der Hund (nach einem Geschenk an ihn mit ihm sprechen).', 'Found by Dog.': 'Findet der Hund (nach einem Geschenk an ihn mit ihm sprechen).',
    "Found in Dwyn 's chest at his home in Redcliffe Village.": 'In Dwyns Truhe in seinem Haus im Dorf Redcliffe.',
    'Found in a crate in Lothering.': 'In einer Kiste in Lothering.', 'Found in the Orzammar Commons.': 'Im Gemeinviertel von Orzammar.',
    'Found in the Ruined Temple.': 'Im verfallenen Tempel.', 'Found in the Templar Quarters.': 'In den Templerquartieren (Turm des Zirkels).',
    'Located: Aeducan Thaig': 'Aeducan-Thaig', 'Located: Alimar': 'Bei Alimar (Orzammar, Staubstadt) – kaufen', 'Located: Anvil of the Void': 'Amboss der Leere',
    "Located: Arl of Denerim's Estate - Interior": 'Anwesen des Arls von Denerim (innen)',
    "Located: Caridin's Cross (Origins) Palace District (Darkspawn Chronicles)": 'Caridins Kreuzung (Hauptspiel) bzw. Palastviertel (Chroniken der Dunklen Brut)',
    'Located: Circle Tower': 'Turm des Zirkels', 'Located: Dalish Camp': 'Lager der Dalish', 'Located: Denerim Alienage': 'Gesindeviertel in Denerim',
    'Located: Denerim Alienage and Cadash Thaig': 'Gesindeviertel in Denerim und Cadash-Thaig', 'Located: Denerim Market District': 'Marktviertel in Denerim',
    'Located: East Brecilian Forest': 'Östlicher Brecilianwald', 'Located: Faryn': 'Bei Faryn (Frostgipfelpass) – kaufen', 'Located: Figor': 'Bei Figor (Orzammar) – kaufen',
    'Located: Frostback Mountain Pass': 'Frostgipfelpass', "Located: Genitivi's Home": 'Genitivis Haus (Denerim)', 'Located: Grey Warden Vault': 'Gewölbe der Grauen Wächter (Denerim)',
    "Located: Grey Warden Vault Plot Item Becomes: Duncan's Shield": 'Gewölbe der Grauen Wächter (Denerim) – Quest-Gegenstand, wird zu Duncans Schild',
    'Located: Haven Chantry': 'Kirche von Haven', 'Located: Haven Plot Item >Becomes: Antivan Leather Boots': 'Haven – Quest-Gegenstand, wird zu Antivanischen Lederstiefeln',
    'Located: Haven Village Store': 'Dorfladen in Haven', "Located: Haven and Soldier's Peak": 'Haven und Soldatengipfel (DLC Wächter-Festung)',
    'Located: Legnar': 'Bei Legnar (Orzammar) – kaufen', 'Located: Lothering': 'Lothering', 'Located: Lothering chantry': 'Kirche von Lothering', 'Located: Lower Ruins': 'Untere Ruinen (Brecilianwald)',
    'Located: Mountainside Caverns': 'Berghöhlen (Haven)', 'Located: Old Tegrin': 'Bei Händler „Old Tegrin“ (Orzammar) – kaufen', 'Located: Ortan Thaig': 'Ortan-Thaig',
    'Located: Orzammar': 'Orzammar', 'Located: Orzammar Commons Plot Item': 'Gemeinviertel von Orzammar – Quest-Gegenstand',
    "Located: Ostagar Requires: Return to Ostagar '": 'Ostagar – benötigt DLC „Rückkehr nach Ostagar“', 'Located: Redcliffe Castle': 'Schloss Redcliffe',
    'Located: Redcliffe Castle Plot Item': 'Schloss Redcliffe – Quest-Gegenstand', 'Located: Ruined Temple': 'Verfallener Tempel', 'Located: Ruins Upper Level': 'Obere Ruinen (Brecilianwald)',
    'Located: Senior Mage Quarters': 'Quartiere der Erfahrenen Magier (Turm des Zirkels)', 'Located: The Gauntlet': 'Der Spießrutenlauf (Urne der heiligen Asche)',
    'Located: Village of Honnleath': 'Dorf Honnleath (DLC „In Stein gefangen“)', 'Located: West Brecilian Forest': 'Westlicher Brecilianwald',
    'Located: West Brecilian Forest Plot Item Becomes: Dalish Gloves': 'Westlicher Brecilianwald – Quest-Gegenstand, wird zu Dalish-Handschuhen',
    "Location: Flemeth's Hut Plot Item": 'Flemeths Hütte – Quest-Gegenstand', 'Location: Lothering, Party Camp': 'Lothering, Lager', 'Location: Orzammar Commons': 'Gemeinviertel von Orzammar',
    'Location: Ostagar and Circle Tower': 'Ostagar und Turm des Zirkels', 'Location: Senior Mage Quarters Plot Item': 'Quartiere der Erfahrenen Magier – Quest-Gegenstand',
    'Obtained in Honnleath. (Requires: The Stone Prisoner )': 'In Honnleath (DLC „In Stein gefangen“).', 'Obtained in the Lower Ruins.': 'In den unteren Ruinen (Brecilianwald).',
    'Sold by Legnar in Orzammar Commons.': 'Verkauft von Legnar im Gemeinviertel von Orzammar.', 'Sold by various bartenders.': 'Bei verschiedenen Wirten.',
    'Sold by various merchants.': 'Bei verschiedenen Händlern.', 'Unobtainable via normal means': 'Auf normalem Weg nicht erhältlich.',
    'ps3 xbox360 Can be purchased from Garin.': 'PS3/Xbox 360: bei Garin (Orzammar) kaufen.',
}

# Fundorte der Unique-Ausrüstung (Index wie in dao_unique_raw.json)
FUND = {
    0: 'Beute von Cristof in den Straßen von Denerim nach der Quest „Perlen vor die Säue“. In Awakening bei Glassric in Amaranthine.',
    1: 'Als Stadtelf von Cyrion nach der Rückkehr ins Gesindeviertel – nur wenn Vaughans Bestechung abgelehnt wurde.',
    2: 'Beute von Gaxkang am Ende der Nebenquest „Ungebunden“. Nur Krieger.',
    3: 'In Cailans Truhe in „Rückkehr nach Ostagar“.', 4: 'Benötigt DLC „Wächter-Festung“.',
    5: 'Beute vom Kultisten-Aufseher (Arkaner Krieger) in den Berghöhlen während „Die Urne der heiligen Asche“. Nur Arkaner Krieger.',
    6: 'Bei Garin im Gemeinviertel von Orzammar. In Awakening seltene Beute des Schmugglerführers („Recht und Ordnung“).',
    7: 'Bei Bodahn Feddic im Lager.', 8: 'Belohnung der Quest „Ein bewundernswerter Oberflächler“ – im Kriegergrab im Ortan-Thaig.',
    9: 'Drache, der erscheint, wenn je ein Gefährte auf den drei Druckplatten steht und du den Thron im Königspalast von Orzammar untersuchst.',
    10: 'Ehemals das Geschenk „Schmetterlingsschwert“ – benötigt das Paket „Feastday Pranks“.', 11: 'Bei Gorim nach drei abgeschlossenen Hauptquests.',
    12: 'Beute von Kolgrim in den Höhlen während „Die Urne der heiligen Asche“.', 13: 'Benötigt DLC „Rückkehr nach Ostagar“.',
    14: 'Vom Schmied Mikhael Dryden im Soldatengipfel geschmiedet, nachdem du das Meteor-Erz aus der Kartenbegegnung „Der Krater“ hast. Benötigt DLC „Wächter-Festung“.',
    15: 'Bei der Leiche von Ser Cauthrien.', 16: 'Bei Shah Wyrds Überresten in „Wache der Weite“. In Awakening bei Glassric.',
    17: 'Beim Quartiermeister im Turm des Zirkels (128 Gold 88 Silber). Nur Magier.',
    18: 'Bei der Leiche des Zorndämons in der großen Halle des Soldatengipfels. Benötigt DLC „Wächter-Festung“. Nur Magier.',
    19: 'Bei „Wunder von Thedas“ (Denerim); in Awakening bei Octham. Nur Magier.', 20: 'Benötigt DLC „Rückkehr nach Ostagar“. Nur Magier.',
    21: 'Auf normalem Weg nicht erhältlich.', 22: 'Vom Händler in Lothering taschendiebstahlen.', 23: 'Beim Schmied im Dorf Redcliffe (120 Gold 50 Silber).',
    24: 'In der Eisentruhe im Dorfladen von Haven.', 25: 'Belohnung zur Trophäe „Hinter dem Spiegel“ im DLC „Hexenjagd“.',
    26: 'Beim besänftigten Händler in „Wunder von Thedas“ (Denerim). Nur Magier.', 27: 'Benötigt DLC „Lelianas Lied“.', 28: 'Bei Bodahn Feddic im Lager.',
    29: 'Beim Oger-Alpha im Cadash-Thaig. Benötigt DLC „In Stein gefangen“.', 30: 'Beute von Jarvia. Nur Schurke.', 31: 'Nur Schurke.',
    32: 'Bei Herren in Wades Laden (Denerim). In Awakening Zufallsbeute des Schmugglerführers.', 33: 'Benötigt DLC „Rückkehr nach Ostagar“.', 34: 'Von Wade geschmiedet.',
    35: 'Beute von Uldred am Ende von „Der Zerbrochene Zirkel“. In Awakening bei Octham. Nur Magier.', 36: 'Im aufgefüllten Sortiment von Herren in Wades Laden (Marktviertel Denerim).',
    37: 'Beute von „Kitty“, dem Dämon der Begierde in Wilhelms Keller in Honnleath. Benötigt DLC „In Stein gefangen“.',
    38: 'Beute vom Hurlock-General im Marktviertel von Denerim während der Schlacht um Denerim.',
    39: 'In der Staubstadt (Orzammar), den Toten Gräben und Caridins Kreuzung. Brust, Helm, Handschuhe und Stiefel.',
    40: 'Im Brecilianwald über die Quest „Der Schatz des Magiers“. Brust, Helm, Handschuhe und Stiefel.',
    41: 'In den Toten Gräben. Brust, Handschuhe und Stiefel (Helm und Schild nicht nötig).', 42: 'In Denerim. Brust, Handschuhe und Stiefel.', 43: 'Benötigt DLC „Wächter-Festung“.',
    50: 'Grobe Version (Stufe 1) ist Startausrüstung menschlicher adliger Schurken.', 51: 'Grobe Version ist Startrüstung der Dalish-Elfen.', 52: 'Grobe Version ist Startrüstung bürgerlicher Zwerge.',
    53: 'Grobe Version ist Startausrüstung menschlicher adliger Krieger.', 54: 'Von Wade geschmiedet.', 55: 'Von Wade geschmiedet, nachdem du drei Drachenschuppen besorgt hast.',
    60: 'Im Brecilianwald („Das Wesen der Bestie“), im verfallenen Tempel („Die Urne der heiligen Asche“) und in der Kirche von Lothering.', 61: 'Von Wade geschmiedet.', 62: 'Von Wade geschmiedet.',
    63: 'Tragen alle versklavten Hurlocks und Genlocks in „Die Chroniken der Dunklen Brut“.', 67: 'In Redcliffe, Orzammar und im verfallenen Tempel.', 68: 'Von Wade geschmiedet.', 69: 'Von Wade geschmiedet.',
    73: 'Am Frostgipfelpass und zufällig an Orten in Denerim. Die Qualität hängt von deiner Stufe beim Fund ab.', 74: 'Benötigt DLC „Wächter-Festung“.',
    75: 'Beute der Dunkle-Brut-Generäle in Ostagar (DLC „Rückkehr nach Ostagar“). Brust, Helm, Handschuhe und Stiefel.',
    76: 'Im Brecilianwald über die Quest „Der Schatz des Magiers“. Brust, Helm, Handschuhe und Stiefel.',
    77: 'In der Staubstadt (Orzammar), den Toten Gräben und Caridins Kreuzung. Brust, Helm, Handschuhe und Stiefel.',
    78: 'Blutdrachen-Rüstung Version 1.0 (Bonus-DLC). Brust liegt im Inventar, Helm, Stiefel und Handschuhe bei Bodahn Feddic.',
    79: 'Blutdrachen-Rüstung Version 1.1 (Bonus-DLC). Brust liegt im Inventar, Helm, Stiefel und Handschuhe bei Bodahn Feddic.',
    80: 'In den Toten Gräben. Brust, Handschuhe und Stiefel (Helm und Schild nicht nötig).', 81: 'In Denerim. Brust, Handschuhe und Stiefel.', 82: 'In Denerim. Brust, Handschuhe und Stiefel.',
    83: 'Trägt der Hurlock-Vorhut zu Beginn von „Die Chroniken der Dunklen Brut“.',
}

KOPF = {'Damage': 'Schaden', 'Critical chance': 'Kritische Trefferchance', 'Armor penetration': 'Rüstungsdurchdringung', 'Strength modifier': 'Stärkemodifikator',
        'Runes': 'Runenplätze', 'Enhancements': 'Boni', 'Armor': 'Rüstung', 'Fatigue': 'Ermüdung', 'Spellpower': 'Zauberkraft', 'Defense': 'Verteidigung',
        'Range': 'Reichweite', 'Material': 'Material', 'Requirements': 'Voraussetzung'}
MAT = {'Varies': 'variiert', 'Silverite': 'Silberit', 'Dragonbone': 'Drachenknochen', 'Starmetal': 'Sternenmetall', 'Red Steel': 'Rotstahl', 'Sylvanwood': 'Sylvanholz',
       'Dragonthorn': 'Drachendorn', 'Drakeskin': 'Drachlingshaut', 'Inscribed Leather': 'Beschriftetes Leder', 'Grey Iron': 'Grau-Eisen', 'Veridium': 'Veridium', 'Steel': 'Stahl'}
ATTR = {'strength': 'Stärke', 'dexterity': 'Geschicklichkeit', 'magic': 'Magie', 'willpower': 'Willenskraft', 'cunning': 'Klugheit', 'constitution': 'Konstitution', 'Constitiution': 'Konstitution'}
BONI = [  # (Regex, Ersetzung) – Reihenfolge wichtig
    (r'Weakens nearby darkspawn', 'Schwächt Dunkle Brut in der Nähe'), (r'Possible paralysis', 'Mögliche Lähmung'), (r'Increased damage vs\. demons', 'Mehr Schaden gegen Dämonen'),
    (r'\(PC version\)', '(PC)'), (r'\(console version\)', '(Konsole)'), (r'Rapid aim', 'Schnelles Zielen'), (r'Reduces hostility', 'Senkt Feindseligkeit'), (r'Increases hostility', 'Erhöht Feindseligkeit'),
    (r'Chance to avoid missile attacks', 'Chance, Geschossen auszuweichen'), (r'Flank immunity', 'Immun gegen Flankenangriffe'), (r'\bhealth\b', 'Gesundheit'),
    (r'stamina regeneration in combat', 'Ausdauerregeneration im Kampf'), (r'health regeneration in combat', 'Gesundheitsregeneration im Kampf'),
    (r'mana regeneration in combat', 'Manaregeneration im Kampf'), (r'health regeneration while exploring', 'Gesundheitsregeneration beim Erkunden'),
    (r'critical/backstab damage', 'Schaden bei kritischen Treffern/Rückenstichen'), (r'melee critical chance', 'Nahkampf-Krit-Chance'), (r'ranged critical chance', 'Fernkampf-Krit-Chance'),
    (r'armor penetration', 'Rüstungsdurchdringung'), (r'fire resistance', 'Feuerresistenz'), (r'cold resistance', 'Kälteresistenz'), (r'electricity resistance', 'Elektrizitätsresistenz'),
    (r'nature resistance', 'Naturresistenz'), (r'spirit resistance', 'Geistresistenz'), (r'physical resistance', 'physische Resistenz'), (r'mental resistance', 'mentale Resistenz'),
    (r'spell resistance', 'Zauberresistenz'), (r'fire damage', 'Feuerschaden'), (r'cold damage', 'Kälteschaden'), (r'nature damage', 'Naturschaden'), (r'spirit damage', 'Geistschaden'),
    (r'electricity damage', 'Elektrizitätsschaden'), (r'damage vs\. ?', 'Schaden gegen '), (r'darkspawn', 'Dunkle Brut'), (r'beasts', 'Bestien'), (r'undead', 'Untote'), (r'dragons', 'Drachen'),
    (r'chance to dodge attacks', 'Chance, Angriffen auszuweichen'), (r'defense against missiles', 'Verteidigung gegen Geschosse'), (r'missile deflection', 'Geschossabwehr'),
    (r'to healing effects received', 'auf erhaltene Heilung'), (r'to all attributes', 'auf alle Attribute'), (r'Radiates cold', 'Strahlt Kälte aus'), (r'Weakens nearby darkspawn', 'Schwächt Dunkle Brut in der Nähe'),
    (r'Messy kills', 'Blutige Tötungen'), (r'Increases hostility and intimidation', 'Erhöht Feindseligkeit und Einschüchterung'), (r'Low morale', 'Niedrige Moral'), (r'Rainbow power', 'Regenbogenkraft'),
    (r'Attracts butterflies', 'Lockt Schmetterlinge an'), (r'Chance to stun', 'Chance zu betäuben'), (r'Chance to knock target back', 'Chance, das Ziel zurückzustoßen'),
    (r'\bspellpower\b', 'Zauberkraft'), (r'\bstrength\b', 'Stärke'), (r'\bdexterity\b', 'Geschicklichkeit'), (r'\bwillpower\b', 'Willenskraft'), (r'\bmagic\b', 'Magie'), (r'\bcunning\b', 'Klugheit'),
    (r'\bconstitution\b|\bConstitiution\b', 'Konstitution'), (r'\bstamina\b', 'Ausdauer'), (r'\bdefense\b', 'Verteidigung'), (r'\battack\b', 'Angriff'), (r'\bdamage\b', 'Schaden'),
    (r'\barmor\b', 'Rüstung'), (r'\bfatigue\b', 'Ermüdung'), (r'Set:', 'Set-Bonus:'), (r'Consoles:', 'Konsole:'), (r'\bor\b', 'oder'), (r'\bpc\b', 'PC'), (r'\bps3\b', 'PS3'), (r'\bxbox360\b', 'Xbox 360'),
]


def boni(t):
    for a, b in BONI:
        t = re.sub(a, b, t)
    return t


def wert(k, v):
    v = v.replace(' pc ', ' (PC) ').replace(' ps3 xbox360', ' (Konsole)')
    return boni(v) if k == 'Enhancements' else v
