# नमूना 04: Chainlit के साथ प्रोडक्शन चैट एप्लिकेशन

Microsoft Foundry Local का उपयोग करके प्रोडक्शन के लिए तैयार चैट एप्लिकेशन बनाने के कई तरीकों का व्यापक नमूना, जिसमें आधुनिक वेब इंटरफ़ेस, स्ट्रीमिंग प्रतिक्रियाएँ और अत्याधुनिक ब्राउज़र तकनीकें शामिल हैं।

## इसमें क्या शामिल है

- **🚀 Chainlit चैट ऐप** (`app.py`): स्ट्रीमिंग वाला प्रोडक्शन-तैयार चैट एप्लिकेशन
- **🌐 WebGPU डेमो** (`webgpu-demo/`): हार्डवेयर त्वरण के साथ ब्राउज़र-आधारित AI अनुमान
- **🎨 Open WebUI इंटीग्रेशन** (`open-webui-guide.md`): पेशेवर ChatGPT-जैसा इंटरफ़ेस
- **📚 शैक्षिक नोटबुक** (`chainlit_app.ipynb`): इंटरैक्टिव शिक्षण सामग्री

## त्वरित शुरुआत

### 1. Chainlit चैट एप्लिकेशन

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

यहाँ खुलेगा: `http://localhost:8080`

### 2. WebGPU ब्राउज़र डेमो

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

यहाँ खुलेगा: `http://localhost:5173`

### 3. Open WebUI सेटअप

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

यहाँ खुलेगा: `http://localhost:3000`

## आर्किटेक्चर पैटर्न

### लोकल बनाम क्लाउड निर्णय मैट्रिक्स

| परिदृश्य | सुझाव | कारण |
|----------|----------------|--------|
| **गोपनीयता-संवेदनशील डेटा** | 🏠 लोकल (Foundry) | डेटा कभी डिवाइस से बाहर नहीं जाता |
| **जटिल तर्क-विचार** | ☁️ क्लाउड (Azure OpenAI) | बड़े मॉडल तक पहुँच |
| **रीयल-टाइम चैट** | 🏠 लोकल (Foundry) | कम विलंबता, तेज़ प्रतिक्रियाएँ |
| **दस्तावेज़ विश्लेषण** | 🔄 हाइब्रिड | एक्सट्रैक्शन के लिए लोकल, विश्लेषण के लिए क्लाउड |
| **कोड जनरेशन** | 🏠 लोकल (Foundry) | गोपनीयता + विशेषीकृत मॉडल |
| **अनुसंधान कार्य** | ☁️ क्लाउड (Azure OpenAI) | व्यापक ज्ञान आधार आवश्यक |

### प्रौद्योगिकी तुलना

| प्रौद्योगिकी | उपयोग का मामला | लाभ | हानियाँ |
|------------|----------|------|------|
| **Chainlit** | Python डेवलपर, तेज़ प्रोटोटाइपिंग | आसान सेटअप, स्ट्रीमिंग समर्थन | केवल Python |
| **WebGPU** | अधिकतम गोपनीयता, ऑफ़लाइन परिदृश्य | ब्राउज़र में मूल रूप से उपलब्ध, सर्वर की आवश्यकता नहीं | मॉडल का आकार सीमित |
| **Open WebUI** | प्रोडक्शन परिनियोजन, टीमें | पेशेवर UI, उपयोगकर्ता प्रबंधन | Docker आवश्यक |

## पूर्वापेक्षाएँ

