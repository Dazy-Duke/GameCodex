// Baldur's Gate: EE – Werkzeuge: Charakterplaner, Attribute & Ruf, Klassentabellen, Schwächen-Tabelle
// Copyright (c) 2026 by: Sascha Pick
(function () {
  'use strict';
  var R = null, root = document.getElementById('wz'), esc = GC.esc;
  var st = GC.store('baldurs_gate', 'planer');
  var ATTR = [['str', 'Stärke'], ['dex', 'Geschicklichkeit'], ['con', 'Konstitution'], ['int', 'Intelligenz'], ['wis', 'Weisheit'], ['cha', 'Charisma']];
  var TABS = [['planer', 'Charakterplaner'], ['attribute', 'Attribute & Ruf'], ['klassen', 'Klassentabellen'], ['schwaechen', 'Schwächen der Kreaturen']];
  var tab = (location.hash || '#planer').slice(1);
  var P = { volk: 'mensch', klasse: 'kaempfer', gesinnung: 'Rechtschaffen gut', stufe: 1, str: 18, strx: 0, dex: 15, con: 16, int: 10, wis: 10, cha: 10 };

  function K(id) { return R.klassen.filter(function (k) { return k.id === id; })[0]; }
  function V(id) { return R.voelker.filter(function (v) { return v.id === id; })[0]; }
  function fmt(n) { return n == null ? '–' : String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); }
  function table(sp, zeilen, hl) {
    return '<div class="wz-tw"><table class="wz-t"><thead><tr>' + sp.map(function (s) { return '<th>' + esc(s) + '</th>'; }).join('') + '</tr></thead><tbody>' +
      zeilen.map(function (z, i) { return '<tr' + (hl != null && hl === i ? ' class="hl"' : '') + '>' + z.map(function (c) { return '<td>' + esc(c) + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table></div>';
  }
  function klassenVon(kid) { return kid.split('/').map(K).filter(Boolean); }
  function rwFor(gruppe, stufe) { var l = R.rettungswuerfe[gruppe]; for (var i = 0; i < l.length; i++) if (stufe <= l[i].bis) return l[i].werte; return l[l.length - 1].werte; }
  function etw0(gruppe, stufe) { var e = R.etw0[gruppe]; return 20 - Math.floor((stufe - 1) / e.pro) * e.um; }

  // ---------------------------------------------------------------- Planer
  function planer() {
    var v = V(P.volk); if (!v) { P.volk = 'mensch'; v = V('mensch'); }
    var opts = v.klassen.concat(v.multi);
    if (opts.indexOf(P.klasse) < 0) P.klasse = opts[0];
    var kl = klassenVon(P.klasse), krieger = kl.some(function (k) { return k.gruppe === 'krieger'; });
    var eff = {}; ATTR.forEach(function (a) { eff[a[0]] = (+P[a[0]] || 0); });
    var probleme = [];
    kl.forEach(function (k) {
      Object.keys(k.min).forEach(function (a) { if (eff[a] < k.min[a]) probleme.push(k.name + ' braucht ' + attrName(a) + ' ≥ ' + k.min[a]); });
      if (k.gesinnung) probleme.push(k.name + ': Gesinnung ' + k.gesinnung);
    });
    var h = '<section class="mx-panel"><h2 class="mx-h">Charakterplaner</h2><p class="mx-muted">Volk, Klasse und Attribute wählen – der Planer prüft die Voraussetzungen und zeigt die Werte aus den Spieltabellen. Die Attributwerte sind die Endwerte nach Volksmodifikatoren (so wie im Spiel angezeigt). Deine Auswahl wird gespeichert.</p>' +
      '<div class="wz-form">' +
      sel('volk', 'Volk', R.voelker.map(function (x) { return [x.id, x.name]; })) +
      sel('klasse', 'Klasse', opts.map(function (id) { return [id, klassenVon(id).map(function (k) { return k.name; }).join(' / ')]; })) +
      sel('gesinnung', 'Gesinnung', R.gesinnungen.map(function (g) { return [g, g]; })) +
      '<label>Stufe<input class="mx-input" type="number" min="1" max="20" data-k="stufe" value="' + P.stufe + '"></label></div>' +
      '<div class="wz-attr">' + ATTR.map(function (a) {
        var m = v.mod[a[0]]; var extra = '';
        if (a[0] === 'str' && krieger && +P.str === 18) extra = '<input class="mx-input wz-x" type="number" min="0" max="100" data-k="strx" value="' + (P.strx || 0) + '" title="Außergewöhnliche Stärke 18/xx (0 = keine, 100 = 18/00)">';
        return '<label class="wz-a"><span>' + a[1] + (m ? ' <em>' + (m > 0 ? '+' : '') + m + ' Volk</em>' : '') + '</span><span class="wz-ai"><input class="mx-input" type="number" min="3" max="25" data-k="' + a[0] + '" value="' + P[a[0]] + '">' + extra + '</span></label>';
      }).join('') + '</div>' +
      (v.hinweis ? '<p class="mx-muted">' + esc(v.hinweis) + '</p>' : '') +
      '<div class="wz-check">' + (probleme.length ? probleme.map(function (p) { return '<span class="' + (/Gesinnung/.test(p) ? 'info' : 'warn') + '">' + esc(p) + '</span>'; }).join('') : '<span class="ok">Alle Voraussetzungen erfüllt</span>') + '</div></section>';
    // Abgeleitete Werte
    var s = +P.stufe || 1, rows = [];
    var strKey = String(eff.str); if (eff.str === 18 && krieger && P.strx > 0) strKey = P.strx >= 100 ? '18/00' : P.strx >= 91 ? '18/91–99' : P.strx >= 76 ? '18/76–90' : P.strx >= 51 ? '18/51–75' : '18/01–50';
    var str = R.attribute[0].zeilen.filter(function (z) { return z[0] === strKey; })[0] || ['', '', '', '', ''];
    var dex = R.attribute[1].zeilen[eff.dex - 1] || [], con = R.attribute[2].zeilen[eff.con - 1] || [];
    var intr = R.attribute[3].zeilen[eff.int - 3] || [], wis = R.attribute[4].zeilen[eff.wis - 3] || [], cha = R.attribute[5].zeilen[eff.cha - 1] || [];
    var gruppen = kl.map(function (k) { return k.gruppe; }).filter(Boolean);
    var thac0 = gruppen.length ? Math.min.apply(null, gruppen.map(function (g) { return etw0(g, s); })) : null;
    var rw = R.rw_namen.map(function (n, i) { return gruppen.length ? Math.min.apply(null, gruppen.map(function (g) { return rwFor(g, s)[i]; })) : null; });
    var xp = kl.map(function (k) { return k.xp ? R.xp[k.xp][Math.min(s, 20) - 1] : null; });
    var xpSumme = xp.some(function (x) { return x == null; }) ? null : xp.reduce(function (a, b) { return a + b; }, 0);
    h += '<section class="mx-panel"><h3 class="mx-h wz-h3">Werte auf Stufe ' + s + '</h3><div class="mx-stats">' +
      stat('ETW0', thac0 == null ? '–' : thac0 + (str[1] && str[1] !== '0' ? ' (Nahkampf ' + (thac0 - parseInt(str[1], 10)) + ')' : ''), 'kleiner ist besser') +
      stat('Erfahrung für Stufe ' + s, fmt(xpSumme), kl.length > 1 ? 'Summe aller Klassen (mehrklassig)' : (kl[0].xp ? '' : 'Tabelle nicht hinterlegt')) +
      stat('Trefferwürfel', kl.map(function (k) { return k.tw; }).join(' / '), kl.length > 1 ? 'TP werden gemittelt' : '') +
      stat('TP-Bonus je Stufe', krieger ? con[2] : con[1], 'aus Konstitution') +
      stat('RK-Bonus', dex[2] || '0', 'aus Geschicklichkeit') +
      stat('Schaden (Stärke)', str[2], 'Traglast ' + (str[4] || '–')) + '</div>' +
      '<h3 class="mx-h wz-h3">Rettungswürfe</h3><div class="mx-stats">' + R.rw_namen.map(function (n, i) { return stat(n, rw[i] == null ? '–' : rw[i], ''); }).join('') + '</div>' +
      (kl.some(function (k) { return k.id === 'paladin'; }) ? '<p class="mx-muted">Paladine erhalten zusätzlich +2 auf alle Rettungswürfe.</p>' : '') +
      (kl.some(function (k) { return !k.gruppe; }) ? '<p class="mx-muted">Für den Mönch sind ETW0 und Rettungswürfe nicht hinterlegt (eigene Tabellen).</p>' : '') +
      zauberBlock(kl, s, intr, wis) + '</section>';
    h += '<section class="mx-panel"><h3 class="mx-h wz-h3">Mehrklassig & zweiklassig</h3><div class="wz-two"><div><b>Mehrklassig</b><ul>' + R.mehrklassig.map(li).join('') + '</ul></div><div><b>Zweiklassig</b><ul>' + R.zweiklassig.map(li).join('') +
      '</ul>' + (P.volk === 'mensch' ? '<p class="mx-muted">' + zweiOptionen() + '</p>' : '') + '</div></div></section>';
    return h;
  }
  function zweiOptionen() {
    var basis = ['kaempfer', 'waldlaeufer', 'kleriker', 'druide', 'magier', 'dieb'];
    var k = K(P.klasse); if (!k || basis.indexOf(k.id) < 0) return 'Mit dieser Klasse ist Zweiklassigkeit nicht möglich.';
    var ok = basis.filter(function (b) { if (b === k.id) return false; var n = K(b); return n.prim.every(function (a) { return (+P[a] || 0) >= 17; }); }).map(function (b) { return K(b).name; });
    var alt = k.prim.every(function (a) { return (+P[a] || 0) >= 15; });
    return !alt ? 'Für einen Klassenwechsel braucht ' + k.name + ' mindestens 15 in ' + k.prim.map(attrName).join(', ') + '.' :
      ok.length ? 'Mit deinen Werten möglich: ' + k.name + ' → ' + ok.join(', ') + '.' : 'Für keine neue Klasse reichen die Werte (17 im Primärattribut nötig).';
  }
  function zauberBlock(kl, s, intr, wis) {
    var out = '';
    kl.forEach(function (k) {
      var t = k.gruppe === 'magier' && k.id === 'magier' ? R.zauberplaetze.magier : (k.gruppe === 'priester' && k.id !== 'schamane' ? R.zauberplaetze.priester : null);
      if (!t) return;
      var z = t[Math.min(s, 20) - 1];
      out += '<h3 class="mx-h wz-h3">Zauberplätze ' + esc(k.name) + '</h3><div class="wz-slots">' + z.map(function (n, i) { return '<span><small>Grad ' + (i + 1) + '</small><b>' + n + '</b></span>'; }).join('') + '</div>' +
        (k.id === 'magier' ? '<p class="mx-muted">Intelligenz ' + esc(intr[0]) + ': max. Grad ' + esc(intr[1]) + ', Lernchance ' + esc(intr[2]) + '.</p>' : '<p class="mx-muted">Bonuszauber durch Weisheit ' + esc(wis[0]) + ': ' + esc(wis[1]) + ' (kumulativ ab 13).</p>');
    });
    return out;
  }
  function attrName(a) { return ATTR.filter(function (x) { return x[0] === a; })[0][1]; }
  function li(t) { return '<li>' + esc(t) + '</li>'; }
  function stat(t, v, s) { return '<div class="mx-stat"><small>' + esc(t) + '</small><b>' + esc(v) + '</b>' + (s ? '<small>' + esc(s) + '</small>' : '') + '</div>'; }
  function sel(k, t, o) { return '<label>' + t + '<select class="mx-sel" data-k="' + k + '">' + o.map(function (x) { return '<option value="' + esc(x[0]) + '"' + (String(P[k]) === String(x[0]) ? ' selected' : '') + '>' + esc(x[1]) + '</option>'; }).join('') + '</select></label>'; }

  // ---------------------------------------------------------------- Attribute & Ruf
  var attrSel = 'str';
  function attribute() {
    var a = R.attribute.filter(function (x) { return x.id === attrSel; })[0];
    return '<section class="mx-panel"><h2 class="mx-h">Attribut- und Rufauswirkungen</h2><div class="mx-row wz-chips">' + R.attribute.map(function (x) {
      return '<button class="chip" data-attr="' + x.id + '" aria-pressed="' + (x.id === attrSel) + '">' + esc(x.name) + '</button>'; }).join('') + '</div>' +
      table(a.spalten, a.zeilen) + '<p class="mx-muted">' + esc(a.hinweis) + '</p></section>' +
      '<section class="mx-panel"><h2 class="mx-h">Ruf</h2>' + table(R.ruf.spalten, R.ruf.zeilen) + '<p class="mx-muted">' + esc(R.ruf.hinweis) + '</p></section>';
  }
  // ---------------------------------------------------------------- Klassentabellen
  var klSel = 'kaempfer';
  function klassen() {
    var k = K(klSel), h = '<section class="mx-panel"><h2 class="mx-h">Klassentabellen</h2><p class="mx-muted">Erfahrung pro Stufe, ETW0, Rettungswürfe und Zauberplätze. Stufengrenze im Hauptspiel: ' + fmt(R.xp_grenze.bg1) + ' EP, mit Siege of Dragonspear ' + fmt(R.xp_grenze.sod) + ' EP.</p><div class="mx-row wz-chips">' +
      R.klassen.map(function (x) { return '<button class="chip" data-kl="' + x.id + '" aria-pressed="' + (x.id === klSel) + '">' + esc(x.name) + '</button>'; }).join('') + '</div>';
    var rows = [];
    for (var s = 1; s <= 20; s++) {
      var r = [s, k.xp ? fmt(R.xp[k.xp][s - 1]) : '–', k.gruppe ? etw0(k.gruppe, s) : '–'];
      var w = k.gruppe ? rwFor(k.gruppe, s) : [null, null, null, null, null];
      r = r.concat(w.map(function (x) { return x == null ? '–' : x; }));
      var z = k.id === 'magier' || k.id === 'hexenmeister' ? R.zauberplaetze.magier[s - 1] : (k.id === 'kleriker' || k.id === 'druide' ? R.zauberplaetze.priester[s - 1] : null);
      r.push(z ? z.join(' / ') : '–');
      rows.push(r.map(String));
    }
    h += table(['Stufe', 'Erfahrung', 'ETW0'].concat(R.rw_namen, ['Zauberplätze je Grad']), rows) +
      '<p class="mx-muted">Trefferwürfel ' + esc(k.tw) + ' · Voraussetzungen: ' + Object.keys(k.min).map(function (a) { return attrName(a) + ' ' + k.min[a]; }).join(', ') + (k.gesinnung ? ' · ' + esc(k.gesinnung) : '') +
      (k.id === 'hexenmeister' ? ' · Hexenmeister nutzen eigene Zaubertabellen (mehr Plätze, weniger bekannte Zauber) – angezeigt sind die Magier-Plätze als Richtwert.' : '') +
      (!k.xp ? ' · Erfahrungstabelle dieser Klasse nicht hinterlegt.' : '') + '</p></section>';
    return h;
  }
  // ---------------------------------------------------------------- Schwächen
  var sw = { q: '', sort: -1, auf: true };
  function schwaechen() {
    var S = R.schwaechen, list = S.kreaturen.filter(function (k) { return !sw.q || k.name.toLowerCase().indexOf(sw.q) >= 0; });
    if (sw.sort >= 0) list = list.slice().sort(function (a, b) { var x = a.werte[sw.sort], y = b.werte[sw.sort]; x = x == null ? 0 : x; y = y == null ? 0 : y; return sw.auf ? y - x : x - y; });
    return '<section class="mx-panel"><h2 class="mx-h">Schwächen & Resistenzen der Kreaturen</h2><p class="mx-muted">' + esc(S.hinweis) + ' Spaltenkopf anklicken zum Sortieren (höchste Verwundbarkeit zuerst).</p>' +
      '<input class="mx-input wz-q" placeholder="Kreatur suchen …" value="' + esc(sw.q) + '">' +
      '<div class="wz-tw"><table class="wz-t wz-sw"><thead><tr><th>Kreatur</th>' + S.spalten.map(function (s, i) { return '<th data-sort="' + i + '" class="srt' + (sw.sort === i ? ' on' : '') + '">' + esc(s) + '</th>'; }).join('') + '</tr></thead><tbody>' +
      list.map(function (k) { return '<tr><td>' + esc(k.name) + '</td>' + k.werte.map(function (v) {
        if (v == null) return '<td></td>';
        var c = v > 0 ? 'vw' : v <= -101 ? 'heal' : v <= -100 ? 'imm' : 'res';
        return '<td class="' + c + '">' + (v > 0 ? '+' : '') + v + ' %</td>'; }).join('') + '</tr>'; }).join('') +
      '</tbody></table></div><p class="mx-muted">' + list.length + ' von ' + S.kreaturen.length + ' Kreaturen · Legende: <span class="vw">verwundbar</span> <span class="res">resistent</span> <span class="imm">immun</span> <span class="heal">wird geheilt</span></p></section>';
  }

  function render() {
    var nav = '<nav class="mx-row wz-tabs">' + TABS.map(function (t) { return '<a class="chip" href="#' + t[0] + '" aria-pressed="' + (tab === t[0]) + '">' + t[1] + '</a>'; }).join('') + '</nav>';
    var body = tab === 'attribute' ? attribute() : tab === 'klassen' ? klassen() : tab === 'schwaechen' ? schwaechen() : planer();
    root.innerHTML = nav + body + '<p class="mx-muted wz-q2">' + esc(R.quelle) + '</p>';
  }
  root.addEventListener('change', function (e) {
    var k = e.target.getAttribute('data-k'); if (!k) return;
    var v = e.target.value; P[k] = /^(stufe|strx|str|dex|con|int|wis|cha)$/.test(k) ? Math.max(0, Math.min(k === 'strx' ? 100 : k === 'stufe' ? 20 : 25, parseInt(v, 10) || 0)) : v;
    st.replace(P); render();
  });
  root.addEventListener('input', function (e) {
    if (e.target.classList.contains('wz-q')) { sw.q = e.target.value.toLowerCase(); var pos = e.target.selectionStart; render(); var q = root.querySelector('.wz-q'); q.focus(); q.setSelectionRange(pos, pos); }
  });
  root.addEventListener('click', function (e) {
    var b = e.target.closest('[data-attr],[data-kl],[data-sort]'); if (!b) return;
    if (b.dataset.attr) attrSel = b.dataset.attr;
    if (b.dataset.kl) klSel = b.dataset.kl;
    if (b.dataset.sort) { var i = +b.dataset.sort; if (sw.sort === i) sw.auf = !sw.auf; else { sw.sort = i; sw.auf = true; } }
    render();
  });
  window.addEventListener('hashchange', function () { tab = (location.hash || '#planer').slice(1); render(); });
  Promise.all([GC.api('/inhalt/baldurs_gate/regeln.json'), st.load().catch(function () { return {}; })]).then(function (r) {
    R = r[0]; Object.keys(r[1] || {}).forEach(function (k) { P[k] = r[1][k]; }); render();
  }).catch(function (e) { root.innerHTML = '<div class="mx-panel">Fehler beim Laden: ' + esc(e.message) + '</div>'; });
})();
