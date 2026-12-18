# Workshoppenscripts

Deze map bevat automatiserings- en ondersteuningsscripts die worden gebruikt om de kwaliteit en consistentie van het workshopmateriaal te waarborgen.

## Inhoud

| Bestand | Doel |
|------|---------|
| `lint_markdown_cli.py` | Controleert Markdown-codeblokken op verouderde Foundry Local CLI-opdrachtpatronen. |
| `export_benchmark_markdown.py` | Voert een latentieb benchmark met meerdere modellen uit en genereert Markdown- en JSON-rapporten. |

## 1. Linter voor Markdown-CLI-patronen

`lint_markdown_cli.py` scant alle niet-vertaalde `.md` bestanden op niet-toegestane Foundry Local CLI-patronen **binnen afgebakende codeblokken** (``` ... ```). Informatieve tekst kan verouderde opdrachten nog steeds noemen om historische context te bieden.

### Verouderde patronen (Geblokkeerd binnen codeblokken)

De linter blokkeert verouderde CLI-patronen. Gebruik in plaats daarvan moderne alternatieven.

### Vereiste vervangingen
| Verouderd | Gebruik in plaats daarvan |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Benchmarkscript + systeemtools (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Afsluitcodes
| Code | Betekenis |
|------|---------|
| 0 | Geen overtredingen gevonden |
| 1 | Een of meer verouderde patronen gevonden |

### Lokaal uitvoeren
Vanaf de hoofdmap van de repository (aanbevolen):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Pre-commit-hook (Optioneel)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Dit blokkeert commits die verouderde patronen introduceren.

### CI-integratie
Een GitHub Actions-workflow (`.github/workflows/markdown-cli-lint.yml`) voert de linter uit bij elke push en pullrequest naar de `main` en `Reactor` branches. Mislukte taken moeten worden opgelost voordat er wordt samengevoegd.

### Nieuwe verouderde patronen toevoegen
1. Open `lint_markdown_cli.py`.
2. Voeg een tuple toe `(regex, suggestion)` aan de `DEPRECATED` lijst. Gebruik een raw string en voeg `\b` woordgrenzen toe waar dat gepast is.
3. Voer de linter lokaal uit om te controleren of het patroon wordt gedetecteerd.
4. Commit en push; CI dwingt de nieuwe regel af.

Voorbeeld van een toevoeging:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Toelichtende vermeldingen toestaan
Omdat alleen afgebakende codeblokken worden gecontroleerd, kun je verouderde opdrachten veilig in lopende tekst beschrijven. Als je *moet* ze ter vergelijking in een codeblok tonen, voeg dan een codeblok toe **zonder** drie backticks (bijvoorbeeld door in te springen of te citeren) of herschrijf de tekst in pseudovorm.

### Specifieke bestanden overslaan (Geavanceerd)
Indien nodig kun je verouderde voorbeelden in een apart bestand buiten de repository plaatsen of tijdens het schrijven een andere bestandsextensie gebruiken. Opzettelijke uitzonderingen voor vertaalde kopieën worden automatisch overgeslagen (paden met `translations`).

### Probleemoplossing
| Probleem | Oorzaak | Oplossing |
|-------|-------|-----------|
| De linter markeert een regel die je hebt bijgewerkt | Regex is te breed | Beperk het patroon met een extra woordgrens (`\b`) of ankers |
| CI mislukt, maar lokaal slaagt de controle | Andere Python-versie of niet-gecommitte wijzigingen | Voer de controle lokaal opnieuw uit, zorg dat de werkboom schoon is en controleer de Python-versie van de workflow (3.11) |
| Tijdelijk omzeilen nodig | Noodreparatie | Pas de oplossing direct daarna toe; overweeg een tijdelijke branch en een vervolgpullrequest (voeg geen omzeilingsschakelaars toe) |

### Reden
Documentatie afstemmen op het *huidige* stabiele CLI-oppervlak voorkomt problemen tijdens workshops, voorkomt verwarring bij cursisten en centraliseert prestatiemetingen met onderhouden Python-scripts in plaats van steeds verder uiteenlopende CLI-subopdrachten.

---
Onderhouden als onderdeel van de kwaliteitstoolchain voor workshops. Voor verbeteringen (bijvoorbeeld suggesties voor automatische reparaties of het genereren van HTML-rapporten), open je een issue of dien je een PR in.

## 2. Script voor voorbeeldvalidatie

`validate_samples.py` valideert alle Python-voorbeeldbestanden op syntaxis, imports en naleving van best practices.

### Gebruik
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

### Wat wordt gecontroleerd
- ✅ Geldige Python-syntaxis
- ✅ Vereiste imports aanwezig
- ✅ Foutafhandeling geïmplementeerd (uitgebreide modus)
- ✅ Typehints gebruikt (uitgebreide modus)
- ✅ Docstrings voor functies (uitgebreide modus)
- ✅ SDK-verwijzingen (uitgebreide modus)

### Omgevingsvariabelen
- `SKIP_IMPORT_CHECK=1` - Importvalidatie overslaan
- `SKIP_SYNTAX_CHECK=1` - Syntaxisvalidatie overslaan

### Afsluitcodes
- `0` - Alle voorbeelden zijn geslaagd voor de validatie
- `1` - Een of meer voorbeelden zijn niet geslaagd

## 3. Testrunner voor voorbeelden

`test_samples.py` voert rooktests uit op alle voorbeelden om te controleren of ze zonder fouten worden uitgevoerd.

### Gebruik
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

### Vereisten
- Foundry Local-service actief: `foundry server start`
- Modellen geladen: `foundry run phi-4-mini`
- Afhankelijkheden geïnstalleerd: `pip install -r requirements.txt`

### Wat wordt getest
- ✅ Voorbeeld kan worden uitgevoerd zonder runtimefouten
- ✅ Vereiste uitvoer wordt gegenereerd
- ✅ Foutafhandeling bij mislukking
- ✅ Prestaties (uitvoeringstijd)

### Omgevingsvariabelen
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Te gebruiken model voor tests
- `TEST_TIMEOUT=30` - Time-out in seconden per voorbeeld

### Verwachte mislukkingen
Sommige tests mislukken mogelijk als optionele afhankelijkheden niet zijn geïnstalleerd (bijvoorbeeld `ragas`, `sentence-transformers`). Installeren met:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Afsluitcodes
- `0` - Alle tests zijn geslaagd
- `1` - Een of meer tests zijn mislukt

## 4. Exporter voor benchmarkresultaten naar Markdown

Script: `export_benchmark_markdown.py`

Genereert een reproduceerbare prestatietabel voor een reeks modellen.

### Gebruik
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Uitvoer
| Bestand | Beschrijving |
|------|-------------|
| `benchmark_report.md` | Markdown-tabel (gemiddelde, p95, tokens/sec, optioneel eerste token) |
| `benchmark_report.json` | Ruwe meetwaardenarray voor verschillen en geschiedenis |

### Opties
| Vlag | Beschrijving | Standaard |
|------|-------------|---------|
| `--models` | Aliassen van modellen, gescheiden door komma's | (vereist) |
| `--prompt` | Prompt die elke ronde wordt gebruikt | (vereist) |
| `--rounds` | Rondes per model | 3 |
| `--output` | Uitvoerbestand in Markdown | `benchmark_report.md` |
| `--json` | JSON-uitvoerbestand | `benchmark_report.json` |
| `--fail-on-empty` | Niet-nul afsluitcode als alle benchmarks mislukken | uit |

Omgevingsvariabele `BENCH_STREAM=1` voegt een meting van de latentie tot het eerste token toe.

### Opmerkingen
- Gebruikt opnieuw `workshop_utils` voor consistente initialisatie en caching van modellen.
- Als het script vanuit een andere werkmap wordt uitgevoerd, probeert het alternatieve paden om `workshop_utils`.
- te vinden. Voer voor een GPU-vergelijking het script eenmaal uit, schakel versnelling in via de CLI-configuratie, voer het opnieuw uit en vergelijk de JSON-bestanden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->