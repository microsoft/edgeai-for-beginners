# वर्कशॉपसाठी झटपट प्रारंभ मार्गदर्शक

## पूर्वतयारी

### 1. Foundry Local स्थापित करा

अधिकृत स्थापना मार्गदर्शकाचे अनुसरण करा:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Python अवलंबने स्थापित करा

Workshop निर्देशिकेतून:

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

## वर्कशॉपचे नमुने चालवणे

### सत्र 01: मूलभूत चॅट

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**पर्यावरण चल:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### सत्र 02: RAG पाइपलाइन

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**पर्यावरण चल:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### सत्र 02: RAG मूल्यमापन (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**टीप**: याद्वारे स्थापित कराव्या लागणाऱ्या अतिरिक्त अवलंबनांची आवश्यकता आहे `requirements.txt`

### सत्र 03: बेंचमार्किंग

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**पर्यावरण चल:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**आउटपुट**: विलंब, थ्रूपुट आणि पहिल्या टोकनच्या मेट्रिक्ससह JSON

### सत्र 04: मॉडेलची तुलना

```bash
cd Workshop/samples
python -m session04.model_compare
```

**पर्यावरण चल:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### सत्र 05: मल्टी-एजंट ऑर्केस्ट्रेशन

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**पर्यावरण चल:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### सत्र 06: मॉडेल राउटर

```bash
cd Workshop/samples
python -m session06.models_router
```

**राउटिंग लॉजिकची चाचणी करते** अनेक उद्दिष्टांसह (कोड, सारांश, वर्गीकरण)

### सत्र 06: पाइपलाइन

```bash
python -m session06.models_pipeline
```

**गुंतागुंतीची बहु-चरणीय पाइपलाइन** नियोजन, अंमलबजावणी आणि परिष्करणासह

## स्क्रिप्ट्स

### बेंचमार्क अहवाल निर्यात करा

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**आउटपुट**: Markdown तक्ता + JSON मेट्रिक्स

### Markdown CLI पॅटर्नची लिंट तपासणी

```bash
python lint_markdown_cli.py --verbose
```

**उद्देश**: दस्तऐवजीकरणातील कालबाह्य CLI पॅटर्न शोधणे

## चाचणी

### धावती चाचणी

```bash
cd Workshop
python -m tests.smoke
```

**चाचण्या**: मुख्य नमुन्यांची मूलभूत कार्यक्षमता

## समस्यानिवारण

### सेवा चालू नाही

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### मॉड्यूल आयात त्रुटी

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### कनेक्शन त्रुटी

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### मॉडेल सापडले नाही

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## पर्यावरण चलांचा संदर्भ

### मुख्य कॉन्फिगरेशन
| चल | मूलभूत मूल्य | वर्णन |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | बदलते | वापरायचा मॉडेल उपनाम |
| `FOUNDRY_LOCAL_ENDPOINT` | (रिक्त) | आधीपासून सुरू असलेल्या OpenAI-सुसंगत सेवेशी कनेक्ट करा |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | पर्यायी स्थानिक SDK सेवा बाइंड URL |
| `SHOW_USAGE` | `0` | टोकन वापराची आकडेवारी दाखवा |
| `RETRY_ON_FAIL` | `1` | पुन्हा प्रयत्न करण्याचे लॉजिक सक्षम करा |
| `RETRY_BACKOFF` | `1.0` | पुन्हा प्रयत्न करण्यासाठी सुरुवातीचा विलंब (सेकंद) |

### सत्र-विशिष्ट
| चल | मूलभूत मूल्य | वर्णन |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | एम्बेडिंग मॉडेल |
| `RAG_QUESTION` | नमुना पहा | RAG चाचणी प्रश्न |
| `BENCH_MODELS` | बदलते | स्वल्पविरामाने विभक्त केलेली मॉडेल्स |
| `BENCH_ROUNDS` | `3` | बेंचमार्क पुनरावृत्ती |
| `BENCH_PROMPT` | नमुना पहा | बेंचमार्क प्रॉम्प्ट |
| `BENCH_STREAM` | `0` | पहिल्या टोकनचा विलंब मोजा |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | प्राथमिक एजंट मॉडेल |
| `AGENT_MODEL_EDITOR` | प्राथमिक | संपादक एजंट मॉडेल |
| `SLM_ALIAS` | `qwen3-0.6b` | लहान भाषा मॉडेल |
| `LLM_ALIAS` | `qwen2.5-7b` | मोठे भाषा मॉडेल |
| `COMPARE_PROMPT` | नमुना पहा | तुलना प्रॉम्प्ट |

## शिफारस केलेली मॉडेल्स

### विकास आणि चाचणी
- **qwen3-0.6b** - CPU वर चालण्यास सक्षम असा सुरुवातीचा छोटा पर्याय
- **phi-4-mini** - गुणवत्ता आणि वेग यांचा संतुलित मेळ
- **qwen2.5-0.5b** - वर्गीकरणासाठी अतिशय जलद
- **qwen3-1.7b** - Qwen 3 चा मोठा पर्याय

### उत्पादन परिस्थिती
- **phi-4-mini** - सर्वसाधारण वापरासाठी
- **qwen2.5-coder-0.5b** - कोड निर्मिती
- **qwen2.5-7b** - उच्च दर्जाची उत्तरे

## SDK दस्तऐवजीकरण

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## मदत मिळवा

1. सेवेची स्थिती तपासा: `foundry server status`
2. लॉग पहा: Foundry Local सेवा लॉग तपासा
3. SDK दस्तऐवज तपासा: https://github.com/microsoft/Foundry-Local
4. नमुना कोडचे पुनरावलोकन करा: सर्व नमुन्यांमध्ये तपशीलवार docstrings आहेत

## पुढील पायऱ्या

1. वर्कशॉपची सर्व सत्रे क्रमाने पूर्ण करा
2. वेगवेगळ्या मॉडेल्ससह प्रयोग करा
3. तुमच्या वापराच्या परिस्थितीनुसार नमुने बदला

---

**शेवटचे अद्यतन**: 2025-01-08  
**वर्कशॉप आवृत्ती**: नवीनतम  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->