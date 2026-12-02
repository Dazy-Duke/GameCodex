"""Fallout 3 – Kartendaten (Ödland der Hauptstadt) auf Deutsch.

Quelle der Marker: lostgamer.io/maps/fallout-3 (aus einer HAR-Aufzeichnung extrahiert → tools/fo3_lostgamer.json).
Fundort-Beschreibungen der Fertigkeitsbücher und Wackelköpfe: Fallout-Wiki (fallout.fandom.com/de, CC BY-SA).
Kartenbild: content/fallout3/karten/oedland.jpg (lostgamer-Kacheln Zoom 5, zugeschnitten).
Als Modul von fo3_inhalt.py genutzt; direkt aufgerufen schreibt es content/fallout3/karte_orte.json.
Copyright (c) 2026 by: Sascha Pick
"""
import json, math, pathlib, re

HIER = pathlib.Path(__file__).resolve().parent
LG = json.load(open(HIER / 'fo3_lostgamer.json', encoding='utf-8'))
KARTE = 'oedland'
# Zuschnitt des Kartenbilds (Pixel bei Zoom 5 = Welt/2): links, oben, rechts, unten
CROP = (272, 1328, 16384, 14992)


def norm(x, y):
    px, py = x / 2, y / 2
    return {'k': KARTE, 'x': round((px - CROP[0]) / (CROP[2] - CROP[0]), 5), 'y': round((py - CROP[1]) / (CROP[3] - CROP[1]), 5), 'ca': True, 'genau': True}


