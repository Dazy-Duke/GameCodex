"""Erzeugt die Inhalte für Baldur's Gate: Enhanced Edition (spiel.json, trophaeen.json, sammeln.json, karte_orte.json).
Quellen der Recherche (Stand Dez. 2026): trophies.de-Leitfaden (Trophäenliste, Verpassbares – Tipps in eigenen Worten),
Baldur's Gate Wiki/fandom „World Map“ (Gebiete und Gebietsnummern, CC BY-SA), baldursgateee.th.gl (interaktive Karte).
Karten: vom Nutzer bereitgestellte Karten der Schwertküste und von Siege of Dragonspear, achtfach hochskaliert.
Copyright (c) 2026 by: Sascha Pick
"""
import json, pathlib, re
OUT = pathlib.Path(__file__).resolve().parent.parent / 'content' / 'baldurs_gate'
OUT.mkdir(parents=True, exist_ok=True)

# Positionen in Pixeln der Originalkarten (600×786 Schwertküste, 500×518 Drachenspeer, 400×366 Baldurs Tor)
def K(x, y): return {'k': 'schwertkueste', 'x': round(x / 600, 4), 'y': round(y / 786, 4), 'ca': True}
def D(x, y): return {'k': 'sod', 'x': round(x / 500, 4), 'y': round(y / 518, 4), 'ca': True}
def B(x, y): return {'k': 'sod_stadt', 'x': round(x / 400, 4), 'y': round(y / 366, 4), 'ca': True}

# ------------------------------------------------------------------ spiel.json
spiel = {
    'id': 'baldurs_gate', 'titel': "Baldur's Gate: Enhanced Edition", 'kurztitel': "Baldur's Gate", 'theme': 'baldur',
    'genre': 'Rollenspiel (D&D, Echtzeit mit Pause)', 'entwickler': 'Beamdog · BioWare (Original) · Skybound Games',
    'release': 'Original 1998 · Enhanced Edition 2012 · Konsolen 15.10.2019',
    'plattformen': ['PS4', 'Xbox One', 'Switch', 'PC'],
    'dlc': ['Siege of Dragonspear', 'Legenden der Schwertküste (enthalten)'],
    'beschreibung': 'Als Ziehkind des Magiers Gorion wächst du in der Bibliotheksfestung Kerzenburg auf – bis ein Attentat dich an die Schwertküste treibt. Eine Eisenkrise lähmt die Region, Banditen überfallen Handelszüge, und hinter allem steckt ein Geheimnis um dein eigenes Blut. Die Enhanced Edition bringt neue Begleiter (Neera, Dorn, Rasaad, Baeloth), die Erweiterung „Legenden der Schwertküste“ mit Durlags Turm und – als Fortsetzung – Siege of Dragonspear.',
    'kennzahlen_liste': [
        ['Trophäen', 55, '1 Platin · 2 Gold · 6 Silber · 46 Bronze'],
        ['Xbox-Erfolge', '1000 G', 'eigene Erfolgsliste'],
        ['Durchgänge', 'mind. 2', 'Story-Modus + „Vermächtnis des Bhaal“'],
        ['Verpassbar', '18–20', 'viele sich ausschließende Entscheidungen'],
        ['Verbuggt', 1, 'Sacrifices Must Be Made'],
        ['Online', 0],
    ],
    'hinweis': 'Viele Quests haben zwei Ausgänge, die je eine Trophäe geben – vor jeder Entscheidung manuell speichern und nach der ersten Trophäe neu laden. „Lord of Murder“ verlangt die Stufe „Vermächtnis des Bhaal“ ab Spielbeginn (danach nicht mehr änderbar) – alles andere geht im Geschichtsmodus.',
    'cover': {'steam_appid': 228280, 'igdb_suche': "Baldur's Gate: Enhanced Edition"},
    'igdb_suche': "Baldur's Gate: Enhanced Edition",
    'versionen': [
        {'id': 'ps4', 'name': 'PS4', 'info': 'Eigene Trophäenliste · 55 Trophäen inkl. Platin (auch auf PS5 spielbar)', 'art': 'platin'},
        {'id': 'xone', 'name': 'Xbox One / Series X|S', 'info': 'Eigene Erfolgsliste · 1000 G', 'art': 'erfolge', 'gamerscore': 1000},
    ],
    'bildkarten': [
        {'id': 'schwertkueste', 'name': 'Schwertküste'},
        {'id': 'sod', 'name': 'Drachenspeer (SoD)'},
        {'id': 'sod_stadt', 'name': 'Baldurs Tor (SoD)'},
    ],
    'module': [
        {'id': 'trophaeen', 'titel': 'Trophäenleitfaden', 'kicker': 'Leitfaden', 'text': 'Alle 55 Trophäen mit Roadmap, Entscheidungs-Paaren und Tipps – Fortschritt automatisch aus deiner PSN API.', 'url': 'trophaeen.html'},
        {'id': 'sammeln', 'titel': 'Gebiete & Begleiter', 'kicker': 'Checkliste', 'text': 'Alle Gebiete der Schwertküste mit Gebietsnummer, alle Begleiter mit Fundort, Entscheidungs-Quests und Zähler.', 'url': 'sammeln.html'},
        {'id': 'kodex', 'titel': 'Kodex', 'kicker': 'Datenbank', 'text': 'Über 3.000 Einträge mit Original-Symbolen: Gegenstände, Zauber, Bestiarium, Charaktere mit Porträts, Quests, Händler, Erfolge – jeweils mit Fundorten.', 'url': 'kodex.html'},
        {'id': 'atlas', 'titel': 'Gebietsatlas', 'kicker': 'Atlas', 'text': 'Alle 560 Gebiete mit jedem Behälter samt Inhalt, Gegenständen am Boden, Personen, Begleitern und Händlern – plus Gegenstandssuche.', 'url': 'atlas.html'},
        {'id': 'werkzeuge', 'titel': 'Charakterplaner & Tabellen', 'kicker': 'Werkzeuge', 'text': 'Charakterplaner mit Voraussetzungs-Check, Attribut- und Rufauswirkungen, Klassentabellen (EP, ETW0, Rettungswürfe, Zauberplätze) und Schwächen-Tabelle der Kreaturen.', 'url': 'werkzeuge.html'},
        {'id': 'bildkarte', 'titel': 'Interaktive Karte', 'kicker': 'Karte', 'text': 'Schwertküste, Drachenspeer und Baldurs Tor als zoombare Karten – Gebiete, Begleiter und Quests vorplatziert, eigene Marker setzen.', 'url': 'karte.html'},
    ],
}

