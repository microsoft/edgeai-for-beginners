# వర్క్‌షాప్ త్వరిత ప్రారంభ మార్గదర్శిని

## ముందస్తు అవసరాలు

### 1. Foundry Local‌ను ఇన్‌స్టాల్ చేయండి

అధికారిక ఇన్‌స్టాలేషన్ మార్గదర్శిని అనుసరించండి:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Python డిపెండెన్సీలను ఇన్‌స్టాల్ చేయండి

Workshop డైరెక్టరీ నుండి:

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

## వర్క్‌షాప్ నమూనాలను అమలు చేయడం

### సెషన్ 01: ప్రాథమిక చాట్

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**పర్యావరణ వేరియబుల్స్:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### సెషన్ 02: RAG పైప్‌లైన్

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**పర్యావరణ వేరియబుల్స్:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### సెషన్ 02: RAG మూల్యాంకనం (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**గమనిక**: దీనితో ఇన్‌స్టాల్ చేసిన అదనపు డిపెండెన్సీలు అవసరం `requirements.txt`

### సెషన్ 03: బెంచ్‌మార్కింగ్

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**పర్యావరణ వేరియబుల్స్:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**అవుట్‌పుట్**: లేటెన్సీ, నిర్గమ సామర్థ్యం, మొదటి టోకెన్ కొలమానాలతో కూడిన JSON

### సెషన్ 04: మోడల్ పోలిక

```bash
cd Workshop/samples
python -m session04.model_compare
```

**పర్యావరణ వేరియబుల్స్:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### సెషన్ 05: మల్టీ-ఏజెంట్ ఆర్కెస్ట్రేషన్

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**పర్యావరణ వేరియబుల్స్:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### సెషన్ 06: మోడల్ రౌటర్

```bash
cd Workshop/samples
python -m session06.models_router
```

**రౌటింగ్ లాజిక్‌ను పరీక్షిస్తుంది** బహుళ ఉద్దేశాలతో (కోడ్, సారాంశం, వర్గీకరణ)

### సెషన్ 06: పైప్‌లైన్

```bash
python -m session06.models_pipeline
```

**సంక్లిష్టమైన బహుళ-దశల పైప్‌లైన్** ప్రణాళిక, అమలు, మెరుగుదలతో

## స్క్రిప్ట్‌లు

### బెంచ్‌మార్క్ నివేదికను ఎగుమతి చేయండి

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**అవుట్‌పుట్**: Markdown పట్టిక + JSON కొలమానాలు

### Markdown CLI నమూనాలను లింట్ చేయండి

```bash
python lint_markdown_cli.py --verbose
```

**ఉద్దేశ్యం**: డాక్యుమెంటేషన్‌లో పాతబడిన CLI నమూనాలను గుర్తించడం

## పరీక్షించడం

### స్మోక్ పరీక్షలు

```bash
cd Workshop
python -m tests.smoke
```

**పరీక్షలు**: ప్రధాన నమూనాల ప్రాథమిక కార్యాచరణ

## ట్రబుల్‌షూటింగ్

### సేవ అమలులో లేదు

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### మాడ్యూల్ దిగుమతి లోపాలు

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### కనెక్షన్ లోపాలు

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### మోడల్ కనుగొనబడలేదు

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## పర్యావరణ వేరియబుల్స్ సూచన

### ప్రధాన కాన్ఫిగరేషన్
| వేరియబుల్ | డిఫాల్ట్ | వివరణ |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | మారుతూ ఉంటుంది | ఉపయోగించాల్సిన మోడల్ అలియాస్ |
| `FOUNDRY_LOCAL_ENDPOINT` | (ఖాళీ) | ఇప్పటికే ఉన్న OpenAI-అనుకూల సేవకు కనెక్ట్ చేయండి |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | ఐచ్ఛిక స్థానిక SDK సేవ బైండ్ URL |
| `SHOW_USAGE` | `0` | టోకెన్ వినియోగ గణాంకాలను చూపించండి |
| `RETRY_ON_FAIL` | `1` | రీట్రై లాజిక్‌ను ప్రారంభించండి |
| `RETRY_BACKOFF` | `1.0` | ప్రారంభ రీట్రై ఆలస్యం (సెకన్లు) |

### సెషన్-నిర్దిష్ట
| వేరియబుల్ | డిఫాల్ట్ | వివరణ |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | ఎంబెడ్డింగ్ మోడల్ |
| `RAG_QUESTION` | నమూనాను చూడండి | RAG పరీక్ష ప్రశ్న |
| `BENCH_MODELS` | మారుతూ ఉంటుంది | కామాలతో వేరు చేసిన మోడళ్లు |
| `BENCH_ROUNDS` | `3` | బెంచ్‌మార్క్ పునరావృతాలు |
| `BENCH_PROMPT` | నమూనాను చూడండి | బెంచ్‌మార్క్ ప్రాంప్ట్ |
| `BENCH_STREAM` | `0` | మొదటి టోకెన్ లేటెన్సీని కొలవండి |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | ప్రధాన ఏజెంట్ మోడల్ |
| `AGENT_MODEL_EDITOR` | ప్రధాన | ఎడిటర్ ఏజెంట్ మోడల్ |
| `SLM_ALIAS` | `qwen3-0.6b` | చిన్న భాషా మోడల్ |
| `LLM_ALIAS` | `qwen2.5-7b` | పెద్ద భాషా మోడల్ |
| `COMPARE_PROMPT` | నమూనాను చూడండి | పోలిక ప్రాంప్ట్ |

## సిఫార్సు చేసిన మోడళ్లు

### అభివృద్ధి & పరీక్షలు
- **qwen3-0.6b** - CPUపై అమలు చేయగల చిన్న ప్రారంభ ఎంపిక
- **phi-4-mini** - నాణ్యత మరియు వేగం మధ్య సమతుల్యత
- **qwen2.5-0.5b** - వర్గీకరణకు చాలా వేగవంతమైనది
- **qwen3-1.7b** - పెద్ద Qwen 3 ఎంపిక

### ప్రొడక్షన్ సందర్భాలు
- **phi-4-mini** - సాధారణ వినియోగం కోసం
- **qwen2.5-coder-0.5b** - కోడ్ రూపొందించడం
- **qwen2.5-7b** - అధిక నాణ్యత గల ప్రతిస్పందనలు

## SDK డాక్యుమెంటేషన్

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## సహాయం పొందడం

1. సేవ స్థితిని తనిఖీ చేయండి: `foundry server status`
2. లాగ్‌లను చూడండి: Foundry Local సేవ లాగ్‌లను తనిఖీ చేయండి
3. SDK డాక్యుమెంటేషన్‌ను తనిఖీ చేయండి: https://github.com/microsoft/Foundry-Local
4. నమూనా కోడ్‌ను పరిశీలించండి: అన్ని నమూనాల్లో వివరణాత్మక డాక్‌స్ట్రింగ్‌లు ఉన్నాయి

## తదుపరి దశలు

1. అన్ని వర్క్‌షాప్ సెషన్‌లను క్రమంగా పూర్తి చేయండి
2. విభిన్న మోడళ్లతో ప్రయోగాలు చేయండి
3. మీ వినియోగ సందర్భాల కోసం నమూనాలను సవరించండి

---

**చివరిగా నవీకరించిన తేదీ**: 2025-01-08  
**వర్క్‌షాప్ వెర్షన్**: తాజా  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->