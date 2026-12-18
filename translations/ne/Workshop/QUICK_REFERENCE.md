# वर्कशपका नमुनाहरू - द्रुत सन्दर्भ कार्ड

**अन्तिम अद्यावधिक**: अक्टोबर ८, २०२५

---

## 🚀 द्रुत सुरुवात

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

## 📂 नमुनाहरूको अवलोकन

| सत्र | नमुना | उद्देश्य | समय |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | आधारभूत च्याट + स्ट्रिमिङ | ~३० सेकेन्ड |
| 02 | `rag_pipeline.py` | इम्बेडिङसहित RAG | ~४५ सेकेन्ड |
| 02 | `rag_eval_ragas.py` | RAG मूल्याङ्कन | ~६० सेकेन्ड |
| 03 | `benchmark_oss_models.py` | मोडेल बेन्चमार्किङ | ~२ मिनेट |
| 04 | `model_compare.py` | SLM र LLM | ~४५ सेकेन्ड |
| 05 | `agents_orchestrator.py` | बहु-एजेन्ट प्रणाली | ~६० सेकेन्ड |
| 06 | `models_router.py` | इन्टेन्ट राउटिङ | ~४५ सेकेन्ड |
| 06 | `models_pipeline.py` | बहु-चरण पाइपलाइन | ~६० सेकेन्ड |

---

## 🛠️ वातावरणका चरहरू

### आवश्यक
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

### सत्रअनुसार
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

## ✅ प्रमाणीकरण र परीक्षण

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

## 🐛 समस्या निवारण

### जडान त्रुटि
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### इम्पोर्ट त्रुटि
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### मोडेल फेला परेन
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### ढिलो कार्यसम्पादन
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 सामान्य ढाँचाहरू

### आधारभूत च्याट
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### क्लाइन्ट प्राप्त गर्नुहोस्
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### त्रुटि व्यवस्थापन
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### स्ट्रिमिङ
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

## 📊 मोडेल छनोट

| मोडेल | आकार | उपयुक्त प्रयोग | गति |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | ०.५B | द्रुत वर्गीकरण | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | ०.५B | द्रुत कोड सिर्जना | ⚡⚡⚡ |
| `qwen3-1.7b` | १.७B | सृजनात्मक लेखन | ⚡⚡ |
| `phi-3.5-mini` | ३.५B | कोड, पुनर्संरचना | ⚡⚡ |
| `qwen3-0.6b` | ०.६B | सामान्य, सारांश | ⚡⚡⚡ |
| `phi-4-mini` | ४B | सामान्य, सारांश | ⚡⚡ |
| `qwen2.5-7b` | ७B | जटिल तर्कशक्ति | ⚡ |

---

## 🔗 स्रोतहरू

- **SDK कागजातहरू**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **द्रुत सन्दर्भ**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 सुझावहरू

1. **क्लाइन्टहरू क्यास गर्नुहोस्**: `workshop_utils` तपाईंका लागि क्यास गर्छ
2. **सानो मोडेलहरू प्रयोग गर्नुहोस्**: यसबाट सुरु गर्नुहोस् `qwen3-0.6b` परीक्षणका लागि
3. **प्रयोग तथ्याङ्क सक्षम गर्नुहोस्**: सेट गर्नुहोस् `SHOW_USAGE=1` टोकनहरू ट्र्याक गर्न
4. **ब्याच प्रशोधन**: धेरै प्रॉम्प्टहरू क्रमशः प्रशोधन गर्नुहोस्
5. **घटाउनुहोस् max_tokens**: द्रुत प्रतिक्रियाका लागि विलम्बता घटाउँछ

---

## 🎯 नमुना कार्यप्रवाहहरू

### सबै कुरा परीक्षण गर्नुहोस्
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### मोडेलहरूको बेन्चमार्क गर्नुहोस्
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG पाइपलाइन
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### बहु-एजेन्ट प्रणाली
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**द्रुत सहायता**: कुनै पनि नमुना यसरी चलाउनुहोस् `--help` यसबाट `samples` डाइरेक्टरी वा docstring हेर्नुहोस्:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**सबै नमुनाहरू अक्टोबर २०२५ मा Foundry Local SDK का उत्कृष्ट अभ्यासहरूअनुसार अद्यावधिक गरिएका छन् ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->