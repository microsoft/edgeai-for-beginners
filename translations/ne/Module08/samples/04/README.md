# नमुना ०४: Chainlit मार्फत उत्पादन-स्तरका च्याट अनुप्रयोगहरू

Microsoft Foundry Local प्रयोग गरेर उत्पादनका लागि तयार च्याट अनुप्रयोगहरू निर्माण गर्ने विभिन्न तरिकाहरूको विस्तृत नमुना। यसमा आधुनिक वेब इन्टरफेस, स्ट्रिमिङ प्रतिक्रियाहरू र अत्याधुनिक ब्राउजर प्रविधिहरू समावेश छन्।

## यसमा के समावेश छ

- **🚀 Chainlit च्याट एप** (`app.py`): स्ट्रिमिङसहितको उत्पादनका लागि तयार च्याट अनुप्रयोग
- **🌐 WebGPU डेमो** (`webgpu-demo/`): हार्डवेयर एक्सेलेरेसनसहित ब्राउजरमा आधारित AI अनुमान
- **🎨 Open WebUI एकीकरण** (`open-webui-guide.md`): ChatGPT जस्तै व्यावसायिक इन्टरफेस
- **📚 शैक्षिक नोटबुक** (`chainlit_app.ipynb`): अन्तरक्रियात्मक सिकाइ सामग्री

## छिटो सुरु गर्नुहोस्

### १. Chainlit च्याट अनुप्रयोग

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

खुल्ने स्थान: `http://localhost:8080`

### २. WebGPU ब्राउजर डेमो

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

खुल्ने स्थान: `http://localhost:5173`

### ३. Open WebUI सेटअप

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

खुल्ने स्थान: `http://localhost:3000`

## आर्किटेक्चरका ढाँचाहरू

### स्थानीय वा क्लाउड छनोट म्याट्रिक्स

| परिस्थिति | सिफारिस | कारण |
|----------|----------------|--------|
| **गोपनीयताप्रति संवेदनशील डेटा** | 🏠 स्थानीय (Foundry) | डेटा कहिल्यै उपकरणबाट बाहिर जाँदैन |
| **जटिल तर्क क्षमता** | ☁️ क्लाउड (Azure OpenAI) | ठूला मोडेलहरूमा पहुँच |
| **वास्तविक-समय च्याट** | 🏠 स्थानीय (Foundry) | कम विलम्बता, छिटो प्रतिक्रियाहरू |
| **कागजात विश्लेषण** | 🔄 हाइब्रिड | निकाल्ने काम स्थानीय रूपमा, विश्लेषण क्लाउडमा |
| **कोड निर्माण** | 🏠 स्थानीय (Foundry) | गोपनीयता + विशेषीकृत मोडेलहरू |
| **अनुसन्धान कार्यहरू** | ☁️ क्लाउड (Azure OpenAI) | व्यापक ज्ञान आधार आवश्यक |

### प्रविधिको तुलना

| प्रविधि | प्रयोगको अवस्था | फाइदाहरू | बेफाइदाहरू |
|------------|----------|------|------|
| **Chainlit** | Python विकासकर्ताहरू, द्रुत प्रोटोटाइप निर्माण | सजिलो सेटअप, स्ट्रिमिङ समर्थन | Python मात्र |
| **WebGPU** | अधिकतम गोपनीयता, अफलाइन अवस्थाहरू | ब्राउजरमै चल्ने, सर्भर आवश्यक पर्दैन | मोडेलको आकार सीमित |
| **Open WebUI** | उत्पादन परिनियोजन, टोलीहरू | व्यावसायिक UI, प्रयोगकर्ता व्यवस्थापन | Docker आवश्यक पर्छ |

## पूर्वापेक्षाहरू

