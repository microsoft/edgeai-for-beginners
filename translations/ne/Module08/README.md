# मोड्युल 08: Microsoft Foundry Local सँग व्यावहारिक अभ्यास — पूर्ण विकासकर्ता टुलकिट

## अवलोकन

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) ले एज AI विकासको अर्को पुस्ता प्रस्तुत गर्छ, जसले Azure AI Foundry सँग सहज एकीकरण कायम राख्दै विकासकर्ताहरूलाई AI अनुप्रयोगहरू स्थानीय रूपमा निर्माण, परिनियोजन र विस्तार गर्न शक्तिशाली उपकरणहरू उपलब्ध गराउँछ। यस मोड्युलले Foundry Local को स्थापना देखि उन्नत एजेन्ट विकाससम्मको व्यापक जानकारी दिन्छ।

**मुख्य प्रविधिहरू:**
- Microsoft Foundry Local CLI र SDK
- Azure AI Foundry एकीकरण
- उपकरणमै मोडेल अनुमान
- स्थानीय मोडेल क्यासिङ र अनुकूलन
- एजेन्टमा आधारित संरचनाहरू

## सिकाइका उद्देश्यहरू

यो मोड्युल पूरा गरेपछि तपाईंले:

- **Foundry Local मा दक्षता हासिल गर्ने**: Windows 11 विकासका लागि स्थापना, कन्फिगर र अनुकूलन गर्ने
- **विविध मोडेलहरू परिनियोजन गर्ने**: CLI आदेशहरूद्वारा phi, qwen, deepseek र GPT मोडेलहरू स्थानीय रूपमा चलाउने
- **उत्पादन-स्तरका समाधानहरू निर्माण गर्ने**: उन्नत प्रॉम्प्ट इन्जिनियरिङ र डेटा एकीकरणसहित AI अनुप्रयोगहरू सिर्जना गर्ने
- **खुला स्रोतको इकोसिस्टमको लाभ लिने**: Hugging Face मोडेलहरू र समुदायका योगदानहरू एकीकृत गर्ने
- **AI एजेन्टहरू विकास गर्ने**: ग्राउन्डिङ र समन्वय क्षमतासहित बुद्धिमान एजेन्टहरू निर्माण गर्ने
- **उद्यम-स्तरका ढाँचाहरू लागू गर्ने**: उत्पादन परिनियोजनका लागि मोड्युलर, विस्तारयोग्य AI समाधानहरू सिर्जना गर्ने

## सत्र संरचना

### [१: Foundry Local बाट सुरु गर्ने](./01.FoundryLocalSetup.md)
**केन्द्रबिन्दु**: स्थापना, CLI सेटअप, मोडेल परिनियोजन र हार्डवेयर अनुकूलन

**मुख्य विषयहरू**: पूर्ण स्थापना • CLI आदेशहरू • मोडेल क्यासिङ • हार्डवेयर एक्सेलेरेसन • बहु-मोडेल परिनियोजन

**नमुना**: [REST Chat छिटो सुरुवात](./samples/01/README.md) • [OpenAI SDK एकीकरण](./samples/02/README.md) • [मोडेल खोज तथा बेन्चमार्किङ](./samples/03/README.md)

**अवधि**: २–३ घण्टा | **स्तर**: सुरुआती

---

### [२: Azure AI Foundry सँग AI समाधानहरू निर्माण गर्ने](./02.AzureAIFoundryIntegration.md)
**केन्द्रबिन्दु**: उन्नत प्रॉम्प्ट इन्जिनियरिङ, डेटा एकीकरण र क्लाउड कनेक्टिभिटी

**मुख्य विषयहरू**: प्रॉम्प्ट इन्जिनियरिङ • डेटा एकीकरण • Azure कार्यप्रवाहहरू • कार्यसम्पादन अनुकूलन • अनुगमन

**नमुना**: [Chainlit RAG अनुप्रयोग](./samples/04/README.md)

**अवधि**: २–३ घण्टा | **स्तर**: मध्यम

---

### [३: खुला स्रोतका मोडेलहरू र Foundry Local](./03.OpenSourceModels.md)
**केन्द्रबिन्दु**: Hugging Face एकीकरण, BYOM रणनीतिहरू र सामुदायिक मोडेलहरू

**मुख्य विषयहरू**: HuggingFace एकीकरण • आफ्नै मोडेल ल्याउने • Model Mondays का जानकारी • सामुदायिक योगदान • मोडेल छनोट

**नमुना**: [बहु-एजेन्ट समन्वय](./samples/05/README.md)

**अवधि**: २–३ घण्टा | **स्तर**: मध्यम

