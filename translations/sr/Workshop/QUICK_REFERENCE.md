# Примери за радионицу — кратка референтна картица

**Последње ажурирање**: 8. октобар 2025.

---

## 🚀 Брзи почетак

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

## 📂 Преглед примера

| Сесија | Пример | Намена | Време |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Основно ћаскање + стримовање | ~30 сек |
| 02 | `rag_pipeline.py` | RAG са уграђивањима | ~45 сек |
| 02 | `rag_eval_ragas.py` | RAG евалуација | ~60 сек |
| 03 | `benchmark_oss_models.py` | Поређење перформанси модела | ~2 мин |
| 04 | `model_compare.py` | SLM у односу на LLM | ~45 сек |
| 05 | `agents_orchestrator.py` | Систем са више агената | ~60 сек |
| 06 | `models_router.py` | Усмеравање намере | ~45 сек |
| 06 | `models_pipeline.py` | Вишекорачни процес | ~60 сек |

---

## 🛠️ Променљиве окружења

### Основно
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

### Специфично за сесију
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

## ✅ Валидација и тестирање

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

## 🐛 Решавање проблема

### Грешка при повезивању
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Грешка при увозу
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Модел није пронађен
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Споре перформансе
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Уобичајени обрасци

### Основно ћаскање
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Преузимање клијента
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Обрада грешака
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Стримовање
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

## 📊 Избор модела

| Модел | Величина | Најбоље за | Брзина |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Брзу класификацију | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Брзо генерисање кода | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Креативно писање | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Код и рефакторисање | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Општу употребу и сажимање | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Општу употребу и сажимање | ⚡⚡ |
| `qwen2.5-7b` | 7B | Сложено закључивање | ⚡ |

---

## 🔗 Ресурси

- **SDK документација**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Брзи подсетник**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Савети

1. **Кеширајте клијенте**: `workshop_utils` кешира уместо вас
2. **Користите мање моделе**: Почните са `qwen3-0.6b` за тестирање
3. **Омогућите статистику коришћења**: Поставите `SHOW_USAGE=1` да бисте пратили токене
4. **Групна обрада**: Обрадите више упита један за другим
5. **Смањите max_tokens max_tokens**: Смањује кашњење за брзе одговоре

---

## 🎯 Пример токова рада

### Тестирајте све
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Упоредите перформансе модела
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG процес
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Систем са више агената
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Брза помоћ**: Покрените било који пример помоћу `--help` из директоријума `samples` или проверите docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Сви примери су ажурирани у октобру 2025. у складу са најбољим праксама за Foundry Local SDK ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->