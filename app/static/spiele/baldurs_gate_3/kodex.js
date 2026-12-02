// Baldur's Gate 3 – Kodex: Gegenstände, Verbrauchsgüter, Begleiter, Zauber, Kreaturen, Bosse, Händler, Orte, Boni, Talente
// Daten: Lehoczky-Planer, bg3-gear-finder, BG3-Item-Checklist, bg3player (deutsch aufbereitet). Copyright (c) 2026 by: Sascha Pick
(function () {
  'use strict';
  var root = document.getElementById('kx'), esc = GC.esc, BASIS = '/inhalt/baldurs_gate_3/';
  var KAT = [], cur = null, data = null, q = '', grp = '', rar = '', sel = null, LIMIT = 240, zeig = LIMIT, cache = {};
  var RAR = { common: 'Gewöhnlich', uncommon: 'Ungewöhnlich', rare: 'Selten', 'very rare': 'Sehr selten', legendary: 'Legendär', story: 'Story' };
  var RUND = { begleiter: 1, kreaturen: 1, bosse: 1, haendler: 1 };

  function load(p) { return cache[p] || (cache[p] = GC.api(BASIS + p)); }
  function hash() { var h = decodeURIComponent(location.hash.slice(1)).split('/'); return { kat: h[0] || 'gegenstaende', id: h[1] || null }; }
  function go(kat, id) { var h = '#' + kat + (id ? '/' + id : ''); if (location.hash !== h) history.replaceState(null, '', h); }
  function rcls(e) { return e.s ? ' rar-' + e.s.replace(' ', '-') : ''; }

  function bild(e, px) {
    var r = e.rund || RUND[cur], st = 'width:' + px + 'px;height:' + px + 'px';
    if (e.i && data.sprite) {
      var z = px / e.i[2];
      return '<span class="b3i' + (r ? ' rund' : '') + '" style="width:' + e.i[2] + 'px;height:' + e.i[3] + 'px;background:url(' + data.sprite + ') -' + e.i[0] + 'px -' + e.i[1] + 'px no-repeat;zoom:' + z.toFixed(3) + '"></span>';
    }
    if (e.b) {
      if (e.breit && px > 80) return '<img class="b3b breit" src="' + esc(e.b) + '" alt="" loading="lazy" onerror="this.replaceWith(Object.assign(document.createElement(\'span\'),{className:\'b3l\'}))">';
      return '<img class="b3b' + (r ? ' rund' : '') + '" style="' + st + '" src="' + esc(e.b) + '" alt="" loading="lazy" onerror="this.outerHTML=\'<span class=&quot;b3l' + (r ? ' rund' : '') + '&quot; style=&quot;' + st + '&quot;>' + esc(e.name.charAt(0)) + '</span>\'">';
    }
    return '<span class="b3l' + (r ? ' rund' : '') + '" style="' + st + '">' + esc(e.name.charAt(0)) + '</span>';
  }

  function lade(kat) { return load('kodex/' + kat + '.json').then(function (d) { cur = kat; data = d; grp = ''; q = ''; rar = ''; zeig = LIMIT; }); }
  function treffer() {
    var s = q.toLowerCase();
    return data.eintraege.filter(function (e) {
      if (grp && e.g !== grp) return false;
      if (rar && e.s !== rar) return false;
      if (!s) return true;
      return (e.name + ' ' + (e.k || '') + ' ' + (e.t || '') + ' ' + (e.en || '')).toLowerCase().indexOf(s) >= 0;
    });
  }
  function render() {
    var kats = '<nav class="kx-kat">' + KAT.map(function (k) { return '<a class="chip" href="#' + k.id + '" aria-pressed="' + (k.id === cur) + '">' + esc(k.titel) + ' <small>' + k.anzahl + '</small></a>'; }).join('') + '</nav>';
    var t = treffer(), gr = Object.keys(data.gruppen).filter(function (g) { return data.eintraege.some(function (e) { return e.g === g; }); });
    var rars = Object.keys(RAR).filter(function (r) { return data.eintraege.some(function (e) { return e.s === r; }); });
    var filter = '<div class="kx-filter"><input class="mx-input kx-q" placeholder="In ' + esc(data.titel) + ' suchen (Name, Fundort, Werte) …" value="' + esc(q) + '">' +
      (gr.length > 1 ? '<div class="kx-gr"><button class="chip" data-g="" aria-pressed="' + (!grp) + '">Alle</button>' + gr.map(function (g) {
        var n = data.eintraege.filter(function (e) { return e.g === g; }).length;
        return '<button class="chip" data-g="' + esc(g) + '" aria-pressed="' + (grp === g) + '">' + esc(data.gruppen[g]) + ' <small>' + n + '</small></button>'; }).join('') + '</div>' : '') +
      (rars.length > 1 ? '<div class="kx-gr"><button class="chip" data-r="" aria-pressed="' + (!rar) + '">Jede Seltenheit</button>' + rars.map(function (r) {
        return '<button class="chip rarc rar-' + r.replace(' ', '-') + '" data-r="' + r + '" aria-pressed="' + (rar === r) + '"><i></i>' + RAR[r] + '</button>'; }).join('') + '</div>' : '') + '</div>';
    var px = cur === 'orte' ? 56 : 44;
    var liste = '<div class="kx-grid">' + t.slice(0, zeig).map(function (e) {
      return '<button class="kx-it' + rcls(e) + (sel && sel.id === e.id ? ' on' : '') + '" data-id="' + esc(e.id) + '">' + bild(e, px) +
        '<span class="kx-tx"><b>' + esc(e.name) + '</b><small>' + esc(e.k || data.gruppen[e.g] || '') + '</small></span>' + (e.p ? '<span class="b3pin" title="Fundort auf der Karte">⌖</span>' : '') + '</button>';
    }).join('') + '</div>' + (t.length > zeig ? '<div class="kx-mehr"><button class="btn" data-mehr>Weitere ' + Math.min(LIMIT, t.length - zeig) + ' von ' + (t.length - zeig) + ' anzeigen</button></div>' : '') +
      (t.length ? '' : '<p class="mx-muted">Nichts gefunden.</p>');
    root.innerHTML = kats + '<div class="kx-wrap"><section class="mx-panel kx-main"><div class="kx-head"><h2 class="mx-h">' + esc(data.titel) + '</h2><span class="mx-muted">' + t.length + ' Einträge</span></div>' + filter + liste + '</section>' +
      '<aside class="kx-detail perg" id="kxd">' + (sel ? '' : '<div class="kx-leer"><span class="kx-siegel">III</span><p>Wähle einen Eintrag, um Bild, Werte und Fundort zu sehen.</p></div>') + '</aside></div>' +
      '<p class="mx-muted kx-quelle">Daten: Lehoczky Walkthrough-Planer, bg3-gear-finder, BG3-Item-Checklist, bg3player, bg3.wiki (deutsch aufbereitet). Gegenstands-, Zauber- und Questnamen in Englisch wie in der Wiki-Quelle. Bilder © Larian Studios – nicht lokal vorhandene Bilder lädt dein Server einmalig von bg3.wiki.</p>';
    if (sel) detail(sel);
  }
  function tab(rows) { return '<table class="kx-t">' + rows.filter(function (r) { return r[1]; }).map(function (r) { return '<tr><th>' + esc(r[0]) + '</th><td>' + esc(r[1]) + '</td></tr>'; }).join('') + '</table>'; }
  function text(t) { return '<div class="kx-desc">' + esc(t).split('\n').map(function (z) { return '<p>' + z.replace(/„([^“]+)“/g, '„<i>$1</i>“') + '</p>'; }).join('') + '</div>'; }
  function detail(e) {
    var d = document.getElementById('kxd'); if (!d) return;
    var h = '<div class="kx-dh' + (e.breit ? ' breit' : '') + rcls(e) + '">' + bild(e, e.breit ? 380 : (e.rund || RUND[cur] ? 110 : 80)) + '<div><h3>' + esc(e.name) + '</h3><span class="kx-gruppe">' + esc(e.k || data.gruppen[e.g] || '') + '</span>' +
      (e.a ? '<div class="kx-tags">' + e.a.map(function (a) { return '<span>' + esc(a) + '</span>'; }).join('') + '</div>' : '') + '</div></div>';
    if (e.w && e.w.length) h += '<h4>Werte</h4>' + tab(e.w);
    if (e.ak) h += '<h4>Waffenaktionen</h4><div class="kx-tags">' + e.ak.map(function (a) { return '<span>' + esc(a) + '</span>'; }).join('') + '</div>';
    if (e.pa) h += '<h4>Eigenschaften</h4><div class="kx-tags">' + e.pa.map(function (a) { return '<span>' + esc(a) + '</span>'; }).join('') + '</div>';
    if (e.en && cur !== 'orte') h += '<h4>Besonderheit <small>(Originaltext)</small></h4><p class="kx-k" lang="en">' + esc(e.en) + '</p>';
    if (e.t) h += '<h4>' + (cur === 'orte' ? 'Beschreibung' : cur === 'talente' ? 'Wirkung' : cur === 'boni' ? 'So schaltest du es frei' : 'Fundort') + '</h4>' + text(e.t);
    if (e.p && e.p.length) {
      h += '<h4>Fundpunkte (' + e.p.length + ')</h4><ul class="kx-orte">' + e.p.slice(0, 40).map(function (p, n) {
        return '<li><a href="karte.html#' + esc(e.id) + '/' + n + '">' + esc(p[3]) + ' · X ' + p[1] + ' / Y ' + p[2] + '</a>' + (p[4] && p[4] !== e.t ? '<small>' + esc(p[4]) + '</small>' : '') + '</li>';
      }).join('') + '</ul><p><a class="btn b3kbtn" href="karte.html#' + esc(e.id) + '">Auf der Fundortkarte zeigen</a></p>';
    }
    if (e.wiki) h += '<p class="kx-k"><a href="' + esc(e.wiki) + '" target="_blank" rel="noopener">Ausführlich auf bg3.wiki (englisch) ↗</a></p>';
    d.innerHTML = h;
  }
  root.addEventListener('input', function (ev) {
    if (!ev.target.classList.contains('kx-q')) return;
    q = ev.target.value; zeig = LIMIT; var pos = ev.target.selectionStart; render();
    var i = root.querySelector('.kx-q'); i.focus(); i.setSelectionRange(pos, pos);
  });
  root.addEventListener('click', function (ev) {
    var g = ev.target.closest('[data-g]'); if (g) { grp = g.dataset.g; zeig = LIMIT; render(); return; }
    var r = ev.target.closest('[data-r]'); if (r) { rar = r.dataset.r; zeig = LIMIT; render(); return; }
    if (ev.target.closest('[data-mehr]')) { zeig += LIMIT; render(); return; }
    var it = ev.target.closest('.kx-it'); if (it) {
      sel = data.eintraege.filter(function (e) { return e.id === it.dataset.id; })[0]; go(cur, sel.id);
      root.querySelectorAll('.kx-it.on').forEach(function (x) { x.classList.remove('on'); }); it.classList.add('on'); detail(sel);
      if (window.innerWidth < 1100) document.getElementById('kxd').scrollIntoView({ behavior: 'smooth' });
    }
  });
  function route() {
    var h = hash();
    if (!KAT.some(function (k) { return k.id === h.kat; })) h.kat = 'gegenstaende';
    var p = h.kat !== cur ? lade(h.kat) : Promise.resolve();
    p.then(function () {
      sel = h.id ? data.eintraege.filter(function (e) { return e.id === h.id; })[0] || null : null;
      if (sel) { q = ''; grp = ''; rar = ''; zeig = Math.max(LIMIT, data.eintraege.indexOf(sel) + 1); }
      render();
      if (sel) { var el = root.querySelector('.kx-it.on'); if (el) el.scrollIntoView({ block: 'center' }); }
    }).catch(function (e) { root.innerHTML = '<div class="mx-panel">Fehler: ' + esc(e.message) + '</div>'; });
  }
  window.addEventListener('hashchange', route);
  load('kodex/index.json').then(function (k) { KAT = k; route(); });
})();
