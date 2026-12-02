// Baldur's Gate 3 – Build-Planer: Volk, Hintergrund, Point-Buy, Multiklasse bis Stufe 12, Talente. Copyright (c) 2026 by: Sascha Pick
(function () {
  'use strict';
  var root = document.getElementById('pl'), esc = GC.esc, R = null, KEY = 'gc_bg3_build';
  var KOSTEN = { 8: 0, 9: 1, 10: 2, 11: 3, 12: 4, 13: 5, 14: 7, 15: 9 };
  var S = { name: 'Mein Build', volk: 0, sub: 0, hg: 0, basis: [8, 8, 8, 8, 8, 8], plus2: 0, plus1: 1, stufen: ['kaempfer'], uk: {}, tal: {} };
  try { var g = JSON.parse(localStorage.getItem(KEY) || 'null'); if (g && g.stufen) S = g; } catch (e) {}
  function speichern() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  function kl(id) { return R.klassen.filter(function (k) { return k[0] === id; })[0]; }
  function mod(v) { var m = Math.floor((v - 10) / 2); return (m >= 0 ? '+' : '') + m; }
  function opt(liste, wert) { return liste.map(function (o, i) { var v = Array.isArray(o) ? o[0] : o, t = Array.isArray(o) ? o[1] : o; return '<option value="' + esc(v) + '"' + (String(v) === String(wert) ? ' selected' : '') + '>' + esc(t) + '</option>'; }).join(''); }

  function rechne() {
    var att = S.basis.slice(); att[S.plus2] += 2; if (S.plus1 !== S.plus2) att[S.plus1] += 1;
    var zaehl = {}, talentPlaetze = [];
    S.stufen.forEach(function (id, i) {
      zaehl[id] = (zaehl[id] || 0) + 1;
      var k = kl(id); if (k[6].indexOf(zaehl[id]) >= 0) talentPlaetze.push({ stufe: i + 1, klasse: k[1], key: id + zaehl[id] });
    });
    talentPlaetze.forEach(function (t) {
      var w = S.tal[t.key]; if (!w) return;
      if (w.t === 'Attributswerterhöhung') { att[w.a] += 2; } else if (w.t && w.a != null && /\+1/.test(w.txt || '')) att[w.a] += 1;
    });
    att = att.map(function (v) { return Math.min(20, v); });
    var kon = Math.floor((att[2] - 10) / 2), tp = 0;
    S.stufen.forEach(function (id, i) { var tw = kl(id)[2]; tp += (i === 0 ? tw : tw / 2 + 1) + kon; });
    var lvl = S.stufen.length;
    return { att: att, tp: tp, ueb: 2 + Math.floor((lvl - 1) / 4), zaehl: zaehl, plaetze: talentPlaetze };
  }
  function render() {
    var r = rechne(), v = R.voelker[S.volk], erste = kl(S.stufen[0]), punkte = S.basis.reduce(function (a, b) { return a + KOSTEN[b]; }, 0);
    var tal = R.talente.map(function (t) { return [t[0], t[0]]; });
    var h = '<div class="pl-wrap"><section class="mx-panel pl-in">' +
      '<label class="pl-f"><span>Name</span><input class="mx-input" data-k="name" value="' + esc(S.name) + '"></label>' +
      '<h3>Herkunft</h3><div class="pl-row"><label class="pl-f"><span>Volk</span><select class="mx-sel" data-k="volk">' + opt(R.voelker.map(function (x, i) { return [i, x[0]]; }), S.volk) + '</select></label>' +
      '<label class="pl-f"><span>Untervolk</span><select class="mx-sel" data-k="sub">' + opt(v[1].map(function (x, i) { return [i, x]; }), S.sub) + '</select></label>' +
      '<label class="pl-f"><span>Hintergrund</span><select class="mx-sel" data-k="hg">' + opt(R.hintergruende.map(function (x, i) { return [i, x[0]]; }), S.hg) + '</select></label></div>' +
      '<p class="pl-k">' + esc(v[3]) + ' Bewegung ' + String(v[2]).replace('.', ',') + ' m.</p>' +
      '<h3>Attribute <small>Point-Buy: ' + punkte + ' / 27 Punkte</small></h3><table class="pl-att"><tr><th></th><th>Basis</th><th>+2</th><th>+1</th><th>Endwert</th></tr>' +
      R.attribute.map(function (a, i) {
        return '<tr' + (punkte > 27 ? ' class="zuviel"' : '') + '><th>' + a + '</th><td><button class="btn pl-m" data-a="' + i + '" data-d="-1">−</button><b>' + S.basis[i] + '</b><button class="btn pl-m" data-a="' + i + '" data-d="1">+</button></td>' +
          '<td><input type="radio" name="p2" data-p2="' + i + '"' + (S.plus2 === i ? ' checked' : '') + '></td><td><input type="radio" name="p1" data-p1="' + i + '"' + (S.plus1 === i ? ' checked' : '') + '></td>' +
          '<td><b class="pl-end">' + r.att[i] + '</b> <small>' + mod(r.att[i]) + '</small></td></tr>';
      }).join('') + '</table>' + (punkte > 27 ? '<p class="pl-warn">Zu viele Punkte ausgegeben – BG3 erlaubt 27.</p>' : '') +
      '<h3>Stufen <small>' + S.stufen.length + ' / 12</small></h3><ol class="pl-lv">' + S.stufen.map(function (id, i) {
        return '<li><select class="mx-sel" data-lv="' + i + '">' + opt(R.klassen.map(function (k) { return [k[0], k[1]]; }), id) + '</select>' + (i > 0 && i === S.stufen.length - 1 ? '<button class="btn" data-weg>Entfernen</button>' : '') + '</li>';
      }).join('') + '</ol>' + (S.stufen.length < 12 ? '<button class="btn gold" data-neu>Stufe hinzufügen</button>' : '') +
      '<h3>Unterklassen</h3>' + Object.keys(r.zaehl).map(function (id) {
        var k = kl(id); return '<label class="pl-f"><span>' + esc(k[1]) + ' (ab Stufe ' + k[7] + ')</span>' + (r.zaehl[id] >= k[7] ? '<select class="mx-sel" data-uk="' + id + '">' + opt([['', '– wählen –']].concat(k[8].map(function (u) { return [u, u]; })), S.uk[id] || '') + '</select>' : '<em class="pl-k">noch nicht verfügbar</em>') + '</label>';
      }).join('') +
      '<h3>Talente</h3>' + (r.plaetze.length ? r.plaetze.map(function (t) {
        var w = S.tal[t.key] || {}, txt = (R.talente.filter(function (x) { return x[0] === w.t; })[0] || [])[1] || '';
        var brauchtA = w.t === 'Attributswerterhöhung' || /\+1/.test(txt);
        return '<div class="pl-tal"><span>Stufe ' + t.stufe + ' · ' + esc(t.klasse) + '</span><select class="mx-sel" data-tal="' + t.key + '">' + opt([['', '– Talent wählen –']].concat(tal), w.t || '') + '</select>' +
          (brauchtA ? '<select class="mx-sel" data-tala="' + t.key + '">' + opt(R.attribute.map(function (a, i) { return [i, a + (w.t === 'Attributswerterhöhung' ? ' +2' : ' +1')]; }), w.a == null ? 0 : w.a) + '</select>' : '') +
          (txt ? '<small>' + esc(txt) + '</small>' : '') + '</div>';
      }).join('') : '<p class="pl-k">Das erste Talent gibt es mit Klassenstufe 4 (Kämpfer zusätzlich 6, Schurke 10).</p>') +
      '<div class="pl-akt"><button class="btn" data-reset>Zurücksetzen</button><button class="btn" data-kopie>Als Text kopieren</button></div></section>';
    var hg = R.hintergruende[S.hg];
    h += '<aside class="mx-panel pl-out"><h2 class="mx-h">' + esc(S.name) + '</h2><p class="pl-sub">' + esc(v[1][S.sub]) + ' · ' + Object.keys(r.zaehl).map(function (id) { return kl(id)[1] + ' ' + r.zaehl[id] + (S.uk[id] ? ' (' + S.uk[id] + ')' : ''); }).join(' / ') + '</p>' +
      '<div class="pl-kz"><div><small>Stufe</small><b>' + S.stufen.length + '</b></div><div><small>Trefferpunkte</small><b>' + r.tp + '</b></div><div><small>Übungsbonus</small><b>+' + r.ueb + '</b></div><div><small>Initiative</small><b>' + mod(r.att[1]) + '</b></div></div>' +
      '<div class="pl-attr">' + R.attribute.map(function (a, i) { return '<div class="' + (erste[3].indexOf(i) >= 0 ? 'rw' : '') + '"><small>' + a + '</small><b>' + r.att[i] + '</b><i>' + mod(r.att[i]) + '</i></div>'; }).join('') + '</div>' +
      '<p class="pl-k">Goldener Rahmen = Rettungswurf-Übung (aus der ersten Klasse ' + esc(erste[1]) + ').</p>' +
      '<h4>Fertigkeiten aus dem Hintergrund</h4><p>' + hg[1].map(esc).join(', ') + '</p>' +
      '<h4>Klassen</h4><ul>' + Object.keys(r.zaehl).map(function (id) { var k = kl(id); return '<li><b>' + esc(k[1]) + '</b> – W' + k[2] + ', Hauptattribut ' + esc(k[4]) + (k[5] != null ? ', Zauberattribut ' + R.attribute[k[5]] : '') + '. ' + esc(k[10]) + ' Fertigkeitswahl: ' + k[9] + '.</li>'; }).join('') + '</ul>' +
      '<p class="pl-k">Hinweis: TP nach BG3-Regel (1. Stufe volles Trefferwürfel-Maximum, danach Durchschnitt + KON). Boni durch Gegenstände, Elixiere und permanente Boni sind nicht eingerechnet.</p></aside></div>';
    root.innerHTML = h;
  }
  root.addEventListener('change', function (ev) {
    var t = ev.target, d = t.dataset;
    if (d.k) S[d.k] = d.k === 'name' ? t.value : +t.value;
    if (d.k === 'volk') S.sub = 0;
    if (d.p2) S.plus2 = +d.p2; if (d.p1) S.plus1 = +d.p1;
    if (d.lv) S.stufen[+d.lv] = t.value;
    if (d.uk) S.uk[d.uk] = t.value;
    if (d.tal) S.tal[d.tal] = { t: t.value, a: 0, txt: (R.talente.filter(function (x) { return x[0] === t.value; })[0] || [])[1] };
    if (d.tala) S.tal[d.tala].a = +t.value;
    speichern(); render();
  });
  root.addEventListener('click', function (ev) {
    var b = ev.target.closest('button'); if (!b) return; var d = b.dataset;
    if (d.a) { var i = +d.a, n = S.basis[i] + +d.d; if (n >= 8 && n <= 15) S.basis[i] = n; }
    if (d.neu !== undefined) S.stufen.push(S.stufen[S.stufen.length - 1]);
    if (d.weg !== undefined) S.stufen.pop();
    if (d.reset !== undefined) { S = { name: 'Mein Build', volk: 0, sub: 0, hg: 0, basis: [8, 8, 8, 8, 8, 8], plus2: 0, plus1: 1, stufen: ['kaempfer'], uk: {}, tal: {} }; }
    if (d.kopie !== undefined) {
      var r = rechne(), txt = S.name + '\n' + R.voelker[S.volk][1][S.sub] + ' · ' + R.hintergruende[S.hg][0] + '\n' + R.attribute.map(function (a, i) { return a + ' ' + r.att[i]; }).join(' · ') +
        '\nStufen: ' + S.stufen.map(function (id) { return kl(id)[1]; }).join(', ') + '\nTP ' + r.tp + ' · Übungsbonus +' + r.ueb;
      (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(function () { GC.toast && GC.toast('Build kopiert'); }, function () { prompt('Build:', txt); });
      return;
    }
    speichern(); render();
  });
  GC.api('/inhalt/baldurs_gate_3/regeln.json').then(function (r) { R = r; if (!kl(S.stufen[0])) S.stufen = ['kaempfer']; render(); })
    .catch(function (e) { root.innerHTML = '<div class="mx-panel">Fehler: ' + esc(e.message) + '</div>'; });
})();
