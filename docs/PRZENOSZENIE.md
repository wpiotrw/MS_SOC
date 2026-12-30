# Przeniesienie portalu GuardZilla do innej dzierżawy, na Azure i z powrotem na GitHub

| | |
|---|---|
| Dokument | procedura przeniesienia, wersja 1.0.1 |
| Data instrukcji | 26-12-2026 |
| Dla kogo | właściciel portalu, który wykonuje przeniesienie samodzielnie |
| Zmiana w tej wersji | angielskie nazwy zasobów i ustawień w nawiasach |
| Narzędzia | PowerShell 7, Git, GitHub CLI (`gh`), Node.js, Python |

## Szybki start

| Co chcesz zrobić | Scenariusz | Gdzie w instrukcji |
|---|---|---|
| Czytać dane z innej dzierżawy (tenant) Microsoft 365 | A | [Scenariusz A](#4-scenariusz-a--inna-dzierżawa-jako-źródło-danych) |
| Przenieść stronę do innej subskrypcji Azure | B | [Scenariusz B](#5-scenariusz-b--strona-w-innej-subskrypcji-azure) |
| Przenieść kod i automaty z GitHub na Azure | C | [Scenariusz C](#6-scenariusz-c--z-github-na-azure) |
| Wrócić z Azure na GitHub albo założyć nowe repozytorium | D | [Scenariusz D](#7-scenariusz-d--z-azure-na-github-albo-do-nowego-repozytorium) |
| Opublikować stronę z komputera, gdy GitHub nie działa | E | [Scenariusz E](#8-scenariusz-e--publikacja-awaryjna-z-komputera) |

## Spis treści

1. [Co się przenosi](#1-co-się-przenosi)
2. [Wymagania wstępne](#2-wymagania-wstępne)
3. [Przygotowanie i kopia](#3-przygotowanie-i-kopia)
4. [Scenariusz A – inna dzierżawa jako źródło danych](#4-scenariusz-a--inna-dzierżawa-jako-źródło-danych)
5. [Scenariusz B – strona w innej subskrypcji Azure](#5-scenariusz-b--strona-w-innej-subskrypcji-azure)
6. [Scenariusz C – z GitHub na Azure](#6-scenariusz-c--z-github-na-azure)
7. [Scenariusz D – z Azure na GitHub albo do nowego repozytorium](#7-scenariusz-d--z-azure-na-github-albo-do-nowego-repozytorium)
8. [Scenariusz E – publikacja awaryjna z komputera](#8-scenariusz-e--publikacja-awaryjna-z-komputera)
9. [Zadania Claude po przeniesieniu](#9-zadania-claude-po-przeniesieniu)
10. [Weryfikacja](#10-weryfikacja)
11. [Wycofanie](#11-wycofanie)
12. [Rozwiązywanie problemów](#12-rozwiązywanie-problemów)
13. [Co sprawdzono, a czego nie](#13-co-sprawdzono-a-czego-nie)
14. [Słownik](#14-słownik)
15. [Źródła Microsoft](#15-źródła-microsoft)

## 1. Co się przenosi

Portal składa się z pięciu niezależnych części. Każdy scenariusz zmienia tylko niektóre z nich.

<!-- diagram: czesci -->

```mermaid
%%{init: {'theme': 'neutral'}}%%
flowchart LR
  T[Dzierżawa Microsoft 365] -->|1. dane| R[Kod i dane w repozytorium]
  C[Zadania Claude] -->|2. treść| R
  R -->|3. pliki| W[Automaty: workflow]
  W -->|4. publikacja| S[Strona: Static Web Apps]
  D[Domena w DNS] -->|5. adres| S
```

| Część | Gdzie jest dziś | Scenariusz, który ją zmienia |
|---|---|---|
| Kod i dane | repozytorium GitHub `wpiotrw/MS_SOC` | C, D |
| Automaty (workflow) | GitHub Actions | C, D |
| Strona i API | Azure Static Web Apps | B |
| Dane z dzierżawy (tenant) | aplikacja Entra, tylko odczyt | A |
| Zadania Claude | konto Claude, zapis do repozytorium | C, D (rozdział 9) |

Strona już działa w Azure jako zasób „statyczna aplikacja internetowa” (Static Web App). Przejście „z GitHub na Azure” oznacza więc przeniesienie repozytorium (repository) i automatów (workflows) do Azure DevOps.

Automatów się nie przepisuje. Pliki z `.github/workflows` zostają jedynym opisem zadań, a w Azure uruchamia je program `tools/run_workflow.py`. Dlatego powrót na GitHub nie wymaga zmian w kodzie.

> **Uwaga:** strony nie przenosi się na GitHub Pages. Nie ma tam API portalu (`/api/ms-status`, `/api/lookup`) ani własnych nagłówków bezpieczeństwa (security headers) z `staticwebapp.config.json`.

> **Ważne:** gdy GitHub zablokuje repozytorium za naruszenie warunków, nie zakładaj kopii na drugim koncie GitHub. Wyślij wniosek o przywrócenie i użyj scenariusza C albo E.

## 2. Wymagania wstępne

| Do czego | Co jest potrzebne | Scenariusz |
|---|---|---|
| Praca z repozytorium | Git i GitHub CLI zalogowane kontem właściciela | wszystkie |
| Aplikacja Entra | rola Cloud Application Administrator oraz Privileged Role Administrator (wystarczy Global Administrator) | A, C, D |
| Zasoby Azure | rola Contributor w grupie zasobów (resource group) | B |
| Azure DevOps | organizacja (organization) połączona z subskrypcją (subscription) i prawo do tworzenia projektu (project) | C |
| Domena | dostęp do strefy DNS (DNS zone) domeny (dziś OVH) | B |
| Klucze API | VirusTotal, abuse.ch, GreyNoise – wartości z tych serwisów | C, D |

Wartości sekretów (secrets) nie da się odczytać z GitHub ani z Azure DevOps. Klucze przygotuj z serwisów, które je wydały. Token wdrożeniowy (deployment token) strony odczytasz z Azure.

### Krok 2.1 – sprawdź narzędzia

**Cel:** upewnić się, że wszystkie dalsze polecenia zadziałają na tym komputerze.

**Polecenie:** uruchom w PowerShell 7.

```powershell
foreach ($n in 'pwsh', 'git', 'gh', 'node', 'python') {
  $c = Get-Command $n -ErrorAction SilentlyContinue
  '{0,-8} {1}' -f $n, $(if ($c) { 'OK  ' + $c.Source } else { 'BRAK' })
}
gh auth status
```

**Wynik oczekiwany:** przy każdym narzędziu `OK`, a na końcu „Logged in to github.com”.

**Gdy wynik jest inny:** zainstaluj brakujące narzędzie i otwórz nowe okno PowerShell.

```powershell
winget install --id Microsoft.PowerShell
winget install --id Git.Git
winget install --id GitHub.cli
winget install --id OpenJS.NodeJS.LTS
winget install --id Python.Python.3.12
gh auth login --scopes "repo,workflow"
```

### Krok 2.2 – ustaw wartości używane w poleceniach

**Cel:** wpisać nazwy raz, żeby dalsze bloki kopiować bez poprawiania.

**Polecenie:** wykonaj na początku pracy i po każdym otwarciu nowego okna.

```powershell
$Repo = 'wpiotrw/MS_SOC'                      # obecne repozytorium GitHub
$Site = 'https://guardzilla.azureme.pl'       # adres strony
$Work = "$env:USERPROFILE\Documents\GuardZilla-przeniesienie"
$Token = 'AZURE_STATIC_WEB_APPS_API_TOKEN_ORANGE_GROUND_019F30603'   # nazwa sekretu, nie wartość
New-Item -ItemType Directory -Force $Work | Out-Null
Set-Location $Work
```

**Wynik oczekiwany:** wiersz zachęty pokazuje folder `GuardZilla-przeniesienie`.

## 3. Przygotowanie i kopia

Te kroki wykonaj przed każdym scenariuszem. Niczego nie zmieniają w działającym portalu.

### Krok 3.1 – zrób pełną kopię repozytorium

**Cel:** mieć kod, dane i historię poza GitHub.

> **Wskazówka:** kopię na co dzień robi skrypt `tools/Kopia-GuardZilla.ps1`. Zapisuje repozytorium z historią, nazwy sekretów (secrets), zmienne (variables), zadania Claude i tę instrukcję w folderze narzędzia na OneDrive, a na końcu próbuje kopię odtworzyć. Zostawia dwie ostatnie kopie, starsze przenosi do Kosza (Recycle Bin). Poniższe polecenia robią to samo ręcznie, tylko dla repozytorium.

**Polecenie:** kopia zajmuje ponad 1 GB.

```powershell
git clone --mirror "https://github.com/$Repo.git" "$Work\kopia.git"
git --git-dir "$Work\kopia.git" bundle create "$Work\MS_SOC-$(Get-Date -Format yyyyMMdd).bundle" main status-data
git bundle verify (Get-ChildItem "$Work\*.bundle" | Sort-Object LastWriteTime | Select-Object -Last 1).FullName
```

**Wynik oczekiwany:** ostatnie polecenie kończy się informacją, że plik `.bundle` jest poprawny (`is okay`).

### Krok 3.2 – zapisz nazwy sekretów (secrets) i zmiennych (variables)

**Cel:** wiedzieć, co trzeba odtworzyć w nowym miejscu.

**Polecenie:** zapisuje nazwy sekretów oraz nazwy i wartości zmiennych.

```powershell
gh secret list --repo $Repo | Tee-Object "$Work\sekrety-nazwy.txt"
gh variable list --repo $Repo | Tee-Object "$Work\zmienne.txt"
gh workflow list --repo $Repo --all | Tee-Object "$Work\workflow.txt"
```

**Wynik oczekiwany:** w folderze są trzy pliki. `zmienne.txt` zawiera identyfikatory dzierżawy (tenant), więc nie dodawaj go do repozytorium.

| Nazwa | Rodzaj | Do czego służy |
|---|---|---|
| `AZURE_STATIC_WEB_APPS_API_TOKEN_ORANGE_GROUND_019F30603` | sekret | publikacja strony |
| `VT_API_KEY`, `ABUSECH_AUTH_KEY`, `GN_API_KEY` | sekrety | sprawdzanie wskaźników ataku (IOC) |
| `AZURE_TENANT_ID`, `AZURE_CLIENT_ID` | zmienne | odczyt z głównej dzierżawy (tenant) |
| `DEV_TENANT_ID`, `DEV_CLIENT_ID` | zmienne, opcjonalne | odczyt z drugiej dzierżawy (tenant) |

### Krok 3.3 – pobierz kopię roboczą

**Cel:** mieć pliki, na których pracują dalsze kroki.

**Polecenie:** pobiera tylko gałąź (branch) `main`.

```powershell
git clone --branch main --single-branch "https://github.com/$Repo.git" "$Work\repo"
Set-Location "$Work\repo"
git log -1 --format='%h %cd %s'
```

**Wynik oczekiwany:** ostatni wiersz pokazuje najnowszą zmianę z GitHub.

## 4. Scenariusz A – inna dzierżawa jako źródło danych

Zmienia się tylko miejsce, z którego portal czyta uprawnienia Graph, role Entra, aplikacje i Message Center. Strona, repozytorium i automaty zostają bez zmian.

### Krok 4.1 – odczytaj podmiot tokenu GitHub

**Cel:** aplikacja Entra ma ufać tylko temu repozytorium (repository) i gałęzi (branch) `main`. Podmiot (subject) wskazuje je jednoznacznie.

**Polecenie:** składa wartość z identyfikatorów repozytorium.

```powershell
$r = gh api "repos/$Repo" | ConvertFrom-Json
$Subject = "repo:$($r.owner.login)@$($r.owner.id)/$($r.name)@$($r.id):ref:refs/heads/main"
$Subject
```

**Wynik oczekiwany:** tekst w układzie `repo:<właściciel>@<numer>/<repozytorium>@<numer>:ref:refs/heads/main`.

### Krok 4.2 – utwórz aplikację (app registration) w nowej dzierżawie

**Cel:** dać portalowi odczyt danych bez hasła aplikacji (client secret).

**Wymagana rola:** Cloud Application Administrator oraz Privileged Role Administrator albo Global Administrator.

**Polecenie:** w miejsce zer wpisz identyfikator nowej dzierżawy (tenant). Znajdziesz go w portalu Entra: **Overview** → **Tenant ID**.

```powershell
$NewTenant = '00000000-0000-0000-0000-000000000000'
pwsh -NoProfile -File .\tools\New-FpaReaderApp.ps1 -TenantId $NewTenant -Subject $Subject
```

Skrypt wypisze kod i adres strony logowania. Zaloguj się kontem administratora nowej dzierżawy (tenant).

**Wynik oczekiwany:** przy czterech uprawnieniach aplikacji (application permissions) `nadane` albo `juz nadane`, a na końcu `AZURE_TENANT_ID` i `AZURE_CLIENT_ID`.

**Gdy wynik jest inny:** `BLAD` przy uprawnieniu oznacza brak roli Privileged Role Administrator. Nadaj rolę i uruchom to samo polecenie ponownie, skrypt niczego nie zdubluje.

### Krok 4.3 – przełącz portal na nową dzierżawę

**Cel:** wskazać automatom nową aplikację.

**Polecenie:** wartości pochodzą z pliku, który zapisał skrypt.

```powershell
$a = Get-Content "$env:TEMP\ms-soc-fpa-app.json" -Raw | ConvertFrom-Json
gh variable set AZURE_TENANT_ID --repo $Repo --body $a.tenantId
gh variable set AZURE_CLIENT_ID --repo $Repo --body $a.appId
gh workflow run fpa-tenant.yml --repo $Repo --ref main
Start-Sleep -Seconds 15
gh run list --repo $Repo --workflow fpa-tenant.yml --limit 1
```

**Wynik oczekiwany:** na liście jest nowe uruchomienie. Po kilku minutach ma stan `completed success`.

**Wycofanie:** ustaw poprzednie wartości z pliku `zmienne.txt` tymi samymi dwoma poleceniami `gh variable set`.

> **Uwaga:** pierwszy odczyt z nowej dzierżawy (tenant) może pokazać wiele „zmian” w uprawnieniach i rolach. To różnice między dzierżawami, a nie nowości Microsoft.

### Krok 4.4 – podłącz drugą dzierżawę

**Cel:** portal może porównywać dwie dzierżawy (tenant), bo nowości Microsoft pojawiają się w nich w różnym czasie. Krok jest opcjonalny.

**Polecenie:** wpisz identyfikator drugiej dzierżawy (tenant).

```powershell
$DevTenant = '00000000-0000-0000-0000-000000000000'
pwsh -NoProfile -File .\tools\New-FpaReaderApp.ps1 -TenantId $DevTenant -Subject $Subject `
  -Name 'MS-SOC Dev tenant reader' -Permissions Application.Read.All,RoleManagement.Read.Directory
$a = Get-Content "$env:TEMP\ms-soc-fpa-app.json" -Raw | ConvertFrom-Json
gh variable set DEV_TENANT_ID --repo $Repo --body $a.tenantId
gh variable set DEV_CLIENT_ID --repo $Repo --body $a.appId
pwsh -NoProfile -File .\tools\Grant-GraphRadarPermissions.ps1 -TenantId $DevTenant
```

**Wynik oczekiwany:** zmienne `DEV_…` są widoczne w `gh variable list`, a ostatni skrypt kończy się bez błędów.

Po sprawdzeniu portalu usuń starą aplikację **MS-SOC First-party apps reader** w poprzedniej dzierżawie (tenant): **App registrations** → aplikacja → **Delete**.

## 5. Scenariusz B – strona w innej subskrypcji Azure

Powstaje druga strona. Stara działa do chwili zmiany rekordu DNS, więc zawsze można wrócić.

### Krok 5.1 – utwórz nową stronę (Static Web App)

**Cel:** przygotować miejsce publikacji w nowej subskrypcji.

**Wymagana rola:** Contributor w subskrypcji (subscription) albo w grupie zasobów (resource group).

**Polecenie:** wpisz identyfikator dzierżawy (tenant) i subskrypcji. Logowanie odbywa się kodem na stronie Microsoft.

```powershell
$AzTenant = '00000000-0000-0000-0000-000000000000'
$AzSub    = '00000000-0000-0000-0000-000000000000'
$Rg = 'rg-guardzilla'; $App = 'guardzilla-portal'; $Region = 'westeurope'
foreach ($m in 'Az.Accounts', 'Az.Resources', 'Az.Websites') {
  if (-not (Get-Module -ListAvailable $m)) { Install-Module $m -Scope CurrentUser -Repository PSGallery -Force }
}
Connect-AzAccount -Tenant $AzTenant -Subscription $AzSub -UseDeviceAuthentication
New-AzResourceGroup -Name $Rg -Location $Region
New-AzStaticWebApp -ResourceGroupName $Rg -Name $App -Location $Region -SkuName 'Standard'
$h = (Get-AzStaticWebApp -ResourceGroupName $Rg -Name $App).DefaultHostname
$h
```

**Wynik oczekiwany:** ostatni wiersz to adres w układzie `<nazwa>.<numer>.azurestaticapps.net`. Zapisz go.

> **Ważne:** plan (hosting plan) musi być **Standard**. Portal zajmuje około 240 MB, a plan Free mieści 250 MB, więc nie zostaje zapas.

### Krok 5.2 – przekaż token wdrożeniowy (deployment token) do GitHub

**Cel:** automaty mają publikować na nowej stronie. Nazwa sekretu zostaje ta sama, więc plików workflow się nie zmienia.

**Polecenie:** token nie jest wyświetlany. Od tej chwili portal publikuje się na nowej stronie.

```powershell
$path = "/subscriptions/$AzSub/resourceGroups/$Rg/providers/Microsoft.Web/staticSites/$App/listSecrets"
$x = Invoke-AzRestMethod -Method POST -Path "$($path)?api-version=2023-12-01"
$t = ($x.Content | ConvertFrom-Json).properties.apiKey
if ($t) { gh secret set $Token --repo $Repo --body $t } else { "BRAK tokenu, kod odpowiedzi: $($x.StatusCode)" }
Remove-Variable t, x
gh workflow run azure-static-web-apps-orange-ground-019f30603.yml --repo $Repo --ref main
```

**Wynik oczekiwany:** `Set Actions secret …`. Po kilku minutach strona otwiera się pod adresem z kroku 5.1.

**Gdy wynik jest inny:** przy `BRAK tokenu` skopiuj token z portalu (**Overview** → **Manage deployment token**) i wklej go po poleceniu `gh secret set $Token --repo $Repo`.

### Krok 5.3 – wpisz ustawienia API

**Cel:** wyszukiwarka wskaźników (`/api/lookup`) potrzebuje kluczy i roli `owner`.

**Polecenie:** wykonaj w portalu Azure, bo wartości wpisujesz ręcznie.

1. Otwórz nową stronę → **Settings** → **Environment variables** i dodaj `VT_API_KEY`, `ABUSECH_AUTH_KEY`, `GN_API_KEY`.
2. Otwórz **Settings** → **Role management** → **Invite**.
3. Wybierz dostawcę logowania, wpisz swoje konto i rolę `owner`, a potem **Generate**.
4. Otwórz link z zaproszenia i zaloguj się.

**Wynik oczekiwany:** po zalogowaniu wyszukiwarka wskaźników w portalu zwraca wynik.

### Krok 5.4 – sprawdź numer w adresie i przenieś domenę

**Cel:** przełączyć domenę własną (custom domain) na nową stronę. Kolejność zależy od numeru w adresie strony.

Obecny adres kończy się na `.7.azurestaticapps.net`. Porównaj numer z adresem z kroku 5.1.

| Numer w nowym adresie | Co zrobić | Przerwa w działaniu |
|---|---|---|
| inny niż 7 | wariant 1 – najpierw potwierdzenie domeny rekordem TXT | brak albo kilka minut |
| 7 | wariant 2 – najpierw usunięcie domeny ze starej strony | do czasu potwierdzenia domeny |

**Wariant 1 (numer inny):**

1. Nowa strona → **Settings** → **Custom domains** → **+ Add** → **Custom domain on other DNS**.
2. Wpisz `guardzilla.azureme.pl`, wybierz typ **TXT** i **Generate code**.
3. W strefie DNS dodaj rekord TXT `_dnsauth.guardzilla` z tym kodem.
4. Poczekaj na stan **Validated**.
5. Zmień rekord CNAME `guardzilla` na adres z kroku 5.1.
6. W **Custom domains** nowej strony zaznacz domenę i wybierz **Set default**.

**Wariant 2 (numer 7):**

1. Zmień rekord CNAME `guardzilla` na adres z kroku 5.1.
2. Usuń domenę ze starej strony: **Custom domains** → `guardzilla.azureme.pl` → **Delete**.
3. Dodaj ją na nowej stronie z typem **CNAME**.
4. Wybierz **Set default**.

Wariantu 2 można uniknąć: usuń nową stronę i utwórz ją ponownie, aż dostanie inny numer.

**Polecenie:** sprawdź rekord po zmianie.

```powershell
Resolve-DnsName guardzilla.azureme.pl -Type CNAME -Server 1.1.1.1 | Select-Object Name, NameHost
```

**Wynik oczekiwany:** `NameHost` to adres nowej strony. Wykonaj teraz rozdział 10, a starą stronę usuń dopiero po tygodniu bez usterek.

## 6. Scenariusz C – z GitHub na Azure

Repozytorium przechodzi do Azure Repos, a automaty (workflows) do Azure Pipelines. Strona i domena zostają bez zmian.

<!-- diagram: azure -->

```mermaid
%%{init: {'theme': 'neutral'}}%%
flowchart LR
  H[Harmonogram] -->|1. start| P[Azure Pipelines]
  P -->|2. uruchomienie| W[run_workflow.py]
  W -->|3. odczyt| E[Entra ID: odczyt danych]
  W -->|4. zapis| R[Azure Repos]
  P -->|5. publikacja| S[Static Web Apps]
```

> **Ważne:** bezpłatny agent Microsoft (Microsoft-hosted agent) daje 1800 minut na miesiąc, a jedno zadanie (job) może trwać 60 minut. Automaty portalu zużyły w GitHub około 1770 minut w ciągu 7 dni (19–26 grudnia, bez odczytu Service health). Bezpłatna pula nie wystarczy. Wybierz własnego agenta (self-hosted agent, krok 6.6) albo płatne zadanie równoległe (parallel job).

### Krok 6.1 – utwórz organizację (organization) i projekt (project)

**Cel:** przygotować miejsce na kod i automaty.

**Polecenie:** wykonaj w przeglądarce.

1. Otwórz `https://dev.azure.com` i zaloguj się kontem z dzierżawy (tenant), w której jest subskrypcja.
2. Utwórz organizację, a w niej prywatny projekt `GuardZilla`.
3. **Organization settings** → **Billing** → **Set up billing** i wybierz subskrypcję.

**Wynik oczekiwany:** projekt ma pustą sekcję **Repos**.

### Krok 6.2 – zatrzymaj automaty w GitHub

**Cel:** dwa miejsca nie mogą publikować tej samej strony, bo nadpisywałyby sobie dane.

**Polecenie:** pomiń ten krok, gdy repozytorium GitHub jest zablokowane.

```powershell
gh workflow list --repo $Repo --json id,name | ConvertFrom-Json | ForEach-Object {
  gh workflow disable $_.id --repo $Repo
  "wyłączony: $($_.name)"
}
```

Wstrzymaj też zadania Claude z rozdziału 9.

**Wynik oczekiwany:** `gh workflow list --repo $Repo` nie zwraca żadnego wiersza.

### Krok 6.3 – prześlij repozytorium

**Cel:** przenieść kod, dane i historię.

**Polecenie:** wpisz nazwę swojej organizacji. Git otworzy okno logowania Microsoft.

```powershell
$Org = 'nazwa-organizacji'
$AzRepo = "https://dev.azure.com/$Org/GuardZilla/_git/GuardZilla"
git --git-dir "$Work\kopia.git" fetch origin
git --git-dir "$Work\kopia.git" push $AzRepo main
```

**Wynik oczekiwany:** `* [new branch] main -> main`. W Azure DevOps w **Repos** → **Files** widać plik `azure-pipelines.yml`.

**Gdy wynik jest inny:** gdy GitHub jest zablokowany, pomiń wiersz z `fetch` i wyślij ostatnią kopię.

### Krok 6.4 – utwórz grupę zmiennych (variable group)

**Cel:** przekazać automatom te same wartości, które miały w GitHub.

**Polecenie:** wykonaj w Azure DevOps: **Pipelines** → **Library** → **+ Variable group**, nazwa `mssoc`.

| Nazwa zmiennej | Wartość | Kłódka (sekret) |
|---|---|---|
| `AZURE_STATIC_WEB_APPS_API_TOKEN` | portal Azure → strona → **Overview** → **Manage deployment token** | tak |
| `AZURE_TENANT_ID`, `AZURE_CLIENT_ID` | plik `zmienne.txt` z kroku 3.2 | nie |
| `DEV_TENANT_ID`, `DEV_CLIENT_ID` | plik `zmienne.txt`, tylko przy drugiej dzierżawie (tenant) | nie |
| `VT_API_KEY`, `ABUSECH_AUTH_KEY`, `GN_API_KEY` | z serwisów, które wydały klucze | tak |

**Wynik oczekiwany:** grupa `mssoc` jest zapisana. Zmiennej, której nie masz, nie dodawaj – automaty pominą tę część.

### Krok 6.5 – połącz Azure DevOps z aplikacją Entra

**Cel:** aplikacja z odczytem danych ufa dziś tylko GitHub. Musi zaufać także Azure DevOps, nadal bez hasła aplikacji (client secret).

**Wymagana rola:** Cloud Application Administrator oraz Privileged Role Administrator albo Global Administrator.

**Polecenie:** najpierw utwórz połączenie usługi (service connection) i zapisz je jako wersję roboczą (draft).

1. **Project settings** → **Service connections** → **New service connection** → **Azure Resource Manager**.
2. Typ tożsamości: **App registration or Managed identity (manual)**, poświadczenie: **Workload identity federation**.
3. Nazwa: `sc-mssoc-main`, **Directory (tenant) ID**: wartość `AZURE_TENANT_ID`.
4. **Subscription Id**: `00000000-0000-0000-0000-000000000000`, **Subscription Name**: `brak`. Aplikacja nie ma roli w Azure.
5. **Application (client) ID**: wartość `AZURE_CLIENT_ID`.
6. Skopiuj **Issuer** i **Subject identifier**, a potem wybierz **Keep as draft**.

Teraz dopisz do aplikacji poświadczenie federacyjne (federated credential). Wklej skopiowane wartości.

```powershell
$Tenant  = 'wartość AZURE_TENANT_ID'
$Issuer  = 'wartość Issuer z połączenia'
$Subject = 'wartość Subject identifier z połączenia'
pwsh -NoProfile -File .\tools\New-FpaReaderApp.ps1 -TenantId $Tenant -Issuer $Issuer -Subject $Subject
```

Wróć do połączenia i wybierz **Finish setup** → **Verify and save**.

**Wynik oczekiwany:** w polu `ficSubject` skrypt pokazuje wklejoną wartość, a połączenie jest zapisane.

**Gdy wynik jest inny:** gdy weryfikacja zgłosi brak subskrypcji, zapisz połączenie bez weryfikacji (strzałka przy przycisku zapisu). Do odczytu z Microsoft Graph rola w Azure nie jest potrzebna.

Dla drugiej dzierżawy (tenant) powtórz krok z nazwą `sc-mssoc-dev`. Do polecenia dodaj `-Name 'MS-SOC Dev tenant reader'` i `-Permissions` z listą uprawnień tej aplikacji. Potem w `azure-pipelines.yml` wpisz tę nazwę przy `devConnection`.

> **Uwaga:** parametr `-Permissions` ustawia całą listę uprawnień aplikacji. Podaj wszystkie obecne, nie tylko nowe. Obecną listę widać w **App registrations** → aplikacja → **API permissions**.

### Krok 6.6 – przygotuj agenta (agent)

**Cel:** mieć komputer, który wykona automaty bez limitu minut.

| Wariant | Kiedy wybrać | Co zrobić |
|---|---|---|
| Własny agent (self-hosted agent, zalecany) | masz maszynę z systemem Linux włączoną stale | zainstaluj agenta i zmień wiersz `pool` |
| Płatny agent Microsoft (Microsoft-hosted agent) | nie chcesz utrzymywać maszyny | **Organization settings** → **Parallel jobs** → kup 1 zadanie |

Dla własnego agenta: **Organization settings** → **Agent pools** → **Default** → **New agent** → **Linux**. Wykonaj na maszynie polecenia, które pokaże strona, a potem doinstaluj narzędzia.

```bash
sudo apt-get update
sudo apt-get install -y git python3 python3-yaml nodejs npm docker.io tesseract-ocr poppler-utils
curl -sL https://aka.ms/InstallAzureCLIDeb | sudo bash
```

Wskaż tego agenta w pliku `azure-pipelines.yml`.

```powershell
Set-Location "$Work\repo"
git remote add azure $AzRepo
$f = "$Work\repo\azure-pipelines.yml"
$y = [IO.File]::ReadAllText($f)
$y = [regex]::Replace($y, '(?m)^  vmImage: ubuntu-latest.*$', '  name: Default')
[IO.File]::WriteAllText($f, $y)
git commit -am 'pipelines: wlasny agent'
git push azure main
```

**Wynik oczekiwany:** agent w puli (agent pool) **Default** ma stan **Online**, a zmiana jest w Azure Repos.

### Krok 6.7 – nadaj automatom prawo zapisu i utwórz potok (pipeline)

**Cel:** automaty zapisują dane w repozytorium. Domyślnie mogą je tylko czytać.

**Polecenie:** wykonaj w Azure DevOps.

1. **Project settings** → **Repositories** → `GuardZilla` → **Security**.
2. Wybierz użytkownika **GuardZilla Build Service** i ustaw **Contribute** oraz **Read** na **Allow**.
3. **Pipelines** → **New pipeline** → **Azure Repos Git** → `GuardZilla` → **Existing Azure Pipelines YAML file** → `/azure-pipelines.yml`.
4. Wybierz **Run**, zostaw `code-refresh.yml` i uruchom.
5. Przy pierwszym uruchomieniu wybierz **Permit** dla grupy zmiennych (variable group) `mssoc` i połączenia usługi (service connection) `sc-mssoc-main`.

**Wynik oczekiwany:** krok **Run the workflows** kończy się wierszem `DONE: code-refresh.yml`, a **Deploy to Azure Static Web Apps** jest zielony.

### Krok 6.8 – sprawdź odczyt z dzierżawy

**Cel:** potwierdzić, że logowanie bez hasła działa z Azure DevOps.

**Polecenie:** **Run pipeline**, w polu workflow wpisz `fpa-tenant.yml`.

**Wynik oczekiwany:** w dzienniku uruchomienia (run log) jest `OK site/data/fpa-tenant.json`, a w **Repos** → **Commits** nowa zmiana `data: tenant snapshot …`.

**Gdy wynik jest inny:** `AADSTS700213` oznacza niezgodny podmiot. Porównaj wiersz `OIDC claims` z dziennika z wartościami z kroku 6.5.

Od tej chwili harmonogramy (schedules) z `azure-pipelines.yml` działają same. Wykonaj jeszcze rozdział 9 i rozdział 10.

## 7. Scenariusz D – z Azure na GitHub albo do nowego repozytorium

Ten sam scenariusz służy do powrotu z Azure DevOps i do założenia nowego repozytorium GitHub.

### Krok 7.1 – zatrzymaj automaty w Azure

**Cel:** uniknąć publikowania z dwóch miejsc.

**Polecenie:** w Azure DevOps: **Pipelines** → potok (pipeline) → menu z trzema kropkami → **Settings** → **Disabled** → **Save**. Pomiń, gdy nie używasz Azure DevOps.

**Wynik oczekiwany:** potok ma oznaczenie **Disabled**.

### Krok 7.2 – wybierz repozytorium docelowe

**Cel:** ustalić, dokąd trafi kod.

| Wariant | Wartość `$NewRepo` | Co dalej |
|---|---|---|
| Powrót do starego repozytorium | `wpiotrw/MS_SOC` | przejdź do kroku 7.3 |
| Nowe repozytorium | własna nazwa | utwórz je poleceniem niżej |

```powershell
$NewRepo = 'wlasciciel/nazwa'
gh repo create $NewRepo --public --description 'Microsoft SOC Brief'
```

**Wynik oczekiwany:** adres nowego repozytorium. Przy powrocie do starego wykonaj tylko pierwszy wiersz z `wpiotrw/MS_SOC`.

> **Uwaga:** repozytorium publiczne ma bezpłatne minuty GitHub Actions i pozwala zadaniom Claude pobierać kod bez logowania. Prywatne wymaga planu z odpowiednią liczbą minut.

### Krok 7.3 – prześlij aktualny kod

**Cel:** przenieść stan z miejsca, w którym portal działał ostatnio.

**Polecenie:** przy powrocie z Azure ustaw `$Source` na adres Azure Repos z kroku 6.3.

```powershell
$Source = "https://github.com/$Repo.git"      # powrót z Azure: $Source = $AzRepo
git clone --bare --branch main --single-branch $Source "$Work\zrodlowe.git"
git --git-dir "$Work\zrodlowe.git" push "https://github.com/$NewRepo.git" main
```

**Wynik oczekiwany:** `main -> main`.

**Gdy wynik jest inny:** `non-fast-forward` oznacza, że w starym repozytorium są nowsze zmiany. Nie wymuszaj zapisu. Porównaj je poleceniem `git log` i połącz ręcznie.

### Krok 7.4 – odtwórz sekrety (secrets) i zmienne (variables)

**Cel:** automaty w nowym repozytorium muszą mieć te same wartości.

**Polecenie:** każde `gh secret set` poprosi o wklejenie wartości, która nie zostanie wyświetlona. Przy powrocie do starego repozytorium sekrety zwykle nadal istnieją – sprawdź `gh secret list`.

```powershell
foreach ($n in $Token, 'VT_API_KEY', 'ABUSECH_AUTH_KEY', 'GN_API_KEY') { "wklej: $n"; gh secret set $n --repo $NewRepo }
```

Gdy wszystkie sekrety są wpisane, skopiuj zmienne.

```powershell
foreach ($v in gh variable list --repo $Repo --json name,value | ConvertFrom-Json) {
  gh variable set $v.name --repo $NewRepo --body $v.value
}
```

**Wynik oczekiwany:** `gh secret list` pokazuje 4 sekrety, a `gh variable list` te same nazwy co plik `zmienne.txt`.

**Gdy wynik jest inny:** gdy starego repozytorium już nie ma, wpisz zmienne ręcznie z pliku `zmienne.txt`.

### Krok 7.5 – zmień nazwę repozytorium w plikach

**Cel:** instrukcje zadań i skrypty odwołują się do nazwy repozytorium. Pomiń przy powrocie do `wpiotrw/MS_SOC`.

**Polecenie:** zamienia nazwę i pokazuje, ile plików zmieniono.

```powershell
git clone "https://github.com/$NewRepo.git" "$Work\nowe"
Set-Location "$Work\nowe"
$old = 'wpiotrw/MS_SOC'
$files = git grep -l $old -- tools routines api azure-pipelines.yml CLAUDE.md README.md docs
foreach ($f in $files) {
  $p = Join-Path $PWD $f
  [IO.File]::WriteAllText($p, [IO.File]::ReadAllText($p).Replace($old, $NewRepo))
}
"zmienione pliki: $($files.Count)"
git commit -am "repozytorium: $NewRepo"
git push origin main
```

**Wynik oczekiwany:** liczba plików większa od 20 i `main -> main`.

### Krok 7.6 – nadaj zaufanie nowemu repozytorium

**Cel:** aplikacja Entra ufa tylko wskazanemu repozytorium. Pomiń przy powrocie do `wpiotrw/MS_SOC`, jeśli stare poświadczenie nadal istnieje.

**Polecenie:** skrypt dopisze nowe poświadczenie federacyjne (federated credential) i zostawi poprzednie.

```powershell
$r = gh api "repos/$NewRepo" | ConvertFrom-Json
$Subject = "repo:$($r.owner.login)@$($r.owner.id)/$($r.name)@$($r.id):ref:refs/heads/main"
$Tenant = gh variable get AZURE_TENANT_ID --repo $NewRepo
pwsh -NoProfile -File .\tools\New-FpaReaderApp.ps1 -TenantId $Tenant -Repo $NewRepo -Subject $Subject
```

**Wynik oczekiwany:** w polu `ficSubject` jest nowa wartość, a przy uprawnieniach `juz nadane`.

**Gdy wynik jest inny:** gdy aplikacja ma dodatkowe uprawnienia, podaj je w `-Permissions`, tak jak w uwadze do kroku 6.5.

### Krok 7.7 – włącz i uruchom automaty

**Cel:** zmiany z Azure mają dopisek `[skip ci]`, więc samo przesłanie kodu niczego nie uruchamia.

**Polecenie:** włącza automaty i uruchamia dwa pierwsze.

```powershell
gh workflow list --repo $NewRepo --all --json id,name,state | ConvertFrom-Json |
  Where-Object state -ne 'active' | ForEach-Object { gh workflow enable $_.id --repo $NewRepo }
gh workflow run fpa-tenant.yml --repo $NewRepo --ref main
gh workflow run code-refresh.yml --repo $NewRepo --ref main
Start-Sleep -Seconds 20
gh run list --repo $NewRepo --limit 5
```

**Wynik oczekiwany:** dwa nowe uruchomienia, po kilku minutach `completed success`. Automat `ms-health.yml` nie ma harmonogramu i tak ma zostać (decyzja właściciela z 21-12-2026).

Wykonaj jeszcze rozdział 9 i rozdział 10.

## 8. Scenariusz E – publikacja awaryjna z komputera

Publikuje ostatnią kopię strony bez GitHub i bez Azure DevOps. Danych nie odświeża.

### Krok 8.1 – przygotuj i wyślij stronę

**Cel:** przywrócić działającą stronę w kilka minut.

**Polecenie:** gdy GitHub nie działa, folder `repo` utwórz z kopii poleceniem z pierwszego wiersza. Token wdrożeniowy (deployment token) weź z portalu Azure: strona → **Overview** → **Manage deployment token**.

```powershell
if (-not (Test-Path "$Work\repo")) { git clone --branch main "$Work\kopia.git" "$Work\repo" }
Set-Location "$Work\repo"
python tools\deploy_prep.py site _deploy
```

Wpisz token. Nie zostanie wyświetlony.

```powershell
$env:SWA_CLI_DEPLOYMENT_TOKEN = Read-Host -MaskInput 'Token wdrożeniowy'
```

Wyślij stronę i usuń token z sesji.

```powershell
npx -y @azure/static-web-apps-cli deploy .\_deploy --api-location .\api --env production
Remove-Item Env:\SWA_CLI_DEPLOYMENT_TOKEN
```

**Wynik oczekiwany:** `Project deployed to https://…`.

**Gdy wynik jest inny:** `deployment_token provided was invalid` oznacza zły albo wymieniony token. Skopiuj go ponownie.

## 9. Zadania Claude po przeniesieniu

Pięć zadań zaplanowanych (scheduled tasks) pisze treść portalu i go pilnuje. Są zapisane na koncie Claude, nie w repozytorium.

| Zadanie | Harmonogram (Warszawa) | Treść polecenia w repozytorium |
|---|---|---|
| MS SOC BRIEF - raport poranny v2 | 07:15 | `routines/poranny.prompt.md` |
| MS SOC BRIEF - analizy po porannym | 09:40 | `routines/po-porannym.prompt.md` |
| MS SOC BRIEF - zmiany v2 | 22:15 | `routines/wieczorny.prompt.md` |
| MS SOC - strażnik GuardZilla | co godzinę, minuta 47 | `routines/straznik.prompt.md` |
| MS SOC - naprawiacz GuardZilla | 01:23, 07:23, 13:23, 19:23 | `routines/naprawiacz.prompt.md` |

### Krok 9.1 – nowe repozytorium GitHub

**Cel:** zadania muszą czytać i zapisywać we właściwym miejscu.

**Polecenie:** wykonaj w ustawieniach.

1. GitHub → **Settings** → **Applications** → **Claude** → **Configure** → dodaj nowe repozytorium.
2. Claude → każde z pięciu zadań → zmień repozytorium źródłowe.
3. Podmień treść polecenia na aktualną z pliku w tabeli. Po kroku 7.5 zawiera już nową nazwę.
4. Uruchom ręcznie strażnika.

**Wynik oczekiwany:** strażnik odpowiada `OK` w pierwszym wierszu.

### Krok 9.2 – repozytorium w Azure DevOps

**Cel:** utrzymać codzienną treść, gdy kod nie jest w GitHub.

Zadania w chmurze Claude są dziś skonfigurowane z repozytorium GitHub. Po scenariuszu C treść przygotowuj z komputera, w Claude Code uruchomionym w folderze repozytorium.

**Polecenie:** najpierw zmień adres repozytorium w instrukcjach zadań.

```powershell
Set-Location "$Work\repo"
git pull azure main
$old = 'https://github.com/wpiotrw/MS_SOC'
foreach ($f in git grep -l $old -- routines) {
  $p = Join-Path $PWD $f
  [IO.File]::WriteAllText($p, [IO.File]::ReadAllText($p).Replace($old, $AzRepo))
}
git commit -am 'zadania: adres Azure Repos'
git push azure main
claude
```

W Claude Code wklej treść z `routines/poranny.prompt.md`.

**Wynik oczekiwany:** w **Repos** → **Commits** jest zmiana `content: raport poranny …`, a potok publikuje stronę.

Strażnik i naprawiacz korzystają z GitHub Actions i zgłoszeń GitHub. W Azure DevOps nie działają, więc zostaw je wstrzymane. O błędach potoku powiadomi Azure DevOps: **User settings** → **Notifications**.

## 10. Weryfikacja

### Krok 10.1 – sprawdź stronę

**Cel:** potwierdzić, że wszystkie części portalu odpowiadają i mają świeże dane.

**Polecenie:** działa po każdym scenariuszu.

```powershell
foreach ($u in '/', '/diff/', '/week/', '/feed.xml', '/kql/index.json', '/data/tabchg/index.json', '/api/ms-status') {
  $r = Invoke-WebRequest "$Site$u" -UseBasicParsing -SkipHttpErrorCheck -TimeoutSec 90
  '{0,-26} {1}  {2,8} KB' -f $u, $r.StatusCode, [math]::Round($r.RawContentLength / 1KB)
}
$d = Invoke-RestMethod "$Site/data/tabchg/index.json"
"dane z dnia: $($d.day)"
$c = (Invoke-WebRequest "$Site/" -UseBasicParsing).Headers['Content-Security-Policy']
"nagłówki bezpieczeństwa: $(if ($c) { 'są' } else { 'BRAK' })"
```

**Wynik oczekiwany:** siedem razy kod `200`, data dzisiejsza albo wczorajsza i nagłówki `są`.

### Krok 10.2 – sprawdź automaty

**Cel:** upewnić się, że dane będą się odświeżać.

- GitHub: `gh run list --repo $Repo --limit 15` pokazuje `success`.
- Azure DevOps: w **Pipelines** ostatnie uruchomienia są zielone.
- Portal: w zakładce **About**, ramka **Data freshness** nie pokazuje opóźnień.

**Wynik oczekiwany:** po dobie każde z powyższych miejsc ma nowe wpisy.

## 11. Wycofanie

Wycofaj zmianę, gdy strona nie działa dłużej niż godzinę albo dane nie odświeżają się przez dobę.

| Scenariusz | Jak wrócić |
|---|---|
| A | ustaw poprzednie `AZURE_TENANT_ID` i `AZURE_CLIENT_ID` z pliku `zmienne.txt`, uruchom `fpa-tenant.yml` |
| B | przywróć poprzedni rekord CNAME i poprzedni token wdrożeniowy (deployment token) w sekrecie; w wariancie 2 dodaj też domenę ponownie na starej stronie |
| C | wyłącz potok (pipeline) w Azure DevOps, wykonaj scenariusz D z `$NewRepo = 'wpiotrw/MS_SOC'` |
| D | wyłącz automaty w nowym repozytorium, włącz je w poprzednim miejscu |

> **Uwaga:** przed powrotem zawsze zatrzymaj automaty w miejscu, które opuszczasz. Dane zapisane tam po przeniesieniu przenieś krokiem 7.3.

## 12. Rozwiązywanie problemów

| Objaw | Przyczyna | Co zrobić |
|---|---|---|
| `AADSTS700213` w odczycie z dzierżawy (tenant) | podmiot (subject) tokenu nie pasuje do poświadczenia federacyjnego (federated credential) aplikacji | porównaj wiersz `OIDC claims` z wartością w **Certificates & secrets** → **Federated credentials** |
| `AADSTS700238` | nowa dzierżawa (tenant) nie dopuszcza wystawcy (issuer) Azure DevOps | administrator musi dopuścić federację dla tej organizacji |
| `No hosted parallelism has been purchased` | organizacja nie ma bezpłatnej puli | połącz ją z subskrypcją (krok 6.1) albo użyj własnego agenta |
| `TF401027 … GenericContribute` | automaty nie mają prawa zapisu | krok 6.7, punkt 2 |
| Potok kończy się po 60 minutach | limit bezpłatnego agenta | własny albo płatny agent (krok 6.6) |
| `refusing to allow … workflow` przy `git push` | logowanie bez zakresu `workflow` | `gh auth refresh --scopes workflow`, potem `gh auth setup-git` |
| Domena w stanie **Validating** ponad godzinę | rekord CAA nie dopuszcza DigiCert albo rekord TXT ma złą nazwę | sprawdź CAA i nazwę `_dnsauth.guardzilla` |
| Strona działa, dane są stare | działa publikacja, ale nie zadania z danymi | sprawdź krok 10.2 |
| Bramka zgłasza błąd 104 | strona ma jeszcze wczorajszy brief | nic nie rób, następny brief to naprawi |

## 13. Co sprawdzono, a czego nie

Stan na 26-12-2026.

| Element | Stan |
|---|---|
| `tools/run_workflow.py`: Roadmap, M365 endpoints, kampanie, odświeżenie strony | sprawdzone na kopii repozytorium, z zapisem i przygotowaniem strony |
| Pośrednik logowania dla Azure DevOps | sprawdzony tylko na atrapie usługi Microsoft |
| Składnia bloków PowerShell | sprawdzona w PowerShell 7 |
| Kroki 3.2, 4.1 i 10.1 | wykonane na działającym portalu, tylko odczyt |
| Kopia z kroku 3.1 i zamiana nazwy z kroku 7.5 | wykonane na kopii repozytorium na komputerze właściciela |
| Przygotowanie strony w kroku 8.1 | sprawdzone; wysłania z prawdziwym tokenem nie wykonano |
| Scenariusz B i C w prawdziwym Azure | **nie wykonano**; polecenia i ekrany według dokumentacji Microsoft |
| Zadania Claude z Azure Repos (krok 9.2) | **nie wykonano** |

Pierwsze przeniesienie wykonaj jako próbę: w scenariuszu B na adresie `azurestaticapps.net`, przed zmianą DNS. W scenariuszu C do grupy `mssoc` wpisz najpierw token strony próbnej.

## 14. Słownik

| Termin lub skrót | Znaczenie |
|---|---|
| Agent (agent) | komputer, który wykonuje potok; własny (self-hosted) albo Microsoft (Microsoft-hosted) |
| API | interfejs programistyczny; tu: adresy `/api/…` portalu |
| CAA | rekord DNS wskazujący, kto może wystawić certyfikat |
| CNAME, TXT | rekordy DNS: alias adresu i tekst, np. kod potwierdzenia domeny |
| DNS | system nazw domenowych |
| Domena własna (custom domain) | własny adres strony zamiast `azurestaticapps.net` |
| Dzierżawa (tenant) | wydzielone środowisko organizacji w Microsoft Entra ID |
| GB, MB | gigabajt i megabajt, jednostki rozmiaru |
| Grupa zasobów (resource group) | folder, w którym leżą zasoby Azure |
| Grupa zmiennych (variable group) | zestaw wartości i sekretów dla potoku w Azure DevOps |
| IOC | wskaźnik ataku, np. adres IP albo domena (indicator of compromise) |
| M365 | Microsoft 365 |
| MS SOC BRIEF | nazwa zadań Claude: przegląd zmian Microsoft dla zespołu bezpieczeństwa (Security Operations Center) |
| OVH | dostawca domeny i strefy DNS |
| Połączenie usługi (service connection) | wpis w Azure DevOps, przez który potok loguje się do Entra ID |
| Podmiot (subject) | wartość w tokenie, która wskazuje, kto się loguje |
| Poświadczenie federacyjne (federated credential) | zaufanie aplikacji do tokenów innego systemu, bez hasła |
| Potok (pipeline) | zestaw automatycznych zadań w Azure DevOps |
| Rejestracja aplikacji (app registration) | tożsamość aplikacji w Entra ID, tu: tylko odczyt danych |
| Statyczna aplikacja internetowa (Static Web App) | zasób Azure, w którym działa strona portalu |
| Subskrypcja (subscription) | umowa rozliczeniowa, w której powstają zasoby Azure |
| Token wdrożeniowy (deployment token) | klucz, który pozwala publikować stronę |
| Workflow | opis automatycznego zadania w GitHub Actions |
| YAML | format plików, w których zapisane są workflow i potoki |

## 15. Źródła Microsoft

Odczyt 26-12-2026.

- [Custom domains with Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/custom-domain) – przenoszenie domeny, numer w adresie
- [Quotas in Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/quotas) – limity planów
- [New-AzStaticWebApp](https://learn.microsoft.com/powershell/module/az.websites/new-azstaticwebapp) i [operacja listStaticSiteSecrets](https://learn.microsoft.com/javascript/api/@azure/arm-appservice/staticsitesoperations)
- [Deploy with the Static Web Apps CLI](https://learn.microsoft.com/azure/static-web-apps/static-web-apps-cli-deploy)
- [Custom authentication: manage roles](https://learn.microsoft.com/azure/static-web-apps/authentication-custom) – zaproszenie do roli
- [Import a Git repository](https://learn.microsoft.com/azure/devops/repos/git/import-git-repository) i [Git limits](https://learn.microsoft.com/azure/devops/repos/git/limits)
- [Configure and pay for parallel jobs](https://learn.microsoft.com/azure/devops/pipelines/licensing/concurrent-jobs) – 1800 minut i limit 60 minut
- [Manually set a workload identity service connection](https://learn.microsoft.com/azure/devops/pipelines/release/configure-workload-identity)
- [AzureCLI@3](https://learn.microsoft.com/azure/devops/pipelines/tasks/reference/azure-cli-v3) – połączenie bez subskrypcji
- [Sprint 240: System.OidcRequestUri](https://learn.microsoft.com/azure/devops/release-notes/2024/pipelines/sprint-240-update) – token dla własnego skryptu
- [Run Git commands in pipeline scripts](https://learn.microsoft.com/azure/devops/pipelines/scripts/git-commands) – prawo zapisu dla Build Service
- [AzureStaticWebApp@0](https://learn.microsoft.com/azure/devops/pipelines/tasks/reference/azure-static-web-app-v0)
