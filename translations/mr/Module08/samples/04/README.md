# नमुना 04: Chainlit सह उत्पादनासाठी चॅट अनुप्रयोग

Microsoft Foundry Local वापरून उत्पादनासाठी सज्ज चॅट अनुप्रयोग तयार करण्याच्या विविध पद्धतींचे सर्वसमावेशक उदाहरण. यात आधुनिक वेब इंटरफेस, स्ट्रीमिंग प्रतिसाद आणि अत्याधुनिक ब्राउझर तंत्रज्ञानांचा समावेश आहे.

## यामध्ये काय समाविष्ट आहे

- **🚀 Chainlit चॅट अॅप** (`app.py`): स्ट्रीमिंगसह उत्पादनासाठी सज्ज चॅट अनुप्रयोग
- **🌐 WebGPU डेमो** (`webgpu-demo/`): हार्डवेअर प्रवेगासह ब्राउझर-आधारित AI अनुमान
- **🎨 Open WebUI एकत्रीकरण** (`open-webui-guide.md`): ChatGPT-सारखा व्यावसायिक इंटरफेस
- **📚 शैक्षणिक नोटबुक** (`chainlit_app.ipynb`): परस्परसंवादी शिक्षण साहित्य

## त्वरित प्रारंभ

### 1. Chainlit चॅट अनुप्रयोग

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

येथे उघडते: `http://localhost:8080`

### 2. WebGPU ब्राउझर डेमो

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

येथे उघडते: `http://localhost:5173`

### 3. Open WebUI सेटअप

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

येथे उघडते: `http://localhost:3000`

## आर्किटेक्चरचे नमुने

### स्थानिक विरुद्ध क्लाउड निर्णय मॅट्रिक्स

| परिस्थिती | शिफारस | कारण |
|----------|----------------|--------|
| **गोपनीयतेस संवेदनशील डेटा** | 🏠 स्थानिक (Foundry) | डेटा डिव्हाइसच्या बाहेर कधीही जात नाही |
| **गुंतागुंतीचे तर्ककार्य** | ☁️ क्लाउड (Azure OpenAI) | मोठ्या मॉडेल्सचा वापर |
| **रिअल-टाइम चॅट** | 🏠 स्थानिक (Foundry) | कमी विलंब, जलद प्रतिसाद |
| **दस्तऐवज विश्लेषण** | 🔄 संकरित | माहिती काढण्यासाठी स्थानिक, विश्लेषणासाठी क्लाउड |
| **कोड निर्मिती** | 🏠 स्थानिक (Foundry) | गोपनीयता + विशेषीकृत मॉडेल्स |
| **संशोधन कार्ये** | ☁️ क्लाउड (Azure OpenAI) | व्यापक ज्ञानसंग्रह आवश्यक |

### तंत्रज्ञानांची तुलना

| तंत्रज्ञान | वापराची स्थिती | फायदे | तोटे |
|------------|----------|------|------|
| **Chainlit** | Python विकसक, जलद नमुना-विकास | सोपे सेटअप, स्ट्रीमिंग समर्थन | फक्त Python |
| **WebGPU** | कमाल गोपनीयता, ऑफलाइन परिस्थिती | ब्राउझरमध्येच कार्यरत, सर्व्हरची गरज नाही | मर्यादित मॉडेल आकार |
| **Open WebUI** | उत्पादन तैनाती, संघ | व्यावसायिक UI, वापरकर्ता व्यवस्थापन | Docker आवश्यक |

## पूर्वतयारी

