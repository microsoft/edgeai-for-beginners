# वर्कशॉप के नमूने - त्वरित संदर्भ कार्ड

**अंतिम अपडेट**: 8 अक्टूबर, 2025

---

## 🚀 त्वरित शुरुआत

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

## 📂 नमूनों का अवलोकन

| सत्र | नमूना | उद्देश्य | समय |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | बुनियादी चैट + स्ट्रीमिंग | ~30 सेकंड |
| 02 | `rag_pipeline.py` | एम्बेडिंग के साथ RAG | ~45 सेकंड |
| 02 | `rag_eval_ragas.py` | RAG मूल्यांकन | ~60 सेकंड |
| 03 | `benchmark_oss_models.py` | मॉडल बेंचमार्किंग | ~2 मिनट |
| 04 | `model_compare.py` | SLM बनाम LLM | ~45 सेकंड |
| 05 | `agents_orchestrator.py` | मल्टी-एजेंट सिस्टम | ~60 सेकंड |
| 06 | `models_router.py` | इरादा रूटिंग | ~45 सेकंड |
| 06 | `models_pipeline.py` | मल्टी-स्टेप पाइपलाइन | ~60 सेकंड |

---

## 🛠️ पर्यावरण चर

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

### सत्र-विशिष्ट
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

## ✅ मान्यता और परीक्षण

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

### कनेक्शन त्रुटि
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

### मॉडल नहीं मिला
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### धीमा प्रदर्शन
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 सामान्य पैटर्न

### बुनियादी चैट
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### क्लाइंट प्राप्त करें
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### त्रुटि प्रबंधन
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### स्ट्रीमिंग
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

## 📊 मॉडल का चयन

| मॉडल | आकार | इसके लिए सर्वोत्तम | गति |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | तेज़ वर्गीकरण | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | त्वरित कोड निर्माण | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | रचनात्मक लेखन | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | कोड, रीफैक्टरिंग | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | सामान्य उपयोग, सारांश | ⚡⚡⚡ |
| `phi-4-mini` | 4B | सामान्य उपयोग, सारांश | ⚡⚡ |
| `qwen2.5-7b` | 7B | जटिल तर्क-विचार | ⚡ |

---

## 🔗 संसाधन

- **SDK दस्तावेज़**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **त्वरित संदर्भ**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 सुझाव

1. **क्लाइंट कैश करें**: `workshop_utils` आपके लिए कैश करता है
2. **छोटे मॉडल इस्तेमाल करें**: शुरुआत करें `qwen3-0.6b` परीक्षण के लिए
3. **उपयोग आँकड़े सक्षम करें**: सेट करें `SHOW_USAGE=1` टोकन ट्रैक करने के लिए
4. **बैच प्रोसेसिंग**: एक के बाद एक कई प्रॉम्प्ट संसाधित करें
5. **कम करें max_tokens**: त्वरित प्रतिक्रियाओं के लिए विलंबता घटाता है

---

## 🎯 नमूना वर्कफ़्लो

### सब कुछ जाँचें
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### मॉडलों का बेंचमार्क करें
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

### मल्टी-एजेंट सिस्टम
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**त्वरित सहायता**: कोई भी नमूना इस कमांड से चलाएँ `--help` डायरेक्टरी से `samples` या docstring देखें:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**सभी नमूने अक्टूबर 2025 में Foundry Local SDK की सर्वोत्तम कार्यप्रणालियों के साथ अपडेट किए गए** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->