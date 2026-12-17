# Open WebUI + Foundry Local एकत्रीकरण मार्गदर्शक

हा मार्गदर्शक Open WebUI ला Microsoft Foundry Local शी कसे जोडायचे हे दाखवतो, ज्यामुळे तुमच्या स्थानिक AI मॉडेल्सवर चालणारा ChatGPT-सारखा व्यावसायिक इंटरफेस मिळतो.

## आढावा

Open WebUI आधुनिक, वापरण्यास सोपा चॅट इंटरफेस देते, जो कोणत्याही OpenAI-सुसंगत API शी जोडला जाऊ शकतो. त्याला Foundry Local शी जोडल्यास तुम्हाला पुढील सुविधा मिळतात:

- **व्यावसायिक UI**: आधुनिक डिझाइनसह ChatGPT-सारखा इंटरफेस
- **स्थानिक गोपनीयता**: सर्व प्रक्रिया तुमच्या डिव्हाइसवर होते
- **मॉडेल बदलणे**: वेगवेगळ्या स्थानिक मॉडेल्समध्ये सहजपणे बदल करता येतो
- **संभाषण इतिहास**: चॅट इतिहास आणि संदर्भ कायमस्वरूपी जतन होतात
- **फाइल अपलोड**: दस्तऐवज विश्लेषण आणि फाइल प्रक्रिया करण्याची क्षमता
- **सानुकूल व्यक्तिमत्त्वे**: सिस्टम प्रॉम्प्ट आणि भूमिका सानुकूलित करणे

## पूर्वतयारी

### आवश्यक सॉफ्टवेअर

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### मॉडेल लोड करा

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## झटपट सेटअप (शिफारस केलेले)

### पहिली पायरी: Docker वापरून Open WebUI चालवा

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

### दुसरी पायरी: प्रारंभिक सेटअप

1. **ब्राउझर उघडा**: येथे जा `http://localhost:3000`
2. **खाते तयार करा**: प्रशासक वापरकर्ता सेट करा (पहिला वापरकर्ता प्रशासक बनतो)
3. **कनेक्शनची पडताळणी करा**: मॉडेल ड्रॉपडाउनमध्ये आपोआप दिसायला हवेत

### तिसरी पायरी: कनेक्शनची चाचणी करा

1. ड्रॉपडाउनमधून तुमचे मॉडेल निवडा (उदा., "qwen3-0.6b")
2. चाचणी संदेश टाइप करा: "नमस्कार! तुम्ही तुमची ओळख करून देऊ शकता का?"
3. तुमच्या स्थानिक मॉडेलकडून प्रवाहित प्रतिसाद दिसायला हवा

## प्रगत कॉन्फिगरेशन

### पर्यावरणीय व्हेरिएबल्स

| व्हेरिएबल | उद्देश | डीफॉल्ट | उदाहरण |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local एंडपॉइंट | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API की (आवश्यक, पण स्थानिक पातळीवर वापरली जात नाही) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | सत्र एन्क्रिप्शन की | आपोआप तयार केली जाते | `your-secret-key` |
| `ENABLE_SIGNUP` | नवीन वापरकर्त्यांची नोंदणी अनुमत करा | `True` | `False` |

### मॅन्युअल कॉन्फिगरेशन (पर्यायी पद्धत)

पर्यावरणीय व्हेरिएबल्स काम करत नसल्यास, मॅन्युअली कॉन्फिगर करा:

1. **सेटिंग्ज उघडा**: सेटिंग्जवर क्लिक करा (गिअर चिन्ह)
2. **Connections वर जा**: Settings → Connections → OpenAI
3. **API तपशील सेट करा**:
   - API Base URL: `http://host.docker.internal:<port>/v1`
   - API Key: `foundry-local-key` (कोणतेही मूल्य चालेल)
4. **जतन करा आणि चाचणी करा**: "Save" वर क्लिक करा, नंतर मॉडेल वापरून चाचणी करा

### कायमस्वरूपी डेटा संचयन

संभाषणे आणि सेटिंग्ज कायमस्वरूपी जतन करण्यासाठी:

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

## समस्यानिवारण

### कनेक्शन समस्या

**समस्या**: "कनेक्शन नाकारले" किंवा मॉडेल लोड होत नाहीत

**उपाय**:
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

### मॉडेल दिसत नाही

**समस्या**: Open WebUI च्या ड्रॉपडाउनमध्ये कोणतेही मॉडेल दिसत नाही

