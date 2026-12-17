# मॉड्यूल 08: Microsoft Foundry Local सोबत प्रत्यक्ष काम — संपूर्ण विकासक टूलकिट

## आढावा

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) हे एज AI विकासाच्या पुढील पिढीचे प्रतिनिधित्व करते. Azure AI Foundry सोबत अखंड एकत्रीकरण राखत, स्थानिक पातळीवर AI अनुप्रयोग तयार करणे, तैनात करणे आणि त्यांचा विस्तार करणे यासाठी विकासकांना सामर्थ्यशाली साधने उपलब्ध करून देते. या मॉड्यूलमध्ये Foundry Local ची स्थापना करण्यापासून ते प्रगत एजंट विकासापर्यंतचे सर्वसमावेशक मार्गदर्शन दिले आहे.

**प्रमुख तंत्रज्ञान:**
- Microsoft Foundry Local CLI आणि SDK
- Azure AI Foundry एकत्रीकरण
- डिव्हाइसवरील मॉडेल अनुमान
- स्थानिक मॉडेल कॅशिंग आणि ऑप्टिमायझेशन
- एजंट-आधारित आर्किटेक्चर

## अध्ययनाची उद्दिष्टे

हे मॉड्यूल पूर्ण केल्यानंतर, तुम्ही पुढील गोष्टी करू शकाल:

- **Foundry Local मध्ये प्रावीण्य मिळवा**: Windows 11 विकासासाठी स्थापना, कॉन्फिगरेशन आणि ऑप्टिमायझेशन करा
- **विविध मॉडेल्स तैनात करा**: CLI आदेशांद्वारे phi, qwen, deepseek आणि GPT मॉडेल्स स्थानिक पातळीवर चालवा
- **उत्पादनासाठी सज्ज उपाय तयार करा**: प्रगत प्रॉम्प्ट इंजिनिअरिंग आणि डेटा एकत्रीकरणासह AI अनुप्रयोग तयार करा
- **मुक्त-स्रोत परिसंस्थेचा लाभ घ्या**: Hugging Face मॉडेल्स आणि समुदायाच्या योगदानांचे एकत्रीकरण करा
- **AI एजंट विकसित करा**: ग्राउंडिंग आणि ऑर्केस्ट्रेशन क्षमता असलेले बुद्धिमान एजंट तयार करा
- **एंटरप्राइझ पद्धती अंमलात आणा**: उत्पादनात तैनातीसाठी मॉड्युलर, विस्तारक्षम AI उपाय तयार करा

## सत्राची रचना

### [१: Foundry Local सह सुरुवात](./01.FoundryLocalSetup.md)
**मुख्य भर**: स्थापना, CLI सेटअप, मॉडेल तैनाती आणि हार्डवेअर ऑप्टिमायझेशन

**प्रमुख विषय**: संपूर्ण स्थापना • CLI आदेश • मॉडेल कॅशिंग • हार्डवेअर प्रवेग • बहु-मॉडेल तैनाती

**नमुना**: [REST Chat ची जलद सुरुवात](./samples/01/README.md) • [OpenAI SDK एकत्रीकरण](./samples/02/README.md) • [मॉडेल शोध आणि बेंचमार्किंग](./samples/03/README.md)

**कालावधी**: २-३ तास | **पातळी**: प्रारंभिक

---

### [२: Azure AI Foundry सह AI उपाय तयार करा](./02.AzureAIFoundryIntegration.md)
**मुख्य भर**: प्रगत प्रॉम्प्ट इंजिनिअरिंग, डेटा एकत्रीकरण आणि क्लाउड कनेक्टिव्हिटी

**प्रमुख विषय**: प्रॉम्प्ट इंजिनिअरिंग • डेटा एकत्रीकरण • Azure वर्कफ्लो • कार्यक्षमता ऑप्टिमायझेशन • निरीक्षण

**नमुना**: [Chainlit RAG अनुप्रयोग](./samples/04/README.md)

**कालावधी**: २-३ तास | **पातळी**: मध्यम

---

### [३: Foundry Local मधील मुक्त-स्रोत मॉडेल्स](./03.OpenSourceModels.md)
**मुख्य भर**: Hugging Face एकत्रीकरण, BYOM धोरणे आणि समुदायातील मॉडेल्स

**प्रमुख विषय**: HuggingFace एकत्रीकरण • स्वतःचे मॉडेल आणा • Model Mondays मधील माहिती • समुदायाचे योगदान • मॉडेल निवड

