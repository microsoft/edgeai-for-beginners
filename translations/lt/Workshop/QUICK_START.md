# Trumpasis „Workshop“ pradžios vadovas

## Būtinosios sąlygos

### 1. Įdiekite „Foundry Local“

Vadovaukitės oficialiu diegimo vadovu:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Įdiekite „Python“ priklausomybes

„Workshop“ kataloge:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## „Workshop“ pavyzdžių paleidimas

### 01 sesija: paprastas pokalbis

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Aplinkos kintamieji:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### 02 sesija: RAG konvejeris

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Aplinkos kintamieji:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### 02 sesija: RAG vertinimas (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Pastaba**: Reikia įdiegti papildomas priklausomybes naudojant `requirements.txt`

### 03 sesija: našumo palyginimas

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Aplinkos kintamieji:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Išvestis**: JSON su delsos, pralaidumo ir pirmojo žetono metrikomis

### 04 sesija: modelių palyginimas

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Aplinkos kintamieji:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### 05 sesija: kelių agentų orkestravimas

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Aplinkos kintamieji:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### 06 sesija: modelio maršrutizatorius

```bash
cd Workshop/samples
python -m session06.models_router
```

**Tikrina maršrutizavimo logiką** naudojant kelis ketinimus (kodas, santrauka, klasifikavimas)

### 06 sesija: konvejeris

```bash
python -m session06.models_pipeline
```

**Sudėtingas kelių etapų konvejeris** su planavimu, vykdymu ir tobulinimu

## Scenarijai

### Eksportuoti našumo palyginimo ataskaitą

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Išvestis**: „Markdown“ lentelė ir JSON metrikos

### „Markdown“ CLI šablonų tikrinimas

```bash
python lint_markdown_cli.py --verbose
```

**Paskirtis**: Dokumentacijoje aptikti pasenusius CLI šablonus

## Testavimas

### Paviršiniai testai

```bash
cd Workshop
python -m tests.smoke
```

**Testai**: Pagrindinės svarbiausių pavyzdžių funkcijos

## Trikčių šalinimas

### Paslauga neveikia

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Modulio importavimo klaidos

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Ryšio klaidos

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Modelis nerastas

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Aplinkos kintamųjų nuoroda

### Pagrindinė konfigūracija
| Kintamasis | Numatytoji reikšmė | Aprašas |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Skiriasi | Naudotinas modelio pseudonimas |
| `FOUNDRY_LOCAL_ENDPOINT` | (tuščia) | Prisijungimas prie esamos su „OpenAI“ suderinamos paslaugos |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Pasirinktinis vietinės SDK paslaugos susiejimo URL |
| `SHOW_USAGE` | `0` | Rodyti žetonų naudojimo statistiką |
| `RETRY_ON_FAIL` | `1` | Įjungti pakartotinio bandymo logiką |
| `RETRY_BACKOFF` | `1.0` | Pradinis pakartotinio bandymo delsos laikas (sekundės) |

### Konkrečios sesijos
| Kintamasis | Numatytoji reikšmė | Aprašas |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Įterpinių modelis |
| `RAG_QUESTION` | Žr. pavyzdį | RAG testo klausimas |
| `BENCH_MODELS` | Skiriasi | Kableliais atskirti modeliai |
| `BENCH_ROUNDS` | `3` | Našumo palyginimo iteracijos |
| `BENCH_PROMPT` | Žr. pavyzdį | Našumo palyginimo užklausa |
| `BENCH_STREAM` | `0` | Matuoti pirmojo žetono delsą |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Pagrindinio agento modelis |
| `AGENT_MODEL_EDITOR` | Pagrindinis | Redaktoriaus agento modelis |
| `SLM_ALIAS` | `qwen3-0.6b` | Mažasis kalbos modelis |
| `LLM_ALIAS` | `qwen2.5-7b` | Didysis kalbos modelis |
| `COMPARE_PROMPT` | Žr. pavyzdį | Palyginimo užklausa |

## Rekomenduojami modeliai

### Kūrimas ir testavimas
- **qwen3-0.6b** - Mažas modelis, tinkamas pradėti darbą CPU
- **phi-4-mini** - Subalansuota kokybė ir sparta
- **qwen2.5-0.5b** - Labai greitas klasifikuojant
- **qwen3-1.7b** - Didesnė „Qwen 3“ versija

### Gamybiniai scenarijai
- **phi-4-mini** - Bendrosios paskirties
- **qwen2.5-coder-0.5b** - Kodo generavimas
- **qwen2.5-7b** - Aukštos kokybės atsakymai

## SDK dokumentacija

- **„Foundry Local“**: https://github.com/microsoft/Foundry-Local
- **„Python“ SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Kaip gauti pagalbos

1. Patikrinkite paslaugos būseną: `foundry server status`
2. Peržiūrėkite žurnalus: patikrinkite „Foundry Local“ paslaugos žurnalus
3. Peržiūrėkite SDK dokumentaciją: https://github.com/microsoft/Foundry-Local
4. Peržiūrėkite pavyzdinį kodą: visuose pavyzdžiuose pateikti išsamūs dokumentacijos komentarai

## Tolesni veiksmai

1. Nuosekliai atlikite visas „Workshop“ sesijas
2. Išbandykite skirtingus modelius
3. Pritaikykite pavyzdžius savo naudojimo atvejams

---

**Paskutinį kartą atnaujinta**: 2025-01-08  
**„Workshop“ versija**: Naujausia  
**SDK**: „Foundry Local“ Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->