---

### [४: अत्याधुनिक मोडेलहरू अन्वेषण गर्ने](./04.CuttingEdgeModels.md)
**केन्द्रबिन्दु**: LLM बनाम SLM, EdgeAI कार्यान्वयन र उन्नत डेमोहरू

**मुख्य विषयहरू**: मोडेल तुलना • एज बनाम क्लाउड अनुमान • Phi + ONNX Runtime • Chainlit RAG एप • WebGPU अनुकूलन

**नमुना**: [मोडेललाई उपकरणका रूपमा प्रयोग गर्ने राउटर](./samples/06/README.md)

**अवधि**: ३–४ घण्टा | **स्तर**: उन्नत

---

### [५: AI-सञ्चालित एजेन्टहरू छिटो निर्माण गर्ने](./05.AIPoweredAgents.md)
**केन्द्रबिन्दु**: एजेन्ट संरचना, प्रणाली प्रॉम्प्ट, ग्राउन्डिङ र समन्वय

**मुख्य विषयहरू**: एजेन्ट डिजाइन ढाँचाहरू • प्रणाली प्रॉम्प्ट इन्जिनियरिङ • ग्राउन्डिङ प्रविधिहरू • बहु-एजेन्ट प्रणालीहरू • उत्पादन परिनियोजन

**नमुना**: [बहु-एजेन्ट समन्वय](./samples/05/README.md) • [उन्नत बहु-एजेन्ट प्रणाली](./samples/09/README.md)

**अवधि**: ३–४ घण्टा | **स्तर**: उन्नत

---

### [६: Foundry Local — मोडेललाई उपकरणका रूपमा प्रयोग गर्ने](./06.ModelsAsTools.md)
**केन्द्रबिन्दु**: मोड्युलर AI समाधानहरू, उद्यम-स्तरीय विस्तार र उत्पादन ढाँचाहरू

**मुख्य विषयहरू**: उपकरणका रूपमा मोडेलहरू • उपकरणमै परिनियोजन • SDK/API एकीकरण • उद्यम संरचनाहरू • विस्तार रणनीतिहरू