ORT = {
    'Abandoned Car Fort': 'Verlassene Autoburg', 'Alien Homing Beacon': 'Alien-Peilsender', 'Anchorage Memorial': 'Anchorage-Gedenkstätte',
    "AntAgonizer's Lair": 'Schlupfwinkel der Ameisterin', 'Arlington Cemetery North': 'Arlington Cemetery Nord', 'Arlington Cemetery South': 'Arlington Cemetery Süd',
    'Arlington Library': 'Bibliothek von Arlington', 'Bethesda Ruins': 'Ruinen von Bethesda', 'Broadcast Tower KB5': 'Sendeturm KB5', 'Broadcast Tower KT8': 'Sendeturm KT8',
    'Broadcast Tower LP8': 'Sendeturm LP8', 'Charnel House': 'Beinhaus', 'Chaste Acres Dairy Farm': 'Chaste Acres Milchwirtschaft', 'Chevy Chase East': 'Chevy Chase Ost',
    'Chevy Chase North': 'Chevy Chase Nord', 'Chryslus Building': 'Chryslus-Gebäude', 'Cliffside Cavern': 'Klippenhöhle', 'Clifftop Shacks': 'Klippenhütten',
    'Corvega Factory': 'Corvega-Fabrik', 'Deathclaw Sanctuary': 'Todeskrallengebiet', 'Dickerson Tabernacle Chapel': 'Dickerson Tabernacle Kapelle',
    'Dunwich Building': 'Dunwich-Gebäude', 'Dupont East': 'Dupont Ost', 'Dupont Northeast': 'Dupont Nordost', 'Dupont Station': 'Dupont Circle Station', 'Dupont West': 'Dupont West',
    'Everglow National Campground': 'Everglow-Campingplatz', 'F.Scott Key Trail & Campground': 'F. Scott Key Pfad und Campingplatz', 'Faded Pomp Estates': 'Gutshof Faded Pomps',
    'Fairfax Ruins': 'Fairfax-Ruinen', 'Falls Church East': 'Falls Church Ost', 'Falls Church Metro': 'Falls Church/Mason Dst Metro', 'Falls Church North': 'Falls Church Nord',
    'Farragut West Metro Station': 'Metrostation Farragut West', 'Five Axles Rest Stop': 'Raststätte Five Axles', 'Flooded Metro': 'Überflutete Metro',
    'Fordham Flash Memorial Field': 'Fordham Flash Gedenkfeld', 'GNR Building Plaza': 'Plaza des GNR-Gebäudes', 'Georgetown East': 'Georgetown Ost', 'Georgetown North': 'Georgetown Nord',
    'Georgetown South': 'Georgetown Süd', 'Germantown Police HQ': 'Polizeihauptquartier von Germantown', 'Greener Pastures Disposal Site': 'Endlagerstätte Greener Pastures',
    'Hallowed Moors Cemetery': 'Hallowed Moors-Friedhof', "Hamilton's Hideaway": 'Hamiltons Schlupfwinkel', 'Irradiated Metro': 'Verstrahlte Metro',
    'Jalbert Brothers Waste Disposal': 'Jalbert Brothers-Abfallentsorgung', 'Jefferson Memorial': 'Jefferson-Denkmal', 'Jury Street Metro Station': 'Jury Street Metro Station',
    "L'Enfant South": "L'Enfant Süd", 'Lincoln Memorial': 'Lincoln-Denkmal', 'MDPL Mass Relay Station': 'MDPL-Massenrelaisstation', 'MDPL-05 Power Station': 'Kraftwerk MDPL-05',
    'MDPL-13 Power Station': 'Kraftwerk MDPL-13', 'MDPL-16 Power Station': 'Kraftwerk MDPL-16', 'MDPL-21 Power Station': 'Kraftwerk MDPL-21', 'Mall Northwest': 'Promenade Nordwest',
    'Mall Southwest': 'Promenade Südwest', 'The Mall Northeast': 'Promenade Nordost', 'Marigold Station': 'Marigold Metro Station', 'Mason Dixon Salvage': 'Mason Dixon-Schrottplatz',
    'Meresti Trainyard': 'Meresti-Güterbahnhof', 'Montgomery County Reservoir': 'Montgomery County-Stausee', 'Moonbeam Outdoor Cinema': 'Moonbeam Autokino',
    'Mount Mabel Campground': 'Mount Mabel-Campingplatz', 'Museum of History': 'Geschichtsmuseum', 'Museum of Technology': 'Technisches Museum',
    'National Guard Depot': 'Depot der Nationalgarde', 'Northwest Seneca Station': 'Station Northwest Seneca', 'Nuka-Cola Plant': 'Nuka Cola-Werk',
    'Our Lady of Hope Hospital': 'Krankenhaus Our Lady of Hope', 'Penn. Ave East': 'Penn. Ave Ost', 'Penn. Ave North': 'Penn. Ave Nord', 'Penn. Ave Northwest': 'Penn. Ave Nordwest',
    'Penn. Ave South': 'Penn. Ave Süd', 'Ranger Compound': "Reilly's Rangers Gelände", 'Reclining Groves Resort Homes': 'Häuser im Reclining Groves Resort',
    'Red Racer Factory': 'Red Racer-Fabrik', 'Regulator HQ': 'Regulatoren-Hauptquartier', 'Relay Tower KX-B8-11': 'Sendeturm KX-B8-11', 'Riverboat Landing': 'Flussschiffanlegestelle',
    'RobCo Facility': 'RobCo-Werk', 'Robot Repair Center': 'Roboterreparaturzentrum', 'Rock Creek Caverns': 'Höhlen von Rock Creek', "Rockbreaker's Last Gas": 'Rockbreakers Last Gas',
    'Roosevelt Academy': 'Roosevelt-Akademie', 'SatCom Array NN-03d': 'SatCom-Schaltmatrix NN-03d', 'SatCom Array NW-05a': 'SatCom-Schaltmatrix NW-05a',
    'SatCom Array NW-07c': 'SatCom-Schaltmatrix NW-07c', 'Scrapyard': 'Schrottplatz', 'Seward Sq. North Metro': 'Seward Sq. Nord Metro', 'Seward Sq. Northwest': 'Seward Sq. Nordwest',
    'Seward Sq. Southeast': 'Seward Sq. Südost', 'Sewer Waystation': 'Kanalisationszwischenbereich', "Smith Casey's Garage": 'Smith Caseys Garage', 'Springvale School': 'Schule von Springvale',
    'Super-Duper Mart': 'Super Duper Mart', 'Takoma Industrial': 'Takoma Industriegebiet', 'Tepid Sewers': 'Lauwarme Abwasserrohre', 'The Capitol Building': 'Das Kapitol',
    'The Citadel': 'Zitadelle', 'The National Archives': 'Nationalarchiv', 'The Silver Lining Drive-In': 'Silver Lining Drive-In', 'The Statesman Hotel': 'Statesman Hotel',
    'The Washington Monument': 'Washington-Monument', 'VAPL-58 Power Station': 'Kraftwerk VAPL-58', 'VAPL-66 Power Station': 'Kraftwerk VAPL-66', 'VAPL-84 Power Station': 'Kraftwerk VAPL-84',
    'Vault-Tec Headquarters': 'Vault-Tec-Hauptsitz', 'Vernon Square East': 'Vernon Square Ost', 'Vernon Square North': 'Vernon Square Nord', 'WKML Broadcast Station': 'WKML-Sendestation',
    'Warrington Trainyard': 'Warrington-Güterbahnhof', 'Wheaton Armory': 'Waffenhaus Wheaton', 'White House': 'Weißes Haus', "Wilhelm's Wharf": "Wilhelm's Kai", 'Yao Guai Tunnels': 'Yao-Guai-Tunnel',
    # Beschriftungen (Siedlungen)
    "Agatha's House": 'Agathas Haus', 'Arlington National Cemetery': 'Arlington-Nationalfriedhof', "Dukov's Place": 'Dukovs Wohnung', 'Republic of Dave': 'Republik Dave',
    'Temple of the Union': 'Tempel der Einheit', 'Germantown Police Headquarters': 'Polizeihauptquartier von Germantown', 'The Mall': 'Die Promenade',
    'The Capital Wasteland': 'Ödland der Hauptstadt', 'Potomac River': 'Potomac', 'Washington, D.C.': 'Washington, D.C.',
}


