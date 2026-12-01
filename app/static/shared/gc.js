// GameCodex – gemeinsame Helfer (Hub + Spielmodule)
window.GC = (function () {
  'use strict';
  function api(path, opt) {
    opt = opt || {};
    var o = { method: opt.method || 'GET', headers: {} };
    if (opt.json !== undefined) { o.body = JSON.stringify(opt.json); o.headers['Content-Type'] = 'application/json'; }
    if (opt.form) o.body = opt.form;
    return fetch(path, o).then(function (r) {
      if (!r.ok) return r.json().catch(function () { return {}; }).then(function (j) { throw new Error(j.detail || j.fehler || ('HTTP ' + r.status)); });
      var ct = r.headers.get('content-type') || '';
      return ct.indexOf('json') >= 0 ? r.json() : r;
    });
  }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  // Fortschritt: Server, mit Entprellung beim Speichern
  function store(spiel, key) {
    var data = {}, timer = null, listeners = [];
    var s = {
      load: function () { return api('/api/fortschritt/' + spiel + '/' + key).then(function (j) { data = j || {}; return data; }); },
      get: function (id) { return data[id]; },
      all: function () { return data; },
      set: function (id, v) { if (v) data[id] = v; else delete data[id]; s.save(); },
      replace: function (obj) { data = obj || {}; s.save(); },
      save: function () {
        clearTimeout(timer);
        timer = setTimeout(function () {
          api('/api/fortschritt/' + spiel + '/' + key, { method: 'PUT', json: data }).then(function () { listeners.forEach(function (f) { f(true); }); })
            .catch(function (e) { listeners.forEach(function (f) { f(false, e); }); toast('Speichern fehlgeschlagen: ' + e.message, true); });
        }, 250);
      },
      onSave: function (f) { listeners.push(f); }
    };
    return s;
  }
  function toast(msg, err) {
    var t = document.createElement('div');
    t.className = 'gc-toast' + (err ? ' err' : '');
    t.textContent = msg;
    document.body.appendChild(t);
    setTimeout(function () { t.classList.add('out'); }, 2600);
    setTimeout(function () { t.remove(); }, 3200);
  }
  return { api: api, esc: esc, store: store, toast: toast };
})();
// Offizielles Trophäensymbol aus der PSN API (über GameCodex zwischengespeichert); fällt bei Fehlern auf ein CSS-Symbol zurück
GC.ticon=function(stufe,px,cls){
  var b=stufe==='platin'?'P':stufe==='gold'?'G':stufe==='silber'?'S':'B';
  return '<img class="ticon '+(cls||'')+'" src="/psn-icon/'+stufe+'?groesse='+(px>64?128:px>32?64:32)+'" width="'+px+'" height="'+px+'" alt="'+stufe+'" '+
    'onerror="this.outerHTML=\'<span class=&quot;tbadge '+stufe+'&quot; style=&quot;width:'+px+'px;height:'+px+'px;font-size:'+Math.round(px*.4)+'px&quot;>'+b+'</span>\'">';
};

// Gamerscore-Symbol (eigene Zeichnung: Kreis mit „G“) für Xbox-Versionen
GC.gicon=function(px){
  return '<svg class="gicon" width="'+px+'" height="'+px+'" viewBox="0 0 24 24" aria-label="Gamerscore" role="img"><circle cx="12" cy="12" r="11" fill="#107c10" stroke="#9be08f" stroke-width="1.2"/>'+
    '<path d="M16.6 9.2A5.3 5.3 0 1 0 17.2 13.4H12.4" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
};

// Symbol aus einem Sprite-Bild: s = {url, x, y, w, h}; px = Zielbreite
GC.sprite=function(s,px,rund){
  var z=px?px/s.w:1;
  return '<span class="gc-sprite'+(rund?' rund':'')+'" style="display:inline-block;flex:0 0 auto;width:'+s.w+'px;height:'+s.h+'px;background:url('+s.url+') -'+s.x+'px -'+s.y+'px no-repeat;zoom:'+z.toFixed(3)+(rund?';border-radius:50%;box-shadow:0 0 0 2px var(--gold3,#8a6a2f),0 3px 8px #000':'')+'"></span>';
};
