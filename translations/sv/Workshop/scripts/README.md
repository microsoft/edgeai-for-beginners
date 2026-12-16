# Workshopskript

Den här katalogen innehåller automatiserings- och supportskript som används för att upprätthålla kvalitet och konsekvens i Workshop-materialet.

## Innehåll

| Fil | Syfte |
|------|---------|
| `lint_markdown_cli.py` | Kontrollerar Markdown-kodblock för att blockera föråldrade Foundry Local CLI-kommandon. |
| `export_benchmark_markdown.py` | Kör ett latensriktmärke med flera modeller och genererar rapporter i Markdown- och JSON-format. |

## 1. Linter för CLI-mönster i Markdown

`lint_markdown_cli.py` genomsöker alla filer som inte är översättningar `.md` efter otillåtna Foundry Local CLI-mönster **i avgränsade kodblock** (``` ... ```). Informativ brödtext kan fortfarande nämna föråldrade kommandon i historiskt sammanhang.

### Föråldrade mönster (Blockeras i kodblock)

Linterverktyget blockerar föråldrade CLI-mönster. Använd moderna alternativ i stället.

### Obligatoriska ersättningar
| Föråldrat | Använd i stället |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Riktmärkeskript + systemverktyg (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Avslutningskoder
| Kod | Betydelse |
|------|---------|
| 0 | Inga överträdelser upptäcktes |
| 1 | Ett eller flera föråldrade mönster hittades |

### Köra lokalt
Från repositoryts rotkatalog (rekommenderas):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Pre-Commit-hook (Valfritt)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Detta blockerar incheckningar som introducerar föråldrade mönster.

### CI-integration
Ett GitHub Actions-arbetsflöde (`.github/workflows/markdown-cli-lint.yml`) kör linterverktyget vid varje push och pull-begäran till `main` och `Reactor` grenar. Misslyckade jobb måste åtgärdas innan sammanslagning.

### Lägga till nya föråldrade mönster
1. Öppna `lint_markdown_cli.py`.
2. Lägg till en tupel `(regex, suggestion)` i `DEPRECATED` listan. Använd en rå sträng och inkludera `\b` ordgränser där det är lämpligt.
3. Kör linterverktyget lokalt för att verifiera identifieringen.
4. Checka in och pusha; CI tillämpar den nya regeln.

Exempel på tillägg:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Tillåta förklarande omnämnanden
Eftersom reglerna endast gäller avgränsade kodblock kan du utan problem beskriva föråldrade kommandon i löpande text. Om du *måste* visa dem i ett avgränsat block för jämförelsens skull, lägg till ett avgränsat block **utan** tre backtick-tecken (t.ex. genom indrag eller citattecken) eller skriv om till pseudokod.

### Hoppa över specifika filer (Avancerat)
Om det behövs kan du lägga äldre exempel i en separat fil utanför repot eller byta filändelse medan du skriver. Avsiktliga undantag för översatta kopior görs automatiskt för (sökvägar som innehåller `translations`).

### Felsökning
| Problem | Orsak | Lösning |
|-------|-------|-----------|
| Linterverktyget flaggar en rad som du har uppdaterat | Regex-mönstret är för brett | Begränsa mönstret med ytterligare ordgräns (`\b`) eller ankare |
| CI misslyckas men lokal körning godkänns | Olika Python-version eller ändringar som inte har checkats in | Kör lokalt igen, kontrollera att arbetskopian är ren och kontrollera Python-versionen i arbetsflödet (3.11) |
| Behöver tillfälligt kringgå | Akut snabbkorrigering | Tillämpa korrigeringen omedelbart efteråt; överväg att använda en tillfällig gren och skicka en uppföljande PR (undvik att lägga till omkopplare för kringgående) |

### Motivering
Att hålla dokumentationen i linje med *det aktuella* stabila CLI-gränssnittet förebygger problem under workshopen, minskar risken för förvirring bland deltagarna och samlar prestandamätningen i underhållna Python-skript i stället för i CLI-underkommandon som förändras över tid.

---
Underhålls som en del av verktygskedjan för workshopkvalitet. För förbättringar (t.ex. förslag på automatisk korrigering eller generering av HTML-rapporter), öppna ett ärende eller skicka in en PR.

## 2. Skript för validering av exempel

`validate_samples.py` validerar syntax, importer och efterlevnad av rekommenderade metoder för alla Python-exempelfiler.

### Användning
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

### Vad kontrolleras
- ✅ Giltig Python-syntax
- ✅ Nödvändiga importer finns
- ✅ Felhantering är implementerad (detaljerat läge)
- ✅ Typannoteringar används (detaljerat läge)
- ✅ Funktionsdocstrings (detaljerat läge)
- ✅ Länkar till SDK-referens (detaljerat läge)

### Miljövariabler
- `SKIP_IMPORT_CHECK=1` - Hoppa över importvalidering
- `SKIP_SYNTAX_CHECK=1` - Hoppa över syntaxvalidering

### Avslutningskoder
- `0` - Alla exempel klarade valideringen
- `1` - Ett eller flera exempel misslyckades

## 3. Testkörning av exempel

`test_samples.py` kör rökprov på alla exempel för att verifiera att de körs utan fel.

### Användning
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

### Förutsättningar
- Foundry Local-tjänsten körs: `foundry server start`
- Modeller har lästs in: `foundry run phi-4-mini`
- Beroenden har installerats: `pip install -r requirements.txt`

### Vad testas
- ✅ Exemplet kan köras utan körningsfel
- ✅ Nödvändiga utdata genereras
- ✅ Korrekt felhantering vid fel
- ✅ Prestanda (körtid)

### Miljövariabler
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Modell som ska användas för testning
- `TEST_TIMEOUT=30` - Tidsgräns per exempel i sekunder

### Förväntade fel
Vissa tester kan misslyckas om valfria beroenden inte är installerade (t.ex. `ragas`, `sentence-transformers`). Installera med:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Avslutningskoder
- `0` - Alla tester godkändes
- `1` - Ett eller flera tester misslyckades

## 4. Exportverktyg för riktmärken till Markdown

Skript: `export_benchmark_markdown.py`

Skapar en reproducerbar prestandatabell för en uppsättning modeller.

### Användning
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Utdata
| Fil | Beskrivning |
|------|-------------|
| `benchmark_report.md` | Markdown-tabell (genomsnitt, p95, token/sek, valfritt första token) |
| `benchmark_report.json` | Rå mätvärdesmatris för jämförelse och historik |

### Alternativ
| Flagga | Beskrivning | Standardvärde |
|------|-------------|---------|
| `--models` | Kommaseparerade modellalias | (obligatoriskt) |
| `--prompt` | Prompt som används varje omgång | (obligatoriskt) |
| `--rounds` | Omgångar per modell | 3 |
| `--output` | Utdatafil i Markdown-format | `benchmark_report.md` |
| `--json` | Utdatafil i JSON-format | `benchmark_report.json` |
| `--fail-on-empty` | Avsluta med status som inte är noll om alla riktmärken misslyckas | av |

Miljövariabel `BENCH_STREAM=1` lägger till mätning av latens till första token.

### Anteckningar
- Återanvänder `workshop_utils` för konsekvent initiering av modeller och cachning.
- Om skriptet körs från en annan arbetskatalog försöker det hitta `workshop_utils`.
- För GPU-jämförelse: kör en gång, aktivera acceleration via CLI-konfigurationen, kör igen och jämför JSON-filerna.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->