def ort(en):
    return ORT.get(en, en)


TXT = {
    'A Corvega car factory held by raiders.': 'Corvega-Autofabrik, besetzt von Raidern.', 'A National Guard armory.': 'Waffenkammer der Nationalgarde.',
    'A National Guard depot with a sealed armory.': 'Depot der Nationalgarde mit versiegelter Waffenkammer.', 'A RobCo robot factory.': 'Roboterfabrik von RobCo.',
    'A Vault run as a cloning experiment.': 'Vault für ein Klon-Experiment.', 'A Vault whose residents were dosed with psychoactive gas.': 'Vault, deren Bewohner mit psychoaktivem Gas behandelt wurden.',
    'A Vault whose residents were subjected to white noise experiments.': 'Vault mit Experimenten mit weißem Rauschen an den Bewohnern.', 'A campground.': 'Campingplatz.',
    'A cave crawling with deathclaws.': 'Höhle voller Todeskrallen.', 'A crashed alien craft whose beacon leads to Mothership Zeta.': 'Abgestürztes Alien-Schiff – der Peilsender führt zu Mothership Zeta.',
    'A factory that made Red Racer tricycles.': 'Fabrik der Red-Racer-Dreiräder.', 'A flooded metro station.': 'Überflutete Metrostation.',
    'A food processing plant that was a front for Chinese spies.': 'Lebensmittelfabrik – Tarnung für chinesische Spione.', 'A fort built from wrecked cars.': 'Festung aus Autowracks.',
    'A fort held by the Brotherhood Outcasts.': 'Festung der Ausgestoßenen der Bruderschaft.', 'A garage over the entrance to Vault 112.': 'Garage über dem Eingang zu Vault 112.',
    'A ghoul-infested office building with an eerie secret.': 'Bürogebäude voller Ghule mit unheimlichem Geheimnis.', 'A hill riddled with tunnels.': 'Hügel voller Tunnel.',
    'A hospital held by super mutants.': 'Krankenhaus, besetzt von Supermutanten.', "A hotel where Reilly's Rangers are trapped.": "Hotel, in dem Reilly's Rangers festsitzen.",
    'A memorial to the Battle of Anchorage, with a facility beneath it.': 'Denkmal der Schlacht um Anchorage mit Anlage darunter.', 'A metro station by the Anacostia River.': 'Metrostation am Anacostia.',
    'A metro station flooded with radiation.': 'Verstrahlte Metrostation.', 'A metro station on the way into downtown D.C.': 'Metrostation auf dem Weg in die Innenstadt von D.C.',
    "A metro station where Grayditch's fire ants nest.": 'Metrostation mit dem Nest der Feuerameisen von Grayditch.', 'A metro station.': 'Metrostation.',
    'A military base with an experimental weapons bunker.': 'Militärbasis mit Bunker für experimentelle Waffen.', 'A museum of pre-war technology.': 'Museum für Vorkriegstechnik.',
    'A museum that houses Underworld, a city of ghouls.': 'Museum mit Underworld, der Stadt der Ghule.', 'A network of caves.': 'Höhlensystem.',
    'A police station held by super mutants.': 'Polizeiwache, besetzt von Supermutanten.', 'A power station on the MDPL grid.': 'Kraftwerk im MDPL-Netz.',
    'A power station on the VAPL grid.': 'Kraftwerk im VAPL-Netz.', 'A pre-war cemetery.': 'Vorkriegsfriedhof.', 'A pre-war drive-in cinema.': 'Autokino aus der Vorkriegszeit.',
    'A public library with an archive of pre-war books.': 'Öffentliche Bibliothek mit Archiv voller Vorkriegsbücher.', 'A radio broadcast station.': 'Radiosender.',
    'A radio broadcast tower.': 'Sendeturm.', 'A radio relay tower.': 'Funk-Relaisturm.', 'A radioactive waste dump.': 'Deponie für radioaktiven Abfall.',
    'A relay station on the MDPL power grid.': 'Relaisstation im MDPL-Stromnetz.', 'A reservoir and its pumping station.': 'Stausee mit Pumpstation.', 'A river crossing.': 'Flussübergang.',
    'A riverside wharf with tunnels beneath it.': 'Kai am Fluss mit Tunneln darunter.', 'A roadside rest stop.': 'Raststätte an der Straße.',
    "A robot repair shop, now the Mechanist's base.": 'Roboterwerkstatt, jetzt Basis des Mechanisten.', 'A ruined chapel.': 'Zerstörte Kapelle.', 'A ruined dairy farm.': 'Zerstörte Milchfarm.',
    'A ruined diner.': 'Zerstörtes Diner.', 'A ruined gas station.': 'Zerstörte Tankstelle.', 'A ruined house.': 'Zerstörtes Haus.', 'A ruined housing estate.': 'Zerstörte Wohnsiedlung.',
    'A ruined neighbourhood with a metro station.': 'Zerstörtes Viertel mit Metrostation.', 'A ruined roadside bed and breakfast.': 'Zerstörte Pension an der Straße.',
    'A ruined school.': 'Zerstörte Schule.', 'A ruined sports field.': 'Zerstörter Sportplatz.', 'A ruined town overrun by deathclaws.': 'Zerstörte Stadt voller Todeskrallen.',
    'A ruined town sown with mines and watched by a sniper.': 'Zerstörte Stadt voller Minen, bewacht von einem Scharfschützen.', 'A ruined town with a metro station.': 'Zerstörte Stadt mit Metrostation.',
    'A salvage yard.': 'Schrottplatz.', 'A satellite communications array.': 'Satelliten-Kommunikationsanlage.', 'A school held by raiders.': 'Schule, besetzt von Raidern.',
    'A sewer junction where Talon Company camps.': 'Kanalknoten mit Lager der Talon Company.', 'A slaver stronghold in a ruined shopping mall.': 'Sklavenhändler-Festung in einem zerstörten Einkaufszentrum.',
    'A supermarket held by raiders.': 'Supermarkt, besetzt von Raidern.', 'A trail and campground.': 'Wanderweg mit Campingplatz.',
    'A trainyard home to the Family, a band of cannibals.': 'Güterbahnhof der „Familie“, einer Kannibalenbande.', 'A trainyard with tunnels beneath it.': 'Güterbahnhof mit Tunneln darunter.',
    'A walled scrapyard.': 'Ummauerter Schrottplatz.', 'A waste disposal site.': 'Abfallentsorgung.', 'An apartment building.': 'Wohnhaus.',
    'An industrial district in the ruins of Takoma.': 'Industriegebiet in den Ruinen von Takoma.', 'Caves used as a raider outpost.': 'Höhlen als Raider-Außenposten.',
    "Galaxy News Radio's studio, guarded by the Brotherhood.": 'Studio von Galaxy News Radio, bewacht von der Bruderschaft.', 'Sewer tunnels beneath the city.': 'Abwassertunnel unter der Stadt.',
    'Shacks on a clifftop, with caves below.': 'Hütten auf einer Klippe mit Höhlen darunter.', "Talon Company's headquarters.": 'Hauptquartier der Talon Company.',
    "The Brotherhood of Steel's base, in the ruins of the Pentagon.": 'Basis der Stählernen Bruderschaft in den Ruinen des Pentagons.',
    'The Capitol, fought over by super mutants and Talon Company.': 'Das Kapitol – umkämpft von Supermutanten und Talon Company.', "The Enclave's base inside a mountain.": 'Basis der Enklave in einem Berg.',
    'The Nuka-Cola bottling plant, overrun by mirelurks.': 'Nuka-Cola-Abfüllwerk, überrannt von Mirelurks.', 'The Vault the Lone Wanderer grew up in.': 'Die Vault, in der der einsame Wanderer aufwuchs.',
    'The Vault where super mutants are made with FEV.': 'Vault, in der mit FEV Supermutanten erschaffen werden.', "The base of Reilly's Rangers, a band of mercenaries.": "Basis von Reilly's Rangers, einer Söldnertruppe.",
    'The headquarters of the Regulators, a band of bounty hunters.': 'Hauptquartier der Regulatoren, einer Kopfgeldjägertruppe.', 'The home of Project Purity, the water purifier.': 'Sitz von Projekt Reinheit, dem Wasseraufbereiter.',
    'The home of the Declaration of Independence.': 'Aufbewahrungsort der Unabhängigkeitserklärung.', "The hub of D.C.'s metro.": 'Knotenpunkt der Metro von D.C.',
    'The lair of the AntAgonizer, beneath Canterbury Commons.': 'Versteck der Ameisterin unter Canterbury Commons.', 'The memorial to Abraham Lincoln, held by slavers.': 'Lincoln-Denkmal, besetzt von Sklavenhändlern.',
    'The monument the Brotherhood uses to relay Galaxy News Radio.': 'Monument, über das die Bruderschaft Galaxy News Radio weiterleitet.',
    'The offices of Chryslus Motors, with a shelter beneath.': 'Büros von Chryslus Motors mit Schutzraum darunter.', 'The offices of Hubris Comics.': 'Verlagsgebäude von Hubris Comics.',
    'The ruined town outside Vault 101.': 'Zerstörte Stadt vor Vault 101.', 'The ruins of Bethesda, its offices held by raiders.': 'Ruinen von Bethesda – die Büros sind von Raidern besetzt.',
    'The ruins of the White House.': 'Ruinen des Weißen Hauses.', 'Tunnels home to yao guai.': 'Tunnel voller Yao Guai.', "Vault-Tec's head offices.": 'Firmenzentrale von Vault-Tec.',
    'Where the Duchess Gambit sails for Point Lookout.': 'Hier legt die Herzogin Gambit nach Point Lookout ab.',
}


