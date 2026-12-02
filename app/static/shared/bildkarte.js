// GameCodex – interaktive Karte auf Basis eines eigenen Kartenbilds (Copyright (c) 2026 by: Sascha Pick)
(function () {
  'use strict';
  var SID = document.body.getAttribute('data-spiel');
  var esc = GC.esc;
  var have = GC.store(SID, 'sammeln'), vis = GC.store(SID, 'karte'), pos = GC.store(SID, 'karte_pos'), own = GC.store(SID, 'karte_eigene');
  var S, stdDa = false, items = [], groups = [], kid, meta = null, map = null, layer = null, markers = {}, sel = null, place = null, hidden = {}, q = '', nurOffen = false;
  var side = document.getElementById('bkSide'), mapEl = document.getElementById('bkMap');

  function isDone(it) { return it.src === 'sammeln' ? !!have.get(it.id) : !!vis.get(it.id); }
  function toggleDone(it) { var st = it.src === 'sammeln' ? have : vis; st.set(it.id, isDone(it) ? null : Date.now()); refresh(); }
  function grpColor(g) { var x = groups.filter(function (y) { return y.id === g; })[0]; return x ? x.farbe : '#d4af5a'; }

  function buildItems(sam, orte) {
    items = []; groups = [];
    (orte.kategorien || []).forEach(function (k) {
      groups.push({ id: 'o_' + k.id, name: k.name, farbe: k.farbe || '#c9a86a', kurz: k.kurz || k.name[0] });
      k.orte.forEach(function (o) { items.push({ id: o.id, name: o.name, text: o.text || '', meta: o.region || '', grp: 'o_' + k.id, src: 'karte', karte: o.karte || null, pos0: o.pos || null }); });
    });
    (sam.kategorien || []).forEach(function (k) {
      var es = k.eintraege.filter(function (e) { return e.marker; }); if (!es.length) return;
      groups.push({ id: 's_' + k.id, name: k.name, farbe: k.farbe || '#d4af5a', kurz: k.kurz || k.name[0] });
      es.forEach(function (e) { items.push({ id: e.id, name: e.name, text: [e.ort, e.hinweis].filter(Boolean).join('\n'), meta: [e.kapitel ? 'Kapitel ' + e.kapitel : '', e.region || ''].filter(Boolean).join(' · '), grp: 's_' + k.id, src: 'sammeln', karte: e.karte || null, pos0: e.pos || null, link: e.link || null }); });
    });
    groups.push({ id: 'eigene', name: 'Eigene Marker', farbe: '#7cc4ff', kurz: '★' });
    var o = own.all(); Object.keys(o).forEach(function (id) { items.push({ id: id, name: o[id].name, text: o[id].text || '', meta: '', grp: 'eigene', src: 'karte', eigen: true }); });
  }
  function getPos(it) { return pos.get(it.id) || it.pos0; }
  function onThisMap(it) { var p = getPos(it); return !!(p && p.k === kid); }

  // ---------- Seitenleiste ----------
  function renderSide() {
    var karten = S.bildkarten || [];
    var h = '<div class="hd"><div class="mx-row">' + karten.map(function (k) { return '<button class="chip" data-k="' + k.id + '" aria-pressed="' + (k.id === kid) + '">' + esc(k.name) + '</button>'; }).join('') + '</div>' +
      '<input class="mx-input" id="bkQ" type="search" placeholder="Ort oder Gegenstand suchen …" value="' + esc(q) + '" aria-label="Suchen">' +
      '<div class="mx-row"><button class="chip" id="bkO" aria-pressed="' + nurOffen + '">Nur offene</button><button class="btn" id="bkNew">+ Eigener Marker</button>' + (meta ? '<button class="btn" id="bkImg">Bild ersetzen</button>' : '') + (meta && meta.quelle === 'eigenes' && stdDa ? '<button class="btn" id="bkStd">Mitgeliefertes Bild</button>' : '') + '</div>' +
      '<small class="mx-muted">Eintrag ohne Position anklicken → dann auf die Karte klicken, um ihn zu platzieren. Positionen werden gespeichert.</small></div><div class="bk-list" id="bkL"></div><div class="mx-muted" style="font-size:12px;padding:10px 14px;border-top:1px solid var(--line)">Copyright (c) 2026 by: Sascha Pick</div>';
    side.innerHTML = h;
    side.querySelectorAll('.hd .chip[data-k]').forEach(function (b) { b.onclick = function () { kid = b.getAttribute('data-k'); history.replaceState(null, '', '#'); loadMap(); }; });
    var qi = document.getElementById('bkQ'); qi.oninput = function () { q = qi.value; renderList(); };
    document.getElementById('bkO').onclick = function () { nurOffen = !nurOffen; renderSide(); };
    document.getElementById('bkNew').onclick = function () { if (!meta) return GC.toast('Zuerst ein Kartenbild hochladen', true); startPlace({ neu: true }); };
    var bi = document.getElementById('bkImg'); if (bi) bi.onclick = function () { pickImage(); };
    var bs = document.getElementById('bkStd'); if (bs) bs.onclick = function () { GC.api('/api/bildkarte/' + SID + '/' + kid, { method: 'DELETE' }).then(loadMap); };
    renderList();
  }
  function renderList() {
    var el = document.getElementById('bkL'); if (!el) return;
    var Q = q.toLowerCase(), h = '';
    groups.forEach(function (g) {
      var its = items.filter(function (it) {
        if (it.grp !== g.id) return false;
        var p = getPos(it); if (p && p.k !== kid && p.k !== '_aus') return false;
        if (!p && it.karte && it.karte !== kid) return false;
        if (nurOffen && isDone(it)) return false;
        return !Q || (it.name + ' ' + it.text + ' ' + it.meta).toLowerCase().indexOf(Q) >= 0;
      });
      if (!its.length) return;
      var placed = its.filter(onThisMap).length;
      h += '<div class="grp" style="display:flex;justify-content:space-between;align-items:center"><span><span class="dot" style="display:inline-block;vertical-align:-2px;margin-right:6px;background:' + g.farbe + '"></span>' + esc(g.name) + '</span><button class="lk" data-hide="' + g.id + '" style="font-size:12px">' + (hidden[g.id] ? 'einblenden' : 'ausblenden') + ' · ' + placed + '/' + its.length + '</button></div>';
      its.forEach(function (it) {
        var p = onThisMap(it), d = isDone(it);
        h += '<div class="bk-item' + (d ? ' done' : '') + (sel === it.id ? ' sel' : '') + '" data-id="' + esc(it.id) + '"><span class="dot" style="background:' + (p ? g.farbe : 'transparent') + ';border-color:' + g.farbe + '"></span><span class="n">' + esc(it.name) + (it.meta ? '<br><small>' + esc(it.meta) + '</small>' : '') + '</span><small>' + (p ? (d ? '✓' : '') : 'platzieren') + '</small></div>';
      });
    });
    el.innerHTML = h || '<p class="mx-muted" style="padding:10px">Keine Einträge.</p>';
    el.querySelectorAll('[data-hide]').forEach(function (b) { b.onclick = function (e) { e.stopPropagation(); var g = b.getAttribute('data-hide'); hidden[g] = !hidden[g]; refresh(); }; });
    el.querySelectorAll('.bk-item').forEach(function (r) {
      r.onclick = function () {
        var it = items.filter(function (x) { return x.id === r.getAttribute('data-id'); })[0];
        if (!meta) return GC.toast('Zuerst ein Kartenbild hochladen', true);
        if (onThisMap(it)) focus(it.id, true); else startPlace(it);
      };
    });
  }

  // ---------- Karte ----------
  function toLL(p) { return map.unproject([p.x * meta.breite, p.y * meta.hoehe], meta.maxzoom); }
  function fromLL(ll) { var pt = map.project(ll, meta.maxzoom); return { x: Math.min(1, Math.max(0, pt.x / meta.breite)), y: Math.min(1, Math.max(0, pt.y / meta.hoehe)) }; }
  function icon(it) {
    var g = groups.filter(function (x) { return x.id === it.grp; })[0] || {};
    return L.divIcon({ className: '', iconSize: [26, 26], iconAnchor: [13, 26], popupAnchor: [0, -24],
      html: '<div class="bk-pin' + (isDone(it) ? ' done' : '') + (sel === it.id ? ' sel' : '') + '" style="background:' + (g.farbe || '#d4af5a') + '"><span>' + esc(g.kurz || '') + '</span></div>' });
  }
  function popup(it) {
    var d = isDone(it);
    var div = document.createElement('div');
    div.innerHTML = '<h3>' + esc(it.name) + '</h3>' + (it.meta ? '<div class="mx-muted" style="font-size:13px">' + esc(it.meta) + '</div>' : '') +
      (it.text ? '<p style="margin:8px 0;white-space:pre-line">' + esc(it.text) + '</p>' : '') +
      ((it.link || []).map(function (l) { return /^Foto/.test(l[0]) ? '<a href="' + esc(l[1]) + '" target="_blank" rel="noopener"><img src="' + esc(l[1]) + '" alt="" loading="lazy" style="width:100%;max-width:320px;border-radius:6px;margin:4px 0;display:block" onerror="this.remove()"></a>' : '<p style="margin:4px 0"><a href="' + esc(l[1]) + '" target="_blank" rel="noopener">' + esc(l[0]) + ' ↗</a></p>'; }).join('')) +
      (!pos.get(it.id) && it.pos0 && !it.pos0.genau ? '<p class="mx-muted" style="font-size:12px;margin:4px 0">Ungefähre Position aus Leitfaden-Karten – bei Bedarf verschieben.</p>' : '') +
      '<div class="mx-row" style="margin-top:8px"><button class="btn gold" data-a="d">' + (d ? 'Als offen markieren' : (it.src === 'sammeln' ? 'Gefunden' : 'Besucht')) + '</button><button class="btn" data-a="m">Verschieben</button><button class="btn" data-a="x">' + (it.eigen ? 'Löschen' : 'Position entfernen') + '</button></div>';
    div.querySelector('[data-a=d]').onclick = function () { toggleDone(it); map.closePopup(); };
    div.querySelector('[data-a=m]').onclick = function () { map.closePopup(); startPlace(it); };
    div.querySelector('[data-a=x]').onclick = function () {
      map.closePopup(); pos.set(it.id, it.pos0 ? { k: '_aus' } : null);
      if (it.eigen) { own.set(it.id, null); items = items.filter(function (x) { return x !== it; }); }
      refresh();
    };
    return div;
  }
  function drawMarkers() {
    if (!layer) return; layer.clearLayers(); markers = {};
    items.forEach(function (it) {
      if (!onThisMap(it) || hidden[it.grp]) return;
      var m = L.marker(toLL(getPos(it)), { icon: icon(it), title: it.name, keyboard: true });
      m.bindPopup(function () { return popup(it); });
      m.on('click', function () { sel = it.id; renderList(); });
      m.addTo(layer); markers[it.id] = m;
    });
  }
  function refresh() { drawMarkers(); renderList(); }
  function focus(id, open) { var m = markers[id]; sel = id; if (!m) { refresh(); return; } map.setView(m.getLatLng(), Math.max(map.getZoom(), meta.maxzoom - 1)); refresh(); if (open) setTimeout(function () { markers[id] && markers[id].openPopup(); }, 250); }

  var banner = null;
  function startPlace(it) {
    place = it; mapEl.style.cursor = 'crosshair';
    if (banner) banner.remove();
    banner = document.createElement('div'); banner.className = 'bk-mode';
    banner.innerHTML = '<span>' + (it.neu ? 'Klicke auf die Karte, um einen eigenen Marker zu setzen' : 'Klicke auf die Karte: „' + esc(it.name) + '“') + '</span><button>Abbrechen</button>';
    banner.querySelector('button').onclick = endPlace; mapEl.appendChild(banner);
  }
  function endPlace() { place = null; mapEl.style.cursor = ''; if (banner) { banner.remove(); banner = null; } }
  function onMapClick(e) {
    if (!place) return;
    var p = fromLL(e.latlng); p.k = kid;
    if (place.neu) {
      var name = window.prompt('Name des Markers:', 'Eigener Marker'); if (!name) { endPlace(); return; }
      var text = window.prompt('Notiz (optional):', '') || '';
      var id = 'eigen_' + Date.now().toString(36);
      own.set(id, { name: name.slice(0, 80), text: text.slice(0, 500) });
      items.push({ id: id, name: name.slice(0, 80), text: text.slice(0, 500), meta: '', grp: 'eigene', src: 'karte', eigen: true });
      pos.set(id, p); endPlace(); sel = id; refresh(); return;
    }
    pos.set(place.id, p); var id2 = place.id; endPlace(); sel = id2; refresh(); GC.toast('Position gespeichert');
  }

  // ---------- Kartenbild ----------
  var fileIn = document.createElement('input'); fileIn.type = 'file'; fileIn.accept = 'image/jpeg,image/png,image/webp'; fileIn.hidden = true; document.body.appendChild(fileIn);
  function pickImage() { fileIn.click(); }
  fileIn.onchange = function () {
    var f = fileIn.files[0]; if (!f) return; fileIn.value = '';
    var fd = new FormData(); fd.append('datei', f);
    showEmpty('Bild wird hochgeladen …');
    GC.api('/api/bildkarte/' + SID + '/' + kid, { method: 'POST', form: fd }).then(poll).catch(function (e) { GC.toast(e.message, true); loadMap(); });
  };
  function poll() {
    GC.api('/api/bildkarte/' + SID + '/' + kid).then(function (j) {
      if (j.status && j.status.laeuft) { showEmpty('Karte wird vorbereitet … ' + (j.status.prozent || 0) + ' %'); setTimeout(poll, 800); return; }
      if (j.status && j.status.fehler) GC.toast('Fehler: ' + j.status.fehler, true);
      loadMap();
    });
  }
  function showEmpty(msg) {
    if (map) { map.remove(); map = null; layer = null; }
    var k = (S.bildkarten || []).filter(function (x) { return x.id === kid; })[0] || {};
    mapEl.innerHTML = '<div class="bk-empty"><h2 class="mx-h">' + esc(k.name || 'Karte') + '</h2>' + (msg ? '<p>' + esc(msg) + '</p>' :
      '<div class="mx-panel"><b>Kartenbild hinzufügen</b><p>' + esc(k.anleitung || 'Lade ein möglichst hochauflösendes Bild der Spielkarte hoch (JPG, PNG oder WebP). GameCodex erzeugt daraus automatisch eine stufenlos zoombare Karte. Danach platzierst du die Einträge links per Klick – sie bleiben gespeichert, auch wenn du das Bild später ersetzt.') + '</p><button class="btn gold" id="bkUp">Bild auswählen</button></div>') + '</div>';
    var b = document.getElementById('bkUp'); if (b) b.onclick = pickImage;
  }
  function loadMap() {
    endPlace();
    GC.api('/api/bildkarte/' + SID + '/' + kid).then(function (j) {
      meta = j.meta; stdDa = !!j.standard_vorhanden; renderSide();
      if (j.status && j.status.laeuft) { poll(); return; }
      if (!meta) { showEmpty(); return; }
      if (map) map.remove();
      mapEl.innerHTML = '';
      map = L.map(mapEl, { crs: L.CRS.Simple, minZoom: -3, maxZoom: meta.maxzoom + 2, zoomSnap: 0, zoomDelta: 0.5, wheelPxPerZoomLevel: 90, attributionControl: false });
      var b = L.latLngBounds(map.unproject([0, meta.hoehe], meta.maxzoom), map.unproject([meta.breite, 0], meta.maxzoom));
      L.tileLayer('/karten/' + SID + '/' + kid + '/kacheln/{z}/{x}/{y}.webp?v=' + meta.stand, { tileSize: 256, minZoom: -3, minNativeZoom: 0, maxZoom: meta.maxzoom + 2, maxNativeZoom: meta.maxzoom, noWrap: true, bounds: b, className: 'bk-tiles' }).addTo(map);
      map.setMaxBounds(b.pad(0.25)); map.fitBounds(b);
      map.setMinZoom(map.getZoom() - 0.5);
      layer = L.layerGroup().addTo(map);
      map.on('click', onMapClick);
      drawMarkers();
      var h = decodeURIComponent(location.hash.slice(1));
      if (h && markers[h]) focus(h, true);
    });
  }
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && place) endPlace(); });

  Promise.all([GC.api('/api/spiele/' + SID), GC.api('/inhalt/' + SID + '/sammeln.json').catch(function () { return {}; }), GC.api('/inhalt/' + SID + '/karte_orte.json').catch(function () { return {}; }), have.load(), vis.load(), pos.load(), own.load()]).then(function (r) {
    S = r[0]; buildItems(r[1], r[2]);
    var h = decodeURIComponent(location.hash.slice(1)), p = h && pos.get(h);
    kid = p ? p.k : (S.bildkarten[0] || {}).id;
    loadMap();
  }).catch(function (e) { side.innerHTML = '<p style="padding:14px">Fehler: ' + esc(e.message) + '</p>'; });
})();
