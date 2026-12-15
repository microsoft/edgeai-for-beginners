# Skripty workshopu

Tento adresář obsahuje automatizační a podpůrné skripty používané k udržování kvality a konzistence materiálů workshopu.

## Obsah

| Soubor | Účel |
|------|---------|
| `lint_markdown_cli.py` | Kontroluje bloky kódu v Markdownu a blokuje zastaralé vzory příkazů Foundry Local CLI. |
| `export_benchmark_markdown.py` | Spouští benchmark latence s více modely a vytváří sestavy ve formátu Markdown a JSON. |

## 1. Linter vzorů příkazů CLI v Markdownu

`lint_markdown_cli.py` prohledává všechny soubory, které nejsou překlady `.md` a hledá v nich nepovolené vzory příkazů Foundry Local CLI **uvnitř ohraničených bloků kódu** (``` ... ```). Vysvětlující text může i nadále zmiňovat zastaralé příkazy v historickém kontextu.

### Zastaralé vzory (Blokované uvnitř ohraničených bloků kódu)

Linter blokuje zastaralé vzory příkazů CLI. Používejte místo nich moderní alternativy.

### Požadované náhrady
| Zastaralé | Použít místo toho |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Skript benchmarku a systémové nástroje (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Návratové kódy
| Kód | Význam |
|------|---------|
| 0 | Nebylo zjištěno žádné porušení |
| 1 | Byl nalezen jeden nebo více zastaralých vzorů |

### Místní spuštění
Z kořenového adresáře repozitáře (doporučeno):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Hook před commitem (Volitelné)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Tím se zablokují commity, které zavádějí zastaralé vzory.

### Integrace CI
Pracovní postup GitHub Actions (`.github/workflows/markdown-cli-lint.yml`) spouští linter při každém pushi a pull requestu do větví `main` a `Reactor` . Neúspěšná sestavení je nutné před sloučením opravit.

### Přidání nových zastaralých vzorů
1. Otevřete `lint_markdown_cli.py`.
2. Připojte n-tici `(regex, suggestion)` do seznamu. Použijte syrový řetězec a v případě potřeby zahrňte `DEPRECATED` do seznamu. Použijte syrový řetězec a v případě potřeby zahrňte `\b` hranice slov.
3. Spusťte linter místně a ověřte, že vzor zachytí.
4. Proveďte commit a push; CI bude nové pravidlo vynucovat.

Příklad přidání:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Povolení vysvětlujících zmínek
Protože se pravidla uplatňují pouze na ohraničené bloky kódu, můžete zastaralé příkazy bezpečně popisovat v běžném textu. Pokud je *nutné* zobrazit v ohraničeném bloku kvůli srovnání, přidejte blok **bez** tří jednoduchých zpětných apostrofů (například s odsazením nebo v uvozovkách) nebo je přepište do pseudokódu.

### Vynechání konkrétních souborů (Pokročilé)
V případě potřeby vložte starší příklady během přípravy do samostatného souboru mimo repozitář nebo jim změňte příponu. Záměrné vynechání přeložených kopií probíhá automaticky (cesty obsahující `translations`).

### Řešení problémů
| Problém | Příčina | Řešení |
|-------|-------|-----------|
| Linter označí řádek, který jste upravili | Příliš široký regulární výraz | Zpřesněte vzor přidáním hranice slova (`\b`) nebo kotev |
| CI selže, ale místní spuštění projde | Jiná verze Pythonu nebo necommitované změny | Spusťte kontrolu znovu místně, ověřte čistý pracovní strom a zkontrolujte verzi Pythonu v pracovním postupu (3.11) |
| Je třeba dočasně obejít kontrolu | Nouzová oprava | Opravu proveďte okamžitě poté; zvažte použití dočasné větve a následného PR (nepřidávejte přepínače pro obcházení kontroly) |

### Odůvodnění
Udržování dokumentace v souladu s *aktuálním* stabilním rozhraním CLI předchází problémům na workshopu, zmatkům účastníků a centralizuje měření výkonu prostřednictvím udržovaných skriptů v Pythonu namísto postupně se rozcházejících dílčích příkazů CLI.

---
Udržuje se jako součást sady nástrojů pro zajištění kvality workshopu. Chcete-li navrhnout vylepšení (například návrhy na automatické opravy nebo generování sestav HTML), otevřete issue nebo odešlete PR.

## 2. Skript pro ověřování ukázek

`validate_samples.py` ověřuje syntaxi, importy a soulad s doporučenými postupy ve všech ukázkových souborech Pythonu.

### Použití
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

### Co se kontroluje
- ✅ Platnost syntaxe Pythonu
- ✅ Přítomnost požadovaných importů
- ✅ Implementace ošetření chyb (podrobný režim)
- ✅ Použití typových anotací (podrobný režim)
- ✅ Dokumentační řetězce funkcí (podrobný režim)
- ✅ Odkazy na SDK (podrobný režim)

### Proměnné prostředí
- `SKIP_IMPORT_CHECK=1` - Přeskočit ověřování importů
- `SKIP_SYNTAX_CHECK=1` - Přeskočit ověřování syntaxe

### Návratové kódy
- `0` - Všechny ukázky prošly ověřením
- `1` - Jedna nebo více ukázek ověřením neprošly

## 3. Spouštěč testů ukázek

`test_samples.py` spouští testy smoke na všech ukázkách a ověřuje, že se spustí bez chyb.

### Použití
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

### Předpoklady
- Služba Foundry Local je spuštěná: `foundry server start`
- Modely jsou načtené: `foundry run phi-4-mini`
- Závislosti jsou nainstalované: `pip install -r requirements.txt`

### Co se testuje
- ✅ Ukázku lze spustit bez chyb za běhu
- ✅ Vytvoří se požadovaný výstup
- ✅ Při selhání se správně ošetří chyby
- ✅ Výkon (doba provádění)

### Proměnné prostředí
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Model použitý k testování
- `TEST_TIMEOUT=30` - Časový limit pro jednu ukázku v sekundách

### Očekávaná selhání
Některé testy mohou selhat, pokud nejsou nainstalovány volitelné závislosti (např. `ragas`, `sentence-transformers`). Nainstalujte pomocí:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Návratové kódy
- `0` - Všechny testy prošly
- `1` - Jeden nebo více testů selhalo

## 4. Exportér benchmarků do Markdownu

Skript: `export_benchmark_markdown.py`

Vytváří reprodukovatelnou tabulku výkonu pro sadu modelů.

### Použití
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Výstupy
| Soubor | Popis |
|------|-------------|
| `benchmark_report.md` | Tabulka Markdown (průměr, p95, tokeny/sekundy, volitelně čas do prvního tokenu) |
| `benchmark_report.json` | Pole nezpracovaných metrik pro porovnávání změn a historii |

### Možnosti
| Přepínač | Popis | Výchozí hodnota |
|------|-------------|---------|
| `--models` | Aliasy modelů oddělené čárkami | (povinné) |
| `--prompt` | Prompt použitý v každém kole | (povinné) |
| `--rounds` | Počet kol na model | 3 |
| `--output` | Výstupní soubor Markdown | `benchmark_report.md` |
| `--json` | Výstupní soubor JSON | `benchmark_report.json` |
| `--fail-on-empty` | Nenulový návratový kód, pokud selžou všechny benchmarky | vypnuto |

Proměnná prostředí `BENCH_STREAM=1` přidá měření latence do prvního tokenu.

### Poznámky
- Znovu používá `workshop_utils` pro konzistentní inicializaci modelu a ukládání do mezipaměti.
- Pokud se skript spustí z jiného pracovního adresáře, pokusí se najít `workshop_utils`.
- Pro porovnání GPU: spusťte jednou, zapněte akceleraci pomocí konfigurace CLI, spusťte znovu a porovnejte soubory JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->