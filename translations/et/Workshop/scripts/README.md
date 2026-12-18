# Töötubade skriptid

See kataloog sisaldab automatiseerimis- ja abiskripte, mida kasutatakse töötubade materjalide kvaliteedi ja järjepidevuse tagamiseks.

## Sisukord

| Fail | Eesmärk |
|------|---------|
| `lint_markdown_cli.py` | Kontrollib Markdowni koodipiire, et blokeerida aegunud Foundry Local CLI käskude mustrid. |
| `export_benchmark_markdown.py` | Käivitab mitme mudeli latentsusaja võrdlustesti ning väljastab Markdowni- ja JSON-aruanded. |

## 1. Markdowni CLI-mustrite kontrollija

`lint_markdown_cli.py` kontrollib kõiki tõlkimata `.md` faile keelatud Foundry Local CLI mustrite suhtes **koodiplokkide sees** (``` ... ```). Selgitavas tekstis võib aegunud käske siiski ajaloolise konteksti huvides mainida.

### Aegunud mustrid (Koodiplokkides blokeeritavad)

Kontrollija blokeerib aegunud CLI-mustrid. Kasuta selle asemel tänapäevaseid alternatiive.

### Nõutavad asendused
| Aegunud | Kasuta selle asemel |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Võrdlustesti skript + süsteemitööriistad (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Väljumiskoodid
| Kood | Tähendus |
|------|---------|
| 0 | Rikkumisi ei tuvastatud |
| 1 | Leiti üks või mitu aegunud mustrit |

### Kohalik käitamine
Hoidla juurkaustast (soovitatav):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Eelkäivituse hook (Valikuline)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
See blokeerib aegunud mustreid sisaldavad sissekanded.

### CI-integratsioon
GitHub Actionsi töövoog (`.github/workflows/markdown-cli-lint.yml`) käivitab linteri iga push'i ja pull request'i korral `main` ning `Reactor` harudes. Ebaõnnestunud tööd tuleb enne ühendamist parandada.

### Uute aegunud mustrite lisamine
1. Ava `lint_markdown_cli.py`.
2. lisa korteež `(regex, suggestion)` loendisse. Kasuta toorstringi ja lisa `DEPRECATED` vajaduse korral sõnapiirid. `\b` Käivita linter lokaalselt, et tuvastamist kontrollida.
3. Käivita linter lokaalselt, et tuvastamist kontrollida.
4. Tee sissekanne ja push; CI jõustab uue reegli.

Näite lisamine:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Selgitavate mainimiste lubamine
Kuna nõudeid jõustatakse ainult koodiplokkides, võid aegunud käske kirjeldavas tekstis ohutult mainida. Kui sa *pead* neid võrdluseks koodiplokis näitama, lisa koodiplokk **ilma** kolme tagasikriipsuta (nt taande või jutumärkidega) või kirjuta need ümber pseudokujule.

### Kindlate failide vahelejätmine (Täpsem)
Vajaduse korral pane vanad näited eraldi faili väljapoole hoidlat või nimeta see koostamise ajaks ümber teistsuguse laiendiga. Tõlgitud koopiad jäetakse automaatselt vahele, kui nende (teed sisaldavad `translations`).

### Tõrkeotsing
| Probleem | Põhjus | Lahendus |
|-------|-------|-----------|
| Linter märgib ära muudetud rea | Regulaaravaldis on liiga üldine | Täpsusta mustrit täiendava sõnapiiriga (`\b`) või ankrutega |
| CI nurjub, kuid kohalik käivitus õnnestub | Erinev Pythoni versioon või sisse kandmata muudatused | Käivita kohalikult uuesti, veendu, et töökataloog oleks puhas, ja kontrolli töövoo Pythoni versiooni (3.11) |
| Vaja ajutiselt mööda minna | Erakorraline kiirparandus | Rakenda parandus kohe pärast seda; kaalu ajutise haru kasutamist ja järeltegevusena PR-i esitamist (väldi möödahiilimise lülitite lisamist) |

### Põhjendus
Dokumentatsiooni hoidmine kooskõlas *praeguse* stabiilse CLI-liidesega hoiab ära töötubade tõrked, väldib õppijate segadust ja koondab jõudluse mõõtmise hooldatavatesse Pythoni skriptidesse, mitte pidevalt muutuvatesse CLI alamoskäskudesse.

---
Hooldatakse töötoa kvaliteeditööriistade komplekti osana. Täienduste jaoks (nt automaatparandussoovitused või HTML-aruande koostamine), ava issue või esita PR.

## 2. Näidiste valideerimise skript

`validate_samples.py` valideerib kõigi Pythoni näidisfailide süntaksit, importimisi ja vastavust headele tavadele.

### Kasutamine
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

### Mida kontrollitakse
- ✅ Pythoni süntaksi korrektsus
- ✅ Vajalikud impordid on olemas
- ✅ Tõrgete käsitlemise teostus (üksikasjalik režiim)
- ✅ Tüübivihjete kasutamine (üksikasjalik režiim)
- ✅ Funktsioonide dokstringid (üksikasjalik režiim)
- ✅ SDK viited (üksikasjalik režiim)

### Keskkonnamuutujad
- `SKIP_IMPORT_CHECK=1` - Jäta importide valideerimine vahele
- `SKIP_SYNTAX_CHECK=1` - Jäta süntaksi valideerimine vahele

### Väljumiskoodid
- `0` - Kõik näidised läbisid valideerimise
- `1` - Ühe või mitme näidise valideerimine ebaõnnestus

## 3. Näidiste testikäivitaja

`test_samples.py` käivitab kõigi näidiste suitsutestid, et kontrollida nende veatut käivitumist.

### Kasutamine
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

### Eeltingimused
- Foundry Locali teenus töötab: `foundry server start`
- Mudelid on laaditud: `foundry run phi-4-mini`
- Sõltuvused on installitud: `pip install -r requirements.txt`

### Mida testitakse
- ✅ Näidist saab käivitada käitusaegsete tõrgeteta
- ✅ Vajalik väljund luuakse
- ✅ Tõrke korral käsitletakse seda õigesti
- ✅ Jõudlus (käitusaeg)

### Keskkonnamuutujad
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Testimiseks kasutatav mudel
- `TEST_TIMEOUT=30` - Ajalõpp näidise kohta sekundites

### Oodatavad nurjumised
Mõned testid võivad nurjuda, kui valikulised sõltuvused pole installitud (nt `ragas`, `sentence-transformers`). Installi käsuga:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Väljumiskoodid
- `0` - Kõik testid läbisid
- `1` - Üks või mitu testi nurjus

## 4. Võrdlustesti Markdowni eksportija

Skript: `export_benchmark_markdown.py`

Koostab mudelikomplekti kohta korratava jõudlustabeli.

### Kasutamine
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Väljundid
| Fail | Kirjeldus |
|------|-------------|
| `benchmark_report.md` | Markdowni tabel (keskmine, p95, tokenid/sekundites, valikuline esimese tokeni aeg) |
| `benchmark_report.json` | Toormõõdikute massiiv võrdlemiseks ja ajaloo jaoks |

### Valikud
| Lipp | Kirjeldus | Vaikeväärtus |
|------|-------------|---------|
| `--models` | Komadega eraldatud mudelite pseudonüümid | (kohustuslik) |
| `--prompt` | Igas voorus kasutatav prompt | (kohustuslik) |
| `--rounds` | Voore mudeli kohta | 3 |
| `--output` | Markdowni väljundfail | `benchmark_report.md` |
| `--json` | JSON-i väljundfail | `benchmark_report.json` |
| `--fail-on-empty` | Mitte-null väljumiskood, kui kõik võrdlustestid nurjuvad | väljas |

Keskkonnamuutuja `BENCH_STREAM=1` lisab esimese tokeni latentsusaja mõõtmise.

### Märkused
- Taaskasutab `workshop_utils` mudelite järjepidevaks alglaadimiseks ja vahemällu salvestamiseks.
- Kui skript käivitatakse teisest töökataloogist, proovib see faili leidmiseks alternatiivseid teid `workshop_utils`.
- GPU-de võrdlemiseks: käivita üks kord, luba CLI konfiguratsioonis kiirendus, käivita uuesti ja võrdle JSON-faile.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->