# ------------------------------------------------------------------ Gebiete der Schwertküste (Gebietsnummer laut Karte)
G = [
    ('baldurs_tor', 'Baldurs Tor', "Baldur's Gate", '', 244, 124), ('ackerland', 'Ackerland', 'Farmlands', '0400', 404, 56),
    ('ulgoths_bart', 'Ulgoths Bart', "Ulgoth's Beard", '1000', 548, 60), ('eisinsel', 'Eisinsel', 'Ice Island', '', 36, 140),
    ('wyrmsfurt', 'Wyrmsfurt', "Wyrm's Crossing", '0900', 380, 156), ('fischerdorf', 'Fischerdorf', 'Fishing Village', '1400', 412, 204),
    ('freundlicher_arm', 'Gasthaus zum Freundlichen Arm', 'Friendly Arm Inn', '2300', 390, 280), ('raeuberlager', 'Räuberlager', 'Bandit Camp', '1900', 524, 220),
    ('mw_druiden', 'Mantelwald – Druiden', 'Cloakwood Druids', '1600', 158, 256), ('mw_wyvern', 'Mantelwald – Lindwürmer', 'Cloakwood Wyverns', '1700', 230, 226),
    ('mw_minen', 'Mantelwald-Minen', 'Cloakwood Mines', '1800', 300, 240), ('mw_nest', 'Mantelwald – Nest', 'Cloakwood Nest', '2100', 226, 276),
    ('mw_huette', 'Mantelwald – Jagdhütte', 'Cloakwood Lodge', '2200', 316, 298), ('kerzenburg', 'Kerzenburg', 'Candlekeep', '2600', 164, 344),
    ('peldtal', 'Peldtal', 'Peldvale', '2400', 490, 282), ('kuestenweg', 'Küstenweg', 'Coast Way', '2800', 372, 340),
    ('larswood', 'Larswood', 'Larswood', '2900', 452, 338), ('rote_zauberer_wald', 'Wald der Roten Zauberer', 'Red Wizard Forest', '3000', 552, 348),
    ('loewenweg', 'Löwenweg', "Lion's Way", '2700', 280, 385), ('beregost', 'Beregost', 'Beregost', '3300', 360, 413),
    ('tempel', 'Tempel (Lathander)', 'Temple', '3400', 416, 419), ('mutamin', 'Mutamins Garten', "Mutamin's Garden", '3500', 508, 409),
    ('schiffbruch', 'Schiffbruchküste', "Shipwreck's Coast", '3100', 148, 413), ('hohe_hecke', 'Hohe Hecke', 'High Hedge', '3200', 266, 433),
    ('leuchtturm', 'Leuchtturm', 'Lighthouse', '3600', 164, 469), ('rote_schluchten', 'Rote Schluchten', 'Red Canyons', '3700', 280, 483),
    ('s_beregost', 'Südliche Beregost-Straße', 'S. Beregost Road', '3800', 372, 483), ('gullykin', 'Gullykin', 'Gullykin', '4000', 552, 469),
    ('ulcaster', 'Ulcaster', 'Ulcaster', '3900', 474, 511), ('feuerwein', 'Feuerwein-Brücke', 'Firewine Bridge', '4500', 540, 531),
    ('balduran', 'Insel des Balduran', 'Isle of Balduran', '', 38, 509), ('ausgrabung', 'Archäologische Ausgrabungsstätte', 'Archaeological Site', '4100', 138, 525),
    ('fischersee', 'Fischersee', "Fisherman's Lake", '4200', 250, 545), ('n_nashkell', 'Nördliche Nashkell-Straße', 'N. Nashkel Road', '4300', 344, 553),
    ('einsame_gipfel', 'Einsame Gipfel', 'Lonely Peaks', '4400', 416, 551), ('durlag', 'Durlags Turm', "Durlag's Tower", '0500', 474, 579),
    ('adoy', 'Adoys Enklave', "Adoy's Enclave", '', 554, 599), ('baerenfluss', 'Bärenfluss', 'Bear River', '4600', 114, 605),
    ('xvart', 'Xvart-Dorf', 'Xvart Village', '4700', 220, 597), ('nashkell', 'Nashkell', 'Nashkel', '4800', 340, 627),
    ('jahrmarkt', 'Jahrmarkt von Nashkell', 'Carnival', '4900', 390, 627), ('tal_graeber', 'Tal der Gräber', 'Valley of the Tombs', '', 496, 631),
    ('dryadenfaelle', 'Dryadenfälle', 'Dryad Falls', '5200', 264, 661), ('feuerblatt', 'Feuerblattwald', 'Fire Leaf Forest', '5300', 328, 695),
    ('nashkell_minen', 'Minen von Nashkell', 'Nashkel Mines', '5400', 402, 681), ('gibberling', 'Gibberling-Berge', 'Gibberling Mountains', '5500', 480, 701),
    ('gnollfestung', 'Gnollfestung', 'Gnoll Stronghold', '5100', 138, 695), ('wolkengipfel', 'Wolkengipfel', 'Cloud Peaks', '', 530, 733),
]
GP = {g[0]: (g[4], g[5]) for g in G}

def E(id, name, ort='', hinweis='', region=None, pos=None, marker=True, **kw):
    d = {'id': id, 'name': name, 'ort': ort, 'hinweis': hinweis, 'marker': marker}
    if region: d['region'] = region
    if pos: d['pos'] = pos; d['karte'] = pos['k']
    elif marker: d['karte'] = 'schwertkueste'
    d.update(kw)
    return d

def bei(gebiet, dx=0, dy=0):
    x, y = GP[gebiet]
    return K(x + dx, y + dy)

gebiete = [E('g_' + g[0], g[1], f'Englisch: {g[2]}' + (f' · Gebiet AR{g[3]}' if g[3] else ''),
              'Gehört zur Erweiterung „Legenden der Schwertküste“.' if g[0] in ('durlag', 'ulgoths_bart', 'eisinsel', 'balduran') else
              ('Begleiter-Quest der Enhanced Edition (Neera, Dorn, Rasaad).' if g[0] in ('tal_graeber', 'adoy', 'wolkengipfel') else ''),
              None, K(g[4], g[5])) for g in G]

