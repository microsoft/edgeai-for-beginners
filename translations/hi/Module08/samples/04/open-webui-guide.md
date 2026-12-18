# Open WebUI + Foundry Local एकीकरण मार्गदर्शिका

यह मार्गदर्शिका दिखाती है कि स्थानीय AI मॉडल से संचालित पेशेवर ChatGPT-जैसे इंटरफ़ेस के लिए Open WebUI को Microsoft Foundry Local से कैसे जोड़ा जाए।

## अवलोकन

Open WebUI एक आधुनिक, उपयोगकर्ता-अनुकूल चैट इंटरफ़ेस प्रदान करता है, जो किसी भी OpenAI-संगत API से जुड़ सकता है। इसे Foundry Local से जोड़ने पर आपको मिलता है:

- **पेशेवर UI**: आधुनिक डिज़ाइन वाला ChatGPT-जैसा इंटरफ़ेस
- **स्थानीय गोपनीयता**: सारी प्रोसेसिंग आपके डिवाइस पर होती है
- **मॉडल बदलना**: अलग-अलग स्थानीय मॉडलों के बीच आसानी से स्विच करें
- **बातचीत का इतिहास**: स्थायी चैट इतिहास और संदर्भ
- **फ़ाइल अपलोड**: दस्तावेज़ विश्लेषण और फ़ाइल प्रोसेसिंग की क्षमताएँ
- **कस्टम व्यक्तित्व**: सिस्टम प्रॉम्प्ट और भूमिका का अनुकूलन

## आवश्यकताएँ

### आवश्यक सॉफ़्टवेयर

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### मॉडल लोड करें

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## त्वरित सेटअप (अनुशंसित)

### चरण 1: Docker के साथ Open WebUI चलाएँ

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### चरण 2: प्रारंभिक सेटअप

1. **ब्राउज़र खोलें**: यहाँ जाएँ `http://localhost:3000`
2. **खाता बनाएँ**: एडमिन उपयोगकर्ता सेट अप करें (पहला उपयोगकर्ता एडमिन बनता है)
3. **कनेक्शन सत्यापित करें**: मॉडल ड्रॉपडाउन में अपने-आप दिखाई देने चाहिए

### चरण 3: कनेक्शन जाँचें

1. ड्रॉपडाउन से अपना मॉडल चुनें (उदाहरण के लिए, "qwen3-0.6b")
2. एक परीक्षण संदेश लिखें: "नमस्ते! क्या आप अपना परिचय दे सकते हैं?"
3. आपको अपने स्थानीय मॉडल से स्ट्रीम होता हुआ जवाब दिखाई देना चाहिए

## उन्नत कॉन्फ़िगरेशन

### पर्यावरण चर

| चर | उद्देश्य | डिफ़ॉल्ट | उदाहरण |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local एंडपॉइंट | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API कुंजी (आवश्यक है, लेकिन स्थानीय रूप से उपयोग नहीं होती) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | सेशन एन्क्रिप्शन कुंजी | अपने-आप जनरेट होती है | `your-secret-key` |
| `ENABLE_SIGNUP` | नए उपयोगकर्ताओं का पंजीकरण स्वीकार करें | `True` | `False` |

### मैन्युअल कॉन्फ़िगरेशन (वैकल्पिक)

यदि पर्यावरण चर काम नहीं करते हैं, तो मैन्युअल रूप से कॉन्फ़िगर करें:

1. **सेटिंग खोलें**: सेटिंग पर क्लिक करें (गियर आइकन)
2. **कनेक्शन पर जाएँ**: सेटिंग → कनेक्शन → OpenAI
3. **API विवरण सेट करें**:
   - API बेस URL: `http://host.docker.internal:<port>/v1`
   - API कुंजी: `foundry-local-key` (कोई भी मान काम करेगा)
4. **सहेजें और जाँचें**: "सहेजें" पर क्लिक करें, फिर किसी मॉडल से जाँचें

### स्थायी डेटा संग्रहण

बातचीत और सेटिंग्स को स्थायी रूप से सहेजने के लिए:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## समस्या निवारण

### कनेक्शन संबंधी समस्याएँ

**समस्या**: "कनेक्शन अस्वीकृत" या मॉडल लोड नहीं हो रहे

**समाधान**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### मॉडल दिखाई नहीं दे रहा

**समस्या**: Open WebUI ड्रॉपडाउन में कोई मॉडल नहीं दिखाता

