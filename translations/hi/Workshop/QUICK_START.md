# कार्यशाला त्वरित प्रारंभ मार्गदर्शिका

## पूर्वापेक्षाएँ

### 1. Foundry Local इंस्टॉल करें

आधिकारिक इंस्टॉलेशन गाइड का पालन करें:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Python निर्भरताएँ इंस्टॉल करें

कार्यशाला निर्देशिका से:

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

## कार्यशाला के नमूने चलाना

### सत्र 01: बुनियादी चैट

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**पर्यावरण चर:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### सत्र 02: RAG पाइपलाइन

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**पर्यावरण चर:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### सत्र 02: RAG मूल्यांकन (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**नोट**: इसके लिए अतिरिक्त निर्भरताएँ इंस्टॉल करना आवश्यक है, जो इनके माध्यम से उपलब्ध हैं `requirements.txt`

### सत्र 03: बेंचमार्किंग

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**पर्यावरण चर:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**आउटपुट**: विलंबता, थ्रूपुट और पहले टोकन के मेट्रिक्स वाला JSON

### सत्र 04: मॉडल तुलना

```bash
cd Workshop/samples
python -m session04.model_compare
```

**पर्यावरण चर:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### सत्र 05: मल्टी-एजेंट ऑर्केस्ट्रेशन

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**पर्यावरण चर:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### सत्र 06: मॉडल राउटर

```bash
cd Workshop/samples
python -m session06.models_router
```

**रूटिंग लॉजिक का परीक्षण करता है** कई इरादों के साथ (कोड, सारांश, वर्गीकरण)

### सत्र 06: पाइपलाइन

```bash
python -m session06.models_pipeline
```

**जटिल बहु-चरणीय पाइपलाइन** योजना, निष्पादन और परिष्करण के साथ

## स्क्रिप्ट

### बेंचमार्क रिपोर्ट निर्यात करें

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**आउटपुट**: Markdown तालिका + JSON मेट्रिक्स

### Markdown CLI पैटर्न की जाँच

```bash
python lint_markdown_cli.py --verbose
```

**उद्देश्य**: दस्तावेज़ों में पुराने CLI पैटर्न का पता लगाना

## परीक्षण

### स्मोक परीक्षण

```bash
cd Workshop
python -m tests.smoke
```

**परीक्षण करता है**: प्रमुख नमूनों की बुनियादी कार्यक्षमता

## समस्या निवारण

### सेवा चालू नहीं है

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### मॉड्यूल आयात त्रुटियाँ

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### कनेक्शन त्रुटियाँ

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### मॉडल नहीं मिला

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## पर्यावरण चर संदर्भ

### मुख्य कॉन्फ़िगरेशन
| चर | डिफ़ॉल्ट | विवरण |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | भिन्न होता है | उपयोग किया जाने वाला मॉडल उपनाम |
| `FOUNDRY_LOCAL_ENDPOINT` | (खाली) | किसी मौजूदा OpenAI-संगत सेवा से कनेक्ट करें |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | वैकल्पिक स्थानीय SDK सेवा बाइंड URL |
| `SHOW_USAGE` | `0` | टोकन उपयोग के आँकड़े दिखाएँ |
| `RETRY_ON_FAIL` | `1` | पुनः प्रयास लॉजिक सक्षम करें |
| `RETRY_BACKOFF` | `1.0` | प्रारंभिक पुनः प्रयास विलंब (सेकंड) |

### सत्र-विशिष्ट
| चर | डिफ़ॉल्ट | विवरण |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | एम्बेडिंग मॉडल |
| `RAG_QUESTION` | नमूना देखें | RAG परीक्षण प्रश्न |
| `BENCH_MODELS` | भिन्न होता है | अल्पविराम से अलग किए गए मॉडल |
| `BENCH_ROUNDS` | `3` | बेंचमार्क पुनरावृत्तियाँ |
| `BENCH_PROMPT` | नमूना देखें | बेंचमार्क प्रॉम्प्ट |
| `BENCH_STREAM` | `0` | पहले टोकन की विलंबता मापें |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | प्राथमिक एजेंट मॉडल |
| `AGENT_MODEL_EDITOR` | प्राथमिक | संपादक एजेंट मॉडल |
| `SLM_ALIAS` | `qwen3-0.6b` | छोटा भाषा मॉडल |
| `LLM_ALIAS` | `qwen2.5-7b` | बड़ा भाषा मॉडल |
| `COMPARE_PROMPT` | नमूना देखें | तुलना प्रॉम्प्ट |

## अनुशंसित मॉडल

### विकास और परीक्षण
- **qwen3-0.6b** - CPU पर चलने योग्य छोटा शुरुआती विकल्प
- **phi-4-mini** - गुणवत्ता और गति का संतुलित मेल
- **qwen2.5-0.5b** - वर्गीकरण के लिए बहुत तेज़
- **qwen3-1.7b** - Qwen 3 का बड़ा विकल्प

### उत्पादन परिदृश्य
- **phi-4-mini** - सामान्य उपयोग
- **qwen2.5-coder-0.5b** - कोड निर्माण
- **qwen2.5-7b** - उच्च गुणवत्ता वाले उत्तर

## SDK दस्तावेज़ीकरण

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## सहायता प्राप्त करें

1. सेवा की स्थिति जाँचें: `foundry server status`
2. लॉग देखें: Foundry Local सेवा लॉग जाँचें
3. SDK दस्तावेज़ जाँचें: https://github.com/microsoft/Foundry-Local
4. नमूना कोड देखें: सभी नमूनों में विस्तृत docstrings हैं

## अगले चरण

1. कार्यशाला के सभी सत्र क्रम से पूरे करें
2. अलग-अलग मॉडल आज़माएँ
3. अपने उपयोग के मामलों के अनुसार नमूनों में बदलाव करें

---

**अंतिम अपडेट**: 2025-01-08  
**कार्यशाला संस्करण**: नवीनतम  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->