begleiter = [
    E('b_imoen', 'Imoen', 'Wartet nach dem Prolog direkt vor Kerzenburg (Löwenweg).', 'Diebin, rechtschaffen-neutral gut gelaunt.', 'Löwenweg', bei('loewenweg', 8, 6)),
    E('b_jaheira', 'Jaheira', 'Gasthaus zum Freundlichen Arm – hinten links, zusammen mit Khalid.', 'Trophäe „Friendly Faces at the Friendly Arm“ – vor Abschluss der Nashkell-Minen ansprechen.', 'Freundlicher Arm', bei('freundlicher_arm', -6, 4)),
    E('b_khalid', 'Khalid', 'Gasthaus zum Freundlichen Arm, zusammen mit Jaheira.', '', 'Freundlicher Arm', bei('freundlicher_arm', 6, 4)),
    E('b_kagain', 'Kagain', 'Beregost – sein Laden „Kagains Rüstungen“.', '', 'Beregost', bei('beregost', -6, 0)),
    E('b_garrick', 'Garrick', 'Beregost – vor dem „Brennenden Zauberer“.', 'Silkie-Quest: Trophäen „Mercenary of the Month“ oder „Worst Bodyguard Ever“.', 'Beregost', bei('beregost', 6, -4)),
    E('b_neera', 'Neera', 'Beregost – nach dem Kampf gegen die Roten Zauberer.', 'Für „All the Options“ mit Dorn und Rasaad.', 'Beregost', bei('beregost', 0, 8)),
    E('b_minsc', 'Minsc', 'Nashkell – sucht Hilfe, um Dynaheir aus der Gnollfestung zu befreien.', '', 'Nashkell', bei('nashkell', -6, 0)),
    E('b_rasaad', 'Rasaad', 'Nashkell.', 'Für „All the Options“.', 'Nashkell', bei('nashkell', 6, 4)),
    E('b_dorn', 'Dorn', 'Tritt nach dem Abschluss der Nashkell-Minen in Erscheinung.', 'Für „All the Options“.', 'Nashkell', bei('nashkell_minen', 0, -8)),
    E('b_xan', 'Xan', 'Minen von Nashkell – gefangen in der untersten Ebene bei Mulahey.', '', 'Nashkell-Minen', bei('nashkell_minen', 6, 4)),
    E('b_branwen', 'Branwen', 'Jahrmarkt von Nashkell – zu Stein verwandelt.', 'Mit „Stein zu Fleisch“ beleben → Trophäe „The Stone Cleric“.', 'Jahrmarkt', bei('jahrmarkt', 0, -8)),
    E('b_quayle', 'Quayle', 'Jahrmarkt von Nashkell.', '', 'Jahrmarkt', bei('jahrmarkt', 8, 4)),
    E('b_dynaheir', 'Dynaheir', 'Gnollfestung – gefangen.', 'Befreien („Witch Savior“) oder mit Edwin töten („Witch Slayer“).', 'Gnollfestung', bei('gnollfestung', 6, -6)),
    E('b_edwin', 'Edwin', 'Bei Nashkell – will Dynaheir tot sehen.', 'Gegenstück zu Minsc/Dynaheir.', 'Nashkell', marker=False),
    E('b_baeloth', 'Baeloth', 'Larswood, nahe dem südlichen Turm.', 'Erscheint erst ab 10.000 EP des Hauptcharakters → „Entertained“.', 'Larswood', bei('larswood', 4, 8)),
    E('b_kivan', 'Kivan', 'Peldtal.', '', 'Peldtal', bei('peldtal', -6, 0)),
    E('b_viconia', 'Viconia', 'Peldtal – wird von einem Flammenden Faust verfolgt.', '', 'Peldtal', bei('peldtal', 6, 4)),
    E('b_safana', 'Safana', 'Höhle unter dem Leuchtturm.', '', 'Leuchtturm', bei('leuchtturm', 6, 6)),
    E('b_coran', 'Coran', 'Mantelwald – bei der Jagd auf Lindwürmer.', '', 'Mantelwald', bei('mw_wyvern', 6, 6)),
    E('b_faldorn', 'Faldorn', 'Mantelwald – bei den Druiden.', '', 'Mantelwald', bei('mw_druiden', 6, 6)),
    E('b_yeslick', 'Yeslick', 'Mantelwald-Minen – gefangen.', '', 'Mantelwald-Minen', bei('mw_minen', 6, 6)),
    E('b_xzar', 'Xzar', 'Unterwegs an der nördlichen Schwertküste zusammen mit Montaron.', 'Wollen die Nashkell-Minen untersuchen.', marker=False),
    E('b_montaron', 'Montaron', 'Zusammen mit Xzar.', '', marker=False),
    E('b_skie', 'Skie', 'Baldurs Tor – Anwesen ihres Vaters Herzog Eltan? Nein: Silbershields Anwesen.', '', 'Baldurs Tor', bei('baldurs_tor', -10, 8)),
    E('b_alora', 'Alora', 'Baldurs Tor – nachts in der Halle der Wunder.', 'Hilft bei „Master Thief“.', 'Baldurs Tor', bei('baldurs_tor', 10, 8)),
    E('b_tiax', 'Tiax', 'Baldurs Tor.', '', 'Baldurs Tor', marker=False),
    E('b_eldoth', 'Eldoth', 'Mantelwald-Region.', '', 'Mantelwald', marker=False),
    E('b_sharteel', 'Shar-Teel', 'Südliche Schwertküste.', '', marker=False),
    E('b_ajantis', 'Ajantis', 'Zwischen Beregost und Hoher Hecke.', '', marker=False),
]
# Skie: Formulierung säubern
for b in begleiter:
    if b['id'] == 'b_skie': b['ort'] = 'Baldurs Tor – im Anwesen ihres Vaters Entar Silbershield.'