**डिबग करने के चरण**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**समाधान**: सुनिश्चित करें कि मॉडल ठीक से लोड किया गया है:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker नेटवर्क संबंधी समस्याएँ

**समस्या**: `host.docker.internal` नाम का समाधान नहीं हो रहा

**Windows समाधान**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**वैकल्पिक तरीका**: अपने कंप्यूटर का IP पता ढूँढ़ें:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### प्रदर्शन संबंधी समस्याएँ

**धीमे जवाब**:
1. जाँचें कि मॉडल GPU एक्सेलरेशन का उपयोग कर रहा है: `foundry model ls`
2. सत्यापित करें कि पर्याप्त सिस्टम संसाधन उपलब्ध हैं (RAM/GPU मेमोरी)
3. परीक्षण के लिए छोटा मॉडल इस्तेमाल करने पर विचार करें

**मेमोरी संबंधी समस्याएँ**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## उपयोग मार्गदर्शिका

### बुनियादी चैट

1. **मॉडल चुनें**: ड्रॉपडाउन से चुनें (यह Foundry Local मॉडल दिखाता है)
2. **संदेश लिखें**: नीचे दिए गए टेक्स्ट इनपुट का उपयोग करें
3. **भेजें**: Enter दबाएँ या भेजें बटन पर क्लिक करें
4. **जवाब देखें**: रीयल टाइम में स्ट्रीम होता जवाब देखें

### उन्नत सुविधाएँ

**फ़ाइल अपलोड**:
1. पेपरक्लिप आइकन पर क्लिक करें
2. दस्तावेज़ अपलोड करें (PDF, TXT आदि)
3. सामग्री के बारे में प्रश्न पूछें
4. मॉडल दस्तावेज़ के आधार पर उसका विश्लेषण करके जवाब देगा

**कस्टम सिस्टम प्रॉम्प्ट**:
1. सेटिंग → वैयक्तिकरण
2. कस्टम सिस्टम प्रॉम्प्ट सेट करें
3. एक सुसंगत AI व्यक्तित्व/और व्यवहार

**बातचीत प्रबंधन**:
- **नई चैट**: नई बातचीत शुरू करने के लिए "+" पर क्लिक करें
- **चैट इतिहास**: साइडबार से पिछली बातचीत देखें
- **निर्यात करें**: चैट इतिहास को टेक्स्ट के रूप में डाउनलोड करें/JSON

**मॉडलों की तुलना**:
1. एक ही Open WebUI को कई ब्राउज़र टैब में खोलें
2. हर टैब में अलग-अलग मॉडल चुनें
3. एक जैसे प्रॉम्प्ट के जवाबों की तुलना करें

### एकीकरण के तरीके

**विकास कार्यप्रवाह**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## प्रोडक्शन परिनियोजन

### सुरक्षित सेटअप

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### बहु-उपयोगकर्ता सेटअप

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### निगरानी और लॉगिंग

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## साफ़-सफ़ाई

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## अगले चरण

### सुधार के विचार

1. **कस्टम मॉडल**: अपने फ़ाइन-ट्यून किए गए मॉडल Foundry Local में जोड़ें
2. **API एकीकरण**: Open WebUI फ़ंक्शन के ज़रिए बाहरी API से कनेक्ट करें
3. **दस्तावेज़ प्रोसेसिंग**: उन्नत RAG पाइपलाइन सेट अप करें
4. **मल्टीमॉडल**: छवि विश्लेषण के लिए विज़न मॉडल कॉन्फ़िगर करें

### स्केलिंग संबंधी विचार

- **लोड बैलेंसिंग**: रिवर्स प्रॉक्सी के पीछे Foundry Local के कई इंस्टेंस
- **मॉडल रूटिंग**: अलग-अलग उपयोग के मामलों के लिए अलग-अलग मॉडल
- **संसाधन प्रबंधन**: एक साथ कई उपयोगकर्ताओं के लिए GPU मेमोरी का अनुकूलन
- **बैकअप रणनीति**: बातचीत के डेटा और कॉन्फ़िगरेशन का नियमित बैकअप

## संदर्भ

- [Open WebUI दस्तावेज़ीकरण](https://docs.openwebui.com/)
- [Open WebUI GitHub रिपॉज़िटरी](https://github.com/open-webui/open-webui)
- [Foundry Local दस्तावेज़ीकरण](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker इंस्टॉलेशन गाइड](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->