- **Foundry Local**: स्थापित र चलिरहेको ([डाउनलोड गर्नुहोस्](https://aka.ms/foundry-local-installer))
- **Python**: भर्चुअल वातावरणसहित ३.११ देखि ३.१३ सम्म
- **Chainlit**: 2.12.0, यहाँबाट स्थापना गरिएको `Module08/requirements.txt`
- **मोडेल**: मिल्दो स्थानीय मोडेल, जस्तै `qwen3-0.6b`
- **ब्राउजर**: Chrome/डेमोका लागि WebGPU समर्थनसहितको Edge
- **Docker**: Open WebUI का लागि (वैकल्पिक)

## स्थापना र सेटअप

### १. Python वातावरण सेटअप

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### २. Foundry Local सेटअप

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

## नमुना अनुप्रयोगहरू

### Chainlit च्याट अनुप्रयोग

**सुविधाहरू:**
- 🚀 **वास्तविक-समय स्ट्रिमिङ**: टोकनहरू उत्पन्न हुँदै जाँदा देखा पर्छन्
- 🛡️ **बलियो त्रुटि व्यवस्थापन**: सुचारु रूपमा कार्यक्षमता घटाउने र पुनःप्राप्ति गर्ने
- 🎨 **आधुनिक UI**: सुरुदेखि नै व्यावसायिक च्याट इन्टरफेस
- 🔧 **लचिलो कन्फिगरेसन**: वातावरणीय चरहरू र स्वचालित पहिचान
- 📱 **उत्तरदायी डिजाइन**: डेस्कटप र मोबाइल उपकरणहरूमा चल्छ

**छिटो सुरु गर्नुहोस्:**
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

### WebGPU ब्राउजर डेमो

**सुविधाहरू:**
- 🌐 **ब्राउजरमै चल्ने AI**: सर्भर आवश्यक पर्दैन, पूर्ण रूपमा ब्राउजरमा चल्छ
- ⚡ **WebGPU एक्सेलेरेसन**: उपलब्ध हुँदा हार्डवेयर एक्सेलेरेसन
- 🔒 **अधिकतम गोपनीयता**: डेटा कहिल्यै तपाईंको उपकरणबाट बाहिर जाँदैन
- 🎯 **स्थापना आवश्यक छैन**: कुनै पनि मिल्दो ब्राउजरमा चल्छ
- 🔄 **सुचारु वैकल्पिक व्यवस्था**: WebGPU उपलब्ध नभए CPU मा चल्छ

**चलाउने:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI एकीकरण

**सुविधाहरू:**
- 🎨 **ChatGPT जस्तो इन्टरफेस**: व्यावसायिक र परिचित UI
- 👥 **बहु-प्रयोगकर्ता समर्थन**: प्रयोगकर्ता खाताहरू र कुराकानी इतिहास
- 📁 **फाइल प्रशोधन**: कागजातहरू अपलोड र विश्लेषण गर्नुहोस्
- 🔄 **मोडेल बदल्ने**: विभिन्न मोडेलहरूबीच सजिलै बदल्नुहोस्
- 🐳 **Docker परिनियोजन**: उत्पादनका लागि तयार कन्टेनरयुक्त सेटअप

**छिटो सेटअप:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## कन्फिगरेसन सन्दर्भ

### वातावरणीय चरहरू

| चर | विवरण | पूर्वनिर्धारित | उदाहरण |
|----------|-------------|---------|----------|
| `MODEL` | प्रयोग गर्नुपर्ने मोडेल उपनाम | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local अन्तबिन्दु | स्वचालित रूपमा पहिचान गरिन्छ | `http://localhost:<port>` |
| `API_KEY` | API कुञ्जी (स्थानीय प्रयोगका लागि वैकल्पिक) | `""` | `your-api-key` |

## समस्या निवारण

### सामान्य समस्याहरू

**Chainlit अनुप्रयोग:**

1. **सेवा उपलब्ध छैन:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **पोर्ट द्वन्द्व:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python वातावरणसम्बन्धी समस्याहरू:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU डेमो:**

1. **WebGPU समर्थित छैन:**
   - Chrome मा अद्यावधिक गर्नुहोस्/Edge 113+
   - WebGPU सक्षम गर्नुहोस्: `chrome://flags/#enable-unsafe-webgpu`
   - GPU स्थिति जाँच गर्नुहोस्: `chrome://gpu`
   - डेमो स्वतः CPU मा चल्नेछ

2. **मोडेल लोड गर्दा त्रुटिहरू:**
   - मोडेल डाउनलोड गर्न इन्टरनेट जडान सुनिश्चित गर्नुहोस्
   - CORS त्रुटिहरूका लागि ब्राउजर कन्सोल जाँच गर्नुहोस्
   - HTTP मार्फत सेवा दिइरहनुभएको छ भन्ने पुष्टि गर्नुहोस् (file: होइन//)

**Open WebUI:**

1. **जडान अस्वीकृत:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **मोडेलहरू देखा परेनन्:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### पुष्टिकरण सूची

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

## उन्नत प्रयोग

### कार्यक्षमता अनुकूलन

**Chainlit:**
- प्रयोगकर्ताले अनुभव गर्ने कार्यक्षमता सुधार्न स्ट्रिमिङ प्रयोग गर्नुहोस्
- धेरै समकालीन जडानहरूका लागि कनेक्सन पूलिङ लागू गर्नुहोस्
- बारम्बार गरिने प्रश्नहरूका लागि मोडेलका प्रतिक्रियाहरू क्यास गर्नुहोस्
- लामो कुराकानी इतिहास हुँदा मेमोरी प्रयोग अनुगमन गर्नुहोस्

**WebGPU:**
- अधिकतम गोपनीयता र गतिका लागि WebGPU प्रयोग गर्नुहोस्
- साना मोडेलहरूका लागि मोडेल क्वान्टाइजेसन लागू गर्नुहोस्
- पृष्ठभूमि प्रशोधनका लागि Web Workers प्रयोग गर्नुहोस्
- कम्पाइल गरिएका मोडेलहरू ब्राउजर भण्डारणमा क्यास गर्नुहोस्

**Open WebUI:**
- कुराकानी इतिहासका लागि स्थायी भोल्युमहरू प्रयोग गर्नुहोस्
- Docker कन्टेनरका लागि स्रोत सीमा कन्फिगर गर्नुहोस्
- प्रयोगकर्ता डेटाका लागि ब्याकअप रणनीतिहरू लागू गर्नुहोस्
- SSL टर्मिनेसनका लागि रिभर्स प्रोक्सी सेटअप गर्नुहोस्

### एकीकरणका ढाँचाहरू

**हाइब्रिड स्थानीय/क्लाउड:**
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

**बहु-मोडल पाइपलाइन:**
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

## उत्पादन परिनियोजन

### सुरक्षा सम्बन्धी विचारहरू

- **API कुञ्जीहरू**: वातावरणीय चरहरू प्रयोग गर्नुहोस्, कोडमा कहिल्यै स्थिर रूपमा नराख्नुहोस्
- **नेटवर्क**: उत्पादनमा HTTPS प्रयोग गर्नुहोस्, टोलीको पहुँचका लागि VPN विचार गर्नुहोस्
- **पहुँच नियन्त्रण**: Open WebUI का लागि प्रमाणीकरण लागू गर्नुहोस्
- **डेटा गोपनीयता**: कुन डेटा स्थानीय रहन्छ र कुन क्लाउडमा जान्छ भन्ने अडिट गर्नुहोस्
- **अद्यावधिकहरू**: Foundry Local र कन्टेनरहरू अद्यावधिक राख्नुहोस्

### अनुगमन र मर्मतसम्भार

- **स्वास्थ्य जाँचहरू**: अन्तबिन्दु अनुगमन लागू गर्नुहोस्
- **लगिङ**: सबै कम्पोनेन्टका लगहरू केन्द्रीकृत गर्नुहोस्
- **मेट्रिक्स**: प्रतिक्रिया समय, त्रुटि दर र स्रोत उपयोग अनुगमन गर्नुहोस्
- **ब्याकअप**: कुराकानी डेटा र कन्फिगरेसनहरूको नियमित ब्याकअप

## सन्दर्भ र स्रोतहरू

### दस्तावेजीकरण
- [Chainlit दस्तावेजीकरण](https://docs.chainlit.io/) - फ्रेमवर्कको पूर्ण मार्गदर्शिका
- [Foundry Local दस्तावेजीकरण](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Microsoft का आधिकारिक कागजातहरू
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU एकीकरण
- [Open WebUI दस्तावेजीकरण](https://docs.openwebui.com/) - उन्नत कन्फिगरेसन

### नमुना फाइलहरू
- [`app.py`](../../../../../Module08/samples/04/app.py) - उत्पादनका लागि Chainlit अनुप्रयोग
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - शैक्षिक नोटबुक
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - ब्राउजरमा आधारित AI अनुमान
- [`open-webui-guide.md`](./open-webui-guide.md) - Open WebUI को पूर्ण सेटअप

### सम्बन्धित नमुनाहरू
- [सत्र ४ दस्तावेजीकरण](../../04.CuttingEdgeModels.md) - सत्रको पूर्ण मार्गदर्शिका
- [Foundry Local नमुनाहरू](https://github.com/microsoft/foundry-local/tree/main/samples) - आधिकारिक नमुनाहरू

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->