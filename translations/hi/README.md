# शुरुआती लोगों के लिए EdgeAI 


![कोर्स कवर छवि](../../translated_images/hi/cover.eb18d1b9605d754b.webp)

[![GitHub योगदानकर्ता](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHub समस्याएँ](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHub पुल अनुरोध](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![पुल अनुरोधों का स्वागत है](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub फ़ोर्क](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

इन संसाधनों का उपयोग शुरू करने के लिए ये चरण अपनाएँ:

1. **रिपॉज़िटरी फ़ोर्क करें**: क्लिक करें [![GitHub फ़ोर्क](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **रिपॉज़िटरी क्लोन करें**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Azure AI Foundry Discord से जुड़ें और विशेषज्ञों व साथी डेवलपरों से मिलें**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 बहुभाषी समर्थन

#### अनुवादों का रखरखाव करता है [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बुल्गारियाई](../bg/README.md) | [बर्मी (म्यांमार)](../my/README.md) | [चीनी (सरलीकृत)](../zh-CN/README.md) | [चीनी (पारंपरिक, हांगकांग)](../zh-HK/README.md) | [चीनी (पारंपरिक, मकाऊ)](../zh-MO/README.md) | [चीनी (पारंपरिक, ताइवान)](../zh-TW/README.md) | [क्रोएशियाई](../hr/README.md) | [चेक](../cs/README.md) | [डेनिश](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियाई](../et/README.md) | [फ़िनिश](../fi/README.md) | [फ़्रेंच](../fr/README.md) | [जर्मन](../de/README.md) | [यूनानी](../el/README.md) | [हिब्रू](../he/README.md) | [हिंदी](./README.md) | [हंगेरियाई](../hu/README.md) | [इंडोनेशियाई](../id/README.md) | [इतालवी](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड़](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाई](../ko/README.md) | [लिथुआनियाई](../lt/README.md) | [मलय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](../ne/README.md) | [नाइजीरियाई पिजिन](../pcm/README.md) | [नॉर्वेजियाई](../no/README.md) | [फ़ारसी (फ़ारसी)](../fa/README.md) | [पोलिश](../pl/README.md) | [पुर्तगाली (ब्राज़ील)](../pt-BR/README.md) | [पुर्तगाली (पुर्तगाल)](../pt-PT/README.md) | [पंजाबी (गुरमुखी)](../pa/README.md) | [रोमानियाई](../ro/README.md) | [रूसी](../ru/README.md) | [सर्बियाई (सिरिलिक)](../sr/README.md) | [स्लोवाक](../sk/README.md) | [स्लोवेनियाई](../sl/README.md) | [स्पैनिश](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्वीडिश](../sv/README.md) | [तागालोग (फ़िलिपिनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [तुर्की](../tr/README.md) | [यूक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [वियतनामी](../vi/README.md)

> **स्थानीय रूप से क्लोन करना पसंद है??**
>
> इस रिपॉज़िटरी में 50 से अधिक भाषाओं के अनुवाद शामिल हैं, जिससे डाउनलोड का आकार काफ़ी बढ़ जाता है। अनुवादों के बिना क्लोन करने के लिए sparse checkout का उपयोग करें:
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
> इससे आपको कोर्स पूरा करने के लिए ज़रूरी सब कुछ बहुत तेज़ डाउनलोड के साथ मिल जाता है।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**यदि आप अतिरिक्त अनुवाद चाहते हैं, तो समर्थित भाषाएँ सूचीबद्ध हैं [यहाँ](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## परिचय

स्वागत है **शुरुआती लोगों के लिए EdgeAI** – एज आर्टिफ़िशियल इंटेलिजेंस की परिवर्तनकारी दुनिया में आपकी व्यापक यात्रा। यह कोर्स AI की शक्तिशाली क्षमताओं और एज डिवाइसों पर व्यावहारिक, वास्तविक दुनिया में उसकी तैनाती के बीच की दूरी को पाटता है। इससे आप AI की क्षमता का उपयोग सीधे वहीं कर सकते हैं जहाँ डेटा उत्पन्न होता है और निर्णय लेने होते हैं।

### आप क्या सीखेंगे

यह कोर्स आपको मूलभूत अवधारणाओं से लेकर उत्पादन के लिए तैयार कार्यान्वयनों तक ले जाता है और इसमें शामिल हैं:
- **छोटे भाषा मॉडल (SLM)** एज पर तैनाती के लिए अनुकूलित
- **हार्डवेयर-जागरूक अनुकूलन** विभिन्न प्लेटफ़ॉर्मों पर
- **रीयल-टाइम अनुमान** गोपनीयता-संरक्षण क्षमताओं के साथ
- **उत्पादन में तैनाती** एंटरप्राइज़ अनुप्रयोगों के लिए रणनीतियाँ

### EdgeAI क्यों मायने रखता है

एज AI एक प्रतिमान बदलाव है, जो आज की महत्वपूर्ण चुनौतियों का समाधान करता है:
- **गोपनीयता और सुरक्षा**: संवेदनशील डेटा को क्लाउड में उजागर किए बिना स्थानीय रूप से संसाधित करें
- **रीयल-टाइम प्रदर्शन**: समय-संवेदी अनुप्रयोगों में नेटवर्क विलंबता समाप्त करें
- **लागत दक्षता**: बैंडविड्थ और क्लाउड कंप्यूटिंग के खर्च घटाएँ
- **लचीला संचालन**: नेटवर्क बंद होने पर भी कार्यक्षमता बनाए रखें
- **नियामक अनुपालन**: डेटा संप्रभुता की आवश्यकताओं को पूरा करें

### एज AI

एज AI का अर्थ है AI एल्गोरिदम और भाषा मॉडल को उस हार्डवेयर पर स्थानीय रूप से चलाना जहाँ डेटा उत्पन्न होता है, उसके निकट, और अनुमान के लिए क्लाउड संसाधनों पर निर्भर हुए बिना। इससे विलंबता घटती है, गोपनीयता बेहतर होती है और रीयल-टाइम निर्णय लेना संभव होता है।

### मुख्य सिद्धांत:
- **डिवाइस पर अनुमान**: AI मॉडल एज डिवाइसों पर चलते हैं (फ़ोन, राउटर, माइक्रोकंट्रोलर, औद्योगिक PC)
- **ऑफ़लाइन क्षमता**: लगातार इंटरनेट कनेक्शन के बिना काम करता है
- **कम विलंबता**: रीयल-टाइम सिस्टमों के लिए उपयुक्त त्वरित प्रतिक्रियाएँ
- **डेटा संप्रभुता**: संवेदनशील डेटा को स्थानीय रखता है, जिससे सुरक्षा और अनुपालन बेहतर होते हैं

### छोटे भाषा मॉडल (SLM)

Phi-4, Mistral-7B और Gemma जैसे SLM बड़े LLM के अनुकूलित संस्करण हैं—जिन्हें इन उद्देश्यों के लिए प्रशिक्षित या डिस्टिल किया गया है:
- **कम मेमोरी उपयोग**: एज डिवाइस की सीमित मेमोरी का कुशल उपयोग
- **कम कंप्यूट आवश्यकता**: CPU और एज GPU प्रदर्शन के लिए अनुकूलित
- **तेज़ स्टार्टअप समय**: उत्तरदायी अनुप्रयोगों के लिए त्वरित आरंभीकरण

ये निम्नलिखित की सीमाओं को पूरा करते हुए शक्तिशाली NLP क्षमताएँ उपलब्ध कराते हैं:
- **एम्बेडेड सिस्टम**: IoT डिवाइस और औद्योगिक नियंत्रक
- **मोबाइल डिवाइस**: ऑफ़लाइन क्षमता वाले स्मार्टफ़ोन और टैबलेट
- **IoT डिवाइस**: सीमित संसाधनों वाले सेंसर और स्मार्ट डिवाइस
- **एज सर्वर**: सीमित GPU संसाधनों वाली स्थानीय प्रसंस्करण इकाइयाँ
- **पर्सनल कंप्यूटर**: डेस्कटॉप और लैपटॉप पर तैनाती के परिदृश्य

## कोर्स मॉड्यूल और नेविगेशन

| मॉड्यूल | विषय | मुख्य क्षेत्र | मुख्य सामग्री | स्तर | अवधि |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [EdgeAI का परिचय](./introduction.md) | आधार और संदर्भ | EdgeAI का अवलोकन • उद्योग में अनुप्रयोग • SLM का परिचय • सीखने के उद्देश्य | शुरुआती | 1-2 घंटे |
| [📚 01](../../Module01) | [EdgeAI की मूल बातें](./Module01/README.md) | क्लाउड बनाम एज AI की तुलना | EdgeAI की मूल बातें • वास्तविक दुनिया के केस अध्ययन • कार्यान्वयन मार्गदर्शिका • एज पर तैनाती | शुरुआती | 3-4 घंटे |
| [🧠 02](../../Module02) | [SLM मॉडल की बुनियाद](./Module02/README.md) | मॉडल परिवार और आर्किटेक्चर | Phi परिवार • Qwen परिवार • Gemma परिवार • BitNET • μModel • Phi-Silica | शुरुआती | 4-5 घंटे |
| [🚀 03](../../Module03) | [SLM तैनाती का अभ्यास](./Module03/README.md) | स्थानीय और क्लाउड तैनाती | उन्नत अध्ययन • स्थानीय परिवेश • क्लाउड तैनाती | मध्यवर्ती | 4-5 घंटे |
| [⚙️ 04](../../Module04) | [मॉडल अनुकूलन टूलकिट](./Module04/README.md) | क्रॉस-प्लेटफ़ॉर्म अनुकूलन | परिचय • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • वर्कफ़्लो संश्लेषण | मध्यवर्ती | 5-6 घंटे |
| [🔧 05](../../Module05) | [उत्पादन में SLMOps](./Module05/README.md) | उत्पादन संचालन | SLMOps का परिचय • मॉडल डिस्टिलेशन • फ़ाइन-ट्यूनिंग • उत्पादन में तैनाती | उन्नत | 5-6 घंटे |
| [🤖 06](../../Module06) | [AI एजेंट और फ़ंक्शन कॉलिंग](./Module06/README.md) | एजेंट फ़्रेमवर्क और MCP | एजेंट का परिचय • फ़ंक्शन कॉलिंग • मॉडल कॉन्टेक्स्ट प्रोटोकॉल | उन्नत | 4-5 घंटे |
| [💻 07](../../Module07) | [प्लेटफ़ॉर्म कार्यान्वयन](./Module07/README.md) | क्रॉस-प्लेटफ़ॉर्म नमूने | AI Toolkit • Foundry Local • Windows विकास | उन्नत | 3-4 घंटे |
| [🏭 08](../../Module08) | [Foundry Local टूलकिट](./Module08/README.md) | उत्पादन के लिए तैयार नमूने | नमूना अनुप्रयोग (नीचे विवरण देखें) | विशेषज्ञ | अलग-अलग; अनुभाग के अनुमान देखें |

### 🏭 **मॉड्यूल 08: नमूना अनुप्रयोग**

- [01: REST चैट की त्वरित शुरुआत](./Module08/samples/01/README.md)
- [02: OpenAI SDK एकीकरण](./Module08/samples/02/README.md)
- [03: मॉडल खोज और बेंचमार्किंग](./Module08/samples/03/README.md)
- [04: Chainlit RAG अनुप्रयोग](./Module08/samples/04/README.md)
- [05: बहु-एजेंट ऑर्केस्ट्रेशन](./Module08/samples/05/README.md)
- [06: मॉडल-एज़-टूल्स राउटर](./Module08/samples/06/README.md)
- [07: डायरेक्ट API क्लाइंट](./Module08/samples/07/README.md)
- [08: Windows 11 चैट ऐप](./Module08/samples/08/README.md)
- [09: उन्नत बहु-एजेंट सिस्टम](./Module08/samples/09/README.md)
- [10: Foundry Tools फ़्रेमवर्क](./Module08/samples/10/README.md)

### 🎓 **कार्यशाला: व्यावहारिक शिक्षण पथ**

उत्पादन के लिए तैयार कार्यान्वयनों वाली व्यापक व्यावहारिक कार्यशाला सामग्री:

- **[कार्यशाला मार्गदर्शिका](./Workshop/Readme.md)** - सीखने के संपूर्ण उद्देश्य, परिणाम और संसाधनों का नेविगेशन
- **Python नमूने** (6 सत्र) - सर्वोत्तम तरीकों, त्रुटि प्रबंधन और व्यापक दस्तावेज़ीकरण के साथ अद्यतन
- **Jupyter नोटबुक** (8 इंटरैक्टिव) - बेंचमार्क और प्रदर्शन निगरानी वाले चरण-दर-चरण ट्यूटोरियल
- **सत्र मार्गदर्शिकाएँ** - प्रत्येक कार्यशाला सत्र के लिए विस्तृत Markdown मार्गदर्शिकाएँ
- **सत्यापन टूल** - कोड की गुणवत्ता जाँचने और स्मोक टेस्ट चलाने वाली स्क्रिप्ट

**आप क्या बनाएँगे:**
- स्ट्रीमिंग समर्थन वाले स्थानीय AI चैट अनुप्रयोग
- गुणवत्ता मूल्यांकन वाली RAG पाइपलाइन (RAGAS)
- बहु-मॉडल बेंचमार्किंग और तुलना टूल
- बहु-एजेंट ऑर्केस्ट्रेशन सिस्टम
- कार्य-आधारित चयन के साथ बुद्धिमान मॉडल रूटिंग

### 🎙️ **एजेंटिक कार्यशाला: व्यावहारिक - AI पॉडकास्ट स्टूडियो**

शुरू से AI-संचालित पॉडकास्ट उत्पादन पाइपलाइन बनाएँ! यह गहन कार्यशाला आपको एक संपूर्ण बहु-एजेंट सिस्टम बनाना सिखाती है, जो विचारों को पेशेवर पॉडकास्ट एपिसोड में बदल देता है।

**[🎬 AI पॉडकास्ट स्टूडियो कार्यशाला शुरू करें](./WorkshopForAgentic/README.md)**

**आपका मिशन**: "Future Bytes" लॉन्च करें — पूरी तरह आपके बनाए AI एजेंटों से संचालित एक टेक पॉडकास्ट। क्लाउड पर निर्भरता नहीं, API लागत नहीं — सब कुछ आपकी मशीन पर स्थानीय रूप से चलता है।

**इसे खास क्या बनाता है:**
- **🤖 वास्तविक बहु-एजेंट ऑर्केस्ट्रेशन** - ऐसे विशेषज्ञ AI एजेंट बनाएँ जो शोध करें, लिखें और ऑडियो तैयार करें
- **🎯 संपूर्ण उत्पादन पाइपलाइन** - विषय चयन से लेकर अंतिम पॉडकास्ट ऑडियो आउटपुट तक
- **💻 100% स्थानीय तैनाती** - Ollama और स्थानीय मॉडल का उपयोग करता है (Qwen-3-8B) पूर्ण गोपनीयता और नियंत्रण के लिए
- **🎤 टेक्स्ट-टू-स्पीच एकीकरण** - स्क्रिप्ट को स्वाभाविक लगने वाली, कई वक्ताओं की बातचीत में बदलें
- **✋ ह्यूमन-इन-द-लूप वर्कफ़्लो** - अनुमोदन चरण, स्वचालन बनाए रखते हुए गुणवत्ता सुनिश्चित करते हैं

**तीन-अंकीय सीखने की यात्रा:**

| अंक | ध्यान केंद्रित | मुख्य कौशल | अवधि |
|-----|-------|------------|----------|
| **[अंक 1: अपने AI सहायकों से मिलें](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | अपना पहला AI एजेंट बनाएँ | टूल एकीकरण • वेब खोज • समस्या-समाधान • एजेंटिक तर्क | 2-3 घंटे |
| **[अंक 2: अपनी प्रोडक्शन टीम तैयार करें](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | कई एजेंटों का समन्वय करें | टीम समन्वय • अनुमोदन वर्कफ़्लो • DevUI इंटरफ़ेस • मानवीय निगरानी | 3-4 घंटे |
| **[अंक 3: अपने पॉडकास्ट को जीवंत करें](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | पॉडकास्ट ऑडियो तैयार करें | टेक्स्ट-टू-स्पीच • कई वक्ताओं का संश्लेषण • लंबी अवधि का ऑडियो • पूर्ण स्वचालन | 2-3 घंटे |

**उपयोग की गई तकनीकें:**
- **Microsoft Agent Framework** - बहु-एजेंट समन्वय और संचालन
- **Ollama** - स्थानीय AI मॉडल रनटाइम (क्लाउड की आवश्यकता नहीं)
- **Qwen-3-8B** - एजेंटिक कार्यों के लिए अनुकूलित ओपन-सोर्स भाषा मॉडल
- **टेक्स्ट-टू-स्पीच API** - पॉडकास्ट बनाने के लिए स्वाभाविक आवाज़ का संश्लेषण

**हार्डवेयर समर्थन:**
- ✅ **CPU मोड** - किसी भी आधुनिक कंप्यूटर पर काम करता है (8GB+ RAM अनुशंसित)
- 🚀 **GPU त्वरण** - NVIDIA के साथ अनुमान प्रक्रिया काफी तेज़/AMD GPU
- ⚡ **NPU समर्थन** - अगली पीढ़ी की न्यूरल प्रोसेसिंग यूनिट द्वारा त्वरण

**इनके लिए बेहतरीन:**
- बहु-एजेंट AI सिस्टम सीखने वाले डेवलपर
- AI स्वचालन और वर्कफ़्लो में रुचि रखने वाला कोई भी व्यक्ति
- AI-सहायता प्राप्त प्रोडक्शन की खोज करने वाले कंटेंट निर्माता
- व्यावहारिक AI समन्वय पैटर्न का अध्ययन करने वाले विद्यार्थी

**निर्माण शुरू करें**: [🎙️ AI पॉडकास्ट स्टूडियो कार्यशाला →](./WorkshopForAgentic/README.md)

### 📊 **सीखने के मार्ग का सारांश**
- **शुरुआती मार्ग**: मॉड्यूल 01-02, जिनमें Edge AI की बुनियादी बातें और SLM मॉडल परिवार शामिल हैं
- **मध्यवर्ती मार्ग**: मॉड्यूल 03-04, जिनमें स्थानीय और क्लाउड पर परिनियोजन तथा मॉडल अनुकूलन शामिल हैं
- **उन्नत मार्ग**: मॉड्यूल 05-07, जिनमें SLMOps, AI एजेंट और प्लेटफ़ॉर्म कार्यान्वयन शामिल हैं
- **विशेषज्ञ मार्ग**: मॉड्यूल 08, जिसमें Foundry Local के दस नमूने हैं

## आप क्या बनाएँगे

### 🎯 मुख्य दक्षताएँ
- **Edge AI आर्किटेक्चर**: क्लाउड एकीकरण के साथ स्थानीय-प्रथम AI सिस्टम डिज़ाइन करें
- **मॉडल अनुकूलन**: एज परिनियोजन के लिए मॉडल को क्वांटाइज़ और संपीड़ित करें, फिर लक्षित डिवाइस पर गुणवत्ता और प्रदर्शन मापें
- **बहु-प्लेटफ़ॉर्म परिनियोजन**: Windows, मोबाइल, एम्बेडेड और क्लाउड-एज हाइब्रिड सिस्टम
- **प्रोडक्शन संचालन**: प्रोडक्शन में Edge AI की निगरानी, विस्तार और रखरखाव

### 🏗️ व्यावहारिक प्रोजेक्ट
- **Foundry Local चैट ऐप**: मॉडल बदलने की सुविधा वाला Windows 11 नेटिव ऐप्लिकेशन
- **बहु-एजेंट सिस्टम**: जटिल वर्कफ़्लो के लिए विशेषज्ञ एजेंटों वाला समन्वयक  
- **RAG ऐप्लिकेशन**: वेक्टर खोज के साथ स्थानीय दस्तावेज़ प्रसंस्करण
- **मॉडल राउटर**: कार्य विश्लेषण के आधार पर मॉडलों के बीच बुद्धिमत्तापूर्ण चयन
- **API फ़्रेमवर्क**: स्ट्रीमिंग और स्वास्थ्य निगरानी वाले, प्रोडक्शन के लिए तैयार क्लाइंट
- **क्रॉस-प्लेटफ़ॉर्म टूल**: LangChain/Semantic Kernel एकीकरण पैटर्न

### 🏢 उद्योग में उपयोग
**विनिर्माण** • **स्वास्थ्य सेवा** • **स्वायत्त वाहन** • **स्मार्ट शहर** • **मोबाइल ऐप**

## त्वरित शुरुआत

**अनुशंसित सीखने का मार्ग** (समय आपके चुने हुए मॉड्यूल, नमूनों और अभ्यासों पर निर्भर करता है):

0. **📖 परिचय** ([Introduction.md](./introduction.md)): EdgeAI की बुनियाद + उद्योग संदर्भ + सीखने का ढाँचा
1. **📚 आधारभूत जानकारी** (मॉड्यूल 01-02): EdgeAI अवधारणाएँ + SLM मॉडल परिवार
2. **⚙️ अनुकूलन** (मॉड्यूल 03-04): परिनियोजन + क्वांटाइज़ेशन फ़्रेमवर्क  
3. **🚀 प्रोडक्शन** (मॉड्यूल 05-06): SLMOps + AI एजेंट + फ़ंक्शन कॉलिंग
4. **💻 कार्यान्वयन** (मॉड्यूल 07-08): प्लेटफ़ॉर्म नमूने + Foundry Local टूलकिट

हर मॉड्यूल में सिद्धांत, व्यावहारिक अभ्यास और प्रोडक्शन के लिए तैयार कोड नमूने शामिल हैं।

## करियर पर प्रभाव

**तकनीकी भूमिकाएँ**: EdgeAI समाधान आर्किटेक्ट • ML इंजीनियर (Edge) • IoT AI डेवलपर • मोबाइल AI डेवलपर

**उद्योग क्षेत्र**: विनिर्माण 4.0 • हेल्थकेयर टेक • स्वायत्त प्रणालियाँ • FinTech • उपभोक्ता इलेक्ट्रॉनिक्स

**पोर्टफ़ोलियो प्रोजेक्ट**: बहु-एजेंट सिस्टम • प्रोडक्शन RAG ऐप • क्रॉस-प्लेटफ़ॉर्म परिनियोजन • प्रदर्शन अनुकूलन

## रिपॉज़िटरी संरचना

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

## कोर्स की मुख्य विशेषताएँ

✅ **क्रमिक सीखना**: सिद्धांत → अभ्यास → प्रोडक्शन परिनियोजन  
✅ **वास्तविक केस स्टडी**: Microsoft, Japan Airlines, एंटरप्राइज़ कार्यान्वयन  
✅ **व्यावहारिक नमूने**: 10 Foundry Local नमूने, 6 Workshop Python सत्र और 8 नोटबुक
✅ **प्रदर्शन पर ध्यान**: अपने लक्षित डिवाइस पर मॉडल की गुणवत्ता, लेटेंसी और संसाधन उपयोग मापें
✅ **बहु-प्लेटफ़ॉर्म**: Windows, मोबाइल, एम्बेडेड, क्लाउड-एज हाइब्रिड  
✅ **प्रोडक्शन के लिए तैयार**: निगरानी, विस्तार, सुरक्षा और अनुपालन फ़्रेमवर्क

📖 **[अध्ययन मार्गदर्शिका उपलब्ध](STUDY_GUIDE.md)**: व्यवस्थित सीखने के मार्ग और स्व-मूल्यांकन टूल; अपनी उपलब्ध समय-सीमा के अनुसार गतिविधियाँ चुनें।

---

**EdgeAI, AI परिनियोजन का भविष्य है**: स्थानीय-प्रथम, गोपनीयता-संरक्षित और दक्ष। अगली पीढ़ी के बुद्धिमान ऐप्लिकेशन बनाने के लिए इन कौशलों में महारत हासिल करें।

## अन्य कोर्स

हमारी टीम अन्य कोर्स भी तैयार करती है! देखें:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![शुरुआती लोगों के लिए LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![शुरुआती लोगों के लिए LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![शुरुआती लोगों के लिए LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / एजेंट
[![शुरुआती लोगों के लिए AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए AI एजेंट](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### जनरेटिव AI शृंखला
[![शुरुआती लोगों के लिए जनरेटिव AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### मुख्य सीख
[![शुरुआती लोगों के लिए ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए डेटा साइंस](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए साइबर सुरक्षा](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![शुरुआती लोगों के लिए वेब डेवलपमेंट](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए XR विकास](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot शृंखला
[![AI पेयर्ड प्रोग्रामिंग के लिए Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C के लिए Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot एडवेंचर](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## सहायता प्राप्त करें

अगर आप अटक जाएँ या AI ऐप बनाने के बारे में आपके कोई सवाल हों, तो यहाँ जुड़ें:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

अगर आप उत्पाद पर प्रतिक्रिया देना चाहते हैं या ऐप बनाते समय कोई त्रुटि आती है, तो यहाँ जाएँ:

[![Microsoft Foundry डेवलपर फ़ोरम](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->