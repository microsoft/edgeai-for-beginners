# Dirbtuvių scenarijai

Šiame kataloge yra automatizavimo ir pagalbiniai scenarijai, naudojami dirbtuvių medžiagos kokybei ir nuoseklumui užtikrinti.

## Turinys

| Failas | Paskirtis |
|------|---------|
| `lint_markdown_cli.py` | Tikrina „Markdown“ kodo blokus, kad juose nebūtų pasenusių „Foundry Local CLI“ komandų šablonų. |
| `export_benchmark_markdown.py` | Atlieka kelių modelių delsos etaloninį testą ir sugeneruoja „Markdown“ bei JSON ataskaitas. |

## 1. „Markdown CLI“ šablonų tikrintuvas

`lint_markdown_cli.py` nuskaito visus ne vertimams skirtus `.md` failus ir ieško neleistinų „Foundry Local CLI“ šablonų **kodo blokuose** (``` ... ```). Informaciniame tekste istoriniame kontekste vis dar galima minėti pasenusias komandas.

### Pasenę šablonai (Blokuojami kodo blokuose)

Tikrinimo įrankis blokuoja pasenusius CLI šablonus. Vietoj jų naudokite šiuolaikines alternatyvas.

### Privalomi pakaitalai
| Pasenęs | Naudoti vietoj jo |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Etaloninio testo scenarijus ir sistemos įrankiai (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Išėjimo kodai
| Kodas | Reikšmė |
|------|---------|
| 0 | Pažeidimų neaptikta |
| 1 | Rasta vienas ar daugiau pasenusių šablonų |

### Paleidimas vietoje
Iš saugyklos šakninio katalogo (rekomenduojama):

„Windows“ („PowerShell“):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

„macOS“ / „Linux“:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Išankstinio patvirtinimo kabliukas (Pasirenkama)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Taip blokuojami patvirtinimai, kuriuose įvedami pasenę šablonai.

### CI integravimas
„GitHub Actions“ darbo eiga (`.github/workflows/markdown-cli-lint.yml`) vykdo tikrintuvą su kiekvienu išsiuntimu ir kiekviena iškėlimo užklausa į `main` ir `Reactor` šakas. Nesėkmingas užduotis reikia ištaisyti prieš sujungiant pakeitimus.

### Naujų pasenusių šablonų įtraukimas
1. Atidarykite `lint_markdown_cli.py`.
2. Pridėkite kortežą `(regex, suggestion)` į `DEPRECATED` sąrašą. Naudokite neapdorotą eilutę ir, jei tinka, įtraukite `\b` žodžių ribas.
3. Paleiskite tikrintuvą vietoje ir patikrinkite, ar jis aptinka šabloną.
4. Patvirtinkite pakeitimą ir išsiųskite jį; CI užtikrins taisyklės laikymąsi.

Pavyzdys:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Aiškinamųjų paminėjimų leidimas
Kadangi tikrinami tik kodo blokai, pasenusias komandas galite saugiai aprašyti pasakojamajame tekste. Jei *būtina* jas parodyti kodo bloke, kad būtų galima palyginti, įtraukite kodo bloką **be** trijų atvirkštinių kabučių ((pvz., įtraukite eilutes arba naudokite citatą)) arba perrašykite į pseudokodą.

### Konkrečių failų praleidimas (Pažengusiems)
Jei reikia, rengdami versiją įdėkite senus pavyzdžius į atskirą failą už saugyklos ribų arba pakeiskite jo plėtinį. Vertimų kopijos tyčia praleidžiamos automatiškai (keliuose, kuriuose yra `translations`).

### Trikčių šalinimas
| Problema | Priežastis | Sprendimas |
|-------|-------|-----------|
| Tikrinimo įrankis pažymi jūsų pakeistą eilutę | Per plati reguliarioji išraiška | Patikslinkite šabloną, pridėdami papildomą žodžio ribą (`\b`) arba inkarus |
| CI nepavyksta, nors patikra vietoje sėkminga | Skiriasi „Python“ versija arba yra nepatvirtintų pakeitimų | Paleiskite patikrą iš naujo vietoje, įsitikinkite, kad darbinis medis švarus, ir patikrinkite darbo eigos „Python“ versiją (3.11) |
| Reikia laikinai apeiti patikrą | Skubus pataisymas | Iškart pritaikykite pataisą; apsvarstykite galimybę naudoti laikiną šaką ir vėliau pateikti PR (venkite apėjimo jungiklių) |

### Pagrindimas
Dokumentacijos suderinimas su *dabartine* stabilia CLI sąsaja padeda išvengti trukdžių dirbtuvėse ir mokinių painiavos, o našumo matavimai sutelkiami prižiūrimuose „Python“ scenarijuose, užuot leidus CLI poaibiams skirtis.

---
Prižiūrimas kaip dirbtuvių kokybės įrankių grandinės dalis. Jei turite pasiūlymų dėl patobulinimų (pvz., automatinio pataisymų pasiūlymo ar HTML ataskaitų generavimo), atidarykite problemą arba pateikite PR.

## 2. Pavyzdžių tikrinimo scenarijus

`validate_samples.py` patikrina visų „Python“ pavyzdžių sintaksę, importus ir gerosios praktikos laikymąsi.

### Naudojimas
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

### Kas tikrinama
- ✅ „Python“ sintaksės taisyklingumas
- ✅ Yra būtini importai
- ✅ Įdiegtas klaidų apdorojimas (išsamusis režimas)
- ✅ Naudojamos tipų anotacijos (išsamusis režimas)
- ✅ Funkcijų dokumentavimo eilutės (išsamusis režimas)
- ✅ SDK nuorodos (išsamusis režimas)

### Aplinkos kintamieji
- `SKIP_IMPORT_CHECK=1` – Praleisti importų tikrinimą
- `SKIP_SYNTAX_CHECK=1` – Praleisti sintaksės tikrinimą

### Išėjimo kodai
- `0` – Visi pavyzdžiai sėkmingai patikrinti
- `1` – Nepavyko patikrinti vieno ar daugiau pavyzdžių

## 3. Pavyzdžių testų vykdyklė

`test_samples.py` atlieka visų pavyzdžių greituosius testus ir patikrina, ar jie vykdomi be klaidų.

### Naudojimas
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

### Būtinosios sąlygos
- Veikia „Foundry Local“ paslauga: `foundry server start`
- Įkelti modeliai: `foundry run phi-4-mini`
- Įdiegtos priklausomybės: `pip install -r requirements.txt`

### Kas tikrinama
- ✅ Pavyzdys vykdomas be vykdymo klaidų
- ✅ Sugeneruojama reikiama išvestis
- ✅ Tinkamai apdorojamos klaidos
- ✅ Našumas (vykdymo laikas)

### Aplinkos kintamieji
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` – Testuojamas modelis
- `TEST_TIMEOUT=30` – Vieno pavyzdžio skirtasis laikas sekundėmis

### Numatomos nesėkmės
Kai kurie testai gali nepavykti, jei neįdiegtos pasirinktinės priklausomybės (pvz., `ragas`, `sentence-transformers`). Įdiekite naudodami:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Išėjimo kodai
- `0` – Visi testai sėkmingi
- `1` – Nepavyko vieno ar daugiau testų

## 4. Etaloninio testo „Markdown“ eksportavimo įrankis

Scenarijus: `export_benchmark_markdown.py`

Sugeneruoja atkuriamą kelių modelių našumo lentelę.

### Naudojimas
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Išvesties failai
| Failas | Aprašas |
|------|-------------|
| `benchmark_report.md` | „Markdown“ lentelė (vidurkis, p95, žetonai/sek., pasirinktinai – pirmasis žetonas) |
| `benchmark_report.json` | Neapdorotų metrikų masyvas palyginimui ir istorijai |

### Parinktys
| Vėliavėlė | Aprašas | Numatytoji reikšmė |
|------|-------------|---------|
| `--models` | Kableliais atskirti modelių pseudonimai | (būtina) |
| `--prompt` | Kiekviename etape naudojamas raginimas | (būtina) |
| `--rounds` | Etaloninio testo etapų skaičius kiekvienam modeliui | 3 |
| `--output` | „Markdown“ išvesties failas | `benchmark_report.md` |
| `--json` | JSON išvesties failas | `benchmark_report.json` |
| `--fail-on-empty` | Nulinis išėjimo kodas, jei nepavyksta visi etaloniniai testai | išjungta |

Aplinkos kintamasis `BENCH_STREAM=1` prideda pirmojo žetono delsos matavimą.

### Pastabos
- Pakartotinai naudoja `workshop_utils` nuosekliam modelio parengimui ir spartinančiajai atminčiai.
- Jei paleidžiamas iš kito darbinio katalogo, scenarijus bando alternatyvius kelius, kad rastų `workshop_utils`.
- Norėdami palyginti GPU: paleiskite vieną kartą, įjunkite spartinimą per CLI konfigūraciją, paleiskite iš naujo ir palyginkite JSON failus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->