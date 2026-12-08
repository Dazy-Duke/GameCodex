"""Erzeugt die Modulseiten (Leitfaden, Sammeln, Bildkarte) für ein Spiel aus einer gemeinsamen Vorlage."""
def page(sid, css, titel, crumb, body, scripts, extra_head=''):
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel} – GameCodex</title>
<link rel="icon" href="/shared/icon-128.png">
{extra_head}<link rel="stylesheet" href="{css}">
<link rel="stylesheet" href="/shared/module.css">
</head>
<body data-spiel="{sid}">
<header class="w-top">
  <a class="back" href="./"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>{crumb}</a>
  <span class="crumb">/ {titel}</span>
  <span class="sp"></span>
  <a class="back" href="/">GameCodex</a>
</header>
{body}
<footer class="w-foot"><span>Copyright (c) 2026 by: Sascha Pick</span><span>GameCodex</span></footer>
<script src="/shared/gc.js"></script>
{scripts}
</body>
</html>
'''
def leitfaden(sid, css, crumb):
    return page(sid, css, 'Trophäenleitfaden', crumb, '<main class="mx-main" id="tr"><div class="mx-panel mx-muted">Lade Leitfaden …</div></main>', '<script src="/shared/trophaeen.js"></script>')
def sammeln(sid, css, crumb):
    return page(sid, css, 'Sammelobjekte', crumb, '<main class="mx-main" id="co"><div class="mx-panel mx-muted">Lade Checkliste …</div></main>', '<script src="/shared/sammeln.js"></script>')
def bildkarte(sid, css, crumb):
    return page(sid, css, 'Interaktive Karte', crumb, '<div class="bk"><aside class="bk-side" id="bkSide"></aside><div id="bkMap" style="position:relative"></div></div>',
                '<script src="/shared/lib/leaflet.js"></script>\n<script src="/shared/bildkarte.js"></script>', '<link rel="stylesheet" href="/shared/lib/leaflet.css">\n').replace('<footer class="w-foot"><span>Copyright (c) 2026 by: Sascha Pick</span><span>GameCodex</span></footer>\n', '')
if __name__ == '__main__':
    import pathlib
    B = pathlib.Path(__file__).resolve().parent.parent / 'app' / 'static' / 'spiele'
    (B / 'witcher3' / 'trophaeen.html').write_text(leitfaden('witcher3', 'witcher.css', 'The Witcher 3'), 'utf-8')
    g = B / 'gothic_remake'; g.mkdir(exist_ok=True)
    (g / 'trophaeen.html').write_text(leitfaden('gothic_remake', 'gothic.css', 'Gothic Remake'), 'utf-8')
    (g / 'sammeln.html').write_text(sammeln('gothic_remake', 'gothic.css', 'Gothic Remake'), 'utf-8')
    (g / 'karte.html').write_text(bildkarte('gothic_remake', 'gothic.css', 'Gothic Remake'), 'utf-8')
    (g / 'truhen.html').write_text(page('gothic_remake', 'gothic.css', 'Truhenschloss-Löser', 'Gothic Remake', '<main id="lp"></main>', '<script src="truhen.js"></script>', open(g / 'truhen.css.inc', encoding='utf-8').read() if (g / 'truhen.css.inc').exists() else ''), 'utf-8')
    s = B / 'skyrim'; s.mkdir(exist_ok=True)
    (s / 'trophaeen.html').write_text(leitfaden('skyrim', 'skyrim.css', 'Skyrim'), 'utf-8')
    (s / 'sammeln.html').write_text(sammeln('skyrim', 'skyrim.css', 'Skyrim'), 'utf-8')
    (s / 'karte.html').write_text(bildkarte('skyrim', 'skyrim.css', 'Skyrim'), 'utf-8')
    b = B / 'baldurs_gate'; b.mkdir(exist_ok=True)
    (b / 'trophaeen.html').write_text(leitfaden('baldurs_gate', 'baldur.css', "Baldur's Gate"), 'utf-8')
    (b / 'sammeln.html').write_text(sammeln('baldurs_gate', 'baldur.css', "Baldur's Gate").replace('Sammelobjekte', 'Gebiete &amp; Begleiter'), 'utf-8')
    (b / 'karte.html').write_text(bildkarte('baldurs_gate', 'baldur.css', "Baldur's Gate"), 'utf-8')
    for name, titel, mid, js in [('kodex', 'Kodex', 'kx', 'kodex.js'), ('atlas', 'Gebietsatlas', 'at', 'atlas.js')]:
        (b / f'{name}.html').write_text(page('baldurs_gate', 'baldur.css', titel, "Baldur's Gate", f'<main class="mx-main" id="{mid}"><div class="mx-panel mx-muted">Lade {titel} …</div></main>', f'<script src="bg_lib.js"></script>\n<script src="{js}"></script>', '<link rel="stylesheet" href="bg_seiten.css">\n'), 'utf-8')
    (b / 'werkzeuge.html').write_text(page('baldurs_gate', 'baldur.css', 'Werkzeuge', "Baldur's Gate", '<main class="mx-main" id="wz"><div class="mx-panel mx-muted">Lade Werkzeuge …</div></main>', '<script src="werkzeuge.js"></script>', '<link rel="stylesheet" href="werkzeuge.css">\n'), 'utf-8')
    b2 = B / 'baldurs_gate_2'; b2.mkdir(exist_ok=True)
    (b2 / 'trophaeen.html').write_text(leitfaden('baldurs_gate_2', 'baldur2.css', "Baldur's Gate II"), 'utf-8')
    (b2 / 'sammeln.html').write_text(sammeln('baldurs_gate_2', 'baldur2.css', "Baldur's Gate II").replace('Sammelobjekte', 'Begleiter &amp; Sammelobjekte'), 'utf-8')
    (b2 / 'loesung.html').write_text(sammeln('baldurs_gate_2', 'baldur2.css', "Baldur's Gate II").replace('Sammelobjekte', 'Lösungsweg').replace('<script src="/shared/sammeln.js">', '<script>window.GC_SAMMEL_DATEI = "loesung";</script>\n<script src="/shared/sammeln.js">'), 'utf-8')
    b3 = B / 'baldurs_gate_3'; b3.mkdir(exist_ok=True)
    k3 = '<link rel="stylesheet" href="/spiel/baldurs_gate/bg_seiten.css">\n<link rel="stylesheet" href="bg3.css">\n'
    (b3 / 'trophaeen.html').write_text(leitfaden('baldurs_gate_3', 'baldur3.css', "Baldur's Gate 3"), 'utf-8')
    (b3 / 'sammeln.html').write_text(sammeln('baldurs_gate_3', 'baldur3.css', "Baldur's Gate 3").replace('Sammelobjekte', 'Gegenstands-Checkliste'), 'utf-8')
    (b3 / 'kodex.html').write_text(page('baldurs_gate_3', 'baldur3.css', 'Kodex', "Baldur's Gate 3", '<main class="mx-main" id="kx"><div class="mx-panel mx-muted">Lade Kodex …</div></main>', '<script src="kodex.js"></script>', k3), 'utf-8')
    (b3 / 'planer.html').write_text(page('baldurs_gate_3', 'baldur3.css', 'Build-Planer', "Baldur's Gate 3", '<main class="mx-main" id="pl"><div class="mx-panel mx-muted">Lade Build-Planer …</div></main>', '<script src="planer.js"></script>', k3), 'utf-8')
    (b3 / 'karte.html').write_text(page('baldurs_gate_3', 'baldur3.css', 'Interaktive Karte', "Baldur's Gate 3", '<div class="bk"><aside class="bk-side" id="bkSide"></aside><div id="bkMap" style="position:relative"></div></div>',
        '<script src="/shared/lib/leaflet.js"></script>\n<script src="karte.js"></script>', '<link rel="stylesheet" href="/shared/lib/leaflet.css">\n' + k3).replace('<footer class="w-foot"><span>Copyright (c) 2026 by: Sascha Pick</span><span>GameCodex</span></footer>\n', ''), 'utf-8')
    g4 = B / 'gta4'; g4.mkdir(exist_ok=True)
    (g4 / 'trophaeen.html').write_text(leitfaden('gta4', 'gta4.css', 'GTA IV'), 'utf-8')
    (g4 / 'sammeln.html').write_text(sammeln('gta4', 'gta4.css', 'GTA IV').replace('Sammelobjekte', 'Sammelobjekte &amp; 100 %'), 'utf-8')
    (g4 / 'loesung.html').write_text(sammeln('gta4', 'gta4.css', 'GTA IV').replace('Sammelobjekte', 'Story-Missionen').replace('<script src="/shared/sammeln.js">', '<script>window.GC_SAMMEL_DATEI = "loesung";</script>\n<script src="/shared/sammeln.js">'), 'utf-8')
    (g4 / 'karte.html').write_text(bildkarte('gta4', 'gta4.css', 'GTA IV'), 'utf-8')
    (g4 / 'cheats.html').write_text(page('gta4', 'gta4.css', 'Cheats', 'GTA IV', '<main class="mx-main" id="ch"><div class="mx-panel mx-muted">Lade Cheats …</div></main>', '<script src="cheats.js"></script>'), 'utf-8')
    f3 = B / 'fallout3'; f3.mkdir(exist_ok=True)
    (f3 / 'trophaeen.html').write_text(leitfaden('fallout3', 'fallout3.css', 'Fallout 3'), 'utf-8')
    (f3 / 'sammeln.html').write_text(sammeln('fallout3', 'fallout3.css', 'Fallout 3'), 'utf-8')
    lb = B / 'lichdom'; lb.mkdir(exist_ok=True)
    (lb / 'trophaeen.html').write_text(leitfaden('lichdom', 'lichdom.css', 'Lichdom: Battlemage').replace('Trophäenleitfaden', 'Platin-Leitfaden'), 'utf-8')
    (lb / 'sammeln.html').write_text(sammeln('lichdom', 'lichdom.css', 'Lichdom: Battlemage').replace('Sammelobjekte', 'Platin-Checkliste'), 'utf-8')
    wt = B / 'wet'; wt.mkdir(exist_ok=True)
    (wt / 'trophaeen.html').write_text(leitfaden('wet', 'wet.css', 'WET').replace('Trophäenleitfaden', 'Platin-Leitfaden'), 'utf-8')
    (wt / 'sammeln.html').write_text(sammeln('wet', 'wet.css', 'WET').replace('Sammelobjekte', 'Platin-Checkliste'), 'utf-8')
    wa = B / 'wanted'; wa.mkdir(exist_ok=True)
    (wa / 'trophaeen.html').write_text(leitfaden('wanted', 'wanted.css', 'Wanted: Weapons of Fate').replace('Trophäenleitfaden', 'Platin-Leitfaden'), 'utf-8')
    (wa / 'sammeln.html').write_text(sammeln('wanted', 'wanted.css', 'Wanted: Weapons of Fate').replace('Sammelobjekte', 'Platin-Checkliste'), 'utf-8')
    s2 = B / 'sacred2'; s2.mkdir(exist_ok=True)
    (s2 / 'trophaeen.html').write_text(leitfaden('sacred2', 'sacred2.css', 'Sacred 2 Remaster').replace('Trophäenleitfaden', 'Platin-Leitfaden'), 'utf-8')
    (s2 / 'kodex.html').write_text(page('sacred2', 'sacred2.css', 'Unique-Kodex', 'Sacred 2 Remaster', '<main id="kx"><div class="mx-panel mx-muted">Lade Kodex …</div></main>', '<script src="kodex.js"></script>', '<link rel="stylesheet" href="kodex.css">\n'), 'utf-8')
    (s2 / 'sammeln.html').write_text(sammeln('sacred2', 'sacred2.css', 'Sacred 2 Remaster').replace('Sammelobjekte', 'Platin-Checkliste'), 'utf-8')
    nb = B / 'naughtybear'; nb.mkdir(exist_ok=True)
    (nb / 'trophaeen.html').write_text(leitfaden('naughtybear', 'naughtybear.css', 'Naughty Bear').replace('Trophäenleitfaden', 'Platin-Leitfaden'), 'utf-8')
    (nb / 'sammeln.html').write_text(sammeln('naughtybear', 'naughtybear.css', 'Naughty Bear').replace('Sammelobjekte', 'Platin-Checkliste'), 'utf-8')
    da = B / 'dao'; da.mkdir(exist_ok=True)
    (da / 'trophaeen.html').write_text(leitfaden('dao', 'dao.css', 'Dragon Age: Origins').replace('Trophäenleitfaden', 'Platin-Leitfaden'), 'utf-8')
    (da / 'kodex.html').write_text(page('dao', 'dao.css', 'Ausrüstungs-Kodex', 'Dragon Age: Origins', '<main id="kx"><div class="mx-panel mx-muted">Lade Kodex …</div></main>', '<script src="kodex.js"></script>', '<link rel="stylesheet" href="kodex.css">\n'), 'utf-8')
    (da / 'sammeln.html').write_text(sammeln('dao', 'dao.css', 'Dragon Age: Origins').replace('Sammelobjekte', 'Platin-Checkliste'), 'utf-8')
    kc = B / 'knightscontract'; kc.mkdir(exist_ok=True)
    (kc / 'trophaeen.html').write_text(leitfaden('knightscontract', 'knightscontract.css', 'Knights Contract').replace('Trophäenleitfaden', 'Platin-Leitfaden'), 'utf-8')
    (kc / 'sammeln.html').write_text(sammeln('knightscontract', 'knightscontract.css', 'Knights Contract').replace('Sammelobjekte', 'Platin-Checkliste'), 'utf-8')
    d2 = B / 'da2'; d2.mkdir(exist_ok=True)
    (d2 / 'trophaeen.html').write_text(leitfaden('da2', 'da2.css', 'Dragon Age II').replace('Trophäenleitfaden', 'Platin-Leitfaden'), 'utf-8')
    (d2 / 'sammeln.html').write_text(sammeln('da2', 'da2.css', 'Dragon Age II').replace('Sammelobjekte', 'Platin-Checkliste'), 'utf-8')
    di = B / 'dai'; di.mkdir(exist_ok=True)
    (di / 'trophaeen.html').write_text(leitfaden('dai', 'dai.css', 'Dragon Age: Inquisition').replace('Trophäenleitfaden', 'Platin-Leitfaden'), 'utf-8')
    (di / 'kodex.html').write_text(page('dai', 'dai.css', 'Ausrüstungs-Kodex', 'Dragon Age: Inquisition', '<main id="kx"><div class="mx-panel mx-muted">Lade Kodex …</div></main>', '<script src="kodex.js"></script>', '<link rel="stylesheet" href="kodex.css">\n'), 'utf-8')
    (di / 'sammeln.html').write_text(sammeln('dai', 'dai.css', 'Dragon Age: Inquisition').replace('Sammelobjekte', 'Platin-Checkliste'), 'utf-8')
    nv = B / 'falloutnv'; nv.mkdir(exist_ok=True)
    (nv / 'trophaeen.html').write_text(leitfaden('falloutnv', 'falloutnv.css', 'Fallout: New Vegas').replace('Trophäenleitfaden', 'Platin-Leitfaden'), 'utf-8')
    (nv / 'sammeln.html').write_text(sammeln('falloutnv', 'falloutnv.css', 'Fallout: New Vegas').replace('Sammelobjekte', 'Platin-Checkliste'), 'utf-8')
    (nv / 'karte.html').write_text(bildkarte('falloutnv', 'falloutnv.css', 'Fallout: New Vegas'), 'utf-8')
    (nv / 'kodex.html').write_text(page('falloutnv', 'falloutnv.css', 'Waffen &amp; Rüstungen', 'Fallout: New Vegas', '<main id="kx"><div class="mx-panel mx-muted">Lade Kodex …</div></main>', '<script src="kodex.js"></script>', '<link rel="stylesheet" href="kodex.css">\n'), 'utf-8')
    ds = B / 'deadspace'; ds.mkdir(exist_ok=True)
    (ds / 'trophaeen.html').write_text(leitfaden('deadspace', 'deadspace.css', 'Dead Space').replace('Trophäenleitfaden', 'Platin-Leitfaden'), 'utf-8')
    (ds / 'sammeln.html').write_text(sammeln('deadspace', 'deadspace.css', 'Dead Space').replace('Sammelobjekte', 'Platin-Checkliste'), 'utf-8')
    d2s = B / 'deadspace2'; d2s.mkdir(exist_ok=True)
    (d2s / 'trophaeen.html').write_text(leitfaden('deadspace2', 'deadspace2.css', 'Dead Space 2').replace('Trophäenleitfaden', 'Platin-Leitfaden'), 'utf-8')
    (d2s / 'sammeln.html').write_text(sammeln('deadspace2', 'deadspace2.css', 'Dead Space 2').replace('Sammelobjekte', 'Platin-Checkliste'), 'utf-8')
    ri = B / 'risen'; ri.mkdir(exist_ok=True)
    (ri / 'trophaeen.html').write_text(leitfaden('risen', 'risen.css', 'Risen').replace('Trophäenleitfaden', 'Platin-Leitfaden'), 'utf-8')
    (ri / 'sammeln.html').write_text(sammeln('risen', 'risen.css', 'Risen').replace('Sammelobjekte', 'Platin-Checkliste'), 'utf-8')
    (ri / 'karte.html').write_text(bildkarte('risen', 'risen.css', 'Risen'), 'utf-8')
    (f3 / 'karte.html').write_text(bildkarte('fallout3', 'fallout3.css', 'Fallout 3'), 'utf-8')
    (f3 / 'kodex.html').write_text(page('fallout3', 'fallout3.css', 'Waffen &amp; Rüstungen', 'Fallout 3', '<main id="kx"><div class="mx-panel mx-muted">Lade Kodex …</div></main>', '<script src="kodex.js"></script>', '<link rel="stylesheet" href="kodex.css">\n'), 'utf-8')
    (f3 / 'loesung.html').write_text(sammeln('fallout3', 'fallout3.css', 'Fallout 3').replace('Sammelobjekte', 'Quests').replace('<script src="/shared/sammeln.js">', '<script>window.GC_SAMMEL_DATEI = "loesung";</script>\n<script src="/shared/sammeln.js">'), 'utf-8')
    print('Seiten erzeugt')
