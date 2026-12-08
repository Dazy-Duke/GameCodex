# Risen - Kartenmaterial fuer GameCodex herunterladen und als ZIP packen
# Quellen: mikesrpgcenter.com (Inselkarte + Gebietskarten mit Legende), risen.fandom.com (Interaktive Karte:
#          Kartendaten + Bild in voller Aufloesung), Steam-Guide "Risen Collector Map" (imgur-Bilder)
# Aufruf:  Rechtsklick > "Mit PowerShell ausfuehren"   oder
#          powershell -ExecutionPolicy Bypass -File .\risen_karten.ps1
# Ergebnis: Risen-Karten.zip auf dem Desktop - bitte im Chat hochladen. Log: risen_karten.log
# Copyright (c) 2026 by: Sascha Pick

$desktop = [Environment]::GetFolderPath('Desktop')
$log     = Join-Path $desktop 'risen_karten.log'
$ziel    = Join-Path $env:TEMP 'Risen-Karten'
$zip     = Join-Path $desktop 'Risen-Karten.zip'
function Log($t) { $z = (Get-Date -Format 'HH:mm:ss') + '  ' + $t; Write-Host $z; Add-Content -Path $log -Value $z }
$script:ok = 0; $script:fehl = 0

function Hole($url, $datei) {
    $pfad = Join-Path $ziel $datei
    New-Item -ItemType Directory -Force -Path (Split-Path $pfad) | Out-Null
    for ($v = 1; $v -le 3; $v++) {
        try {
            $wc = New-Object System.Net.WebClient
            $wc.Headers.Add('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36')
            $wc.Encoding = [Text.Encoding]::UTF8
            $wc.DownloadFile($url, $pfad); $script:ok++; Log ("ok    $datei"); return $true
        } catch { if ($v -eq 3) { $script:fehl++; Log ("FEHLT $url  " + $_.Exception.Message) } else { Start-Sleep -Milliseconds 800 } }
    }
    return $false
}

try {
    Set-Content -Path $log -Value ('Risen-Karten  PowerShell ' + $PSVersionTable.PSVersion)
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    if (Test-Path $ziel) { Remove-Item $ziel -Recurse -Force }
    New-Item -ItemType Directory -Path $ziel | Out-Null

    # 1) mikesrpgcenter: Seiten (Legende) + Bilder
    $m = 'https://mikesrpgcenter.com/risen/maps/'
    $seiten = 'island','bandit_camp','harbour_town','volcano_keep','eastern_temple','northeastern_temple','priests_tomb_behind_the_waterfall','volcano_caves'
    foreach ($s in $seiten) {
        if (Hole ($m + $s + '.html') ("mikes/" + $s + '.html')) {
            $html = Get-Content (Join-Path $ziel ("mikes/" + $s + '.html')) -Raw
            $bilder = [regex]::Matches($html, 'src="([^"]+\.(gif|png|jpg|jpeg))"', 'IgnoreCase') | ForEach-Object { $_.Groups[1].Value } | Select-Object -Unique
            foreach ($b in $bilder) {
                $u = $b
                if ($u -notmatch '^https?://') { $u = (New-Object Uri((New-Object Uri($m + $s + '.html')), $b)).AbsoluteUri }
                if ($u -match '/risen/maps/') { [void](Hole $u ("mikes/" + (Split-Path $u -Leaf))) }
            }
        }
    }

    # 2) risen.fandom.com: Interaktive Karte (JSON-Inhalt der Kartenseite) + Kartenbild in voller Groesse
    $api = 'https://risen.fandom.com/api.php'
    [void](Hole ($api + '?action=query&titles=Map:Map_of_the_island&prop=revisions&rvprop=content&rvslots=main&format=json') 'fandom/map_of_the_island.json')
    [void](Hole 'https://risen.fandom.com/wiki/Map:Map_of_the_island' 'fandom/map_of_the_island.html')
    $j = Join-Path $ziel 'fandom/map_of_the_island.json'
    if (Test-Path $j) {
        $txt = Get-Content $j -Raw
        $namen = [regex]::Matches($txt, '\\"mapImage\\"\s*:\s*\\"([^\\"]+)\\"|"mapImage"\s*:\s*"([^"]+)"|\\"image\\"\s*:\s*\\"([^\\"]+\.(png|jpg|jpeg|webp))\\"') | ForEach-Object { ($_.Groups[1].Value + $_.Groups[2].Value + $_.Groups[3].Value) } | Select-Object -Unique
        foreach ($n in $namen) {
            Log ("Kartenbild: $n")
            $info = $api + '?action=query&titles=File:' + [Uri]::EscapeDataString($n) + '&prop=imageinfo&iiprop=url&format=json'
            if (Hole $info ('fandom/imageinfo_' + ($n -replace '[^\w\.]', '_') + '.json')) {
                $ii = Get-Content (Join-Path $ziel ('fandom/imageinfo_' + ($n -replace '[^\w\.]', '_') + '.json')) -Raw
                $u = [regex]::Match($ii, '"url"\s*:\s*"([^"]+)"').Groups[1].Value -replace '\\/', '/'
                if ($u) { [void](Hole $u ('fandom/' + ($n -replace '[^\w\.]', '_'))) }
            }
        }
    }

    # 3) Steam-Guide "Risen Collector Map" (kwasowsky) - Bilder auf imgur
    $imgur = @{ 'insel'='FldwN7K.jpeg'; 'hafenstadt'='aQm3QTO.jpeg'; 'banditenlager'='yCDva6G.png'; 'vulkanfestung'='1MrUTsk.jpeg'; 'echsengefaengnis'='jOhfoKS.png';
                'osttempel'='o5L8XpC.png'; 'priestergrab_wasserfall'='5gOp8wJ.png'; 'priestergrab_vulkanhoehle'='d4Uo6gt.png'; 'vulkanhoehlen'='7gzugym.png'; 'vulkan_befestigungen'='Ku8t5QQ.png' }
    foreach ($k in $imgur.Keys) { [void](Hole ('https://i.imgur.com/' + $imgur[$k]) ('steam/' + $k + [IO.Path]::GetExtension($imgur[$k]))) }
    [void](Hole 'https://steamcommunity.com/sharedfiles/filedetails/?id=3398857462' 'steam/guide.html')

    Log ("Geladen: $script:ok, fehlend: $script:fehl")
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