# ---- Begleiter mit Porträts und exaktem Fundort (Daten: baldursgateee.th.gl über tools/bg_kodex.py)
KX = OUT / 'kodex' / 'charaktere.json'; AT = OUT / 'atlas.json'
if KX.exists() and AT.exists():
    kx = json.loads(KX.read_text('utf-8')); at = json.loads(AT.read_text('utf-8'))
    namen = {g['code']: g['name'] for g in at['gebiete']}
    welt = {g['name']: g['code'] for g in at['gebiete'] if ':' not in g['name']}
    g_von_code = {'AR' + g[3]: g[0] for g in G if g[3]}
    for c in ['AR0100', 'AR0200', 'AR0300', 'AR0600', 'AR0700', 'AR0800', 'AR1100', 'AR1200', 'AR1300']: g_von_code[c] = 'baldurs_tor'
    g_von_code.update({'AR1400': 'fischerdorf', 'AR2000': 'raeuberlager', 'AR1600': 'mw_druiden'})
    fund = {}
    for g in at['gebiete']:
        for m in g['m']:
            if m[0] == 'companion' and g['code'].startswith('AR'): fund.setdefault(m[1], []).append(g['code'])
    def weltpos(code):
        top = welt.get(namen.get(code, '').split(':')[0].strip(), code)
        k = g_von_code.get(top)
        return bei(k, 0, 0) if k else None
    NAMEN_KORR = {'Minsk': 'Minsc'}
    begleiter = []
    for e in [x for x in kx['eintraege'] if x['g'] == 'companions']:
        orte = [c for c in fund.get(e['name'], []) if not c.startswith('AR26')] or fund.get(e['name'], [])
        info = [x for x in e['info'] if not any(ch.isdigit() for ch in x) and '/' not in x and x not in ('Keine', 'Keines', 'Humanoide', 'Männlich', 'Weiblich')]
        name = NAMEN_KORR.get(e['name'], e['name'])
        ort = ', '.join(f"{namen.get(c, c)} ({c})" for c in orte[:2]) if orte else 'Nur in Siege of Dragonspear bzw. per Story'
        b = E('b_' + re.sub(r'[^a-z]', '', e['name'].lower()), name, ort, ' · '.join(info[:3]), None, weltpos(orte[0]) if orte else None, marker=bool(orte))
        if e['i']: b['sprite'] = {'url': '/inhalt/baldurs_gate/icons.webp', 'x': e['i'][0], 'y': e['i'][1], 'w': e['i'][2], 'h': e['i'][3], 'px': 52, 'rund': True}
        begleiter.append(b)

quests = [
    E('q_silkie', 'Silkie oder die Söldner (Beregost)', 'Garrick bittet vor dem „Brennenden Zauberer“ um Hilfe.', 'Trophäe A: „Mercenary of the Month“ · B: „Worst Bodyguard Ever“ – vorher speichern.', 'Beregost', bei('beregost', 10, 2)),
    E('q_mantelwald', 'Seniyad oder Aldeth (Mantelwald)', 'Aldeth Sashenstar und der Druide Seniyad.', '„Forest Friend“ oder „Noble Assistant“ – mit Jaheira geht es friedlich.', 'Mantelwald', bei('mw_druiden', -6, 6)),
    E('q_ausgrabung', 'Ausgrabungsstätte (Nib / Gallor / Idol)', 'Charleston Nib und Gallor.', 'Drei Trophäen, nur eine pro Spielstand: „This Belongs in a Museum“, „Gallor’s Plot“, „Faerûnian Idol“.', 'Ausgrabung', bei('ausgrabung', 6, -6)),
    E('q_fischer', 'Fischer oder Priesterin Tenya', 'Bei Baldurs Tor.', '„Fishermen’s Friend“ oder „Fishermen’s Foe“.', 'Baldurs Tor', bei('fischerdorf', 0, 8)),
    E('q_brage', 'Hauptmann Brage', 'Nashkell-Umgebung.', 'Rätsel richtig („Der Tod“) → „Second Chance“, falsch → „Judge, Jury, Executioner“.', 'Nashkell', bei('nashkell', 0, -10)),
    E('q_marl', 'Marl im Feldposts Wirtshaus', 'Beregost.', 'Friedlich → „Use Your Words“, Kampf → „He Started It“.', 'Beregost', bei('beregost', -10, -6)),
    E('q_dynaheir', 'Dynaheir befreien oder töten', 'Gnollfestung.', '„Witch Savior“ oder „Witch Slayer“ (mit Edwin).', 'Gnollfestung', bei('gnollfestung', -6, 6)),
    E('q_tamoko', 'Tamoko (Kapitel 7)', 'Baldurs Tor, Kapitel 7.', '„Lover’s Sacrifice“ oder „Lover’s Redemption“ (Reaktion ≥ 15).', 'Baldurs Tor', bei('baldurs_tor', 0, 14)),
    E('q_prism', 'Prism und die Smaragde', 'Südlich von Nashkell.', '„A Work of Art“ und danach „Philistine“ – beide möglich.', 'Nashkell', marker=False),
    E('q_cow', 'Hulriks Kuh', 'Nördlich des Jahrmarkts von Nashkell.', '„Save the Cow!“ – Xvarts töten, bevor sie die Kuh erwischen.', 'Jahrmarkt', bei('jahrmarkt', 0, -14)),
    E('q_katze', 'Driennes Katze', 'Gebiet östlich der Gnollfestung, am Wasserfall.', '„Only Mostly Dead“.', marker=False),
    E('q_ulcaster', 'Geist in Ulcaster', 'Labyrinth unter der Schule von Ulcaster.', '„The Written Word“.', 'Ulcaster', bei('ulcaster', 6, 6)),
    E('q_gullykin', 'Kobolde in Gullykin', 'Unter der Feuerwein-Brücke → Ausgang nach Gullykin.', '„Scent of a Kobold“.', 'Gullykin', bei('gullykin', 6, 6)),
    E('q_aecletec', "Aec'Letec (Ulgoths Bart)", 'Dolch aus Durlags Turm nach Ulgoths Bart bringen.', '„An Ancient Evil“.', 'Ulgoths Bart', bei('ulgoths_bart', 6, 6)),
    E('q_durlag', 'Durlags Turm', 'Kellergewölbe bis zum Dämonenritter.', '„The Legend of Durlag’s Tower“ – Dolch „Seelendieb“ mitnehmen.', 'Durlags Turm', bei('durlag', 6, 6)),
    E('q_teleskop', 'Teleskop (Halle der Wunder)', 'Baldurs Tor, nachts.', '„Master Thief“.', 'Baldurs Tor', bei('baldurs_tor', 14, -6)),
]

folianten = [
    E('f_kon', 'Handbuch der Gesundheit', 'Leuchtturm-Gebiet – Behälter in AR3601.', '+1 Konstitution', 'Leuchtturm', bei('leuchtturm', -6, 6)),
    E('f_str', 'Handbuch der körperlichen Ertüchtigung', 'Kerzenburg – verschlossener Behälter in AR2615.', '+1 Stärke', 'Kerzenburg', bei('kerzenburg', 6, 6)),
    E('f_dex', 'Handbuch des schnellen Handelns', 'Baldurs Tor – Behälter in AR0153.', '+1 Geschicklichkeit', 'Baldurs Tor', bei('baldurs_tor', -14, -4)),
    E('f_int', 'Leitfaden des klaren Denkens', 'Baldurs Tor – Behälter in AR0138.', '+1 Intelligenz', 'Baldurs Tor', bei('baldurs_tor', -4, -10)),
    E('f_cha', 'Leitfaden der Führungsstärke und Einflussnahme', 'Gnollfestung – Behälter in AR5102.', '+1 Charisma', 'Gnollfestung', bei('gnollfestung', 8, 2)),
    E('f_wis', 'Leitfaden der Einsicht', 'Durlags Turm – Behälter in AR0504.', '+1 Weisheit', 'Durlags Turm', bei('durlag', -6, 6)),
]

