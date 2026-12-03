# Fallout: New Vegas – Kartenkacheln (wand.com „Mojave Wasteland“) herunterladen und als ZIP packen
# Aufruf (PowerShell):  powershell -ExecutionPolicy Bypass -File .\fnv_kacheln.ps1          (Zoom 6 = 16.384 px)
#                       powershell -ExecutionPolicy Bypass -File .\fnv_kacheln.ps1 -Zoom 5 (Zoom 5 =  8.192 px)
# Ergebnis: FNV-Kacheln.zip auf dem Desktop – bitte im Chat hochladen.
# Copyright (c) 2026 by: Sascha Pick
param([int]$Zoom = 6)

$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$basis  = 'https://storage-cdn.wemod.com/maps/93b8289c-e839-46c3-87c1-7b8670ad16e5/tiles'
$ziel   = Join-Path $env:TEMP "FNV-Kacheln"
$zip    = Join-Path ([Environment]::GetFolderPath('Desktop')) 'FNV-Kacheln.zip'
$n      = [math]::Pow(2, $Zoom)
$gesamt = $n * $n
if (Test-Path $ziel) { Remove-Item $ziel -Recurse -Force }
New-Item -ItemType Directory -Path $ziel | Out-Null

$wc = New-Object System.Net.WebClient
$wc.Headers.Add('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)')
$wc.Headers.Add('Referer', 'https://wand.com/')
$ok = 0; $fehlt = 0; $i = 0
for ($r = 0; $r -lt $n; $r++) {
    for ($c = 0; $c -lt $n; $c++) {
        $i++
        $url  = "$basis/$Zoom/$r/$c.webp"
        $datei = Join-Path $ziel ("{0}_{1}_{2}.webp" -f $Zoom, $r, $c)
        $versuch = 0
        while ($true) {
            try { $wc.DownloadFile($url, $datei); $ok++; break }
            catch {
                $versuch++
                if ($versuch -ge 3) { $fehlt++; break }
                Start-Sleep -Milliseconds 500
            }
        }
        if ($i % 64 -eq 0) { Write-Progress -Activity "Kacheln Zoom $Zoom" -Status "$i / $gesamt (fehlend: $fehlt)" -PercentComplete ($i * 100 / $gesamt) }
    }
}
Write-Progress -Activity "Kacheln Zoom $Zoom" -Completed
if (Test-Path $zip) { Remove-Item $zip -Force }
Compress-Archive -Path (Join-Path $ziel '*') -DestinationPath $zip
Remove-Item $ziel -Recurse -Force
Write-Host "Fertig: $ok Kacheln geladen, $fehlt fehlend (leere Randkacheln sind normal)."
Write-Host "ZIP: $zip  – bitte im Chat hochladen."
