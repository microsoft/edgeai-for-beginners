# Töötoa kiirjuhend

## Eeltingimused

### 1. Installige Foundry Local

Järgige ametlikku paigaldusjuhendit:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Installige Pythoni sõltuvused

Töötoa kataloogis:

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

## Töötoa näidiste käivitamine

### Seanss 01: lihtne vestlus

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Keskkonnamuutujad:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Seanss 02: RAG-konveier

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Keskkonnamuutujad:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Seanss 02: RAG-i hindamine (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Märkus**: Nõuab täiendavate sõltuvuste installimist käsuga `requirements.txt`

### Seanss 03: võrdlustestimine

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Keskkonnamuutujad:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Väljund**: JSON, mis sisaldab latentsuse, läbilaskevõime ja esimese märgi mõõdikuid

### Seanss 04: mudelite võrdlus

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Keskkonnamuutujad:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Seanss 05: mitme agendi orkestreerimine

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Keskkonnamuutujad:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Seanss 06: mudelisuunaja

```bash
cd Workshop/samples
python -m session06.models_router
```

**Testib suunamisloogikat** mitme kavatsusega (kood, kokkuvõte, klassifitseerimine)

### Seanss 06: konveier

```bash
python -m session06.models_pipeline
```

**Keerukas mitmeetapiline konveier** planeerimise, täitmise ja täiustamisega

## Skriptid

### Võrdlustesti aruande eksportimine

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Väljund**: Markdowni tabel + JSON-mõõdikud

### Markdowni CLI-mustrite kontrollimine

```bash
python lint_markdown_cli.py --verbose
```

**Eesmärk**: Aegunud CLI-mustrite tuvastamine dokumentatsioonis

## Testimine

### Suitsutestid

```bash
cd Workshop
python -m tests.smoke
```

**Testid**: Võtmenäidiste põhifunktsionaalsus

## Tõrkeotsing

### Teenus ei tööta

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Mooduli importimise vead

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Ühenduse vead

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Mudel pole leitud

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Keskkonnamuutujate viide

### Põhikonfiguratsioon
| Muutuja | Vaikeväärtus | Kirjeldus |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Erineb | Kasutatav mudeli alias |
| `FOUNDRY_LOCAL_ENDPOINT` | (tühi) | Ühenduse loomine olemasoleva OpenAI-ga ühilduva teenusega |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Valikuline kohaliku SDK-teenuse sidumise URL |
| `SHOW_USAGE` | `0` | Näita tokenite kasutuse statistikat |
| `RETRY_ON_FAIL` | `1` | Luba korduskatsete loogika |
| `RETRY_BACKOFF` | `1.0` | Esialgne korduskatse viivitus (sekundit) |

### Seansipõhine
| Muutuja | Vaikeväärtus | Kirjeldus |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Manustamismudel |
| `RAG_QUESTION` | Vaata näidist | RAG-testi küsimus |
| `BENCH_MODELS` | Erineb | Komadega eraldatud mudelid |
| `BENCH_ROUNDS` | `3` | Võrdlustesti iteratsioonid |
| `BENCH_PROMPT` | Vaata näidist | Võrdlustesti viip |
| `BENCH_STREAM` | `0` | Mõõda latentsust esimese märgini |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Peamise agendi mudel |
| `AGENT_MODEL_EDITOR` | Peamine | Redaktoriagendi mudel |
| `SLM_ALIAS` | `qwen3-0.6b` | Väike keelemudel |
| `LLM_ALIAS` | `qwen2.5-7b` | Suur keelemudel |
| `COMPARE_PROMPT` | Vaata näidist | Võrdlusviip |

## Soovitatavad mudelid

### Arendus ja testimine
- **qwen3-0.6b** - Väike protsessoriga ühilduv lähtepunkt
- **phi-4-mini** - Tasakaalustatud kvaliteet ja kiirus
- **qwen2.5-0.5b** - Väga kiire klassifitseerimiseks
- **qwen3-1.7b** - Suurem Qwen 3 valik

### Tootmisstsenaariumid
- **phi-4-mini** - Üldotstarbeline
- **qwen2.5-coder-0.5b** - Koodi genereerimine
- **qwen2.5-7b** - Kvaliteetsed vastused

## SDK dokumentatsioon

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Pythoni SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Abi saamine

1. Kontrollige teenuse olekut: `foundry server status`
2. Vaadake logisid: kontrollige Foundry Locali teenuse logisid
3. Kontrollige SDK dokumentatsiooni: https://github.com/microsoft/Foundry-Local
4. Vaadake näidiskoodi: kõigil näidetel on üksikasjalikud docstringid

## Järgmised sammud

1. Läbige kõik töötoa seansid järjest
2. Katsetage erinevaid mudeleid
3. Kohandage näidiseid oma kasutusjuhtudele

---

**Viimati uuendatud**: 2025-01-08  
**Töötoa versioon**: Viimane  
**SDK**: Foundry Locali Pythoni SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->