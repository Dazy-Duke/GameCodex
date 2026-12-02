// GTA IV – Cheats (Handy-Nummern). Copyright (c) 2026 by: Sascha Pick
(function () {
  'use strict';
  var root = document.getElementById('ch'), esc = GC.esc;
  GC.api('/inhalt/gta4/cheats.json').then(function (d) {
    root.innerHTML = '<div class="mx-panel"><h2 class="mx-h" style="margin:0 0 8px">Cheats</h2><p style="margin:0;line-height:1.6">' + esc(d.hinweis) + '</p></div>' +
      d.gruppen.map(function (g) {
        return '<section class="mx-panel"><h2 class="mx-h" style="font-size:22px;margin:0 0 10px">' + esc(g.name) + '</h2><table class="ch-t"><tr><th>Nummer</th><th>Wirkung</th><th>Sperrt Trophäen</th></tr>' +
          g.cheats.map(function (c) { return '<tr><td class="ch-n">' + esc(c[0]) + '</td><td>' + esc(c[1]) + '</td><td class="ch-b">' + esc(c[2] || '–') + '</td></tr>'; }).join('') + '</table></section>';
      }).join('') + '<p class="mx-muted" style="font-size:13px">Quellen: ' + esc(d.quelle) + '</p>';
  }).catch(function (e) { root.innerHTML = '<div class="mx-panel">Fehler: ' + esc(e.message) + '</div>'; });
})();
