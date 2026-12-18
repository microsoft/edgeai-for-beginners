# Työpajan skriptit

Tämä hakemisto sisältää automaatio- ja tukiskriptejä, joita käytetään työpajan materiaalien laadun ja yhdenmukaisuuden ylläpitämiseen.

## Sisältö

| Tiedosto | Tarkoitus |
|------|---------|
| `lint_markdown_cli.py` | Tarkistaa Markdown-koodilohkot vanhentuneiden Foundry Local CLI -komentomallien varalta. |
| `export_benchmark_markdown.py` | Suorittaa usean mallin viivevertailun ja tuottaa Markdown- ja JSON-raportit. |

## 1. Markdown CLI -mallien tarkistin

`lint_markdown_cli.py` skannaa kaikki muut kuin käännös- `.md` tiedostot kiellettyjen Foundry Local CLI -mallien varalta **aidattujen koodilohkojen sisältä** (``` ... ```). Selittävässä tekstissä voi silti mainita vanhentuneita komentoja historiallisessa yhteydessä.

### Vanhentuneet mallit (Estetään koodilohkojen sisällä)

Tarkistin estää vanhentuneet CLI-mallit. Käytä sen sijaan moderneja vaihtoehtoja.

### Vaaditut korvaavat komennot
| Vanhentunut | Käytä tämän sijaan |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Vertailuskripti + järjestelmätyökalut (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Palautuskoodit
| Koodi | Merkitys |
|------|---------|
| 0 | Rikkomuksia ei havaittu |
| 1 | Yksi tai useampi vanhentunut malli löytyi |

### Suorittaminen paikallisesti
Suorita repositorion juuresta (suositeltu):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Esikäsittelyhook (Valinnainen)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Tämä estää commitit, jotka lisäävät vanhentuneita malleja.

### CI-integraatio
GitHub Actions -työnkulku (`.github/workflows/markdown-cli-lint.yml`) suorittaa tarkistimen jokaisella pushilla ja pull requestilla `main` - ja `Reactor` -haarojen osalta. Epäonnistuneet työt on korjattava ennen yhdistämistä.

### Uusien vanhentuneiden mallien lisääminen
1. Avaa `lint_markdown_cli.py`.
2. Lisää monikko `(regex, suggestion)` luetteloon. Käytä raakaa merkkijonoa ja lisää `DEPRECATED` tarvittaessa sananrajat. `\b` Runko-osuuksia
3. Suorita tarkistin paikallisesti ja varmista tunnistus.
4. Tee commit ja push; CI valvoo uutta sääntöä.

Esimerkki lisäyksestä:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Selittävien mainintojen salliminen
Koska tarkistus koskee vain aidattuja koodilohkoja, voit turvallisesti kuvailla vanhentuneita komentoja tavallisessa tekstissä. Jos niitä *täytyy* näyttää aidatun lohkon sisällä vastakkainasettelun vuoksi, lisää koodilohko **ilman** kolmea kenoviivaa (esimerkiksi sisentämällä tai lainaamalla) tai kirjoita se pseudomuotoon.

### Tiettyjen tiedostojen ohittaminen (Lisäasetukset)
Tarvittaessa voit sijoittaa vanhat esimerkit erilliseen, repositorion ulkopuoliseen tiedostoon tai nimetä tiedoston luonnostelun ajaksi uudelleen eri päätettä käyttäen. Käännettyjen kopioiden tarkoitukselliset ohitukset tehdään automaattisesti (polut, jotka sisältävät `translations`).

### Vianmääritys
| Ongelma | Syy | Ratkaisu |
|-------|-------|-----------|
| Tarkistin merkitsee päivittämäsi rivin | Säännöllinen lauseke on liian laaja | Rajaa mallia lisäämällä sananraja (`\b`) tai ankkurit |
| CI epäonnistuu, mutta paikallinen ajo onnistuu | Eri Python-versio tai commitoimattomia muutoksia | Suorita paikallisesti uudelleen, varmista työpuun puhtaus ja tarkista työnkulun Python-versio (3.11) |
| Tarve ohittaa tarkistus tilapäisesti | Kiireellinen hotfix-korjaus | Tee korjaus heti sen jälkeen; harkitse tilapäisen haaran käyttöä ja tee myöhemmin PR (vältä ohituksen mahdollistavien kytkinten lisäämistä) |

### Perustelut
Dokumentaation pitäminen yhdenmukaisena *nykyisen* vakaana pysyvän CLI-rajapinnan kanssa ehkäisee työpajan hankaluuksia, vähentää oppijoiden hämmennystä ja keskittää suorituskyvyn mittauksen ylläpidettyihin Python-skripteihin sen sijaan, että CLI-alikomennot eriytyisivät ajan myötä.

---
Ylläpidetään osana työpajan laadunvarmistuksen työkaluketjua. Parannusehdotuksia varten (esimerkiksi automaattiset korjausehdotukset tai HTML-raporttien luonti), avaa issue tai lähetä PR.

## 2. Esimerkkien validointiskripti

`validate_samples.py` tarkistaa kaikkien Python-esimerkkitiedostojen syntaksin, importit ja parhaiden käytäntöjen noudattamisen.

### Käyttö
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

### Mitä tarkistetaan
- ✅ Python-syntaksin oikeellisuus
- ✅ Vaaditut importit ovat mukana
- ✅ Virheenkäsittelyn toteutus (monisanaisessa tilassa)
- ✅ Tyyppivihjeiden käyttö (monisanaisessa tilassa)
- ✅ Funktioiden dokumenttimerkkijonot (monisanaisessa tilassa)
- ✅ SDK-viitelinkit (monisanaisessa tilassa)

### Ympäristömuuttujat
- `SKIP_IMPORT_CHECK=1` - Ohita importtien validointi
- `SKIP_SYNTAX_CHECK=1` - Ohita syntaksin validointi

### Palautuskoodit
- `0` - Kaikki esimerkit läpäisivät validoinnin
- `1` - Yksi tai useampi esimerkki ei läpäissyt validointia

## 3. Esimerkkien testiajo-ohjelma

`test_samples.py` suorittaa savutestit kaikille esimerkeille ja varmistaa, että ne toimivat virheittä.

### Käyttö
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

### Edellytykset
- Foundry Local -palvelu on käynnissä: `foundry server start`
- Mallit on ladattu: `foundry run phi-4-mini`
- Riippuvuudet on asennettu: `pip install -r requirements.txt`

### Mitä testataan
- ✅ Esimerkki suoritetaan ilman ajonaikaisia virheitä
- ✅ Vaadittu tuloste tuotetaan
- ✅ Virhetilanteet käsitellään asianmukaisesti
- ✅ Suorituskyky (suoritusaika)

### Ympäristömuuttujat
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Testauksessa käytettävä malli
- `TEST_TIMEOUT=30` - Aikakatkaisu sekunteina esimerkkiä kohden

### Odotettavissa olevat epäonnistumiset
Jotkin testit voivat epäonnistua, jos valinnaisia riippuvuuksia ei ole asennettu (esim. `ragas`, `sentence-transformers`). Asenna komennolla:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Palautuskoodit
- `0` - Kaikki testit läpäistiin
- `1` - Yksi tai useampi testi epäonnistui

## 4. Vertailutulosten Markdown-viejä

Skripti: `export_benchmark_markdown.py`

Luo toistettavan suorituskykytaulukon joukolle malleja.

### Käyttö
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Tulosteet
| Tiedosto | Kuvaus |
|------|-------------|
| `benchmark_report.md` | Markdown-taulukko (keskiarvo, p95, tokenit/s, ensimmäisen tokenin aika valinnainen) |
| `benchmark_report.json` | Raakamittareiden taulukko vertailua ja historiatietoja varten |

### Valinnat
| Lippu | Kuvaus | Oletusarvo |
|------|-------------|---------|
| `--models` | Pilkulla erotetut mallialiakset | (pakollinen) |
| `--prompt` | Kullakin kierroksella käytettävä kehote | (pakollinen) |
| `--rounds` | Kierroksia mallia kohden | 3 |
| `--output` | Markdown-tulostetiedosto | `benchmark_report.md` |
| `--json` | JSON-tulostetiedosto | `benchmark_report.json` |
| `--fail-on-empty` | Palauta nollasta poikkeava arvo, jos kaikki vertailut epäonnistuvat | pois käytöstä |

Ympäristömuuttuja `BENCH_STREAM=1` ottaa käyttöön ensimmäisen tokenin viiveen mittauksen.

### Huomautukset
- Käyttää uudelleen `workshop_utils` mallien yhdenmukaiseen alustukseen ja välimuistiin tallentamiseen.
- Jos skripti suoritetaan eri työhakemistosta, se yrittää löytää `workshop_utils`.
- GPU-vertailua varten: suorita kerran, ota kiihdytys käyttöön CLI-asetuksilla, suorita uudelleen ja vertaile JSON-tiedostoja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->