# शुरुआतीहरूका लागि EdgeAI 


![पाठ्यक्रमको आवरण छवि](../../translated_images/ne/cover.eb18d1b9605d754b.webp)

[![GitHub का योगदानकर्ताहरू](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHub का समस्याहरू](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHub पुल अनुरोधहरू](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![पुल अनुरोधहरू स्वागतयोग्य छन्](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub फोर्कहरू](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

यी स्रोतहरू प्रयोग गर्न सुरु गर्न निम्न चरणहरू पालना गर्नुहोस्:

1. **रिपोजिटरी फोर्क गर्नुहोस्**: क्लिक गर्नुहोस् [![GitHub फोर्कहरू](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **रिपोजिटरी क्लोन गर्नुहोस्**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Azure AI Foundry Discord मा सामेल हुनुहोस् र विज्ञहरू तथा अन्य विकासकर्ताहरूसँग भेट्नुहोस्**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 बहुभाषिक समर्थन

#### अनुवादहरू व्यवस्थापन गर्ने [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बङ्गाली](../bn/README.md) | [बुल्गेरियाली](../bg/README.md) | [बर्मेली (म्यान्मार)](../my/README.md) | [चिनियाँ (सरलीकृत)](../zh-CN/README.md) | [चिनियाँ (परम्परागत, हङकङ)](../zh-HK/README.md) | [चिनियाँ (परम्परागत, मकाउ)](../zh-MO/README.md) | [चिनियाँ (परम्परागत, ताइवान)](../zh-TW/README.md) | [क्रोएसियाली](../hr/README.md) | [चेक](../cs/README.md) | [डेनिस](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियाली](../et/README.md) | [फिनिस](../fi/README.md) | [फ्रान्सेली](../fr/README.md) | [जर्मन](../de/README.md) | [ग्रीक](../el/README.md) | [हिब्रु](../he/README.md) | [हिन्दी](../hi/README.md) | [हङ्गेरियाली](../hu/README.md) | [इन्डोनेसियाली](../id/README.md) | [इटालियन](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाली](../ko/README.md) | [लिथुआनियाली](../lt/README.md) | [मलय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](./README.md) | [नाइजेरियाली पिजिन](../pcm/README.md) | [नर्वेजियाली](../no/README.md) | [फारसी (फारसी)](../fa/README.md) | [पोलिस](../pl/README.md) | [पोर्तुगाली (ब्राजिल)](../pt-BR/README.md) | [पोर्तुगाली (पोर्चुगल)](../pt-PT/README.md) | [पञ्जाबी (गुरमुखी)](../pa/README.md) | [रोमानियाली](../ro/README.md) | [रुसी](../ru/README.md) | [सर्बियाली (सिरिलिक)](../sr/README.md) | [स्लोभाक](../sk/README.md) | [स्लोभेनियाली](../sl/README.md) | [स्पेनी](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्विडिस](../sv/README.md) | [टागालोग (फिलिपिनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [टर्की](../tr/README.md) | [युक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [भियतनामी](../vi/README.md)

> **स्थानीय रूपमा क्लोन गर्न चाहनुहुन्छ??**
>
> यो रिपोजिटरीमा ५० भन्दा बढी भाषाका अनुवादहरू समावेश छन्, जसले डाउनलोडको आकार उल्लेखनीय रूपमा बढाउँछ। अनुवादहरूबिना क्लोन गर्न sparse checkout प्रयोग गर्नुहोस्:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> यसले पाठ्यक्रम पूरा गर्न आवश्यक सबै कुरा धेरै छिटो डाउनलोडसहित उपलब्ध गराउँछ।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**थप अनुवाद भाषाहरू चाहनुहुन्छ भने, समर्थित भाषाहरूको सूची [यहाँ](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## परिचय

स्वागत छ **शुरुआतीहरूका लागि EdgeAI** — एज आर्टिफिसियल इन्टेलिजेन्सको रूपान्तरणकारी संसारमा तपाईंको व्यापक यात्रामा। यो पाठ्यक्रमले शक्तिशाली AI क्षमताहरू र एज उपकरणहरूमा व्यावहारिक, वास्तविक-विश्व परिनियोजनबीचको दूरी कम गर्छ, जसले डेटा उत्पन्न हुने र निर्णय गर्नुपर्ने स्थानमै AI को सम्भावनालाई उपयोग गर्न तपाईंलाई सक्षम बनाउँछ।

### तपाईंले के सिक्नुहुनेछ

यो पाठ्यक्रमले तपाईंलाई आधारभूत अवधारणादेखि उत्पादनमा प्रयोग गर्न तयार कार्यान्वयनसम्म लैजान्छ र निम्न विषयहरू समेट्छ:
- **साना भाषा मोडेलहरू (SLM हरू)** एज परिनियोजनका लागि अनुकूलित
- **हार्डवेयरअनुसारको अनुकूलन** विभिन्न प्लेटफर्महरूमा
- **वास्तविक-समय अनुमान** गोपनीयता-संरक्षण क्षमतासहित
- **उत्पादन परिनियोजन** उद्यम अनुप्रयोगहरूका लागि रणनीतिहरू

### EdgeAI किन महत्त्वपूर्ण छ

एज AI ले आधुनिक समयका महत्त्वपूर्ण चुनौतीहरू समाधान गर्ने नयाँ दृष्टिकोण प्रस्तुत गर्छ:
- **गोपनीयता र सुरक्षा**: संवेदनशील डेटा क्लाउडमा नपठाई स्थानीय रूपमा प्रशोधन गर्नुहोस्
- **वास्तविक-समय कार्यसम्पादन**: समय-संवेदनशील अनुप्रयोगहरूमा नेटवर्क ढिलाइ हटाउनुहोस्
- **लागत-दक्षता**: ब्यान्डविथ र क्लाउड कम्प्युटिङ खर्च घटाउनुहोस्
- **लचिलो सञ्चालन**: नेटवर्क अवरुद्ध हुँदा पनि कार्यक्षमता कायम राख्नुहोस्
- **नियामक अनुपालन**: डेटा सार्वभौमिकतासम्बन्धी आवश्यकताहरू पूरा गर्नुहोस्

### एज AI

एज AI भनेको अनुमानका लागि क्लाउड स्रोतमा निर्भर नभई, डेटा उत्पन्न हुने स्थाननजिकै हार्डवेयरमा AI एल्गोरिदम र भाषा मोडेलहरू स्थानीय रूपमा चलाउनु हो। यसले ढिलाइ घटाउँछ, गोपनीयता बढाउँछ र वास्तविक-समय निर्णय गर्न सक्षम बनाउँछ।

### मुख्य सिद्धान्तहरू:
- **उपकरणमै अनुमान**: AI मोडेलहरू एज उपकरणहरूमा चल्छन् (फोन, राउटर, माइक्रोकन्ट्रोलर, औद्योगिक PC)
- **अफलाइन क्षमता**: इन्टरनेटसँग निरन्तर जडान नभए पनि काम गर्छ
- **कम ढिलाइ**: वास्तविक-समय प्रणालीका लागि उपयुक्त तत्काल प्रतिक्रिया
- **डेटा सार्वभौमिकता**: संवेदनशील डेटा स्थानीय राखेर सुरक्षा र अनुपालन सुधार्छ

### साना भाषा मोडेलहरू (SLM हरू)

Phi-4, Mistral-7B र Gemma जस्ता SLM हरू ठूला LLM का अनुकूलित संस्करण हुन्—तलका आवश्यकताका लागि प्रशिक्षित वा डिस्टिल गरिएका:
- **कम मेमोरी प्रयोग**: एज उपकरणको सीमित मेमोरीको प्रभावकारी उपयोग
- **कम कम्प्युटिङ आवश्यकता**: CPU र एज GPU कार्यसम्पादनका लागि अनुकूलित
- **छिटो सुरु हुने समय**: प्रतिक्रियाशील अनुप्रयोगका लागि द्रुत प्रारम्भिक सेटअप

यीले निम्नका सीमितताहरू पूरा गर्दै शक्तिशाली NLP क्षमताहरू उपलब्ध गराउँछन्:
- **इम्बेडेड प्रणालीहरू**: IoT उपकरणहरू र औद्योगिक नियन्त्रकहरू
- **मोबाइल उपकरणहरू**: अफलाइन क्षमता भएका स्मार्टफोन र ट्याब्लेटहरू
- **IoT उपकरणहरू**: सीमित स्रोत भएका सेन्सर र स्मार्ट उपकरणहरू
- **एज सर्भरहरू**: सीमित GPU स्रोत भएका स्थानीय प्रशोधन एकाइहरू
- **व्यक्तिगत कम्प्युटरहरू**: डेस्कटप र ल्यापटप परिनियोजनका अवस्थाहरू

## पाठ्यक्रमका मोड्युल र नेभिगेसन

| मोड्युल | विषय | मुख्य क्षेत्र | मुख्य सामग्री | स्तर | अवधि |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [EdgeAI को परिचय](./introduction.md) | आधार र सन्दर्भ | EdgeAI को अवलोकन • उद्योगमा प्रयोग • SLM परिचय • सिकाइका उद्देश्य | सुरुआती | १–२ घण्टा |
| [📚 01](../../Module01) | [EdgeAI का आधारभूत कुरा](./Module01/README.md) | क्लाउड र एज AI को तुलना | EdgeAI का आधारभूत कुरा • वास्तविक संसारका केस स्टडी • कार्यान्वयन मार्गदर्शिका • एज परिनियोजन | सुरुआती | ३–४ घण्टा |
| [🧠 02](../../Module02) | [SLM मोडेलका आधारहरू](./Module02/README.md) | मोडेल परिवार र संरचना | Phi परिवार • Qwen परिवार • Gemma परिवार • BitNET • μModel • Phi-Silica | सुरुआती | ४–५ घण्टा |
| [🚀 03](../../Module03) | [SLM परिनियोजन अभ्यास](./Module03/README.md) | स्थानीय र क्लाउड परिनियोजन | उन्नत सिकाइ • स्थानीय वातावरण • क्लाउड परिनियोजन | मध्यम | ४–५ घण्टा |
| [⚙️ 04](../../Module04) | [मोडेल अनुकूलन टुलकिट](./Module04/README.md) | बहु-प्लेटफर्म अनुकूलन | परिचय • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • कार्यप्रवाह संश्लेषण | मध्यम | ५–६ घण्टा |
| [🔧 05](../../Module05) | [उत्पादनमा SLMOps](./Module05/README.md) | उत्पादन सञ्चालन | SLMOps परिचय • मोडेल डिस्टिलेसन • फाइन-ट्युनिङ • उत्पादन परिनियोजन | उन्नत | ५–६ घण्टा |
| [🤖 06](../../Module06) | [AI एजेन्ट र फङ्सन कलिङ](./Module06/README.md) | एजेन्ट फ्रेमवर्क र MCP | एजेन्ट परिचय • फङ्सन कलिङ • Model Context Protocol | उन्नत | ४–५ घण्टा |
| [💻 07](../../Module07) | [प्लेटफर्म कार्यान्वयन](./Module07/README.md) | बहु-प्लेटफर्म नमुनाहरू | AI Toolkit • Foundry Local • Windows विकास | उन्नत | ३–४ घण्टा |
| [🏭 08](../../Module08) | [Foundry Local टुलकिट](./Module08/README.md) | उत्पादनका लागि तयार नमुनाहरू | नमुना अनुप्रयोगहरू (तलका विवरण हेर्नुहोस्) | विज्ञ | फरक हुन्छ; खण्डका अनुमानहरू हेर्नुहोस् |

### 🏭 **मोड्युल ०८: नमुना अनुप्रयोगहरू**

- [०१: REST Chat द्रुत सुरुआत](./Module08/samples/01/README.md)
- [०२: OpenAI SDK एकीकरण](./Module08/samples/02/README.md)
- [०३: मोडेल खोज र बेन्चमार्किङ](./Module08/samples/03/README.md)
- [०४: Chainlit RAG अनुप्रयोग](./Module08/samples/04/README.md)
- [०५: बहु-एजेन्ट संयोजन](./Module08/samples/05/README.md)
- [०६: Models-as-Tools राउटर](./Module08/samples/06/README.md)
- [०७: प्रत्यक्ष API क्लाइन्ट](./Module08/samples/07/README.md)
- [०८: Windows 11 च्याट एप](./Module08/samples/08/README.md)
- [०९: उन्नत बहु-एजेन्ट प्रणाली](./Module08/samples/09/README.md)
- [१०: Foundry Tools फ्रेमवर्क](./Module08/samples/10/README.md)

### 🎓 **कार्यशाला: प्रयोगात्मक सिकाइ मार्ग**

उत्पादनमा प्रयोग गर्न तयार कार्यान्वयनसहितका व्यापक प्रयोगात्मक कार्यशाला सामग्रीहरू:

- **[कार्यशाला मार्गदर्शिका](./Workshop/Readme.md)** - पूरा सिकाइ उद्देश्यहरू, उपलब्धिहरू र स्रोत नेभिगेसन
- **Python नमुनाहरू** (६ सत्र) - उत्कृष्ट अभ्यास, त्रुटि व्यवस्थापन र विस्तृत दस्तावेजीकरणसहित अद्यावधिक
- **Jupyter नोटबुकहरू** (८ अन्तरक्रियात्मक) - बेन्चमार्क र कार्यसम्पादन अनुगमनसहितका चरणबद्ध ट्युटोरियलहरू
- **सत्र मार्गदर्शिकाहरू** - प्रत्येक कार्यशाला सत्रका लागि विस्तृत Markdown मार्गदर्शिकाहरू
- **प्रमाणीकरण उपकरणहरू** - कोडको गुणस्तर जाँच्न र स्मोक टेस्ट चलाउनका स्क्रिप्टहरू

**तपाईंले के बनाउनुहुनेछ:**
- स्ट्रिमिङ समर्थन भएका स्थानीय AI च्याट अनुप्रयोगहरू
- गुणस्तर मूल्याङ्कनसहितका RAG पाइपलाइनहरू (RAGAS)
- बहु-मोडेल बेन्चमार्किङ र तुलना उपकरणहरू
- बहु-एजेन्ट संयोजन प्रणालीहरू
- कार्यमा आधारित छनोटसहितको बुद्धिमान मोडेल राउटिङ

### 🎙️ **एजेन्टिकका लागि कार्यशाला: प्रयोगात्मक अभ्यास - AI पोडकास्ट स्टुडियो**

सुरुदेखि AI-सञ्चालित पोडकास्ट उत्पादन पाइपलाइन बनाउनुहोस्! यो आकर्षक कार्यशालाले तपाईंलाई विचारहरूलाई व्यावसायिक पोडकास्ट एपिसोडमा रूपान्तरण गर्ने पूर्ण बहु-एजेन्ट प्रणाली बनाउन सिकाउँछ।

**[🎬 AI पोडकास्ट स्टुडियो कार्यशाला सुरु गर्नुहोस्](./WorkshopForAgentic/README.md)**

**तपाईंको लक्ष्य**: “Future Bytes” सुरु गर्नुहोस् — तपाईं आफैँले बनाउने AI एजेन्टहरूद्वारा पूर्ण रूपमा सञ्चालित प्रविधिसम्बन्धी पोडकास्ट। क्लाउडमा निर्भरता छैन, API खर्च छैन — सबै कुरा तपाईंको कम्प्युटरमा स्थानीय रूपमा चल्छ।

**यसलाई विशेष बनाउने कुरा:**
- **🤖 वास्तविक बहु-एजेन्ट संयोजन** - अनुसन्धान गर्ने, लेख्ने र अडियो उत्पादन गर्ने विशेषज्ञ AI एजेन्टहरू बनाउनुहोस्
- **🎯 पूर्ण उत्पादन पाइपलाइन** - विषय छनोटदेखि अन्तिम पोडकास्ट अडियो आउटपुटसम्म
- **💻 १००% स्थानीय परिनियोजन** - Ollama र स्थानीय मोडेलहरू प्रयोग गर्छ (Qwen-3-8B) पूर्ण गोपनीयता र नियन्त्रणका लागि
- **🎤 पाठबाट वाणीमा रूपान्तरणको एकीकरण** - स्क्रिप्टहरूलाई स्वाभाविक सुनिने बहुवक्ता संवादमा रूपान्तरण गर्नुहोस्
- **✋ मानव-सहभागितासहितका कार्यप्रवाहहरू** - स्वचालन कायम राख्दै गुणस्तर सुनिश्चित गर्न स्वीकृति चरणहरू

**तीन अङ्कको सिकाइ यात्रा:**

| अङ्क | केन्द्रबिन्दु | मुख्य सीपहरू | अवधि |
|-----|-------|------------|----------|
| **[अङ्क १: आफ्ना AI सहायकहरूलाई भेट्नुहोस्](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | आफ्नो पहिलो AI एजेन्ट बनाउनुहोस् | उपकरण एकीकरण • वेब खोज • समस्या समाधान • एजेन्टिक तर्कशक्ति | २–३ घण्टा |
| **[अङ्क २: आफ्नो उत्पादन टोली तयार गर्नुहोस्](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | धेरै एजेन्टहरूलाई समन्वय गर्नुहोस् | टोली समन्वय • स्वीकृति कार्यप्रवाह • DevUI इन्टरफेस • मानव निगरानी | ३–४ घण्टा |
| **[अङ्क ३: आफ्नो पोडकास्टलाई जीवन्त बनाउनुहोस्](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | पोडकास्ट अडियो तयार गर्नुहोस् | पाठबाट वाणी • बहुवक्ता संश्लेषण • लामो अडियो • पूर्ण स्वचालन | २–३ घण्टा |

**प्रयोग गरिएका प्रविधिहरू:**
- **Microsoft Agent Framework** - बहु-एजेन्ट समन्वय र संयोजन
- **Ollama** - स्थानीय AI मोडेल रनटाइम (क्लाउड आवश्यक पर्दैन)
- **Qwen-3-8B** - एजेन्टिक कार्यहरूका लागि अनुकूलित खुला-स्रोत भाषा मोडेल
- **पाठबाट वाणी API हरू** - पोडकास्ट निर्माणका लागि स्वाभाविक आवाज संश्लेषण

**हार्डवेयर समर्थन:**
- ✅ **CPU मोड** - कुनै पनि आधुनिक कम्प्युटरमा काम गर्छ (८ GB वा बढी RAM सिफारिस गरिन्छ)
- 🚀 **GPU तीव्रकरण** - NVIDIA सँग अनुमान प्रक्रिया उल्लेख्य रूपमा छिटो/AMD GPU हरू
- ⚡ **NPU समर्थन** - नयाँ पुस्ताको न्युरल प्रोसेसिङ युनिट तीव्रकरण

**यीका लागि उपयुक्त:**
- बहु-एजेन्ट AI प्रणाली सिकिरहेका विकासकर्ताहरू
- AI स्वचालन र कार्यप्रवाहमा रुचि राख्ने जोकोही
- AI-सहायता प्राप्त उत्पादनमा खोज गरिरहेका सामग्री सिर्जनाकर्ताहरू
- व्यावहारिक AI समन्वय ढाँचाहरू अध्ययन गरिरहेका विद्यार्थीहरू

**निर्माण सुरु गर्नुहोस्**: [🎙️ AI Podcast Studio Workshop →](./WorkshopForAgentic/README.md)

### 📊 **सिकाइ मार्गको सारांश**
- **सुरुआती मार्ग**: मोड्युल ०१–०२, Edge AI का आधारभूत कुरा र SLM मोडेल परिवारहरू समेटिएका
- **मध्यम स्तरको मार्ग**: मोड्युल ०३–०४, स्थानीय र क्लाउड परिनियोजन तथा मोडेल अनुकूलन समेटिएका
- **उन्नत मार्ग**: मोड्युल ०५–०७, SLMOps, AI एजेन्टहरू र प्लेटफर्म कार्यान्वयन समेटिएका
- **विशेषज्ञ मार्ग**: मोड्युल ०८, Foundry Local का दस नमुनासहित

## तपाईंले के बनाउनुहुनेछ

### 🎯 मुख्य दक्षताहरू
- **Edge AI संरचना**: क्लाउड एकीकरणसहित स्थानीयतालाई प्राथमिकता दिने AI प्रणालीहरू डिजाइन गर्नुहोस्
- **मोडेल अनुकूलन**: एज परिनियोजनका लागि मोडेलहरूलाई क्वान्टाइज र सङ्कुचन गर्नुहोस्, त्यसपछि लक्षित उपकरणमा गुणस्तर र कार्यसम्पादन मापन गर्नुहोस्
- **बहु-प्लेटफर्म परिनियोजन**: Windows, मोबाइल, एम्बेडेड र क्लाउड–एज हाइब्रिड प्रणालीहरू
- **उत्पादन सञ्चालन**: उत्पादनमा Edge AI को निगरानी, विस्तार र मर्मतसम्भार

### 🏗️ व्यावहारिक परियोजनाहरू
- **Foundry Local च्याट एपहरू**: मोडेल परिवर्तन गर्न मिल्ने Windows 11 को नेटिभ एप्लिकेसन
- **बहु-एजेन्ट प्रणालीहरू**: जटिल कार्यप्रवाहका लागि विशेषज्ञ एजेन्टहरूसहितको संयोजक  
- **RAG एप्लिकेसनहरू**: भेक्टर खोजसहित स्थानीय कागजात प्रशोधन
- **मोडेल राउटरहरू**: कार्य विश्लेषणका आधारमा मोडेलहरूबीच बुद्धिमत्तापूर्ण चयन
- **API फ्रेमवर्कहरू**: स्ट्रिमिङ र स्वास्थ्य निगरानीसहित उत्पादनका लागि तयार क्लाइन्टहरू
- **क्रस-प्लेटफर्म उपकरणहरू**: LangChain/Semantic Kernel एकीकरण ढाँचाहरू

### 🏢 उद्योगमा प्रयोगहरू
**उत्पादन** • **स्वास्थ्य सेवा** • **स्वायत्त सवारी साधनहरू** • **स्मार्ट सहरहरू** • **मोबाइल एपहरू**

## द्रुत सुरुवात

**सिफारिस गरिएको सिकाइ मार्ग** (समय तपाईंले रोज्ने मोड्युल, नमुना र अभ्यासहरूमा निर्भर हुन्छ):

0. **📖 परिचय** ([Introduction.md](./introduction.md)): EdgeAI को आधार • उद्योग सन्दर्भ • सिकाइ रूपरेखा
1. **📚 आधारभूत कुरा** (मोड्युल ०१–०२): EdgeAI का अवधारणा • SLM मोडेल परिवारहरू
2. **⚙अनुकूलन** (मोड्युल ०३–०४): परिनियोजन • क्वान्टाइजेसन फ्रेमवर्कहरू  
3. **🚀 उत्पादन** (मोड्युल ०५–०६): SLMOps • AI एजेन्टहरू • फङ्सन कलिङ
4. **💻 कार्यान्वयन** (मोड्युल ०७–०८): प्लेटफर्म नमुनाहरू • Foundry Local टुलकिट

प्रत्येक मोड्युलमा सिद्धान्त, व्यावहारिक अभ्यास र उत्पादनका लागि तयार कोड नमुनाहरू समावेश छन्।

## करियरमा प्रभाव

**प्राविधिक भूमिकाहरू**: EdgeAI समाधान आर्किटेक्ट • ML इन्जिनियर (Edge) • IoT AI विकासकर्ता • मोबाइल AI विकासकर्ता

**उद्योग क्षेत्रहरू**: उत्पादन ४.० • स्वास्थ्य प्रविधि • स्वायत्त प्रणालीहरू • FinTech • उपभोक्ता इलेक्ट्रोनिक्स

**पोर्टफोलियो परियोजनाहरू**: बहु-एजेन्ट प्रणालीहरू • उत्पादनका लागि तयार RAG एपहरू • क्रस-प्लेटफर्म परिनियोजन • कार्यसम्पादन अनुकूलन

## रिपोजिटरी संरचना

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## पाठ्यक्रमका विशेषताहरू

✅ **क्रमिक सिकाइ**: सिद्धान्त → अभ्यास → उत्पादनमा परिनियोजन  
✅ **वास्तविक केस अध्ययनहरू**: Microsoft, Japan Airlines, उद्यम-स्तरीय कार्यान्वयनहरू  
✅ **व्यावहारिक नमुनाहरू**: १० वटा Foundry Local नमुना, Workshop का ६ वटा Python सत्र र ८ वटा नोटबुक
✅ **कार्यसम्पादनमा केन्द्रित**: आफ्नो लक्षित उपकरणमा मोडेलको गुणस्तर, विलम्बता र स्रोतको उपयोग मापन गर्नुहोस्
✅ **बहु-प्लेटफर्म**: Windows, मोबाइल, एम्बेडेड, क्लाउड–एज हाइब्रिड  
✅ **उत्पादनका लागि तयार**: निगरानी, विस्तार, सुरक्षा, अनुपालन फ्रेमवर्कहरू

📖 **[अध्ययन मार्गदर्शिका उपलब्ध](STUDY_GUIDE.md)**: संरचित सिकाइ मार्ग र स्व-मूल्याङ्कन उपकरणहरू; आफ्नो उपलब्ध समयअनुसार गतिविधिहरू छान्नुहोस्।

---

**EdgeAI ले AI परिनियोजनको भविष्य प्रतिनिधित्व गर्छ**: स्थानीयतालाई प्राथमिकता दिने, गोपनीयता सुरक्षित गर्ने र प्रभावकारी। बौद्धिक एप्लिकेसनको अर्को पुस्ता निर्माण गर्न यी सीपहरूमा निपुण हुनुहोस्।

## अन्य पाठ्यक्रमहरू

हाम्रो टोलीले अन्य पाठ्यक्रमहरू पनि तयार गर्छ! हेर्नुहोस्:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![सुरुआतीहरूका लागि LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![सुरुआतीहरूका लागि LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![सुरुआतीहरूका लागि LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / एजेन्टहरू
[![सुरुआतीहरूका लागि AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि AI एजेन्टहरू](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### जेनेरेटिभ AI शृङ्खला
[![सुरुआतीहरूका लागि जेनेरेटिभ AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![जेनेरेटिभ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![जेनेरेटिभ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![जेनेरेटिभ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### मुख्य सिकाइ
[![सुरुआतीहरूका लागि ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि डेटा विज्ञान](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि साइबर सुरक्षा](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![सुरुआतीहरूका लागि वेब विकास](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि XR विकास](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot शृङ्खला
[![AI जोडी प्रोग्रामिङका लागि Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C का लागि Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## सहायता प्राप्त गर्ने

यदि तपाईं अड्किनुभयो वा AI एपहरू बनाउनेबारे कुनै प्रश्न छ भने, यहाँ सहभागी हुनुहोस्:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

उत्पादनबारे प्रतिक्रिया दिन वा निर्माण गर्दा देखिएका त्रुटिहरू जानकारी गराउन यहाँ जानुहोस्:

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->