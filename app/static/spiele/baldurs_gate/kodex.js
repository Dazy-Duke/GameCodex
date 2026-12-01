// Baldur's Gate – Kodex (Datenbank): Gegenstände, Zauber, Bestiarium, Charaktere, Quests, Händler, Erfolge, Zufallsschätze
// Daten: baldursgateee.th.gl. Copyright (c) 2026 by: Sascha Pick
(function () {
  'use strict';
  var root = document.getElementById('kx'), esc = BG.esc;
  var KAT = [], cur = null, data = null, q = '', grp = '', sel = null, LIMIT = 240, zeig = LIMIT;
  var ICONGR = { gegenstaende: 36, zauber: 30, bestiarium: 44, charaktere: 44, quests: 40, haendler: 34, erfolge: 40, schaetze: 30 };

  function hash() { var h = decodeURIComponent(location.hash.slice(1)).split('/'); return { kat: h[0] || 'gegenstaende', id: h[1] || null }; }
  function go(kat, id) { var h = '#' + kat + (id ? '/' + id : ''); if (location.hash !== h) history.replaceState(null, '', h); }

  function lade(kat) {
    return BG.load('kodex/' + kat + '.json').then(function (d) { cur = kat; data = d; grp = ''; q = ''; zeig = LIMIT; });
  }
  function treffer() {
    var s = q.toLowerCase();
    return data.eintraege.filter(function (e) {
      return (!grp || e.g === grp) && (!s || e.name.toLowerCase().indexOf(s) >= 0 || e.info.join(' ').toLowerCase().indexOf(s) >= 0);
    });
  }
  function kurzinfo(e) {
    if (cur === 'bestiarium') { var i = e.info; return [i[0] ? 'TP ' + i[0] : '', i[1] ? 'RK ' + i[1] : '', i[7] || ''].filter(Boolean).join(' · '); }
    if (cur === 'charaktere') return e.info.filter(function (x) { return !/\d|\/|^Keine?s?$|Taschendiebstahl|^Humanoide$|^Männlich$|^Weiblich$/.test(x); }).slice(0, 3).join(' · ');
    return e.info.slice(0, 3).join(' · ');
  }
  function render() {
    var kats = '<nav class="kx-kat">' + KAT.map(function (k) { return '<a class="chip" href="#' + k.id + '" aria-pressed="' + (k.id === cur) + '">' + esc(k.titel) + ' <small>' + k.anzahl + '</small></a>'; }).join('') + '</nav>';
    var t = treffer(), gr = Object.keys(data.gruppen);
    var filter = '<div class="kx-filter"><input class="mx-input kx-q" placeholder="In ' + esc(data.titel) + ' suchen …" value="' + esc(q) + '">' +
      (gr.length > 1 ? '<div class="kx-gr"><button class="chip" data-g="" aria-pressed="' + (!grp) + '">Alle</button>' + gr.map(function (g) {
        var n = data.eintraege.filter(function (e) { return e.g === g; }).length;
        return '<button class="chip" data-g="' + esc(g) + '" aria-pressed="' + (grp === g) + '">' + esc(data.gruppen[g]) + ' <small>' + n + '</small></button>'; }).join('') + '</div>' : '') + '</div>';
    var px = ICONGR[cur] || 36, rund = cur === 'charaktere' || cur === 'bestiarium';
    var liste = '<div class="kx-grid">' + t.slice(0, zeig).map(function (e) {
      return '<button class="kx-it' + (sel && sel.id === e.id ? ' on' : '') + '" data-id="' + esc(e.id) + '">' + BG.icon(e.i, px, rund ? 'bgp' : '') +
        '<span class="kx-tx"><b>' + esc(e.name) + '</b><small>' + esc(kurzinfo(e) || data.gruppen[e.g] || '') + '</small></span></button>';
    }).join('') + '</div>' + (t.length > zeig ? '<div class="kx-mehr"><button class="btn" data-mehr>Weitere ' + Math.min(LIMIT, t.length - zeig) + ' von ' + (t.length - zeig) + ' anzeigen</button></div>' : '') +
      (t.length ? '' : '<p class="mx-muted">Nichts gefunden.</p>');
    root.innerHTML = kats + '<div class="kx-wrap"><section class="mx-panel kx-main"><div class="kx-head"><h2 class="mx-h">' + esc(data.titel) + '</h2><span class="mx-muted">' + t.length + ' Einträge</span></div>' + filter + liste + '</section>' +
      '<aside class="kx-detail perg" id="kxd">' + (sel ? '' : '<div class="kx-leer"><span class="kx-siegel">B</span><p>Wähle einen Eintrag, um Details und Fundorte zu sehen.</p></div>') + '</aside></div>' +
      '<p class="mx-muted kx-quelle">Daten: baldursgateee.th.gl · Symbole und Porträts aus Baldur\'s Gate: Enhanced Edition (© Beamdog/Wizards of the Coast).</p>';
    if (sel) detail(sel);
  }
  function tags(a) { return '<div class="kx-tags">' + a.filter(Boolean).map(function (x) { return '<span>' + esc(x) + '</span>'; }).join('') + '</div>'; }
  function bestiarium(e) {
    var i = e.info, h = tags([i[0] && 'TP ' + i[0], i[1] && 'RK ' + i[1], i[4] && 'EP ' + i[4], i[5], i[7], i[8], i[9]]);
    var a = i.indexOf('Am wirksamsten'), r = i.indexOf('So liest du es'), st = i.indexOf('Stärke');
    if (a >= 0) {
      var rows = [], j = a + 2;
      while (j + 1 < (r > 0 ? r : i.length)) { rows.push([i[j], i[j + 1]]); j += 2; }
      h += '<h4>Waffen-Rüstungsklasse</h4><p class="kx-k">Am wirksamsten: <b>' + esc(i[a + 1]) + '</b></p>' + tab(rows);
    }
    if (st >= 0) {
      var p = []; for (var k = st; k + 1 < i.length; k += 2) p.push([i[k], i[k + 1]]);
      h += '<h4>Attribute</h4>' + tab(p.slice(0, 6), true) + '<h4>Resistenzen</h4>' + tab(p.slice(6).map(function (x) { return [x[0], x[1] === '0%' ? '–' : x[1]]; }), true);
    }
    return h;
  }
  function tab(rows, zwei) {
    return '<table class="kx-t' + (zwei ? ' zwei' : '') + '">' + rows.map(function (r) { return '<tr><th>' + esc(r[0]) + '</th><td>' + esc(r[1]) + '</td></tr>'; }).join('') + '</table>';
  }
  function detail(e) {
    var d = document.getElementById('kxd'); if (!d) return;
    var px = cur === 'charaktere' || cur === 'bestiarium' ? 96 : 64;
    var h = '<div class="kx-dh">' + BG.icon(e.i, px, cur === 'charaktere' || cur === 'bestiarium' ? 'bgp' : 'kx-gi') + '<div><h3>' + esc(e.name) + '</h3><span class="kx-gruppe">' + esc(data.gruppen[e.g] || '') + '</span></div></div>';
    if (cur === 'bestiarium') h += bestiarium(e);
    else if (cur === 'charaktere') h += tags(e.info);
    else if (cur === 'gegenstaende') h += e.info.length ? '<h4>Eigenschaften</h4>' + tags(e.info.length === 1 ? ['Nutzbar für: ' + e.info[0]] : e.info) : '';
    else h += tags(e.info);
    h += '<div id="kxf"><p class="kx-k">Fundorte werden gesucht …</p></div>';
    d.innerHTML = h;
    BG.fundorte().then(function (f) {
      var el = document.getElementById('kxf'); if (!el || sel !== e) return;
      var orte = cur === 'gegenstaende' ? f.items[e.id] : (cur === 'charaktere' || cur === 'haendler') ? f.namen[e.name.split(' (')[0]] : null;
      if (!orte || !orte.length) { el.innerHTML = cur === 'gegenstaende' || cur === 'charaktere' ? '<p class="kx-k">Kein fester Fundort im Atlas (z. B. Händlerware, Belohnung oder Zufallsfund).</p>' : ''; return; }
      var mehr = cur === 'charaktere' && orte.length === 1 && orte[0].d ? '<div class="kx-desc">' + BG.md(orte[0].d) + '</div>' : '';
      el.innerHTML = '<h4>Fundorte (' + orte.length + ')</h4><ul class="kx-orte">' + orte.slice(0, 80).map(function (o) {
        return '<li><a href="atlas.html#' + o.code + '">' + esc(o.gebiet) + '</a><small>' + esc((f.typen[o.typ] || o.typ) + (o.n ? ' · ' + o.n : '')) + '</small></li>';
      }).join('') + '</ul>' + (orte.length > 80 ? '<p class="kx-k">… und ' + (orte.length - 80) + ' weitere</p>' : '') + mehr;
    });
  }
  root.addEventListener('input', function (ev) {
    if (!ev.target.classList.contains('kx-q')) return;
    q = ev.target.value; zeig = LIMIT; var pos = ev.target.selectionStart; render();
    var i = root.querySelector('.kx-q'); i.focus(); i.setSelectionRange(pos, pos);
  });
  root.addEventListener('click', function (ev) {
    var g = ev.target.closest('[data-g]'); if (g) { grp = g.dataset.g; zeig = LIMIT; render(); return; }
    if (ev.target.closest('[data-mehr]')) { zeig += LIMIT; render(); return; }
    var it = ev.target.closest('.kx-it'); if (it) {
      sel = data.eintraege.filter(function (e) { return e.id === it.dataset.id; })[0]; go(cur, sel.id);
      root.querySelectorAll('.kx-it.on').forEach(function (x) { x.classList.remove('on'); }); it.classList.add('on'); detail(sel);
      if (window.innerWidth < 1100) document.getElementById('kxd').scrollIntoView({ behavior: 'smooth' });
      return;
    }
    var a = ev.target.closest('a[data-kx]'); if (a) { ev.preventDefault(); location.hash = a.dataset.kx; }
  });
  function route() {
    var h = hash();
    var p = h.kat !== cur ? lade(h.kat) : Promise.resolve();
    p.then(function () {
      sel = h.id ? data.eintraege.filter(function (e) { return e.id === h.id; })[0] || null : null;
      if (sel) { q = ''; grp = ''; var idx = data.eintraege.indexOf(sel); zeig = Math.max(LIMIT, idx + 1); }
      render();
      if (sel) { var el = root.querySelector('.kx-it.on'); if (el) el.scrollIntoView({ block: 'center' }); }
    }).catch(function (e) { root.innerHTML = '<div class="mx-panel">Fehler: ' + esc(e.message) + '</div>'; });
  }
  window.addEventListener('hashchange', route);
  BG.load('kodex/index.json').then(function (k) { KAT = k; route(); });
})();
