# मॉड्यूल 08: Microsoft Foundry Local के साथ व्यावहारिक कार्य - संपूर्ण डेवलपर टूलकिट

## अवलोकन

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) एज AI विकास की अगली पीढ़ी का प्रतिनिधित्व करता है, जो डेवलपरों को Azure AI Foundry के साथ निर्बाध एकीकरण बनाए रखते हुए स्थानीय स्तर पर AI एप्लिकेशन बनाने, तैनात करने और विस्तारित करने के लिए शक्तिशाली टूल प्रदान करता है। इस मॉड्यूल में Foundry Local की स्थापना से लेकर उन्नत एजेंट विकास तक की व्यापक जानकारी दी गई है।

**मुख्य प्रौद्योगिकियाँ:**
- Microsoft Foundry Local CLI और SDK
- Azure AI Foundry एकीकरण
- डिवाइस पर मॉडल इन्फ़रेंस
- स्थानीय मॉडल कैशिंग और अनुकूलन
- एजेंट-आधारित आर्किटेक्चर

## सीखने के उद्देश्य

इस मॉड्यूल को पूरा करने पर, आप:

- **Foundry Local में दक्षता हासिल करेंगे**: Windows 11 विकास के लिए इंस्टॉल, कॉन्फ़िगर और अनुकूलित करेंगे
- **विविध मॉडल तैनात करेंगे**: CLI कमांड के साथ phi, qwen, deepseek और GPT मॉडल स्थानीय स्तर पर चलाएँगे
- **प्रोडक्शन समाधान बनाएँगे**: उन्नत प्रॉम्प्ट इंजीनियरिंग और डेटा एकीकरण के साथ AI एप्लिकेशन बनाएँगे
- **ओपन-सोर्स इकोसिस्टम का लाभ उठाएँगे**: Hugging Face मॉडल और समुदाय के योगदान एकीकृत करेंगे
- **AI एजेंट विकसित करेंगे**: ग्राउंडिंग और ऑर्केस्ट्रेशन क्षमताओं वाले बुद्धिमान एजेंट बनाएँगे
- **एंटरप्राइज़ पैटर्न लागू करेंगे**: प्रोडक्शन परिनियोजन के लिए मॉड्यूलर, स्केलेबल AI समाधान बनाएँगे

## सत्र संरचना

### [1: Foundry Local के साथ शुरुआत](./01.FoundryLocalSetup.md)
**मुख्य विषय**: इंस्टॉलेशन, CLI सेटअप, मॉडल परिनियोजन और हार्डवेयर अनुकूलन

**मुख्य विषय**: संपूर्ण इंस्टॉलेशन • CLI कमांड • मॉडल कैशिंग • हार्डवेयर एक्सेलरेशन • बहु-मॉडल परिनियोजन

**नमूना**: [REST चैट क्विकस्टार्ट](./samples/01/README.md) • [OpenAI SDK एकीकरण](./samples/02/README.md) • [मॉडल खोज और बेंचमार्किंग](./samples/03/README.md)

**अवधि**: 2-3 घंटे | **स्तर**: शुरुआती

---

### [2: Azure AI Foundry के साथ AI समाधान बनाएँ](./02.AzureAIFoundryIntegration.md)
**मुख्य विषय**: उन्नत प्रॉम्प्ट इंजीनियरिंग, डेटा एकीकरण और क्लाउड कनेक्टिविटी

**मुख्य विषय**: प्रॉम्प्ट इंजीनियरिंग • डेटा एकीकरण • Azure वर्कफ़्लो • प्रदर्शन अनुकूलन • निगरानी

**नमूना**: [Chainlit RAG एप्लिकेशन](./samples/04/README.md)

**अवधि**: 2-3 घंटे | **स्तर**: मध्यम

---

### [3: Foundry Local के ओपन-सोर्स मॉडल](./03.OpenSourceModels.md)
**मुख्य विषय**: Hugging Face एकीकरण, BYOM रणनीतियाँ और समुदाय के मॉडल

**मुख्य विषय**: HuggingFace एकीकरण • अपना मॉडल लाएँ • Model Mondays से मिली जानकारियाँ • समुदाय के योगदान • मॉडल चयन

**नमूना**: [बहु-एजेंट ऑर्केस्ट्रेशन](./samples/05/README.md)

