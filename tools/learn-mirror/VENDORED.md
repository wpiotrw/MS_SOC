# learn-mirror — kopia narzędzia w repozytorium MS_SOC

| Pole | Wartość |
|---|---|
| Źródło | https://github.com/merill/learn-mirror |
| Commit | `4f6c802dd18d00a99397504b8872ae0841ac5c38` (2026-09-28) |
| Licencja | MIT, © 2026 Merill Fernando — plik `LICENSE` obok |
| Skopiowano | 2026-09-29 |

**Zmiany własne (§5ju, 30 XII 2026)** — przy aktualizacji trzeba je przenieść albo sprawdzić, czy autor ma już odpowiednik:
Learn od ok. 5 XII 2026 nie podaje `source_path`, więc ścieżka pochodzi z rejestru `state.json`, a dla nowych stron
z folderu sąsiednich adresów (`neighbourFolders`, `derivedPathFor`); strona nieopublikowana ponownie albo o tej samej
treści (`sameBody`) zachowuje swój plik mimo nowego formatu nagłówka;
dwa adresy tej samej strony różniące się wielkością liter dają jeden plik (§5jw).

Plik `learn-mirror.js` jest poza tym kopią oryginału, żeby portal nie zależał od dostępności cudzego
repozytorium ani akcji `merill/learn-mirror@v1`. Aktualizacja: pobrać nowszy `learn-mirror.js`,
podmienić, wpisać commit i datę w tabeli, uruchomić workflow `learn-mirror.yml` ręcznie.
