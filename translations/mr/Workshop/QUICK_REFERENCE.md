# वर्कशॉप नमुने - झटपट संदर्भ कार्ड

**शेवटचे अद्यतन**: ८ ऑक्टोबर, २०२५

---

## 🚀 झटपट सुरुवात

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

## 📂 नमुन्यांचा आढावा

| सत्र | नमुना | उद्देश | वेळ |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | मूलभूत चॅट + स्ट्रीमिंग | ~३० सेकंद |
| 02 | `rag_pipeline.py` | एम्बेडिंगसह RAG | ~४५ सेकंद |
| 02 | `rag_eval_ragas.py` | RAG मूल्यमापन | ~६० सेकंद |
| 03 | `benchmark_oss_models.py` | मॉडेल बेंचमार्किंग | ~२ मिनिटे |
| 04 | `model_compare.py` | SLM विरुद्ध LLM | ~४५ सेकंद |
| 05 | `agents_orchestrator.py` | मल्टी-एजंट प्रणाली | ~६० सेकंद |
| 06 | `models_router.py` | उद्देश मार्गीकरण | ~४५ सेकंद |
| 06 | `models_pipeline.py` | बहु-चरणीय पाइपलाइन | ~६० सेकंद |

---

## 🛠️ पर्यावरणीय चल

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

## ✅ प्रमाणीकरण आणि चाचणी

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

### कनेक्शन त्रुटी
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### इम्पोर्ट त्रुटी
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### मॉडेल सापडले नाही
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### धीमी कामगिरी
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 सामान्य पद्धती

### मूलभूत चॅट
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### क्लायंट मिळवा
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### त्रुटी हाताळणी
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

## 📊 मॉडेल निवड

| मॉडेल | आकार | यासाठी सर्वोत्तम | वेग |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | ०.५B | जलद वर्गीकरण | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | ०.५B | जलद कोड निर्मिती | ⚡⚡⚡ |
| `qwen3-1.7b` | १.७B | सर्जनशील लेखन | ⚡⚡ |
| `phi-3.5-mini` | ३.५B | कोड, रिफॅक्टरिंग | ⚡⚡ |
| `qwen3-0.6b` | ०.६B | सामान्य वापर, सारांश | ⚡⚡⚡ |
| `phi-4-mini` | ४B | सामान्य वापर, सारांश | ⚡⚡ |
| `qwen2.5-7b` | ७B | गुंतागुंतीचा तर्क | ⚡ |

---

## 🔗 संसाधने

- **SDK दस्तऐवज**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **झटपट संदर्भ**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 टिपा

1. **क्लायंट्स कॅश करा**: `workshop_utils` तुमच्यासाठी कॅशे तयार करते
2. **लहान मॉडेल्स वापरा**: सुरुवात करा `qwen3-0.6b` चाचणीसाठी
3. **वापराची आकडेवारी सक्षम करा**: सेट करा `SHOW_USAGE=1` टोकन्सचा मागोवा घेण्यासाठी
4. **बॅच प्रक्रिया**: अनेक प्रॉम्प्ट्स क्रमाक्रमाने प्रक्रिया करा
5. **कमी करा max_tokens**: जलद प्रतिसादांसाठी विलंब कमी होतो

---

## 🎯 नमुना वर्कफ्लो

### सर्वकाही तपासा
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### मॉडेल्सचे बेंचमार्क करा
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

### मल्टी-एजंट प्रणाली
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**झटपट मदत**: याच्या साहाय्याने कोणताही नमुना चालवा `--help` यामधील `samples` डिरेक्टरी किंवा docstring तपासा:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**सर्व नमुने ऑक्टोबर २०२५ मध्ये Foundry Local SDK च्या सर्वोत्तम पद्धतींनुसार अद्ययावत केले** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->