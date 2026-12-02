// Sacred 2 Remaster – Unique-Kodex mit Bild, Werte-Tooltip, Fundinfos
// Daten: SacredWiki (sacredwiki.org, CC BY-NC-SA). Copyright (c) 2026 by: Sascha Pick
(function () {
  'use strict';
  var root = document.getElementById('kx'), esc = GC.esc, BASIS = '/inhalt/sacred2/kodex/';
  var KAT = [], cur = null, data = null, q = '', grp = '', nurOffen = false, sel = null, cache = {}, sortK = '', sortAb = true;
  var have = GC.store('sacred2', 'kodex');

  function load(p) { return cache[p] || (cache[p] = GC.api(BASIS + p)); }
  function hash() { var h = decodeURIComponent(location.hash.slice(1)).split('/'); return { kat: h[0] || 'alle', id: h[1] || null }; }
  function go() { var h = '#' + cur + (sel ? '/' + sel.id : ''); if (location.hash !== h) history.replaceState(null, '', h); }
  function wert(e, k) { for (var i = 0; i < e.w.length; i++) if (e.w[i][0] === k) return e.w[i][1]; return ''; }
  function zahl(v) { var m = String(v).replace(',', '.').match(/-?\d+(\.\d+)?/); return m ? parseFloat(m[0]) : -1e9; }
  function bild(e, cls) {
    return e.b ? '<img class="' + cls + '" src="' + esc(e.b) + '" alt="" loading="lazy">' : '<span class="' + cls + ' fx-leer">' + esc(e.name.charAt(0)) + '</span>';
  }
  function sortSpalten() { return ['Stufen-Intervall']; }

  function treffer() {
    var s = q.toLowerCase();
    var t = data.eintraege.filter(function (e) {
      if (grp && e.g !== grp) return false;
      if (nurOffen && have.get(cur + '/' + e.id)) return false;
      if (!s) return true;
      return (e.name + ' ' + e.k + ' ' + (e.n || []).join(' ') + ' ' + e.w.map(function (w) { return w[1]; }).join(' ')).toLowerCase().indexOf(s) >= 0;
    });
    if (sortK) t = t.slice().sort(function (a, b) { var d = zahl(wert(b, sortK)) - zahl(wert(a, sortK)); return sortAb ? d : -d; });
    return t;
  }

  function render() {
    var t = treffer(), n = data.eintraege.length, g = data.eintraege.filter(function (e) { return have.get(cur + '/' + e.id); }).length;
    var gr = Object.keys(data.gruppen);
    var h = '<nav class="fx-kat">' + KAT.map(function (k) { return '<a class="chip" href="#' + k.id + '" aria-pressed="' + (k.id === cur) + '">' + esc(k.titel) + ' <small>' + k.anzahl + '</small></a>'; }).join('') + '</nav>' +
      '<div class="fx-wrap"><section class="fx-main"><div class="fx-head"><h2>' + esc(data.titel) + '</h2><span class="fx-zahl">' + g + ' / ' + n + ' gesammelt · ' + t.length + ' angezeigt</span></div>' +
      '<div class="fx-filter"><input class="mx-input fx-q" type="search" placeholder="Suchen (Name, Quest, Fertigkeit, Attribut) …" value="' + esc(q) + '">' +
      '<div class="fx-gr"><button class="chip" data-g="" aria-pressed="' + (!grp) + '">Alle</button>' + gr.map(function (k) {
        var c = data.eintraege.filter(function (e) { return e.g === k; }).length;
        return '<button class="chip" data-g="' + esc(k) + '" aria-pressed="' + (grp === k) + '">' + esc(data.gruppen[k]) + ' <small>' + c + '</small></button>'; }).join('') + '</div>' +
      '<div class="fx-gr"><span class="fx-lbl">Sortieren:</span><button class="chip" data-s="" aria-pressed="' + (!sortK) + '">Wiki-Reihenfolge</button>' + sortSpalten().map(function (k) {
        return '<button class="chip" data-s="' + esc(k) + '" aria-pressed="' + (sortK === k) + '">' + esc(k.replace(' (Kronkorken)', '').replace('Schadensresistenz (SR)', 'SR')) + (sortK === k ? (sortAb ? ' ▼' : ' ▲') : '') + '</button>'; }).join('') +
      '<button class="chip" id="fxO" aria-pressed="' + nurOffen + '">Nur fehlende</button></div></div>' +
      '<div class="fx-grid">' + t.map(function (e) {
        var d = have.get(cur + '/' + e.id), haupt = (wert(e, 'Stufen-Intervall').match(/\d+/) || [''])[0];
        return '<button class="fx-it' + (sel && sel.id === e.id ? ' on' : '') + (d ? ' done' : '') + '" data-id="' + esc(e.id) + '">' + bild(e, 'fx-img') +
          '<span class="fx-tx"><b>' + esc(e.name) + '</b><small>' + esc(e.k) + '</small></span>' +
          (haupt ? '<span class="fx-wert" title="Erscheint alle N Stufen">⟳' + esc(haupt) + '</span>' : '') + (d ? '<span class="fx-ok">✔</span>' : '') + '</button>';
      }).join('') + '</div>' + (t.length ? '' : '<p class="mx-muted">Nichts gefunden.</p>') + '</section>' +
      '<aside class="fx-detail" id="fxd"></aside></div><p class="mx-muted fx-quelle">' + esc(data.quelle || '') + ' ⟳ = erscheint alle N Stufen. Namen englisch wie im Wiki.</p>';
    root.innerHTML = h;
    var qi = root.querySelector('.fx-q');
    qi.oninput = function () { q = qi.value; var p = qi.selectionStart; render(); var n2 = root.querySelector('.fx-q'); n2.focus(); n2.setSelectionRange(p, p); };
    root.querySelectorAll('[data-g]').forEach(function (b) { b.onclick = function () { grp = b.getAttribute('data-g'); render(); }; });
    root.querySelectorAll('[data-s]').forEach(function (b) { b.onclick = function () { var k = b.getAttribute('data-s'); if (k && k === sortK) sortAb = !sortAb; else { sortK = k; sortAb = true; } render(); }; });
    document.getElementById('fxO').onclick = function () { nurOffen = !nurOffen; render(); };
    root.querySelectorAll('.fx-it').forEach(function (b) { b.onclick = function () { var id = b.getAttribute('data-id'); sel = data.eintraege.filter(function (e) { return e.id === id; })[0]; go(); render(); if (window.innerWidth < 1000) document.getElementById('fxd').scrollIntoView({ behavior: 'smooth' }); }; });
    detail();
  }

  function detail() {
    var el = document.getElementById('fxd');
    if (!sel) { el.innerHTML = '<div class="fx-leer2"><span class="fx-vb">ANCARIA</span><p>Wähle einen Eintrag, um Bild, Werte und Fundort zu sehen.</p></div>'; return; }
    var e = sel, d = have.get(cur + '/' + e.id);
    el.innerHTML = '<div class="fx-dbild">' + bild(e, 'fx-big') + '</div><h3>' + esc(e.name) + '</h3><p class="fx-k">' + esc(e.k) + '</p>' +
      '<button class="btn' + (d ? '' : ' gold') + '" id="fxH">' + (d ? '✔ Gesammelt – zurücksetzen' : 'Als gesammelt markieren') + '</button>' +
      '<table class="fx-t">' + e.w.map(function (w) { return '<tr><th>' + esc(w[0]) + '</th><td>' + esc(w[1]) + '</td></tr>'; }).join('') + '</table>' +
      ((e.s || []).length ? '<h4>Werte (Tooltip aus dem Spiel)</h4>' + e.s.map(function (u) { return '<img class="fx-stat" src="' + esc(u) + '" alt="Werte" loading="lazy">'; }).join('') : '') +
      ((e.n || []).length ? '<h4>Hinweis</h4>' + e.n.map(function (n) { return '<p>' + esc(n) + '</p>'; }).join('') : '') +
      (e.cm ? '<p class="mx-muted">Im Wiki als Community-Patch-Inhalt markiert – im Remaster eventuell anders.</p>' : '') +
      (e.wiki ? '<p><a href="' + esc(e.wiki) + '" target="_blank" rel="noopener">Eintrag in der SacredWiki ↗</a></p>' : '');
    document.getElementById('fxH').onclick = function () { have.set(cur + '/' + e.id, d ? null : Date.now()); render(); };
  }

  function lade() {
    var h = hash();
    return load(h.kat + '.json').then(function (d) {
      if (cur !== h.kat) { grp = ''; q = ''; sortK = ''; }
      cur = h.kat; data = d;
      sel = h.id ? data.eintraege.filter(function (e) { return e.id === h.id; })[0] || null : null;
      render();
    });
  }
  window.addEventListener('hashchange', lade);
  Promise.all([load('index.json'), have.load()]).then(function (r) { KAT = r[0].kategorien; return lade(); })
    .catch(function (e) { root.innerHTML = '<div class="mx-panel">Fehler beim Laden: ' + esc(e.message) + '</div>'; });
})();
