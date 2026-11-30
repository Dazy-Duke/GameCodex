// GameCodex – Truhenschloss-Löser für Gothic 1 Remake (Copyright (c) 2026 by: Sascha Pick)
// Nachbau des „Gothic Remake Lockpick Solver“ (Xetoxyc) mit gleichem Regelwerk:
// 4–7 Platten, je 7 Löcher, harte Wände (kein Umlaufen), Kopplungen gleich/gegenläufig.
// „Links (A)“ verschiebt die Platte nach links – der Stift landet dadurch ein Loch weiter rechts.
(function () {
  'use strict';
  var SID = 'gothic_remake', HOLES = 7, MAXP = 7, esc = GC.esc;
  var store = GC.store(SID, 'truhen');
  var st = neu(6), modus = 'start', loesung = null, ansicht = 'zuege', schritt = 0, sim = null, status = '';
  var root = document.getElementById('lp');

  var BEISPIELE = {
    'Huno': { gateCount: 6, initialPins: [4, 7, 7, 4, 7, 2], solutionPins: [4, 4, 4, 4, 4, 4], links: L6([[], [[3, 'same']], [[4, 'opposite']], [], [[0, 'same'], [1, 'opposite'], [3, 'opposite'], [5, 'opposite']], [[1, 'same'], [3, 'same']]]) },
  };
  function L6(rows) { var n = rows.length, l = leer(); rows.forEach(function (r, i) { r.forEach(function (x) { l[i][x[0]] = x[1]; }); }); return l.slice(0, n).map(function (r) { return r.slice(0, n); }); }
  function leer() { var l = []; for (var i = 0; i < MAXP; i++) { l.push([]); for (var j = 0; j < MAXP; j++) l[i].push('none'); } return l; }
  function neu(n) { var c = []; for (var i = 0; i < MAXP; i++) c.push({ start: null, ziel: 3 }); return { n: n, platten: c, links: leer() }; }

  // ---------- Regeln & Löser ----------
  function deltas(links, p, dir, n) { var step = dir === 'L' ? 1 : -1, d = new Array(n).fill(0); d[p] = step; for (var t = 0; t < n; t++) { if (t === p) continue; if (links[p][t] === 'same') d[t] = step; if (links[p][t] === 'opposite') d[t] = -step; } return d; }
  function zug(pos, links, p, dir, n) { var d = deltas(links, p, dir, n), nx = pos.slice(); for (var i = 0; i < n; i++) { var v = pos[i] + d[i]; if (v < 0 || v >= HOLES) return null; nx[i] = v; } return nx; }
  function loesen() {
    var n = st.n, pos = [], ziel = [];
    for (var i = 0; i < n; i++) {
      if (st.platten[i].start === null) return { ok: false, fehler: 'Bei Platte ' + (i + 1) + ' fehlt die Startposition des Stifts.' };
      if (st.platten[i].ziel === null) return { ok: false, fehler: 'Bei Platte ' + (i + 1) + ' fehlt die Zielposition.' };
      pos.push(st.platten[i].start); ziel.push(st.platten[i].ziel);
    }
    var pow = []; for (i = 0; i < n; i++) pow.push(Math.pow(HOLES, i));
    var enc = function (a) { var c = 0; for (var k = 0; k < n; k++) c += a[k] * pow[k]; return c; };
    var s0 = enc(pos), z = enc(ziel);
    if (s0 === z) return { ok: true, zuege: [] };
    var mv = []; for (var p = 0; p < n; p++) { mv.push(deltas(st.links, p, 'L', n)); mv.push(deltas(st.links, p, 'R', n)); }
    var N = Math.pow(HOLES, n), seen = new Uint8Array(N), prev = new Int32Array(N), pm = new Int8Array(N);
    seen[s0] = 1;
    var layer = [{ c: s0, last: -1, sw: 0 }], cur = new Array(n);
    while (layer.length) {
      var best = new Map();
      for (var li = 0; li < layer.length; li++) {
        var node = layer[li], c = node.c;
        for (var k = 0; k < n; k++) cur[k] = Math.floor(c / pow[k]) % HOLES;
        for (var m = 0; m < mv.length; m++) {
          var row = mv[m], ok = true, nc = 0;
          for (k = 0; k < n; k++) { var v = cur[k] + row[k]; if (v < 0 || v >= HOLES) { ok = false; break; } nc += v * pow[k]; }
          if (!ok || seen[nc]) continue;
          var g = m >> 1, sw = node.last >= 0 && node.last !== g ? node.sw + 1 : node.sw, ex = best.get(nc);
          if (!ex || sw < ex.sw) best.set(nc, { from: c, m: m, sw: sw, last: g });
        }
      }
      var next = [];
      for (var e of best) {
        var code = e[0], inf = e[1];
        seen[code] = 1; prev[code] = inf.from; pm[code] = inf.m;
        if (code === z) {
          var out = [], x = z;
          while (x !== s0) { out.push({ platte: (pm[x] >> 1) + 1, richtung: (pm[x] & 1) ? 'R' : 'L' }); x = prev[x]; }
          return { ok: true, zuege: out.reverse() };
        }
        next.push({ c: code, last: inf.last, sw: inf.sw });
      }
      layer = next;
    }
    return { ok: false, fehler: 'Keine Lösung: Die Zielpositionen sind nicht erreichbar, ohne einen Stift über den Rand zu schieben. Prüfe Start, Ziel und Kopplungen.' };
  }
  function gruppiert(z) { var r = []; z.forEach(function (m) { var l = r[r.length - 1]; if (l && l.platte === m.platte && l.richtung === m.richtung) l.n++; else r.push({ platte: m.platte, richtung: m.richtung, n: 1, ab: r.length ? r[r.length - 1].ab + r[r.length - 1].n : 0 }); }); return r; }
  function kette(z, n) { var k = ['R'], cur = n; z.forEach(function (m) { while (cur > m.platte) { k.push('W'); cur--; } while (cur < m.platte) { k.push('S'); cur++; } k.push(m.richtung === 'L' ? 'A' : 'D'); }); var r = []; k.forEach(function (x) { var l = r[r.length - 1]; if (l && l.k === x) l.n++; else r.push({ k: x, n: 1 }); }); return r; }

  // ---------- Simulation (Schritt für Schritt / Ausprobieren) ----------
  function startPos() { var a = []; for (var i = 0; i < st.n; i++) a.push(st.platten[i].start); return a; }
  function simReset() { sim = startPos(); schritt = 0; }
  function simBis(k) { var p = startPos(); if (p.some(function (x) { return x === null; })) return p; for (var i = 0; i < k; i++) { var m = loesung.zuege[i]; p = zug(p, st.links, m.platte - 1, m.richtung, st.n) || p; } return p; }

  // ---------- Darstellung ----------
  function render() {
    var n = st.n, akt = loesung && loesung.ok && loesung.zuege.length ? loesung.zuege[schritt] : null;
    var pos = sim || startPos();
    var h = '<div class="lp-wrap"><section class="lp-main">';
    h += '<div class="mx-panel lp-tools"><label class="mx-row" style="gap:8px">Platten <select class="mx-sel" id="lpN">' + [4, 5, 6, 7].map(function (x) { return '<option' + (x === n ? ' selected' : '') + '>' + x + '</option>'; }).join('') + '</select></label>' +
      '<div class="lp-seg" role="group" aria-label="Klickmodus"><button data-m="start" aria-pressed="' + (modus === 'start') + '"><i class="pin"></i> Start</button><button data-m="ziel" aria-pressed="' + (modus === 'ziel') + '"><i class="ring"></i> Ziel</button></div>' +
      '<span class="mx-muted" style="font-size:13px">Linksklick: ' + (modus === 'start' ? 'Startstift' : 'Ziel') + ' · Rechtsklick: Ziel</span><span class="sp" style="flex:1"></span>' +
      '<button class="btn" id="lpReset">Zurücksetzen</button></div>';
    h += '<div class="lp-plates">';
    for (var i = 0; i < n; i++) {
      var p = st.platten[i], moving = akt && (akt.platte - 1 === i), dd = akt ? deltas(st.links, akt.platte - 1, akt.richtung, n)[i] : 0;
      h += '<article class="lp-plate' + (moving ? ' aktiv' : dd ? ' mit' : '') + '" data-p="' + i + '"><div class="lp-no">' + (i + 1) + '<small>' + (i === 0 ? 'hinten' : i === n - 1 ? 'vorne' : '') + '</small></div>' +
        '<button class="lp-arrow" data-try="L" data-p="' + i + '" title="Platte ' + (i + 1) + ' nach links (A) – ausprobieren">◀</button><div class="lp-holes">';
      for (var j = 0; j < HOLES; j++) {
        var istStart = p.start === j, istZiel = p.ziel === j, istPos = pos[i] === j;
        h += '<button class="lp-hole' + (istZiel ? ' ziel' : '') + (istPos && pos[i] === p.ziel ? ' treffer' : '') + '" data-p="' + i + '" data-h="' + j + '" aria-label="Platte ' + (i + 1) + ', Loch ' + (j + 1) + '"><span class="n">' + (j + 1) + '</span>' +
          (istPos ? '<span class="stift"></span>' : '') + (istStart && !istPos ? '<span class="geist"></span>' : '') + '</button>';
      }
      h += '</div><button class="lp-arrow" data-try="R" data-p="' + i + '" title="Platte ' + (i + 1) + ' nach rechts (D) – ausprobieren">▶</button><div class="lp-links" title="Kopplungen: was passiert mit den anderen Platten, wenn Platte ' + (i + 1) + ' bewegt wird">';
      for (var t = 0; t < n; t++) {
        var lk = st.links[i][t];
        h += t === i ? '<span class="lp-lk self">' + (t + 1) + '</span>' : '<button class="lp-lk ' + lk + '" data-p="' + i + '" data-t="' + t + '" title="Platte ' + (t + 1) + ': ' + ({ none: 'keine Kopplung', same: 'bewegt sich gleich', opposite: 'bewegt sich gegenläufig' })[lk] + '"><small>' + (t + 1) + '</small>' + ({ none: '·', same: '=', opposite: '≠' })[lk] + '</button>';
      }
      h += '</div></article>';
    }
    h += '</div><div class="mx-row" style="justify-content:center"><button class="btn gold lp-solve" id="lpSolve">Schloss lösen</button>' + (sim && !gleich(sim, startPos()) ? '<button class="btn" id="lpSimR">Stifte auf Start zurück</button>' : '') + '</div>';
    h += '<details class="mx-panel lp-help"><summary><b>So funktioniert’s</b></summary>' + hilfe() + '</details></section>';
    // Seitenleiste
    h += '<aside class="lp-side"><div class="mx-panel"><h2 class="mx-h">Lösung</h2>' + loesungHtml() + '</div>' +
      '<div class="mx-panel"><h2 class="mx-h">Truhen</h2><div class="mx-row" style="margin-top:10px"><input class="mx-input" id="lpName" placeholder="Name der Truhe, z. B. Hunos Truhe" style="flex:1;min-width:0" value="' + esc(st.name || '') + '"><button class="btn" id="lpSave">Speichern</button></div>' +
      '<p class="mx-muted" style="font-size:13px;margin:6px 0 0">' + esc(status || 'Mit Namen wird die Truhe beim Lösen automatisch gespeichert.') + '</p><ul class="lp-list">' + liste() + '</ul></div></aside></div>';
    root.innerHTML = h; bind();
  }
  function gleich(a, b) { return a.length === b.length && a.every(function (x, i) { return x === b[i]; }); }
  function loesungHtml() {
    if (!loesung) return '<p class="mx-muted">Stifte einstellen, Kopplungen setzen und „Schloss lösen“ drücken.</p>';
    if (!loesung.ok) return '<p class="lp-err">' + esc(loesung.fehler) + '</p>';
    var z = loesung.zuege;
    if (!z.length) return '<p class="ok">Schon gelöst – alle Stifte stehen auf dem Ziel.</p>';
    var h = '<div class="lp-sum"><b>' + z.length + '</b> Züge · <b>' + gruppiert(z).length + '</b> Schritte</div>' +
      '<div class="lp-seg" style="margin:10px 0"><button data-v="zuege" aria-pressed="' + (ansicht === 'zuege') + '">Züge</button><button data-v="kette" aria-pressed="' + (ansicht === 'kette') + '">Tastenfolge</button></div>';
    if (ansicht === 'kette') {
      h += '<p class="mx-muted" style="font-size:13px">R = zur vordersten Platte · W/S = Platte nach hinten/vorne wechseln · A/D = Platte nach links/rechts. Wiederholungen sind zusammengefasst.</p><div class="lp-keys">' +
        kette(z, st.n).map(function (r) { return '<kbd class="k-' + r.k + '">' + r.k + (r.n > 1 ? '<sup>×' + r.n + '</sup>' : '') + '</kbd>'; }).join('') + '</div>';
    } else {
      h += '<div class="lp-step"><button class="btn" id="lpPrev" ' + (schritt <= 0 ? 'disabled' : '') + '>◀</button><span>Zug <b>' + Math.min(schritt + 1, z.length) + '</b> / ' + z.length + (schritt >= z.length ? ' – <span class="ok">offen!</span>' : '') + '</span><button class="btn" id="lpNext" ' + (schritt >= z.length ? 'disabled' : '') + '>▶</button></div>' +
        '<ol class="lp-moves">' + gruppiert(z).map(function (r) {
          var on = schritt >= r.ab && schritt < r.ab + r.n, done = schritt >= r.ab + r.n;
          return '<li class="' + (on ? 'on' : done ? 'done' : '') + '" data-ab="' + r.ab + '"><span class="pl">Platte ' + r.platte + '</span><span class="dir">' + (r.richtung === 'L' ? '◀ links (A)' : 'rechts (D) ▶') + '</span>' + (r.n > 1 ? '<span class="x">×' + r.n + '</span>' : '') + '</li>';
        }).join('') + '</ol>';
    }
    return h;
  }
  function liste() {
    var all = store.all(), ids = Object.keys(all).sort(function (a, b) { return all[a].name.localeCompare(all[b].name, 'de'); });
    var h = ids.map(function (id) { return '<li><button class="lk" data-load="' + esc(id) + '">' + esc(all[id].name) + '</button><small>' + all[id].gateCount + ' Platten' + (all[id].solutionMoves ? ' · ' + all[id].solutionMoves.length + ' Züge' : '') + '</small><button class="lp-del" data-del="' + esc(id) + '" title="Löschen">✕</button></li>'; }).join('');
    h += Object.keys(BEISPIELE).map(function (k) { return '<li class="bsp"><button class="lk" data-bsp="' + esc(k) + '">' + esc(k) + '</button><small>Beispiel</small></li>'; }).join('');
    return h || '<li class="mx-muted">Noch keine Truhen gespeichert.</li>';
  }
  function hilfe() {
    var svg = '<svg viewBox="0 0 420 170" class="lp-svg" role="img" aria-label="Plattenreihenfolge im Spiel">';
    for (var i = 5; i >= 0; i--) {
      var x = 40 + (5 - i) * 0 + i * 34, y = 20 + i * 18;
      svg += '<g><rect x="' + x + '" y="' + y + '" width="230" height="100" rx="14" fill="#2d2924" stroke="#8d8577" stroke-width="2"/>';
      for (var j = 0; j < 7; j++) svg += '<circle cx="' + (x + 40 + j * 26) + '" cy="' + (y + 12) + '" r="5" fill="#0d0b09" stroke="#8d8577"/>';
      svg += '<text x="' + (x + 14) + '" y="' + (y + 16) + '" fill="#e0b04a" font-size="14" font-weight="700">' + (i + 1) + '</text></g>';
    }
    svg += '<text x="300" y="40" fill="#cfc6b6" font-size="12">1 = hinterste Platte</text><text x="300" y="150" fill="#cfc6b6" font-size="12">höchste Nr. = vorne,</text><text x="300" y="165" fill="#cfc6b6" font-size="12">dort sitzt der Dietrich</text></svg>';
    return '<div class="lp-helpgrid"><div>' + svg + '</div><div><p><b>Reihenfolge:</b> Platte 1 ist die hinterste, die höchste Nummer die vorderste – dort setzt der Dietrich an. Auf jeder Platte zählen die Löcher 1–7 von links nach rechts.</p>' +
      '<p><b>Stifte:</b> Linksklick setzt die <span class="ok">Startposition</span> (goldener Stift), Rechtsklick das <b>Ziel</b> (grüner Ring, Standard: Loch 4). Erneuter Klick entfernt die Markierung. Alternativ oben den Modus umschalten.</p>' +
      '<p><b>Kopplungen:</b> Rechts neben jeder Platte steht je ein Feld pro anderer Platte. Klick wechselt <b>·</b> (keine) → <b>=</b> (bewegt sich gleich mit) → <b>≠</b> (bewegt sich gegenläufig), wenn <i>diese</i> Platte verschoben wird.</p>' +
      '<p><b>Richtung:</b> „links (A)“ schiebt die Platte nach links – der Stift landet dadurch ein Loch weiter <i>rechts</i>. Die Stifte stoßen an Loch 1 und 7 an (kein Umlaufen).</p>' +
      '<p><b>Ausprobieren:</b> Mit ◀ ▶ neben einer Platte spielst du einen Zug inklusive aller Kopplungen nach – so prüfst du, ob deine Kopplungen stimmen.</p>' +
      '<p class="mx-muted" style="font-size:13px">Regeln und Lösungsverfahren (kürzeste Zugfolge per Breitensuche, bei Gleichstand möglichst wenige Plattenwechsel) nach dem „Gothic Remake Lockpick Solver“ von Xetoxyc.</p></div></div>';
  }
  function bind() {
    var q = function (s) { return root.querySelectorAll(s); };
    document.getElementById('lpN').onchange = function (e) { st.n = +e.target.value; loesung = null; simReset(); render(); };
    q('.lp-tools .lp-seg button').forEach(function (b) { b.onclick = function () { modus = b.getAttribute('data-m'); render(); }; });
    document.getElementById('lpReset').onclick = function () { var n = st.n; st = neu(n); loesung = null; sim = null; status = ''; render(); };
    q('.lp-hole').forEach(function (b) {
      var set = function (feld) { var p = st.platten[+b.getAttribute('data-p')], h = +b.getAttribute('data-h'); p[feld] = p[feld] === h ? null : h; loesung = null; simReset(); render(); };
      b.onclick = function () { set(modus); };
      b.oncontextmenu = function (e) { e.preventDefault(); set('ziel'); };
    });
    q('.lp-lk[data-t]').forEach(function (b) { b.onclick = function () { var i = +b.getAttribute('data-p'), t = +b.getAttribute('data-t'); st.links[i][t] = { none: 'same', same: 'opposite', opposite: 'none' }[st.links[i][t]]; loesung = null; simReset(); render(); }; });
    q('.lp-arrow').forEach(function (b) {
      b.onclick = function () {
        var p = sim || startPos(); if (p.some(function (x) { return x === null; })) return GC.toast('Erst bei allen Platten einen Startstift setzen', true);
        var r = zug(p, st.links, +b.getAttribute('data-p'), b.getAttribute('data-try'), st.n);
        if (!r) return GC.toast('Geht nicht – ein Stift würde über den Rand geschoben', true);
        sim = r; render();
      };
    });
    var sr = document.getElementById('lpSimR'); if (sr) sr.onclick = function () { simReset(); render(); };
    document.getElementById('lpSolve').onclick = function () {
      var t = performance.now(); loesung = loesen(); schritt = 0; sim = startPos();
      if (loesung.ok) { status = 'Gelöst in ' + Math.round(performance.now() - t) + ' ms.'; var nm = (document.getElementById('lpName').value || '').trim(); if (nm) speichern(nm, true); }
      render();
    };
    q('.lp-side .lp-seg button').forEach(function (b) { b.onclick = function () { ansicht = b.getAttribute('data-v'); render(); }; });
    var pv = document.getElementById('lpPrev'), nx = document.getElementById('lpNext');
    if (pv) pv.onclick = function () { schritt = Math.max(0, schritt - 1); sim = simBis(schritt); render(); };
    if (nx) nx.onclick = function () { schritt = Math.min(loesung.zuege.length, schritt + 1); sim = simBis(schritt); render(); };
    q('.lp-moves li').forEach(function (li) { li.onclick = function () { schritt = +li.getAttribute('data-ab'); sim = simBis(schritt); render(); }; });
    document.getElementById('lpSave').onclick = function () { var nm = (document.getElementById('lpName').value || '').trim(); if (!nm) return GC.toast('Bitte einen Namen eingeben', true); speichern(nm); render(); };
    document.getElementById('lpName').oninput = function (e) { st.name = e.target.value; };
    q('[data-load]').forEach(function (b) { b.onclick = function () { laden(store.get(b.getAttribute('data-load'))); }; });
    q('[data-bsp]').forEach(function (b) { b.onclick = function () { laden(Object.assign({ name: b.getAttribute('data-bsp') + ' (Beispiel)' }, BEISPIELE[b.getAttribute('data-bsp')])); }; });
    q('[data-del]').forEach(function (b) { b.onclick = function () { if (confirm('Truhe löschen?')) { store.set(b.getAttribute('data-del'), null); render(); } }; });
  }
  function slug(s) { return s.toLowerCase().normalize('NFKD').replace(/[̀-ͯ]/g, '').replace(/ß/g, 'ss').replace(/[^a-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 40) || 'truhe'; }
  function speichern(nm, auto) {
    var n = st.n, rec = { name: nm, gateCount: n, geaendert: Date.now(),
      initialPins: st.platten.slice(0, n).map(function (p) { return p.start === null ? null : p.start + 1; }),
      solutionPins: st.platten.slice(0, n).map(function (p) { return p.ziel === null ? null : p.ziel + 1; }),
      links: st.links.slice(0, n).map(function (r) { return r.slice(0, n); }) };
    if (loesung && loesung.ok) rec.solutionMoves = loesung.zuege.map(function (m) { return { card: m.platte, direction: m.richtung === 'L' ? 'left' : 'right' }; });
    store.set(slug(nm), rec); st.name = nm;
    status = auto ? 'Gelöst und als „' + nm + '“ gespeichert (' + (rec.solutionMoves || []).length + ' Züge).' : '„' + nm + '“ gespeichert.';
  }
  function laden(r) {
    if (!r) return;
    var n = Math.min(7, Math.max(4, r.gateCount || r.initialPins.length));
    st = neu(n); st.name = r.name;
    for (var i = 0; i < n; i++) {
      st.platten[i].start = r.initialPins[i] == null ? null : r.initialPins[i] - 1;
      st.platten[i].ziel = r.solutionPins[i] == null ? null : r.solutionPins[i] - 1;
      for (var j = 0; j < n; j++) st.links[i][j] = (r.links && r.links[i] && r.links[i][j]) || 'none';
    }
    loesung = r.solutionMoves ? { ok: true, zuege: r.solutionMoves.map(function (m) { return { platte: m.card, richtung: m.direction === 'left' ? 'L' : 'R' }; }) } : null;
    simReset(); status = '„' + r.name + '“ geladen.'; render();
  }
  document.addEventListener('keydown', function (e) {
    if (!loesung || !loesung.ok || e.target.tagName === 'INPUT') return;
    if (e.key === 'ArrowRight') { var b = document.getElementById('lpNext'); if (b && !b.disabled) b.click(); }
    if (e.key === 'ArrowLeft') { var a = document.getElementById('lpPrev'); if (a && !a.disabled) a.click(); }
  });
  store.load().then(function () { simReset(); render(); }).catch(function (e) { root.innerHTML = '<div class="mx-panel">Fehler: ' + esc(e.message) + '</div>'; });
})();
