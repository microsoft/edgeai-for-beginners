# Skrypty warsztatowe

Ten katalog zawiera skrypty automatyzujące i pomocnicze, które służą do utrzymania jakości i spójności materiałów warsztatowych.

## Zawartość

| Plik | Przeznaczenie |
|------|---------|
| `lint_markdown_cli.py` | Sprawdza bloki kodu Markdown, aby blokować przestarzałe wzorce poleceń Foundry Local CLI. |
| `export_benchmark_markdown.py` | Uruchamia test porównawczy opóźnień wielu modeli i generuje raporty w formatach Markdown i JSON. |

## 1. Linter wzorców CLI w Markdown

`lint_markdown_cli.py` skanuje wszystkie pliki inne niż tłumaczenia `.md` w poszukiwaniu niedozwolonych wzorców poleceń Foundry Local CLI **wewnątrz bloków kodu** (``` ... ```). W zwykłym tekście informacyjnym nadal można wspominać o przestarzałych poleceniach w kontekście historycznym.

### Przestarzałe wzorce (Blokowane wewnątrz bloków kodu)

Linter blokuje przestarzałe wzorce CLI. Zamiast nich używaj nowoczesnych alternatyw.

### Wymagane zamienniki
| Przestarzałe | Użyj zamiast tego |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | skrypt testu porównawczego i narzędzia systemowe (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Kody zakończenia
| Kod | Znaczenie |
|------|---------|
| 0 | Nie wykryto naruszeń |
| 1 | Znaleziono co najmniej jeden przestarzały wzorzec |

### Uruchamianie lokalnie
Z katalogu głównego repozytorium (zalecane):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Hak pre-commit (Opcjonalny)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Blokuje to zatwierdzanie zmian wprowadzających przestarzałe wzorce.

### Integracja z CI
Przepływ pracy GitHub Action (`.github/workflows/markdown-cli-lint.yml`) uruchamia linter przy każdym wypchnięciu zmian i każdym żądaniu ściągnięcia do gałęzi `main` oraz `Reactor` . Nieudane zadania należy naprawić przed scaleniem.

### Dodawanie nowych przestarzałych wzorców
1. Otwórz `lint_markdown_cli.py`.
2. Dodaj krotkę `(regex, suggestion)` do listy `DEPRECATED` . Użyj surowego ciągu znaków i uwzględnij `\b` granice słów, jeśli to stosowne.
3. Uruchom linter lokalnie, aby sprawdzić wykrywanie.
4. Zatwierdź zmiany i wypchnij je; CI będzie egzekwować nową regułę.

Przykładowy wpis:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Zezwalanie na wzmianki objaśniające
Ponieważ egzekwowane są tylko bloki kodu, możesz bezpiecznie opisywać przestarzałe polecenia w zwykłym tekście. Jeśli *musisz* pokazać je w bloku kodu dla kontrastu, dodaj blok kodu **bez** potrójnych znaków backtick (np. użyj wcięcia lub cudzysłowu) albo przepisz je w formie pseudokodu.

### Pomijanie określonych plików (Zaawansowane)
W razie potrzeby umieść starsze przykłady w osobnym pliku poza repozytorium lub podczas pracy nadaj im inne rozszerzenie. Przetłumaczone kopie są celowo pomijane automatycznie (w przypadku ścieżek zawierających `translations`).

### Rozwiązywanie problemów
| Problem | Przyczyna | Rozwiązanie |
|-------|-------|-----------|
| Linter zgłasza zmieniony wiersz | Zbyt szerokie wyrażenie regularne | Zawęź wzorzec, dodając granicę słowa (`\b`) lub kotwice |
| CI kończy się niepowodzeniem, ale lokalnie działa | Inna wersja Pythona lub niezatwierdzone zmiany | Uruchom ponownie lokalnie, upewnij się, że katalog roboczy jest czysty, i sprawdź wersję Pythona używaną w przepływie pracy (3.11) |
| Konieczność tymczasowego obejścia | Awaryjna poprawka | Zastosuj poprawkę od razu potem; rozważ użycie tymczasowej gałęzi i późniejszego żądania ściągnięcia (unikaj dodawania przełączników obejścia) |

### Uzasadnienie
Utrzymywanie dokumentacji w zgodzie z *aktualnym* stabilnym zestawem funkcji CLI zapobiega problemom podczas warsztatów, ogranicza dezorientację uczestników i centralizuje pomiary wydajności w utrzymywanych skryptach Pythona zamiast w zmieniających się podpoleceniach CLI.

---
Utrzymywane jako część zestawu narzędzi do kontroli jakości warsztatów. Aby zaproponować usprawnienia (np. sugestie automatycznych poprawek lub generowanie raportów HTML), zgłoś problem lub prześlij żądanie ściągnięcia.

## 2. Skrypt do walidacji przykładów

`validate_samples.py` sprawdza składnię, importy i zgodność z dobrymi praktykami we wszystkich przykładowych plikach Pythona.

### Użycie
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### Co sprawdza
- ✅ Poprawność składni Pythona
- ✅ Obecność wymaganych importów
- ✅ Implementację obsługi błędów (tryb szczegółowy)
- ✅ Użycie wskazówek typów (tryb szczegółowy)
- ✅ Dokumentację funkcji (tryb szczegółowy)
- ✅ Linki do dokumentacji SDK (tryb szczegółowy)

### Zmienne środowiskowe
- `SKIP_IMPORT_CHECK=1` - Pomiń walidację importów
- `SKIP_SYNTAX_CHECK=1` - Pomiń walidację składni

### Kody zakończenia
- `0` - Wszystkie przykłady przeszły walidację
- `1` - Co najmniej jeden przykład nie przeszedł walidacji

## 3. Uruchamiacz testów przykładów

`test_samples.py` uruchamia testy dymne wszystkich przykładów, aby sprawdzić, czy wykonują się bez błędów.

### Użycie
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### Wymagania wstępne
- Uruchomiona usługa Foundry Local: `foundry server start`
- Załadowane modele: `foundry run phi-4-mini`
- Zainstalowane zależności: `pip install -r requirements.txt`

### Co sprawdza
- ✅ Przykład można uruchomić bez błędów w czasie wykonywania
- ✅ Generowane są wymagane dane wyjściowe
- ✅ Prawidłowa obsługa błędów w razie niepowodzenia
- ✅ Wydajność (czas wykonania)

### Zmienne środowiskowe
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Model używany do testów
- `TEST_TIMEOUT=30` - Limit czasu w sekundach dla każdego przykładu

### Oczekiwane niepowodzenia
Niektóre testy mogą kończyć się niepowodzeniem, jeśli opcjonalne zależności nie są zainstalowane (np. `ragas`, `sentence-transformers`). Zainstaluj za pomocą:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Kody zakończenia
- `0` - Wszystkie testy zakończyły się pomyślnie
- `1` - Co najmniej jeden test zakończył się niepowodzeniem

## 4. Eksporter raportów Markdown z testów porównawczych

Skrypt: `export_benchmark_markdown.py`

Generuje powtarzalną tabelę wydajności dla zestawu modeli.

### Użycie
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Dane wyjściowe
| Plik | Opis |
|------|-------------|
| `benchmark_report.md` | Tabela Markdown (średnia, p95, tokeny/sek., opcjonalnie czas do pierwszego tokena) |
| `benchmark_report.json` | Surowa tablica metryk do porównywania i przechowywania historii |

### Opcje
| Flaga | Opis | Domyślnie |
|------|-------------|---------|
| `--models` | Aliasy modeli rozdzielone przecinkami | (wymagane) |
| `--prompt` | Polecenie używane w każdej rundzie | (wymagane) |
| `--rounds` | Liczba rund dla każdego modelu | 3 |
| `--output` | Plik wyjściowy Markdown | `benchmark_report.md` |
| `--json` | Plik wyjściowy JSON | `benchmark_report.json` |
| `--fail-on-empty` | Niezerowy kod zakończenia, jeśli wszystkie testy porównawcze zakończą się niepowodzeniem | wyłączone |

Zmienna środowiskowa `BENCH_STREAM=1` dodaje pomiar opóźnienia do pierwszego tokena.

### Uwagi
- Wykorzystuje ponownie `workshop_utils` w celu zapewnienia spójnego inicjowania modeli i buforowania.
- Jeśli skrypt zostanie uruchomiony z innego katalogu roboczego, podejmie próbę użycia ścieżek zapasowych, aby znaleźć `workshop_utils`.
- Aby porównać GPU: uruchom raz, włącz akcelerację w konfiguracji CLI, uruchom ponownie i porównaj pliki JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->