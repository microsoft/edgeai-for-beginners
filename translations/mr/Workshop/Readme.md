# नवशिक्यांसाठी EdgeAI - कार्यशाळा

> **उत्पादनासाठी सज्ज Edge AI अनुप्रयोग तयार करण्याचा प्रत्यक्ष शिक्षणमार्ग**
>
> Microsoft Foundry Local वापरून स्थानिक AI तैनातीवर प्रभुत्व मिळवा—पहिल्या chat completion पासून ते 6 टप्प्यांतील बहु-एजंट ऑर्केस्ट्रेशनपर्यंत.

---

## 🎯 परिचय

स्वागत आहे **नवशिक्यांसाठी EdgeAI कार्यशाळेत** — संपूर्णपणे स्थानिक हार्डवेअरवर चालणारे बुद्धिमान अनुप्रयोग तयार करण्यासाठीचे हे व्यावहारिक, प्रत्यक्ष मार्गदर्शन आहे. Microsoft Foundry Local आणि Small Language Models वापरून, क्रमशः आव्हानात्मक होत जाणाऱ्या सरावांद्वारे ही कार्यशाळा Edge AI च्या सैद्धांतिक संकल्पनांचे प्रत्यक्ष कौशल्यांमध्ये रूपांतर करते (SLM).

### ही कार्यशाळा का?

**Edge AI क्रांती सुरू झाली आहे**

तीन महत्त्वाच्या कारणांमुळे जगभरातील संस्था cloud-आधारित AI कडून edge computing कडे वळत आहेत:

1. **गोपनीयता आणि अनुपालन** - cloud वर डेटा पाठविल्याशिवाय संवेदनशील डेटावर स्थानिक पातळीवर प्रक्रिया करा (HIPAA, GDPR, आर्थिक नियमावली)
2. **कार्यक्षमता** - नेटवर्क विलंबता दूर करा (स्थानिक पातळीवर 50-500ms विरुद्ध cloud round-trip 500-2000ms)
3. **खर्च नियंत्रण** - प्रत्येक token साठीचे API शुल्क टाळा आणि cloud खर्चाशिवाय विस्तार करा

**पण Edge AI वेगळे आहे**

AI ऑन-प्रिमाइसेस चालवण्यासाठी नवीन कौशल्ये आवश्यक आहेत:
- संसाधन मर्यादांसाठी मॉडेल निवड आणि ऑप्टिमायझेशन
- स्थानिक सेवा व्यवस्थापन आणि हार्डवेअर acceleration
- लहान मॉडेलसाठी prompt engineering
- edge उपकरणांसाठी उत्पादन तैनातीचे नमुने

**ही कार्यशाळा ही कौशल्ये शिकवते**

सहा केंद्रित सत्रांमध्ये, तुम्ही मूलभूत स्थानिक chat नमुन्यापासून मॉडेल तुलना, retrieval आणि बहु-एजंट नमुन्यांपर्यंत प्रगती कराल. तुमची मांडणी आणि उपलब्ध वेळ यानुसार ऐच्छिक सराव निवडा.

---

## 📚 शिकण्याची उद्दिष्टे

ही कार्यशाळा पूर्ण केल्यानंतर, तुम्ही पुढील गोष्टी करू शकाल:

### मुख्य क्षमता
1. **स्थानिक AI सेवा तैनात करा आणि व्यवस्थापित करा**
   - Microsoft Foundry Local स्थापित करा आणि कॉन्फिगर करा
   - edge तैनातीसाठी योग्य मॉडेल निवडा
   - मॉडेलचे जीवनचक्र व्यवस्थापित करा (डाउनलोड, लोड, कॅश)
   - संसाधन वापरावर लक्ष ठेवा आणि कार्यक्षमता सुधारा

2. **AI-चालित अनुप्रयोग तयार करा**
   - स्थानिक पातळीवर OpenAI-सुसंगत chat completions लागू करा
   - Small Language Models साठी प्रभावी prompts तयार करा
   - चांगल्या UX साठी streaming प्रतिसाद हाताळा
   - स्थानिक मॉडेल विद्यमान अनुप्रयोगांमध्ये समाकलित करा

