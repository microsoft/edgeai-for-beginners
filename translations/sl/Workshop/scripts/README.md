# Skripte delavnice

Ta imenik vsebuje skripte za avtomatizacijo in podporo, ki se uporabljajo za vzdrževanje kakovosti in doslednosti gradiv za delavnico.

## Vsebina

| Datoteka | Namen |
|------|---------|
| `lint_markdown_cli.py` | Preverja ograje kode v Markdownu in blokira zastarele vzorce ukazov Foundry Local CLI. |
| `export_benchmark_markdown.py` | Izvede primerjalno meritev zakasnitve z več modeli ter ustvari poročili v Markdownu in JSON-u. |

## 1. Linter vzorcev ukazov CLI v Markdownu

`lint_markdown_cli.py` pregleda vse datoteke, ki niso prevodi `.md` za nedovoljene vzorce ukazov Foundry Local CLI **znotraj ograjenih blokov kode** (``` ... ```). Informativno besedilo lahko zaradi zgodovinskega konteksta še vedno omenja zastarele ukaze.

### Zastareli vzorci (Blokirani znotraj ograjenih blokov kode)

Linter blokira zastarele vzorce ukazov CLI. Namesto njih uporabite sodobne alternative.

### Obvezne zamenjave
| Zastarelo | Uporabite namesto tega |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Primerjalna skripta in sistemska orodja (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Izhodne kode
| Koda | Pomen |
|------|---------|
| 0 | Ni zaznanih kršitev |
| 1 | Najden je bil vsaj en zastarel vzorec |

### Lokalni zagon
Iz korenske mape repozitorija (priporočeno):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Kavelj pred objavo (Izbirno)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
To prepreči objavo sprememb, ki uvajajo zastarele vzorce.

### Integracija CI
Potek dela GitHub Action (`.github/workflows/markdown-cli-lint.yml`) zažene linter ob vsakem potisku sprememb in zahtevku za združitev v `main` ter `Reactor` veje. Neuspešna opravila je treba odpraviti pred združitvijo.

### Dodajanje novih zastarelih vzorcev
1. Odprite `lint_markdown_cli.py`.
2. Dodajte nabor `(regex, suggestion)` na `DEPRECATED` seznam. Uporabite surovi niz in po potrebi vključite `\b` meje besed.
3. Zaženite linter lokalno, da preverite zaznavanje.
4. Objavite spremembo; CI bo uveljavil novo pravilo.

Primer dodajanja:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Dovoljevanje pojasnjevalnih omemb
Ker se pravila uveljavljajo samo za ograjene bloke kode, lahko zastarele ukaze varno opišete v pripovednem besedilu. Če jih *morate* za primerjavo prikazati znotraj ograjenega bloka, dodajte blok kode **brez** treh povratnih apostrofov (npr. z zamikom ali navednicami) ali pa jih preoblikujte v psevdokodo.

### Izpuščanje določenih datotek (Napredno)
Po potrebi stare primere med pripravo premaknite v ločeno datoteko zunaj repozitorija ali jim spremenite pripono. Namerni izpusti za prevedene kopije so samodejni (poti, ki vsebujejo `translations`).

### Odpravljanje težav
| Težava | Vzrok | Rešitev |
|-------|-------|-----------|
| Linter označi vrstico, ki ste jo posodobili | Preširok regularni izraz | Zožite vzorec z dodatno mejo besede (`\b`) ali sidri |
| CI ne uspe, lokalno pa deluje | Druga različica Pythona ali neobjavljene spremembe | Znova zaženite lokalno, preverite, ali je delovno drevo čisto, in različico Pythona v poteku dela (3.11) |
| Začasno obiti preverjanje | Nujni popravek | Popravek takoj uporabite; razmislite o začasni veji in naknadnem zahtevku za združitev (izogibajte se dodajanju stikal za obhod preverjanja) |

### Utemeljitev
Ohranjanje dokumentacije v skladu z *trenutno* stabilno površino CLI preprečuje zaplete na delavnici, zmanjšuje zmedo udeležencev in centralizira merjenje zmogljivosti prek vzdrževanih skript Python, namesto da bi se podukazi CLI nenadzorovano spreminjali.

---
Vzdržuje se kot del nabora orodij za zagotavljanje kakovosti delavnice. Za izboljšave (npr. predloge za samodejne popravke ali ustvarjanje poročil HTML), odprite prijavo ali pošljite zahtevek za združitev.

## 2. Skripta za preverjanje vzorcev

`validate_samples.py` preveri vse vzorčne datoteke Python glede sintakse, uvozov in skladnosti z najboljšimi praksami.

### Uporaba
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

### Kaj preverja
- ✅ Veljavnost sintakse Python
- ✅ Prisotnost zahtevanih uvozov
- ✅ Implementacija obravnave napak (podrobni način)
- ✅ Uporaba namigov za tipe (podrobni način)
- ✅ Nizi dokumentacije funkcij (podrobni način)
- ✅ Povezave do referenc SDK (podrobni način)

### Spremenljivke okolja
- `SKIP_IMPORT_CHECK=1` - Preskoči preverjanje uvozov
- `SKIP_SYNTAX_CHECK=1` - Preskoči preverjanje sintakse

### Izhodne kode
- `0` - Vsi vzorci so uspešno prestali preverjanje
- `1` - Vsaj en vzorec ni prestal preverjanja

## 3. Zaganjalnik preizkusov vzorcev

`test_samples.py` izvede hitre preizkuse vseh vzorcev in preveri, ali se izvajajo brez napak.

### Uporaba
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

### Pogoji
- Storitev Foundry Local se izvaja: `foundry server start`
- Naloženi modeli: `foundry run phi-4-mini`
- Nameščene odvisnosti: `pip install -r requirements.txt`

### Kaj preizkuša
- ✅ Vzorec se lahko izvede brez napak med izvajanjem
- ✅ Ustvari se zahtevani izhod
- ✅ Ustrezna obravnava napak ob neuspehu
- ✅ Zmogljivost (čas izvajanja)

### Spremenljivke okolja
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Model za preizkušanje
- `TEST_TIMEOUT=30` - Časovna omejitev za posamezen vzorec v sekundah

### Pričakovani neuspehi
Nekateri preizkusi morda ne bodo uspeli, če izbirne odvisnosti niso nameščene (npr. `ragas`, `sentence-transformers`). Namestite z ukazom:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Izhodne kode
- `0` - Vsi preizkusi so uspeli
- `1` - Vsaj en preizkus ni uspel

## 4. Izvoznik primerjalnih meritev v Markdown

Skripta: `export_benchmark_markdown.py`

Ustvari ponovljivo tabelo zmogljivosti za nabor modelov.

### Uporaba
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Izhodi
| Datoteka | Opis |
|------|-------------|
| `benchmark_report.md` | Tabela Markdown (povprečje, p95, žetoni/sek., po želji tudi zakasnitev do prvega žetona) |
| `benchmark_report.json` | Polje neobdelanih meritev za primerjavo razlik in spremljanje zgodovine |

### Možnosti
| Zastavica | Opis | Privzeto |
|------|-------------|---------|
| `--models` | Vzdevki modelov, ločeni z vejicami | (obvezno) |
| `--prompt` | Poziv, uporabljen v vsakem krogu | (obvezno) |
| `--rounds` | Število krogov za posamezen model | 3 |
| `--output` | Izhodna datoteka Markdown | `benchmark_report.md` |
| `--json` | Izhodna datoteka JSON | `benchmark_report.json` |
| `--fail-on-empty` | Nen ničelna izhodna koda, če vsi primerjalni preizkusi ne uspejo | izklopljeno |

Spremenljivka okolja `BENCH_STREAM=1` doda meritev zakasnitve do prvega žetona.

### Opombe
- Znova uporabi `workshop_utils` za dosledno inicializacijo modelov in predpomnjenje.
- Če se skripta zažene iz drugega delovnega imenika, poskusi z nadomestnimi potmi poiskati `workshop_utils`.
- Za primerjavo GPU-ja: zaženite enkrat, omogočite pospeševanje prek konfiguracije CLI, znova zaženite in primerjajte datoteki JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->