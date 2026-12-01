// Baldur's Gate – Gebietsatlas: alle Gebiete mit Behältern, Beute, Personen, Händlern und Ausgängen + Gegenstandssuche
// Daten: baldursgateee.th.gl. Copyright (c) 2026 by: Sascha Pick
(function () {
  'use strict';
  var root = document.getElementById('at'), esc = BG.esc;
  var A = null, items = null, cur = null, q = '', such = '', nurBeute = false, sodAn = true;
  var st = GC.store('baldurs_gate', 'atlas');
  var REIHE = ['companion', 'store', 'inn', 'tavern', 'temple', 'ground_item', 'container', 'npc', 'townsfolk', 'map_note', 'travel_ambush', 'exit'];
  var SYM = { companion: '♛', store: '⚖', inn: '🛏', tavern: '🍺', temple: '✚', ground_item: '◆', container: '▣', npc: '☗', townsfolk: '☺', map_note: '✎', travel_ambush: '⚔', exit: '➜' };

  function gebiet(code) { return A.gebiete.filter(function (g) { return g.code === code; })[0]; }
  function hatBeute(g) { return g.m.some(function (m) { return (m[0] === 'container' || m[0] === 'ground_item') && /\/db\/inventory\//.test(m[2]); }); }
  function navListe() {
    var s = q.toLowerCase(), reg = {};
    A.gebiete.forEach(function (g) {
      if (!sodAn && g.sod) return;
      if (s && g.name.toLowerCase().indexOf(s) < 0 && g.code.toLowerCase().indexOf(s) < 0) return;
      if (nurBeute && !hatBeute(g)) return;
      (reg[g.region] = reg[g.region] || []).push(g);
    });
    var besucht = st.all();
    return Object.keys(reg).sort(function (a, b) { return a.localeCompare(b, 'de'); }).map(function (r) {
      var l = reg[r], offen = l.some(function (g) { return g.code === cur; }) || !!s;
      return '<details class="at-reg"' + (offen ? ' open' : '') + '><summary>' + esc(r) + ' <small>' + l.length + '</small></summary>' + l.map(function (g) {
        return '<a class="at-g' + (g.code === cur ? ' on' : '') + (besucht[g.code] ? ' ok' : '') + '" href="#' + g.code + '"><span>' + esc(g.name.indexOf(':') > 0 ? g.name.split(':').slice(1).join(':').trim() : g.name) + '</span><small>' + g.code + '</small></a>';
      }).join('') + '</details>';
    }).join('') || '<p class="mx-muted">Kein Gebiet gefunden.</p>';
  }
  function gebietHtml(g) {
    if (!g) return '<div class="at-start perg"><h2>Gebietsatlas der Schwertküste</h2><p>' + A.gebiete.length + ' Gebiete mit allen Behältern samt Inhalt, Gegenständen am Boden, Personen, Begleitern, Händlern und Ausgängen. Links ein Gebiet wählen – oder oben nach einem Gegenstand suchen, um zu sehen, wo er liegt.</p></div>';
    var gr = {}; g.m.forEach(function (m) { (gr[m[0]] = gr[m[0]] || []).push(m); });
    var zahl = REIHE.filter(function (t) { return gr[t]; }).map(function (t) { return '<a href="#' + g.code + '/' + t + '" class="at-z" data-sp="' + t + '"><b>' + SYM[t] + '</b>' + esc(A.typen[t] || t) + ' <small>' + gr[t].length + '</small></a>'; }).join('');
    var bes = !!st.get(g.code);
    var h = '<header class="at-kopf">' + (g.bild ? '<div class="at-bild" style="background-image:url(/inhalt/baldurs_gate/gebiete/' + g.code + '.webp)"></div>' : '') +
      '<div class="at-titel"><span class="at-code">' + g.code + (g.sod ? ' · Siege of Dragonspear' : '') + '</span><h2>' + esc(g.name) + '</h2>' +
      '<button class="btn' + (bes ? ' gold' : '') + '" data-besucht>' + (bes ? '✓ Erkundet' : 'Als erkundet markieren') + '</button></div></header><nav class="at-zahlen">' + zahl + '</nav>';
    REIHE.forEach(function (t) {
      if (!gr[t]) return;
      h += '<section class="at-sek" id="sek-' + t + '"><h3>' + SYM[t] + ' ' + esc(A.typen[t] || t) + ' <small>' + gr[t].length + '</small></h3><div class="at-cards' + (t === 'exit' ? ' klein' : '') + '">' + gr[t].map(function (m) {
        return '<article class="at-card"><h4>' + esc(m[1] || '–') + '<small>' + m[3] + ' / ' + m[4] + '</small></h4>' + (m[2] ? '<div class="at-d">' + BG.md(m[2]).replace(/href="#?([A-Z]{2}\d{4})"/g, 'href="#$1"') + '</div>' : '') + '</article>';
      }).join('') + '</div></section>';
    });
    if (!g.m.length) h += '<p class="mx-muted">Für dieses Gebiet sind keine Einträge erfasst.</p>';
    return h;
  }
  function suche() {
    if (!such || such.length < 2) return '';
    var s = such.toLowerCase(), f = items.eintraege.filter(function (e) { return e.name.toLowerCase().indexOf(s) >= 0; }).slice(0, 12);
    return '<div class="at-treffer perg">' + (f.length ? f.map(function (e) {
      var o = (BG._fi.items[e.id] || []);
      return '<div class="at-tr">' + BG.icon(e.i, 30) + '<div><a href="kodex.html#gegenstaende/' + e.id + '"><b>' + esc(e.name) + '</b></a> <small>' + (o.length ? o.length + ' Fundort' + (o.length > 1 ? 'e' : '') : 'kein fester Fundort') + '</small>' +
        (o.length ? '<div class="at-tro">' + o.slice(0, 8).map(function (x) { return '<a href="#' + x.code + '">' + esc(x.gebiet) + '</a>'; }).join('') + (o.length > 8 ? '<span>+' + (o.length - 8) + '</span>' : '') + '</div>' : '') + '</div></div>';
    }).join('') : '<p>Kein Gegenstand gefunden.</p>') + '</div>';
  }
  function render() {
    var g = cur ? gebiet(cur) : null;
    root.innerHTML = '<div class="at-top"><input class="mx-input at-such" placeholder="Gegenstand finden – z. B. Gürtel, Ring, Handbuch …" value="' + esc(such) + '"><div id="attr">' + suche() + '</div></div>' +
      '<div class="at-wrap"><aside class="mx-panel at-nav"><input class="mx-input at-q" placeholder="Gebiet suchen …" value="' + esc(q) + '">' +
      '<label class="at-opt"><input type="checkbox" data-opt="beute"' + (nurBeute ? ' checked' : '') + '> nur Gebiete mit Beute</label>' +
      '<label class="at-opt"><input type="checkbox" data-opt="sod"' + (sodAn ? ' checked' : '') + '> Siege of Dragonspear zeigen</label>' +
      '<div class="at-liste">' + navListe() + '</div></aside><section class="at-main">' + gebietHtml(g) + '</section></div>' +
      '<p class="mx-muted kx-quelle">Daten: baldursgateee.th.gl · Koordinaten in Spielpixeln des jeweiligen Gebiets.</p>';
    var on = root.querySelector('.at-g.on'); if (on) on.scrollIntoView({ block: 'nearest' });
  }
  function keepFocus(sel, fn) { var i = root.querySelector(sel), p = i.selectionStart; fn(); i = root.querySelector(sel); i.focus(); i.setSelectionRange(p, p); }
  root.addEventListener('input', function (e) {
    if (e.target.classList.contains('at-q')) { q = e.target.value; keepFocus('.at-q', function () { root.querySelector('.at-liste').innerHTML = navListe(); }); }
    if (e.target.classList.contains('at-such')) { such = e.target.value; document.getElementById('attr').innerHTML = suche(); }
  });
  root.addEventListener('change', function (e) {
    var o = e.target.dataset.opt; if (!o) return;
    if (o === 'beute') nurBeute = e.target.checked; else sodAn = e.target.checked;
    root.querySelector('.at-liste').innerHTML = navListe();
  });
  root.addEventListener('click', function (e) {
    if (e.target.closest('[data-besucht]')) { st.set(cur, st.get(cur) ? null : 1); render(); return; }
    var z = e.target.closest('[data-sp]'); if (z) { e.preventDefault(); var s = document.getElementById('sek-' + z.dataset.sp); if (s) s.scrollIntoView({ behavior: 'smooth' }); }
  });
  function route() {
    var h = location.hash.slice(1).split('/');
    if (h[0] && h[0] !== cur) { cur = h[0]; render(); window.scrollTo(0, 0); }
    else if (!h[0] && !A) render();
  }
  window.addEventListener('hashchange', route);
  Promise.all([BG.load('atlas.json'), BG.load('kodex/gegenstaende.json'), st.load().catch(function () { return {}; }), BG.fundorte()]).then(function (r) {
    A = r[0]; items = r[1]; BG._fi = r[3]; cur = location.hash.slice(1).split('/')[0] || null; render();
  }).catch(function (e) { root.innerHTML = '<div class="mx-panel">Fehler: ' + esc(e.message) + '</div>'; });
})();