def text(en):
    if not en:
        return ''
    m = re.match(r"A way into (?:the )?(.+), in the ruins of Washington, D\.C\.", en)
    if m:
        return f'Zugang nach {ort(m.group(1)).replace("National Mall", "Die Promenade")} in den Ruinen von Washington, D.C.'
    return TXT.get(en, en)


# Innenbereiche (Zellennamen): nur allgemeine Wörter übersetzen, Eigennamen bleiben
ZELLE = [('Abandoned Shack', 'Verlassene Hütte'), ('Abandoned Tent', 'Verlassenes Zelt'), ('Abandoned Home', 'Verlassenes Heim'), ('Abandoned Residence', 'Verlassenes Wohnhaus'),
         ('Power Substation', 'Umspannwerk'), ('Drainage Chamber', 'Abflusskammer'), ('Factory Floor', 'Fabrikhalle'), ('Living Quarters', 'Wohnquartiere'),
         ('Offices and Cafeteria', 'Büros und Kantine'), ('Office Building', 'Bürogebäude'), ('Offices', 'Büros'), ('Office', 'Büro'), ('Lower Level', 'untere Ebene'),
         ('Sealed Cistern', 'Verschlossene Zisterne'), ('Weapons Lab', 'Waffenlabor'), ('Science Lab', 'Labor'), ('Engine Room', 'Maschinenraum'), ('Engineering Core', 'Maschinenkern'),
         ('Empty House', 'Leeres Haus'), ('Makeshift Shack', 'Behelfshütte'), ("'s House", 's Haus'), (' House', '-Haus'), ('Sewer Entrance', 'Kanaleingang'), ('Sunken Sewer', 'Versunkener Abwasserkanal'),
         ('Dry Sewer', 'Trockener Abwasserkanal'), ('Tepid Sewer', 'Lauwarme Abwasserrohre'), ('Sewer', 'Kanalisation'), ('Utility Tunnels', 'Versorgungstunnel'), ('Utility', 'Versorgungsbereich'),
         ('Bomb Storage', 'Bombenlager'), ('Launch Control Bunker', 'Abschusskontrollbunker'), ('Personnel Offices', 'Personalbüros'), ('Bunker', 'Bunker'),
         ('Damp Cave', 'Feuchte Höhle'), ('Yao Guai Cave', 'Yao-Guai-Höhle'), ('Yao Guai Den', 'Yao-Guai-Bau'), ('Sunken Chambers', 'Versunkene Kammern'), ('Grain Silo', 'Getreidesilo'),
         ('Reactor Chamber', 'Reaktorkammer'), ('Conference Hall', 'Konferenzsaal'), ('Sound Testing', 'Tonprüfung'), ('Archival Strongroom', 'Archiv-Tresorraum'),
         ('Archives Sub-Basement', 'Archiv-Untergeschoss'), ('Archival Secure Wing East', 'Gesicherter Archivflügel Ost'), ('Lower Halls', 'untere Hallen'), ('Entrance', 'Eingang'),
         ('West Wing', 'Westflügel'), ('Atrium', 'Atrium'), ('Mirelurk Nesting Hole', 'Mirelurk-Brutstätte'), ("Queen Ant's Hatchery", 'Brutstätte der Ameisenkönigin'),
         ('Hall of Columns', 'Säulenhalle'), ('Virulent Underchambers', 'Verseuchte Unterkammern'), ('Derelict Power Plant', 'Verlassenes Kraftwerk'), ('Power Station', 'Kraftwerk'),
         ('Southern Shack', 'Südliche Hütte'), ('Northern Shack', 'Nördliche Hütte'), ('Car Dealership', 'Autohaus'), ('Auto Shop', 'Autowerkstatt'), ('Townhome', 'Stadthaus'),
         ('Top Floor', 'oberstes Stockwerk'), ('Ground Floor', 'Erdgeschoss'), ('Basement', 'Keller'), ('2nd Lvl', '2. Ebene'), ('Level 2', 'Ebene 2'), ('Restaurant', 'Restaurant'),
         ('Mid Level', 'mittlere Ebene'), ('Penthouse Suites', 'Penthouse-Suiten'), ('Empty Suite', 'leere Suite'), ('Talon Company Camp', 'Lager der Talon Company'),
         ('Satellite Facility', 'Satellitenanlage'), ('Depot Training Wing', 'Ausbildungsflügel des Depots'), ('Depot Offices', 'Büros des Depots'), ('Metro Junction', 'Metro-Knotenpunkt'),
         ('Commanding Officer\'s Quarters', 'Quartier des Kommandanten'), ('CO Quarters', 'Offiziersquartiere'), ('Museum of Dave', 'Museum von Dave'), ('Bridge Tower', 'Brückenturm'),
         ('Cloning Lab', 'Klonlabor'), ('Raider Outpost', 'Raider-Außenposten'), ('Outpost', 'Außenposten'), ('Hotel', 'Hotel'), ('Factory', 'Fabrik'), ('The Great Chamber', 'Die große Kammer'),
         ('The Bridge', 'Die Brücke'), ('Midship Deck', 'Mitteldeck'), ('Rivet City Market', 'Markt von Rivet City'), ('Memorial Maintenance Room', 'Wartungsraum des Denkmals'),
         ('Memorial Service Entrance', 'Wartungseingang des Denkmals'), ('Maintenence and Evacuation Tunnel', 'Wartungs- und Evakuierungstunnel')]