zauberbuch, questliste = [], []
ZB = OUT / 'kodex' / 'zauber.json'; QB = OUT / 'kodex' / 'quests.json'
def spr(i, px=40):
    return {'url': '/inhalt/baldurs_gate/icons.webp', 'x': i[0], 'y': i[1], 'w': i[2], 'h': i[3], 'px': px} if i and i[0] is not None else None
if ZB.exists():
    zb = json.loads(ZB.read_text('utf-8'))
    for e in zb['eintraege']:
        if e['g'].startswith('wizard_') and 'aus Schriftrolle erlernbar' in e['info']:
            z = E('zb_' + e['id'], e['name'], zb['gruppen'][e['g']], ' · '.join(x for x in e['info'] if x not in ('Magier', 'aus Schriftrolle erlernbar')), zb['gruppen'][e['g']], marker=False)
            if spr(e['i']): z['sprite'] = spr(e['i'], 36)
            zauberbuch.append(z)
if QB.exists():
    qb = json.loads(QB.read_text('utf-8'))
    for e in qb['eintraege']:
        if e['g'].endswith('_journal'): continue
        z = E('qu_' + e['id'], e['name'], qb['gruppen'][e['g']], ' · '.join(e['info']), qb['gruppen'][e['g']], marker=False)
        if spr(e['i']): z['sprite'] = spr(e['i'], 36)
        questliste.append(z)

kategorien = [
    {'id': 'gebiete', 'name': 'Gebiete der Schwertküste', 'kurz': 'G', 'farbe': '#e3c27a', 'trophaee': None, 'quelle': "Baldur's Gate Wiki „World Map“ (CC BY-SA), Kartenvorlage",
     'beschreibung': 'Alle Gebiete der Weltkarte mit der Nummer aus der Kartenvorlage. Abhaken, sobald besucht. Deutsche Namen teils sinngemäß, englisches Original dahinter.', 'eintraege': gebiete},
    {'id': 'begleiter', 'name': 'Begleiter', 'kurz': 'B', 'farbe': '#7fc8ff', 'trophaee': 'All the Options', 'quelle': 'baldursgateee.th.gl (Porträts, Fundorte)',
     'beschreibung': 'Wo du die Begleiter findest. Für „All the Options“ müssen Neera, Dorn und Rasaad gleichzeitig in der Gruppe sein.', 'eintraege': begleiter},
    {'id': 'folianten', 'name': 'Folianten & Handbücher', 'kurz': 'F', 'farbe': '#b48cff', 'trophaee': None, 'quelle': 'baldursgateee.th.gl (Gebiets- und Behälterangaben)',
     'beschreibung': 'Die sechs Bücher, die je ein Attribut dauerhaft um 1 erhöhen. Angegeben ist das Gebiet mit Innenraum-Nummer – der Marker sitzt auf dem zugehörigen Gebiet der Weltkarte.', 'eintraege': folianten},
    {'id': 'quests', 'name': 'Trophäen-Quests', 'kurz': 'Q', 'farbe': '#e06a5c', 'trophaee': None, 'quelle': 'trophies.de-Leitfaden (sinngemäß)',
     'beschreibung': 'Quests mit Trophäen – vor allem die Entscheidungen, bei denen du vorher speichern solltest.', 'eintraege': quests},
    {'id': 'zauberbuch', 'name': 'Zauberbuch', 'kurz': 'Z', 'farbe': '#7fa8ff', 'trophaee': None, 'quelle': 'baldursgateee.th.gl',
     'beschreibung': 'Alle Magierzauber, die sich aus Schriftrollen ins Zauberbuch übertragen lassen. „nicht für …“ = Spezialisten dieser Schule können den Zauber nicht lernen.', 'eintraege': zauberbuch},
    {'id': 'questliste', 'name': 'Alle Quests', 'kurz': 'Q', 'farbe': '#e3a06a', 'trophaee': None, 'quelle': 'baldursgateee.th.gl',
     'beschreibung': 'Sämtliche Aufgaben aus Baldur\'s Gate, Legenden der Schwertküste und Siege of Dragonspear zum Abhaken.', 'eintraege': questliste},
    {'id': 'zaehler', 'name': 'Zähler', 'typ': 'zaehler', 'untertitel': 'Fleiß-Trophäen hochzählen',
     'beschreibung': 'Mit + und − mitzählen – das Spiel zeigt keinen Zähler für die getöteten Kreaturen.',
     'eintraege': [
        {'id': 'z_kills', 'name': 'Murder Incarnate – Kreaturen getötet (in Hundert)', 'ziel': 10},
        {'id': 'z_lehrer', 'name': 'Back to Basics – Lehrer in Kerzenburg', 'ziel': 14},
        {'id': 'z_prolog', 'name': 'Completionist – Aufgaben in Kerzenburg', 'ziel': 6},
    ]},
]
sammeln = {'spiel': 'baldurs_gate', 'kategorien': kategorien}

# ------------------------------------------------------------------ Trophäen
T = []
def t(name, stufe, besch, tipp, kat, verp=False, sammeln=None):
    e = {'id': f'bg_{len(T):02d}', 'psn_id': None, 'name': name, 'stufe': stufe, 'gs': None,
         'beschreibung': besch, 'tipp': tipp, 'kategorie': kat, 'gruppe': 'haupt', 'verpassbar': verp}
    if sammeln: e['sammeln'] = sammeln
    if stufe == 'platin': e['nur_ps'] = True
    T.append(e)

