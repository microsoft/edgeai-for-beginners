# Mga Script ng Workshop

Naglalaman ang direktoryong ito ng mga script para sa automation at suporta na ginagamit upang mapanatili ang kalidad at pagkakapare-pareho ng mga materyal sa Workshop.

## Mga Nilalaman

| File | Layunin |
|------|---------|
| `lint_markdown_cli.py` | Sinusuri ang mga Markdown code fence upang harangan ang mga hindi na ginagamit na pattern ng command ng Foundry Local CLI. |
| `export_benchmark_markdown.py` | Nagpapatakbo ng latency benchmark gamit ang maraming modelo at gumagawa ng mga ulat sa Markdown at JSON. |

## 1. Linter ng mga Pattern ng CLI sa Markdown

`lint_markdown_cli.py` sinusuri ang lahat ng file na hindi para sa pagsasalin `.md` para sa mga hindi pinapahintulutang pattern ng Foundry Local CLI **sa loob ng mga fenced code block** (``` ... ```). Maaari pa ring banggitin sa paliwanag na teksto ang mga hindi na ginagamit na command bilang kontekstong pangkasaysayan.

### Mga Hindi Na Ginagamit na Pattern (Hinaharang sa Loob ng mga Code Fence)

Hinaharang ng linter ang mga hindi na ginagamit na pattern ng CLI. Sa halip, gamitin ang mga makabagong alternatibo.

