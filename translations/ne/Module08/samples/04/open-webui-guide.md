# Open WebUI + Foundry Local एकीकरण मार्गदर्शिका

यो मार्गदर्शिकाले तपाईंका स्थानीय AI मोडेलहरूद्वारा सञ्चालित व्यावसायिक ChatGPT-जस्तो इन्टरफेसका लागि Open WebUI लाई Microsoft Foundry Local सँग कसरी जोड्ने भनेर देखाउँछ।

## अवलोकन

Open WebUI ले आधुनिक, प्रयोगमैत्री च्याट इन्टरफेस प्रदान गर्छ, जुन OpenAI-सँग मिल्ने कुनै पनि API मा जडान हुन सक्छ। यसलाई Foundry Local सँग जोडेर तपाईंले यी सुविधाहरू पाउनुहुन्छ:

- **व्यावसायिक UI**: आधुनिक डिजाइनसहित ChatGPT-जस्तो इन्टरफेस
- **स्थानीय गोपनीयता**: सबै प्रशोधन तपाईंको उपकरणमै हुन्छ
- **मोडेल परिवर्तन**: विभिन्न स्थानीय मोडेलहरूबीच सजिलै परिवर्तन गर्न सकिने
- **संवादको इतिहास**: स्थायी च्याट इतिहास र सन्दर्भ
- **फाइल अपलोड**: कागजात विश्लेषण र फाइल प्रशोधनका सुविधाहरू
- **अनुकूलित व्यक्तित्वहरू**: सिस्टम प्रम्प्ट र भूमिका अनुकूलन

## पूर्वापेक्षाहरू

### आवश्यक सफ्टवेयर

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### मोडेल लोड गर्नुहोस्

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## छिटो सेटअप (सिफारिस गरिएको)

### चरण १: Docker प्रयोग गरेर Open WebUI चलाउनुहोस्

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

### चरण २: प्रारम्भिक सेटअप

1. **ब्राउजर खोल्नुहोस्**: यहाँ जानुहोस् `http://localhost:3000`
2. **खाता सिर्जना गर्नुहोस्**: प्रशासक प्रयोगकर्ता सेटअप गर्नुहोस् (पहिलो प्रयोगकर्ता प्रशासक बन्छ)
3. **जडान जाँच गर्नुहोस्**: मोडेलहरू स्वतः ड्रपडाउनमा देखिनुपर्छ

### चरण ३: जडान परीक्षण गर्नुहोस्

1. ड्रपडाउनबाट आफ्नो मोडेल छान्नुहोस् (उदाहरणका लागि, "qwen3-0.6b")
2. परीक्षण सन्देश टाइप गर्नुहोस्: "नमस्ते! के तपाईं आफ्नो परिचय दिन सक्नुहुन्छ?"
3. तपाईंले आफ्नो स्थानीय मोडेलबाट क्रमिक रूपमा आउने जवाफ देख्नुपर्छ

## उन्नत कन्फिगरेसन

### वातावरण चरहरू

| चर | उद्देश्य | पूर्वनिर्धारित | उदाहरण |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local अन्तबिन्दु | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API कुञ्जी (आवश्यक छ, तर स्थानीय रूपमा प्रयोग हुँदैन) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | सत्र इन्क्रिप्सन कुञ्जी | स्वतः उत्पन्न हुन्छ | `your-secret-key` |
| `ENABLE_SIGNUP` | नयाँ प्रयोगकर्ता दर्ता गर्न अनुमति दिनुहोस् | `True` | `False` |

### म्यानुअल कन्फिगरेसन (वैकल्पिक)

यदि वातावरण चरहरूले काम गरेनन् भने, म्यानुअल रूपमा कन्फिगर गर्नुहोस्:

1. **Settings खोल्नुहोस्**: Settings मा क्लिक गर्नुहोस् (गियर आइकन)
2. **Connections मा जानुहोस्**: Settings → Connections → OpenAI
3. **API विवरण सेट गर्नुहोस्**:
   - API Base URL: `http://host.docker.internal:<port>/v1`
   - API Key: `foundry-local-key` (कुनै पनि मानले काम गर्छ)
4. **सुरक्षित गर्नुहोस् र परीक्षण गर्नुहोस्**: "Save" मा क्लिक गर्नुहोस्, त्यसपछि कुनै मोडेलबाट परीक्षण गर्नुहोस्

### स्थायी डेटा भण्डारण

संवाद र सेटिङहरू स्थायी रूपमा सुरक्षित गर्न:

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

### जडानसम्बन्धी समस्याहरू

**समस्या**: ""जडान अस्वीकार गरियो" वा मोडेलहरू लोड हुँदैनन्

**समाधानहरू**:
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

### मोडेल देखा पर्दैन

**समस्या**: Open WebUI को ड्रपडाउनमा कुनै मोडेल देखिँदैन

