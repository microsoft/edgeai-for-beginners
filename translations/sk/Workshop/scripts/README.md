# Skripty workshopu

Tento adresár obsahuje automatizačné a podporné skripty používané na udržiavanie kvality a konzistentnosti materiálov workshopu.

## Obsah

| Súbor | Účel |
|------|---------|
| `lint_markdown_cli.py` | Kontroluje bloky kódu Markdown a blokuje zastarané vzory príkazov Foundry Local CLI. |
| `export_benchmark_markdown.py` | Spúšťa benchmark latencie viacerých modelov a vytvára reporty Markdown a JSON. |

## 1. Kontrola vzorov CLI v Markdowne

`lint_markdown_cli.py` kontroluje všetky súbory okrem prekladových `.md` súbory, či neobsahujú nepovolené vzory Foundry Local CLI **v ohraničených blokoch kódu** (``` ... ```). Vysvetľujúci text môže na historické účely naďalej spomínať zastarané príkazy.

### Zastarané vzory (Blokované v ohraničených blokoch kódu)

Kontrolný skript blokuje zastarané vzory CLI. Namiesto nich používajte moderné alternatívy.

### Povinné náhrady
| Zastarané | Použite namiesto toho |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Skript benchmarku + systémové nástroje (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Návratové kódy
| Kód | Význam |
|------|---------|
| 0 | Neboli zistené žiadne porušenia |
| 1 | Našli sa jeden alebo viaceré zastarané vzory |

### Spúšťanie lokálne
Z koreňového adresára repozitára (odporúčané):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Hook pred potvrdením (Voliteľné)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Zablokuje potvrdenia, ktoré zavádzajú zastarané vzory.

### Integrácia CI
Workflow GitHub Actions (`.github/workflows/markdown-cli-lint.yml`) spúšťa kontrolu pri každom odoslaní a žiadosti o začlenenie do `main` a `Reactor` vetiev. Neúspešné úlohy treba pred zlúčením opraviť.

### Pridávanie nových zastaraných vzorov
1. Otvorte `lint_markdown_cli.py`.
2. Pridajte n-ticu `(regex, suggestion)` do `DEPRECATED` zoznamu. Použite surový reťazec a podľa potreby zahrňte `\b` hranice slov.
3. Spustite kontrolný skript lokálne a overte, či vzor zachytí.
4. Potvrďte zmeny a odošlite ich; CI bude nové pravidlo vynucovať.

Príklad pridania:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Povolenie vysvetľujúcich zmienok
Keďže sa kontrolujú iba ohraničené bloky kódu, zastarané príkazy môžete bezpečne opisovať v bežnom texte. Ak ich *musíte* pre porovnanie uviesť v ohraničenom bloku, pridajte blok **bez** trojitých spätných apostrofov (napríklad odsadením alebo citovaním) alebo ich prepíšte do pseudokódu.

### Vynechávanie konkrétnych súborov (Pokročilé)
V prípade potreby zabaľte staršie príklady do samostatného súboru mimo repozitára alebo počas prípravy premenujte súbor na inú príponu. Vynechávanie preložených kópií je automatické (cesty obsahujúce `translations`).

### Riešenie problémov
| Problém | Príčina | Riešenie |
|-------|-------|-----------|
| Kontrolný skript označí riadok, ktorý ste aktualizovali | Regulárny výraz je príliš široký | Zúžte vzor pridaním ďalšej hranice slova (`\b`) alebo kotiev |
| CI zlyhá, ale lokálne kontrola prejde | Iná verzia Pythonu alebo neuložené zmeny | Spustite kontrolu lokálne znova, uistite sa, že pracovný strom je čistý, a skontrolujte verziu Pythonu vo workflow (3.11) |
| Potrebujete dočasne obísť kontrolu | Núdzová oprava | Opravte to okamžite potom; zvážte použitie dočasnej vetvy a následnej žiadosti o začlenenie (vyhnite sa pridávaniu prepínačov na obídenie kontroly) |

### Odôvodnenie
Udržiavanie dokumentácie v súlade s *aktuálnym* stabilným rozhraním CLI predchádza problémom počas workshopu a zmätku medzi účastníkmi a centralizuje meranie výkonu pomocou udržiavaných skriptov Python namiesto postupne sa meniacich podpríkazov CLI.

---
Udržiava sa ako súčasť nástrojov na zabezpečenie kvality workshopu. Ak chcete navrhnúť vylepšenia (napríklad návrhy automatických opráv alebo generovanie reportov HTML), otvorte problém alebo odošlite žiadosť o začlenenie.

## 2. Skript na validáciu ukážok

`validate_samples.py` overuje syntax, importy a dodržiavanie osvedčených postupov vo všetkých ukážkových súboroch Pythonu.

### Použitie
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

### Čo kontroluje
- ✅ Platnosť syntaxe Pythonu
- ✅ Prítomnosť požadovaných importov
- ✅ Implementáciu spracovania chýb (podrobný režim)
- ✅ Použitie typových anotácií (podrobný režim)
- ✅ Dokumentačné reťazce funkcií (podrobný režim)
- ✅ Odkazy na SDK (podrobný režim)

### Premenné prostredia
- `SKIP_IMPORT_CHECK=1` - Preskočiť kontrolu importov
- `SKIP_SYNTAX_CHECK=1` - Preskočiť kontrolu syntaxe

### Návratové kódy
- `0` - Všetky ukážky úspešne prešli validáciou
- `1` - Jedna alebo viaceré ukážky neprešli validáciou

## 3. Spúšťač testov ukážok

`test_samples.py` spúšťa testy základnej funkčnosti vo všetkých ukážkach a overuje, či sa vykonajú bez chýb.

### Použitie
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

### Predpoklady
- Spustená služba Foundry Local: `foundry server start`
- Načítané modely: `foundry run phi-4-mini`
- Nainštalované závislosti: `pip install -r requirements.txt`

### Čo testuje
- ✅ Ukážku možno spustiť bez chýb počas behu
- ✅ Vygeneruje sa požadovaný výstup
- ✅ Správne spracovanie chýb pri zlyhaní
- ✅ Výkon (čas vykonávania)

### Premenné prostredia
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Model použitý na testovanie
- `TEST_TIMEOUT=30` - Časový limit v sekundách pre každú ukážku

### Očakávané zlyhania
Niektoré testy môžu zlyhať, ak nie sú nainštalované voliteľné závislosti (napr. `ragas`, `sentence-transformers`). Nainštalujte pomocou:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Návratové kódy
- `0` - Všetky testy prešli
- `1` - Jeden alebo viac testov zlyhalo

## 4. Exportér benchmarku do Markdownu

Skript: `export_benchmark_markdown.py`

Vytvára reprodukovateľnú tabuľku výkonu pre skupinu modelov.

### Použitie
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Výstupy
| Súbor | Opis |
|------|-------------|
| `benchmark_report.md` | Tabuľka Markdown (priemer, p95, tokeny/sekundy, voliteľne čas do prvého tokenu) |
| `benchmark_report.json` | Pole nespracovaných metrík na porovnávanie rozdielov a uchovávanie histórie |

### Možnosti
| Príznak | Opis | Predvolená hodnota |
|------|-------------|---------|
| `--models` | Aliasy modelov oddelené čiarkami | (povinné) |
| `--prompt` | Prompt použitý v každom kole | (povinné) |
| `--rounds` | Počet kôl na model | 3 |
| `--output` | Výstupný súbor Markdown | `benchmark_report.md` |
| `--json` | Výstupný súbor JSON | `benchmark_report.json` |
| `--fail-on-empty` | Ukončenie s nenulovým kódom, ak zlyhajú všetky benchmarky | vypnuté |

Premenná prostredia `BENCH_STREAM=1` pridáva meranie latencie prvého tokenu.

### Poznámky
- Opätovne používa `workshop_utils` na konzistentné zavádzanie modelov a ukladanie do vyrovnávacej pamäte.
- Ak sa skript spustí z iného pracovného adresára, pokúsi sa nájsť `workshop_utils`.
- Na porovnanie GPU: spustite raz, povoľte akceleráciu v konfigurácii CLI, spustite znova a porovnajte súbory JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->