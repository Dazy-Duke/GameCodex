"""GameCodex – Companion-App für Trophäen, Karten und Sammlungen.
Copyright (c) 2026 by: Sascha Pick
"""
import json, os, sqlite3, time, logging, logging.handlers, re, io, zipfile, urllib.request, urllib.parse, urllib.error, threading, shutil, math, difflib, unicodedata, py_compile
from pathlib import Path
from fastapi import FastAPI, HTTPException, UploadFile, File, Request
from fastapi.responses import JSONResponse, FileResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles

APP = Path(__file__).parent
VERSION = (APP.parent / 'VERSION').read_text().strip() if (APP.parent / 'VERSION').exists() else '0.0.0'
DATA = Path(os.environ.get('GC_DATA', '/data'))
CONTENT = Path(os.environ.get('GC_CONTENT', APP.parent / 'content'))
COVERS = DATA / 'covers'
LOGS = DATA / 'logs'
KARTEN = DATA / 'karten'
VIDEOS = DATA / 'videos'
UPD = DATA / 'update'
for p in (DATA, COVERS, LOGS, KARTEN, VIDEOS):
    p.mkdir(parents=True, exist_ok=True)

# ---------- Logging ----------
log = logging.getLogger('gamecodex')
log.setLevel(logging.INFO)
_h = logging.handlers.RotatingFileHandler(LOGS / 'gamecodex.log', maxBytes=2_000_000, backupCount=3, encoding='utf-8')
_h.setFormatter(logging.Formatter('%(asctime)s %(levelname)s %(message)s'))
log.addHandler(_h)
log.addHandler(logging.StreamHandler())

# ---------- Datenbank ----------
DB = DATA / 'gamecodex.db'
_lock = threading.Lock()


def db():
    c = sqlite3.connect(DB)
    c.execute('CREATE TABLE IF NOT EXISTS fortschritt (spiel TEXT, schluessel TEXT, wert TEXT, geaendert REAL, PRIMARY KEY (spiel, schluessel))')
    return c


def get_prog(spiel, key):
    with _lock, db() as c:
        r = c.execute('SELECT wert FROM fortschritt WHERE spiel=? AND schluessel=?', (spiel, key)).fetchone()
    return json.loads(r[0]) if r else {}


def set_prog(spiel, key, val):
    with _lock, db() as c:
        c.execute('INSERT OR REPLACE INTO fortschritt VALUES (?,?,?,?)', (spiel, key, json.dumps(val, ensure_ascii=False), time.time()))


# ---------- Einstellungen ----------
SETTINGS = DATA / 'einstellungen.json'
DEFAULT_SETTINGS = {'igdb_client_id': '', 'igdb_client_secret': '', 'update_repo': 'Dazy-Duke/GameCodex', 'github_token': '',
                    'psn_url': '', 'psn_key': ''}


def settings():
    try:
        return {**DEFAULT_SETTINGS, **json.loads(SETTINGS.read_text('utf-8'))}
    except Exception:
        return dict(DEFAULT_SETTINGS)


# ---------- Spiele ----------
def spiele():
    out = {}
    for d in sorted(CONTENT.iterdir()):
        f = d / 'spiel.json'
        if f.exists():
            s = json.loads(f.read_text('utf-8'))
            out[s['id']] = s
    return out


def check_id(x):
    if not re.fullmatch(r'[a-z0-9_]{1,40}', x or ''):
        raise HTTPException(400, 'Ungültige ID')
    return x


COVER_EXT = {'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp'}


def cover_file(spiel, slot):
    for ext in ('jpg', 'png', 'webp'):
        p = COVERS / spiel / f'{slot}.{ext}'
        if p.exists():
            return p
    if slot == 'haupt':  # mitgeliefertes Standard-Cover aus dem Repo (content/<spiel>/cover.jpg)
        for ext in ('jpg', 'png', 'webp'):
            p = CONTENT / spiel / f'cover.{ext}'
            if p.exists():
                return p
    return None


def cover_url(spiel, slot):
    p = cover_file(spiel, slot)
    return f'/cover/{spiel}/{slot}?v={int(p.stat().st_mtime)}' if p else None


def sniff(data):
    if data[:3] == b'\xff\xd8\xff':
        return 'jpg'
    if data[:8] == b'\x89PNG\r\n\x1a\n':
        return 'png'
    if data[:4] == b'RIFF' and data[8:12] == b'WEBP':
        return 'webp'
    return None


def save_cover(spiel, slot, data):
    ext = sniff(data)
    if not ext:
        raise HTTPException(400, 'Nur JPG, PNG oder WebP erlaubt')
    if len(data) > 15_000_000:
        raise HTTPException(400, 'Bild zu groß (max. 15 MB)')
    d = COVERS / spiel
    d.mkdir(parents=True, exist_ok=True)
    for e in ('jpg', 'png', 'webp'):
        (d / f'{slot}.{e}').unlink(missing_ok=True)
    (d / f'{slot}.{ext}').write_bytes(data)
    log.info('Cover gespeichert: %s/%s (%s, %d Bytes)', spiel, slot, ext, len(data))


ALLOWED_HOSTS = ('images.igdb.com', 'cdn.cloudflare.steamstatic.com', 'shared.akamai.steamstatic.com', 'steamcdn-a.akamaihd.net', 'cdn.akamai.steamstatic.com')


def download(url, timeout=20):
    u = urllib.parse.urlparse(url)
    if u.scheme != 'https' or u.hostname not in ALLOWED_HOSTS:
        raise HTTPException(400, 'Bildquelle nicht erlaubt')
    req = urllib.request.Request(url, headers={'User-Agent': 'GameCodex/' + VERSION})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(16_000_000)