- **Foundry Local**: इंस्टॉल और चालू होना चाहिए ([डाउनलोड करें](https://aka.ms/foundry-local-installer))
- **Python**: वर्चुअल एनवायरनमेंट के साथ 3.11 से 3.13
- **Chainlit**: 2.12.0, यहाँ से इंस्टॉल करें `Module08/requirements.txt`
- **मॉडल**: कोई संगत लोकल मॉडल, जैसे `qwen3-0.6b`
- **ब्राउज़र**: Chrome/डेमो के लिए WebGPU समर्थन वाला Edge
- **Docker**: Open WebUI के लिए (वैकल्पिक)

## इंस्टॉलेशन और सेटअप

### 1. Python एनवायरनमेंट सेटअप

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local सेटअप

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## नमूना एप्लिकेशन

### Chainlit चैट एप्लिकेशन

**विशेषताएँ:**
- 🚀 **रीयल-टाइम स्ट्रीमिंग**: टोकन जनरेट होते ही दिखाई देते हैं
- 🛡️ **मज़बूत त्रुटि प्रबंधन**: सहज ढंग से काम जारी रखना और पुनर्प्राप्ति
- 🎨 **आधुनिक UI**: तुरंत उपलब्ध पेशेवर चैट इंटरफ़ेस
- 🔧 **लचीला कॉन्फ़िगरेशन**: एनवायरनमेंट वेरिएबल और स्वचालित पहचान
- 📱 **अनुकूली डिज़ाइन**: डेस्कटॉप और मोबाइल डिवाइस पर काम करता है

**त्वरित शुरुआत:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### WebGPU ब्राउज़र डेमो

**विशेषताएँ:**
- 🌐 **ब्राउज़र में मूल रूप से उपलब्ध AI**: सर्वर की आवश्यकता नहीं, पूरी तरह ब्राउज़र में चलता है
- ⚡ **WebGPU त्वरण**: उपलब्ध होने पर हार्डवेयर त्वरण
- 🔒 **अधिकतम गोपनीयता**: कोई भी डेटा आपके डिवाइस से बाहर नहीं जाता
- 🎯 **इंस्टॉल करने की आवश्यकता नहीं**: किसी भी संगत ब्राउज़र में काम करता है
- 🔄 **सहज वैकल्पिक व्यवस्था**: WebGPU उपलब्ध न होने पर CPU पर चलता है

**चलाना:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI इंटीग्रेशन

**विशेषताएँ:**
- 🎨 **ChatGPT-जैसा इंटरफ़ेस**: पेशेवर, परिचित UI
- 👥 **एकाधिक उपयोगकर्ताओं का समर्थन**: उपयोगकर्ता खाते और बातचीत का इतिहास
- 📁 **फ़ाइल प्रोसेसिंग**: दस्तावेज़ अपलोड और विश्लेषण करें
- 🔄 **मॉडल बदलना**: अलग-अलग मॉडल के बीच आसानी से स्विच करें
- 🐳 **Docker परिनियोजन**: प्रोडक्शन के लिए तैयार कंटेनर-आधारित सेटअप

**त्वरित सेटअप:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## कॉन्फ़िगरेशन संदर्भ

### एनवायरनमेंट वेरिएबल

| वेरिएबल | विवरण | डिफ़ॉल्ट | उदाहरण |
|----------|-------------|---------|----------|
| `MODEL` | उपयोग किया जाने वाला मॉडल उपनाम | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local एंडपॉइंट | स्वतः पहचाना गया | `http://localhost:<port>` |
| `API_KEY` | API कुंजी (लोकल उपयोग के लिए वैकल्पिक) | `""` | `your-api-key` |

## समस्या निवारण

### आम समस्याएँ

**Chainlit एप्लिकेशन:**

1. **सेवा उपलब्ध नहीं है:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **पोर्ट संबंधी टकराव:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python एनवायरनमेंट की समस्याएँ:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU डेमो:**

1. **WebGPU समर्थित नहीं है:**
   - Chrome को अपडेट करें/Edge 113+
   - WebGPU सक्षम करें: `chrome://flags/#enable-unsafe-webgpu`
   - GPU स्थिति जाँचें: `chrome://gpu`
   - डेमो अपने-आप CPU पर चलेगा

2. **मॉडल लोड करने में त्रुटियाँ:**
   - मॉडल डाउनलोड करने के लिए इंटरनेट कनेक्शन सुनिश्चित करें
   - CORS त्रुटियों के लिए ब्राउज़र कंसोल जाँचें
   - पुष्टि करें कि आप HTTP के ज़रिए सर्व कर रहे हैं (file: के ज़रिए नहीं//)

**Open WebUI:**

1. **कनेक्शन अस्वीकृत:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **मॉडल दिखाई नहीं दे रहे:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### सत्यापन चेकलिस्ट

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## उन्नत उपयोग

### प्रदर्शन अनुकूलन

**Chainlit:**
- बेहतर अनुभव के लिए स्ट्रीमिंग का उपयोग करें
- अधिक समवर्ती उपयोग के लिए कनेक्शन पूलिंग लागू करें
- बार-बार आने वाली क्वेरी के लिए मॉडल प्रतिक्रियाएँ कैश करें
- बातचीत का इतिहास बड़ा होने पर मेमोरी उपयोग पर नज़र रखें

**WebGPU:**
- अधिकतम गोपनीयता और गति के लिए WebGPU का उपयोग करें
- छोटे मॉडल के लिए मॉडल क्वांटाइज़ेशन लागू करें
- बैकग्राउंड प्रोसेसिंग के लिए Web Workers का उपयोग करें
- कंपाइल किए गए मॉडल को ब्राउज़र स्टोरेज में कैश करें

**Open WebUI:**
- बातचीत के इतिहास के लिए स्थायी वॉल्यूम का उपयोग करें
- Docker कंटेनर के लिए संसाधन सीमाएँ कॉन्फ़िगर करें
- उपयोगकर्ता डेटा के लिए बैकअप रणनीतियाँ लागू करें
- SSL समाप्ति के लिए रिवर्स प्रॉक्सी सेट अप करें

### इंटीग्रेशन पैटर्न

**हाइब्रिड लोकल/क्लाउड:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**मल्टी-मॉडल पाइपलाइन:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## प्रोडक्शन परिनियोजन

### सुरक्षा संबंधी विचार

- **API कुंजियाँ**: एनवायरनमेंट वेरिएबल का उपयोग करें, कोड में कभी हार्डकोड न करें
- **नेटवर्क**: प्रोडक्शन में HTTPS का उपयोग करें; टीम की पहुँच के लिए VPN पर विचार करें
- **पहुँच नियंत्रण**: Open WebUI के लिए प्रमाणीकरण लागू करें
- **डेटा गोपनीयता**: ऑडिट करें कि कौन-सा डेटा लोकल रहता है और कौन-सा क्लाउड पर जाता है
- **अपडेट**: Foundry Local और कंटेनर को अपडेट रखें

### निगरानी और रखरखाव

- **हेल्थ चेक**: एंडपॉइंट की निगरानी लागू करें
- **लॉगिंग**: सभी घटकों के लॉग को एक जगह केंद्रीकृत करें
- **मेट्रिक्स**: प्रतिक्रिया समय, त्रुटि दर और संसाधन उपयोग पर नज़र रखें
- **बैकअप**: बातचीत के डेटा और कॉन्फ़िगरेशन का नियमित बैकअप

## संदर्भ और संसाधन

### दस्तावेज़ीकरण
- [Chainlit दस्तावेज़ीकरण](https://docs.chainlit.io/) - फ़्रेमवर्क की संपूर्ण मार्गदर्शिका
- [Foundry Local दस्तावेज़ीकरण](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Microsoft के आधिकारिक दस्तावेज़
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU इंटीग्रेशन
- [Open WebUI दस्तावेज़ीकरण](https://docs.openwebui.com/) - उन्नत कॉन्फ़िगरेशन

### नमूना फ़ाइलें
- [`app.py`](../../../../../Module08/samples/04/app.py) - प्रोडक्शन Chainlit एप्लिकेशन
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - शैक्षिक नोटबुक
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - ब्राउज़र-आधारित AI अनुमान
- [`open-webui-guide.md`](./open-webui-guide.md) - Open WebUI का संपूर्ण सेटअप

### संबंधित नमूने
- [सत्र 4 दस्तावेज़ीकरण](../../04.CuttingEdgeModels.md) - सत्र की संपूर्ण मार्गदर्शिका
- [Foundry Local नमूने](https://github.com/microsoft/foundry-local/tree/main/samples) - आधिकारिक नमूने

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->