- **Foundry Local**: स्थापित आणि कार्यरत ([डाउनलोड](https://aka.ms/foundry-local-installer))
- **Python**: व्हर्च्युअल एन्व्हायर्नमेंटसह 3.11 ते 3.13
- **Chainlit**: 2.12.0, येथून स्थापित `Module08/requirements.txt`
- **मॉडेल**: सुसंगत स्थानिक मॉडेल, उदाहरणार्थ `qwen3-0.6b`
- **ब्राउझर**: Chrome/डेमोसाठी WebGPU समर्थनासह Edge
- **Docker**: Open WebUI साठी (पर्यायी)

## स्थापना आणि सेटअप

### 1. Python एन्व्हायर्नमेंट सेटअप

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

## नमुना अनुप्रयोग

### Chainlit चॅट अनुप्रयोग

**वैशिष्ट्ये:**
- 🚀 **रिअल-टाइम स्ट्रीमिंग**: टोकन तयार होताच दिसतात
- 🛡️ **मजबूत त्रुटी हाताळणी**: सौम्य अधोगती आणि पुनर्प्राप्ती
- 🎨 **आधुनिक UI**: तयार व्यावसायिक चॅट इंटरफेस
- 🔧 **लवचिक कॉन्फिगरेशन**: एन्व्हायर्नमेंट व्हेरिएबल्स आणि स्वयंचलित शोध
- 📱 **प्रतिसादक्षम डिझाइन**: डेस्कटॉप आणि मोबाइल डिव्हाइसवर कार्य करते

**त्वरित प्रारंभ:**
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

### WebGPU ब्राउझर डेमो

**वैशिष्ट्ये:**
- 🌐 **ब्राउझरमध्येच कार्यरत AI**: सर्व्हरची गरज नाही; पूर्णपणे ब्राउझरमध्ये चालते
- ⚡ **WebGPU प्रवेग**: उपलब्ध असताना हार्डवेअर प्रवेग
- 🔒 **कमाल गोपनीयता**: तुमच्या डिव्हाइसच्या बाहेर डेटा कधीही जात नाही
- 🎯 **स्थापनेची गरज नाही**: कोणत्याही सुसंगत ब्राउझरमध्ये कार्य करते
- 🔄 **सौम्य पर्यायी व्यवस्था**: WebGPU उपलब्ध नसल्यास CPU वापरते

**चालवणे:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI एकत्रीकरण

**वैशिष्ट्ये:**
- 🎨 **ChatGPT-सारखा इंटरफेस**: व्यावसायिक, परिचित UI
- 👥 **अनेक वापरकर्त्यांना समर्थन**: वापरकर्ता खाती आणि संभाषण इतिहास
- 📁 **फाइल प्रक्रिया**: दस्तऐवज अपलोड करा आणि त्यांचे विश्लेषण करा
- 🔄 **मॉडेल बदलणे**: वेगवेगळ्या मॉडेल्समध्ये सहजपणे बदलणे
- 🐳 **Docker तैनाती**: उत्पादनासाठी सज्ज कंटेनर-आधारित सेटअप

**त्वरित सेटअप:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## कॉन्फिगरेशन संदर्भ

### एन्व्हायर्नमेंट व्हेरिएबल्स

| व्हेरिएबल | वर्णन | डीफॉल्ट | उदाहरण |
|----------|-------------|---------|----------|
| `MODEL` | वापरायचा मॉडेल उपनाम | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local एंडपॉइंट | स्वयंचलितपणे शोधले | `http://localhost:<port>` |
| `API_KEY` | API की (स्थानिक वापरासाठी पर्यायी) | `""` | `your-api-key` |

## समस्यानिवारण

### सामान्य समस्या

**Chainlit अनुप्रयोग:**

1. **सेवा उपलब्ध नाही:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **पोर्ट संघर्ष:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python एन्व्हायर्नमेंट समस्या:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU डेमो:**

1. **WebGPU समर्थित नाही:**
   - Chrome वर अद्ययावत करा/Edge 113+
   - WebGPU सक्षम करा: `chrome://flags/#enable-unsafe-webgpu`
   - GPU स्थिती तपासा: `chrome://gpu`
   - डेमो आपोआप CPU वर चालेल

2. **मॉडेल लोड करताना त्रुटी:**
   - मॉडेल डाउनलोड करण्यासाठी इंटरनेट कनेक्शन असल्याची खात्री करा
   - CORS त्रुटींसाठी ब्राउझर कन्सोल तपासा
   - तुम्ही HTTP द्वारे सर्व्ह करत असल्याची खात्री करा (file: नसून//)

**Open WebUI:**

1. **कनेक्शन नाकारले:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **मॉडेल्स दिसत नाहीत:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### तपासणी सूची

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

## प्रगत वापर

### कार्यक्षमता अनुकूलन

**Chainlit:**
- प्रत्यक्ष जाणवणारी कार्यक्षमता सुधारण्यासाठी स्ट्रीमिंग वापरा
- एकाच वेळी अनेक कनेक्शनसाठी कनेक्शन पूलिंग लागू करा
- वारंवार येणाऱ्या प्रश्नांसाठी मॉडेल प्रतिसाद कॅश करा
- मोठ्या संभाषण इतिहासासह मेमरी वापरावर लक्ष ठेवा

**WebGPU:**
- कमाल गोपनीयता आणि गतीसाठी WebGPU वापरा
- लहान मॉडेल्ससाठी मॉडेल क्वांटायझेशन लागू करा
- पार्श्वभूमी प्रक्रियेसाठी Web Workers वापरा
- कंपाइल केलेली मॉडेल्स ब्राउझर स्टोरेजमध्ये कॅश करा

**Open WebUI:**
- संभाषण इतिहासासाठी कायमस्वरूपी व्हॉल्यूम वापरा
- Docker कंटेनरसाठी संसाधन मर्यादा कॉन्फिगर करा
- वापरकर्ता डेटासाठी बॅकअप धोरणे लागू करा
- SSL समाप्तीसाठी रिव्हर्स प्रॉक्सी सेट करा

### एकत्रीकरणाचे नमुने

**संकरित स्थानिक/क्लाउड:**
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

**बहु-माध्यम पाइपलाइन:**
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

## उत्पादन तैनाती

### सुरक्षा विचार

- **API की**: एन्व्हायर्नमेंट व्हेरिएबल्स वापरा; कोडमध्ये कधीही थेट लिहू नका
- **नेटवर्क**: उत्पादनात HTTPS वापरा; संघाच्या प्रवेशासाठी VPN विचारात घ्या
- **प्रवेश नियंत्रण**: Open WebUI साठी प्रमाणीकरण लागू करा
- **डेटा गोपनीयता**: कोणता डेटा स्थानिक राहतो आणि कोणता क्लाउडवर जातो याचे परीक्षण करा
- **अद्यतने**: Foundry Local आणि कंटेनर्स अद्ययावत ठेवा

### देखरेख आणि देखभाल

- **आरोग्य तपासण्या**: एंडपॉइंटचे निरीक्षण लागू करा
- **लॉगिंग**: सर्व घटकांचे लॉग एका ठिकाणी एकत्रित करा
- **मेट्रिक्स**: प्रतिसाद वेळा, त्रुटी दर आणि संसाधन वापराचा मागोवा घ्या
- **बॅकअप**: संभाषण डेटा आणि कॉन्फिगरेशनचा नियमित बॅकअप

## संदर्भ आणि संसाधने

### दस्तऐवजीकरण
- [Chainlit दस्तऐवजीकरण](https://docs.chainlit.io/) - फ्रेमवर्कसाठी संपूर्ण मार्गदर्शक
- [Foundry Local दस्तऐवजीकरण](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Microsoft चे अधिकृत दस्तऐवज
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU एकत्रीकरण
- [Open WebUI दस्तऐवजीकरण](https://docs.openwebui.com/) - प्रगत कॉन्फिगरेशन

### नमुना फाइल्स
- [`app.py`](../../../../../Module08/samples/04/app.py) - उत्पादनासाठी Chainlit अनुप्रयोग
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - शैक्षणिक नोटबुक
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - ब्राउझर-आधारित AI अनुमान
- [`open-webui-guide.md`](./open-webui-guide.md) - संपूर्ण Open WebUI सेटअप

### संबंधित नमुने
- [सत्र 4 दस्तऐवजीकरण](../../04.CuttingEdgeModels.md) - सत्रासाठी संपूर्ण मार्गदर्शक
- [Foundry Local नमुने](https://github.com/microsoft/foundry-local/tree/main/samples) - अधिकृत नमुने

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->