def steam_cover(spiel, appid):
    for host in ('shared.akamai.steamstatic.com/store_item_assets/steam/apps', 'cdn.cloudflare.steamstatic.com/steam/apps'):
        for name in ('library_600x900_2x.jpg', 'library_600x900.jpg'):
            try:
                data = download(f'https://{host}/{appid}/{name}')
                save_cover(spiel, 'haupt', data)
                return True
            except Exception as e:
                log.warning('Steam-Cover %s/%s nicht geladen: %s', host, name, e)
    return False


# ---------- IGDB ----------
_igdb_token = {'t': None, 'exp': 0}


def igdb(endpoint, body):
    s = settings()
    if not s['igdb_client_id'] or not s['igdb_client_secret']:
        raise HTTPException(400, 'IGDB-Zugangsdaten fehlen (Einstellungen)')
    if not _igdb_token['t'] or time.time() > _igdb_token['exp']:
        q = urllib.parse.urlencode({'client_id': s['igdb_client_id'], 'client_secret': s['igdb_client_secret'], 'grant_type': 'client_credentials'})
        with urllib.request.urlopen(urllib.request.Request('https://id.twitch.tv/oauth2/token?' + q, method='POST'), timeout=20) as r:
            j = json.loads(r.read())
        _igdb_token.update(t=j['access_token'], exp=time.time() + j.get('expires_in', 3600) - 120)
    req = urllib.request.Request('https://api.igdb.com/v4/' + endpoint, data=body.encode(), method='POST',
                                 headers={'Client-ID': s['igdb_client_id'], 'Authorization': 'Bearer ' + _igdb_token['t'], 'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())


# ---------- App ----------
app = FastAPI(title='GameCodex', version=VERSION, docs_url=None, redoc_url=None)


@app.middleware('http')
async def logreq(request: Request, call_next):
    t = time.time()
    try:
        resp = await call_next(request)
    except Exception:
        log.exception('Fehler bei %s %s', request.method, request.url.path)
        return JSONResponse({'fehler': 'Interner Fehler – Details im Log'}, 500)
    # Seiten, Skripte, Styles und Daten immer beim Server nachfragen (ETag) – sonst mischt der Browser
    # nach einem Update alte und neue Dateien. Bilder, Kacheln, Videos und Schriften dürfen im Cache bleiben.
    pth = request.url.path
    if 'cache-control' not in resp.headers and (pth.endswith(('/', '.html', '.js', '.css', '.json')) or pth.startswith('/api/')):
        resp.headers['Cache-Control'] = 'no-cache'
    if request.url.path.startswith('/api/') and request.method != 'GET':
        log.info('%s %s -> %s (%.0f ms)', request.method, request.url.path, resp.status_code, (time.time() - t) * 1000)
    return resp


@app.on_event('startup')
def startup():
    log.info('GameCodex %s gestartet. Daten: %s, Inhalte: %s', VERSION, DATA, CONTENT)
    if os.environ.get('GC_NO_AUTOCOVER'):
        return
    def job():
        for sid, s in spiele().items():
            appid = s.get('cover', {}).get('steam_appid')
            if appid and not cover_file(sid, 'haupt'):
                log.info('Lade Standard-Cover für %s von Steam …', sid)
                steam_cover(sid, appid)
    threading.Thread(target=job, daemon=True).start()


@app.get('/api/version')
def version():
    return {'version': VERSION}


@app.get('/api/health')
def health():
    return {'status': 'ok', 'version': VERSION}


def _json(p):
    try:
        return json.loads(p.read_text('utf-8'))
    except Exception:
        return None


def trophaeen_stand(sid):
    """Erledigte Trophäen (manuell abgehakt oder per PSN-Abgleich zwischengespeichert), bester Wert aller Versionen."""
    t = _json(CONTENT / sid / 'trophaeen.json')
    if not t:
        return None
    gesamt = len(t['trophaeen'])
    prog = get_prog(sid, 'trophaeen')
    psn = get_prog(sid, 'psn_stand')
    best = 0
    for vid, ids in prog.items():
        if isinstance(ids, dict):
            best = max(best, sum(1 for x in t['trophaeen'] if ids.get(x['id']) or (psn.get(vid) or {}).get(x['id'])))
    for vid, ids in psn.items():
        if isinstance(ids, dict):
            best = max(best, sum(1 for x in t['trophaeen'] if ids.get(x['id']) or (prog.get(vid) or {}).get(x['id'])))
    return {'erledigt': best, 'gesamt': gesamt}


def sammeln_stand(sid):
    d = _json(CONTENT / sid / 'sammeln.json')
    if not d:
        return None
    have = get_prog(sid, 'sammeln')
    ges = erl = 0
    for k in d['kategorien']:
        if k.get('typ') == 'zaehler':
            continue
        for it in k['eintraege']:
            ges += 1
            erl += 1 if have.get(it['id']) else 0
    return {'erledigt': erl, 'gesamt': ges}


def summary(sid, s):
    pl = get_prog(sid, 'platin')
    out = {'id': sid, 'titel': s['titel'], 'kurztitel': s.get('kurztitel', s['titel']), 'genre': s.get('genre'), 'plattformen': s.get('plattformen', []),
           'theme': s.get('theme'), 'cover': cover_url(sid, 'haupt'),
           'versionen': [{**v, 'cover': cover_url(sid, v['id']), 'platin': bool(pl.get(v['id']))} for v in s.get('versionen', [])]}
    out['platin_anzahl'] = sum(v['platin'] for v in out['versionen'])
    # Fortschritt Gwint (Kartensammler) und Karte
    kf = CONTENT / sid / 'gwint' / 'karten.json'
    if kf.exists():
        karten = json.loads(kf.read_text('utf-8'))['karten']
        have = get_prog(sid, 'gwint')
        nrs = {k['karte_nr'] for k in karten if not k['dlc']}
        done = {k['karte_nr'] for k in karten if not k['dlc'] and have.get(k['id'])}
        out['gwint'] = {'gesammelt': len(done), 'gesamt': len(nrs)}
    mf = CONTENT / sid / 'karte' / 'karte_daten.json'
    if mf.exists():
        m = json.loads(mf.read_text('utf-8'))['marker']
        vis = get_prog(sid, 'karte')
        g = [x for x in m if x.get('gwint_relevant')]
        out['karte'] = {'gwint_besucht': sum(1 for x in g if vis.get(x['id'])), 'gwint_gesamt': len(g), 'besucht': len(vis)}
    t = trophaeen_stand(sid)
    if t:
        out['trophaeen'] = t
    c = sammeln_stand(sid)
    if c:
        out['sammeln'] = c
    if s.get('bildkarten'):
        out['bildkarten'] = [{**k, 'vorhanden': (KARTEN / sid / k['id'] / 'meta.json').exists()} for k in s['bildkarten']]
        pos = get_prog(sid, 'karte_pos')
        vis = get_prog(sid, 'karte')
        out['karte_bild'] = {'platziert': len(pos), 'besucht': len(vis)}
    return out


@app.get('/api/spiele')
def api_spiele():
    return [summary(k, v) for k, v in spiele().items()]


@app.get('/api/spiele/{sid}')
def api_spiel(sid: str):
    check_id(sid)
    s = spiele().get(sid)
    if not s:
        raise HTTPException(404, 'Spiel nicht gefunden')
    return {**s, **summary(sid, s)}


@app.get('/api/fortschritt/{sid}/{key}')
def prog_get(sid: str, key: str):
    return get_prog(check_id(sid), check_id(key))


@app.put('/api/fortschritt/{sid}/{key}')
async def prog_put(sid: str, key: str, request: Request):
    val = await request.json()
    if not isinstance(val, dict):
        raise HTTPException(400, 'Objekt erwartet')
    set_prog(check_id(sid), check_id(key), val)
    return {'ok': True}


@app.get('/cover/{sid}/{slot}')
def cover(sid: str, slot: str):
    p = cover_file(check_id(sid), check_id(slot))
    if not p:
        raise HTTPException(404)
    return FileResponse(p, headers={'Cache-Control': 'public, max-age=86400'})


@app.post('/api/cover/{sid}/{slot}')
async def cover_upload(sid: str, slot: str, datei: UploadFile = File(...)):
    save_cover(check_id(sid), check_id(slot), await datei.read())
    return {'ok': True, 'cover': cover_url(sid, slot)}


@app.post('/api/cover/{sid}/{slot}/url')
async def cover_from_url(sid: str, slot: str, request: Request):
    url = (await request.json()).get('url', '')
    save_cover(check_id(sid), check_id(slot), download(url))
    return {'ok': True, 'cover': cover_url(sid, slot)}


@app.delete('/api/cover/{sid}/{slot}')
def cover_delete(sid: str, slot: str):
    for e in ('jpg', 'png', 'webp'):
        (COVERS / check_id(sid) / f'{check_id(slot)}.{e}').unlink(missing_ok=True)
    return {'ok': True}


@app.post('/api/cover/{sid}/haupt/steam')
def cover_steam(sid: str):
    s = spiele().get(check_id(sid))
    appid = (s or {}).get('cover', {}).get('steam_appid')
    if not appid:
        raise HTTPException(400, 'Keine Steam-ID hinterlegt')
    if not steam_cover(sid, appid):
        raise HTTPException(502, 'Steam-Cover konnte nicht geladen werden (Internet?)')
    return {'ok': True, 'cover': cover_url(sid, 'haupt')}


@app.get('/api/igdb/suche')
def igdb_suche(q: str):
    q = q.replace('"', '')[:80]
    res = igdb('games', f'search "{q}"; fields name,first_release_date,cover.image_id,platforms.abbreviation,version_title,version_parent.name; limit 30;')
    out = []
    for g in res:
        if g.get('cover', {}).get('image_id'):
            iid = g['cover']['image_id']
            out.append({'name': g['name'], 'version': g.get('version_title') or '', 'plattformen': [p.get('abbreviation', '') for p in g.get('platforms', [])],
                        'jahr': time.strftime('%Y', time.gmtime(g['first_release_date'])) if g.get('first_release_date') else '',
                        'vorschau': f'https://images.igdb.com/igdb/image/upload/t_cover_big/{iid}.jpg',
                        'url': f'https://images.igdb.com/igdb/image/upload/t_original/{iid}.jpg'})
    return out


@app.get('/api/einstellungen')
def einst_get():
    s = settings()
    return {'igdb_client_id': s['igdb_client_id'], 'igdb_secret_gesetzt': bool(s['igdb_client_secret']),
            'update_repo': s['update_repo'], 'github_token_gesetzt': bool(s['github_token']),
            'psn_url': s['psn_url'], 'psn_key_gesetzt': bool(s['psn_key'])}


@app.put('/api/einstellungen')
async def einst_put(request: Request):
    j = await request.json()
    s = settings()
    for k in ('igdb_client_id', 'update_repo', 'psn_url'):
        if k in j:
            s[k] = str(j[k]).strip()
    if s['update_repo'] and not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', s['update_repo']):
        raise HTTPException(400, 'Repository bitte als „Besitzer/Name“ angeben')
    if s['psn_url'] and not re.fullmatch(r'https?://[^\s/]+(/[^\s]*)?', s['psn_url']):
        raise HTTPException(400, 'PSN-API-Adresse bitte als http://IP:Port angeben')
    for k in ('igdb_client_secret', 'github_token', 'psn_key'):
        if j.get(k):
            s[k] = str(j[k]).strip()
        if j.get(k + '_loeschen'):
            s[k] = ''
    SETTINGS.write_text(json.dumps(s, indent=1), 'utf-8')
    _igdb_token['t'] = None
    log.info('Einstellungen gespeichert')
    return {'ok': True}


# ---------- System & Update über GitHub ----------
GH_HOSTS = ('api.github.com', 'codeload.github.com', 'github.com', 'objects.githubusercontent.com', 'release-assets.githubusercontent.com')
IMAGE_VERSION = os.environ.get('GC_IMAGE_VERSION', '')
_upd = {'laeuft': False, 'phase': '', 'prozent': 0, 'meldung': '', 'fehler': '', 'fertig': False}


def vtuple(v):
    return tuple(int(x) for x in re.findall(r'\d+', v or '')[:3]) or (0,)


class _GhRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if urllib.parse.urlparse(newurl).hostname not in GH_HOSTS:
            raise urllib.error.HTTPError(newurl, code, 'Weiterleitung zu fremdem Host blockiert', headers, fp)
        r = super().redirect_request(req, fp, code, msg, headers, newurl)
        if r is not None and urllib.parse.urlparse(newurl).hostname != 'api.github.com':
            r.headers.pop('Authorization', None)   # Token nur an die API schicken
        return r


_gh_opener = urllib.request.build_opener(_GhRedirect)


def gh_open(url, timeout=30, accept='application/vnd.github+json'):
    if urllib.parse.urlparse(url).hostname not in GH_HOSTS or not url.startswith('https://'):
        raise HTTPException(400, 'Nur GitHub-Adressen erlaubt')
    h = {'User-Agent': 'GameCodex/' + VERSION, 'Accept': accept}
    tok = settings()['github_token']
    if tok:
        h['Authorization'] = 'Bearer ' + tok
    return _gh_opener.open(urllib.request.Request(url, headers=h), timeout=timeout)


def gh_latest():
    repo = settings()['update_repo'] or 'Dazy-Duke/GameCodex'
    base = f'https://api.github.com/repos/{repo}'
    try:
        with gh_open(base + '/releases/latest', 20) as r:
            j = json.loads(r.read())
        asset = next((a['browser_download_url'] for a in j.get('assets', []) if a['name'].lower().endswith('.zip')), None)
        return {'version': j['tag_name'].lstrip('vV'), 'tag': j['tag_name'], 'notizen': j.get('body') or '', 'datum': j.get('published_at'),
                'paket': asset or j['zipball_url'], 'quelle': f'Release {j["tag_name"]}', 'repo': repo}
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
    with gh_open(base + '/tags?per_page=50', 20) as r:
        tags = [t for t in json.loads(r.read()) if re.match(r'^v?\d+\.\d+', t['name'])]
    if not tags:
        raise HTTPException(404, f'Im Repository {repo} gibt es noch kein Release und keinen Versions-Tag')
    t = max(tags, key=lambda t: vtuple(t['name']))
    return {'version': t['name'].lstrip('vV'), 'tag': t['name'], 'notizen': '', 'datum': None, 'paket': t['zipball_url'], 'quelle': f'Tag {t["name"]}', 'repo': repo}


def system_info():
    alt = UPD.parent / 'app_alt' / 'VERSION'
    return {'version': VERSION, 'image_version': IMAGE_VERSION or VERSION,
            'quelle': 'Update (appdata)' if str(APP).startswith(str(DATA)) else 'Container-Image',
            'vorherige': alt.read_text().strip() if alt.exists() else None}


@app.get('/api/system')
def api_system():
    return system_info()


@app.get('/api/update')
def update_check():
    try:
        n = gh_latest()
    except HTTPException as e:
        return {'aktuell': VERSION, 'neu': None, 'hinweis': e.detail, **system_info()}
    except urllib.error.HTTPError as e:
        hint = 'Repository nicht gefunden oder privat – bei privatem Repo in den Einstellungen ein GitHub-Token eintragen.' if e.code in (401, 403, 404) else str(e)
        log.warning('Update-Prüfung: HTTP %s', e.code)
        return {'aktuell': VERSION, 'neu': None, 'hinweis': hint, **system_info()}
    except Exception as e:
        log.warning('Update-Prüfung fehlgeschlagen: %s', e)
        return {'aktuell': VERSION, 'neu': None, 'hinweis': f'GitHub nicht erreichbar: {e}', **system_info()}
    return {'aktuell': VERSION, 'neu': n['version'], 'update': vtuple(n['version']) > vtuple(VERSION), 'notizen': n['notizen'][:6000],
            'datum': n['datum'], 'release': n['quelle'], 'repo': n['repo'], **system_info()}


def _restart(delay=2.0):
    def go():
        time.sleep(delay)
        log.info('Neustart des Containers …')
        logging.shutdown()
        os._exit(0)          # Docker startet den Container neu (--restart unless-stopped)
    threading.Thread(target=go, daemon=True).start()


def _safe_extract(z, dest):
    dest = dest.resolve()
    for m in z.infolist():
        target = (dest / m.filename).resolve()
        if not str(target).startswith(str(dest) + os.sep) and target != dest:
            raise ValueError('Ungültiger Pfad im Paket: ' + m.filename)
    z.extractall(dest)


def _install_job():
    st = _upd
    try:
        st.update(phase='pruefen', prozent=2, meldung='Suche neueste Version …', fehler='', fertig=False)
        n = gh_latest()
        if vtuple(n['version']) <= vtuple(VERSION) and not st.get('erzwingen'):
            raise RuntimeError(f'Version {n["version"]} ist nicht neuer als {VERSION}')
        if UPD.exists():
            shutil.rmtree(UPD)
        UPD.mkdir(parents=True)
        st.update(phase='laden', prozent=5, meldung=f'Lade GameCodex {n["version"]} von GitHub …')
        pkg = UPD / 'paket.zip'
        with gh_open(n['paket'], 120, accept='*/*') as r, open(pkg, 'wb') as f:
            total = int(r.headers.get('Content-Length') or 0)
            done = 0
            while True:
                b = r.read(1 << 20)
                if not b:
                    break
                f.write(b)
                done += len(b)
                if done > 2_000_000_000:
                    raise RuntimeError('Paket zu groß')
                st['prozent'] = 5 + int(70 * done / total) if total else min(70, 5 + done // 4_000_000)
                st['meldung'] = f'Lade … {done / 1e6:.0f} MB' + (f' von {total / 1e6:.0f} MB' if total else '')
        st.update(phase='entpacken', prozent=78, meldung='Entpacke …')
        neu = UPD / 'neu'
        with zipfile.ZipFile(pkg) as z:
            _safe_extract(z, neu)
        roots = [p.parent.parent for p in neu.rglob('app/main.py') if (p.parent.parent / 'VERSION').exists()]
        if not roots:
            raise RuntimeError('Paket enthält keine GameCodex-Anwendung (app/main.py + VERSION)')
        root = min(roots, key=lambda p: len(p.parts))
        pv = (root / 'VERSION').read_text().strip()
        py_compile.compile(str(root / 'app' / 'main.py'), doraise=True, cfile=str(UPD / 'pruef.pyc'))
        if not (root / 'content').is_dir():
            raise RuntimeError('Paket enthält keinen Inhaltsordner (content)')
        st.update(phase='installieren', prozent=92, meldung=f'Installiere {pv} …')
        ziel, alt = DATA / 'app', DATA / 'app_alt'
        if alt.exists():
            shutil.rmtree(alt)
        if ziel.exists():
            ziel.rename(alt)
        shutil.move(str(root), str(ziel))
        shutil.rmtree(UPD, ignore_errors=True)
        log.info('Update auf %s installiert (vorher %s)', pv, VERSION)
        st.update(phase='neustart', prozent=100, meldung=f'Version {pv} installiert – GameCodex startet neu …', fertig=True, neu=pv)
        _restart()
    except Exception as e:
        log.exception('Update fehlgeschlagen')
        shutil.rmtree(UPD, ignore_errors=True)
        st.update(phase='fehler', fehler=str(getattr(e, 'detail', e)), meldung='Update fehlgeschlagen')
    finally:
        st['laeuft'] = False


@app.post('/api/update/installieren')
async def update_install(request: Request):
    if _upd['laeuft']:
        raise HTTPException(409, 'Update läuft bereits')
    try:
        j = await request.json()
    except Exception:
        j = {}
    _upd.update(laeuft=True, erzwingen=bool(j.get('erzwingen')), fertig=False, fehler='', prozent=0)
    threading.Thread(target=_install_job, daemon=True).start()
    return {'ok': True}


@app.get('/api/update/status')
def update_status():
    return {k: v for k, v in _upd.items() if k != 'erzwingen'}


@app.post('/api/update/zuruecksetzen')
async def update_reset(request: Request):
    """ziel=image: appdata-Update verwerfen (Version aus dem Container-Image) · ziel=vorherige: vorige Version wiederherstellen"""
    ziel = (await request.json()).get('ziel')
    a, alt = DATA / 'app', DATA / 'app_alt'
    if ziel == 'vorherige':
        if not alt.exists():
            raise HTTPException(400, 'Keine vorherige Version vorhanden')
        tmp = DATA / 'app_tmp'
        if a.exists():
            a.rename(tmp)
        alt.rename(a)
        if tmp.exists():
            tmp.rename(alt)
    elif ziel == 'image':
        if a.exists():
            if alt.exists():
                shutil.rmtree(alt)
            a.rename(alt)
    else:
        raise HTTPException(400, 'Unbekanntes Ziel')
    log.info('Versionswechsel: %s', ziel)
    _restart()
    return {'ok': True}


@app.post('/api/neustart')
def neustart():
    _restart(1.0)
    return {'ok': True}


# ---------- Anbindung PSN API (Saschas PSN-Trophy-Dashboard, Teil 1) ----------
def psn_get(path, timeout=20):
    s = settings()
    base = (s['psn_url'] or '').rstrip('/')
    if not base:
        raise HTTPException(400, 'PSN API nicht eingerichtet (Hub → Einstellungen)')
    h = {'User-Agent': 'GameCodex/' + VERSION, 'Accept': 'application/json'}
    if s['psn_key']:
        h['X-API-Key'] = s['psn_key']
    try:
        with urllib.request.urlopen(urllib.request.Request(base + path, headers=h), timeout=timeout) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise HTTPException(502, f'PSN API antwortet mit HTTP {e.code}')
    except Exception as e:
        raise HTTPException(502, f'PSN API nicht erreichbar: {e}')


PSN_ICONS = DATA / 'psn_icons'
PSN_TYP = {'platin': 'platinum', 'gold': 'gold', 'silber': 'silver', 'bronze': 'bronze'}


@app.get('/psn-icon/{stufe}')
def psn_icon(stufe: str, groesse: int = 128):
    """Offizielle Trophäensymbole aus der eigenen PSN API – einmal geladen, dann aus appdata."""
    typ = PSN_TYP.get(stufe, stufe if stufe in PSN_TYP.values() else None)
    if not typ:
        raise HTTPException(404)
    groesse = min((32, 64, 128, 256), key=lambda g: abs(g - groesse))
    f = PSN_ICONS / f'{typ}_{groesse}.png'
    if not f.exists():
        s = settings()
        base = (s['psn_url'] or '').rstrip('/')
        if not base:
            raise HTTPException(404, 'PSN API nicht eingerichtet')
        h = {'User-Agent': 'GameCodex/' + VERSION}
        if s['psn_key']:
            h['X-API-Key'] = s['psn_key']
        try:
            with urllib.request.urlopen(urllib.request.Request(f'{base}/assets/trophies/{typ}_{groesse}.png', headers=h), timeout=10) as r:
                data = r.read(2_000_000)
        except Exception as e:
            log.warning('Trophäensymbol %s nicht ladbar: %s', typ, e)
            raise HTTPException(404, 'Symbol nicht verfügbar')
        if data[:8] != b'\x89PNG\r\n\x1a\n':
            raise HTTPException(404, 'Kein PNG')
        PSN_ICONS.mkdir(parents=True, exist_ok=True)
        f.write_bytes(data)
        log.info('Trophäensymbol %s (%d px) aus der PSN API übernommen', typ, groesse)
    return FileResponse(f, media_type='image/png', headers={'Cache-Control': 'public, max-age=604800'})


BILDCACHE = DATA / 'bildcache'
BILD_HOSTS = {'bg3.wiki', 'media.gtanet.com'}
_BILD_TYPEN = {b'\x89PNG': 'image/png', b'RIFF': 'image/webp', b'\xff\xd8\xff': 'image/jpeg', b'GIF8': 'image/gif'}


@app.get('/bildcache')
def bildcache(u: str):
    """Bilder aus erlaubten Wikis (z. B. bg3.wiki) – einmal geladen, dann dauerhaft aus appdata."""
    p = urllib.parse.urlparse(u)
    if p.scheme != 'https' or p.hostname not in BILD_HOSTS or not ('/w/images/' in p.path or p.hostname == 'media.gtanet.com'):
        raise HTTPException(400, 'Quelle nicht erlaubt')
    import hashlib
    f = BILDCACHE / (hashlib.sha1(u.encode()).hexdigest() + '.bin')
    if not f.exists():
        try:
            ziel = urllib.parse.urlunparse(p._replace(path=urllib.parse.quote(urllib.parse.unquote(p.path), safe="/+()'!,:;@~-_.")))
            req = urllib.request.Request(ziel, headers={'User-Agent': 'GameCodex/' + VERSION + ' (privater Bildcache)'})
            with urllib.request.urlopen(req, timeout=15) as r:
                data = r.read(8_000_000)
        except Exception as e:
            log.warning('Bild nicht ladbar: %s (%s)', u, e)
            raise HTTPException(404, 'Bild nicht verfügbar')
        if not any(data.startswith(k) for k in _BILD_TYPEN):
            raise HTTPException(404, 'Kein Bild')
        BILDCACHE.mkdir(parents=True, exist_ok=True)
        f.write_bytes(data)
    data = f.read_bytes()[:12]
    typ = next((t for k, t in _BILD_TYPEN.items() if data.startswith(k)), 'application/octet-stream')
    return FileResponse(f, media_type=typ, headers={'Cache-Control': 'public, max-age=2592000'})


@app.post('/api/psn/symbole/neu')
def psn_icons_reset():
    shutil.rmtree(PSN_ICONS, ignore_errors=True)
    return {'ok': True}


@app.get('/api/psn/status')
def psn_status():
    h = psn_get('/api/health', 6)
    try:
        p = psn_get('/api/profile', 8)
    except HTTPException:
        p = {}
    return {'ok': True, 'version': h.get('version'), 'profil': {k: p.get(k) for k in ('online_id', 'avatar', 'level', 'about_me') if k in p}}


@app.get('/api/psn/titel')
def psn_titel(q: str = ''):
    q = q.strip()[:60]
    j = psn_get('/api/titles?limit=60&sort=name&order=asc' + ('&q=' + urllib.parse.quote(q) if q else ''))
    return [{'npcid': t['np_communication_id'], 'name': t['name'], 'plattformen': t.get('platforms') or [], 'icon': t.get('icon'),
             'fortschritt': t.get('progress'), 'platin': t.get('platinum_earned'), 'definiert': t.get('defined'), 'erhalten': t.get('earned')}
            for t in j.get('items', [])]


@app.get('/api/psn/titel/{npcid}')
def psn_titel_detail(npcid: str):
    if not re.fullmatch(r'[A-Z0-9_]{6,24}', npcid):
        raise HTTPException(400, 'Ungültige Trophäenlisten-ID')
    return psn_get('/api/titles/' + npcid)


# ---------- Eigene Videos zu Trophäen ----------
VIDEO_EXT = ('mp4', 'webm', 'mov', 'm4v', 'mkv')
VIDEO_MIME = {'mp4': 'video/mp4', 'm4v': 'video/mp4', 'webm': 'video/webm', 'mov': 'video/quicktime', 'mkv': 'video/x-matroska'}


def video_file(sid, tid):
    for e in VIDEO_EXT:
        p = VIDEOS / sid / f'{tid}.{e}'
        if p.exists():
            return p
    return None


@app.get('/api/videos/{sid}')
def videos_list(sid: str):
    d = VIDEOS / check_id(sid)
    out = {}
    if d.exists():
        for p in d.iterdir():
            if p.suffix[1:].lower() in VIDEO_EXT and not p.name.startswith('.'):
                out[p.stem] = {'datei': p.name, 'groesse': p.stat().st_size, 'stand': int(p.stat().st_mtime)}
    return out


@app.post('/api/video/{sid}/{tid}')
async def video_upload(sid: str, tid: str, datei: UploadFile = File(...)):
    check_id(sid), check_id(tid)
    ext = (datei.filename or '').rsplit('.', 1)[-1].lower()
    if ext not in VIDEO_EXT:
        raise HTTPException(400, 'Erlaubt sind MP4, WebM, MOV, M4V oder MKV')
    d = VIDEOS / sid
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / f'.{tid}.upload'
    size = 0
    with open(tmp, 'wb') as f:
        while True:
            b = await datei.read(4 << 20)
            if not b:
                break
            size += len(b)
            if size > 8_000_000_000:
                f.close(); tmp.unlink(missing_ok=True)
                raise HTTPException(400, 'Video zu groß (max. 8 GB)')
            f.write(b)
    head = tmp.open('rb').read(16)
    if not (head[4:8] in (b'ftyp', b'moov', b'wide', b'mdat', b'free', b'skip') or head[:4] == b'\x1aE\xdf\xa3'):
        tmp.unlink(missing_ok=True)
        raise HTTPException(400, 'Datei ist kein unterstütztes Video')
    for e in VIDEO_EXT:
        (d / f'{tid}.{e}').unlink(missing_ok=True)
    tmp.rename(d / f'{tid}.{ext}')
    log.info('Video gespeichert: %s/%s.%s (%.1f MB)', sid, tid, ext, size / 1e6)
    return {'ok': True, 'groesse': size}


@app.get('/video/{sid}/{tid}')
def video_get(sid: str, tid: str):
    p = video_file(check_id(sid), check_id(tid))
    if not p:
        raise HTTPException(404)
    return FileResponse(p, media_type=VIDEO_MIME.get(p.suffix[1:].lower(), 'application/octet-stream'))


@app.delete('/api/video/{sid}/{tid}')
def video_delete(sid: str, tid: str):
    p = video_file(check_id(sid), check_id(tid))
    if p:
        p.unlink()
        log.info('Video gelöscht: %s/%s', sid, tid)
    return {'ok': True}


# ---------- Eigene Kartenbilder (z. B. Gothic) → Kachelpyramide ----------
TILE = 256
_tiling = {}
_tile_lock = threading.Lock()  # immer nur eine Karte gleichzeitig kacheln (Arbeitsspeicher)


def build_tiles(sid, kid, data, quelle='standard', std_kennung=None):
    with _tile_lock:
        _build_tiles(sid, kid, data, quelle, std_kennung)


def _build_tiles(sid, kid, data, quelle, std_kennung):
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = 400_000_000
    key = f'{sid}/{kid}'
    _tiling[key] = {'laeuft': True, 'prozent': 0, 'fehler': ''}
    try:
        im = Image.open(io.BytesIO(data))
        im.load()
        del data
        # RGB statt RGBA spart bei sehr großen Karten (16K) mehrere hundert MB Arbeitsspeicher
        im = im.convert('RGB') if im.mode != 'RGB' else im
        W, H = im.size
        if W < 256 or H < 256:
            raise ValueError('Bild zu klein (mind. 256 × 256 Pixel)')
        maxz = max(0, math.ceil(math.log2(max(W, H) / TILE)))
        base = KARTEN / sid / kid
        tmp = KARTEN / sid / (kid + '.neu')
        shutil.rmtree(tmp, ignore_errors=True)
        (tmp / 'kacheln').mkdir(parents=True)
        total = sum(math.ceil(W * 2 ** (z - maxz) / TILE) * math.ceil(H * 2 ** (z - maxz) / TILE) for z in range(maxz + 1))
        done = 0
        lvl = im
        # von der größten Stufe abwärts, jede Stufe aus der vorherigen verkleinert
        for z in range(maxz, -1, -1):
            f = 2 ** (z - maxz)
            w, h = max(1, round(W * f)), max(1, round(H * f))
            if lvl.size != (w, h):
                lvl = lvl.resize((w, h), Image.LANCZOS)
            for x in range(math.ceil(w / TILE)):
                for y in range(math.ceil(h / TILE)):
                    t = lvl.crop((x * TILE, y * TILE, min(w, (x + 1) * TILE), min(h, (y + 1) * TILE)))
                    if t.size != (TILE, TILE):
                        c = Image.new('RGBA', (TILE, TILE), (0, 0, 0, 0))
                        c.paste(t, (0, 0))
                        t = c
                    d = tmp / 'kacheln' / str(z) / str(x)
                    d.mkdir(parents=True, exist_ok=True)
                    t.save(d / f'{y}.webp', quality=88, method=4)
                    done += 1
                    _tiling[key]['prozent'] = int(100 * done / total)
            if z == maxz:
                im = None
        meta = {'breite': W, 'hoehe': H, 'maxzoom': maxz, 'kachel': TILE, 'stand': int(time.time()), 'quelle': quelle}
        if std_kennung:
            meta['std'] = std_kennung
        (tmp / 'meta.json').write_text(json.dumps(meta), 'utf-8')
        shutil.rmtree(base, ignore_errors=True)
        tmp.rename(base)
        log.info('Kartenbild %s: %d×%d px, %d Zoomstufen', key, W, H, maxz + 1)
        _tiling[key] = {'laeuft': False, 'prozent': 100, 'fehler': ''}
    except Exception as e:
        log.exception('Kartenbild %s fehlgeschlagen', key)
        shutil.rmtree(KARTEN / sid / (kid + '.neu'), ignore_errors=True)
        _tiling[key] = {'laeuft': False, 'prozent': 0, 'fehler': str(e)}


def standard_kartenbild(sid, kid):
    """Mitgeliefertes Kartenbild (content/<spiel>/karten/<karte>.jpg), auch aus dem Image-Inhalt."""
    for base in (CONTENT, Path(os.environ.get('GC_CONTENT_FALLBACK') or CONTENT)):
        for ext in ('jpg', 'png', 'webp'):
            p = base / sid / 'karten' / f'{kid}.{ext}'
            if p.exists():
                return p
    return None


@app.get('/api/bildkarte/{sid}/{kid}')
def bildkarte_meta(sid: str, kid: str):
    m = KARTEN / check_id(sid) / check_id(kid) / 'meta.json'
    key = f'{sid}/{kid}'
    st = _tiling.get(key, {})
    std = standard_kartenbild(sid, kid)
    meta = json.loads(m.read_text()) if m.exists() else None
    kennung = f'{std.stat().st_size}' if std else None
    # neu kacheln, wenn noch keine Kacheln da sind oder ein Update ein neues mitgeliefertes Bild gebracht hat
    veraltet = meta is not None and meta.get('quelle') == 'standard' and std and meta.get('std') != kennung
    if (not m.exists() or veraltet) and std and not st.get('laeuft') and not st.get('fehler'):
        _tiling[key] = st = {'laeuft': True, 'prozent': 0, 'fehler': ''}
        log.info('Erzeuge Kacheln aus mitgeliefertem Kartenbild %s (%s)', std.name, 'neues Bild' if veraltet else 'erstmalig')
        threading.Thread(target=build_tiles, args=(sid, kid, std.read_bytes(), 'standard', kennung), daemon=True).start()
    if meta is not None:
        meta.setdefault('quelle', 'eigenes')
    return {'meta': meta, 'status': st, 'standard_vorhanden': bool(std)}


@app.post('/api/bildkarte/{sid}/{kid}')
async def bildkarte_upload(sid: str, kid: str, datei: UploadFile = File(...)):
    check_id(sid), check_id(kid)
    if _tiling.get(f'{sid}/{kid}', {}).get('laeuft'):
        raise HTTPException(409, 'Karte wird gerade verarbeitet')
    data = await datei.read()
    if len(data) > 150_000_000:
        raise HTTPException(400, 'Bild zu groß (max. 150 MB)')
    if not sniff(data):
        raise HTTPException(400, 'Nur JPG, PNG oder WebP erlaubt')
    _tiling[f'{sid}/{kid}'] = {'laeuft': True, 'prozent': 0, 'fehler': ''}
    threading.Thread(target=build_tiles, args=(sid, kid, data, 'eigenes'), daemon=True).start()
    return {'ok': True}


@app.delete('/api/bildkarte/{sid}/{kid}')
def bildkarte_delete(sid: str, kid: str):
    shutil.rmtree(KARTEN / check_id(sid) / check_id(kid), ignore_errors=True)
    _tiling.pop(f'{sid}/{kid}', None)
    return {'ok': True}


@app.get('/api/logs')
def logs():
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in sorted(LOGS.glob('gamecodex.log*')):
            z.write(f, f.name)
        z.writestr('info.txt', f'GameCodex {VERSION}\nQuelle: {system_info()}\nErstellt: {time.strftime("%Y-%m-%d %H:%M:%S")}\nSpiele: {", ".join(spiele())}\n')
    return Response(buf.getvalue(), media_type='application/zip', headers={'Content-Disposition': f'attachment; filename="GameCodex_Logs_{time.strftime("%Y%m%d_%H%M")}.zip"'})


@app.get('/api/sicherung')
def backup():
    with _lock, db() as c:
        rows = c.execute('SELECT spiel, schluessel, wert, geaendert FROM fortschritt').fetchall()
    data = {'app': 'GameCodex', 'version': VERSION, 'erstellt': time.strftime('%Y-%m-%dT%H:%M:%S'),
            'fortschritt': [{'spiel': a, 'schluessel': b, 'wert': json.loads(c_), 'geaendert': d} for a, b, c_, d in rows]}
    return Response(json.dumps(data, ensure_ascii=False, indent=1), media_type='application/json',
                    headers={'Content-Disposition': f'attachment; filename="GameCodex_Sicherung_{time.strftime("%Y%m%d_%H%M")}.json"'})


@app.post('/api/sicherung')
async def restore(datei: UploadFile = File(...)):
    try:
        j = json.loads(await datei.read())
        assert j.get('app') == 'GameCodex'
        for r in j['fortschritt']:
            set_prog(check_id(r['spiel']), check_id(r['schluessel']), r['wert'])
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(400, 'Keine gültige GameCodex-Sicherung')
    log.info('Sicherung eingespielt (%d Einträge)', len(j['fortschritt']))
    return {'ok': True, 'eintraege': len(j['fortschritt'])}


# ---------- statische Dateien ----------
_inhalt = StaticFiles(directory=CONTENT)
_fb = os.environ.get('GC_CONTENT_FALLBACK')
if _fb and Path(_fb).is_dir() and Path(_fb).resolve() != CONTENT.resolve():
    _inhalt.all_directories.append(_fb)   # Bilder/Kacheln aus dem Container-Image (nicht im GitHub-Repo)
app.mount('/inhalt', _inhalt, name='inhalt')
app.mount('/karten', StaticFiles(directory=KARTEN), name='karten')
app.mount('/spiel', StaticFiles(directory=APP / 'static' / 'spiele', html=True), name='spiel')
app.mount('/shared', StaticFiles(directory=APP / 'static' / 'shared'), name='shared')
app.mount('/', StaticFiles(directory=APP / 'static' / 'hub', html=True), name='hub')