**अवधि**: 2-3 घंटे | **स्तर**: मध्यम

---

### [4: अत्याधुनिक मॉडल देखें](./04.CuttingEdgeModels.md)
**मुख्य विषय**: LLM बनाम SLM, EdgeAI कार्यान्वयन और उन्नत डेमो

**मुख्य विषय**: मॉडल तुलना • एज बनाम क्लाउड इन्फ़रेंस • Phi + ONNX Runtime • Chainlit RAG ऐप • WebGPU अनुकूलन

**नमूना**: [मॉडल-एज़-टूल्स राउटर](./samples/06/README.md)

**अवधि**: 3-4 घंटे | **स्तर**: उन्नत

---

### [5: तेज़ी से AI-संचालित एजेंट बनाएँ](./05.AIPoweredAgents.md)
**मुख्य विषय**: एजेंट आर्किटेक्चर, सिस्टम प्रॉम्प्ट, ग्राउंडिंग और ऑर्केस्ट्रेशन

**मुख्य विषय**: एजेंट डिज़ाइन पैटर्न • सिस्टम प्रॉम्प्ट इंजीनियरिंग • ग्राउंडिंग तकनीकें • बहु-एजेंट सिस्टम • प्रोडक्शन परिनियोजन

**नमूना**: [बहु-एजेंट ऑर्केस्ट्रेशन](./samples/05/README.md) • [उन्नत बहु-एजेंट सिस्टम](./samples/09/README.md)

**अवधि**: 3-4 घंटे | **स्तर**: उन्नत

---

### [6: Foundry Local - मॉडल बतौर टूल](./06.ModelsAsTools.md)
**मुख्य विषय**: मॉड्यूलर AI समाधान, एंटरप्राइज़ स्केलिंग और प्रोडक्शन पैटर्न

**मुख्य विषय**: टूल के रूप में मॉडल • डिवाइस पर परिनियोजन • SDK/API एकीकरण • एंटरप्राइज़ आर्किटेक्चर • स्केलिंग रणनीतियाँ

