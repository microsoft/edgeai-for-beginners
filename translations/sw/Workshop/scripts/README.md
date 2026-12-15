# Hati za Maandishi za Warsha

Saraka hii ina hati za otomatiki na usaidizi zinazotumika kudumisha ubora na uthabiti katika nyenzo za Warsha.

## Yaliyomo

| Faili | Madhumuni |
|------|---------|
| `lint_markdown_cli.py` | Hukagua vizuizi vya msimbo vya Markdown ili kuzuia mifumo ya amri ya Foundry Local CLI ambayo imepitwa na wakati. |
| `export_benchmark_markdown.py` | Huendesha kipimo linganishi cha ucheleweshaji kwa modeli nyingi na kutoa ripoti za Markdown + JSON. |

## 1. Kikagua Miundo ya CLI ya Markdown

`lint_markdown_cli.py` hukagua faili zote zisizo za tafsiri `.md` ili kutafuta miundo ya Foundry Local CLI isiyoruhusiwa **ndani ya vizuizi vya msimbo vilivyowekewa alama** (``` ... ```). Maandishi ya maelezo bado yanaweza kutaja amri zilizopitwa na wakati kwa muktadha wa kihistoria.

### Miundo Iliyopitwa na Wakati (Inayozuiwa Ndani ya Vizuizi vya Msimbo)

Kikagua huzuia miundo ya CLI iliyopitwa na wakati. Tumia mbadala za kisasa badala yake.

