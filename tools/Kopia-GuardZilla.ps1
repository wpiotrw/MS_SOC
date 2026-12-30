<#
.SYNOPSIS
    Pełna kopia zapasowa portalu GuardZilla (repozytorium MS_SOC) w folderze narzędzia na OneDrive.
.DESCRIPTION
    Zapisuje w folderze kopii:
      MS_SOC-<data>.bundle   całe repozytorium z historią w jednym pliku (gałęzie main i status-data)
      ustawienia\            nazwy sekretów (bez wartości), zmienne i lista automatów (workflow)
      zadania-claude\        treści poleceń zadań Claude i instrukcje, które te zadania czytają
      PRZENOSZENIE.*         instrukcja przeniesienia: inna dzierżawa, Azure, nowe repozytorium
      ODTWORZENIE.txt        polecenia odtworzenia z tej kopii
      manifest.json          zmiana (commit), liczba plików, rozmiar i suma SHA-256
    Między uruchomieniami trzyma lokalne lustro repozytorium poza OneDrive, więc z GitHub pobiera tylko różnice.
    Wartości sekretów nie da się odczytać z GitHub - skrypt zapisuje tylko ich nazwy.
.PARAMETER Cel
    Folder kopii. Domyślnie: OneDrive\AI\Automation\MS SOC PORTAL\kopie
.PARAMETER Zostaw
    Ile najnowszych kopii zostawić (domyślnie 2). Starsze foldery kopii trafiają do Kosza (Recycle Bin),
    dopiero gdy nowa kopia przejdzie próbę odtworzenia.
.PARAMETER BezTestu
    Pomija próbę odtworzenia w folderze tymczasowym.
.EXAMPLE
    .\Kopia-GuardZilla.ps1
.EXAMPLE
    .\Kopia-GuardZilla.ps1 -Zostaw 5 -BezTestu
.NOTES
    Autor:   Piotr Wiśniewski
    Wersja:  1.1.0 (30-12-2026)
    Historia:
      1.1.0  zostają 2 kopie zamiast 3; usuwanie sprawdza wynik; nieudana, niepełna kopia też trafia do Kosza;
             dziennik kopia.log i osobno kopia-bledy.log obok skryptu; stan w ostatnia-kopia.json (CLAUDE.md 5jx)
      1.0.0  pierwsza wersja (CLAUDE.md 5jw)
    Wymaga:  git; GitHub CLI (gh) po zalogowaniu - tylko do nazw sekretów i zmiennych
#>
[CmdletBinding()]
param(
    [string]$Cel = (Join-Path $env:USERPROFILE 'OneDrive - APN PROMISE S.A\AI\Automation\MS SOC PORTAL\kopie'),
    [string]$Repo = 'wpiotrw/MS_SOC',
    [ValidateRange(1, 50)][int]$Zostaw = 2,
    [switch]$BezTestu
)
$ErrorActionPreference = 'Continue'      # git pisze postęp na strumień błędów; o wyniku decyduje kod wyjścia
$lustro = Join-Path $env:LOCALAPPDATA 'GuardZilla-kopia\lustro.git'

$folder = $null; $tmp = $null; $uwagi = @(); $start = Get-Date
$wzorNazwy = '^\d{4}-\d{2}-\d{2}_\d{4}$'

