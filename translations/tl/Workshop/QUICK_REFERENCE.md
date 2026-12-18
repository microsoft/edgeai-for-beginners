# Mga Halimbawa sa Workshop - Mabilisang Gabay na Sanggunian

**Huling Na-update**: Oktubre 8, 2025

---

## 🚀 Mabilisang Pagsisimula

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 Pangkalahatang-ideya ng mga Halimbawa

| Sesyon | Halimbawa | Layunin | Oras |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Pangunahing chat + streaming | ~30s |
| 02 | `rag_pipeline.py` | RAG gamit ang mga embedding | ~45s |
| 02 | `rag_eval_ragas.py` | Pagsusuri ng RAG | ~60s |
| 03 | `benchmark_oss_models.py` | Pag-benchmark ng mga modelo | ~2m |
| 04 | `model_compare.py` | SLM kumpara sa LLM | ~45s |
| 05 | `agents_orchestrator.py` | Sistemang multi-agent | ~60s |
| 06 | `models_router.py` | Pag-ruta ng intensyon | ~45s |
| 06 | `models_pipeline.py` | Pipeline na maraming hakbang | ~60s |

---

## 🛠️ Mga Variable ng Kapaligiran

### Mahahalaga
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### Partikular sa Sesyon
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ Pagpapatunay at Pagsubok

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 Pag-troubleshoot

### Error sa Koneksyon
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Error sa Pag-import
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Hindi Nahanap ang Modelo
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Mabagal ang Pagganap
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Mga Karaniwang Pattern

### Pangunahing Chat
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Kunin ang Client
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Pangangasiwa ng Error
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Streaming
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 Pagpili ng Modelo

| Modelo | Laki | Pinakamainam Para sa | Bilis |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Mabilisang pag-uuri | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Mabilisang pagbuo ng code | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Malikhaing pagsulat | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Code, refactoring | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Pangkalahatang gamit, pagbubuod | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Pangkalahatang gamit, pagbubuod | ⚡⚡ |
| `qwen2.5-7b` | 7B | Masalimuot na pangangatwiran | ⚡ |

---

## 🔗 Mga Mapagkukunan

- **Dokumentasyon ng SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Mabilisang Sanggunian**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Mga Tip

1. **I-cache ang mga client**: `workshop_utils` awtomatiko itong nagka-cache para sa iyo
2. **Gumamit ng mas maliliit na modelo**: Magsimula sa `qwen3-0.6b` para sa pagsubok
3. **I-enable ang mga istatistika ng paggamit**: Itakda ang `SHOW_USAGE=1` para subaybayan ang mga token
4. **Pagproseso nang pang-batch**: Sunud-sunod na iproseso ang maraming prompt
5. **Ibaba ang max_tokens**: Binabawasan nito ang latency para sa mabilisang mga tugon

---

## 🎯 Mga Daloy ng Trabaho ng Halimbawa

### Subukan ang Lahat
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### I-benchmark ang mga Modelo
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Pipeline ng RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Sistemang Multi-Agent
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Mabilisang Tulong**: Patakbuhin ang anumang halimbawa gamit ang `--help` mula sa `samples` direktoryo o tingnan ang docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Na-update ang lahat ng halimbawa noong Oktubre 2025 alinsunod sa pinakamahuhusay na kasanayan sa Foundry Local SDK ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->