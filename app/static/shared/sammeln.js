// GameCodex – Sammel-Checklisten (Copyright (c) 2026 by: Sascha Pick)
(function () {
  'use strict';
  var SID = document.body.getAttribute('data-spiel');
  var root = document.getElementById('co');
  var D = null, cat = null, q = '', nurOffen = false;
  var DATEI = window.GC_SAMMEL_DATEI || 'sammeln';
  var have = GC.store(SID, DATEI), pos = GC.store(SID, 'karte_pos');
  var esc = GC.esc;
  function check() { return '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" aria-hidden="true" style="color:var(--gold-ink)"><path d="M5 12l5 5 9-10"/></svg>'; }
  function cnt(k) {
    if (k.typ === 'zaehler') { var d = 0; k.eintraege.forEach(function (e) { if ((have.get(e.id) || 0) >= e.ziel) d++; }); return [d, k.eintraege.length]; }
    return [k.eintraege.filter(function (e) { return have.get(e.id); }).length, k.eintraege.length];
  }
  function render() {
    var all = [0, 0];
    D.kategorien.forEach(function (k) { if (k.typ !== 'zaehler') { var c = cnt(k); all[0] += c[0]; all[1] += c[1]; } });
    var k = D.kategorien.filter(function (x) { return x.id === cat; })[0] || D.kategorien[0]; cat = k.id;
    var nav = D.kategorien.map(function (x) { var c = cnt(x); return '<button data-k="' + x.id + '" aria-current="' + (x.id === cat) + '"><span>' + esc(x.name) + '<br><small>' + esc(x.trophaee ? 'Trophäe: ' + x.trophaee : (x.untertitel || '')) + '</small></span><b>' + c[0] + '/' + c[1] + '</b></button>'; }).join('');
    var c = cnt(k);
    root.innerHTML = '<section class="mx-stats"><div class="mx-stat"><small>Gesamt gesammelt</small><b>' + all[0] + ' / ' + all[1] + '</b><div class="mx-bar"><i style="width:' + (all[1] ? 100 * all[0] / all[1] : 0) + '%"></i></div></div>' +
      '<div class="mx-stat"><small>' + esc(k.name) + '</small><b>' + c[0] + ' / ' + c[1] + '</b><div class="mx-bar"><i style="width:' + (100 * c[0] / c[1]) + '%"></i></div></div></section>' +
      '<div class="co-wrap"><nav class="co-nav" aria-label="Kategorien">' + nav + '</nav><div style="display:flex;flex-direction:column;gap:12px">' +
      '<div class="mx-panel"><h2 class="mx-h">' + esc(k.name) + '</h2>' + (k.beschreibung ? '<p style="line-height:1.6;margin:8px 0 0">' + esc(k.beschreibung) + '</p>' : '') +
      (k.trophaee ? '<p class="mx-muted" style="margin:8px 0 0">Gehört zur Trophäe „' + esc(k.trophaee) + '“' + (k.quelle ? ' · Quelle: ' + esc(k.quelle) : '') + '</p>' : (k.quelle ? '<p class="mx-muted" style="margin:8px 0 0">Quelle: ' + esc(k.quelle) + '</p>' : '')) + '</div>' +
      '<div class="mx-row"><input class="mx-input" id="coQ" type="search" placeholder="In der Liste suchen …" value="' + esc(q) + '" aria-label="Suchen" style="flex:1">' + (k.typ !== 'zaehler' ? '<button class="chip" id="coO" aria-pressed="' + nurOffen + '">Nur fehlende</button>' : '') + '</div>' +
      '<div id="coL" style="display:flex;flex-direction:column;gap:10px"></div></div></div>';
    root.querySelectorAll('.co-nav button').forEach(function (b) { b.onclick = function () { cat = b.getAttribute('data-k'); history.replaceState(null, '', '#' + cat); render(); }; });
    var qi = document.getElementById('coQ'); qi.oninput = function () { q = qi.value; list(k); };
    var o = document.getElementById('coO'); if (o) o.onclick = function () { nurOffen = !nurOffen; render(); };
    list(k);
  }
  function list(k) {
    var el = document.getElementById('coL'); el.innerHTML = '';
    var Q = q.toLowerCase();
    k.eintraege.forEach(function (e, i) {
      if (Q && (e.name + ' ' + (e.ort || '') + ' ' + (e.hinweis || '')).toLowerCase().indexOf(Q) < 0) return;
      var d = k.typ === 'zaehler' ? (have.get(e.id) || 0) >= e.ziel : !!have.get(e.id);
      if (nurOffen && d && k.typ !== 'zaehler') return;
      var meta = [e.kapitel ? 'Kapitel ' + e.kapitel : '', e.region || ''].filter(Boolean).join(' · ');
      var a = document.createElement('article'); a.className = 'co-it' + (d ? ' done' : '');
      var right = '';
      if (k.typ === 'zaehler') {
        var n = have.get(e.id) || 0;
        right = '<div class="cnt"><button aria-label="weniger">−</button><b>' + n + ' / ' + e.ziel + '</b><button aria-label="mehr">+</button></div>';
      } else right = '<button class="ck" aria-pressed="' + d + '"><span class="box">' + (d ? check() : '') + '</span>' + (d ? 'Gefunden' : 'Abhaken') + '</button>';
      var mp = pos.get(e.id) || e.pos;
      var mapLink = e.marker && mp && mp.k !== '_aus' ? '<button class="lk" data-map="1">Auf der Karte zeigen</button>' : (e.marker ? '<span class="mx-muted" style="font-size:13px">Noch nicht auf der Karte platziert</span>' : '');
      a.innerHTML = (e.sprite && GC.sprite ? GC.sprite(e.sprite, e.sprite.px || 48, e.sprite.rund) : e.bild ? '<img class="co-bild' + (e.rund ? ' rund' : '') + '" src="' + esc(e.bild) + '" alt="" loading="lazy" onerror="this.style.visibility=\'hidden\'">' : '<span class="tbadge" style="background:var(--card2);color:var(--gold);width:38px;height:38px;font-size:14px">' + (e.nr || i + 1) + '</span>') +
        '<div><div class="t">' + esc(e.name) + '</div>' + (meta ? '<div class="mx-muted" style="font-size:13px;margin-top:2px">' + esc(meta) + '</div>' : '') +
        (e.ort ? '<div class="o">' + esc(e.ort) + '</div>' : '') + (e.hinweis ? '<div class="h">' + esc(e.hinweis) + '</div>' : '') +
        ((mapLink || (e.link && e.link.length)) ? '<div class="co-links" style="margin-top:8px;display:flex;gap:14px;flex-wrap:wrap;align-items:center">' + mapLink + (e.link || []).map(function (l) { return '<a class="lk" href="' + esc(l[1]) + '" target="_blank" rel="noopener">' + esc(l[0]) + ' ↗</a>'; }).join('') + '</div>' : '') + '</div>' + right;
      if (k.typ === 'zaehler') {
        var bs = a.querySelectorAll('.cnt button');
        bs[0].onclick = function () { have.set(e.id, Math.max(0, (have.get(e.id) || 0) - 1) || null); render(); };
        bs[1].onclick = function () { have.set(e.id, (have.get(e.id) || 0) + 1); render(); };
      } else a.querySelector('.ck').onclick = function () { have.set(e.id, d ? null : Date.now()); render(); };
      var ml = a.querySelector('[data-map]'); if (ml) ml.onclick = function () { location.href = 'karte.html#' + encodeURIComponent(e.id); };
      el.appendChild(a);
    });
    if (!el.children.length) el.innerHTML = '<div class="mx-panel mx-muted">Keine Einträge für diesen Filter.</div>';
  }
  Promise.all([GC.api('/inhalt/' + SID + '/' + DATEI + '.json'), have.load(), pos.load()]).then(function (r) {
    D = r[0]; var h = decodeURIComponent(location.hash.slice(1));
    cat = D.kategorien.some(function (k) { return k.id === h; }) ? h : D.kategorien[0].id;
    render();
  }).catch(function (e) { root.innerHTML = '<div class="mx-panel">Checkliste konnte nicht geladen werden: ' + esc(e.message) + '</div>'; });
})();