def zelle(en):
    if not en:
        return ''
    if en in ORT:
        return ORT[en]
    s = en
    for a, b in ZELLE:
        s = s.replace(a, b)
    return s


FERT = {'Strength': 'Stärke', 'Perception': 'Wahrnehmung', 'Endurance': 'Ausdauer', 'Charisma': 'Charisma', 'Intelligence': 'Intelligenz', 'Agility': 'Beweglichkeit',
        'Luck': 'Glück', 'Barter': 'Feilschen', 'Big Guns': 'Große Waffen', 'Energy Weapons': 'Energiewaffen', 'Explosives': 'Sprengstoff', 'Lockpick': 'Dietrich',
        'Medicine': 'Medizin', 'Melee Weapons': 'Nahkampfwaffen', 'Melee': 'Nahkampfwaffen', 'Repair': 'Reparieren', 'Science': 'Wissenschaft', 'Small Guns': 'Kleine Waffen',
        'Sneak': 'Schleichen', 'Speech': 'Sprache', 'Unarmed': 'Waffenlos'}
BUCH = {'Science': 'Großes Buch der Wissenschaften', 'Sneak': 'Chinesische Armee: Trainingshandbuch für Spezialeinsätze', 'Medicine': 'Washingtoner Zeitschrift für Innere Medizin',
        'Repair': 'Deans Buch der Elektronik', 'Explosives': 'Deckung!', 'Melee Weapons': 'Grognak der Barbar', 'Small Guns': 'Pistolen und Patronen', 'Speech': 'Lügen wie im Kongress',
        'Energy Weapons': 'Nikola Tesla und Sie', 'Unarmed': 'Pugilismus Aktuell', 'Barter': 'Geschichten eines Dörrfleischverkäufers aus Junktown', 'Lockpick': 'Die moderne Zuhaltung',
        'Big Guns': 'US Army: 30 praktische Rezepte für den Flammenwerfer'}