**डिबग गर्ने चरणहरू**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**समाधान**: मोडेल ठीकसँग लोड भएको सुनिश्चित गर्नुहोस्:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker नेटवर्कसम्बन्धी समस्याहरू

**समस्या**: `host.docker.internal` समाधान भइरहेको छैन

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

**वैकल्पिक**: आफ्नो मेसिनको IP पत्ता लगाउनुहोस्:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### कार्यक्षमतासम्बन्धी समस्याहरू

**ढिलो जवाफहरू**:
1. मोडेलले GPU एक्सेलेरेसन प्रयोग गरिरहेको छ कि छैन जाँच गर्नुहोस्: `foundry model ls`
2. पर्याप्त सिस्टम स्रोतहरू उपलब्ध छन् भनी सुनिश्चित गर्नुहोस् (RAM/GPU मेमोरी)
3. परीक्षणका लागि सानो मोडेल प्रयोग गर्ने विचार गर्नुहोस्

**मेमोरीसम्बन्धी समस्याहरू**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## प्रयोग मार्गदर्शिका

### आधारभूत च्याट

1. **मोडेल छान्नुहोस्**: ड्रपडाउनबाट छान्नुहोस् (Foundry Local का मोडेलहरू देखाउँछ)
2. **सन्देश टाइप गर्नुहोस्**: तलको पाठ इनपुट प्रयोग गर्नुहोस्
3. **पठाउनुहोस्**: Enter थिच्नुहोस् वा Send बटनमा क्लिक गर्नुहोस्
4. **जवाफ हेर्नुहोस्**: वास्तविक समयमा क्रमिक रूपमा आउने जवाफ हेर्नुहोस्

### उन्नत सुविधाहरू

**फाइल अपलोड**:
1. पेपरक्लिप आइकनमा क्लिक गर्नुहोस्
2. कागजात अपलोड गर्नुहोस् (PDF, TXT आदि)
3. सामग्रीबारे प्रश्न सोध्नुहोस्
4. मोडेलले कागजातको आधारमा विश्लेषण गरेर जवाफ दिनेछ

**अनुकूलित सिस्टम प्रम्प्टहरू**:
1. Settings → Personalization
2. अनुकूलित सिस्टम प्रम्प्ट सेट गर्नुहोस्
3. एकरूप AI व्यक्तित्व/र व्यवहार सिर्जना गर्छ

**संवाद व्यवस्थापन**:
- **नयाँ च्याट**: नयाँ संवाद सुरु गर्न "+" मा क्लिक गर्नुहोस्
- **च्याट इतिहास**: साइडबारबाट अघिल्ला संवादहरू हेर्नुहोस्
- **निर्यात**: च्याट इतिहासलाई पाठका रूपमा डाउनलोड गर्नुहोस्/JSON

**मोडेल तुलना**:
1. एउटै Open WebUI का धेरै ब्राउजर ट्याब खोल्नुहोस्
2. प्रत्येक ट्याबमा फरक मोडेल छान्नुहोस्
3. एउटै प्रम्प्टका जवाफहरू तुलना गर्नुहोस्

### एकीकरणका ढाँचाहरू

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

## उत्पादनमा परिनियोजन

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

### बहु-प्रयोगकर्ता सेटअप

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

### अनुगमन र लगिङ

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## सफाइ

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

## अर्का चरणहरू

### सुधारका विचारहरू

1. **अनुकूलित मोडेलहरू**: Foundry Local मा आफ्नै फाइन-ट्युन गरिएका मोडेलहरू थप्नुहोस्
2. **API एकीकरण**: Open WebUI का फङ्सनमार्फत बाह्य API हरूसँग जडान गर्नुहोस्
3. **कागजात प्रशोधन**: उन्नत RAG पाइपलाइनहरू सेटअप गर्नुहोस्
4. **बहु-मोडल**: छवि विश्लेषणका लागि भिजन मोडेलहरू कन्फिगर गर्नुहोस्

### स्केलिङसम्बन्धी विचारहरू

- **लोड ब्यालेन्सिङ**: रिभर्स प्रोक्सी पछाडि Foundry Local का धेरै इन्स्ट्यान्सहरू
- **मोडेल रुटिङ**: विभिन्न प्रयोगका लागि फरक मोडेलहरू
- **स्रोत व्यवस्थापन**: एकैसाथ प्रयोगकर्ताहरूका लागि GPU मेमोरी अनुकूलन
- **ब्याकअप रणनीति**: संवाद डेटा र कन्फिगरेसनहरूको नियमित ब्याकअप

## सन्दर्भहरू

- [Open WebUI दस्तावेजीकरण](https://docs.openwebui.com/)
- [Open WebUI GitHub भण्डार](https://github.com/open-webui/open-webui)
- [Foundry Local दस्तावेजीकरण](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker स्थापना मार्गदर्शिका](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->