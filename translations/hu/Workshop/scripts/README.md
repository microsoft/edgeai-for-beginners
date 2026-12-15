# Műhelyszkriptek

Ez a könyvtár a műhelyanyagok minőségének és egységességének fenntartásához használt automatizálási és támogató szkripteket tartalmazza.

## Tartalom

| Fájl | Cél |
|------|---------|
| `lint_markdown_cli.py` | Ellenőrzi a Markdown-kódblokkokat, hogy kiszűrje az elavult Foundry Local CLI-parancsmintákat. |
| `export_benchmark_markdown.py` | Többmodelles késleltetési teljesítménytesztet futtat, és Markdown- és JSON-jelentéseket készít. |

## 1. Markdown CLI-mintákat ellenőrző linter

`lint_markdown_cli.py` minden nem fordítási `.md` fájlt átvizsgál, hogy megtalálja a tiltott Foundry Local CLI-mintákat **a bekerített kódblokkokon belül** (``` ... ```). A tájékoztató jellegű prózai szöveg történeti háttérként továbbra is említheti az elavult parancsokat.

### Elavult minták (A kódblokkokon belül letiltva)

A linter letiltja az elavult CLI-mintákat. Használj helyettük modern alternatívákat.

### Kötelező helyettesítések
| Elavult | Használd helyette |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Teljesítményteszt-szkript + rendszereszközök (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Kilépési kódok
| Kód | Jelentés |
|------|---------|
| 0 | Nem található szabálysértés |
| 1 | Egy vagy több elavult mintát találtunk |

### Futtatás helyben
A tároló gyökérkönyvtárából (ajánlott):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Pre-commit hook (Nem kötelező)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Ez megakadályozza az elavult mintákat bevezető commitok létrehozását.

### CI-integráció
Egy GitHub Actions-munkafolyamat (`.github/workflows/markdown-cli-lint.yml`) minden push és pull request esetén futtatja a lintelőt a `main` és `Reactor` ágakon. A sikertelen feladatokat javítani kell az összevonás előtt.

### Új elavult minták hozzáadása
1. Nyisd meg `lint_markdown_cli.py`.
2. Fűzz hozzá egy tuple-t `(regex, suggestion)` a `DEPRECATED` listához. Használj nyers karakterláncot, és adj meg `\b` szóhatárokat, ahol szükséges.
3. Futtasd helyben a lintelőt az észlelés ellenőrzéséhez.
4. Commitold és pushold a módosításokat; a CI érvényesíti az új szabályt.

Példa a hozzáadásra:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Magyarázó említések engedélyezése
Mivel az ellenőrzés csak a bekerített kódblokkokra terjed ki, az elavult parancsokat biztonságosan leírhatod a magyarázó szövegben. Ha *mindenképpen* egy kódblokkban szeretnéd bemutatni őket az összehasonlítás kedvéért, adj hozzá olyan kódblokkot, amelyben **nincsenek** hármas fordított aposztrófok (például behúzással vagy idézőjelek közé téve) vagy írd át pszeudokódra.

### Meghatározott fájlok kihagyása (Haladó)
Szükség esetén a régi példákat külön, a tárolón kívüli fájlba teheted, vagy írás közben más kiterjesztést adhatsz nekik. A fordított másolatok szándékos kihagyása automatikus (az alábbiakat tartalmazó útvonalak esetén: `translations`).

### Hibaelhárítás
| Probléma | Ok | Megoldás |
|-------|-------|-----------|
| A linter jelez egy általad módosított sort | Túl tág reguláris kifejezés | Szűkítsd a mintát további szóhatárokkal (`\b`) vagy horgonyokkal |
| A CI sikertelen, de helyben sikeres | Eltérő Python-verzió vagy nem commitolt módosítások | Futtasd újra helyben, ellenőrizd, hogy tiszta-e a munkakönyvtár, és nézd meg a munkafolyamat Python-verzióját (3.11) |
| Ideiglenesen ki kell kerülni | Sürgős gyorsjavítás | Alkalmazd azonnal a javítást; fontold meg egy ideiglenes ág használatát, majd készíts egy utólagos PR-t (ne adj hozzá megkerülési kapcsolókat) |

### Indoklás
A dokumentáció összehangolása a *jelenlegi* stabil CLI-felülettel megelőzi a műhelymunka fennakadásait, elkerüli a tanulók összezavarását, és a teljesítménymérést a karbantartott Python-szkriptekben összpontosítja, a folyamatosan változó CLI-alparancsok helyett.

---
A műhely minőségbiztosítási eszköztárának részeként karbantartva. Fejlesztési javaslatokhoz (például automatikus javítási javaslatok vagy HTML-jelentés készítése)nyiss egy issue-t vagy küldj be egy PR-t.

## 2. Minták érvényesítésére szolgáló szkript

`validate_samples.py` Az összes Python-mintafájlt ellenőrzi szintaxis, importok és bevált gyakorlatoknak való megfelelés szempontjából.

### Használat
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

### Ellenőrzések
- ✅ A Python-szintaxis érvényessége
- ✅ A szükséges importok megléte
- ✅ A hibakezelés megvalósítása (részletes mód)
- ✅ Típusannotációk használata (részletes mód)
- ✅ Függvények dokumentációs karakterláncai (részletes mód)
- ✅ SDK-hivatkozások (részletes mód)

### Környezeti változók
- `SKIP_IMPORT_CHECK=1` - Importellenőrzés kihagyása
- `SKIP_SYNTAX_CHECK=1` - Szintaxisellenőrzés kihagyása

### Kilépési kódok
- `0` - Minden minta megfelelt az ellenőrzésen
- `1` - Egy vagy több minta nem felelt meg

## 3. Mintateszt-futtató

`test_samples.py` Füstteszteket futtat az összes mintán annak ellenőrzésére, hogy hibamentesen végrehajthatók-e.

### Használat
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

### Előfeltételek
- A Foundry Local szolgáltatás fut: `foundry server start`
- A modellek betöltve: `foundry run phi-4-mini`
- A függőségek telepítve: `pip install -r requirements.txt`

### Ellenőrzések
- ✅ A minta futtatása futásidejű hibák nélkül végrehajtható
- ✅ A szükséges kimenet létrejön
- ✅ Megfelelő hibakezelés hiba esetén
- ✅ Teljesítmény (végrehajtási idő)

### Környezeti változók
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - A teszteléshez használandó modell
- `TEST_TIMEOUT=30` - Mintánkénti időkorlát másodpercben

### Várható hibák
Néhány teszt sikertelen lehet, ha nem állnak rendelkezésre az opcionális függőségek (például: `ragas`, `sentence-transformers`). Telepítés ezzel:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Kilépési kódok
- `0` - Minden teszt sikeres
- `1` - Egy vagy több teszt sikertelen

## 4. Benchmarkadatokat Markdownba exportáló eszköz

Szkript: `export_benchmark_markdown.py`

Reprodukálható teljesítménytáblázatot készít adott modellekhez.

### Használat
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Kimenetek
| Fájl | Leírás |
|------|-------------|
| `benchmark_report.md` | Markdown-táblázat (átlag, p95, tokenek/mp, opcionálisan az első token ideje) |
| `benchmark_report.json` | Nyers mérési adatokat tartalmazó tömb összehasonlításhoz és előzményekhez |

### Beállítások
| Jelző | Leírás | Alapértelmezett |
|------|-------------|---------|
| `--models` | Vesszővel elválasztott modellálnevek | (kötelező) |
| `--prompt` | Az egyes körökben használt prompt | (kötelező) |
| `--rounds` | Körök száma modellenként | 3 |
| `--output` | Markdown-kimeneti fájl | `benchmark_report.md` |
| `--json` | JSON-kimeneti fájl | `benchmark_report.json` |
| `--fail-on-empty` | Nem nulla kilépési kód, ha minden benchmark sikertelen | ki |

Környezeti változó `BENCH_STREAM=1` hozzáadja az első token késleltetésének mérését.

### Megjegyzések
- Újra felhasználja a `workshop_utils` modelltöltés és gyorsítótárazás egységességének biztosításához.
- Ha másik munkakönyvtárból futtatod, a szkript alternatív útvonalakon is megpróbálja megkeresni `workshop_utils`.
- GPU-k összehasonlításához: futtasd egyszer, engedélyezd a gyorsítást a CLI-konfigurációban, majd futtasd újra és hasonlítsd össze a JSON-fájlokat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->