UNIK = {'Atomic Pulverizer': 'Atomzerstäuber', 'Board of Education': 'Lehrstock', 'Burnmaster': 'Hochleistungsofen', 'Destabilizer': 'Destabilisator',
        'Electro-Suppressor': 'Elektrounterdrücker', 'Experimental MIRV': 'Experimentelles MIRV', 'Fisto!': 'Fisto!', "Highwayman's Friend": 'Wegelagerers Freund',
        'Miss Launcher': 'Raketenwegwerfer', 'The Break': 'Carambolage', 'The Shocker': 'Der Schocker', 'The Tenderizer': 'Der Zartmacher', 'Vengeance': 'Rache'}
SCHALT = {'Bottlecap Mine': 'Kronkorkenmine', 'Dart Gun': 'Pfeilpistole', 'Deathclaw Gauntlet': 'Todeskrallen-Handschuh', 'Nuka-Grenade': 'Nuka-Granate',
          'Railway Rifle': 'Gleisgewehr', 'Rock-It Launcher': 'Rock-It-Werfer', 'Shishkebab': 'Rösti'}
LOC_KAT = {'Vaults': ('vaults', 'Vaults', '#ffd84a', 'V'), 'Military': ('militaer', 'Militär', '#ff8c5a', 'M'), 'Ruins': ('ruinen', 'Ruinen', '#c9b48a', 'R'),
           'Metro Stations': ('metro', 'Metrostationen', '#7fb2ff', 'U'), 'Monuments': ('monumente', 'Monumente & Gebäude in D.C.', '#e6e6e6', 'D'),
           'Buildings': ('gebaeude', 'Gebäude', '#d0d0d0', 'G'), 'Industry': ('industrie', 'Industrie & Sendetürme', '#b0a0ff', 'I'), 'Caves': ('hoehlen', 'Höhlen', '#a0805a', 'H'),
           'Encampments': ('lager', 'Lager & Hütten', '#d8c070', 'L'), 'Natural Landmarks': ('natur', 'Landschaft', '#7fd28a', 'N'), 'Sewers': ('kanal', 'Kanalisation', '#8fa0a0', 'K')}


