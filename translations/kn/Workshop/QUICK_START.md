# ಕಾರ್ಯಾಗಾರದ ತ್ವರಿತ ಪ್ರಾರಂಭ ಮಾರ್ಗದರ್ಶಿ

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

### 1. Foundry Local ಅನ್ನು ಸ್ಥಾಪಿಸಿ

ಅಧಿಕೃತ ಸ್ಥಾಪನಾ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಅನುಸರಿಸಿ:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Python ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ

Workshop ಡೈರೆಕ್ಟರಿಯಿಂದ:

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

## ಕಾರ್ಯಾಗಾರದ ಮಾದರಿಗಳನ್ನು ರನ್ ಮಾಡುವುದು

### ಅಧಿವೇಶನ 01: ಮೂಲಭೂತ ಚಾಟ್

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**ಪರಿಸರ ಚರಗಳು:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### ಅಧಿವೇಶನ 02: RAG ಪೈಪ್‌ಲೈನ್

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**ಪರಿಸರ ಚರಗಳು:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### ಅಧಿವೇಶನ 02: RAG ಮೌಲ್ಯಮಾಪನ (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**ಸೂಚನೆ**: ಇದಕ್ಕೆ ಹೆಚ್ಚುವರಿ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಬೇಕಾಗುತ್ತದೆ: `requirements.txt`

### ಅಧಿವೇಶನ 03: ಬೆಂಚ್‌ಮಾರ್ಕಿಂಗ್

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**ಪರಿಸರ ಚರಗಳು:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**ಔಟ್‌ಪುಟ್**: ವಿಳಂಬ, ಥ್ರೂಪುಟ್ ಮತ್ತು ಮೊದಲ ಟೋಕನ್‌ನ ಮೆಟ್ರಿಕ್‌ಗಳನ್ನು ಒಳಗೊಂಡ JSON

### ಅಧಿವೇಶನ 04: ಮಾದರಿಗಳ ಹೋಲಿಕೆ

```bash
cd Workshop/samples
python -m session04.model_compare
```

**ಪರಿಸರ ಚರಗಳು:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### ಅಧಿವೇಶನ 05: ಬಹು-ಏಜೆಂಟ್ ಸಂಯೋಜನೆ

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**ಪರಿಸರ ಚರಗಳು:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### ಅಧಿವೇಶನ 06: ಮಾದರಿ ರೂಟರ್

```bash
cd Workshop/samples
python -m session06.models_router
```

**ರೂಟಿಂಗ್ ತರ್ಕವನ್ನು ಪರೀಕ್ಷಿಸುತ್ತದೆ** ಬಹು ಉದ್ದೇಶಗಳೊಂದಿಗೆ (ಕೋಡ್, ಸಾರಾಂಶ, ವರ್ಗೀಕರಣ)

### ಅಧಿವೇಶನ 06: ಪೈಪ್‌ಲೈನ್

```bash
python -m session06.models_pipeline
```

**ಸಂಕೀರ್ಣ ಬಹು-ಹಂತದ ಪೈಪ್‌ಲೈನ್** ಯೋಜನೆ, ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಮತ್ತು ಪರಿಷ್ಕರಣೆಯೊಂದಿಗೆ

## ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು

### ಬೆಂಚ್‌ಮಾರ್ಕ್ ವರದಿಯನ್ನು ರಫ್ತು ಮಾಡಿ

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**ಔಟ್‌ಪುಟ್**: Markdown ಟೇಬಲ್ + JSON ಮೆಟ್ರಿಕ್‌ಗಳು

### Markdown CLI ಮಾದರಿಗಳ ಲಿಂಟಿಂಗ್

```bash
python lint_markdown_cli.py --verbose
```

**ಉದ್ದೇಶ**: ದಸ್ತಾವೇಜೀಕರಣದಲ್ಲಿನ ಹಳೆಯ CLI ಮಾದರಿಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಿ

## ಪರೀಕ್ಷೆ

### ಸ್ಮೋಕ್ ಪರೀಕ್ಷೆಗಳು

```bash
cd Workshop
python -m tests.smoke
```

**ಪರೀಕ್ಷಿಸುತ್ತದೆ**: ಪ್ರಮುಖ ಮಾದರಿಗಳ ಮೂಲಭೂತ ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು

## ದೋಷನಿವಾರಣೆ

### ಸೇವೆಯು ಚಾಲನೆಯಲ್ಲಿಲ್ಲ

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### ಮಾಡ್ಯೂಲ್ ಆಮದು ದೋಷಗಳು

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### ಸಂಪರ್ಕ ದೋಷಗಳು

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### ಮಾದರಿ ಕಂಡುಬಂದಿಲ್ಲ

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## ಪರಿಸರ ಚರಗಳ ಉಲ್ಲೇಖ

### ಮೂಲ ಸಂರಚನೆ
| ಚರ | ಡೀಫಾಲ್ಟ್ | ವಿವರಣೆ |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | ಬದಲಾಗುತ್ತದೆ | ಬಳಸಬೇಕಾದ ಮಾದರಿ ಅಲಿಯಾಸ್ |
| `FOUNDRY_LOCAL_ENDPOINT` | (ಖಾಲಿ) | ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ OpenAI-ಹೊಂದಾಣಿಕೆಯ ಸೇವೆಗೆ ಸಂಪರ್ಕಿಸಿ |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | ಐಚ್ಛಿಕ ಸ್ಥಳೀಯ SDK ಸೇವೆಯ ಬೈಂಡ್ URL |
| `SHOW_USAGE` | `0` | ಟೋಕನ್ ಬಳಕೆಯ ಅಂಕಿಅಂಶಗಳನ್ನು ತೋರಿಸಿ |
| `RETRY_ON_FAIL` | `1` | ಮರುಪ್ರಯತ್ನ ತರ್ಕವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ |
| `RETRY_BACKOFF` | `1.0` | ಆರಂಭಿಕ ಮರುಪ್ರಯತ್ನ ವಿಳಂಬ (ಸೆಕೆಂಡುಗಳು) |

