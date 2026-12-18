# Skripte za radionicu

Ovaj direktorij sadrži skripte za automatizaciju i podršku koje se upotrebljavaju za održavanje kvalitete i dosljednosti materijala za radionicu.

## Sadržaj

| Datoteka | Namjena |
|------|---------|
| `lint_markdown_cli.py` | Provjerava Markdown ograde koda kako bi blokirao zastarjele obrasce naredbi Foundry Local CLI-ja. |
| `export_benchmark_markdown.py` | Pokreće mjerilo latencije za više modela i generira Markdown i JSON izvješća. |

## 1. Provjera obrazaca CLI-ja u Markdownu

`lint_markdown_cli.py` pregledava sve datoteke koje nisu prijevodne `.md` datoteke radi nedopuštenih obrazaca naredbi Foundry Local CLI-ja **unutar ograđenih blokova koda** (``` ... ```). Objašnjavajući tekst i dalje može spominjati zastarjele naredbe u povijesnom kontekstu.

### Zastarjeli obrasci (Blokirani unutar ograđenih blokova koda)

Provjera blokira zastarjele obrasce CLI-ja. Umjesto njih upotrijebite moderne alternative.

### Obvezne zamjene
| Zastarjelo | Upotrijebite umjesto toga |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | skripta za mjerila performansi + alati sustava (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Izlazni kodovi
| Kod | Značenje |
|------|---------|
| 0 | Nisu otkrivena kršenja |
| 1 | Pronađen je jedan ili više zastarjelih obrazaca |

### Lokalno pokretanje
Iz korijena repozitorija (preporučeno):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Git hook prije potvrde (Neobavezno)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Time se blokiraju potvrde koje uvode zastarjele obrasce.

### Integracija s CI-jem
Tijek rada GitHub Actions (`.github/workflows/markdown-cli-lint.yml`) pokreće provjeru pri svakom slanju i zahtjevu za povlačenje za grane `main` i `Reactor` . Neuspješni zadaci moraju se popraviti prije spajanja.

### Dodavanje novih zastarjelih obrazaca
1. Otvorite `lint_markdown_cli.py`.
2. Dodajte tuple `(regex, suggestion)` na `DEPRECATED` popis. Upotrijebite sirovi niz i uključite `\b` granice riječi gdje je to prikladno.
3. Pokrenite provjeru lokalno kako biste provjerili otkrivanje.
4. Potvrdite i pošaljite promjene; CI će provoditi novo pravilo.

Primjer dodavanja:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Dopuštanje objašnjavajućih spominjanja
Budući da se provode samo pravila za ograđene blokove koda, zastarjele naredbe možete sigurno opisivati u tekstu. Ako ih *morate* prikazati unutar ograde radi usporedbe, dodajte ograđeni blok **bez** trostrukih obrnutih navodnika (npr. uvlačenjem ili citiranjem) ili ih preoblikujte u pseudonaredbe.

### Preskakanje određenih datoteka (Napredno)
Ako je potrebno, stavite stare primjere u zasebnu datoteku izvan repozitorija ili tijekom izrade promijenite njezin nastavak. Namjerna preskakanja za prevedene kopije automatski se primjenjuju na (putanje koje sadrže `translations`).

### Otklanjanje poteškoća
| Problem | Uzrok | Rješenje |
|-------|-------|-----------|
| Provjera označava redak koji ste ažurirali | Regularni izraz preširoko je postavljen | Suzi obrazac dodavanjem granice riječi (`\b`) ili sidara |
| CI ne prolazi, ali lokalna provjera prolazi | Druga verzija Pythona ili nepotvrđene promjene | Ponovno pokrenite lokalnu provjeru, provjerite je li radno stablo čisto i provjerite verziju Pythona u tijeku rada (3.11) |
| Potrebno je privremeno zaobići provjeru | Hitni popravak | Odmah primijenite popravak; razmotrite upotrebu privremene grane i naknadnog PR-a (izbjegavajte dodavanje prekidača za zaobilaženje) |

### Obrazloženje
Usklađivanje dokumentacije s *trenutačnim* stabilnim skupom CLI naredbi sprječava poteškoće tijekom radionice i zbunjivanje polaznika te centralizira mjerenje performansi putem održavanih Python skripti, umjesto da se ono oslanja na promjenjive podnaredbe CLI-ja.

---
Održava se kao dio skupa alata za kvalitetu radionice. Za poboljšanja (npr. prijedloge za automatsko popravljanje ili generiranje HTML izvješća), otvorite issue ili pošaljite PR.

## 2. Skripta za provjeru primjera

`validate_samples.py` provjerava sintaksu, uvoze i usklađenost sa smjernicama za najbolje prakse u svim oglednim Python datotekama.

### Upotreba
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

### Što provjerava
- ✅ Valjanost sintakse Pythona
- ✅ Prisutnost obveznih uvoza
- ✅ Implementaciju obrade pogrešaka (opširni način rada)
- ✅ Upotrebu naznaka tipova (opširni način rada)
- ✅ Docstringove funkcija (opširni način rada)
- ✅ Poveznice na SDK reference (opširni način rada)

### Varijable okruženja
- `SKIP_IMPORT_CHECK=1` - Preskoči provjeru uvoza
- `SKIP_SYNTAX_CHECK=1` - Preskoči provjeru sintakse

### Izlazni kodovi
- `0` - Svi su primjeri prošli provjeru
- `1` - Jedan ili više primjera nisu prošli provjeru

## 3. Pokretač testova za primjere

`test_samples.py` pokreće brze testove za sve primjere kako bi se provjerilo izvršavaju li se bez pogrešaka.

### Upotreba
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

### Preduvjeti
- Usluga Foundry Local je pokrenuta: `foundry server start`
- Modeli su učitani: `foundry run phi-4-mini`
- Ovisnosti su instalirane: `pip install -r requirements.txt`

### Što testira
- ✅ Primjer se može izvršiti bez pogrešaka tijekom izvođenja
- ✅ Generira se obvezni izlaz
- ✅ Ispravno rukovanje pogreškama
- ✅ Performanse (vrijeme izvršavanja)

### Varijable okruženja
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Model koji će se upotrebljavati za testiranje
- `TEST_TIMEOUT=30` - Vremensko ograničenje po primjeru u sekundama

### Očekivani neuspjesi
Neki testovi mogu pasti ako neobavezne ovisnosti nisu instalirane (npr. `ragas`, `sentence-transformers`). Instalirajte pomoću:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Izlazni kodovi
- `0` - Svi su testovi prošli
- `1` - Jedan ili više testova nije prošlo

## 4. Izvoznik Markdowna za mjerila performansi

Skripta: `export_benchmark_markdown.py`

Generira ponovljivu tablicu performansi za skup modela.

### Upotreba
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Izlazni podaci
| Datoteka | Opis |
|------|-------------|
| `benchmark_report.md` | Markdown tablica (prosjek, p95, tokeni/sekunde, neobavezno vrijeme do prvog tokena) |
| `benchmark_report.json` | Niz neobrađenih mjernih podataka za usporedbu i povijest |

### Mogućnosti
| Zastavica | Opis | Zadana vrijednost |
|------|-------------|---------|
| `--models` | Zarezi odvojeni aliasi modela | (obvezno) |
| `--prompt` | Upit koji se upotrebljava u svakom krugu | (obvezno) |
| `--rounds` | Broj krugova po modelu | 3 |
| `--output` | Izlazna Markdown datoteka | `benchmark_report.md` |
| `--json` | Izlazna JSON datoteka | `benchmark_report.json` |
| `--fail-on-empty` | Izlazni kod koji nije nula ako sva mjerila performansi ne uspiju | isključeno |

Varijabla okruženja `BENCH_STREAM=1` dodaje mjerenje latencije do prvog tokena.

### Napomene
- Ponovno upotrebljava `workshop_utils` za dosljednu inicijalizaciju modela i predmemoriranje.
- Ako se pokrene iz drugog radnog direktorija, skripta pokušava pronaći datoteku pomoću zamjenskih putanja `workshop_utils`.
- Za usporedbu GPU-a: pokrenite jednom, omogućite ubrzanje putem konfiguracije CLI-ja, ponovno pokrenite i usporedite JSON datoteke.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->