def slug(s):
    s = s.lower().replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


ORTE = [o for o in LG['orte'] if o['gruppe'] == 'Locations']
SIEDL = [b for b in LG['beschriftungen'] if b['kind'] == 'town']
ALLE_ORTE = [(ort(o['name']), o['x'], o['y']) for o in ORTE] + [(ort(b['text']), b['x'], b['y']) for b in SIEDL]


def naechster(x, y):
    return min(ALLE_ORTE, key=lambda o: (o[1] - x) ** 2 + (o[2] - y) ** 2)[0]


def fundtext(o):
    t = []
    if o.get('foundIn'):
        z = zelle(o['foundIn'])
        if z != naechster(o['x'], o['y']):
            t.append(f'Innenbereich: {z}')
    t.append(f'Nahe: {naechster(o["x"], o["y"])}')
    return ' · '.join(t)


def sammel(kat):
    return [o for o in LG['orte'] if o['kat'] == kat]


def pos_wackelkopf(attr_en):
    for o in sammel('Bobbleheads'):
        if o['name'] == f'{attr_en} Bobblehead':
            return norm(o['x'], o['y']), o
    return None, None


def pos_schaltplan(en):
    for o in sammel('Schematics'):
        if o['name'] == f'{en} Schematics':
            return norm(o['x'], o['y']), o
    return None, None


def sauber(t):
    t = re.sub(r'\s+([,.;:!?)])', r'\1', t).replace(" 's ", "'s ").replace('( ', '(')
    return re.sub(r'\s+', ' ', t).strip()


def vgl(s):
    return re.sub(r'[^a-z0-9]', '', s.lower().replace('-', '').replace('gebaeude', 'gebäude'))


