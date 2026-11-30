#!/bin/sh
# GameCodex – Startskript im Container (Copyright (c) 2026 by: Sascha Pick)
# Nutzt ein per Update installiertes Paket aus appdata (/data/app), wenn es neuer ist als das Image.
IMG=/app
BASE=$IMG
export GC_IMAGE_VERSION="$(cat $IMG/VERSION)"
if [ -f /data/app/VERSION ] && [ -f /data/app/app/main.py ]; then
  if python3 -c "import re,sys;v=lambda p:tuple(int(x) for x in re.findall(r'\d+',open(p).read())[:3]);sys.exit(0 if v('/data/app/VERSION')>v('$IMG/VERSION') else 1)"; then
    BASE=/data/app
  else
    echo "GameCodex: Image ($GC_IMAGE_VERSION) ist aktueller als das Update in appdata – nutze Image."
  fi
fi
if [ "$BASE" = /data/app ] && ! cmp -s /data/app/requirements.txt $IMG/requirements.txt; then
  H="$(md5sum /data/app/requirements.txt | cut -d' ' -f1)"
  if [ "$(cat /data/pylibs/.hash 2>/dev/null)" != "$H" ]; then
    echo "GameCodex: installiere geänderte Python-Pakete nach /data/pylibs …"
    rm -rf /data/pylibs && pip install --no-cache-dir --disable-pip-version-check --target /data/pylibs -r /data/app/requirements.txt && echo "$H" > /data/pylibs/.hash
  fi
  export PYTHONPATH=/data/pylibs
fi
mkdir -p /data/tmp && export TMPDIR=/data/tmp
export GC_CONTENT=$BASE/content
[ "$BASE" != "$IMG" ] && export GC_CONTENT_FALLBACK=$IMG/content
cd $BASE
echo "GameCodex $(cat $BASE/VERSION) startet aus $BASE"
exec python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8765 --proxy-headers --forwarded-allow-ips='*'
