// Baldur's Gate 3 – Interaktive Karte: 6 hochauflösende Karten mit allen Markern (deutsch), Kodex-Fundpunkten,
// Filtern, Suche und „erledigt“-Markierung; dazu eine Koordinatenansicht für Gebiete ohne Kartenbild.
// Kartenbilder/Marker: gamestegy.com, Fundpunkte: Kodex. Copyright (c) 2026 by: Sascha Pick
(function () {
  'use strict';
  var esc = GC.esc, SID = 'baldurs_gate_3', BASIS = '/inhalt/' + SID + '/';
  var side = document.getElementById('bkSide'), mapEl = document.getElementById('bkMap');
  var RFARBE = { common: '#b9b9b9', uncommon: '#3fbf5a', rare: '#3b8cf0', 'very rare': '#b05cf0', legendary: '#e8a43a', story: '#e26b3a' };
  var K = null, REG = [], ITEMS = {}, SPRITE = '', erl = GC.store(SID, 'karte_erledigt'), cfg = GC.store(SID, 'karte_filter');
  var karte = null, meta = null, map = null, schicht = null, lbl = null, mkIdx = {}, q = '', fokus = null, modus = 'bild', reg = null;
  var aus = {}, nurOffen = false, zeigeFund = true;

  // ---------- Hilfen
  function icon(e, px) {
    if (!e) return '';
    if (e.i) return '<span class="b3i" style="width:50px;height:50px;background:url(' + SPRITE + ') -' + e.i[0] + 'px -' + e.i[1] + 'px no-repeat;zoom:' + (px / 50).toFixed(3) + '"></span>';
    if (e.b) return '<img class="b3b" style="width:' + px + 'px;height:' + px + 'px" src="' + esc(e.b) + '" alt="" loading="lazy" onerror="this.style.visibility=\'hidden\'">';
    return '';
  }
  function speichereFilter() { cfg.set('aus', Object.keys(aus).filter(function (k) { return aus[k]; }).map(Number)); cfg.set('fund', zeigeFund ? 1 : 0); }
  function toLL(x, y) { return map.unproject([x * meta.breite, y * meta.hoehe], meta.maxzoom); }
  function abgedeckt(rid) { return K.karten.some(function (k) { return k.regionen.indexOf(rid) >= 0; }); }

  // ---------- Seitenleiste
  function seite() {
    var akte = {};
    K.karten.forEach(function (k) { (akte[k.akt] = akte[k.akt] || []).push(k); });
    var gruppen = {};
    K.kategorien.forEach(function (c) { (gruppen[c.gruppe] = gruppen[c.gruppe] || []).push(c); });
    var zahl = {};
    if (karte) karte.marker.forEach(function (m) { zahl[m[1]] = (zahl[m[1]] || 0) + 1; });
    var h = '<h2 class="mx-h" style="margin:0">Interaktive Karte</h2>' +
      Object.keys(akte).map(function (a) { return '<div class="b3akt"><small>' + esc(a) + '</small><div>' + akte[a].map(function (k) { return '<button class="chip" data-k="' + k.id + '" aria-pressed="' + (modus === 'bild' && karte === k) + '">' + esc(k.name) + '</button>'; }).join('') + '</div></div>'; }).join('') +
      '<details class="b3mehr"' + (modus === 'koord' ? ' open' : '') + '><summary>Weitere Gebiete (nur Koordinaten)</summary><div>' + REG.filter(function (r) { return !abgedeckt(r.id); }).map(function (r) { return '<button class="chip" data-reg="' + r.id + '" aria-pressed="' + (modus === 'koord' && reg === r) + '">' + esc(r.name) + '</button>'; }).join('') + '</div></details>' +
      '<input class="mx-input" id="b3q" placeholder="Marker oder Gegenstand suchen …" value="' + esc(q) + '">';
    if (modus === 'bild') {
      h += '<div class="b3opt"><label><input type="checkbox" id="b3f"' + (zeigeFund ? ' checked' : '') + '> Kodex-Fundorte (' + karte.fund.length + ')</label><label><input type="checkbox" id="b3o"' + (nurOffen ? ' checked' : '') + '> Erledigte ausblenden</label></div>' +
        '<div class="b3kats">' + Object.keys(gruppen).map(function (g) {
          var cs = gruppen[g].filter(function (c) { return zahl[c.id]; }); if (!cs.length) return '';
          return '<div class="b3kg"><b data-gr="' + esc(g) + '" title="Gruppe ein-/ausblenden">' + esc(g) + '</b>' + cs.map(function (c) {
            return '<label><input type="checkbox" data-kat="' + c.id + '"' + (aus[c.id] ? '' : ' checked') + '><i style="background:' + c.farbe + '"></i>' + esc(c.name) + ' <small>' + zahl[c.id] + '</small></label>'; }).join('') + '</div>';
        }).join('') + '</div><div class="b3st"><span id="b3n"></span><span id="b3xy"></span></div><div class="b3liste" id="b3l"></div>';
    } else {
      h += '<p class="mx-muted b3hint">Für dieses Gebiet gibt es kein Kartenbild – die Punkte liegen nach Spielkoordinaten (X/Y) auf einem Raster.</p><div class="b3st"><span id="b3n"></span><span id="b3xy"></span></div><div class="b3liste" id="b3l"></div>';
    }
    side.innerHTML = h;
  }

  // ---------- Bildkarte
  function ladeBild(k, danach) {
    modus = 'bild'; karte = k; reg = null; seite();
    GC.api('/api/bildkarte/' + SID + '/' + k.id).then(function (j) {
      if (karte !== k) return;
      if ((j.status && j.status.laeuft) || !j.meta) {
        leer('Karte „' + k.name + '“ wird beim ersten Öffnen vorbereitet … ' + ((j.status && j.status.prozent) || 0) + ' % (einmalig, dauert je nach Server ein paar Minuten)');
        setTimeout(function () { if (karte === k) ladeBild(k, danach); }, 1500); return;
      }
      meta = j.meta; baueKarte();
      var b = L.latLngBounds(map.unproject([0, meta.hoehe], meta.maxzoom), map.unproject([meta.breite, 0], meta.maxzoom));
      L.tileLayer('/karten/' + SID + '/' + k.id + '/kacheln/{z}/{x}/{y}.webp?v=' + meta.stand, { tileSize: 256, minZoom: -4, minNativeZoom: 0, maxZoom: meta.maxzoom + 2, maxNativeZoom: meta.maxzoom, noWrap: true, bounds: b, className: 'bk-tiles' }).addTo(map);
      map.setMaxBounds(b.pad(0.3)); map.fitBounds(b); map.setMinZoom(map.getZoom() - 0.5);
      map.on('zoomend', function () { mapEl.classList.toggle('b3-fern', map.getZoom() < meta.maxzoom - 3.5); });
      mapEl.classList.toggle('b3-fern', map.getZoom() < meta.maxzoom - 3.5);
      zeichne();
      if (danach) danach();
    });
  }
  function leer(msg) { if (map) { map.remove(); map = null; } mapEl.innerHTML = '<div class="bk-empty"><p>' + esc(msg) + '</p></div>'; }
  function baueKarte() {
    if (map) map.remove();
    mapEl.innerHTML = '';
    map = L.map(mapEl, { crs: L.CRS.Simple, minZoom: -4, maxZoom: 8, zoomSnap: 0, zoomDelta: 0.5, wheelPxPerZoomLevel: 90, attributionControl: false, preferCanvas: true });
    schicht = L.layerGroup().addTo(map); lbl = L.layerGroup().addTo(map); mkIdx = {};
  }
  function popupM(m) {
    var c = K.kategorien[m[1]], d = erl.get('m' + m[0]);
    return '<div class="b3pm"><small style="color:' + c.farbe + '">' + esc(c.name) + '</small><b>' + esc(m[4]) + '</b>' + (m[5] ? '<div class="b3pd">' + m[5] + '</div>' : '') +
      '<button class="btn b3erl" data-erl="m' + m[0] + '">' + (d ? '✓ Erledigt' : 'Als erledigt markieren') + '</button></div>';
  }
  function popupF(f) {
    var e = ITEMS[f[0]], p = e.p[f[1]], d = erl.get('f' + f[0]);
    return '<div class="b3pop">' + icon(e, 44) + '<div><small style="color:' + (RFARBE[e.s] || '#8a6a3a') + '">Kodex · ' + esc(e.k || '') + '</small><b><a href="kodex.html#gegenstaende/' + esc(e.id) + '">' + esc(e.name) + '</a></b>' +
      '<small>' + esc(p[3]) + ' · Spielkoordinaten X ' + p[1] + ' / Y ' + p[2] + '</small>' + (p[4] ? '<p>' + esc(p[4]) + '</p>' : '') +
      '<button class="btn b3erl" data-erl="f' + f[0] + '">' + (d ? '✓ Gefunden' : 'Als gefunden markieren') + '</button></div></div>';
  }
  function passt(text) { return !q || text.toLowerCase().indexOf(q.toLowerCase()) >= 0; }
  function zeichne() {
    if (!map || modus !== 'bild') return;
    schicht.clearLayers(); lbl.clearLayers(); mkIdx = {};
    var n = 0, liste = [];
    karte.marker.forEach(function (m) {
      var c = K.kategorien[m[1]];
      if (aus[c.id]) return;
      var d = !!erl.get('m' + m[0]);
      if (nurOffen && d) return;
      if (!passt(m[4] + ' ' + c.name + ' ' + (m[5] || '').replace(/<[^>]+>/g, ''))) return;
      if (c.label) { lbl.addLayer(L.marker(toLL(m[2], m[3]), { interactive: false, icon: L.divIcon({ className: 'b3zone', html: '<span>' + esc(m[4]) + '</span>', iconSize: [220, 20], iconAnchor: [110, 10] }) })); return; }
      var mk = L.circleMarker(toLL(m[2], m[3]), { radius: 6, color: '#0b0806', weight: 1.5, fillColor: d ? '#555' : c.farbe, fillOpacity: d ? 0.55 : 0.95 })
        .bindPopup(function () { return popupM(m); }, { maxWidth: 360 }).bindTooltip(esc(m[4]), { direction: 'top', offset: [0, -6] });
      schicht.addLayer(mk); mkIdx['m' + m[0]] = mk; n++;
      if (q) liste.push({ t: m[4], s: c.name, f: c.farbe, id: 'm' + m[0] });
    });
    if (zeigeFund) karte.fund.forEach(function (f) {
      var e = ITEMS[f[0]]; if (!e) return;
      var d = !!erl.get('f' + f[0]);
      if (nurOffen && d) return;
      var fo = fokus && fokus.id === f[0];
      if (!fo && !passt(e.name + ' ' + (e.k || ''))) return;
      var mk = L.circleMarker(toLL(f[2], f[3]), { radius: fo ? 11 : 7, color: fo ? '#ffffff' : '#f3dc9c', weight: fo ? 3 : 2, fillColor: d ? '#555' : (RFARBE[e.s] || '#ccc'), fillOpacity: 0.95 })
        .bindPopup(function () { return popupF(f); }, { maxWidth: 360 }).bindTooltip(esc(e.name), { direction: 'top', offset: [0, -6] });
      schicht.addLayer(mk); mkIdx['f' + f[0] + '/' + f[1]] = mk; n++;
      if (q || fo) liste.push({ t: e.name, s: 'Kodex · ' + (e.k || ''), f: RFARBE[e.s], id: 'f' + f[0] + '/' + f[1], e: e });
    });
    var nn = document.getElementById('b3n'); if (nn) nn.textContent = n + ' Marker sichtbar';
    var el = document.getElementById('b3l');
    if (el) el.innerHTML = q || fokus ? liste.slice(0, 300).map(function (o) {
      return '<button class="b3li" data-mk="' + esc(o.id) + '">' + (o.e ? icon(o.e, 28) : '<i class="b3dot" style="background:' + o.f + '"></i>') + '<span><b>' + esc(o.t) + '</b><small>' + esc(o.s) + '</small></span></button>';
    }).join('') + (liste.length > 300 ? '<p class="mx-muted">… weitere – Suche verfeinern.</p>' : '') : '<p class="mx-muted b3hint">Tipp: Suche nach Namen (z. B. „Seelenmünze“, „Wegpunkt“, „Gale“) oder klicke Marker an. Mit „Als erledigt markieren“ behältst du den Überblick. Gold umrandete Punkte sind Fundorte aus dem Kodex.</p>';
  }
  function zeigeMarker(id) {
    var m = mkIdx[id]; if (!m || !map) return;
    map.setView(m.getLatLng(), Math.max(map.getZoom(), meta ? meta.maxzoom - 1.5 : 1)); setTimeout(function () { m.openPopup(); }, 250);
  }

  // ---------- Koordinatenansicht (Gebiete ohne Kartenbild)
  function ladeKoord(r) {
    modus = 'koord'; reg = r; karte = null; meta = null; seite(); baueKarte();
    var g = r.grenzen, pad = 60, x0 = Math.floor((g[0] - pad) / 50) * 50, x1 = Math.ceil((g[2] + pad) / 50) * 50, y0 = Math.floor((g[1] - pad) / 50) * 50, y1 = Math.ceil((g[3] + pad) / 50) * 50;
    var st = function (v) { return { color: v % 250 === 0 ? '#8a6a2f' : '#3a2c1c', weight: v % 250 === 0 ? 1.2 : 0.6, interactive: false }; };
    for (var x = x0; x <= x1; x += 50) lbl.addLayer(L.polyline([[y0, x], [y1, x]], st(x)));
    for (var y = y0; y <= y1; y += 50) lbl.addLayer(L.polyline([[y, x0], [y, x1]], st(y)));
    r.zonen.forEach(function (z) { lbl.addLayer(L.marker([z[2], z[1]], { interactive: false, icon: L.divIcon({ className: 'b3zone', html: '<span>' + esc(z[0]) + '</span>', iconSize: [200, 20], iconAnchor: [100, 10] }) })); });
    map.on('mousemove', function (ev) { var c = document.getElementById('b3xy'); if (c) c.textContent = 'X ' + Math.round(ev.latlng.lng) + ' · Y ' + Math.round(ev.latlng.lat); });
    var n = 0, liste = [];
    Object.keys(ITEMS).forEach(function (id) {
      var e = ITEMS[id];
      e.p.forEach(function (p, i) {
        if (p[0] !== r.id || !passt(e.name)) return;
        var fo = fokus && fokus.id === id;
        var mk = L.circleMarker([p[2], p[1]], { radius: fo ? 10 : 6, color: fo ? '#fff' : '#120d09', weight: fo ? 3 : 1.5, fillColor: RFARBE[e.s] || '#ccc', fillOpacity: 0.95 })
          .bindPopup(function () { return popupF([id, i]); }, { maxWidth: 340 }).bindTooltip(esc(e.name));
        schicht.addLayer(mk); mkIdx['f' + id + '/' + i] = mk; n++; liste.push({ e: e, id: 'f' + id + '/' + i, z: p[3] });
      });
    });
    map.fitBounds([[g[1] - 40, g[0] - 40], [g[3] + 40, g[2] + 40]]);
    document.getElementById('b3n').textContent = n + ' Fundpunkte';
    document.getElementById('b3l').innerHTML = liste.map(function (o) { return '<button class="b3li" data-mk="' + esc(o.id) + '">' + icon(o.e, 28) + '<span><b style="color:' + (RFARBE[o.e.s] || '#ccc') + '">' + esc(o.e.name) + '</b><small>' + esc(o.z) + '</small></span></button>'; }).join('');
  }

  // ---------- Ereignisse
  side.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-k]'); if (b) { fokus = null; history.replaceState(null, '', '#' + b.dataset.k); ladeBild(K.karten.filter(function (k) { return k.id === b.dataset.k; })[0]); return; }
    b = ev.target.closest('[data-reg]'); if (b) { fokus = null; history.replaceState(null, '', '#' + b.dataset.reg); ladeKoord(REG.filter(function (r) { return r.id === b.dataset.reg; })[0]); return; }
    b = ev.target.closest('[data-gr]'); if (b) {
      ev.preventDefault();
      var g = b.dataset.gr, cs = K.kategorien.filter(function (c) { return c.gruppe === g; }), alleAn = cs.every(function (c) { return !aus[c.id]; });
      cs.forEach(function (c) { aus[c.id] = alleAn; }); speichereFilter(); seite(); zeichne(); return;
    }
    b = ev.target.closest('[data-mk]'); if (b) zeigeMarker(b.dataset.mk);
  });
  side.addEventListener('change', function (ev) {
    var t = ev.target;
    if (t.dataset.kat) { aus[t.dataset.kat] = !t.checked; speichereFilter(); zeichne(); }
    if (t.id === 'b3f') { zeigeFund = t.checked; speichereFilter(); zeichne(); }
    if (t.id === 'b3o') { nurOffen = t.checked; zeichne(); }
  });
  var tq = null;
  side.addEventListener('input', function (ev) {
    if (ev.target.id !== 'b3q') return;
    q = ev.target.value; clearTimeout(tq);
    tq = setTimeout(function () { if (modus === 'bild') zeichne(); else { var pos = ev.target.selectionStart; ladeKoord(reg); var i = document.getElementById('b3q'); i.focus(); i.setSelectionRange(pos, pos); } }, 200);
  });
  mapEl.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-erl]');
    if (b) { var k = b.dataset.erl, neu = !erl.get(k); erl.set(k, neu ? Date.now() : null); b.textContent = neu ? (k[0] === 'f' ? '✓ Gefunden' : '✓ Erledigt') : (k[0] === 'f' ? 'Als gefunden markieren' : 'Als erledigt markieren'); setTimeout(zeichne, 400); return; }
    var a = ev.target.closest('a[data-m]');
    if (a) { ev.preventDefault(); map.closePopup(); zeigeMarker('m' + a.dataset.m); }
  });

  function route() {
    var h = decodeURIComponent(location.hash.slice(1)).split('/');
    var k = K.karten.filter(function (x) { return x.id === h[0]; })[0];
    if (k) { fokus = null; return ladeBild(k); }
    var r = REG.filter(function (x) { return x.id === h[0]; })[0];
    if (r) { fokus = null; return ladeKoord(r); }
    var e = ITEMS[h[0]];
    if (e) {
      var n = +h[1] || 0, treffer = null; fokus = { id: e.id, n: n }; q = '';
      K.karten.forEach(function (kk) { kk.fund.forEach(function (f) { if (f[0] === e.id && (!treffer || f[1] === n)) treffer = { k: kk, f: f }; }); });
      if (treffer) { zeigeFund = true; return ladeBild(treffer.k, function () { zeigeMarker('f' + treffer.f[0] + '/' + treffer.f[1]); }); }
      var i = e.p[n] ? n : 0, rr = REG.filter(function (x) { return x.id === e.p[i][0]; })[0];
      if (rr) { ladeKoord(rr); return setTimeout(function () { zeigeMarker('f' + e.id + '/' + i); }, 300); }
    }
    var mm = /^m(\d+)$/.exec(h[0]);
    if (mm) { var k2 = K.karten.filter(function (x) { return x.marker.some(function (m) { return m[0] === +mm[1]; }); })[0]; if (k2) return ladeBild(k2, function () { zeigeMarker(h[0]); }); }
    ladeBild(K.karten[1]);
  }
  Promise.all([GC.api(BASIS + 'karte.json'), GC.api(BASIS + 'regionen.json'), GC.api(BASIS + 'kodex/gegenstaende.json'), erl.load(), cfg.load()]).then(function (r) {
    K = r[0]; REG = r[1].regionen; SPRITE = r[2].sprite;
    r[2].eintraege.forEach(function (e) { if (e.p && e.p.length) ITEMS[e.id] = e; });
    var a = cfg.get('aus');
    (a || K.kategorien.filter(function (c) { return /Zutat|Behälter|Leiter/.test(c.name); }).map(function (c) { return c.id; })).forEach(function (id) { aus[id] = true; });
    zeigeFund = cfg.get('fund') !== 0;
    route();
    window.addEventListener('hashchange', route);
  }).catch(function (e) { side.innerHTML = '<div class="mx-panel">Karte konnte nicht geladen werden: ' + esc(e.message) + '</div>'; });
})();
