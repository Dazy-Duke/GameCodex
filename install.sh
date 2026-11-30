#!/bin/bash
# GameCodex – Installation/Update auf Unraid
# Aufruf im Unraid-Terminal:  bash /mnt/user/isos/GameCodex/install.sh
# Der isos-Share dient nur zum Starten der Installation – alle Daten liegen in appdata.
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NAME="GameCodex"
VER="$(cat "$DIR/VERSION")"
PORT="${PORT:-8765}"
APPDATA="${APPDATA:-/mnt/user/appdata/gamecodex}"
ICON_BOOT="/boot/config/plugins/dockerMan/images/GameCodex-icon.png"
TPL="/boot/config/plugins/dockerMan/templates-user/my-GameCodex.xml"

echo "==> GameCodex $VER wird gebaut …"
docker build -t "gamecodex:$VER" -t gamecodex:latest "$DIR"

echo "==> appdata vorbereiten: $APPDATA"
mkdir -p "$APPDATA"
chown -R 99:100 "$APPDATA"

echo "==> Unraid-Vorlage und Icon"
mkdir -p "$(dirname "$ICON_BOOT")" "$(dirname "$TPL")" /var/lib/docker/unraid/images 2>/dev/null || true
cp "$DIR/unraid/GameCodex-icon.png" "$ICON_BOOT"
cp "$DIR/unraid/GameCodex-icon.png" /var/lib/docker/unraid/images/GameCodex-icon.png 2>/dev/null || true
sed -e "s#>8765</Config>#>$PORT</Config>#" -e "s#>/mnt/user/appdata/gamecodex</Config>#>$APPDATA</Config>#" "$DIR/unraid/my-GameCodex.xml" > "$TPL"

echo "==> Container (neu) starten"
docker rm -f "$NAME" >/dev/null 2>&1 || true
docker run -d --name "$NAME" --restart unless-stopped \
  -p "$PORT:8765" -v "$APPDATA:/data" -e TZ=Europe/Berlin \
  --label net.unraid.docker.managed=dockerman \
  --label "net.unraid.docker.webui=http://[IP]:[PORT:$PORT]/" \
  --label "net.unraid.docker.icon=$ICON_BOOT" \
  "gamecodex:latest" >/dev/null

IP="$(hostname -I 2>/dev/null | awk '{print $1}')"
echo
echo "Fertig! GameCodex $VER läuft:  http://${IP:-<server-ip>}:$PORT/"
echo "Daten: $APPDATA   ·   Logs: $APPDATA/logs"