**डीबगिंगच्या पायऱ्या**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**निराकरण**: मॉडेल योग्य प्रकारे लोड झाले आहे याची खात्री करा:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker नेटवर्क समस्या

**समस्या**: `host.docker.internal` नाव शोधता येत नाही

**Windows उपाय**:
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

**पर्यायी पद्धत**: तुमच्या मशीनचा IP शोधा:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### कार्यक्षमतेच्या समस्या

**प्रतिसाद धीमे**:
1. मॉडेल GPU प्रवेग वापरत आहे याची खात्री करा: `foundry model ls`
2. सिस्टम संसाधने पुरेशी आहेत याची पडताळणी करा (RAM/GPU मेमरी)
3. चाचणीसाठी लहान मॉडेल वापरण्याचा विचार करा

**मेमरीच्या समस्या**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## वापर मार्गदर्शक

### मूलभूत चॅट

1. **मॉडेल निवडा**: ड्रॉपडाउनमधून निवडा (येथे Foundry Local मॉडेल्स दिसतात)
2. **संदेश टाइप करा**: तळाशी असलेले मजकूर इनपुट वापरा
3. **पाठवा**: Enter दाबा किंवा Send बटणावर क्लिक करा
4. **प्रतिसाद पहा**: प्रत्यक्ष वेळेत प्रवाहित प्रतिसाद पहा

### प्रगत सुविधा

**फाइल अपलोड**:
1. पेपरक्लिप चिन्हावर क्लिक करा
2. दस्तऐवज अपलोड करा (PDF, TXT इत्यादी)
3. मजकुराबद्दल प्रश्न विचारा
4. मॉडेल दस्तऐवजाचे विश्लेषण करून त्यावर आधारित प्रतिसाद देईल

**सानुकूल सिस्टम प्रॉम्प्ट**:
1. Settings → Personalization
2. सानुकूल सिस्टम प्रॉम्प्ट सेट करा
3. सातत्यपूर्ण AI व्यक्तिमत्त्व तयार करते/वर्तन

**संभाषण व्यवस्थापन**:
- **नवीन चॅट**: नवीन संभाषण सुरू करण्यासाठी "+" वर क्लिक करा
- **चॅट इतिहास**: साइडबारमधून मागील संभाषणांमध्ये प्रवेश करा
- **निर्यात करा**: चॅट इतिहास मजकूर म्हणून डाउनलोड करा/JSON

**मॉडेल तुलना**:
1. एकाच Open WebUI चे अनेक ब्राउझर टॅब उघडा
2. प्रत्येक टॅबमध्ये वेगवेगळी मॉडेल्स निवडा
3. एकाच प्रॉम्प्टवरील प्रतिसादांची तुलना करा

### एकत्रीकरण पद्धती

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

## उत्पादन वातावरणातील उपयोजन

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

### बहुवापरकर्ता सेटअप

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

### निरीक्षण आणि लॉगिंग

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## साफसफाई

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

## पुढील पायऱ्या

### सुधारणा कल्पना

1. **सानुकूल मॉडेल्स**: तुमची स्वतःची फाइन-ट्यून केलेली मॉडेल्स Foundry Local मध्ये जोडा
2. **API एकत्रीकरण**: Open WebUI फंक्शन्सद्वारे बाह्य API शी जोडा
3. **दस्तऐवज प्रक्रिया**: प्रगत RAG पाइपलाइन सेट करा
4. **बहुविध माध्यमे**: प्रतिमा विश्लेषणासाठी व्हिजन मॉडेल्स कॉन्फिगर करा

### विस्तारविषयक विचार

- **लोड संतुलन**: रिव्हर्स प्रॉक्सीमागे अनेक Foundry Local इन्स्टन्सेस
- **मॉडेल राउटिंग**: वेगवेगळ्या वापरांसाठी वेगवेगळी मॉडेल्स
- **संसाधन व्यवस्थापन**: समांतर वापरकर्त्यांसाठी GPU मेमरीचे ऑप्टिमायझेशन
- **बॅकअप धोरण**: संभाषण डेटा आणि कॉन्फिगरेशनचा नियमित बॅकअप

## संदर्भ

- [Open WebUI दस्तऐवजीकरण](https://docs.openwebui.com/)
- [Open WebUI GitHub रेपॉझिटरी](https://github.com/open-webui/open-webui)
- [Foundry Local दस्तऐवजीकरण](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker इंस्टॉलेशन मार्गदर्शक](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->