def karte_orte():
    kat = []
    sied = {}
    for b in SIEDL:
        n = ort(b['text'])
        if any(vgl(n) == vgl(ort(o['name'])) for o in ORTE):
            continue
        sied.setdefault(n, b)
    kat.append({'id': 'siedlungen', 'name': 'Siedlungen & Orte', 'kurz': '⌂', 'farbe': '#7cff9a',
                'orte': [{'id': 'o_' + slug(n), 'name': n, 'text': '', 'pos': norm(b['x'], b['y']), 'karte': KARTE} for n, b in sorted(sied.items())]})
    for en, (kid, name, farbe, kurz) in LOC_KAT.items():
        os_ = [o for o in ORTE if o['kat'] == en]
        kat.append({'id': kid, 'name': name, 'kurz': kurz, 'farbe': farbe,
                    'orte': [{'id': 'o_' + slug(o['name']), 'name': ort(o['name']), 'text': text(o.get('text', '')), 'pos': norm(o['x'], o['y']), 'karte': KARTE}
                             for o in sorted(os_, key=lambda o: ort(o['name']))]})
    kat.append({'id': 'unikate', 'name': 'Einzigartige Waffen', 'kurz': '★', 'farbe': '#ffb347',
                'orte': [{'id': 'u_' + slug(o['name']), 'name': UNIK.get(o['name'], o['name']), 'text': fundtext(o), 'pos': norm(o['x'], o['y']), 'karte': KARTE}
                         for o in sammel('Unique Weapons')]})
    # Fertigkeitsbücher: deutsche Fundortbeschreibung aus dem Wiki zuordnen (gleiches Buch, gleiche nächste Kartenmarkierung)
    wiki = json.load(open(HIER / 'fo3_buecher_de.json', encoding='utf-8'))
    frei = [list(r) + [False] for r in wiki]
    buecher, n = [], {}
    for o in sorted(sammel('Skill Books'), key=lambda o: (o.get('skill') or '', o['x'])):
        sk = o.get('skill') or ''
        titel = BUCH.get(sk) or {'Big Book of Science': BUCH['Science']}.get(o['name'], o['name'])
        nah = naechster(o['x'], o['y'])
        beschr = ''
        for r in frei:
            if not r[3] and r[0] == titel and (vgl(r[1]) == vgl(nah) or vgl(nah) in vgl(r[1]) or vgl(r[1]) in vgl(nah)):
                beschr, r[3] = sauber(r[2]), True
                break
        n[titel] = n.get(titel, 0) + 1
        buecher.append({'id': f'fb_{slug(sk or titel)}_{n[titel]:02d}', 'name': titel, 'text': ' · '.join(x for x in [f'+1 {FERT.get(sk, sk)}' if sk else '', beschr or fundtext(o)] if x),
                        'region': FERT.get(sk, ''), 'pos': norm(o['x'], o['y']), 'karte': KARTE})
    kat.append({'id': 'buecher', 'name': 'Fertigkeitsbücher', 'kurz': 'B', 'farbe': '#e8d68a', 'orte': buecher})
    kat.append({'id': 'quantum', 'name': 'Nuka-Cola Quantum (einzelne Flaschen)', 'kurz': 'Q', 'farbe': '#4fc3ff',
                'orte': [{'id': f'nq_{i + 1:03d}', 'name': f'Nuka-Cola Quantum {i + 1}', 'text': fundtext(o), 'pos': norm(o['x'], o['y']), 'karte': KARTE}
                         for i, o in enumerate(sorted(sammel('Nuka-Cola Quantum'), key=lambda o: (naechster(o['x'], o['y']), o['x'])))]})
    kat.append({'id': 'werkbaenke', 'name': 'Werkbänke', 'kurz': 'W', 'farbe': '#9fe0ff',
                'orte': [{'id': f'wb_{i + 1:02d}', 'name': 'Werkbank', 'text': fundtext(o), 'pos': norm(o['x'], o['y']), 'karte': KARTE} for i, o in enumerate(sammel('Workbenches'))]})
    zugeordnet = sum(1 for r in frei if r[3])
    return {'quelle': 'lostgamer.io (Marker), Fallout-Wiki (Fundortbeschreibungen)', 'kategorien': kat}, zugeordnet


if __name__ == '__main__':
    d, z = karte_orte()
    out = HIER.parent / 'content' / 'fallout3' / 'karte_orte.json'
    json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(' · '.join(f"{k['name']} {len(k['orte'])}" for k in d['kategorien']), f'| Buchbeschreibungen zugeordnet: {z}')
    rest = sorted({o['name'] for o in ORTE if o['name'] not in ORT and o['name'] == ort(o['name'])})
    print('unübersetzt (Eigennamen):', len(rest))