t("Master of Baldur's Gate", 'platin', 'Alle Trophäen freigeschaltet.', 'Kommt automatisch nach allen anderen Trophäen.', 'Platin')
t("Hero of Baldur's Gate", 'gold', 'Sarevok getötet und seine Bedrohung für Baldurs Tor und die Schwertküste beendet.', 'Story-Ende. Im Endkampf zählt nur Sarevok.', 'Story')
t('Lord of Murder', 'gold', 'Beende das Spiel auf der Schwierigkeitsstufe „Vermächtnis des Bhaal“.', 'Muss ab Spielbeginn gewählt sein und lässt sich nicht mehr ändern. Eigener Durchgang mit starker Gruppe – gut vorbereitet und mit Fluchtwegen.', 'Schwierigkeit')
t('Leave No Friend Behind', 'silber', 'Beende das Spiel mit einer vollen Gruppe, ohne dass einer stirbt.', 'Gilt nur für den Endkampf – vorher Gestorbene spielen keine Rolle. Spielstand vor dem Finale behalten.', 'Story', True)
t('Water, Water Everywhere', 'silber', 'Töte Davaeorn und schließe seinen Bergwerksbetrieb.', 'Kommt automatisch, wenn die Mantelwald-Minen geflutet werden.', 'Story')
t("The Legend of Durlag's Tower", 'silber', 'Erkunde Durlags Turm und besiege das Böse, welches im Innern wächst.', 'Bis in die Kellergewölbe zum Dämonenritter. Den Dolch „Seelendieb“ für „An Ancient Evil“ mitnehmen.', 'Nebenquest', sammeln='quests')
t('Faerûnian Idol', 'silber', 'Finde in der archäologischen Ausgrabungsstätte ein Artefakt und behalte es.', 'Idol behalten und draußen den Untergangsboten besiegen. Schließt die beiden anderen Ausgrabungs-Trophäen aus – vorher speichern.', 'Entscheidung', sammeln='quests')
t('Master Thief', 'silber', 'Stehle ein Teleskop aus der Halle der Wunder.', 'Nachts mit einem guten Dieb (z. B. Alora) – das Teleskop steht weit hinten.', 'Nebenquest', sammeln='quests')
t('An Ancient Evil', 'silber', "Den Dämonen Aec'Letec besiegt.", 'Dolch aus Durlags Turm nach Ulgoths Bart bringen, Kultisten besiegen, dann den Dämon. Mehrstufige Quest.', 'Nebenquest', sammeln='quests')
# Bronze
t('On My Own', 'bronze', 'Verlasse Kerzenburg, das einzige Zuhause, das du je kanntest.', 'Automatisch, sobald du Gorion sagst, dass du bereit bist.', 'Story')
t('On My Own... Again', 'bronze', 'Deinen Weg durch die Katakomben unter Kerzenburg gefunden.', 'Automatisch bei der Flucht durch die Katakomben.', 'Story')
t('Victory is Mine', 'bronze', 'Mulahey getötet und die Bedrohung der Minen von Nashkell beendet.', 'Mulahey in den Minen besiegen und die Briefe aus seiner Kiste nehmen.', 'Story')
t('Bandits Banished', 'bronze', 'Tazok getötet und die Bedrohung der Schwertküste durch die Banditen beendet.', 'Im Räuberlager Tazok besiegen und die Briefe mitnehmen.', 'Story')
t('On the Trail', 'bronze', 'Die Aktivitäten von Rieltar dem Herzog Eltan in Baldurs Tor mitgeteilt.', 'Nach den Hinweisen aus dem Eisenthron mit Herzog Eltan sprechen.', 'Story')
t('All the Options', 'bronze', 'Habe Neera, Dorn und Rasaad gemeinsam in der Gruppe.', 'Neera in Beregost, Rasaad in Nashkell, Dorn nach den Nashkell-Minen – kurz alle drei gleichzeitig aufnehmen.', 'Gruppe', sammeln='begleiter')
t('Back to Basics', 'bronze', 'Sprich mit allen Lehrern in Kerzenburg und lerne, was sie dir beizubringen haben.', '14 Lehrer im Prolog, zwei davon im Gasthaus. Mit dem Zähler unter Sammelobjekte abhaken.', 'Prolog', True, sammeln='zaehler')
t('Completionist', 'bronze', 'Erledige alle Aufgaben, bevor du Kerzenburg verlässt.', 'Sechs Prolog-Aufgaben: Firebeards Formel, Fullers Botengang, Hulls Schwert, Reevors Lager, Dreppins Kuh, Phlydias Buch.', 'Prolog', True, sammeln='zaehler')
t('Safe For Now', 'bronze', 'Besiege Carbos und Shank.', 'Die zwei Attentäter in Kerzenburg – einer bei der Kaserne im Süden, einer bei den Priesterquartieren im Norden.', 'Prolog', True)
t('Sacrifices Must Be Made', 'bronze', 'Beende das Spiel mit einer Gruppe voller toter Begleiter.', 'Verbuggt: Vor dem Finale Gruppen-KI aus, alle außer Sarevok besiegen, Begleiter sterben lassen, Sarevok allein besiegen. Kommt sie nicht, Spiel über das PS4-Menü schließen und vor dem Endkampf neu laden.', 'Story', True)
t('Hero', 'bronze', 'Erreiche heroische Reputation.', 'Ruf 17 oder mehr – gute Taten oder Spenden im Tempel.', 'Ruf')
t('Villain', 'bronze', 'Erreiche verachtete Reputation.', 'Ruf 4 oder weniger – z. B. Bürger töten. Lässt sich mit „Oathbreaker“ kombinieren; eigener Spielstand.', 'Ruf')
t('Oathbreaker', 'bronze', 'Werde ein gefallener Paladin oder ein gefallener Waldläufer.', 'Paladin oder Waldläufer als Hauptcharakter, Ruf unter 7 senken.', 'Ruf')
t('Murder Incarnate', 'bronze', 'Töte 1.000 Kreaturen.', 'Kein Zähler im Spiel. Rasten in gefährlichen Gebieten (Feuerwein-Brücke, Nashkell-Minen) erzeugt viele Gegner.', 'Fleiß', sammeln='zaehler')
t('Best Day Ever', 'bronze', 'Habe Segen, Gesang und Glück zur gleichen Zeit aktiv.', 'Segen und Gesang vom Kleriker, Glück vom Magier – alles gleichzeitig auf den Hauptcharakter.', 'Sonstiges')
t('Worst Day Ever', 'bronze', 'Habe Krankheit, Müdigkeit und Gift zur gleichen Zeit aktiv.', 'Rolle „Ansteckung“ im Ostteil von Baldurs Tor kaufen; Müdigkeit durch langes Wachbleiben, Gift von Gegnern oder Fallen.', 'Sonstiges')
t('Friendly Faces at the Friendly Arm', 'bronze', "Sprich mit Khalid und Jaheira im Gasthof des „Freundlichen Arms“.", 'Hinten links im Gasthaus – bevor das Nashkell-Minen-Kapitel endet.', 'Gruppe', True, sammeln='begleiter')
t('Mercenary of the Month', 'bronze', 'Auf Silkies Seite gegen die Söldner in Beregost gestellt.', 'Garrick vor dem „Brennenden Zauberer“ – für Silkie kämpfen. Schließt „Worst Bodyguard Ever“ aus.', 'Entscheidung', True, sammeln='quests')
t('Worst Bodyguard Ever', 'bronze', 'Auf die Seite der Söldner gegen Silkie in Beregost gestellt.', 'Gegenstück – gegen Silkie kämpfen.', 'Entscheidung', True, sammeln='quests')
t('Scent of a Kobold', 'bronze', 'Finde heraus, wer die Kobolde in Gullykin gelassen hat.', 'Unter der Feuerwein-Brücke den Ogermagier besiegen, durch den Ausgang nach Gullykin, dort Jenkal besiegen.', 'Nebenquest', sammeln='quests')
t('Only Mostly Dead', 'bronze', 'Bringe Driennes Katze zu ihr zurück.', 'Gebiet östlich der Gnollfestung: Katze am Wasserfall holen, Drienne oberhalb ansprechen.', 'Nebenquest', sammeln='quests')
t('Unpetrified', 'bronze', 'Belebe Tamah wieder.', 'Versteinerte Frau östlich des Tempels bei Beregost – Rolle „Stein zu Fleisch“.', 'Nebenquest')
t('Sobering News', 'bronze', 'Bringe Josephs Grünsteinring zu seiner Frau.', 'Ring bei Josephs Leiche (dritte Minenebene) – seiner Frau in Nashkell bringen.', 'Nebenquest')
t('Save the Cow!', 'bronze', 'Rette Hulriks Kuh.', 'Nördlich des Jahrmarkts: Xvarts töten, bevor sie die Kuh erwischen.', 'Nebenquest', True, sammeln='quests')
t('Forest Friend', 'bronze', 'Stelle dich auf die Seite von Seniyad im Mantelwald.', 'Aldeth töten, dann mit Seniyad reden – mit Jaheira friedlich möglich. Schließt „Noble Assistant“ aus.', 'Entscheidung', True, sammeln='quests')
t('Noble Assistant', 'bronze', 'Stelle dich auf die Seite von Aldeth Sashenstar im Mantelwald.', 'Seniyad töten, dann mit Aldeth reden.', 'Entscheidung', True, sammeln='quests')
t('The Written Word', 'bronze', 'Besänftige den Geist in den Ruinen von Ulcaster.', 'Buch im Süden des Labyrinths unter der Schule in einem Leichenhaufen – dem Geist zurückbringen.', 'Nebenquest', sammeln='quests')
t('This Belongs in a Museum', 'bronze', 'Assistiere Charleston Nib in der archäologischen Ausgrabungsstätte.', 'Gallors Angebot ablehnen, Nib helfen und vor Gallor warnen. Schließt die anderen Ausgrabungs-Trophäen aus.', 'Entscheidung', True, sammeln='quests')
t("Gallor's Plot", 'bronze', 'Assistiere Gallor in der archäologischen Ausgrabungsstätte.', 'Gallors Auftrag annehmen, Idol an ihn übergeben.', 'Entscheidung', True, sammeln='quests')
t("Fishermen's Friend", 'bronze', 'Stelle dich auf die Seite der Fischer in der Nähe von Baldurs Tor.', 'Für die Fischer gegen Priesterin Tenya. Schließt „Fishermen’s Foe“ aus.', 'Entscheidung', True, sammeln='quests')
t("Fishermen's Foe", 'bronze', 'Bring Tenyas gestohlenes Eigentum zurück.', 'Gegen die Fischer, die Schale an Tenya geben.', 'Entscheidung', True, sammeln='quests')
t('Second Chance', 'bronze', 'Überzeuge Hauptmann Brage, zum Tempel von Helm zurückzukehren.', 'Rätsel mit „Der Tod“ beantworten. Schließt „Judge, Jury, Executioner“ aus.', 'Entscheidung', True, sammeln='quests')
t('Judge, Jury, Executioner', 'bronze', 'Beende Hauptmann Brages wahnsinnigen Amoklauf.', 'Falsch antworten und Brage besiegen.', 'Entscheidung', True, sammeln='quests')
t('A Work of Art', 'bronze', 'Beschütze Prism, bis er sein Meisterwerk vollendet hat.', 'Prism Schutz versprechen und Greywolf besiegen. Kombinierbar mit „Philistine“.', 'Nebenquest', sammeln='quests')
t('Philistine', 'bronze', 'Bring die gestohlenen Smaragde zu Oublek zurück.', 'Danach Prism sterben lassen, die Smaragde aus dem Kunstwerk nehmen und Oublek in Nashkell geben.', 'Nebenquest', sammeln='quests')
t('Damsel Out of Distress', 'bronze', 'Hilf der Nymphe Abela zu fliehen.', 'Magier Ragefast in einem westlichen Haus von Baldurs Tor besiegen, dann Abela die Freiheit versprechen.', 'Nebenquest')
t('Reunion', 'bronze', 'Bringe Cassons Leiche zu Tremain.', 'Leiche über Tenya oder gegen 2.000 Gold bei der Hohepriesterin – dem Vater geben, zweimal ansprechen.', 'Nebenquest')
t('Use Your Words', 'bronze', 'Überzeuge Marl davon nachzugeben, ohne auf Gewalt zurückzugreifen.', 'Feldposts Wirtshaus in Beregost – die friedlichen Antworten wählen. Schließt „He Started It“ aus.', 'Entscheidung', True, sammeln='quests')
t('He Started It', 'bronze', 'Erteile Marl eine Lektion.', 'Marl im Kampf besiegen.', 'Entscheidung', True, sammeln='quests')
t('Foreshadowing?', 'bronze', 'Bring Firebeard eine Ausgabe des Buchs „Die Geschichte der Schicksalsmünze“.', 'Buch im Haus südlich von Firebeards Haus in Beregost.', 'Nebenquest')
t('Witch Slayer', 'bronze', 'Schicke die Hexe Dynaheir ins Jenseits.', 'Mit Edwin in der Gruppe Dynaheir in der Gnollfestung töten. Schließt „Witch Savior“ aus.', 'Entscheidung', True, sammeln='quests')
t('Witch Savior', 'bronze', 'Befreie die Hexe Dynaheir aus ihrem Gefängnis.', 'Dynaheir in der Gnollfestung befreien.', 'Entscheidung', True, sammeln='quests')
t('The Stone Cleric', 'bronze', 'Belebe die versteinerte Maid auf dem Karneval von Nashkell wieder.', 'Branwen – „Stein zu Fleisch“ im Tempel von Nashkell ist günstiger als auf dem Jahrmarkt.', 'Gruppe', sammeln='begleiter')
t('Entertained', 'bronze', 'Finde Baeloth den Unterhaltungskünstler und überzeuge ihn, sich deiner Gruppe anzuschließen.', 'Larswood beim südlichen Turm – erscheint erst ab 10.000 EP.', 'Gruppe', sammeln='begleiter')
t("Lover's Sacrifice", 'bronze', 'Schicke Tamoko ins Jenseits.', 'Kapitel 7: Tamoko versprechen, Sarevok zu verschonen – sie greift vor dem Finale an. Schließt „Lover’s Redemption“ aus.', 'Entscheidung', True, sammeln='quests')
t("Lover's Redemption", 'bronze', 'Du hast Tamoko überzeugt, dir zu helfen.', 'Die überzeugenden Antworten wählen – Reaktion von mindestens 15 nötig.', 'Entscheidung', True, sammeln='quests')

