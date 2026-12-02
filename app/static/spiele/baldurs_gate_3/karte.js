// Baldur's Gate 3 – Fundortkarte nach Spielkoordinaten (X/Y), ohne Kartenbild. Copyright (c) 2026 by: Sascha Pick
(function () {
  'use strict';
  var esc = GC.esc, BASIS = '/inhalt/baldurs_gate_3/';
  var side = document.getElementById('bkSide'), mapEl = document.getElementById('bkMap');
  var FARBE = { common: '#b9b9b9', uncommon: '#3fbf5a', rare: '#3b8cf0', 'very rare': '#b05cf0', legendary: '#e8a43a', story: '#e26b3a' };
  var RAR = { common: 'Gewöhnlich', uncommon: 'Ungewöhnlich', rare: 'Selten', 'very rare': 'Sehr selten', legendary: 'Legendär', story: 'Story' };
  var REG = [], ITEMS = [], SPRITE = '', reg = null, aus = {}, q = '', fokus = null, map, schicht, raster, labels;

  map = L.map(mapEl, { crs: L.CRS.Simple, minZoom: -3, maxZoom: 4, zoomSnap: 0.25, attributionControl: false, zoomControl: true });
  schicht = L.layerGroup().addTo(map); raster = L.layerGroup().addTo(map); labels = L.layerGroup().addTo(map);
  map.on('mousemove', function (ev) { var c = document.getElementById('b3xy'); if (c) c.textContent = 'X ' + Math.round(ev.latlng.lng) + ' · Y ' + Math.round(ev.latlng.lat); });
  map.on('zoomend', function () { mapEl.classList.toggle('b3-fern', map.getZoom() < -1); });

  function icon(e, px) {
    if (e.i) return '<span class="b3i" style="width:50px;height:50px;background:url(' + SPRITE + ') -' + e.i[0] + 'px -' + e.i[1] + 'px no-repeat;zoom:' + (px / 50).toFixed(3) + '"></span>';
    if (e.b) return '<img class="b3b" style="width:' + px + 'px;height:' + px + 'px" src="' + esc(e.b) + '" alt="" loading="lazy" onerror="this.style.visibility=\'hidden\'">';
    return '<span class="b3l" style="width:' + px + 'px;height:' + px + 'px">' + esc(e.name.charAt(0)) + '</span>';
  }
  function punkte() {
    var out = [], s = q.toLowerCase();
    ITEMS.forEach(function (e) {
      if (aus[e.s]) return;
      if (s && (e.name + ' ' + (e.k || '')).toLowerCase().indexOf(s) < 0) return;
      e.p.forEach(function (p, n) { if (p[0] === reg.id) out.push({ e: e, p: p, n: n }); });
    });
    return out;
  }
  function gitter() {
    raster.clearLayers();
    var g = reg.grenzen, pad = 60, x0 = Math.floor((g[0] - pad) / 50) * 50, x1 = Math.ceil((g[2] + pad) / 50) * 50, y0 = Math.floor((g[1] - pad) / 50) * 50, y1 = Math.ceil((g[3] + pad) / 50) * 50;
    var st = function (v) { return { color: v % 250 === 0 ? '#8a6a2f' : '#3a2c1c', weight: v % 250 === 0 ? 1.2 : 0.6, opacity: 0.8, interactive: false }; };
    for (var x = x0; x <= x1; x += 50) raster.addLayer(L.polyline([[y0, x], [y1, x]], st(x)));
    for (var y = y0; y <= y1; y += 50) raster.addLayer(L.polyline([[y, x0], [y, x1]], st(y)));
    for (x = Math.ceil(x0 / 250) * 250; x <= x1; x += 250) raster.addLayer(L.marker([y0, x], { interactive: false, icon: L.divIcon({ className: 'b3ax', html: 'X ' + x, iconSize: [60, 16], iconAnchor: [30, -4] }) }));
    for (y = Math.ceil(y0 / 250) * 250; y <= y1; y += 250) raster.addLayer(L.marker([y, x0], { interactive: false, icon: L.divIcon({ className: 'b3ax', html: 'Y ' + y, iconSize: [60, 16], iconAnchor: [64, 8] }) }));
    labels.clearLayers();
    reg.zonen.forEach(function (z) { labels.addLayer(L.marker([z[2], z[1]], { interactive: false, icon: L.divIcon({ className: 'b3zone', html: '<span>' + esc(z[0]) + '</span>', iconSize: [200, 20], iconAnchor: [100, 10] }) })); });
  }
  function popup(e, p) {
    return '<div class="b3pop">' + icon(e, 44) + '<div><b><a href="kodex.html#' + (e.g === 'tr' ? 'verbrauch' : 'gegenstaende') + '/' + esc(e.id) + '">' + esc(e.name) + '</a></b><small>' + esc(e.k || '') + '</small>' +
      '<small>' + esc(p[3]) + ' · X ' + p[1] + ' / Y ' + p[2] + '</small>' + (p[4] ? '<p>' + esc(p[4]) + '</p>' : '') + '</div></div>';
  }
  function zeichne(passen) {
    schicht.clearLayers();
    var pts = punkte(), mk = {};
    pts.forEach(function (o) {
      var f = fokus && fokus.e === o.e;
      var m = L.circleMarker([o.p[2], o.p[1]], { radius: f ? 10 : 6, color: f ? '#fff' : '#120d09', weight: f ? 3 : 1.5, fillColor: FARBE[o.e.s] || '#ccc', fillOpacity: 0.95 })
        .bindPopup(popup(o.e, o.p), { maxWidth: 340 }).bindTooltip(esc(o.e.name), { direction: 'top', offset: [0, -6] });
      schicht.addLayer(m);
      if (f) { mk[o.n] = m; m.bringToFront(); }
    });
    document.getElementById('b3n').textContent = pts.length + ' Fundpunkte';
    liste(pts);
    if (passen) {
      if (fokus) {
        var fp = fokus.e.p.filter(function (p) { return p[0] === reg.id; }).map(function (p) { return [p[2], p[1]]; });
        if (fp.length === 1) map.setView(fp[0], 1.5); else map.fitBounds(L.latLngBounds(fp).pad(0.6));
        var m = mk[fokus.n] || mk[Object.keys(mk)[0]]; if (m) setTimeout(function () { m.openPopup(); }, 250);
      } else { var g = reg.grenzen; map.fitBounds([[g[1] - 40, g[0] - 40], [g[3] + 40, g[2] + 40]]); }
    }
  }
  function liste(pts) {
    var el = document.getElementById('b3l'), gesehen = {}, html = [];
    pts.forEach(function (o) {
      if (gesehen[o.e.id]) return; gesehen[o.e.id] = 1;
      html.push('<button class="b3li' + (fokus && fokus.e === o.e ? ' on' : '') + '" data-id="' + esc(o.e.id) + '">' + icon(o.e, 32) + '<span><b style="color:' + (FARBE[o.e.s] || '#ccc') + '">' + esc(o.e.name) + '</b><small>' + esc(o.p[3]) + '</small></span></button>');
    });
    el.innerHTML = html.slice(0, 400).join('') + (html.length > 400 ? '<p class="mx-muted">… ' + (html.length - 400) + ' weitere – Suche verfeinern.</p>' : '') || '<p class="mx-muted">Keine Treffer.</p>';
  }
  function seite() {
    var akte = {};
    REG.forEach(function (r) { (akte[r.akt] = akte[r.akt] || []).push(r); });
    side.innerHTML = '<h2 class="mx-h" style="margin:0">Fundortkarte</h2><p class="mx-muted b3hint">Ohne Kartenbild: Punkte nach Spielkoordinaten (X/Y wie unten rechts auf der Minikarte). Zonen-Namen markieren die Mitte eines Gebiets.</p>' +
      Object.keys(akte).map(function (a) { return '<div class="b3akt"><small>' + esc(a) + '</small><div>' + akte[a].map(function (r) { return '<button class="chip" data-reg="' + r.id + '" aria-pressed="' + (reg === r) + '">' + esc(r.name) + '</button>'; }).join('') + '</div></div>'; }).join('') +
      '<input class="mx-input" id="b3q" placeholder="Gegenstand suchen …" value="' + esc(q) + '">' +
      '<div class="b3rar">' + Object.keys(RAR).map(function (r) { return '<label><input type="checkbox" data-rar="' + r + '"' + (aus[r] ? '' : ' checked') + '><i style="background:' + FARBE[r] + '"></i>' + RAR[r] + '</label>'; }).join('') + '</div>' +
      '<div class="b3st"><span id="b3n"></span><span id="b3xy"></span></div><div class="b3liste" id="b3l"></div>';
  }
  function waehle(r, passen) { reg = r; fokus = fokus && fokus.e.p.some(function (p) { return p[0] === r.id; }) ? fokus : null; seite(); gitter(); zeichne(passen !== false); }
  side.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-reg]'); if (b) { fokus = null; history.replaceState(null, '', '#' + b.dataset.reg); waehle(REG.filter(function (r) { return r.id === b.dataset.reg; })[0]); return; }
    var li = ev.target.closest('.b3li'); if (li) {
      var e = ITEMS.filter(function (x) { return x.id === li.dataset.id; })[0]; fokus = { e: e, n: 0 };
      history.replaceState(null, '', '#' + e.id); zeichne(true);
    }
  });
  side.addEventListener('change', function (ev) { var r = ev.target.dataset.rar; if (r) { aus[r] = !ev.target.checked; zeichne(false); } });
  side.addEventListener('input', function (ev) { if (ev.target.id === 'b3q') { q = ev.target.value; zeichne(false); } });

  function route() {
    var h = decodeURIComponent(location.hash.slice(1)).split('/'), r = REG.filter(function (x) { return x.id === h[0]; })[0];
    if (r) { fokus = null; return waehle(r); }
    var e = ITEMS.filter(function (x) { return x.id === h[0]; })[0];
    if (e) { var n = +h[1] || 0, p = e.p[n] || e.p[0]; fokus = { e: e, n: n }; q = ''; aus = {}; return waehle(REG.filter(function (x) { return x.id === p[0]; })[0] || REG[0]); }
    waehle(REG[0]);
  }
  Promise.all([GC.api(BASIS + 'regionen.json'), GC.api(BASIS + 'kodex/gegenstaende.json')]).then(function (r) {
    REG = r[0].regionen; SPRITE = r[1].sprite;
    ITEMS = r[1].eintraege.filter(function (e) { return e.p && e.p.length; });
    route();
    window.addEventListener('hashchange', route);
  }).catch(function (e) { side.innerHTML = '<div class="mx-panel">Karte konnte nicht geladen werden: ' + esc(e.message) + '</div>'; });
})();
