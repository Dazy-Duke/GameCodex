// Baldur's Gate – gemeinsame Helfer für Kodex und Atlas. Copyright (c) 2026 by: Sascha Pick
window.BG = (function () {
  'use strict';
  var esc = GC.esc, cache = {};
  var DB = { inventory: 'gegenstaende', spells: 'zauber', bestiary: 'bestiarium', characters: 'charaktere', quests: 'quests', stores: 'haendler', achievements: 'erfolge', treasure: 'schaetze' };
  function load(path) { return cache[path] || (cache[path] = GC.api('/inhalt/baldurs_gate/' + path)); }
  // Symbol aus dem Sprite; px = Zielgröße (Breite)
  function icon(i, px, cls) {
    if (!i || i[0] == null) return '<span class="bgi bgi-leer' + (cls ? ' ' + cls : '') + '" style="width:' + (px || 32) + 'px;height:' + (px || 32) + 'px"></span>';
    var z = px ? px / i[2] : 1;
    return '<span class="bgi' + (cls ? ' ' + cls : '') + '" style="width:' + i[2] + 'px;height:' + i[3] + 'px;background-position:-' + i[0] + 'px -' + i[1] + 'px;zoom:' + z.toFixed(3) + '"></span>';
  }
  // Text aus dem Datensatz: Zeilen, Aufzählungen und Verweise
  function md(text) {
    if (!text) return '';
    var out = [], liste = false;
    String(text).split('\n').forEach(function (z) {
      var h = esc(z).replace(/\[([^\]]+)\]\(\/db\/([a-z-]+)\/([A-Za-z0-9_\-.]+)\)/g, function (m, t, sek, id) {
        var ziel = DB[sek]; return ziel ? '<a href="kodex.html#' + ziel + '/' + id + '" data-kx="' + ziel + '/' + id + '">' + t + '</a>' : t;
      }).replace(/\[([^\]]+)\]\([^)]*\)/g, '$1').replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>');
      if (/^- /.test(z)) { if (!liste) { out.push('<ul>'); liste = true; } out.push('<li>' + h.slice(2) + '</li>'); return; }
      if (liste) { out.push('</ul>'); liste = false; }
      if (z.trim()) out.push('<p>' + h + '</p>');
    });
    if (liste) out.push('</ul>');
    return out.join('');
  }
  // Fundorte aller Gegenstände/Charaktere aus dem Atlas
  var fundIndex = null;
  function fundorte() {
    if (fundIndex) return Promise.resolve(fundIndex);
    return load('atlas.json').then(function (a) {
      var idx = {}, namen = {};
      a.gebiete.forEach(function (g) {
        g.m.forEach(function (m) {
          var re = /\/db\/inventory\/([A-Za-z0-9_\-.]+)/g, r, gesehen = {};
          while ((r = re.exec(m[2]))) { if (gesehen[r[1]]) continue; gesehen[r[1]] = 1; (idx[r[1]] = idx[r[1]] || []).push({ code: g.code, gebiet: g.name, typ: m[0], n: m[1] }); }
          if (m[0] === 'npc' || m[0] === 'companion' || m[0] === 'store' || m[0] === 'townsfolk') (namen[m[1]] = namen[m[1]] || []).push({ code: g.code, gebiet: g.name, typ: m[0], d: m[2] });
        });
      });
      fundIndex = { items: idx, namen: namen, typen: a.typen };
      return fundIndex;
    });
  }
  return { load: load, icon: icon, md: md, fundorte: fundorte, esc: esc, DB: DB };
})();