EF = OUT / 'kodex' / 'erfolge.json'
if EF.exists():
    ef = {e['name'].lower().replace('\u2019', "'"): e['i'] for e in json.loads(EF.read_text('utf-8'))['eintraege'] if e['i']}
    for tr in T:
        i = ef.get(tr['name'].lower().replace('\u2019', "'"))
        if i: tr['sprite'] = {'url': '/inhalt/baldurs_gate/icons.webp', 'x': i[0], 'y': i[1], 'w': i[2], 'h': i[3]}

trophaeen = {
    'spiel': 'baldurs_gate', 'psn_suche': "Baldur's Gate",
    'forum_url': 'https://www.trophies.de/forum/thema/163668-troph%C3%A4en-leitfaden-baldurs-gate/',
    'standard_version': 'ps4',
    'zusammenfassung': '55 Trophäen · 1 Platin · 2 Gold · 6 Silber · 46 Bronze · offline',
    'gruppen': [{'id': 'haupt', 'name': 'Hauptspiel', 'psn': 'default'}],
    'roadmap': [
        {'titel': 'Durchgang 1 – Geschichtsmodus, alles mitnehmen', 'text': 'Auf „Geschichtsmodus“ (kein Sterben) spielen. Im Prolog alle 14 Lehrer und sechs Aufgaben erledigen, Carbos und Shank besiegen. Vor jeder Entscheidungs-Quest (Silkie, Mantelwald, Ausgrabung, Fischer, Brage, Marl, Dynaheir, Tamoko) manuell speichern, erste Variante holen, neu laden, zweite Variante holen.'},
        {'titel': 'Nebenbei', 'text': 'Begleiter für „All the Options“, Baeloth ab 10.000 EP, Durlags Turm und Aec’Letec, Teleskop stehlen, Ruf hoch (Hero) – „Villain“ und „Oathbreaker“ in einem separaten Spielstand.'},
        {'titel': 'Finale', 'text': 'Vor Sarevok speichern: einmal mit voller, überlebender Gruppe („Leave No Friend Behind“), einmal mit toten Begleitern („Sacrifices Must Be Made“, verbuggt – siehe Tipp).'},
        {'titel': 'Durchgang 2 – Vermächtnis des Bhaal', 'text': 'Neuer Durchgang ab Spielstart auf der höchsten Stufe nur für „Lord of Murder“. Importierter starker Charakter hilft.'},
    ],
    'hinweise': [
        'Die Trophäentitel erscheinen auf PSN englisch – Beschreibungen sind deutsch.',
        'Verpassbar sind vor allem die Entscheidungs-Paare; „Sacrifices Must Be Made“ ist verbuggt.',
        'Tipps in eigenen Worten nach dem trophies.de-Leitfaden – ohne Gewähr.',
    ],
    'trophaeen': T,
}

