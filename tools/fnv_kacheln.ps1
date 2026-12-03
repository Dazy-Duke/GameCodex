# Fallout: New Vegas - Kartenkacheln (wand.com "Mojave Wasteland") herunterladen und als ZIP packen
# Aufruf:  Rechtsklick > "Mit PowerShell ausfuehren"   oder
#          powershell -ExecutionPolicy Bypass -File .\fnv_kacheln.ps1            (Zoom 6 = 16384 px)
#          powershell -ExecutionPolicy Bypass -File .\fnv_kacheln.ps1 -Zoom 5    (Zoom 5 =  8192 px)
# Ergebnis: FNV-Kacheln.zip auf dem Desktop - bitte im Chat hochladen.
# Log: fnv_kacheln.log auf dem Desktop
# Copyright (c) 2026 by: Sascha Pick
param([int]$Zoom = 6)

$desktop = [Environment]::GetFolderPath('Desktop')
$log     = Join-Path $desktop 'fnv_kacheln.log'
function Log($t) { $z = (Get-Date -Format 'HH:mm:ss') + '  ' + $t; Write-Host $z; Add-Content -Path $log -Value $z }

try {
    Set-Content -Path $log -Value ('FNV-Kacheln  PowerShell ' + $PSVersionTable.PSVersion)
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    $basis = 'https://storage-cdn.wemod.com/maps/93b8289c-e839-46c3-87c1-7b8670ad16e5/tiles'
    $ziel  = Join-Path $env:TEMP 'FNV-Kacheln'
    $zip   = Join-Path $desktop 'FNV-Kacheln.zip'
    $n     = [int][math]::Pow(2, $Zoom)
    $gesamt = $n * $n
    if (Test-Path $ziel) { Remove-Item $ziel -Recurse -Force }
    New-Item -ItemType Directory -Path $ziel | Out-Null
    Log ("Zoom $Zoom - $gesamt Kacheln nach $ziel")

    # Test mit einer Kachel
    $test = "$basis/$Zoom/$([int]($n/2))/$([int]($n/2)).webp"
    Log ("Test: $test")
    $wc = New-Object System.Net.WebClient
    $wc.Headers.Add('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)')
    $wc.Headers.Add('Referer', 'https://wand.com/')
    $wc.DownloadFile($test, (Join-Path $ziel 'test.webp'))
    Remove-Item (Join-Path $ziel 'test.webp')
    Log 'Test ok - starte Download'

    $ok = 0; $fehlt = 0; $i = 0
    for ($r = 0; $r -lt $n; $r++) {
        for ($c = 0; $c -lt $n; $c++) {
            $i++
            $url   = "$basis/$Zoom/$r/$($c).webp"
            $datei = Join-Path $ziel ('{0}_{1}_{2}.webp' -f $Zoom, $r, $c)
            $versuch = 0
            while ($true) {
                try {
                    $wc = New-Object System.Net.WebClient
                    $wc.Headers.Add('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)')
                    $wc.Headers.Add('Referer', 'https://wand.com/')
                    $wc.DownloadFile($url, $datei); $ok++; break
                } catch {
                    $versuch++
                    if ($versuch -ge 3) { $fehlt++; if ($fehlt -le 20) { Log ("fehlt: $url  " + $_.Exception.Message) }; break }
                    Start-Sleep -Milliseconds 500
                }
            }
            if ($i % 64 -eq 0) { Write-Progress -Activity "Kacheln Zoom $Zoom" -Status "$i / $gesamt  (fehlend: $fehlt)" -PercentComplete ($i * 100 / $gesamt) }
        }
    }
    Write-Progress -Activity "Kacheln Zoom $Zoom" -Completed
    Log ("Geladen: $ok, fehlend: $fehlt")
    if (Test-Path $zip) { Remove-Item $zip -Force }
    Compress-Archive -Path (Join-Path $ziel '*') -DestinationPath $zip
    Remove-Item $ziel -Recurse -Force
    Log ("Fertig: $zip - bitte im Chat hochladen.")
} catch {
    Log ('FEHLER: ' + $_.Exception.Message)
    Log ('Zeile: ' + $_.InvocationInfo.ScriptLineNumber + '  ' + $_.InvocationInfo.Line.Trim())
}
Write-Host ''
Read-Host 'Enter druecken zum Schliessen'