3. **RAG प्रणाली तयार करा (Retrieval Augmented Generation) प्रणाली**
   - embeddings वापरून semantic search तयार करा
   - डोमेन-विशिष्ट ज्ञानावर LLM प्रतिसाद आधारित करा
   - उद्योग-मानक मेट्रिक्स वापरून RAG गुणवत्तेचे मूल्यमापन करा
   - प्रोटोटाइपपासून उत्पादनापर्यंत विस्तार करा

4. **मॉडेलची कार्यक्षमता सुधारा**
   - तुमच्या वापरासाठी अनेक मॉडेलची benchmark चाचणी करा
   - latency, throughput आणि पहिल्या token ची वेळ मोजा
   - वेगाच्या आधारे सर्वोत्तम मॉडेल निवडा/गुणवत्तेतील तडजोडी
   - प्रत्यक्ष परिस्थितींमध्ये SLM आणि LLM मधील तडजोडींची तुलना करा

5. **बहु-एजंट प्रणालींचे ऑर्केस्ट्रेशन करा**
   - वेगवेगळ्या कामांसाठी विशेषीकृत एजंट तयार करा
   - एजंटची memory आणि context व्यवस्थापन लागू करा
   - गुंतागुंतीच्या workflows मध्ये एजंट समन्वित करा
   - अनेक मॉडेलमध्ये विनंत्या बुद्धिमत्तेने रूट करा

6. **उत्पादनासाठी सज्ज उपाय तैनात करा**
   - त्रुटी हाताळणी आणि पुन्हा प्रयत्न करण्याची कार्यपद्धती लागू करा
   - token वापर आणि प्रणाली संसाधनांवर लक्ष ठेवा
   - model-as-tools नमुन्यांचा वापर करून विस्तारक्षम आर्किटेक्चर तयार करा
   - edge वरून hybrid कडे स्थलांतराचे मार्ग आखा (edge + cloud)

---

## 🎓 शिकण्याचे परिणाम

### तुम्ही काय तयार कराल

या कार्यशाळेच्या अखेरीस, तुम्ही पुढील गोष्टी तयार केलेल्या असतील:

| सत्र | प्रदानयोग्य परिणाम | प्रदर्शित कौशल्ये |
|---------|-------------|---------------------|
| **1** | streaming असलेला chat अनुप्रयोग | सेवा सेटअप, मूलभूत completions, streaming UX |
| **2** | मूल्यमापनासह RAG प्रणाली | embeddings, semantic search, गुणवत्ता मेट्रिक्स |
| **3** | बहु-मॉडेल benchmark संच | कार्यक्षमता मोजमाप, मॉडेल तुलना |
| **4** | SLM विरुद्ध LLM तुलना साधन | तडजोडींचे विश्लेषण, ऑप्टिमायझेशन धोरणे |
| **5** | बहु-एजंट ऑर्केस्ट्रेटर | एजंट डिझाइन, memory व्यवस्थापन, समन्वय |
| **6** | बुद्धिमान routing प्रणाली | उद्देश ओळख, मॉडेल निवड, विस्तारक्षमता |

### क्षमता मॅट्रिक्स

| कौशल्य पातळी | सत्र 1-2 | सत्र 3-4 | सत्र 5-6 |
|-------------|-------------|-------------|-------------|
| **नवशिक्या** | ✅ सेटअप आणि मूलभूत गोष्टी | ⚠️ आव्हानात्मक | ❌ खूप प्रगत |
| **मध्यम** | ✅ झटपट उजळणी | ✅ मुख्य शिक्षण | ⚠️ अधिक आव्हानात्मक उद्दिष्टे |
| **प्रगत** | ✅ सहज पूर्ण करा | ✅ सुधारणा | ✅ उत्पादनासाठीचे नमुने |

### करिअरसाठी सज्ज कौशल्ये

**या कार्यशाळेनंतर, तुम्ही पुढील गोष्टींसाठी तयार असाल:**