**नमुना**: [मोडेललाई उपकरणका रूपमा प्रयोग गर्ने राउटर](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

**अवधि**: ३–४ घण्टा | **स्तर**: विशेषज्ञ

---

### [७: प्रत्यक्ष API एकीकरणका ढाँचाहरू](./samples/07/README.md)
**केन्द्रबिन्दु**: अधिकतम नियन्त्रणका लागि SDK निर्भरताविना शुद्ध REST API एकीकरण

**मुख्य विषयहरू**: HTTP क्लाइन्ट कार्यान्वयन • आफूअनुकूल प्रमाणीकरण • मोडेल स्वास्थ्य अनुगमन • स्ट्रिमिङ प्रतिक्रियाहरू • उत्पादन-स्तर त्रुटि व्यवस्थापन

**नमुना**: [प्रत्यक्ष API क्लाइन्ट](./samples/07/README.md)

**अवधि**: २–३ घण्टा | **स्तर**: मध्यम

---

### [८: Windows 11 को नेटिभ च्याट अनुप्रयोग](./samples/08/README.md)
**केन्द्रबिन्दु**: Foundry Local एकीकरणसहित आधुनिक नेटिभ च्याट अनुप्रयोगहरू निर्माण गर्ने

**मुख्य विषयहरू**: Electron विकास • Fluent Design System • नेटिभ Windows एकीकरण • वास्तविक-समय स्ट्रिमिङ • च्याट इन्टरफेस डिजाइन

**नमुना**: [Windows 11 च्याट अनुप्रयोग](./samples/08/README.md)

**अवधि**: ३–४ घण्टा | **स्तर**: उन्नत

---

### [९: उन्नत बहु-एजेन्ट समन्वय](./samples/09/README.md)
**केन्द्रबिन्दु**: जटिल एजेन्ट समन्वय, विशेष कार्य प्रत्यायोजन र सहयोगी AI कार्यप्रवाहहरू

**मुख्य विषयहरू**: बुद्धिमान एजेन्ट समन्वय • फङ्सन कलिङ ढाँचाहरू • एजेन्टहरूबीच सञ्चार • कार्यप्रवाह समन्वय • गुणस्तर सुनिश्चितता संयन्त्रहरू

**नमुना**: [उन्नत बहु-एजेन्ट प्रणाली](./samples/09/README.md)

**अवधि**: ४–५ घण्टा | **स्तर**: विशेषज्ञ

---

### [१०: उपकरण फ्रेमवर्कका रूपमा Foundry Local](./samples/10/README.md)
**केन्द्रबिन्दु**: विद्यमान अनुप्रयोग र फ्रेमवर्कमा Foundry Local एकीकृत गर्ने टुल-फर्स्ट संरचना

**मुख्य विषयहरू**: LangChain एकीकरण • Semantic Kernel फङ्सनहरू • REST API फ्रेमवर्कहरू • CLI उपकरणहरू • Jupyter एकीकरण • उत्पादन परिनियोजनका ढाँचाहरू

**नमुना**: [Foundry Tools Framework](./samples/10/README.md)

**अवधि**: ४–५ घण्टा | **स्तर**: विशेषज्ञ

## पूर्वापेक्षाहरू

Foundry Local ले पूर्वनिर्धारित रूपमा गतिशील पोर्ट तोक्छ। v2
SDK प्रयोग गर्ने Python नमुनाहरूले वैकल्पिक HTTP सेवा सुरु गर्छन् र त्यसको URL यहाँबाट पढ्छन् `manager.urls`; बाह्य
क्लाइन्टहरूलाई देखाइएको पोर्ट आवश्यक पर्न सक्छ `foundry server status`.

### प्रणाली आवश्यकताहरू
- **अपरेटिङ सिस्टम**: Windows 11 (22H2 वा पछिल्लो संस्करण)
- **मेमोरी**: 16GB RAM (ठूला मोडेलहरूका लागि 32GB सिफारिस गरिन्छ)
- **भण्डारण**: मोडेल क्यासिङका लागि 50GB खाली ठाउँ
- **हार्डवेयर**: NPU-सक्षम उपकरण सिफारिस गरिन्छ (Copilot+ PC), GPU वैकल्पिक
- **नेटवर्क**: मोडेलहरू पहिलोपटक डाउनलोड गर्न उच्च गतिको इन्टरनेट

### विकास वातावरण
- AI Toolkit एक्सटेन्सनसहित Visual Studio Code
- Python 3.11–3.13 र pip (साझा Module08 आवश्यकताहरूसँग मिल्दो)
- संस्करण नियन्त्रणका लागि Git
- PowerShell वा Command Prompt
- Azure CLI (क्लाउड एकीकरणका लागि वैकल्पिक)

### आवश्यक पूर्वज्ञान
- AI को आधारभूत बुझाइ/ML अवधारणाहरू
- कमाण्ड लाइनको सामान्य ज्ञान
- Python प्रोग्रामिङका आधारभूत कुरा
- REST API अवधारणाहरू
- प्रॉम्प्टिङ र मोडेल अनुमानको आधारभूत ज्ञान

## मोड्युलको समयरेखा

**खण्डहरूको अनुमानित कुल समय**: सबै दस खण्डको अनुमानित समय जोड्दा 28–38 घण्टा। धेरै खण्डमा उही नमुनाहरू पुनःप्रयोग गरिएकाले, यो योगले प्रत्येक अद्वितीय नमुना एकपटक पूरा गर्न लाग्ने समय जनाउँदैन।

| सत्र | केन्द्रित क्षेत्र | नमुनाहरू | समय | जटिलता |
|---------|------------|---------|------|------------|
|  1 | सेटअप र आधारभूत कुरा | 01, 02, 03 | २–३ घण्टा | सुरुआती |
|  2 | AI समाधानहरू | 04 | २–३ घण्टा | मध्यम |
|  3 | खुला स्रोत | 05 | २–३ घण्टा | मध्यम |
|  4 | उन्नत मोडेलहरू | 06 | ३–४ घण्टा | उन्नत |
|  5 | AI एजेन्टहरू | 05, 09 | ३–४ घण्टा | उन्नत |
|  6 | उद्यम उपकरणहरू | 06, 10 | ३–४ घण्टा | विशेषज्ञ |
|  7 | प्रत्यक्ष API एकीकरण | 07 | २–३ घण्टा | मध्यम |
|  8 | Windows 11 च्याट एप | 08 | ३–४ घण्टा | उन्नत |
|  9 | उन्नत बहु-एजेन्ट | 09 | ४–५ घण्टा | विशेषज्ञ |
| 10 | टुल्स फ्रेमवर्क | 10 | ४–५ घण्टा | विशेषज्ञ |

## मुख्य स्रोतहरू

**आधिकारिक दस्तावेजीकरण:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - स्रोत कोड र आधिकारिक नमुनाहरू
- [Azure AI Foundry दस्तावेजीकरण](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - पूर्ण सेटअप र प्रयोग निर्देशिका
- [Model Mondays शृङ्खला](https://aka.ms/model-mondays) - साप्ताहिक मोडेल विशेषताहरू र ट्युटोरियलहरू

**समुदाय र सहयोग:**
- [Foundry Local छलफलहरू](https://github.com/microsoft/Foundry-Local/discussions) - सामुदायिक प्रश्नोत्तर र सुविधा अनुरोधहरू
- [Microsoft AI Developer Community](https://techcommunity.microsoft.com/category/artificialintelligence) - नवीनतम समाचार र उत्कृष्ट अभ्यासहरू

## सिकाइका उपलब्धिहरू

यो मोड्युल पूरा गरेपछि तपाईं निम्न काम गर्न सक्षम हुनुहुनेछ:

### प्राविधिक दक्षता
- **परिनियोजन र व्यवस्थापन**: विकास तथा उत्पादन वातावरणमा Foundry Local स्थापना
- **मोडेलहरू एकीकृत गर्ने**: Microsoft, Hugging Face र सामुदायिक स्रोतका विविध मोडेल परिवारहरूसँग सहज रूपमा काम गर्ने
- **अनुप्रयोगहरू निर्माण गर्ने**: उन्नत सुविधा र अनुकूलनसहित उत्पादनका लागि तयार AI अनुप्रयोगहरू सिर्जना गर्ने
- **एजेन्टहरू विकास गर्ने**: ग्राउन्डिङ, तर्कशक्ति र उपकरण एकीकरणसहित परिष्कृत AI एजेन्टहरू कार्यान्वयन गर्ने

### रणनीतिक बुझाइ
- **संरचना सम्बन्धी निर्णयहरू**: स्थानीय र क्लाउड परिनियोजनमध्ये सोचविचार गरी छनोट गर्ने
- **कार्यसम्पादन अनुकूलन**: विभिन्न हार्डवेयर विन्यासहरूमा अनुमानको कार्यसम्पादन अनुकूलन गर्ने
- **उद्यम-स्तरीय विस्तार**: स्थानीय प्रोटोटाइपदेखि उद्यम परिनियोजनसम्म विस्तार गर्न सकिने अनुप्रयोगहरू डिजाइन गर्ने
- **गोपनीयता र सुरक्षा**: स्थानीय अनुमानसहित गोपनीयता सुरक्षित राख्ने AI समाधानहरू कार्यान्वयन गर्ने

### नवप्रवर्तन क्षमता
- **द्रुत प्रोटोटाइप निर्माण**: सबै १० नमुना ढाँचामा AI अनुप्रयोगका अवधारणाहरू छिटो निर्माण र परीक्षण गर्ने
- **समुदायसँग एकीकरण**: खुला स्रोतका मोडेलहरूको लाभ लिने र इकोसिस्टममा योगदान गर्ने
- **उन्नत ढाँचाहरू**: RAG, एजेन्ट र उपकरण एकीकरणसहित अत्याधुनिक AI ढाँचाहरू कार्यान्वयन गर्ने
- **फ्रेमवर्कमा दक्षता**: LangChain, Semantic Kernel, Chainlit र Electron सँग विशेषज्ञ-स्तरको एकीकरण
- **उत्पादन परिनियोजन**: स्थानीय प्रोटोटाइपदेखि उद्यम प्रणालीसम्म विस्तारयोग्य AI समाधानहरू परिनियोजन गर्ने
- **भविष्यका लागि तयार विकास**: उदीयमान AI प्रविधि र ढाँचाका लागि तयार अनुप्रयोगहरू निर्माण गर्ने

## सुरु गर्नुहोस्

1. **वातावरण सेटअप**: सिफारिस गरिएको हार्डवेयरसहित Windows 11 छ भनी सुनिश्चित गर्नुहोस् (पूर्वापेक्षाहरू हेर्नुहोस्)
2. **Foundry Local स्थापना गर्नुहोस्**: पूर्ण स्थापना र कन्फिगरेसनका लागि सत्र १ पछ्याउनुहोस्
3. **नमुना 01 चलाउनुहोस्**: सेटअप जाँच गर्न आधारभूत REST API एकीकरणबाट सुरु गर्नुहोस्
4. **नमुनाहरू क्रमशः पूरा गर्नुहोस्**: व्यापक दक्षता हासिल गर्न 01–10 नमुनाहरू पूरा गर्नुहोस्

## सफलताका मापदण्डहरू

सबै १० व्यापक नमुनामा आफ्नो प्रगति ट्र्याक गर्नुहोस्:

### आधार तह (नमुनाहरू 01–03)
- [ ] Foundry Local सफलतापूर्वक स्थापना र कन्फिगर गर्नुहोस्
- [ ] REST API एकीकरण पूरा गर्नुहोस् (नमुना 01)
- [ ] OpenAI SDK अनुकूलता कार्यान्वयन गर्नुहोस् (नमुना 02)
- [ ] मोडेल खोज तथा बेन्चमार्किङ गर्नुहोस् (नमुना 03)

### अनुप्रयोग तह (नमुनाहरू 04–06)
- [ ] कम्तीमा ४ फरक मोडेल परिवार परिनियोजन गरी चलाउनुहोस्
- [ ] कार्यात्मक RAG च्याट अनुप्रयोग निर्माण गर्नुहोस् (नमुना 04)
- [ ] बहु-एजेन्ट समन्वय प्रणाली सिर्जना गर्नुहोस् (नमुना 05)
- [ ] बुद्धिमान मोडेल राउटिङ कार्यान्वयन गर्नुहोस् (नमुना 06)

### उन्नत एकीकरण तह (नमुनाहरू 07–10)
- [ ] उत्पादनका लागि तयार API क्लाइन्ट निर्माण गर्नुहोस् (नमुना 07)
- [ ] Windows 11 को नेटिभ च्याट अनुप्रयोग विकास गर्नुहोस् (नमुना 08)
- [ ] उन्नत बहु-एजेन्ट प्रणाली कार्यान्वयन गर्नुहोस् (नमुना 09)
- [ ] व्यापक टुल्स फ्रेमवर्क सिर्जना गर्नुहोस् (नमुना 10)

### दक्षताका सूचकहरू
- [ ] सबै १० नमुना त्रुटिविना सफलतापूर्वक चलाउनुहोस्
- [ ] विशिष्ट प्रयोगका लागि कम्तीमा ३ नमुना अनुकूलित गर्नुहोस्
- [ ] उत्पादन-जस्ता वातावरणमा २ वा बढी नमुना परिनियोजन गर्नुहोस्
- [ ] नमुना कोडमा सुधार वा विस्तार योगदान गर्नुहोस्
- [ ] व्यक्तिगत परियोजनाहरूमा Foundry Local का ढाँचाहरू एकीकृत गर्नुहोस्/व्यावसायिक परियोजनाहरू

## छिटो सुरुवात निर्देशिका — सबै १० नमुना

### वातावरण सेटअप (सबै नमुनाका लागि आवश्यक)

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

### मूल आधारका नमुनाहरू (01-06)

**नमुना 01: REST Chat छिटो सुरुवात**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**नमुना 02: OpenAI SDK एकीकरण**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**नमुना 03: मोडेल खोज तथा बेन्चमार्किङ**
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

**नमुना 05: बहु-एजेन्ट समन्वय**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**नमुना 06: मोडेललाई उपकरणका रूपमा प्रयोग गर्ने राउटर**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### उन्नत एकीकरणका नमुनाहरू (07-10)

**नमुना 07: प्रत्यक्ष API क्लाइन्ट**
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

**नमुना 08: Windows 11 च्याट अनुप्रयोग**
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

**नमुना 09: उन्नत बहु-एजेन्ट प्रणाली**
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

### सामान्य समस्याहरूको समाधान

**Foundry Local जडान त्रुटिहरू**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**मोडेल लोड गर्ने समस्याहरू**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**निर्भरता सम्बन्धी समस्याहरू**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## सारांश

यो मोड्युलले एज AI विकासको अत्याधुनिक पक्षलाई प्रतिनिधित्व गर्छ र Microsoft का उद्यम-स्तरका उपकरणहरूलाई खुला-स्रोत इकोसिस्टमको लचकता र नवीनतासँग जोड्छ। सबै 10 वटा विस्तृत नमुनाहरूबाट Foundry Local मा दक्षता हासिल गरेर, तपाईं AI अनुप्रयोग विकासको अग्रपङ्क्तिमा रहनुहुनेछ।

**पूर्ण सिकाइ मार्ग:**
- **आधारभूत** (नमूनाहरू 01-03): API एकीकरण र मोडेल व्यवस्थापन
- **अनुप्रयोगहरू** (नमूनाहरू 04-06): RAG, एजेन्टहरू र बुद्धिमान राउटिङ 
- **उन्नत** (नमूनाहरू 07-10): उत्पादन फ्रेमवर्कहरू र उद्यम एकीकरण

Azure OpenAI एकीकरणका लागि (सत्र 2), आवश्यक वातावरणीय चरहरू र API संस्करण सेटिङहरूका लागि व्यक्तिगत नमुनाका README फाइलहरू हेर्नुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->