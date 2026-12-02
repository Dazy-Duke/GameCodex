// GameCodex – Trophäenleitfaden mit Anbindung an die eigene PSN API (Copyright (c) 2026 by: Sascha Pick)
(function () {
  'use strict';
  var SID = document.body.getAttribute('data-spiel');
  var root = document.getElementById('tr');
  var G = null, S = null, ver = null;
  var manual = GC.store(SID, 'trophaeen'), links = GC.store(SID, 'psn'), cache = GC.store(SID, 'psn_stand'), extra = GC.store(SID, 'leitfaden_extra');
  var offenVid = {}, offenEig = {}, VID = {}, upl = {};
  var psn = {}; // versionId -> {titel, byGuide:{gid:psnTrophy}, extra:[psnTrophy]}
  var f = { status: 'alle', stufe: 'alle', gruppe: 'alle', q: '', verp: false };
  var STUFEN = { platin: 'Platin', gold: 'Gold', silber: 'Silber', bronze: 'Bronze' };
  var PSN_TYPE = { platinum: 'platin', gold: 'gold', silver: 'silber', bronze: 'bronze' };
  var POINTS = { platin: 300, gold: 90, silber: 30, bronze: 15 };
  var esc = GC.esc;

  function check() { return '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" aria-hidden="true" style="color:var(--gold-ink)"><path d="M5 12l5 5 9-10"/></svg>'; }
  function norm(s) { return String(s || '').toLowerCase().normalize('NFKD').replace(/[̀-ͯ]/g, '').replace(/ß/g, 'ss').replace(/[^a-z0-9]+/g, ' ').trim(); }
  function bigr(s) { var o = {}, t = ' ' + s + ' '; for (var i = 0; i < t.length - 1; i++) { var b = t.substr(i, 2); o[b] = (o[b] || 0) + 1; } return o; }
  function dice(a, b) {
    a = norm(a); b = norm(b); if (!a || !b) return 0; if (a === b) return 1;
    var A = bigr(a), B = bigr(b), n = 0, ta = 0, tb = 0, k;
    for (k in A) ta += A[k]; for (k in B) { tb += B[k]; if (A[k]) n += Math.min(A[k], B[k]); }
    return 2 * n / (ta + tb);
  }
  function fmtDate(s) { if (!s) return ''; var d = new Date(s); return isNaN(d) ? '' : d.toLocaleDateString('de-DE', { day: '2-digit', month: '2-digit', year: 'numeric' }); }

  function ytId(u) { var m = String(u || '').match(/(?:youtu\.be\/|youtube(?:-nocookie)?\.com\/(?:watch\?(?:.*&)?v=|embed\/|shorts\/|live\/))([A-Za-z0-9_-]{11})/); return m ? m[1] : null; }
  function ytStart(u) { var m = String(u || '').match(/[?&]t=(\d+)/); return m ? +m[1] : 0; }
  function videoOf(t) { return (extra.get('video_' + t.id)) || t.video || ''; }
  function curVer() { return (S.versionen || []).filter(function (v) { return v.id === ver; })[0] || {}; }
  function isXbox() { return curVer().art === 'erfolge'; }
  function man() { return manual.get(ver) || {}; }
  function setMan(id, v) { var m = Object.assign({}, man()); if (v) m[id] = v; else delete m[id]; manual.set(ver, Object.keys(m).length ? m : null); }
  function psnOf(id) { var p = psn[ver]; return p && p.byGuide[id]; }
  function isDone(t) { var p = psnOf(t.id); return !!((p && p.earned) || man()[t.id]); }

  // ---------- PSN-Abgleich ----------
  function match(detail) {
    var groupMap = {}; (G.gruppen || []).forEach(function (g) { if (g.psn) groupMap[g.psn] = g.id; });
    var pt = []; (detail.groups || []).forEach(function (g) { (g.trophies || []).forEach(function (t) { t._grp = groupMap[g.group_id] || null; t._gname = g.name; pt.push(t); }); });
    var pairs = [];
    G.trophaeen.forEach(function (t, gi) {
      pt.forEach(function (p, pi) {
        var sc = Math.max(dice(t.name, p.name), t.name_en ? dice(t.name_en, p.name) : 0, 0.9 * dice(t.beschreibung, p.detail));
        if (PSN_TYPE[p.type] !== t.stufe) sc *= 0.55;
        if (p._grp && t.gruppe && p._grp !== t.gruppe) sc *= 0.7;
        if (sc >= 0.5) pairs.push([sc, gi, pi]);
      });
    });
    pairs.sort(function (a, b) { return b[0] - a[0]; });
    var gU = {}, pU = {}, by = {};
    pairs.forEach(function (x) { if (gU[x[1]] || pU[x[2]]) return; gU[x[1]] = pU[x[2]] = 1; by[G.trophaeen[x[1]].id] = pt[x[2]]; });
    // Rückfall: feste PSN-ID aus dem Leitfaden
    G.trophaeen.forEach(function (t, gi) {
      if (gU[gi] || t.psn_id == null) return;
      pt.forEach(function (p, pi) { if (!pU[pi] && !gU[gi] && p.trophy_id === t.psn_id && (p._grp || 'haupt') === (t.gruppe || 'haupt')) { gU[gi] = pU[pi] = 1; by[t.id] = p; } });
    });
    return { byGuide: by, extra: pt.filter(function (p, i) { return !pU[i]; }) };
  }
  function loadPsn(v, quiet) {
    var l = links.get(v); if (!l) { delete psn[v]; return Promise.resolve(); }
    return GC.api('/api/psn/titel/' + l.npcid).then(function (d) {
      var m = match(d); m.titel = d; psn[v] = m;
      var st = {}; Object.keys(m.byGuide).forEach(function (k) { if (m.byGuide[k].earned) st[k] = m.byGuide[k].earned_at || true; });
      var all = Object.assign({}, cache.all()); all[v] = st; cache.replace(all);
      if (!quiet) GC.toast('PSN-Daten aktualisiert: ' + d.name);
    }).catch(function (e) { if (!quiet) GC.toast(e.message, true); psn[v] = psn[v] || null; throw e; });
  }

  // ---------- Darstellung ----------
  function render() {
    var v = curVer(), list = liste(), xb = isXbox(), P = psn[ver];
    var done = list.filter(isDone).length;
    var pts = 0, ptsAll = 0;
    list.forEach(function (t) { var p = xb ? (t.gs || 0) : POINTS[t.stufe]; ptsAll += p; if (isDone(t)) pts += p; });
    var html = '';
    // Versionsauswahl + PSN
    html += '<section class="mx-panel"><div class="psnbox"><div class="mx-row" id="trVers">' + (S.versionen || []).map(function (x) {
      return '<button class="chip" data-v="' + esc(x.id) + '" aria-pressed="' + (x.id === ver) + '">' + esc(x.name) + '</button>';
    }).join('') + '</div><div class="mx-row" id="trPsn"></div></div></section>';
    // Kennzahlen
    var per = { platin: [0, 0], gold: [0, 0], silber: [0, 0], bronze: [0, 0] };
    list.forEach(function (t) { if (per[t.stufe]) { per[t.stufe][1]++; if (isDone(t)) per[t.stufe][0]++; } });
    html += '<section class="mx-stats"><div class="mx-stat"><small>' + (xb ? 'Erfolge' : 'Trophäen') + ' erledigt</small><b>' + done + ' / ' + list.length + '</b><div class="mx-bar"><i style="width:' + (100 * done / list.length) + '%"></i></div></div>' +
      (xb ? '<div class="mx-stat"><small>Gamerscore</small><b>' + (ptsAll ? pts + ' / ' + ptsAll + ' G' : (v.gamerscore ? Math.round((v.gamerscore || 0) * done / list.length) + ' / ' + v.gamerscore + ' G (ca.)' : '–')) + '</b></div>'
        : ['platin', 'gold', 'silber', 'bronze'].map(function (k) { return '<div class="mx-stat"><small>' + STUFEN[k] + '</small><b class="mx-row" style="gap:10px">' + GC.ticon(k, 34) + per[k][0] + ' / ' + per[k][1] + '</b></div>'; }).join('')) +
      (P && P.titel ? '<div class="mx-stat"><small>Laut PSN (' + esc(P.titel.name) + ')</small><b>' + (P.titel.progress != null ? P.titel.progress + ' %' : '–') + '</b><small>' + esc((P.titel.platforms || []).join(' · ')) + '</small></div>' : '') +
      '</section>';
    // Roadmap
    if (G.roadmap && G.roadmap.length) {
      html += '<section class="mx-panel"><div class="mx-row" style="justify-content:space-between"><h2 class="mx-h">Roadmap</h2><span class="mx-muted">' + esc(G.zusammenfassung || '') + '</span></div>' +
        '<div class="rm" style="margin-top:14px">' + G.roadmap.map(function (r) { return '<div><b>' + esc(r.titel) + '</b>' + esc(r.text) + '</div>'; }).join('') + '</div>' +
        (G.hinweise && G.hinweise.length ? '<ul style="margin:14px 0 0;line-height:1.6">' + G.hinweise.map(function (h) { return '<li>' + esc(h) + '</li>'; }).join('') + '</ul>' : '') + '</section>';
    }
    // Forum-Leitfaden
    var forum = extra.get('forum') || G.forum_url || '';
    html += '<section class="mx-panel mx-row" style="justify-content:space-between"><span><b>Leitfaden im Trophäen-Forum:</b> ' + (forum ? '<a href="' + esc(forum) + '" target="_blank" rel="noopener">' + esc(forum.replace(/^https?:\/\//, '').slice(0, 70)) + '</a>' : '<span class="mx-muted">noch kein Link hinterlegt</span>') + '</span><button class="btn" id="trForum">' + (forum ? 'Link ändern' : 'Link hinterlegen') + '</button></section>';
    // Filter
    html += '<section class="mx-row" id="trF">' +
      ['alle', 'offen', 'erledigt'].map(function (k) { return '<button class="chip" data-s="' + k + '" aria-pressed="' + (f.status === k) + '">' + { alle: 'Alle', offen: 'Offen', erledigt: 'Erledigt' }[k] + '</button>'; }).join('') +
      '<button class="chip" data-verp="1" aria-pressed="' + f.verp + '">Nur verpassbare</button>' +
      '<select class="mx-sel" id="trStufe" aria-label="Stufe"><option value="alle">Alle Stufen</option>' + Object.keys(STUFEN).map(function (k) { return '<option value="' + k + '"' + (f.stufe === k ? ' selected' : '') + '>' + STUFEN[k] + '</option>'; }).join('') + '</select>' +
      ((G.gruppen || []).length > 1 ? '<select class="mx-sel" id="trGrp" aria-label="Inhalt"><option value="alle">Hauptspiel & DLC</option>' + G.gruppen.map(function (g) { return '<option value="' + g.id + '"' + (f.gruppe === g.id ? ' selected' : '') + '>' + esc(g.name) + '</option>'; }).join('') + '</select>' : '') +
      '<input class="mx-input" id="trQ" type="search" placeholder="Trophäe suchen …" value="' + esc(f.q) + '" aria-label="Suchen"></section>';
    html += '<section class="tr-list" id="trList"></section><section id="trExtra"></section>';
    root.innerHTML = html;
    renderPsnBox(); renderList(); bind();
  }
  function renderPsnBox() {
    var el = document.getElementById('trPsn'), v = curVer(), l = links.get(ver);
    if (v.art === 'erfolge') { el.innerHTML = '<span class="mx-muted">Xbox-Erfolge: manuell abhaken (keine PSN-Anbindung).</span>'; return; }
    if (l) {
      var P = psn[ver];
      el.innerHTML = '<span class="tag psn">PSN: ' + esc(l.name) + '</span>' + (P === null ? '<span class="tag warn">PSN API nicht erreichbar</span>' : '') +
        '<button class="btn" id="psnR">Aktualisieren</button><button class="btn" id="psnC">Andere Liste</button><button class="btn" id="psnX">Trennen</button>';
      document.getElementById('psnR').onclick = function () { loadPsn(ver).then(render).catch(render); };
      document.getElementById('psnC').onclick = openPsn;
      document.getElementById('psnX').onclick = function () { links.set(ver, null); delete psn[ver]; var a = Object.assign({}, cache.all()); delete a[ver]; cache.replace(a); render(); };
    } else {
      el.innerHTML = '<span class="mx-muted">Fortschritt automatisch aus deiner PSN API übernehmen:</span><button class="btn gold" id="psnL">Mit PSN-Liste verknüpfen</button>';
      document.getElementById('psnL').onclick = openPsn;
    }
  }
  function liste() { return G.trophaeen.filter(function (t) { return !(t.nur_ps && isXbox()); }); }
  function visible(t) {
    var d = isDone(t);
    if (f.status === 'offen' && d) return false;
    if (f.status === 'erledigt' && !d) return false;
    if (f.verp && !t.verpassbar) return false;
    if (f.stufe !== 'alle' && t.stufe !== f.stufe) return false;
    if (f.gruppe !== 'alle' && (t.gruppe || 'haupt') !== f.gruppe) return false;
    if (f.q) { var q = norm(f.q), p = psnOf(t.id); if ((norm(t.name) + ' ' + norm(t.beschreibung) + ' ' + norm(t.tipp) + ' ' + norm(t.voraussetzung) + ' ' + norm(p && p.name)).indexOf(q) < 0) return false; }
    return true;
  }
  function renderList() {
    var el = document.getElementById('trList'), xb = isXbox(), gname = {};
    (G.gruppen || []).forEach(function (g) { gname[g.id] = g.name; });
    var items = liste().filter(visible);
    el.innerHTML = items.length ? '' : '<div class="mx-panel mx-muted">Keine Trophäen für diesen Filter.</div>';
    items.forEach(function (t) {
      var p = psnOf(t.id), d = isDone(t), m = man()[t.id];
      var name = (p && p.name) || t.name, desc = (p && p.detail) || t.beschreibung;
      var icon = p && p.icon ? '<img src="' + esc(p.icon) + '" alt="" loading="lazy">' : (t.sprite && GC.sprite ? GC.sprite(t.sprite, 52) : (xb ? GC.gicon(46) : GC.ticon(t.stufe, 52, 'gross')));
      var tags = [];
      tags.push(xb ? '<span class="tier gs">' + GC.gicon(16) + (t.gs ? t.gs + ' G' : 'Erfolg') + '</span>' : '<span class="tier ' + t.stufe + '">' + GC.ticon(t.stufe, 16) + STUFEN[t.stufe] + '</span>');
      if (t.verpassbar) tags.push('<span class="tag warn">Verpassbar</span>');
      if (t.online) tags.push('<span class="tag">Online</span>');
      if (t.geheim) tags.push('<span class="tag">Geheim</span>');
      if (t.kategorie) tags.push('<span class="tag">' + esc(t.kategorie) + '</span>');
      if ((G.gruppen || []).length > 1) tags.push('<span class="tag">' + esc(gname[t.gruppe || 'haupt'] || '') + '</span>');
      if (t.durchgang) tags.push('<span class="tag">' + esc(t.durchgang) + '</span>');
      if (p && p.rarity && p.rarity.rate != null) tags.push('<span class="tag psn">' + esc(p.rarity.rate) + ' % · ' + esc(p.rarity.label || '') + '</span>');
      if (p && p.progress && !p.earned) tags.push('<span class="tag psn">Fortschritt ' + esc(p.progress.current) + ' / ' + esc(p.progress.target) + '</span>');
      if (p && p.earned) tags.push('<span class="tag psn">PSN: erhalten ' + esc(fmtDate(p.earned_at)) + '</span>');
      if (t.sammeln) tags.push('<a class="tag" href="' + esc(t.sammeln) + '">→ Checkliste</a>');
      var vor = t.voraussetzung ? '<div class="tp vs"><p><b>Voraussetzungen:</b> ' + esc(t.voraussetzung) + '</p></div>' : '';
      var tip = (t.tipp || '').split(/\n+/).filter(Boolean).map(function (x) { return '<p>' + esc(x) + '</p>'; }).join('');
      var vu = videoOf(t), vid = ytId(vu), ev = VID[t.id];
      var vbar = '<div class="mx-row" style="margin-top:8px;gap:8px">' +
        (ev ? '<button class="lk" data-eo="1">' + (offenEig[t.id] ? 'Eigenes Video ausblenden' : '▶ Eigenes Video (' + (ev.groesse / 1048576).toFixed(0) + ' MB)') + '</button><button class="lk" data-ed="1" style="color:var(--muted)">Video löschen</button>' :
          (upl[t.id] != null ? '<span class="mx-muted">Lade hoch … ' + upl[t.id] + ' %</span>' : '<button class="lk" data-eu="1">⬆ Video hochladen</button>')) + '<span class="mx-muted">·</span>' + (vu ? (vid ? '<button class="lk" data-vt="1">' + (offenVid[t.id] ? 'Video ausblenden' : '▶ Video ansehen') + '</button>' : '<a class="lk" href="' + esc(vu) + '" target="_blank" rel="noopener">Video/Anleitung öffnen</a>') + '<button class="lk" data-ve="1" style="color:var(--muted)">Link ändern</button>' : '<button class="lk" data-ve="1" style="color:var(--muted)">+ Video-Link</button>') + '</div>' +
        (ev && offenEig[t.id] ? '<div style="margin-top:10px;max-width:960px"><video controls preload="metadata" style="width:100%;border-radius:10px;background:#000" src="/video/' + SID + '/' + encodeURIComponent(t.id) + '?v=' + ev.stand + '"></video></div>' : '') +
        (vid && offenVid[t.id] ? '<div style="margin-top:10px;aspect-ratio:16/9;max-width:720px"><iframe src="https://www.youtube-nocookie.com/embed/' + vid + (ytStart(vu) ? '?start=' + ytStart(vu) : '') + '" title="Video zu ' + esc(t.name) + '" style="width:100%;height:100%;border:0;border-radius:10px" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen loading="lazy"></iframe></div>' : '');
      var a = document.createElement('article'); a.className = 'tr' + (d ? ' done' : '');
      a.innerHTML = '<div class="ic">' + icon + '</div><div><div class="nm"><b>' + esc(name) + '</b>' + (p && t.name && norm(p.name) !== norm(t.name) ? '<small class="mx-muted">(' + esc(t.name) + ')</small>' : '') + '</div>' +
        '<p class="ds">' + esc(desc) + '</p><div class="tags">' + tags.join('') + '</div>' + vor + (tip ? '<div class="tp">' + tip + '</div>' : '') + vbar + '</div>' +
        '<button class="ck" aria-pressed="' + d + '"' + (p && p.earned ? ' disabled title="Laut PSN erhalten"' : '') + '><span class="box">' + (d ? check() : '') + '</span>' + (p && p.earned ? 'PSN' : d ? 'Erledigt' : 'Abhaken') + '</button>';
      a.querySelector('.ck').onclick = function () { setMan(t.id, m ? null : Date.now()); render(); };
      var eo = a.querySelector('[data-eo]'); if (eo) eo.onclick = function () { offenEig[t.id] = !offenEig[t.id]; renderList(); };
      var ed = a.querySelector('[data-ed]'); if (ed) ed.onclick = function () { if (!confirm('Eigenes Video zu „' + t.name + '“ löschen?')) return; GC.api('/api/video/' + SID + '/' + t.id, { method: 'DELETE' }).then(function () { delete VID[t.id]; renderList(); }); };
      var eu = a.querySelector('[data-eu]'); if (eu) eu.onclick = function () { hochladen(t); };
      var vt = a.querySelector('[data-vt]'); if (vt) vt.onclick = function () { offenVid[t.id] = !offenVid[t.id]; renderList(); };
      a.querySelector('[data-ve]').onclick = function () { var u = window.prompt('YouTube- oder Anleitungs-Link für „' + t.name + '“ (leer = entfernen):', videoOf(t)); if (u === null) return; u = u.trim(); if (u && !/^https?:\/\//.test(u)) return GC.toast('Bitte einen vollständigen Link (https://…) eingeben', true); extra.set('video_' + t.id, u || null); renderList(); };
      el.appendChild(a);
    });
    var P = psn[ver], ex = document.getElementById('trExtra');
    if (P && P.extra && P.extra.length) {
      ex.innerHTML = '<div class="mx-panel"><h2 class="mx-h">Weitere Trophäen laut PSN <small class="mx-muted" style="font-size:14px">(nicht im Leitfaden zugeordnet)</small></h2><div class="tr-list" style="margin-top:12px">' +
        P.extra.map(function (p) { return '<article class="tr' + (p.earned ? ' done' : '') + '"><div class="ic">' + (p.icon ? '<img src="' + esc(p.icon) + '" alt="">' : '') + '</div><div><div class="nm"><b>' + esc(p.name) + '</b><span class="tier ' + (PSN_TYPE[p.type] || 'bronze') + '">' + esc(STUFEN[PSN_TYPE[p.type]] || p.type) + '</span></div><p class="ds">' + esc(p.detail) + '</p><div class="tags">' + (p._gname ? '<span class="tag">' + esc(p._gname) + '</span>' : '') + (p.earned ? '<span class="tag psn">erhalten ' + esc(fmtDate(p.earned_at)) + '</span>' : '') + '</div></div><span></span></article>'; }).join('') + '</div></div>';
    } else ex.innerHTML = '';
  }
  function bind() {
    root.querySelectorAll('#trVers .chip').forEach(function (b) { b.onclick = function () { ver = b.getAttribute('data-v'); history.replaceState(null, '', '#' + ver); ensurePsn().then(render); }; });
    root.querySelectorAll('#trF .chip[data-s]').forEach(function (b) { b.onclick = function () { f.status = b.getAttribute('data-s'); render(); }; });
    root.querySelector('#trF .chip[data-verp]').onclick = function () { f.verp = !f.verp; render(); };
    document.getElementById('trStufe').onchange = function (e) { f.stufe = e.target.value; render(); };
    var gr = document.getElementById('trGrp'); if (gr) gr.onchange = function (e) { f.gruppe = e.target.value; render(); };
    var q = document.getElementById('trQ'); q.oninput = function () { f.q = q.value; renderList(); };
    document.getElementById('trForum').onclick = function () { var u = window.prompt('Link zum Trophäen-Leitfaden im Forum:', extra.get('forum') || G.forum_url || ''); if (u === null) return; u = u.trim(); if (u && !/^https?:\/\//.test(u)) return GC.toast('Bitte einen vollständigen Link (https://…) eingeben', true); extra.set('forum', u || null); render(); };
  }
  function hochladen(t) {
    var inp = document.createElement('input'); inp.type = 'file'; inp.accept = 'video/mp4,video/webm,video/quicktime,video/x-matroska,.mp4,.webm,.mov,.m4v,.mkv';
    inp.onchange = function () {
      var f = inp.files[0]; if (!f) return;
      var fd = new FormData(); fd.append('datei', f);
      var x = new XMLHttpRequest(); x.open('POST', '/api/video/' + SID + '/' + t.id);
      upl[t.id] = 0; renderList();
      x.upload.onprogress = function (e) { if (e.lengthComputable) { upl[t.id] = Math.round(100 * e.loaded / e.total); var s = document.querySelectorAll('.tr'); renderList(); } };
      x.onload = function () {
        delete upl[t.id];
        if (x.status === 200) { GC.toast('Video gespeichert'); GC.api('/api/videos/' + SID).then(function (v) { VID = v; offenEig[t.id] = true; renderList(); }); }
        else { var m = 'Upload fehlgeschlagen'; try { m = JSON.parse(x.responseText).detail || m; } catch (e) { } GC.toast(m, true); renderList(); }
      };
      x.onerror = function () { delete upl[t.id]; GC.toast('Upload fehlgeschlagen', true); renderList(); };
      x.send(fd);
    };
    inp.click();
  }
  function ensurePsn() { return (links.get(ver) && !(ver in psn)) ? loadPsn(ver, true).catch(function () { }) : Promise.resolve(); }

  // ---------- PSN-Dialog ----------
  var dlg = document.createElement('dialog');
  dlg.innerHTML = '<h2>PSN-Trophäenliste verknüpfen</h2><p class="mx-muted">Wähle die Liste aus deiner PSN API, die zu dieser Version gehört. Erhaltene Trophäen werden dann automatisch abgehakt.</p>' +
    '<div class="mx-row"><input class="mx-input" id="pq" type="search" style="flex:1" aria-label="Spiel suchen"><button class="btn gold" id="pGo">Suchen</button></div><p class="mx-muted" id="pMsg"></p><div class="psnres" id="pRes"></div>' +
    '<div class="mx-row" style="justify-content:flex-end;margin-top:14px"><button class="btn" id="pX">Schließen</button></div>';
  document.body.appendChild(dlg);
  dlg.querySelector('#pX').onclick = function () { dlg.close(); };
  function openPsn() { dlg.querySelector('#pq').value = G.psn_suche || S.kurztitel || S.titel; dlg.showModal(); search(); }
  function search() {
    var m = dlg.querySelector('#pMsg'), r = dlg.querySelector('#pRes'); m.textContent = 'Frage PSN API ab …'; r.innerHTML = '';
    GC.api('/api/psn/titel?q=' + encodeURIComponent(dlg.querySelector('#pq').value)).then(function (list) {
      m.textContent = list.length ? 'Liste anklicken:' : 'Keine Treffer – anderen Suchbegriff versuchen (z. B. nur ein Wort).';
      list.forEach(function (t) {
        var b = document.createElement('button');
        var e = t.erhalten || {}, d = t.definiert || {};
        b.innerHTML = (t.icon ? '<img src="' + esc(t.icon) + '" alt="">' : '<span style="width:54px"></span>') + '<span><b>' + esc(t.name) + '</b><br><small class="mx-muted">' + esc((t.plattformen || []).join(' · ')) + ' · ' + esc(t.fortschritt) + ' %' + (d.platinum ? ' · Platin ' + (t.platin ? '✓' : '–') : '') + '</small></span>';
        b.onclick = function () { links.set(ver, { npcid: t.npcid, name: t.name, plattformen: t.plattformen }); dlg.close(); loadPsn(ver).then(render).catch(render); };
        r.appendChild(b);
      });
    }).catch(function (e) { m.textContent = e.message + (e.message.indexOf('eingerichtet') >= 0 ? ' – Adresse deiner PSN API im Hub unter „Einstellungen“ eintragen.' : ''); });
  }
  dlg.querySelector('#pGo').onclick = search;
  dlg.querySelector('#pq').onkeydown = function (e) { if (e.key === 'Enter') search(); };

  // ---------- Start ----------
  Promise.all([GC.api('/inhalt/' + SID + '/trophaeen.json'), GC.api('/api/spiele/' + SID), manual.load(), links.load(), cache.load(), extra.load(), GC.api('/api/videos/' + SID).catch(function () { return {}; })]).then(function (r) {
    G = r[0]; S = r[1]; VID = r[6] || {};
    var h = location.hash.slice(1);
    ver = (S.versionen || []).some(function (v) { return v.id === h; }) ? h : (G.standard_version || (S.versionen[0] || {}).id);
    render();
    ensurePsn().then(render);
  }).catch(function (e) { root.innerHTML = '<div class="mx-panel">Leitfaden konnte nicht geladen werden: ' + esc(e.message) + '</div>'; });
})();
