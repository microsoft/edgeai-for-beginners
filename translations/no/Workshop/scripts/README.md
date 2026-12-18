# Verkstedskript

Denne katalogen inneholder automatiserings- og støtte-skript som brukes til å opprettholde kvalitet og konsistens i verkstedmateriellet.

## Innhold

| Fil | Formål |
|------|---------|
| `lint_markdown_cli.py` | Kontrollerer Markdown-kodeblokker for å blokkere utdaterte Foundry Local CLI-kommandomønstre. |
| `export_benchmark_markdown.py` | Kjører en ytelsesmåling av flere modeller og genererer Markdown- og JSON-rapporter. |

## 1. Linter for Markdown CLI-mønstre

`lint_markdown_cli.py` skanner alle ikke-oversettelses- `.md` filer etter forbudte Foundry Local CLI-mønstre **inne i kodeblokker** (``` ... ```). Informasjonstekst kan fremdeles omtale utdaterte kommandoer for historisk kontekst.

### Utdaterte mønstre (Blokkeres i kodeblokker)

Linteren blokkerer utdaterte CLI-mønstre. Bruk moderne alternativer i stedet.

### Nødvendige erstatninger
| Utdatert | Bruk i stedet |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Benchmarkskript + systemverktøy (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Avslutningskoder
| Kode | Betydning |
|------|---------|
| 0 | Ingen brudd oppdaget |
| 1 | Ett eller flere utdaterte mønstre ble funnet |

### Kjøre lokalt
Fra roten av repositoriet (anbefalt):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Pre-commit-krok (Valgfritt)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Dette blokkerer commits som innfører utdaterte mønstre.

### CI-integrering
En GitHub Actions-arbeidsflyt (`.github/workflows/markdown-cli-lint.yml`) kjører linteren ved hver push og pull request til `main` og `Reactor` -grenene. Jobber som feiler, må rettes før sammenslåing.

### Legge til nye utdaterte mønstre
1. Åpne `lint_markdown_cli.py`.
2. Legg til en tupel `(regex, suggestion)` i `DEPRECATED` listen. Bruk en rå streng og inkluder `\b` ordgrenser der det passer.
3. Kjør linteren lokalt for å kontrollere at mønsteret oppdages.
4. Commit og push; CI håndhever den nye regelen.

Eksempel på tillegg:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Tillate forklarende omtaler
Siden bare kodeblokker håndheves, kan du trygt beskrive utdaterte kommandoer i løpende tekst. Hvis du *må* vise dem i en kodeblokk for kontrast, kan du legge til en kodeblokk **uten** tre gravistegn (for eksempel ved å rykke inn eller bruke anførselstegn) eller skrive dem om i pseudokodeform.

### Hoppe over bestemte filer (Avansert)
Om nødvendig kan du legge eldre eksempler i en separat fil utenfor repositoriet eller gi dem en annen filtype mens du utarbeider dem. Bevisste unntak for oversatte kopier gjøres automatisk (baner som inneholder `translations`).

### Feilsøking
| Problem | Årsak | Løsning |
|-------|-------|-----------|
| Linteren flagger en linje du har oppdatert | For bredt regex-mønster | Begrens mønsteret med en ekstra ordgrense (`\b`) eller anker |
| CI feiler, men lokal kjøring lykkes | Ulik Python-versjon eller endringer som ikke er committet | Kjør lokalt på nytt, kontroller at arbeidsområdet er rent, og sjekk hvilken Python-versjon arbeidsflyten bruker (3.11) |
| Må omgås midlertidig | Nødretting | Bruk rettelsen umiddelbart etterpå; vurder å bruke en midlertidig gren og følge opp med en PR (unngå å legge til omgåelsesbrytere) |

### Begrunnelse
Ved å holde dokumentasjonen i tråd med *det nåværende* stabile CLI-grensesnittet unngår man friksjon i verkstedet og forvirring blant deltakerne, og ytelsesmåling samles i vedlikeholdte Python-skript i stedet for å spre seg over CLI-underkommandoer som endres over tid.

---
Vedlikeholdes som en del av verktøykjeden for verkstedkvalitet. For forbedringer (for eksempel forslag til automatisk retting eller generering av HTML-rapporter), opprett en sak eller send inn en PR.

## 2. Skript for validering av eksempler

`validate_samples.py` validerer alle Python-eksempelfiler med hensyn til syntaks, importer og samsvar med beste praksis.

### Bruk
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

### Dette kontrolleres
- ✅ Gyldig Python-syntaks
- ✅ Nødvendige importer er til stede
- ✅ Implementering av feilhåndtering (detaljert modus)
- ✅ Bruk av typehint (detaljert modus)
- ✅ Funksjonsdokumentasjon (detaljert modus)
- ✅ SDK-referanselenker (detaljert modus)

### Miljøvariabler
- `SKIP_IMPORT_CHECK=1` - Hopp over validering av importer
- `SKIP_SYNTAX_CHECK=1` - Hopp over syntaksvalidering

### Avslutningskoder
- `0` - Alle eksempler besto valideringen
- `1` - Ett eller flere eksempler besto ikke valideringen

## 3. Testkjører for eksempler

`test_samples.py` kjører enkle tester på alle eksempler for å kontrollere at de kan kjøres uten feil.

### Bruk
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

### Forutsetninger
- Foundry Local-tjenesten kjører: `foundry server start`
- Modeller er lastet inn: `foundry run phi-4-mini`
- Avhengigheter er installert: `pip install -r requirements.txt`

### Dette testes
- ✅ Eksempelet kan kjøres uten kjøretidsfeil
- ✅ Nødvendig utdata genereres
- ✅ Riktig feilhåndtering ved feil
- ✅ Ytelse (kjøretid)

### Miljøvariabler
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Modell som skal brukes til testing
- `TEST_TIMEOUT=30` - Tidsavbrudd per eksempel i sekunder

### Forventede feil
Noen tester kan feile hvis valgfrie avhengigheter ikke er installert (for eksempel `ragas`, `sentence-transformers`). Installer med:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Avslutningskoder
- `0` - Alle tester besto
- `1` - Én eller flere tester feilet

## 4. Eksportør for benchmark til Markdown

Skript: `export_benchmark_markdown.py`

Genererer en reproduserbar ytelsestabell for et sett med modeller.

### Bruk
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Utdata
| Fil | Beskrivelse |
|------|-------------|
| `benchmark_report.md` | Markdown-tabell (gjennomsnitt, p95, tokens/sek, valgfritt første token) |
| `benchmark_report.json` | Rå måleverdier for sammenligning og historikk |

### Alternativer
| Flagg | Beskrivelse | Standard |
|------|-------------|---------|
| `--models` | Kommaseparerte modellaliaser | (påkrevd) |
| `--prompt` | Spørsmålet som brukes i hver runde | (påkrevd) |
| `--rounds` | Runder per modell | 3 |
| `--output` | Markdown-utdatafil | `benchmark_report.md` |
| `--json` | JSON-utdatafil | `benchmark_report.json` |
| `--fail-on-empty` | Avslutt med feilkode hvis alle benchmarkkjøringene feiler | av |

Miljøvariabelen `BENCH_STREAM=1` legger til måling av ventetid til første token.

### Merknader
- Gjenbruker `workshop_utils` for å sikre konsistent oppstart av modeller og mellomlagring.
- Hvis skriptet kjøres fra en annen arbeidskatalog, prøver det alternative baner for å finne `workshop_utils`.
- For GPU-sammenligning: Kjør én gang, aktiver akselerasjon via CLI-konfigurasjonen, kjør på nytt og sammenlign JSON-filene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->