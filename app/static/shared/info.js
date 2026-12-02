// GameCodex – Infoseite eines Spiels (Copyright (c) 2026 by: Sascha Pick)
(function(){
  'use strict';
  var SID=document.body.getAttribute('data-spiel'), S=null, plat=GC.store(SID,'platin');
  function check(){return '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#1a1408" stroke-width="3" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>';}
  function render(){
    var s=S;
    document.getElementById('titel').textContent=s.titel;
    document.getElementById('besch').textContent=s.beschreibung;
    document.getElementById('hinw').textContent=s.hinweis||''; document.getElementById('warn').hidden=!s.hinweis;
    document.getElementById('tags').innerHTML=[s.genre,s.entwickler,s.release,(s.plattformen||[]).join(' · '),s.dlc&&s.dlc.length?'DLC: '+s.dlc.join(' · '):''].filter(Boolean).map(function(t){return '<span>'+GC.esc(t)+'</span>';}).join('');
    document.getElementById('hcov').innerHTML=s.cover?'<img src="'+GC.esc(s.cover)+'" alt="Hauptcover">':'<div class="ph"><b>'+GC.esc(s.kurztitel)+'</b><small>Noch kein Cover – „Cover ändern“</small></div>';
    var kl=s.kennzahlen_liste||[];
    document.getElementById('kz').innerHTML=kl
      .map(function(x){return '<div><small>'+x[0]+'</small><b>'+GC.esc(x[1])+'</b>'+(x[2]?'<small>'+GC.esc(x[2])+'</small>':'')+'</div>';}).join('');
    var vs=document.getElementById('vers'); vs.innerHTML='';
    var n=0;
    s.versionen.forEach(function(v){
      var d=!!plat.get(v.id); if(d)n++;
      var c=v.cover||s.cover; var fb=!v.cover;
      var el=document.createElement('div'); el.className='ver'+(d?' done':'');
      el.innerHTML='<div class="vi'+(fb?' fallback':'')+'">'+(c?'<img src="'+GC.esc(c)+'" alt="Cover '+GC.esc(v.name)+'" loading="lazy">':'')+
        (d?'<span class="pt">'+(v.art==='erfolge'?GC.gicon(18)+(v.gamerscore?v.gamerscore+' G':'100 %'):GC.ticon('platin',18)+'PLATIN')+'</span>':'')+(fb?'<span class="lbl">Noch kein eigenes Cover für diese Version</span>':'')+'</div>'+
        '<div class="vb"><b>'+GC.esc(v.name)+'</b><small>'+GC.esc(v.info)+'</small>'+
        '<button class="tick" aria-pressed="'+d+'"><span class="box">'+(d?check():'')+'</span>'+(v.art==='erfolge'?(v.gamerscore?(d?v.gamerscore+' / '+v.gamerscore+' G':'Als '+v.gamerscore+' G markieren'):(d?'Alle Erfolge':'Alle Erfolge markieren')):(d?'Platiniert':'Als platiniert markieren'))+'</button>'+
        '<button class="lnk">Cover festlegen</button></div>';
      el.querySelector('.tick').onclick=function(){plat.set(v.id,d?null:Date.now());render();};
      el.querySelector('.lnk').onclick=function(){openCov(v.id);};
      vs.appendChild(el);
    });
    document.getElementById('plc').textContent=n+' von '+s.versionen.length+' abgeschlossen';
    var ms=document.getElementById('mods'); ms.innerHTML='';
    s.module.forEach(function(m){
      var prog='';
      if(m.id==='gwint'&&s.gwint) prog=s.gwint.gesammelt+' / '+s.gwint.gesamt+' Karten (Kartensammler)';
      if(m.id==='karte'&&s.karte) prog=s.karte.gwint_besucht+' / '+s.karte.gwint_gesamt+' Gwint-Orte besucht';
      if(m.id==='trophaeen'&&s.trophaeen) prog=s.trophaeen.erledigt+' / '+s.trophaeen.gesamt+' erledigt';
      if(m.id==='sammeln'&&s.sammeln) prog=s.sammeln.erledigt+' / '+s.sammeln.gesamt+' gesammelt';
      if(m.id==='bildkarte'&&s.karte_bild) prog=(s.bildkarten||[]).filter(function(k){return k.vorhanden;}).length?s.karte_bild.platziert+' Orte platziert':'Kartenbild fehlt noch';
      if(m.bald) prog='In Vorbereitung';
      var a=document.createElement('a'); a.className='mod'+(m.bald?' bald':''); a.href=m.url||'#';
      a.innerHTML='<span class="k">'+GC.esc(m.kicker)+'</span><span class="t">'+GC.esc(m.titel)+'</span><span class="x">'+GC.esc(m.text)+'</span><span style="font-size:14px;color:#cfcbc3">'+GC.esc(prog)+'</span>';
      ms.appendChild(a);
    });
  }
  function load(){return GC.api('/api/spiele/'+SID).then(function(j){S=j;render();});}
  // Cover-Dialog
  var dC=document.getElementById('dCov'), tab='igdb';
  function openCov(slot){
    var sel=document.getElementById('slot');
    sel.innerHTML='<option value="haupt">Hauptcover (Standard)</option>'+S.versionen.map(function(v){return '<option value="'+v.id+'">Version: '+GC.esc(v.name)+'</option>';}).join('');
    sel.value=slot||'haupt';
    var q=sel.value;
    var vv=(S.versionen||[]).filter(function(v){return v.id===q;})[0];
    document.getElementById('iq').value=(S.igdb_suche||S.titel)+(vv&&vv.igdb_zusatz?' '+vv.igdb_zusatz:'');
    showTab('igdb'); dC.showModal();
  }
  function showTab(t){tab=t;['igdb','up','steam','del'].forEach(function(x){document.getElementById('t-'+x).hidden=x!==t;});document.querySelectorAll('.ctabs .chip').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-t')===t);});}
  document.querySelectorAll('.ctabs .chip').forEach(function(b){b.onclick=function(){showTab(b.getAttribute('data-t'));};});
  document.getElementById('bCov').onclick=function(){openCov('haupt');};
  document.getElementById('cX').onclick=function(){dC.close();};
  function done(msg){GC.toast(msg);load();}
  document.getElementById('iGo').onclick=function(){
    var m=document.getElementById('iMsg'), r=document.getElementById('iRes'); m.textContent='Suche läuft …'; r.innerHTML='';
    GC.api('/api/igdb/suche?q='+encodeURIComponent(document.getElementById('iq').value)).then(function(list){
      m.textContent=list.length?'Cover anklicken, um es zu übernehmen:':'Keine Treffer.';
      list.forEach(function(g){var b=document.createElement('button');b.innerHTML='<img src="'+GC.esc(g.vorschau)+'" alt="" loading="lazy"><b style="font-size:13px">'+GC.esc(g.name)+'</b><small>'+GC.esc([g.version,g.jahr,(g.plattformen||[]).slice(0,4).join(', ')].filter(Boolean).join(' · '))+'</small>';
        b.onclick=function(){GC.api('/api/cover/'+SID+'/'+document.getElementById('slot').value+'/url',{method:'POST',json:{url:g.url}}).then(function(){done('Cover übernommen');dC.close();}).catch(function(e){GC.toast(e.message,true);});};r.appendChild(b);});
    }).catch(function(e){m.textContent=e.message+(e.message.indexOf('IGDB')>=0?' – Zugangsdaten im Hub unter „Einstellungen“ eintragen.':'');});
  };
  document.getElementById('iq').onkeydown=function(e){if(e.key==='Enter')document.getElementById('iGo').click();};
  document.getElementById('upf').onchange=function(e){var f=e.target.files[0];if(!f)return;var fd=new FormData();fd.append('datei',f);GC.api('/api/cover/'+SID+'/'+document.getElementById('slot').value,{method:'POST',form:fd}).then(function(){done('Cover hochgeladen');dC.close();}).catch(function(x){GC.toast(x.message,true);});e.target.value='';};
  document.getElementById('stGo').onclick=function(){GC.api('/api/cover/'+SID+'/haupt/steam',{method:'POST'}).then(function(){done('Steam-Cover geladen');dC.close();}).catch(function(x){GC.toast(x.message,true);});};
  document.getElementById('delGo').onclick=function(){GC.api('/api/cover/'+SID+'/'+document.getElementById('slot').value,{method:'DELETE'}).then(function(){done('Cover entfernt');dC.close();});};
  GC.api('/api/version').then(function(v){document.getElementById('ver').textContent='GameCodex '+v.version;});
  plat.load().then(load);
})();