✅ **गोपनीयतेला प्राधान्य देणारे अनुप्रयोग तयार करा**
- PHI हाताळणारे आरोग्यसेवा अनुप्रयोग/PII स्थानिक पातळीवर
- अनुपालनाच्या आवश्यकता असलेल्या वित्तीय सेवा
- डेटा सार्वभौमत्वाची गरज असलेल्या सरकारी प्रणाली

✅ **Edge वातावरणांसाठी ऑप्टिमाइझ करा**
- मर्यादित संसाधने असलेली IoT उपकरणे
- ऑफलाइनला प्राधान्य देणारे मोबाइल अनुप्रयोग
- कमी latency असलेल्या रिअल-टाइम प्रणाली

✅ **बुद्धिमान आर्किटेक्चर तयार करा**
- गुंतागुंतीच्या workflows साठी बहु-एजंट प्रणाली
- Hybrid edge-cloud तैनाती
- खर्च-ऑप्टिमाइझ केलेली AI पायाभूत सुविधा

✅ **Edge AI उपक्रमांचे नेतृत्व करा**
- प्रकल्पांसाठी Edge AI ची व्यवहार्यता तपासा
- योग्य मॉडेल आणि frameworks निवडा
- विस्तारक्षम स्थानिक AI उपायांची रचना करा

---

## 🗺️ कार्यशाळेची रचना

### सत्रांचा आढावा (6 सत्रे × 30 मिनिटे = 3 तास)

| सत्र | विषय | केंद्रबिंदू | कालावधी |
|---------|-------|-------|----------|
| **1** | Foundry Local सह सुरुवात | स्थापना, पडताळणी, पहिले completions | 30 मिनिटे |
| **2** | RAG वापरून AI उपाय तयार करणे | prompt engineering, embeddings, मूल्यमापन | 30 मिनिटे |
| **3** | मुक्त-स्रोत मॉडेल | मॉडेल शोध, benchmark चाचणी, निवड | 30 मिनिटे |
| **4** | अत्याधुनिक मॉडेल | SLM विरुद्ध LLM, ऑप्टिमायझेशन, frameworks | 30 मिनिटे |
| **5** | AI-चालित एजंट | एजंट डिझाइन, ऑर्केस्ट्रेशन, memory | 30 मिनिटे |
| **6** | साधने म्हणून मॉडेल | routing, chaining, विस्तार धोरणे | 30 मिनिटे |

---

## 🚀 त्वरित सुरुवात

### पूर्वतयारी

**सिस्टम आवश्यकता:**
- **OS**: Windows 10/11, macOS 11+, किंवा Linux (Ubuntu 20.04+)
- **RAM**: किमान 8GB, 16GB+ शिफारसीय
- **संचयन**: मॉडेलसाठी 10GB+ मोकळी जागा
- **CPU**: AVX2 समर्थन असलेला आधुनिक प्रोसेसर
- **GPU** (ऐच्छिक): acceleration साठी CUDA-सुसंगत किंवा Qualcomm NPU