**नमुना**: [बहु-एजंट ऑर्केस्ट्रेशन](./samples/05/README.md)

**कालावधी**: २-३ तास | **पातळी**: मध्यम

---

### [४: अत्याधुनिक मॉडेल्सचा शोध घ्या](./04.CuttingEdgeModels.md)
**मुख्य भर**: LLM विरुद्ध SLM, EdgeAI अंमलबजावणी आणि प्रगत डेमो

**प्रमुख विषय**: मॉडेल तुलना • एज विरुद्ध क्लाउड अनुमान • Phi + ONNX Runtime • Chainlit RAG अॅप • WebGPU ऑप्टिमायझेशन

**नमुना**: [Models-as-Tools राउटर](./samples/06/README.md)

**कालावधी**: ३-४ तास | **पातळी**: प्रगत

---

### [५: AI-चालित एजंट जलद तयार करा](./05.AIPoweredAgents.md)
**मुख्य भर**: एजंट आर्किटेक्चर, सिस्टम प्रॉम्प्ट, ग्राउंडिंग आणि ऑर्केस्ट्रेशन

**प्रमुख विषय**: एजंट डिझाइन पद्धती • सिस्टम प्रॉम्प्ट इंजिनिअरिंग • ग्राउंडिंग तंत्रे • बहु-एजंट प्रणाली • उत्पादनात तैनाती

**नमुना**: [बहु-एजंट ऑर्केस्ट्रेशन](./samples/05/README.md) • [प्रगत बहु-एजंट प्रणाली](./samples/09/README.md)

**कालावधी**: ३-४ तास | **पातळी**: प्रगत

---

### [६: Foundry Local — साधने म्हणून मॉडेल्स](./06.ModelsAsTools.md)
**मुख्य भर**: मॉड्युलर AI उपाय, एंटरप्राइझ विस्तार आणि उत्पादनासाठीच्या पद्धती

**प्रमुख विषय**: साधने म्हणून मॉडेल्स • डिव्हाइसवर तैनाती • SDK/API एकत्रीकरण • एंटरप्राइझ आर्किटेक्चर • विस्तार धोरणे

