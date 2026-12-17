# वर्कशप छिटो सुरु गर्ने मार्गदर्शिका

## पूर्वापेक्षाहरू

### १. Foundry Local स्थापना गर्नुहोस्

आधिकारिक स्थापना मार्गदर्शिका पालना गर्नुहोस्:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### २. Python निर्भरताहरू स्थापना गर्नुहोस्

वर्कशप डाइरेक्टरीबाट:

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

## वर्कशप नमुनाहरू चलाउने

### सत्र ०१: आधारभूत च्याट

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**वातावरणीय चलहरू:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### सत्र ०२: RAG पाइपलाइन

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**वातावरणीय चलहरू:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### सत्र ०२: RAG मूल्याङ्कन (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**ध्यान दिनुहोस्**: थप निर्भरताहरू स्थापना गर्न आवश्यक छ, यसमार्फत `requirements.txt`

### सत्र ०३: बेन्चमार्किङ

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**वातावरणीय चलहरू:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**आउटपुट**: ढिलाइ, थ्रुपुट र पहिलो टोकनसम्बन्धी मेट्रिक्ससहितको JSON

### सत्र ०४: मोडेल तुलना

```bash
cd Workshop/samples
python -m session04.model_compare
```

**वातावरणीय चलहरू:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### सत्र ०५: बहु-एजेन्ट समन्वय

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**वातावरणीय चलहरू:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### सत्र ०६: मोडेल राउटर

```bash
cd Workshop/samples
python -m session06.models_router
```

**राउटिङ तर्कको परीक्षण गर्छ** धेरै अभिप्रायहरूसहित (कोड, सारांश, वर्गीकरण)

### सत्र ०६: पाइपलाइन

```bash
python -m session06.models_pipeline
```

**जटिल बहु-चरणीय पाइपलाइन** योजना, कार्यान्वयन र परिष्करणसहित

## स्क्रिप्टहरू

### बेन्चमार्क रिपोर्ट निर्यात गर्नुहोस्

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**आउटपुट**: मार्कडाउन तालिका + JSON मेट्रिक्स

### मार्कडाउन CLI ढाँचाहरू जाँच्ने

```bash
python lint_markdown_cli.py --verbose
```

**उद्देश्य**: कागजातमा रहेका बहिष्कृत CLI ढाँचाहरू पत्ता लगाउने

## परीक्षण

### द्रुत परीक्षणहरू

```bash
cd Workshop
python -m tests.smoke
```

**परीक्षणहरू**: मुख्य नमुनाहरूको आधारभूत कार्यक्षमता

## समस्या निवारण

### सेवा चलिरहेको छैन

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### मोड्युल आयात गर्दा त्रुटि

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### जडान त्रुटिहरू

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### मोडेल फेला परेन

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## वातावरणीय चलहरूको सन्दर्भ

### मुख्य कन्फिगरेसन
| चल | पूर्वनिर्धारित | विवरण |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | फरक हुन सक्छ | प्रयोग गरिने मोडेल उपनाम |
| `FOUNDRY_LOCAL_ENDPOINT` | (खाली) | अवस्थित OpenAI-संगत सेवामा जडान गर्नुहोस् |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | वैकल्पिक स्थानीय SDK सेवा बाइन्ड URL |
| `SHOW_USAGE` | `0` | टोकन प्रयोगका तथ्याङ्कहरू देखाउनुहोस् |
| `RETRY_ON_FAIL` | `1` | पुनः प्रयास गर्ने तर्क सक्षम गर्नुहोस् |
| `RETRY_BACKOFF` | `1.0` | पुनः प्रयासको सुरुआती ढिलाइ (सेकेन्ड) |

### सत्रअनुसार
| चल | पूर्वनिर्धारित | विवरण |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | एम्बेडिङ मोडेल |
| `RAG_QUESTION` | नमुना हेर्नुहोस् | RAG परीक्षण प्रश्न |
| `BENCH_MODELS` | फरक हुन सक्छ | अल्पविरामले छुट्याइएका मोडेलहरू |
| `BENCH_ROUNDS` | `3` | बेन्चमार्क पुनरावृत्तिहरू |
| `BENCH_PROMPT` | नमुना हेर्नुहोस् | बेन्चमार्क प्रॉम्प्ट |
| `BENCH_STREAM` | `0` | पहिलो टोकनसम्मको ढिलाइ मापन गर्नुहोस् |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | प्राथमिक एजेन्ट मोडेल |
| `AGENT_MODEL_EDITOR` | प्राथमिक | सम्पादक एजेन्ट मोडेल |
| `SLM_ALIAS` | `qwen3-0.6b` | सानो भाषा मोडेल |
| `LLM_ALIAS` | `qwen2.5-7b` | ठूलो भाषा मोडेल |
| `COMPARE_PROMPT` | नमुना हेर्नुहोस् | तुलना प्रॉम्प्ट |

## सिफारिस गरिएका मोडेलहरू

### विकास र परीक्षण
- **qwen3-0.6b** - CPU मा चलाउन सकिने सानो प्रारम्भिक विकल्प
- **phi-4-mini** - गुणस्तर र गतिबीच सन्तुलित
- **qwen2.5-0.5b** - वर्गीकरणका लागि अत्यन्त छिटो
- **qwen3-1.7b** - Qwen 3 को ठूलो विकल्प

### उत्पादन परिदृश्यहरू
- **phi-4-mini** - सामान्य प्रयोजनका लागि
- **qwen2.5-coder-0.5b** - कोड सिर्जना
- **qwen2.5-7b** - उच्च गुणस्तरका प्रतिक्रियाहरू

## SDK कागजात

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## मद्दत प्राप्त गर्नुहोस्

1. सेवाको स्थिति जाँच्नुहोस्: `foundry server status`
2. लगहरू हेर्नुहोस्: Foundry Local सेवाका लगहरू जाँच्नुहोस्
3. SDK कागजात जाँच्नुहोस्: https://github.com/microsoft/Foundry-Local
4. नमुना कोड हेर्नुहोस्: सबै नमुनाहरूमा विस्तृत docstring छन्

## अर्का चरणहरू

1. वर्कशपका सबै सत्रहरू क्रमअनुसार पूरा गर्नुहोस्
2. विभिन्न मोडेलहरू प्रयोग गरेर हेर्नुहोस्
3. आफ्ना प्रयोगका अवस्थाअनुसार नमुनाहरू परिमार्जन गर्नुहोस्

---

**अन्तिम पटक अद्यावधिक गरिएको**: 2025-01-08  
**वर्कशप संस्करण**: नवीनतम  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->