**नमूना**: [मॉडल-एज़-टूल्स राउटर](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

**अवधि**: 3-4 घंटे | **स्तर**: विशेषज्ञ

---

### [7: सीधे API एकीकरण के पैटर्न](./samples/07/README.md)
**मुख्य विषय**: अधिकतम नियंत्रण के लिए SDK निर्भरताओं के बिना शुद्ध REST API एकीकरण

**मुख्य विषय**: HTTP क्लाइंट कार्यान्वयन • कस्टम प्रमाणीकरण • मॉडल स्वास्थ्य निगरानी • स्ट्रीमिंग प्रतिक्रियाएँ • प्रोडक्शन में त्रुटि प्रबंधन

**नमूना**: [सीधा API क्लाइंट](./samples/07/README.md)

**अवधि**: 2-3 घंटे | **स्तर**: मध्यम

---

### [8: Windows 11 नेटिव चैट एप्लिकेशन](./samples/08/README.md)
**मुख्य विषय**: Foundry Local एकीकरण के साथ आधुनिक नेटिव चैट एप्लिकेशन बनाना

**मुख्य विषय**: Electron विकास • Fluent Design System • नेटिव Windows एकीकरण • रीयल-टाइम स्ट्रीमिंग • चैट इंटरफ़ेस डिज़ाइन

**नमूना**: [Windows 11 चैट एप्लिकेशन](./samples/08/README.md)

**अवधि**: 3-4 घंटे | **स्तर**: उन्नत

---

### [9: उन्नत बहु-एजेंट ऑर्केस्ट्रेशन](./samples/09/README.md)
**मुख्य विषय**: परिष्कृत एजेंट समन्वय, विशिष्ट कार्य सौंपना और सहयोगी AI वर्कफ़्लो

**मुख्य विषय**: बुद्धिमान एजेंट समन्वय • फ़ंक्शन कॉलिंग पैटर्न • एजेंटों के बीच संचार • वर्कफ़्लो ऑर्केस्ट्रेशन • गुणवत्ता आश्वासन तंत्र

**नमूना**: [उन्नत बहु-एजेंट सिस्टम](./samples/09/README.md)

**अवधि**: 4-5 घंटे | **स्तर**: विशेषज्ञ

---

### [10: टूल्स फ़्रेमवर्क के रूप में Foundry Local](./samples/10/README.md)
**मुख्य विषय**: मौजूदा एप्लिकेशन और फ़्रेमवर्क में Foundry Local को एकीकृत करने के लिए टूल-प्रथम आर्किटेक्चर

**मुख्य विषय**: LangChain एकीकरण • Semantic Kernel फ़ंक्शन • REST API फ़्रेमवर्क • CLI टूल • Jupyter एकीकरण • प्रोडक्शन परिनियोजन पैटर्न

**नमूना**: [Foundry Tools Framework](./samples/10/README.md)

**अवधि**: 4-5 घंटे | **स्तर**: विशेषज्ञ

## पूर्वापेक्षाएँ

Foundry Local डिफ़ॉल्ट रूप से एक डायनामिक पोर्ट निर्दिष्ट करता है। v2 का उपयोग करने वाले Python नमूने
SDK वैकल्पिक HTTP सेवा शुरू करते हैं और उसका URL यहाँ से पढ़ते हैं `manager.urls`; बाहरी
क्लाइंट को यहाँ दिखाए गए पोर्ट की आवश्यकता हो सकती है `foundry server status`.

### सिस्टम आवश्यकताएँ
- **ऑपरेटिंग सिस्टम**: Windows 11 (22H2 या बाद का संस्करण)
- **मेमोरी**: 16GB RAM (बड़े मॉडल के लिए 32GB की अनुशंसा की जाती है)
- **स्टोरेज**: मॉडल कैशिंग के लिए 50GB खाली स्थान
- **हार्डवेयर**: NPU-सक्षम डिवाइस की अनुशंसा की जाती है (Copilot+ PC); GPU वैकल्पिक है
- **नेटवर्क**: शुरुआती मॉडल डाउनलोड के लिए तेज़ इंटरनेट

### विकास परिवेश
- AI Toolkit एक्सटेंशन के साथ Visual Studio Code
- Python 3.11–3.13 और pip (साझा Module08 requirements के साथ संगत)
- वर्ज़न नियंत्रण के लिए Git
- PowerShell या Command Prompt
- Azure CLI (क्लाउड एकीकरण के लिए वैकल्पिक)

### ज्ञान संबंधी पूर्वापेक्षाएँ
- AI की बुनियादी समझ/ML अवधारणाएँ
- कमांड लाइन से परिचित होना
- Python प्रोग्रामिंग की बुनियादी जानकारी
- REST API अवधारणाएँ
- प्रॉम्प्टिंग और मॉडल इन्फ़रेंस की बुनियादी जानकारी

## मॉड्यूल समयरेखा

**अनुभागों का अनुमानित कुल समय**: सभी दस अनुभागों के अनुमानित समय को जोड़ने पर 28-38 घंटे। कई अनुभागों में समान नमूनों का दोबारा उपयोग होता है, इसलिए यह कुल समय प्रत्येक विशिष्ट नमूने को एक बार पूरा करने में लगने वाले समय को नहीं दर्शाता।

| सत्र | मुख्य क्षेत्र | नमूने | समय | जटिलता |
|---------|------------|---------|------|------------|
|  1 | सेटअप और बुनियादी बातें | 01, 02, 03 | 2-3 घंटे | शुरुआती |
|  2 | AI समाधान | 04 | 2-3 घंटे | मध्यम |
|  3 | ओपन सोर्स | 05 | 2-3 घंटे | मध्यम |
|  4 | उन्नत मॉडल | 06 | 3-4 घंटे | उन्नत |
|  5 | AI एजेंट | 05, 09 | 3-4 घंटे | उन्नत |
|  6 | एंटरप्राइज़ टूल | 06, 10 | 3-4 घंटे | विशेषज्ञ |
|  7 | सीधा API एकीकरण | 07 | 2-3 घंटे | मध्यम |
|  8 | Windows 11 चैट ऐप | 08 | 3-4 घंटे | उन्नत |
|  9 | उन्नत बहु-एजेंट | 09 | 4-5 घंटे | विशेषज्ञ |
| 10 | टूल्स फ़्रेमवर्क | 10 | 4-5 घंटे | विशेषज्ञ |

## मुख्य संसाधन

**आधिकारिक दस्तावेज़:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - स्रोत कोड और आधिकारिक नमूने
- [Azure AI Foundry दस्तावेज़](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - संपूर्ण सेटअप और उपयोग मार्गदर्शिका
- [Model Mondays श्रृंखला](https://aka.ms/model-mondays) - साप्ताहिक मॉडल परिचय और ट्यूटोरियल

**समुदाय और सहायता:**
- [Foundry Local चर्चाएँ](https://github.com/microsoft/Foundry-Local/discussions) - समुदाय के प्रश्नोत्तर और फ़ीचर अनुरोध
- [Microsoft AI डेवलपर समुदाय](https://techcommunity.microsoft.com/category/artificialintelligence) - नवीनतम समाचार और श्रेष्ठ कार्यप्रणालियाँ

## सीखने के परिणाम

इस मॉड्यूल को पूरा करने के बाद, आप निम्नलिखित करने में सक्षम होंगे:

### तकनीकी दक्षता
- **तैनात और प्रबंधित करें**: विकास और प्रोडक्शन परिवेशों में Foundry Local इंस्टॉलेशन
- **मॉडल एकीकृत करें**: Microsoft, Hugging Face और समुदाय के स्रोतों के विविध मॉडल परिवारों के साथ निर्बाध रूप से काम करें
- **एप्लिकेशन बनाएँ**: उन्नत सुविधाओं और अनुकूलन के साथ प्रोडक्शन के लिए तैयार AI एप्लिकेशन बनाएँ
- **एजेंट विकसित करें**: ग्राउंडिंग, तर्क-विचार और टूल एकीकरण वाले परिष्कृत AI एजेंट लागू करें

### रणनीतिक समझ
- **आर्किटेक्चर संबंधी निर्णय**: स्थानीय बनाम क्लाउड परिनियोजन के बीच सोच-समझकर चुनाव करें
- **प्रदर्शन अनुकूलन**: अलग-अलग हार्डवेयर कॉन्फ़िगरेशन में इन्फ़रेंस प्रदर्शन अनुकूलित करें
- **एंटरप्राइज़ स्केलिंग**: ऐसे एप्लिकेशन डिज़ाइन करें जो स्थानीय प्रोटोटाइप से एंटरप्राइज़ परिनियोजन तक स्केल हों
- **गोपनीयता और सुरक्षा**: स्थानीय इन्फ़रेंस के साथ गोपनीयता-संरक्षक AI समाधान लागू करें

### नवाचार क्षमताएँ
- **तेज़ प्रोटोटाइप निर्माण**: सभी 10 नमूना पैटर्न में AI एप्लिकेशन की अवधारणाएँ तेज़ी से बनाएँ और परखें
- **समुदाय के साथ एकीकरण**: ओपन-सोर्स मॉडल का लाभ उठाएँ और इकोसिस्टम में योगदान दें
- **उन्नत पैटर्न**: RAG, एजेंट और टूल एकीकरण सहित अत्याधुनिक AI पैटर्न लागू करें
- **फ़्रेमवर्क में महारत**: LangChain, Semantic Kernel, Chainlit और Electron के साथ विशेषज्ञ-स्तर का एकीकरण
- **प्रोडक्शन परिनियोजन**: स्थानीय प्रोटोटाइप से एंटरप्राइज़ सिस्टम तक स्केलेबल AI समाधान तैनात करें
- **भविष्य के लिए तैयार विकास**: उभरती AI तकनीकों और पैटर्न के लिए तैयार एप्लिकेशन बनाएँ

## शुरुआत करें

1. **परिवेश सेटअप**: सुनिश्चित करें कि Windows 11 और अनुशंसित हार्डवेयर उपलब्ध हों (पूर्वापेक्षाएँ देखें)
2. **Foundry Local इंस्टॉल करें**: संपूर्ण इंस्टॉलेशन और कॉन्फ़िगरेशन के लिए सत्र 1 का अनुसरण करें
3. **नमूना 01 चलाएँ**: सेटअप की पुष्टि करने के लिए बुनियादी REST API एकीकरण से शुरुआत करें
4. **नमूनों के साथ आगे बढ़ें**: व्यापक दक्षता हासिल करने के लिए नमूने 01-10 पूरे करें

## सफलता के मापदंड

सभी 10 व्यापक नमूनों के दौरान अपनी प्रगति पर नज़र रखें:

### बुनियादी स्तर (नमूने 01-03)
- [ ] Foundry Local को सफलतापूर्वक इंस्टॉल और कॉन्फ़िगर करें
- [ ] REST API एकीकरण पूरा करें (नमूना 01)
- [ ] OpenAI SDK अनुकूलता लागू करें (नमूना 02)
- [ ] मॉडल खोज और बेंचमार्किंग करें (नमूना 03)

### एप्लिकेशन स्तर (नमूने 04-06)
- [ ] कम से कम 4 अलग-अलग मॉडल परिवार तैनात करके चलाएँ
- [ ] कार्यशील RAG चैट एप्लिकेशन बनाएँ (नमूना 04)
- [ ] बहु-एजेंट ऑर्केस्ट्रेशन सिस्टम बनाएँ (नमूना 05)
- [ ] बुद्धिमान मॉडल रूटिंग लागू करें (नमूना 06)

### उन्नत एकीकरण स्तर (नमूने 07-10)
- [ ] प्रोडक्शन के लिए तैयार API क्लाइंट बनाएँ (नमूना 07)
- [ ] Windows 11 नेटिव चैट एप्लिकेशन विकसित करें (नमूना 08)
- [ ] उन्नत बहु-एजेंट सिस्टम लागू करें (नमूना 09)
- [ ] व्यापक टूल्स फ़्रेमवर्क बनाएँ (नमूना 10)

### दक्षता के संकेतक
- [ ] सभी 10 नमूने बिना त्रुटियों के सफलतापूर्वक चलाएँ
- [ ] विशिष्ट उपयोग मामलों के लिए कम से कम 3 नमूनों को अनुकूलित करें
- [ ] प्रोडक्शन-जैसे परिवेशों में 2 या अधिक नमूने तैनात करें
- [ ] नमूना कोड में सुधार या विस्तार का योगदान दें
- [ ] Foundry Local पैटर्न को अपने व्यक्तिगत/और पेशेवर प्रोजेक्ट में एकीकृत करें

## त्वरित प्रारंभ मार्गदर्शिका - सभी 10 नमूने

### परिवेश सेटअप (सभी नमूनों के लिए आवश्यक)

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

### मुख्य आधारभूत नमूने (01-06)

**नमूना 01: REST चैट क्विकस्टार्ट**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**नमूना 02: OpenAI SDK एकीकरण**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**नमूना 03: मॉडल खोज और बेंचमार्किंग**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**नमूना 04: Chainlit RAG एप्लिकेशन**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**नमूना 05: बहु-एजेंट ऑर्केस्ट्रेशन**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**नमूना 06: मॉडल-एज़-टूल्स राउटर**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### उन्नत एकीकरण नमूने (07-10)

**नमूना 07: सीधा API क्लाइंट**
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

**नमूना 08: Windows 11 चैट एप्लिकेशन**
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

**नमूना 09: उन्नत बहु-एजेंट सिस्टम**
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

**नमूना 10: Foundry Tools Framework**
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

### सामान्य समस्याओं का निवारण

**Foundry Local कनेक्शन त्रुटियाँ**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**मॉडल लोड करने से जुड़ी समस्याएँ**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**निर्भरताओं से जुड़ी समस्याएँ**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## सारांश

यह मॉड्यूल एज AI विकास की अत्याधुनिक दिशा का प्रतिनिधित्व करता है। इसमें Microsoft के एंटरप्राइज़-स्तरीय टूल को ओपन-सोर्स इकोसिस्टम की लचीलेपन और नवाचार के साथ जोड़ा गया है। सभी 10 व्यापक नमूनों के माध्यम से Foundry Local में महारत हासिल करके, आप AI अनुप्रयोग विकास में सबसे आगे होंगे।

**सीखने का संपूर्ण मार्ग:**
- **आधारभूत ज्ञान** (नमूने 01-03): API एकीकरण और मॉडल प्रबंधन
- **अनुप्रयोग** (नमूने 04-06): RAG, एजेंट और बुद्धिमान रूटिंग 
- **उन्नत** (नमूने 07-10): प्रोडक्शन फ़्रेमवर्क और एंटरप्राइज़ एकीकरण

Azure OpenAI एकीकरण के लिए (सत्र 2), आवश्यक परिवेश चर और API संस्करण सेटिंग के लिए प्रत्येक नमूने की README फ़ाइलें देखें।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->