### ಅಧಿವೇಶನ-ನಿರ್ದಿಷ್ಟ
| ಚರ | ಡೀಫಾಲ್ಟ್ | ವಿವರಣೆ |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | ಎಂಬೆಡಿಂಗ್ ಮಾದರಿ |
| `RAG_QUESTION` | ಮಾದರಿಯನ್ನು ನೋಡಿ | RAG ಪರೀಕ್ಷಾ ಪ್ರಶ್ನೆ |
| `BENCH_MODELS` | ಬದಲಾಗುತ್ತದೆ | ಅಲ್ಪವಿರಾಮದಿಂದ ಪ್ರತ್ಯೇಕಿಸಿದ ಮಾದರಿಗಳು |
| `BENCH_ROUNDS` | `3` | ಬೆಂಚ್‌ಮಾರ್ಕ್ ಪುನರಾವರ್ತನೆಗಳು |
| `BENCH_PROMPT` | ಮಾದರಿಯನ್ನು ನೋಡಿ | ಬೆಂಚ್‌ಮಾರ್ಕ್ ಪ್ರಾಂಪ್ಟ್ |
| `BENCH_STREAM` | `0` | ಮೊದಲ ಟೋಕನ್‌ನ ವಿಳಂಬವನ್ನು ಅಳೆಯಿರಿ |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | ಪ್ರಾಥಮಿಕ ಏಜೆಂಟ್ ಮಾದರಿ |
| `AGENT_MODEL_EDITOR` | ಪ್ರಾಥಮಿಕ | ಎಡಿಟರ್ ಏಜೆಂಟ್ ಮಾದರಿ |
| `SLM_ALIAS` | `qwen3-0.6b` | ಸಣ್ಣ ಭಾಷಾ ಮಾದರಿ |
| `LLM_ALIAS` | `qwen2.5-7b` | ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿ |
| `COMPARE_PROMPT` | ಮಾದರಿಯನ್ನು ನೋಡಿ | ಹೋಲಿಕೆ ಪ್ರಾಂಪ್ಟ್ |

## ಶಿಫಾರಸು ಮಾಡಲಾದ ಮಾದರಿಗಳು

### ಅಭಿವೃದ್ಧಿ ಮತ್ತು ಪರೀಕ್ಷೆ
- **qwen3-0.6b** - CPUನಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸಬಲ್ಲ ಸಣ್ಣ ಆರಂಭಿಕ ಆಯ್ಕೆ
- **phi-4-mini** - ಗುಣಮಟ್ಟ ಮತ್ತು ವೇಗದ ಸಮತೋಲನ
- **qwen2.5-0.5b** - ವರ್ಗೀಕರಣಕ್ಕೆ ಅತ್ಯಂತ ವೇಗವಾಗಿದೆ
- **qwen3-1.7b** - Qwen 3ರ ದೊಡ್ಡ ಆಯ್ಕೆ

### ಉತ್ಪಾದನಾ ಸನ್ನಿವೇಶಗಳು
- **phi-4-mini** - ಸಾಮಾನ್ಯ ಉದ್ದೇಶದ ಬಳಕೆ
- **qwen2.5-coder-0.5b** - ಕೋಡ್ ರಚನೆ
- **qwen2.5-7b** - ಉತ್ತಮ ಗುಣಮಟ್ಟದ ಪ್ರತಿಕ್ರಿಯೆಗಳು

## SDK ದಸ್ತಾವೇಜೀಕರಣ

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## ಸಹಾಯ ಪಡೆಯಿರಿ

1. ಸೇವೆಯ ಸ್ಥಿತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ: `foundry server status`
2. ಲಾಗ್‌ಗಳನ್ನು ವೀಕ್ಷಿಸಿ: Foundry Local ಸೇವೆಯ ಲಾಗ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ
3. SDK ದಸ್ತಾವೇಜನ್ನು ಪರಿಶೀಲಿಸಿ: https://github.com/microsoft/Foundry-Local
4. ಮಾದರಿ ಕೋಡ್ ಪರಿಶೀಲಿಸಿ: ಎಲ್ಲಾ ಮಾದರಿಗಳಲ್ಲಿ ವಿವರವಾದ ಡಾಕ್‌ಸ್ಟ್ರಿಂಗ್‌ಗಳಿವೆ

## ಮುಂದಿನ ಹಂತಗಳು

1. ಎಲ್ಲಾ ಕಾರ್ಯಾಗಾರದ ಅಧಿವೇಶನಗಳನ್ನು ಕ್ರಮವಾಗಿ ಪೂರ್ಣಗೊಳಿಸಿ
2. ವಿಭಿನ್ನ ಮಾದರಿಗಳೊಂದಿಗೆ ಪ್ರಯೋಗ ಮಾಡಿ
3. ನಿಮ್ಮ ಬಳಕೆಯ ಸಂದರ್ಭಗಳಿಗೆ ಮಾದರಿಗಳನ್ನು ಮಾರ್ಪಡಿಸಿ

---

**ಕೊನೆಯದಾಗಿ ನವೀಕರಿಸಿದ್ದು**: 2025-01-08  
**ಕಾರ್ಯಾಗಾರದ ಆವೃತ್ತಿ**: ಇತ್ತೀಚಿನ  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->