**सॉफ्टवेअर आवश्यकता:**
- **Python 3.11+** ([डाउनलोड](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([स्थापना मार्गदर्शक](#1-install-foundry-local))
- **Git** ([डाउनलोड](https://git-scm.com/downloads))
- **Visual Studio Code** (शिफारसीय) ([डाउनलोड](https://code.visualstudio.com/))

### 3 टप्प्यांत सेटअप

#### 1. Foundry Local स्थापित करा

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**स्थापना पडताळा:**
```bash
foundry --version
foundry server status
```

**या उदाहरणासाठी स्पष्ट port देऊन Foundry Local सुरू करा**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**ते कार्यरत आहे याची पडताळणी करा:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**उपलब्ध मॉडेल शोधणे**
तुमच्या Foundry Local instance मध्ये कोणती मॉडेल उपलब्ध आहेत हे पाहण्यासाठी, तुम्ही models endpoint ला query करू शकता:

```bash
# cmd/bash/powershell
foundry model list
```

Web Endpoint वापरणे 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Repository clone करा आणि dependencies स्थापित करा

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. तुमचा पहिला नमुना चालवा

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ यशस्वी!** तुम्हाला Edge AI बद्दलचा streaming प्रतिसाद दिसायला हवा.

---

## 📦 कार्यशाळेची संसाधने

### Python नमुने

प्रत्येक संकल्पना दाखवणारी क्रमशः अधिक आव्हानात्मक प्रत्यक्ष उदाहरणे:

| सत्र | नमुना | वर्णन | चालण्याचा वेळ |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | मूलभूत आणि streaming chat | ~30 सेकंद |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | embeddings सह RAG | ~45 सेकंद |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG गुणवत्ता मूल्यमापन | ~60 सेकंद |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | बहु-मॉडेल benchmark चाचणी | ~2-3 मिनिटे |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLM विरुद्ध LLM तुलना | ~45 सेकंद |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | बहु-एजंट प्रणाली | ~60 सेकंद |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | उद्देश-आधारित routing | ~45 सेकंद |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | बहु-टप्प्यांची pipeline | ~60 सेकंद |

### Jupyter Notebooks

स्पष्टीकरणे आणि दृश्यांकनांसह परस्परसंवादी अभ्यास:

| सत्र | Notebook | वर्णन | अवघडपणा |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | chat मूलतत्त्वे आणि streaming | ⭐ नवशिक्या |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | RAG प्रणाली तयार करा | ⭐⭐ मध्यम |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | RAG गुणवत्तेचे मूल्यमापन | ⭐⭐ मध्यम |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | मॉडेल benchmark चाचणी | ⭐⭐ मध्यम |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | मॉडेल तुलना | ⭐⭐ मध्यम |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | एजंट ऑर्केस्ट्रेशन | ⭐⭐⭐ प्रगत |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | उद्देश routing | ⭐⭐⭐ प्रगत |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | pipeline ऑर्केस्ट्रेशन | ⭐⭐⭐ प्रगत |

### दस्तऐवजीकरण

सविस्तर मार्गदर्शिका आणि संदर्भ:

| दस्तऐवज | वर्णन | कधी वापरावे |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | जलद सेटअप मार्गदर्शक | अगदी सुरुवातीपासून सुरू करताना |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Commands आणि API ची झटपट संदर्भसूची | झटपट उत्तरे हवी असताना |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK नमुने आणि उदाहरणे | कोड लिहिताना |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | पर्यावरणीय चल मार्गदर्शक | नमुने कॉन्फिगर करताना |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | सामान्य समस्या आणि निराकरणे | समस्यांचे debugging करताना |

---

## 🎓 शिकण्याच्या मार्गासाठी शिफारसी

### नवशिक्यांसाठी (3-4 तास)
1. ✅ सत्र 1: सुरुवात (सेटअप आणि मूलभूत chat वर लक्ष केंद्रित करा)
2. ✅ सत्र 2: RAG ची मूलतत्त्वे (सुरुवातीला मूल्यमापन वगळा)
3. ✅ सत्र 3: साधी benchmark चाचणी (फक्त 2 मॉडेल)
4. ⏭️ आत्तासाठी सत्र 4-6 वगळा
5. 🔄 पहिला अनुप्रयोग तयार केल्यानंतर सत्र 4-6 पुन्हा घ्या

### मध्यम अनुभवाच्या विकासकांसाठी (3 तास)
1. ⚡ सत्र 1: सेटअपची झटपट पडताळणी
2. ✅ सत्र 2: मूल्यमापनासह संपूर्ण RAG pipeline
3. ✅ सत्र 3: संपूर्ण benchmark संच
4. ✅ सत्र 4: मॉडेल ऑप्टिमायझेशन
5. ✅ सत्र 5-6: आर्किटेक्चरच्या नमुन्यांवर लक्ष केंद्रित करा

### प्रगत अभ्यासकांसाठी (2-3 तास)
1. ⚡ सत्र 1-3: झटपट उजळणी आणि पडताळणी
2. ✅ सत्र 4: ऑप्टिमायझेशनचा सखोल अभ्यास
3. ✅ सत्र 5: बहु-एजंट आर्किटेक्चर
4. ✅ सत्र 6: उत्पादनासाठीचे नमुने आणि विस्तार
5. 🚀 पुढे जा: सानुकूल routing logic आणि hybrid तैनाती तयार करा

---

## कार्यशाळा सत्र संच (केंद्रित 30-मिनिटांची प्रयोगशाळा सत्रे)

तुम्ही संक्षिप्त 6-सत्रांच्या कार्यशाळा स्वरूपानुसार सहभागी होत असाल, तर ही खास मार्गदर्शिका वापरा (प्रत्येक मार्गदर्शिका वरील विस्तृत मॉड्यूल दस्तऐवजाशी जोडलेली असून त्याला पूरक आहे):

| कार्यशाळा सत्र | मार्गदर्शक | मुख्य केंद्रबिंदू |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | स्थापना, पडताळणी, phi आणि GPT-OSS-20B चालवणे, acceleration |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | prompt engineering, RAG नमुने, CSV आणि दस्तऐवजांवर आधारित माहिती, स्थलांतर |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face समाकलन, benchmark चाचणी, मॉडेल निवड |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM विरुद्ध LLM, WebGPU, Chainlit RAG, ONNX acceleration |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | एजंटच्या भूमिका, memory, tools, ऑर्केस्ट्रेशन |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | routing, chaining, विस्ताराचा मार्ग Azure पर्यंत |

प्रत्येक सत्राच्या फाइलमध्ये पुढील गोष्टी असतात: सारांश, शिकण्याची उद्दिष्टे, ३० मिनिटांच्या डेमोचा क्रम, स्टार्टर प्रोजेक्ट, पडताळणी तपासणीसूची, समस्यानिवारण आणि अधिकृत Foundry Local Python SDK चे संदर्भ.

### नमुना स्क्रिप्ट्स

वर्कशॉपसाठी आवश्यक अवलंबने इंस्टॉल करा (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

जर Foundry Local सेवा वेगळ्या (Windows) मशीनवर किंवा macOS मधील VM वर चालत असेल, तर endpoint एक्सपोर्ट करा:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| सत्र | स्क्रिप्ट(ची) | वर्णन |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | सेवा सुरू करणे आणि स्ट्रीमिंग चॅट |
| 2 | `samples/session02/rag_pipeline.py` | किमान RAG (मेमरीतील एम्बेडिंग्ज) |
|   | `samples/session02/rag_eval_ragas.py` | ragas मेट्रिक्ससह RAG मूल्यमापन |
| 3 | `samples/session03/benchmark_oss_models.py` | एकाधिक मॉडेल्सची विलंबता आणि थ्रूपुट बेंचमार्किंग |
| 4 | `samples/session04/model_compare.py` | SLM विरुद्ध LLM तुलना (विलंबता आणि नमुना आउटपुट) |
| 5 | `samples/session05/agents_orchestrator.py` | दोन एजंट्सची संशोधन → संपादकीय प्रक्रिया |
| 6 | `samples/session06/models_router.py` | आशय-आधारित रूटिंग डेमो |
|   | `samples/session06/models_pipeline.py` | बहु-टप्प्यांची योजना/अंमलबजावणी/सुधारणा साखळी |

### पर्यावरणीय चल (सर्व नमुन्यांमध्ये समान)

| चल | उद्देश | उदाहरण |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | मूलभूत नमुन्यांसाठी डीफॉल्ट एकल मॉडेल उपनाव | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | तुलनेसाठी स्पष्ट SLM विरुद्ध मोठे मॉडेल | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | बेंचमार्क करण्यासाठी उपनावांची स्वल्पविरामाने विभक्त केलेली यादी | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | प्रत्येक मॉडेलसाठी बेंचमार्क पुनरावृत्ती | `3` |
| `BENCH_PROMPT` | बेंचमार्कमध्ये वापरलेला प्रॉम्प्ट | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers एम्बेडिंग मॉडेल | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | RAG प्रक्रियेसाठी चाचणी क्वेरी अधिलिखित करा | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | एजंट्स प्रक्रियेची क्वेरी अधिलिखित करा | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | संशोधन एजंटसाठी मॉडेल उपनाव | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | संपादक एजंटसाठी मॉडेल उपनाव (वेगळे असू शकते) | `gpt-oss-20b` |
| `SHOW_USAGE` | जेव्हा `1`तेव्हा प्रत्येक completion साठी टोकन वापर दाखवते | `1` |
| `RETRY_ON_FAIL` | जेव्हा `1`तेव्हा क्षणिक चॅट त्रुटी आल्यास एकदा पुन्हा प्रयत्न करते | `1` |
| `RETRY_BACKOFF` | पुन्हा प्रयत्न करण्यापूर्वी थांबण्याचा कालावधी, सेकंदांत | `1.0` |

एखादा चल सेट केलेला नसल्यास, स्क्रिप्ट्स योग्य डीफॉल्ट मूल्ये वापरतात. एकल-मॉडेल डेमोसाठी साधारणपणे तुम्हाला फक्त हे आवश्यक असते `FOUNDRY_LOCAL_ALIAS`.

### उपयुक्तता मॉड्यूल

आता सर्व नमुन्यांमध्ये एक सहाय्यक `samples/workshop_utils.py` वापरला जातो, जो पुढील सुविधा देतो:

* कॅश केलेला `FoundryLocalManager` आणि OpenAI क्लायंट तयार करणे
* `chat_once()` पर्यायी पुन्हा-प्रयत्न आणि वापर दाखवण्याची सुविधा असलेला सहाय्यक
* टोकन वापराचा साधा अहवाल (सक्षम करण्यासाठी `SHOW_USAGE=1`)

यामुळे पुनरावृत्ती कमी होते आणि स्थानिक मॉडेल्स कार्यक्षमपणे संयोजित करण्याच्या सर्वोत्तम पद्धती अधोरेखित होतात.

## पर्यायी सुधारणा (सत्रांमध्ये समान)

| विषय | सुधारणा | सत्रे | पर्यावरणीय चल / टॉगल |
|-------|-------------|----------|--------------|
| निश्चितता | निश्चित तापमान आणि स्थिर प्रॉम्प्ट संच | 1–6 | सेट करा `temperature=0`, `top_p=1` |
| टोकन वापराची दृश्यमानता | सातत्यपूर्ण खर्च/कार्यक्षमता शिकवणे | 1–6 | `SHOW_USAGE=1` |
| पहिल्या टोकनचे स्ट्रीमिंग | अनुभवलेली विलंबता मोजमाप | 1,3,4,6 | `BENCH_STREAM=1` (बेंचमार्क) |
| पुन्हा प्रयत्नांची मजबुती | तात्पुरत्या कोल्ड-स्टार्टचा सामना करते | सर्व | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| बहु-मॉडेल एजंट्स | भूमिकांनुसार विविध विशेषीकरण | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| अनुकूल रूटिंग | आशय आणि खर्चाचे निकष | 6 | एस्कलेशन लॉजिकसह राउटरचा विस्तार करा |
| व्हेक्टर मेमरी | दीर्घकालीन अर्थपूर्ण स्मरण | 2,5,6 | FAISS समाकलित करा/Chroma एम्बेडिंग इंडेक्स |
| ट्रेस एक्सपोर्ट | ऑडिटिंग आणि मूल्यमापन | 2,5,6 | प्रत्येक टप्प्यासाठी JSON ओळी जोडा |
| गुणवत्ता निकष | गुणात्मक नोंद | 3–6 | दुय्यम स्कोअरिंग प्रॉम्प्ट्स |
| स्मोक चाचण्या | वर्कशॉपपूर्वीची झटपट पडताळणी | सर्व | `python Workshop/tests/smoke.py` |

### निश्चित झटपट सुरुवात

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

एकसारखे इनपुट वारंवार दिल्यास टोकनची संख्या स्थिर राहण्याची अपेक्षा ठेवा.

### RAG मूल्यमापन (सत्र 2)

वापरा `rag_eval_ragas.py` लहान कृत्रिम डेटासेटवर उत्तराची प्रासंगिकता, विश्वासार्हता आणि संदर्भाची अचूकता मोजण्यासाठी:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

मोठी JSONL फाइल देऊन यात विस्तार करा; त्यात प्रश्न, संदर्भ आणि सत्याधारित उत्तरे असतील. त्यानंतर ती Hugging Face मध्ये रूपांतरित करा `Dataset`.

## CLI कमांड अचूकता परिशिष्ट

या वर्कशॉपमध्ये जाणीवपूर्वक केवळ सध्या दस्तऐवजीकरण केलेल्या / स्थिर Foundry Local CLI कमांड्स वापरल्या आहेत.

### संदर्भित स्थिर कमांड्स

| वर्ग | कमांड | उद्देश |
|----------|---------|---------|
| मुख्य | `foundry --version` | इंस्टॉल केलेली आवृत्ती दाखवा |
| सेवा | `foundry server start` | स्थानिक सेवा सुरू करा (आपोआप सुरू होत नसल्यास) |
| सेवा | `foundry server status` | सेवेची स्थिती दाखवा |
| मॉडेल्स | `foundry model list` | कॅटलॉगमधील मॉडेल्स दाखवा / उपलब्ध मॉडेल्स |
| मॉडेल्स | `foundry model download <alias>` | मॉडेलचे वजन कॅशमध्ये डाउनलोड करा |
| मॉडेल्स | `foundry run <alias>` | मॉडेल चालवा; आवश्यक असल्यास CLI ते डाउनलोड करते |
| मॉडेल्स | `foundry model unload <alias>` | मेमरीमधून मॉडेल अनलोड करा |
| मॉडेल्स | `foundry complete <model> "<prompt>"` | एकदाच वापरला जाणारा प्रॉम्प्ट पाठवा |
| सेवा | `foundry server stop` | Foundry Local सर्व्हर थांबवा |
| कॅश | `foundry cache remove <alias>` | कॅश केलेले मॉडेल काढून टाका |
| कॅश | `foundry cache list` | कॅशमधील मॉडेल्सची यादी दाखवा (डाउनलोड केलेले) मॉडेल्स |

### एकदाच वापरल्या जाणाऱ्या प्रॉम्प्टची पद्धत

कालबाह्य झालेल्या `model chat` उपकमांडऐवजी, हे वापरा:

```powershell
foundry complete <alias> "Your question here"
```

यामुळे एकाच प्रॉम्प्टचे/उत्तर चक्र चालते आणि नंतर प्रक्रिया संपते.

### काढून टाकलेले / टाळावयाच्या पद्धती

| कालबाह्य / दस्तऐवजीकरण नसलेले | पर्याय / मार्गदर्शन |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | साधे वापरा `foundry model list` |
| `foundry model list --cached` | वापरा `foundry cache list` |
| `foundry model stats <model>` | बेंचमार्क Python स्क्रिप्ट आणि OS साधने वापरा (Task Manager / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### बेंचमार्किंग आणि टेलिमेट्री

- विलंबता, p95, टोकन/सेकंद: `samples/session03/benchmark_oss_models.py`
- पहिल्या टोकनची विलंबता (स्ट्रीमिंग): सेट करा `BENCH_STREAM=1`
- संसाधनांचा वापर: OS मॉनिटर्स (Task Manager, Activity Monitor, `nvidia-smi`).

CLI टेलिमेट्रीच्या नवीन कमांड्स अपस्ट्रीममध्ये स्थिर झाल्यावर, सत्रांच्या Markdown फाइल्समध्ये कमीतकमी बदल करून त्या समाविष्ट करता येतील.

### स्वयंचलित लिंट तपासणी

स्वयंचलित लिंटरमुळे Markdown फाइल्समधील fenced code blocks मध्ये कालबाह्य CLI पद्धती पुन्हा येण्यास प्रतिबंध होतो:

स्क्रिप्ट: `Workshop/scripts/lint_markdown_cli.py`

कोड फेन्समधील कालबाह्य पद्धतींना प्रतिबंध केला जातो.

शिफारस केलेले पर्याय:
| कालबाह्य | पर्याय |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | बेंचमार्क स्क्रिप्ट आणि सिस्टम साधने |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

स्थानिक पातळीवर चालवा:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action: `.github/workflows/markdown-cli-lint.yml` प्रत्येक push आणि PR वर चालते.

पर्यायी pre-commit hook:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## CLI → SDK स्थलांतराची झटपट सारणी

| कार्य | CLI ची एक-ओळी कमांड | SDK (Python) समतुल्य | टिपा |
|------|---------------|-------------------------|-------|
| एकदा मॉडेल चालवा (प्रॉम्प्ट) | `foundry complete qwen3-0.6b "Hello"` | सुरू करा `FoundryLocalManager` यासह `Configuration`, वापरा `manager.catalog.get_model("qwen3-0.6b")`, डाउनलोड करा/ते लोड करा, कॉल करा `manager.start_web_service()`, नंतर वापरा `manager.urls[0] + "/v1"` | SDK 2.5.0 सिंगलटन आणि पर्यायी वेब सेवा पद्धत |
| डाउनलोड करा (कॅश) मॉडेल | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | SDK कॅटलॉगमधून मॉडेल शोधा |
| कॅटलॉगमधील मॉडेल्स दाखवा | `foundry model list` | `# use manager for each alias or maintain known list` | CLI एकत्रित माहिती देते; SDK सध्या प्रत्येक उपनाव स्वतंत्रपणे सुरू करते |
| कॅशमधील मॉडेल्सची यादी दाखवा | `foundry cache list` | डाउनलोड केलेली मॉडेल्स तपासण्यासाठी Foundry Local CLI वापरा | SDK 2.5.0 कॅटलॉगद्वारे मॉडेल्स व्यवस्थापित करते |
| endpoint URL मिळवा | (अंतर्निहित) | `manager.urls[0] + "/v1"` | यासाठी पर्यायी वेब सेवा कॉन्फिगर करणे आवश्यक आहे |
| मॉडेल वॉर्म करा | `foundry run <alias>` त्यानंतर पहिला प्रॉम्प्ट | `chat_once(alias, messages=[...])` (उपयुक्तता) | उपयुक्तता प्रारंभीच्या कोल्ड-स्टार्ट विलंबतेचे वॉर्मअप करतात |
| विलंबता मोजा | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (किंवा नवीन एक्सपोर्टर स्क्रिप्ट) | सातत्यपूर्ण मेट्रिक्ससाठी स्क्रिप्ट वापरणे अधिक योग्य |
| थांबवा / मॉडेल अनलोड करा | `foundry model unload <alias>` | (उपलब्ध नाही – सेवा / प्रक्रिया पुन्हा सुरू करा) | वर्कशॉपच्या प्रक्रियेसाठी सहसा आवश्यक नसते |
| टोकन वापर मिळवा | (आउटपुट पाहा) | `resp.usage.total_tokens` | बॅकएंडने usage ऑब्जेक्ट परत केल्यास उपलब्ध |

## बेंचमार्क Markdown एक्सपोर्ट

स्क्रिप्ट वापरा `Workshop/scripts/export_benchmark_markdown.py` नवीन बेंचमार्क चालवण्यासाठी (याच तर्काप्रमाणे `samples/session03/benchmark_oss_models.py`) आणि GitHub-सुसंगत Markdown सारणी तसेच कच्चा JSON तयार करा.

### उदाहरण

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

तयार केलेल्या फाइल्स:
| फाइल | मजकूर |
|------|----------|
| `benchmark_report.md` | Markdown सारणी आणि अर्थ लावण्यासाठीच्या सूचना |
| `benchmark_report.json` | कच्चा मेट्रिक्स अॅरे (तुलनेसाठी / कलाचा मागोवा घेण्यासाठी) |

सेट करा `BENCH_STREAM=1` समर्थन असल्यास पहिल्या टोकनची विलंबता समाविष्ट करण्यासाठी पर्यावरणात

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->