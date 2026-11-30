# GameCodex – Companion-App für Unraid

<img src="unraid/GameCodex-icon.png" width="120" align="right" alt="GameCodex">

Trophäenleitfäden, interaktive Karten und Sammel-Checklisten – im Browser, als Docker-Container auf Unraid.
Der Hub hat ein modernes Design, jedes Spielmodul sein eigenes Theme. Der Fortschritt liegt auf dem Server (appdata).

| Spiel | Module |
|---|---|
| **The Witcher 3: Wild Hunt** | Infoseite mit 6 Versionen (PS4, GOTY, Complete Edition US, PS5, Xbox One, Xbox Series X\|S) · Gwint-Karten (alle Motive, jede Kopie) · Interaktive Originalkarte · Trophäenleitfaden (79 Trophäen) |
| **Gothic 1 Remake** | Infoseite (PS5, Xbox Series X\|S) · Trophäenleitfaden mit Roadmap (41 Trophäen) · Sammelobjekte (Karten, Fokussteine, Bestiarium, Chromanin, Verwandlungen, Syra, Lektionen, Zähler) · Interaktive Karte auf Basis deines Kartenbilds |

## Installation (einmalig vom isos-Share)
1. Ordner `GameCodex` aus der Release-ZIP nach `\\TOWER\isos\GameCodex` kopieren.
2. Im Unraid-Terminal: `bash /mnt/user/isos/GameCodex/install.sh`
   (anderer Port: `PORT=8800 bash /mnt/user/isos/GameCodex/install.sh`)
3. Fertig: `http://<server-ip>:8765/` – der Container erscheint im Docker-Tab mit Icon und WebUI-Link.

Das Skript baut das Image, legt `/mnt/user/appdata/gamecodex` an (nobody:users), installiert Vorlage und Icon
auf dem USB-Stick und startet den Container mit `--restart unless-stopped`. Auf dem isos-Share wird nichts gespeichert –
der Ordner kann danach gelöscht werden.

## Updates über GitHub
Im Hub unten auf **Updates** (oder auf den Hinweis „Update verfügbar“): GameCodex fragt das neueste Release von
`Dazy-Duke/GameCodex` ab, zeigt die Änderungen, lädt das Paket nach `appdata/gamecodex/app` und startet den
Container neu. Die vorherige Version bleibt als `app_alt` erhalten und lässt sich im selben Dialog zurückholen;
„Image-Version nutzen“ verwirft das Update.

* Ein neues Release entsteht automatisch, sobald die Datei `VERSION` auf `main` geändert wird (GitHub Actions, siehe `.github/workflows/release.yml`).
* Die großen Bilddateien (Gwint-Karten, Witcher-3-Kartenkacheln) liegen **nicht** im Repository, sondern nur im Container-Image
  aus der Release-ZIP. Updates aus GitHub nutzen diese Bilder automatisch weiter.
* Ändern sich die Python-Pakete, installiert der Container sie beim Neustart nach `appdata/gamecodex/pylibs`.
* Privates Repository? Dann unter **Einstellungen → Updates** ein GitHub-Token (nur Leserechte) eintragen.

## Anbindung an die PSN API
Unter **Einstellungen → PSN API** die Adresse deines PSN-Trophy-Containers eintragen (z. B. `http://192.168.1.10:8484`)
und „Verbindung testen“. Im Trophäenleitfaden je Version „Mit PSN-Liste verknüpfen“ wählen – danach kommen offizielle
Namen, Texte, Symbole, Seltenheit und Erhalten-Datum direkt aus deiner API, erhaltene Trophäen sind automatisch abgehakt.
Xbox-Versionen hakst du manuell ab (Gamerscore-Anzeige).

## Gothic: Kartenbild
Die Gothic-Karte arbeitet mit einem eigenen Bild der Spielkarte (z. B. PS5-Screenshot der Karte der Kolonie in 4K).
Bild hochladen → GameCodex erzeugt eine stufenlos zoombare Kachelkarte. Danach Einträge in der Liste anklicken und
auf der Karte platzieren; Positionen bleiben auch beim Ersetzen des Bildes erhalten. Eigene Marker sind möglich.

## Cover
* **Hauptcover:** wird beim ersten Start automatisch von Steam geladen.
* **Versions-Cover:** im Spiel bei der Version „Cover festlegen“ – IGDB-Suche (Client-ID/Secret von dev.twitch.tv
  unter Einstellungen) oder eigenes Bild.

## Daten in appdata
| Pfad | Inhalt |
|---|---|
| `gamecodex.db` | Fortschritt (Platin, Trophäen, Sammelobjekte, Gwint, Kartenpositionen, PSN-Verknüpfung) |
| `covers/` | Haupt- und Versionscover |
| `karten/` | Hochgeladene Kartenbilder und erzeugte Kacheln |
| `app/`, `app_alt/`, `pylibs/` | Per Update installierte Version, Vorversion, zusätzliche Python-Pakete |
| `einstellungen.json` | IGDB, PSN API, Update-Repository/Token |
| `logs/` | Protokolle (im Hub unter „Logs“ als ZIP) |

Sicherung: im Hub unten „Sicherung“ (JSON) bzw. Einstellungen → „Sicherung einspielen“.

## Technik
Python 3.12 · FastAPI · SQLite · Pillow · Leaflet · Benutzer 99:100 · Port 8765 · Healthcheck `/api/health`.
Werkzeuge zum Erzeugen der Inhalte liegen unter `tools/`.

Copyright (c) 2026 by: Sascha Pick · Spielgrafiken und Marken © der jeweiligen Rechteinhaber (CD PROJEKT RED, THQ Nordic,
Sony Interactive Entertainment, Microsoft) – nur private Nutzung. Schriften unter SIL Open Font License.