### Mga Kinakailangang Kapalit
| Hindi na ginagamit | Gamitin sa halip |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Benchmark script + mga tool ng system (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Mga Exit Code
| Code | Kahulugan |
|------|---------|
| 0 | Walang natukoy na paglabag |
| 1 | May natukoy na isa o higit pang hindi na ginagamit na pattern |

### Pagpapatakbo nang Lokal
Mula sa ugat ng repository (inirerekomenda):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Pre-Commit Hook (Opsyonal)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Hinaharang nito ang mga commit na nagpapasok ng mga hindi na ginagamit na pattern.

### Pagsasama sa CI
Isang workflow ng GitHub Action (`.github/workflows/markdown-cli-lint.yml`) nagpapatakbo ng linter sa bawat push at pull request sa `main` at `Reactor` mga branch. Kailangang ayusin ang mga pumalyang job bago mag-merge.

### Pagdaragdag ng mga Bagong Hindi Na Ginagamit na Pattern
1. Buksan ang `lint_markdown_cli.py`.
2. Magdagdag ng tuple `(regex, suggestion)` sa `DEPRECATED` listahan. Gumamit ng raw string at magsama ng `\b` mga hangganan ng salita kung naaangkop.
3. Patakbuhin nang lokal ang linter upang tiyaking natutukoy ang pattern.
4. I-commit at i-push; ipapatupad ng CI ang bagong tuntunin.

Halimbawa ng idinagdag:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Pagpapahintulot sa mga Pagbanggit na Nagpapaliwanag
Dahil mga fenced code block lang ang sinusuri, ligtas mong mailalarawan ang mga hindi na ginagamit na command sa tekstong nagsasalaysay. Kung *kinakailangan* mong ipakita ang mga ito sa loob ng fence bilang paghahambing, magdagdag ng fenced block **na walang** triple backtick (hal., lagyan ng indent o sipi) o isulat muli sa anyong pseudo-code.

### Paglaktaw sa mga Tiyak na File (Advanced)
Kung kinakailangan, ilagay ang mga legacy na halimbawa sa hiwalay na file sa labas ng repo o palitan ang extension habang ginagawa ang mga ito. Awtomatikong nilalaktawan ang mga kopyang isinalin na sadyang hindi isinasama (mga path na naglalaman ng `translations`).

### Pag-troubleshoot
| Isyu | Sanhi | Resolusyon |
|-------|-------|-----------|
| Minamarkahan ng linter ang isang linyang binago mo | Masyadong malawak ang regex | Paliitin ang pattern gamit ang karagdagang hangganan ng salita (`\b`) o mga anchor |
| Pumapalya ang CI pero pumapasa ito nang lokal | Magkaibang bersyon ng Python o mga pagbabagong hindi pa na-commit | Patakbuhin muli nang lokal, tiyaking malinis ang working tree, at tingnan ang bersyon ng Python sa workflow (3.11) |
| Kailangang pansamantalang lampasan ang pagsusuri | Agarang hotfix | Ilapat agad ang pag-aayos pagkatapos; pag-isipang gumamit ng pansamantalang branch at sumunod na PR (iwasang magdagdag ng mga switch para lampasan ito) |

### Dahilan
Ang pagpapanatiling nakaayon ng dokumentasyon sa *kasalukuyang* matatag na interface ng CLI ay nakaiiwas sa mga abala sa workshop at kalituhan ng mga mag-aaral, at pinagsasama-sama ang pagsukat ng performance sa pamamagitan ng mga pinananatiling Python script sa halip na mga subcommand ng CLI na patuloy na nagbabago.

---
Pinananatili ito bilang bahagi ng toolchain para sa kalidad ng workshop. Para sa mga pagpapahusay (hal., mga mungkahing awtomatikong nag-aayos o paggawa ng ulat sa HTML), magbukas ng isyu o magsumite ng PR.

## 2. Script para sa Pagpapatunay ng mga Sample

`validate_samples.py` sinusuri ang lahat ng Python sample file para sa syntax, mga import, at pagsunod sa pinakamahuhusay na kagawian.

### Paggamit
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

### Mga Sinusuri Nito
- ✅ Wasto ang syntax ng Python
- ✅ Naroroon ang mga kinakailangang import
- ✅ Ipinatupad ang paghawak ng error (verbose mode)
- ✅ Paggamit ng mga type hint (verbose mode)
- ✅ Mga docstring ng function (verbose mode)
- ✅ Mga link na sanggunian sa SDK (verbose mode)

### Mga Variable ng Kapaligiran
- `SKIP_IMPORT_CHECK=1` - Laktawan ang pagpapatunay ng mga import
- `SKIP_SYNTAX_CHECK=1` - Laktawan ang pagpapatunay ng syntax

### Mga Exit Code
- `0` - Nakapasa sa pagpapatunay ang lahat ng sample
- `1` - Bumagsak ang isa o higit pang sample

## 3. Tagapagpatakbo ng mga Sample Test

`test_samples.py` nagpapatakbo ng mga smoke test sa lahat ng sample upang matiyak na tumatakbo ang mga ito nang walang error.

### Paggamit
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

### Mga Kinakailangan
- Tumatakbo ang serbisyo ng Foundry Local: `foundry server start`
- Naka-load ang mga modelo: `foundry run phi-4-mini`
- Naka-install ang mga dependency: `pip install -r requirements.txt`

### Mga Sinusubok Nito
- ✅ Kayang tumakbo ng sample nang walang error habang isinasagawa
- ✅ Nagagawa ang kinakailangang output
- ✅ Maayos ang paghawak ng error kapag pumalya
- ✅ Performance (oras ng pagpapatakbo)

### Mga Variable ng Kapaligiran
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Modelong gagamitin sa pagsubok
- `TEST_TIMEOUT=30` - Timeout sa bawat sample, sa segundo

### Mga Inaasahang Pagpalya
Maaaring pumalya ang ilang pagsubok kung hindi naka-install ang mga opsyonal na dependency (hal., `ragas`, `sentence-transformers`). I-install gamit ang:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Mga Exit Code
- `0` - Nakapasa ang lahat ng pagsubok
- `1` - Bumagsak ang isa o higit pang pagsubok

## 4. Tagapagluwas ng Benchmark sa Markdown

Script: `export_benchmark_markdown.py`

Gumagawa ng reproducible na talahanayan ng performance para sa isang hanay ng mga modelo.

### Paggamit
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Mga Output
| File | Paglalarawan |
|------|-------------|
| `benchmark_report.md` | Talahanayan sa Markdown (avg, p95, mga token/segundo, opsyonal ang oras ng unang token) |
| `benchmark_report.json` | Hanay ng mga raw metric para sa paghahambing ng pagkakaiba at kasaysayan |

### Mga Opsyon
| Flag | Paglalarawan | Default |
|------|-------------|---------|
| `--models` | Mga alias ng modelo na pinaghihiwalay ng kuwit | (kinakailangan) |
| `--prompt` | Prompt na ginagamit sa bawat round | (kinakailangan) |
| `--rounds` | Mga round sa bawat modelo | 3 |
| `--output` | Output file ng Markdown | `benchmark_report.md` |
| `--json` | Output file ng JSON | `benchmark_report.json` |
| `--fail-on-empty` | Hindi sero ang exit code kung pumalya ang lahat ng benchmark | naka-off |

Variable ng kapaligiran `BENCH_STREAM=1` nagdaragdag ng pagsukat sa latency ng unang token.

### Mga Tala
- Muling ginagamit ang `workshop_utils` para maging pare-pareho ang pagsisimula at pag-cache ng modelo.
- Kung patakbuhin mula sa ibang working directory, susubukan ng script ang mga alternatibong path upang mahanap ang `workshop_utils`.
- Para sa paghahambing ng GPU: patakbuhin nang isang beses, paganahin ang acceleration sa pamamagitan ng CLI config, patakbuhin muli at ihambing ang pagkakaiba sa JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->