import re
LABEL={'Takes to':'Führt zu','Character':'Figur','Class':'Hintergrund','Background':'Hintergrund','Mission':'Aufgabe','Objective':'Ziel','Objectives':'Ziele',
 'Contains':'Enthält','Required Check':'Benötigte Probe','Disarming Options':'Entschärfen','Reward':'Belohnung','Rewards':'Belohnungen','Requirements':'Voraussetzungen',
 'Requirement':'Voraussetzung','Note':'Hinweis','Notes':'Hinweise','Location':'Ort','Unlocks':'Schaltet frei','Key':'Schlüssel','Enemies':'Gegner','Loot':'Beute',
 'Quest':'Quest','Tip':'Tipp','Effect':'Wirkung','Price':'Preis','Check':'Probe','Options':'Optionen','Solution':'Lösung','How to get':'So erhältst du es','Trader':'Händler','Inventory':'Sortiment'}
WERT={'Gale':'Gale','Shadowheart':'Schattenherz','Wyll':'Wyll','Astarion':'Astarion','Karlach':'Karlach',"Lae'zel":"Lae'zel",'Dark Urge':'Dunkler Drang','The Dark Urge':'Dunkler Drang',
 'Minthara':'Minthara','Halsin':'Halsin','Jaheira':'Jaheira','Minsc':'Minsc','Sage':'Weiser','Folk Hero':'Volksheld','Haunted One':'Spukgeplagter','Outlander':'Außenseiter','Soldier':'Soldat',
 'Acolyte':'Akolyth','Noble':'Adeliger','Charlatan':'Scharlatan','Guild Artisan':'Gildenhandwerker','Entertainer':'Unterhaltungskünstler','Urchin':'Straßenkind','Criminal':'Krimineller',
 'Karlach/Halsin':'Karlach/Halsin'}
ATTR={'Strength':'Stärke','Dexterity':'Geschicklichkeit','Constitution':'Konstitution','Intelligence':'Intelligenz','Wisdom':'Weisheit','Charisma':'Charisma'}
FERT={'Perception':'Wahrnehmung','Survival':'Überlebenskunst','Sleight of Hand':'Fingerfertigkeit','Investigation':'Nachforschungen','Athletics':'Athletik','Arcana':'Arkane Kunde',
 'Religion':'Religion','History':'Geschichte','Nature':'Naturkunde','Medicine':'Heilkunde','Persuasion':'Überzeugen','Deception':'Täuschen','Intimidation':'Einschüchtern',
 'Insight':'Motiv erkennen','Stealth':'Heimlichkeit','Acrobatics':'Akrobatik','Animal Handling':'Mit Tieren umgehen','Performance':'Auftreten'}
FERT.update(ATTR)
R=[
 (r'^Takes to:?\s*⟨L⟩\.?$','Führt zu ⟨L⟩.'),(r'^Goes to (.+?)\.?$',r'Führt zu \1.'),
 (r'^Sold by ⟨L⟩\.?$','Verkauft von ⟨L⟩.'),(r'^Sold by ⟨L⟩ after completing ⟨L⟩\.?$','Verkauft von ⟨L⟩ nach Abschluss von ⟨L⟩.'),
 (r'^Can be (?:purchased|bought) from ?⟨L⟩\.?$','Kann bei ⟨L⟩ gekauft werden.'),(r'^Can be looted (?:off of|from|off) ⟨L⟩\.?$','Kann von ⟨L⟩ erbeutet werden.'),
 (r'^Carried by ⟨L⟩\.?$','Getragen von ⟨L⟩.'),(r'^Unlocks ⟨L⟩\.?$','Öffnet ⟨L⟩.'),(r'^Can be unlocked with ⟨L⟩\.?$','Lässt sich mit ⟨L⟩ öffnen.'),
 (r'^Used to craft ⟨L⟩\.?$','Wird zur Herstellung von ⟨L⟩ benötigt.'),(r'^Inside the ⟨L⟩\.?$','Im Inneren von ⟨L⟩.'),(r'^⟨L⟩\.?$','⟨L⟩'),
 (r'^Can be looted (?:off of|from|off) (.+?)\.?$',r'Kann von \1 erbeutet werden.'),(r'^Sold by (.+?)\.?$',r'Verkauft von \1.'),(r'^Carried by (.+?)\.?$',r'Getragen von \1.'),
 (r'^Can be (?:purchased|bought) from (.+?)\.?$',r'Kann bei \1 gekauft werden.'),
 (r'^[\d\s().,:;-]+$',None),
]
def fert(s):
    for k,v in sorted(FERT.items(),key=lambda x:-len(x[0])): s=re.sub(r'\b'+k+r'\b',v,s)
    return s
def regel(s):
    m=re.match(r'^⟪([^⟫:]+):?⟫:?\s*(.*)$',s)
    if m:
        lab=LABEL.get(m.group(1).strip()); rest=m.group(2).strip()
        if lab is None: return None
        if not rest: return f'⟪{lab}:⟫'
        if rest in WERT: return f'⟪{lab}:⟫ {WERT[rest]}'
        t=regel(rest) if rest!=s else None
        if t: return f'⟪{lab}:⟫ {t}'
        if re.match(r'^[A-Za-z ]+ (DC )?\d+$',rest) or re.match(r'^[A-Za-z ]+ - DC \d+$',rest): return f'⟪{lab}:⟫ '+fert(rest).replace('DC','SG')
        if re.fullmatch(r'⟨L⟩[\s,⟨L⟩and&]*',rest): return f'⟪{lab}:⟫ '+rest.replace(' and ',' und ')
        return ('LAB',lab,rest)
    m=re.match(r'^Requires (?:a |an )?([A-Za-z ]+?) check\.?$',s)
    if m and m.group(1) in FERT: return f'Erfordert eine {FERT[m.group(1)]}-Probe.'
    m=re.match(r'^([A-Za-z ]+?) - DC (\d+)$',s)
    if m and m.group(1) in FERT: return f'{FERT[m.group(1)]} – SG {m.group(2)}'
    for a,b in R:
        if re.match(a,s): return s if b is None else re.sub(a,b,s)
    return None