function Write-Dziennik($stan, $t) {
    $w = "{0}`t{1}`t{2}`r`n" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $stan, $t
    $enc = New-Object Text.UTF8Encoding $true
    [IO.File]::AppendAllText((Join-Path $PSScriptRoot 'kopia.log'), $w, $enc)
    if ($stan -in 'BŁĄD', 'UWAGA') { [IO.File]::AppendAllText((Join-Path $PSScriptRoot 'kopia-bledy.log'), $w, $enc) }
}
function Krok($t) { Write-Host "`
== $t" -ForegroundColor Cyan }
function Uwaga($t) { Write-Host "   UWAGA: $t" -ForegroundColor Yellow; $script:uwagi += $t; Write-Dziennik 'UWAGA' $t }
function Move-DoKosza($sciezka) {
    # tylko folder kopii wprost w folderze docelowym; do Kosza, nigdy trwale
    if ((Split-Path $sciezka) -ne $Cel.TrimEnd('\') -or (Split-Path $sciezka -Leaf) -notmatch $wzorNazwy) { Uwaga "pominięto usuwanie: $sciezka"; return }
    Add-Type -AssemblyName Microsoft.VisualBasic
    try { [Microsoft.VisualBasic.FileIO.FileSystem]::DeleteDirectory($sciezka, 'OnlyErrorDialogs', 'SendToRecycleBin') } catch { $blad = $_.Exception.Message }
    if (Test-Path $sciezka) { Uwaga "nie udało się usunąć $(Split-Path $sciezka -Leaf): $blad" }
    else { Write-Host "   do Kosza: $(Split-Path $sciezka -Leaf)"; Write-Dziennik 'OK' "do Kosza: $sciezka" }
}
function Stop-Kopia($t) {
    Write-Host "   BŁĄD: $t" -ForegroundColor Red
    Write-Dziennik 'BŁĄD' $t
    if ($tmp -and (Test-Path $tmp)) { Remove-Item $tmp -Recurse -Force -ErrorAction SilentlyContinue }
    if ($folder -and (Test-Path $folder)) { Move-DoKosza $folder }
    Write-Host '   Poprzednie kopie zostały bez zmian.'
    exit 1
}
function Invoke-Git {
    $w = & git @args 2>&1 | ForEach-Object { "$_" }
    if ($LASTEXITCODE -ne 0) { Stop-Kopia ("git {0}: {1}" -f $args[0], ($w | Select-Object -Last 3 | Out-String).Trim()) }
    $w
}
function Save-Tekst($sciezka, $tekst) { [IO.File]::WriteAllText($sciezka, ($tekst -join "`r`n") + "`r`n", (New-Object Text.UTF8Encoding $true)) }

if (-not (Get-Command git -ErrorAction SilentlyContinue)) { Stop-Kopia 'brak programu git' }

Krok '1/6 Pobieranie różnic z GitHub do lokalnego lustra'
if (Test-Path (Join-Path $lustro 'HEAD')) { $null = Invoke-Git -C $lustro fetch --prune origin '+refs/heads/main:refs/heads/main' '+refs/heads/status-data:refs/heads/status-data' }
else {
    New-Item -ItemType Directory -Force $lustro | Out-Null
    $null = Invoke-Git init -q --bare $lustro
    $null = Invoke-Git -C $lustro remote add origin "https://github.com/$Repo.git"
    $null = Invoke-Git -C $lustro fetch origin '+refs/heads/main:refs/heads/main' '+refs/heads/status-data:refs/heads/status-data'
}
$null = Invoke-Git -C $lustro symbolic-ref HEAD refs/heads/main
$sha = "$(Invoke-Git -C $lustro rev-parse main)".Trim()
$opis = "$(Invoke-Git -C $lustro log -1 --format=%cI main)".Trim()
Write-Host "   main: $($sha.Substring(0, 9)) z $opis"

$nazwa = Get-Date -Format 'yyyy-MM-dd_HHmm'
$folder = Join-Path $Cel $nazwa
New-Item -ItemType Directory -Force $folder, "$folder\ustawienia", "$folder\zadania-claude" | Out-Null

Krok '2/6 Zapis repozytorium z historią do jednego pliku'
$plik = Join-Path $folder ("MS_SOC-{0}.bundle" -f (Get-Date -Format 'yyyyMMdd'))
$null = Invoke-Git -C $lustro bundle create $plik main status-data
$null = Invoke-Git -C $lustro bundle verify $plik
Write-Host ("   {0:N0} MB, plik poprawny" -f ((Get-Item $plik).Length / 1MB))

Krok '3/6 Ustawienia GitHub (bez wartości sekretów)'
$gh = [bool](Get-Command gh -ErrorAction SilentlyContinue)
if ($gh) { $null = & gh auth status 2>&1; $gh = $LASTEXITCODE -eq 0 }
if ($gh) {
    foreach ($x in @(@('sekrety-nazwy', @('secret', 'list')), @('zmienne', @('variable', 'list')), @('automaty', @('workflow', 'list', '--all')))) {
        $a = $x[1]; $w = & gh @a --repo $Repo 2>&1 | ForEach-Object { "$_" }
        if ($LASTEXITCODE -eq 0) { Save-Tekst "$folder\ustawienia\$($x[0]).txt" $w } else { Uwaga "gh $($a -join ' ') nie zadziałało: $($w | Select-Object -First 1)" }
    }
} else { Uwaga 'GitHub CLI (gh) nie jest zalogowane - brak listy sekretów i zmiennych. Uruchom: gh auth login' }

Krok '4/6 Zadania Claude i instrukcje'
$tmp = Join-Path $env:TEMP "gz-kopia-$nazwa"; New-Item -ItemType Directory -Force $tmp | Out-Null
$null = Invoke-Git -C $lustro archive -o "$tmp\d.zip" main routines docs README.md
Expand-Archive "$tmp\d.zip" "$tmp\d" -Force
Copy-Item "$tmp\d\routines\*" "$folder\zadania-claude" -Recurse
Copy-Item "$tmp\d\docs\PRZENOSZENIE.*", "$tmp\d\README.md" $folder
$dok = Join-Path (Split-Path $Cel) 'docs\GuardZilla-przenoszenie.html'
if (Test-Path $dok) { Copy-Item $dok "$folder\PRZENOSZENIE.html" }
Save-Tekst "$folder\ODTWORZENIE.txt" @(
    "Odtworzenie portalu GuardZilla z kopii $nazwa", '',
    '1. Kod z całą historią (działa bez GitHub):',
    "   git clone --branch main `"$plik`" C:\GuardZilla", '',
    '2. Nowe, puste repozytorium:',
    '   git -C C:\GuardZilla remote set-url origin <adres nowego repozytorium>',
    '   git -C C:\GuardZilla push -u origin main', '',
    '3. Dalej według PRZENOSZENIE.html: inna dzierżawa - rozdział 4, inna strona Azure - 5,',
    '   Azure DevOps - 6, nowe repozytorium GitHub - 7, awaryjnie z komputera - 8, zadania Claude - 9.', '',
    'Kopia nie zawiera wartości sekretów. Nazwy są w ustawienia\sekrety-nazwy.txt, a wartości trzeba pobrać lub',
    'utworzyć od nowa: token wdrożeniowy w portalu Azure, klucze VirusTotal, abuse.ch i GreyNoise na ich stronach.', '',
    'Gdy GitHub zablokuje repozytorium, nie zakładaj kopii na innym koncie GitHub. Użyj rozdziału 6 albo 8.')

Krok '5/6 Próba odtworzenia'
$plikow = @(Invoke-Git -C $lustro ls-tree -r --name-only main).Count
$test = 'pominięty'
if (-not $BezTestu) {
    $null = Invoke-Git -c core.longpaths=true clone -q --branch main $plik "$tmp\odtworzone"
    $sha2 = "$(Invoke-Git -C "$tmp\odtworzone" rev-parse HEAD)".Trim()
    $zmiany = @(Invoke-Git -C "$tmp\odtworzone" status --porcelain).Count
    $jest = @(Invoke-Git -C "$tmp\odtworzone" ls-files).Count
    if ($sha2 -ne $sha -or $jest -ne $plikow -or $zmiany -ne 0) { Stop-Kopia "odtworzona kopia różni się od oryginału (plików $jest z $plikow, różnic $zmiany)" }
    $test = "OK - $jest plików, ta sama zmiana $($sha.Substring(0, 9))"
}
Write-Host "   $test"
Remove-Item $tmp -Recurse -Force -ErrorAction SilentlyContinue

Krok '6/6 Manifest i starsze kopie'
$m = [ordered]@{ kopia = $nazwa; repozytorium = $Repo; commit = $sha; dataZmiany = $opis; plikow = $plikow
    commitow = [int]"$(Invoke-Git -C $lustro rev-list --count main)"; bundle = (Split-Path $plik -Leaf); bajtow = (Get-Item $plik).Length
    sha256 = (Get-FileHash $plik -Algorithm SHA256).Hash; testOdtworzenia = $test; uwagi = $uwagi }
Save-Tekst "$folder\manifest.json" ($m | ConvertTo-Json)
# starsze kopie: tylko foldery o nazwie kopii, które mają manifest
$kopie = Get-ChildItem $Cel -Directory | Where-Object { $_.Name -match $wzorNazwy -and (Test-Path "$($_.FullName)\manifest.json") } | Sort-Object Name -Descending
foreach ($s in ($kopie | Select-Object -Skip $Zostaw)) { Move-DoKosza $s.FullName }
$zostaly = @($kopie | Select-Object -First $Zostaw | ForEach-Object { $_.Name })
Save-Tekst (Join-Path $PSScriptRoot 'ostatnia-kopia.json') ([ordered]@{ kopia = $nazwa; commit = $sha; test = $test; kopieNaOneDrive = $zostaly; uwagi = $uwagi } | ConvertTo-Json)
Write-Dziennik 'OK' ("kopia {0}, {1:N0} MB, test: {2}, czas {3:N1} min" -f $nazwa, ((Get-Item $plik).Length / 1MB), $test, ((Get-Date) - $start).TotalMinutes)
Write-Host "`nGOTOWE: $folder" -ForegroundColor Green
Write-Host "Na OneDrive są kopie: $($zostaly -join ', ')"
if ($uwagi) { Write-Host "Uwagi: $($uwagi.Count) - zobacz wyżej" -ForegroundColor Yellow }