**नमुना**: [Models-as-Tools राउटर](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

**कालावधी**: ३-४ तास | **पातळी**: तज्ज्ञ

---

### [७: थेट API एकत्रीकरणाच्या पद्धती](./samples/07/README.md)
**मुख्य भर**: कमाल नियंत्रणासाठी SDK अवलंबित्वांशिवाय शुद्ध REST API एकत्रीकरण

**प्रमुख विषय**: HTTP क्लायंट अंमलबजावणी • सानुकूल प्रमाणीकरण • मॉडेल आरोग्य निरीक्षण • स्ट्रीमिंग प्रतिसाद • उत्पादनातील त्रुटी हाताळणी

**नमुना**: [थेट API क्लायंट](./samples/07/README.md)

**कालावधी**: २-३ तास | **पातळी**: मध्यम

---

### [८: Windows 11 मूळ चॅट अनुप्रयोग](./samples/08/README.md)
**मुख्य भर**: Foundry Local एकत्रीकरणासह आधुनिक मूळ चॅट अनुप्रयोग तयार करणे

**प्रमुख विषय**: Electron विकास • Fluent Design System • मूळ Windows एकत्रीकरण • रिअल-टाइम स्ट्रीमिंग • चॅट इंटरफेस डिझाइन

**नमुना**: [Windows 11 चॅट अनुप्रयोग](./samples/08/README.md)

**कालावधी**: ३-४ तास | **पातळी**: प्रगत

---

### [९: प्रगत बहु-एजंट ऑर्केस्ट्रेशन](./samples/09/README.md)
**मुख्य भर**: कुशल एजंट समन्वय, विशेष कार्यांची जबाबदारी सोपवणे आणि सहयोगी AI वर्कफ्लो

**प्रमुख विषय**: बुद्धिमान एजंट समन्वय • फंक्शन कॉलिंग पद्धती • एजंटमधील संवाद • वर्कफ्लो ऑर्केस्ट्रेशन • गुणवत्ता आश्वासन यंत्रणा

**नमुना**: [प्रगत बहु-एजंट प्रणाली](./samples/09/README.md)

**कालावधी**: ४-५ तास | **पातळी**: तज्ज्ञ

---

### [१०: साधनांचे फ्रेमवर्क म्हणून Foundry Local](./samples/10/README.md)
**मुख्य भर**: विद्यमान अनुप्रयोग आणि फ्रेमवर्कमध्ये Foundry Local समाकलित करण्यासाठी साधन-प्रथम आर्किटेक्चर

**प्रमुख विषय**: LangChain एकत्रीकरण • Semantic Kernel फंक्शन्स • REST API फ्रेमवर्क • CLI साधने • Jupyter एकत्रीकरण • उत्पादन तैनातीच्या पद्धती

**नमुना**: [Foundry Tools Framework](./samples/10/README.md)

**कालावधी**: ४-५ तास | **पातळी**: तज्ज्ञ

## पूर्वतयारी

Foundry Local मुलभूतरित्या डायनॅमिक पोर्ट नियुक्त करते. v2 वापरणारे Python नमुने
SDK ऐच्छिक HTTP सेवा सुरू करतात आणि तिची URL येथून वाचतात `manager.urls`; बाह्य
क्लायंटना येथे दाखवलेला पोर्ट आवश्यक असू शकतो `foundry server status`.

### सिस्टम आवश्यकता
- **ऑपरेटिंग सिस्टम**: Windows 11 (22H2 किंवा त्यानंतरची आवृत्ती)
- **मेमरी**: 16GB RAM (मोठ्या मॉडेल्ससाठी 32GB ची शिफारस)
- **स्टोरेज**: मॉडेल कॅशिंगसाठी 50GB मोकळी जागा
- **हार्डवेअर**: NPU-सक्षम डिव्हाइसची शिफारस (Copilot+ PC), GPU ऐच्छिक
- **नेटवर्क**: मॉडेल्स पहिल्यांदा डाउनलोड करण्यासाठी हाय-स्पीड इंटरनेट

### विकास वातावरण
- AI Toolkit एक्स्टेंशनसह Visual Studio Code
- Python 3.11–3.13 आणि pip (सामायिक Module08 आवश्यकतांशी सुसंगत)
- आवृत्ती नियंत्रणासाठी Git
- PowerShell किंवा Command Prompt
- Azure CLI (क्लाउड एकत्रीकरणासाठी ऐच्छिक)

### ज्ञानविषयक पूर्वतयारी
- AI ची मूलभूत समज/ML संकल्पना
- कमांड लाइनची ओळख
- Python प्रोग्रामिंगची मूलतत्त्वे
- REST API संकल्पना
- प्रॉम्प्टिंग आणि मॉडेल अनुमानाचे मूलभूत ज्ञान

## मॉड्यूलचे वेळापत्रक

**सर्व विभागांचा एकूण अंदाज**: दहा विभागांचे सर्व वेळेचे अंदाज एकत्र केल्यास 28-38 तास. अनेक विभागांमध्ये तेच नमुने पुन्हा वापरले आहेत, त्यामुळे एकूण वेळ प्रत्येक अद्वितीय नमुना एकदाच पूर्ण करण्यासाठी लागणारा वेळ दर्शवत नाही.

| सत्र | मुख्य विषय | नमुने | वेळ | कठीणतेची पातळी |
|---------|------------|---------|------|------------|
|  1 | सेटअप आणि मूलतत्त्वे | 01, 02, 03 | २-३ तास | प्रारंभिक |
|  2 | AI उपाय | 04 | २-३ तास | मध्यम |
|  3 | मुक्त स्रोत | 05 | २-३ तास | मध्यम |
|  4 | प्रगत मॉडेल्स | 06 | ३-४ तास | प्रगत |
|  5 | AI एजंट्स | 05, 09 | ३-४ तास | प्रगत |
|  6 | एंटरप्राइझ साधने | 06, 10 | ३-४ तास | तज्ज्ञ |
|  7 | थेट API एकत्रीकरण | 07 | २-३ तास | मध्यम |
|  8 | Windows 11 चॅट अॅप | 08 | ३-४ तास | प्रगत |
|  9 | प्रगत बहु-एजंट | 09 | ४-५ तास | तज्ज्ञ |
| 10 | साधनांचे फ्रेमवर्क | 10 | ४-५ तास | तज्ज्ञ |

## महत्त्वाची संसाधने

**अधिकृत दस्तऐवजीकरण:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - स्रोत कोड आणि अधिकृत नमुने
- [Azure AI Foundry दस्तऐवजीकरण](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - संपूर्ण सेटअप आणि वापर मार्गदर्शक
- [Model Mondays मालिका](https://aka.ms/model-mondays) - साप्ताहिक मॉडेल वैशिष्ट्ये आणि शिकवण्या

**समुदाय आणि सहाय्य:**
- [Foundry Local चर्चा](https://github.com/microsoft/Foundry-Local/discussions) - समुदायातील प्रश्नोत्तरे आणि वैशिष्ट्य विनंत्या
- [Microsoft AI Developer Community](https://techcommunity.microsoft.com/category/artificialintelligence) - ताज्या बातम्या आणि सर्वोत्तम पद्धती

## अध्ययनाचे परिणाम

हे मॉड्यूल पूर्ण केल्यानंतर, तुम्ही पुढील गोष्टी करण्यास सक्षम असाल:

### तांत्रिक प्रावीण्य
- **तैनात करा आणि व्यवस्थापित करा**: विकास आणि उत्पादन वातावरणांमध्ये Foundry Local ची स्थापना
- **मॉडेल्स समाकलित करा**: Microsoft, Hugging Face आणि समुदायातील स्रोतांमधील विविध मॉडेल कुटुंबांसोबत सहजपणे काम करा
- **अनुप्रयोग तयार करा**: प्रगत वैशिष्ट्ये आणि ऑप्टिमायझेशनसह उत्पादनासाठी सज्ज AI अनुप्रयोग तयार करा
- **एजंट विकसित करा**: ग्राउंडिंग, तर्कशक्ती आणि साधनांचे एकत्रीकरण असलेले कुशल AI एजंट अंमलात आणा

### धोरणात्मक समज
- **आर्किटेक्चरविषयक निर्णय**: स्थानिक आणि क्लाउड तैनातीमधून माहितीपूर्ण निवड करा
- **कार्यक्षमता ऑप्टिमायझेशन**: वेगवेगळ्या हार्डवेअर कॉन्फिगरेशनमध्ये अनुमानाची कार्यक्षमता ऑप्टिमाइझ करा
- **एंटरप्राइझ विस्तार**: स्थानिक प्रोटोटाइपपासून एंटरप्राइझ तैनातीपर्यंत विस्तारू शकतील असे अनुप्रयोग डिझाइन करा
- **गोपनीयता आणि सुरक्षा**: स्थानिक अनुमानासह गोपनीयता जपणारे AI उपाय अंमलात आणा

### नवोन्मेष क्षमता
- **जलद प्रोटोटाइपिंग**: सर्व 10 नमुना पद्धतींमध्ये AI अनुप्रयोगांच्या कल्पना झटपट तयार करा आणि तपासा
- **समुदाय एकत्रीकरण**: मुक्त-स्रोत मॉडेल्सचा लाभ घ्या आणि परिसंस्थेत योगदान द्या
- **प्रगत पद्धती**: RAG, एजंट्स आणि साधनांचे एकत्रीकरण यांसह अत्याधुनिक AI पद्धती अंमलात आणा
- **फ्रेमवर्कमध्ये प्रावीण्य**: LangChain, Semantic Kernel, Chainlit आणि Electron यांच्यासोबत तज्ज्ञ-स्तरीय एकत्रीकरण
- **उत्पादन तैनाती**: स्थानिक प्रोटोटाइपपासून एंटरप्राइझ प्रणालींपर्यंत विस्तारक्षम AI उपाय तैनात करा
- **भविष्यासाठी सज्ज विकास**: उदयोन्मुख AI तंत्रज्ञान आणि पद्धतींसाठी सज्ज अनुप्रयोग तयार करा

## सुरुवात करा

1. **वातावरण सेटअप**: शिफारस केलेल्या हार्डवेअरसह Windows 11 असल्याची खात्री करा (पूर्वतयारी पहा)
2. **Foundry Local स्थापित करा**: संपूर्ण स्थापना आणि कॉन्फिगरेशनसाठी सत्र 1 मधील सूचनांचे पालन करा
3. **नमुना 01 चालवा**: सेटअप तपासण्यासाठी मूलभूत REST API एकत्रीकरणापासून सुरुवात करा
4. **नमुन्यांमधून पुढे जा**: सर्वांगीण प्रावीण्यासाठी 01-10 नमुने पूर्ण करा

## यशाचे निकष

सर्व 10 सर्वसमावेशक नमुन्यांमधील तुमच्या प्रगतीचा मागोवा घ्या:

### पायाभूत पातळी (नमुने 01-03)
- [ ] Foundry Local यशस्वीपणे स्थापित आणि कॉन्फिगर करा
- [ ] REST API एकत्रीकरण पूर्ण करा (नमुना 01)
- [ ] OpenAI SDK सुसंगतता अंमलात आणा (नमुना 02)
- [ ] मॉडेल शोध आणि बेंचमार्किंग करा (नमुना 03)

### अनुप्रयोग पातळी (नमुने 04-06)
- [ ] किमान 4 वेगवेगळी मॉडेल कुटुंबे तैनात करा आणि चालवा
- [ ] कार्यक्षम RAG चॅट अनुप्रयोग तयार करा (नमुना 04)
- [ ] बहु-एजंट ऑर्केस्ट्रेशन प्रणाली तयार करा (नमुना 05)
- [ ] बुद्धिमान मॉडेल राउटिंग अंमलात आणा (नमुना 06)

### प्रगत एकत्रीकरण पातळी (नमुने 07-10)
- [ ] उत्पादनासाठी सज्ज API क्लायंट तयार करा (नमुना 07)
- [ ] Windows 11 मूळ चॅट अनुप्रयोग विकसित करा (नमुना 08)
- [ ] प्रगत बहु-एजंट प्रणाली अंमलात आणा (नमुना 09)
- [ ] सर्वसमावेशक साधनांचे फ्रेमवर्क तयार करा (नमुना 10)

### प्रावीण्याचे निदर्शक
- [ ] सर्व 10 नमुने त्रुटींशिवाय यशस्वीपणे चालवा
- [ ] विशिष्ट वापरासाठी किमान 3 नमुने सानुकूलित करा
- [ ] उत्पादनासारख्या वातावरणात 2 किंवा अधिक नमुने तैनात करा
- [ ] नमुना कोडमध्ये सुधारणा किंवा विस्तारांचे योगदान द्या
- [ ] वैयक्तिक प्रकल्पांमध्ये Foundry Local च्या पद्धती समाकलित करा/व्यावसायिक

## त्वरित प्रारंभ मार्गदर्शक — सर्व 10 नमुने

### वातावरण सेटअप (सर्व नमुन्यांसाठी आवश्यक)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### मुख्य पायाभूत नमुने (01-06)

**नमुना 01: REST Chat ची जलद सुरुवात**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**नमुना 02: OpenAI SDK एकत्रीकरण**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**नमुना 03: मॉडेल शोध आणि बेंचमार्किंग**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**नमुना 04: Chainlit RAG अनुप्रयोग**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**नमुना 05: बहु-एजंट ऑर्केस्ट्रेशन**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**नमुना 06: Models-as-Tools राउटर**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### प्रगत एकत्रीकरणाचे नमुने (07-10)

**नमुना 07: थेट API क्लायंट**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**नमुना 08: Windows 11 चॅट अनुप्रयोग**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**नमुना 09: प्रगत बहु-एजंट प्रणाली**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**नमुना 10: Foundry Tools Framework**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### सामान्य समस्यांचे निवारण

**Foundry Local कनेक्शनमधील त्रुटी**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**मॉडेल लोड करण्यातील समस्या**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**अवलंबित्वांशी संबंधित समस्या**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## सारांश

हे मॉड्यूल एज AI विकासातील अत्याधुनिकतेचे प्रतिनिधित्व करते. यात Microsoft ची एंटरप्राइझ-स्तरीय साधने आणि मुक्त-स्रोत परिसंस्थेची लवचिकता व नावीन्य यांचा संगम आहे. सर्व 10 सर्वसमावेशक नमुन्यांमधून Foundry Local वर प्रभुत्व मिळवल्याने, AI अनुप्रयोग विकासात तुम्ही अग्रस्थानी असाल.

**संपूर्ण शिक्षणमार्ग:**
- **पाया** (नमुने 01-03): API एकत्रीकरण आणि मॉडेल व्यवस्थापन
- **अनुप्रयोग** (नमुने 04-06): RAG, एजंट आणि बुद्धिमान रूटिंग 
- **प्रगत** (नमुने 07-10): उत्पादन फ्रेमवर्क आणि एंटरप्राइझ एकत्रीकरण

Azure OpenAI एकत्रीकरणासाठी (सत्र 2), आवश्यक पर्यावरणीय व्हेरिएबल्स आणि API आवृत्ती सेटिंग्जसाठी प्रत्येक नमुन्याच्या स्वतंत्र README फाइल्स पहा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->