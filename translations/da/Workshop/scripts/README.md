# Workshop-scripts

Denne mappe indeholder automatiserings- og hjælpescripts, der bruges til at sikre kvalitet og ensartethed på tværs af Workshop-materialerne.

## Indhold

| Fil | Formål |
|------|---------|
| `lint_markdown_cli.py` | Kontrollerer Markdown-kodeblokke for at blokere forældede Foundry Local CLI-kommandomønstre. |
| `export_benchmark_markdown.py` | Kører en latency-benchmark med flere modeller og genererer rapporter i Markdown- og JSON-format. |

## 1. Linter til Markdown-CLI-mønstre

`lint_markdown_cli.py` scanner alle filer, der ikke er oversættelser `.md` for ikke-tilladte Foundry Local CLI-mønstre **inde i indrammede kodeblokke** (``` ... ```). Informerende prosa må stadig omtale forældede kommandoer af historiske årsager.

### Forældede mønstre (Blokeres i indrammede kodeblokke)

Linteren blokerer forældede CLI-mønstre. Brug moderne alternativer i stedet.

### Påkrævede erstatninger
| Forældet | Brug i stedet |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Benchmark-script + systemværktøjer (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Afslutningskoder
| Kode | Betydning |
|------|---------|
| 0 | Ingen overtrædelser fundet |
| 1 | Et eller flere forældede mønstre fundet |

### Kørsel lokalt
Fra repository-roden (anbefalet):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Pre-commit-hook (Valgfrit)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Dette blokerer commits, der indfører forældede mønstre.

### CI-integration
En GitHub Actions-arbejdsgang (`.github/workflows/markdown-cli-lint.yml`) kører linteren ved hver push og pull request til `main` og `Reactor` branches. Fejlslagne jobs skal rettes, før der kan flettes.

### Tilføjelse af nye forældede mønstre
1. Åbn `lint_markdown_cli.py`.
2. Tilføj et tuple `(regex, suggestion)` til `DEPRECATED` listen. Brug en raw string, og medtag `\b` ordgrænser, hvor det er relevant.
3. Kør linteren lokalt for at bekræfte, at mønstret registreres.
4. Commit og push; CI håndhæver den nye regel.

Eksempel på tilføjelse:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Tillad forklarende omtaler
Da kun indrammede kodeblokke kontrolleres, kan du trygt beskrive forældede kommandoer i den løbende tekst. Hvis du *skal* vise dem i en indrammet kodeblok som kontrast, skal du tilføje en kodeblok **uden** triple backticks (f.eks. ved at indrykke eller citere) eller omskrive den til pseudokode.

### Udeladelse af bestemte filer (Avanceret)
Hvis det er nødvendigt, kan du placere ældre eksempler i en separat fil uden for repositoryet eller give dem en anden filendelse, mens du udarbejder dem. Tilsigtede udeladelser for oversatte kopier sker automatisk for (stier, der indeholder `translations`).

### Fejlfinding
| Problem | Årsag | Løsning |
|-------|-------|-----------|
| Linteren markerer en linje, du har opdateret | Regex-mønsteret er for bredt | Gør mønstret mere specifikt med en ekstra ordgrænse (`\b`) eller ankre |
| CI fejler, men den lokale kørsel lykkes | En anden Python-version eller ændringer, der ikke er committet | Kør lokalt igen, sørg for at arbejdstræet er rent, og kontrollér Pythons version i arbejdsgangen (3.11) |
| Midlertidig tilsidesættelse er nødvendig | Akut hotfix | Anvend rettelsen med det samme bagefter; overvej at bruge en midlertidig branch og følge op med en PR (undgå at tilføje tilsidesættelsesflag) |

### Begrundelse
Når dokumentationen holdes på linje med *den aktuelle* stabile CLI-grænseflade, undgår man problemer under workshops og forvirring blandt kursister, og måling af ydeevne samles i vedligeholdte Python-scripts i stedet for at sprede sig over CLI-underkommandoer, der ændrer sig over tid.

---
Vedligeholdes som en del af værktøjskæden til kvalitetssikring af workshops. For forbedringsforslag (f.eks. forslag til automatisk rettelse eller generering af HTML-rapporter), opret et issue eller indsend en PR.

## 2. Script til validering af eksempler

`validate_samples.py` validerer alle Python-eksempelfiler for syntaks, imports og overholdelse af bedste praksis.

### Brug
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

### Hvad kontrolleres
- ✅ Gyldig Python-syntaks
- ✅ Påkrævede imports er til stede
- ✅ Implementering af fejlhåndtering (verbose-tilstand)
- ✅ Brug af type hints (verbose-tilstand)
- ✅ Funktionsdocstrings (verbose-tilstand)
- ✅ Links til SDK-referencer (verbose-tilstand)

### Miljøvariabler
- `SKIP_IMPORT_CHECK=1` - Spring importvalidering over
- `SKIP_SYNTAX_CHECK=1` - Spring syntaksvalidering over

### Afslutningskoder
- `0` - Alle eksempler bestod valideringen
- `1` - Et eller flere eksempler fejlede

## 3. Testkører til eksempler

`test_samples.py` kører smoke-tests på alle eksempler for at bekræfte, at de afvikles uden fejl.

### Brug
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

### Forudsætninger
- Foundry Local-tjenesten kører: `foundry server start`
- Modeller indlæst: `foundry run phi-4-mini`
- Afhængigheder installeret: `pip install -r requirements.txt`

### Hvad testes
- ✅ Eksemplet kan afvikles uden runtime-fejl
- ✅ Det påkrævede output genereres
- ✅ Korrekt fejlhåndtering ved fejl
- ✅ Ydeevne (afviklingstid)

### Miljøvariabler
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Model, der skal bruges til test
- `TEST_TIMEOUT=30` - Timeout pr. eksempel i sekunder

### Forventede fejl
Nogle tests kan fejle, hvis valgfrie afhængigheder ikke er installeret (f.eks. `ragas`, `sentence-transformers`). Installer med:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Afslutningskoder
- `0` - Alle tests bestod
- `1` - En eller flere tests fejlede

## 4. Eksportør af benchmarkresultater til Markdown

Script: `export_benchmark_markdown.py`

Genererer en reproducerbar ydeevnetabel for et sæt modeller.

### Brug
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Output
| Fil | Beskrivelse |
|------|-------------|
| `benchmark_report.md` | Markdown-tabel (gennemsnit, p95, tokens/sek., første token valgfrit) |
| `benchmark_report.json` | Rå målinger til sammenligning og historik |

### Valgmuligheder
| Flag | Beskrivelse | Standard |
|------|-------------|---------|
| `--models` | Kommaseparerede modelaliasser | (påkrævet) |
| `--prompt` | Prompt, der bruges i hver runde | (påkrævet) |
| `--rounds` | Runder pr. model | 3 |
| `--output` | Markdown-outputfil | `benchmark_report.md` |
| `--json` | JSON-outputfil | `benchmark_report.json` |
| `--fail-on-empty` | Afslut med en ikke-nul værdi, hvis alle benchmarks fejler | fra |

Miljøvariablen `BENCH_STREAM=1` tilføjer en måling af ventetiden til første token.

### Bemærkninger
- Genbruger `workshop_utils` for at sikre ensartet modelinitialisering og caching.
- Hvis scriptet køres fra en anden arbejdsmappe, forsøger det med alternative stier for at finde `workshop_utils`.
- Til sammenligning af GPU-ydeevne: Kør én gang, aktivér acceleration via CLI-konfigurationen, og kør igen for at sammenligne JSON-filerne.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->