### Mabadiliko Yanayohitajika
| Iliyopitwa na Wakati | Tumia Badala Yake |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Hati ya kipimo linganishi + zana za mfumo (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Misimbo ya Kutoka
| Msimbo | Maana |
|------|---------|
| 0 | Hakuna ukiukaji uliogunduliwa |
| 1 | Miundo moja au zaidi iliyopitwa na wakati imepatikana |

### Kuendesha Ndani ya Kompyuta
Kutoka kwenye mzizi wa hazina (inapendekezwa):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Hook ya Kabla ya Commit (Si Lazima)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Hii huzuia commit zinazoongeza miundo iliyopitwa na wakati.

### Muunganisho wa CI
Mtiririko wa kazi wa GitHub Action (`.github/workflows/markdown-cli-lint.yml`) huendesha kikagua katika kila push na ombi la kuvuta kwa `main` na `Reactor` matawi. Kazi zinazoshindwa lazima zirekebishwe kabla ya kuunganisha.

### Kuongeza Miundo Mipya Iliyopitwa na Wakati
1. Fungua `lint_markdown_cli.py`.
2. Ongeza tuple `(regex, suggestion)` kwenye `DEPRECATED` orodha. Tumia mfuatano ghafi na ujumuishe `\b` mipaka ya maneno inapofaa.
3. Endesha kikagua ndani ya kompyuta ili kuthibitisha ugunduzi.
4. Fanya commit na push; CI itatekeleza sheria mpya.

Mfano wa nyongeza:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Kuruhusu Kutaja kwa Ufafanuzi
Kwa kuwa ni vizuizi vya msimbo vilivyowekewa alama pekee vinavyotekelezwa, unaweza kueleza amri zilizopitwa na wakati kwa usalama katika maandishi ya maelezo. Ikiwa *ni lazima* uzionyeshe ndani ya kizuizi ili kulinganisha, ongeza kizuizi kilichowekewa alama **bila** alama tatu za mkato wa nyuma (kwa mfano, tumia ujongezaji au nukuu) au uandike upya kwa umbo la kubuni.

### Kuruka Faili Mahususi (Ya Kina)
Ikihitajika, weka mifano ya zamani katika faili tofauti nje ya hazina au uipe jina lenye kiendelezi tofauti unapoiandika. Kuruka kimakusudi kwa nakala zilizotafsiriwa hufanyika kiotomatiki (njia zilizo na `translations`).

### Utatuzi wa Matatizo
| Tatizo | Sababu | Suluhisho |
|-------|-------|-----------|
| Kikagua kimetia alama mstari uliosasisha | Regex ni pana mno | Finya muundo kwa kuongeza mpaka mwingine wa neno (`\b`) au nanga |
| CI inashindwa lakini ya ndani inapita | Toleo tofauti la Python au mabadiliko ambayo hayajafanyiwa commit | Endesha tena ndani ya kompyuta, hakikisha mti wa kazi ni safi, angalia toleo la Python la mtiririko wa kazi (3.11) |
| Unahitaji kukwepa kwa muda | Marekebisho ya dharura | Tekeleza marekebisho mara moja baadaye; zingatia kutumia tawi la muda na PR ya ufuatiliaji (epuka kuongeza vitufe vya kukwepa) |

### Sababu
Kuweka nyaraka zilingane na *ya sasa* muundo thabiti wa CLI huzuia matatizo katika warsha, huepusha mkanganyiko kwa wanafunzi, na huweka kipimo cha utendaji kati katika hati za Python zinazodumishwa badala ya amri ndogo za CLI zinazobadilika bila mpangilio.

---
Hudumishwa kama sehemu ya msururu wa zana za ubora wa warsha. Kwa maboresho (kwa mfano, mapendekezo ya marekebisho ya kiotomatiki au utengenezaji wa ripoti za HTML), fungua suala au wasilisha PR.

## 2. Hati ya Uthibitishaji wa Sampuli

`validate_samples.py` huthibitisha faili zote za sampuli za Python kwa sintaksia, uingizaji wa moduli na ufuataji wa mbinu bora.

### Matumizi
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

### Inachokagua
- ✅ Uhalali wa sintaksia ya Python
- ✅ Uingizaji wa moduli unaohitajika upo
- ✅ Utekelezaji wa ushughulikiaji wa hitilafu (hali ya maelezo ya kina)
- ✅ Matumizi ya vidokezo vya aina (hali ya maelezo ya kina)
- ✅ Maelezo ya docstring ya chaguo za kukokotoa (hali ya maelezo ya kina)
- ✅ Viungo vya marejeo ya SDK (hali ya maelezo ya kina)

### Vigeu vya Mazingira
- `SKIP_IMPORT_CHECK=1` - Ruka uthibitishaji wa uingizaji wa moduli
- `SKIP_SYNTAX_CHECK=1` - Ruka uthibitishaji wa sintaksia

### Misimbo ya Kutoka
- `0` - Sampuli zote zimefaulu uthibitishaji
- `1` - Sampuli moja au zaidi zimeshindwa

## 3. Kichochezi cha Majaribio ya Sampuli

`test_samples.py` huendesha majaribio ya haraka kwenye sampuli zote ili kuthibitisha kuwa zinaendeshwa bila hitilafu.

### Matumizi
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

### Masharti ya Awali
- Huduma ya Foundry Local inaendeshwa: `foundry server start`
- Modeli zimepakiwa: `foundry run phi-4-mini`
- Vitegemezi vimesakinishwa: `pip install -r requirements.txt`

### Inachojaribu
- ✅ Sampuli inaweza kuendeshwa bila hitilafu za wakati wa utekelezaji
- ✅ Matokeo yanayohitajika yanatolewa
- ✅ Ushughulikiaji sahihi wa hitilafu unapotokea kushindwa
- ✅ Utendaji (muda wa utekelezaji)

### Vigeu vya Mazingira
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Modeli ya kutumia kwa majaribio
- `TEST_TIMEOUT=30` - Muda wa juu wa kusubiri kwa kila sampuli kwa sekunde

### Hitilafu Zinazotarajiwa
Baadhi ya majaribio yanaweza kushindwa ikiwa vitegemezi vya hiari havijasakinishwa (kwa mfano, `ragas`, `sentence-transformers`). Sakinisha kwa kutumia:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Misimbo ya Kutoka
- `0` - Majaribio yote yamefaulu
- `1` - Jaribio moja au zaidi limeshindwa

## 4. Kitoaji cha Markdown cha Vipimo Linganishi

Hati: `export_benchmark_markdown.py`

Huzalisha jedwali la utendaji linaloweza kuzalishwa tena kwa seti ya modeli.

### Matumizi
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Matokeo
| Faili | Maelezo |
|------|-------------|
| `benchmark_report.md` | Jedwali la Markdown (wastani, p95, tokeni/sekunde, tokeni ya kwanza kwa hiari) |
| `benchmark_report.json` | Safu ghafi ya vipimo kwa ulinganishaji wa tofauti na historia |

### Chaguo
| Bendera | Maelezo | Chaguomsingi |
|------|-------------|---------|
| `--models` | Majina mafupi ya modeli yaliyotenganishwa kwa koma | (inahitajika) |
| `--prompt` | Kidokezo kinachotumika kila raundi | (inahitajika) |
| `--rounds` | Raundi kwa kila modeli | 3 |
| `--output` | Faili ya matokeo ya Markdown | `benchmark_report.md` |
| `--json` | Faili ya matokeo ya JSON | `benchmark_report.json` |
| `--fail-on-empty` | Toka kwa msimbo usio sifuri ikiwa vipimo vyote vya kulinganisha vitashindwa | imezimwa |

Kigeu cha mazingira `BENCH_STREAM=1` huongeza kipimo cha ucheleweshaji wa tokeni ya kwanza.

### Vidokezo
- Hutumia tena `workshop_utils` kwa uanzishaji thabiti wa modeli na uhifadhi wa akiba.
- Ikiendeshwa kutoka saraka tofauti ya kazi, hati hujaribu njia mbadala ili kupata `workshop_utils`.
- Kwa ulinganishaji wa GPU: endesha mara moja, washa uongezaji kasi kupitia usanidi wa CLI, endesha tena na ulinganishe tofauti za JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->