# ------------------------------------------------------------------ Orte (Siege of Dragonspear)
def O(id, name, text='', region='', pos=None):
    d = {'id': id, 'name': name, 'text': text, 'region': region}
    if pos: d['pos'] = pos; d['karte'] = pos['k']
    return d
orte = {'kategorien': [
    {'id': 'sod', 'name': 'Drachenspeer-Feldzug', 'kurz': 'S', 'farbe': '#c6b38a', 'orte': [
        O('s_burg', 'Burg Drachenspeer', 'Ziel des Feldzugs (BD4000).', 'SoD', D(148, 52)),
        O('s_pass', 'Totenmannspass', "Dead Man's Pass (BD7300).", 'SoD', D(168, 98)),
        O('s_lager', 'Lager der Koalition', 'Coalition Camp (BD3000).', 'SoD', D(152, 145)),
        O('s_fluss', 'Unterirdischer Fluss', 'Underground River (BD5000).', 'SoD', D(255, 97)),
        O('s_hain', 'Blutrindenhain', 'Bloodbark Grove (BD7400).', 'SoD', D(288, 136)),
        O('s_bruecke', 'Boareskyr-Brücke', 'Boareskyr Bridge (BD2000).', 'SoD', D(385, 240)),
        O('s_wyrmwald', 'Wald der Wyrme', 'Forest of Wyrms (BD7200).', 'SoD', D(465, 252)),
        O('s_trollklaue', 'Trollklauenwald', 'Troll Claw Woods (BD7100).', 'SoD', D(385, 295)),
        O('s_kuestenwald', 'Küstenwegwald', 'Coast Way Forest (BD7000).', 'SoD', D(245, 325)),
        O('s_kuestenweg', 'Küstenweg-Übergang', 'Coast Way Crossing (BD1000).', 'SoD', D(322, 340)),
        O('s_baldurstor', 'Baldurs Tor', "Baldur's Gate (BD0010) – Start von Siege of Dragonspear.", 'SoD', D(100, 440)),
    ]},
    {'id': 'stadt', 'name': 'Baldurs Tor (SoD)', 'kurz': '⌂', 'farbe': '#e3c27a', 'orte': [
        O('c_palast', 'Herzogspalast', 'Ducal Palace (BD0010).', 'Baldurs Tor', B(215, 112)),
        O('c_faesser', 'Die drei alten Fässer', 'Three Old Kegs (BD0040).', 'Baldurs Tor', B(240, 104)),
        O('c_elfsong', 'Taverne Elfengesang', 'Elfsong Tavern (BD0020).', 'Baldurs Tor', B(300, 192)),
        O('c_eisenthron', 'Eisenthron', 'Iron Throne (BD0050).', 'Baldurs Tor', B(140, 212)),
        O('c_faust', 'Flammende Faust', 'Flaming Fist (BD0030).', 'Baldurs Tor', B(52, 215)),
    ]},
]}

def write(name, data):
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=1), 'utf-8')
write('spiel.json', spiel); write('trophaeen.json', trophaeen); write('sammeln.json', sammeln); write('karte_orte.json', orte)
print("Baldur's Gate:", len(T), 'Trophäen,', sum(len(k['eintraege']) for k in kategorien), 'Einträge')
