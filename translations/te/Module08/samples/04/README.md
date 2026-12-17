# నమూనా 04: Chainlitతో ప్రొడక్షన్ చాట్ అప్లికేషన్‌లు

Microsoft Foundry Localను ఉపయోగించి ప్రొడక్షన్‌కు సిద్ధమైన చాట్ అప్లికేషన్‌లను నిర్మించే పలు విధానాలను ప్రదర్శించే సమగ్ర నమూనా. ఇందులో ఆధునిక వెబ్ ఇంటర్‌ఫేస్‌లు, స్ట్రీమింగ్ ప్రతిస్పందనలు, అత్యాధునిక బ్రౌజర్ సాంకేతికతలు ఉన్నాయి.

## ఇందులో ఏముంది

- **🚀 Chainlit చాట్ యాప్** (`app.py`): స్ట్రీమింగ్‌తో కూడిన ప్రొడక్షన్‌కు సిద్ధమైన చాట్ అప్లికేషన్
- **🌐 WebGPU డెమో** (`webgpu-demo/`): హార్డ్‌వేర్ యాక్సిలరేషన్‌తో బ్రౌజర్ ఆధారిత AI ఇన్‌ఫరెన్స్
- **🎨 Open WebUI ఇంటిగ్రేషన్** (`open-webui-guide.md`): ChatGPT తరహా ప్రొఫెషనల్ ఇంటర్‌ఫేస్
- **📚 విద్యా నోట్‌బుక్** (`chainlit_app.ipynb`): ఇంటరాక్టివ్ అభ్యాస సామగ్రి

## త్వరిత ప్రారంభం

### 1. Chainlit చాట్ అప్లికేషన్

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

ఇక్కడ తెరుచుకుంటుంది: `http://localhost:8080`

### 2. WebGPU బ్రౌజర్ డెమో

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

ఇక్కడ తెరుచుకుంటుంది: `http://localhost:5173`

### 3. Open WebUI సెటప్

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

ఇక్కడ తెరుచుకుంటుంది: `http://localhost:3000`

## ఆర్కిటెక్చర్ నమూనాలు

### లోకల్ లేదా క్లౌడ్ నిర్ణయ పట్టిక

| సందర్భం | సిఫార్సు | కారణం |
|----------|----------------|--------|
| **గోప్యతకు సున్నితమైన డేటా** | 🏠 లోకల్ (Foundry) | డేటా పరికరాన్ని ఎప్పటికీ విడిచిపెట్టదు |
| **సంక్లిష్ట తర్కం** | ☁️ క్లౌడ్ (Azure OpenAI) | పెద్ద మోడళ్లను ఉపయోగించుకోవచ్చు |
| **రియల్-టైమ్ చాట్** | 🏠 లోకల్ (Foundry) | తక్కువ జాప్యం, వేగవంతమైన ప్రతిస్పందనలు |
| **పత్రాల విశ్లేషణ** | 🔄 హైబ్రిడ్ | సమాచార సేకరణకు లోకల్, విశ్లేషణకు క్లౌడ్ |
| **కోడ్ రూపొందించడం** | 🏠 లోకల్ (Foundry) | గోప్యత + ప్రత్యేక మోడళ్లు |
| **పరిశోధన పనులు** | ☁️ క్లౌడ్ (Azure OpenAI) | విస్తృత జ్ఞాన భాండారం అవసరం |

### సాంకేతికతల పోలిక

| సాంకేతికత | వినియోగ సందర్భం | ప్రయోజనాలు | లోపాలు |
|------------|----------|------|------|
| **Chainlit** | Python డెవలపర్లు, వేగవంతమైన ప్రోటోటైపింగ్ | సులభమైన సెటప్, స్ట్రీమింగ్ మద్దతు | Python మాత్రమే |
| **WebGPU** | గరిష్ఠ గోప్యత, ఆఫ్‌లైన్ సందర్భాలు | బ్రౌజర్‌లోనే పనిచేస్తుంది, సర్వర్ అవసరం లేదు | మోడల్ పరిమాణం పరిమితం |
| **Open WebUI** | ప్రొడక్షన్ డిప్లాయ్‌మెంట్, బృందాలు | ప్రొఫెషనల్ UI, వినియోగదారు నిర్వహణ | Docker అవసరం |

## ముందస్తు అవసరాలు

- **Foundry Local**: ఇన్‌స్టాల్ చేసి నడుస్తోంది ([డౌన్‌లోడ్](https://aka.ms/foundry-local-installer))
- **Python**: వర్చువల్ ఎన్విరాన్‌మెంట్‌తో 3.11 నుంచి 3.13 వరకు
- **Chainlit**: 2.12.0, ఇక్కడి నుంచి ఇన్‌స్టాల్ చేయబడింది `Module08/requirements.txt`
- **మోడల్**: దీనివంటి అనుకూలమైన లోకల్ మోడల్ `qwen3-0.6b`
- **బ్రౌజర్**: Chrome/డెమోల కోసం WebGPU మద్దతు ఉన్న Edge
- **Docker**: Open WebUI కోసం (ఐచ్ఛికం)

## ఇన్‌స్టాలేషన్ మరియు సెటప్

### 1. Python ఎన్విరాన్‌మెంట్ సెటప్

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local సెటప్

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

## నమూనా అప్లికేషన్‌లు

### Chainlit చాట్ అప్లికేషన్

**ఫీచర్లు:**
- 🚀 **రియల్-టైమ్ స్ట్రీమింగ్**: టోకెన్‌లు రూపొందినకొద్దీ కనిపిస్తాయి
- 🛡️ **దృఢమైన ఎర్రర్ నిర్వహణ**: సజావుగా కొనసాగింపు మరియు పునరుద్ధరణ
- 🎨 **ఆధునిక UI**: వెంటనే ఉపయోగించగల ప్రొఫెషనల్ చాట్ ఇంటర్‌ఫేస్
- 🔧 **అనువైన కాన్ఫిగరేషన్**: ఎన్విరాన్‌మెంట్ వేరియబుల్స్ మరియు ఆటో-డిటెక్షన్
- 📱 **అన్ని స్క్రీన్‌లకు అనుకూలించే డిజైన్**: డెస్క్‌టాప్ మరియు మొబైల్ పరికరాల్లో పనిచేస్తుంది

**త్వరిత ప్రారంభం:**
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

### WebGPU బ్రౌజర్ డెమో

**ఫీచర్లు:**
- 🌐 **బ్రౌజర్‌లోనే AI**: సర్వర్ అవసరం లేదు, పూర్తిగా బ్రౌజర్‌లోనే పనిచేస్తుంది
- ⚡ **WebGPU యాక్సిలరేషన్**: అందుబాటులో ఉన్నప్పుడు హార్డ్‌వేర్ యాక్సిలరేషన్
- 🔒 **గరిష్ఠ గోప్యత**: డేటా మీ పరికరాన్ని ఎప్పటికీ విడిచిపెట్టదు
- 🎯 **ఇన్‌స్టాలేషన్ అవసరం లేదు**: అనుకూలమైన ఏ బ్రౌజర్‌లోనైనా పనిచేస్తుంది
- 🔄 **సజావైన ప్రత్యామ్నాయ నిర్వహణ**: WebGPU అందుబాటులో లేకపోతే CPUకి మారుతుంది

**నడుపుతోంది:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI ఇంటిగ్రేషన్

**ఫీచర్లు:**
- 🎨 **ChatGPT తరహా ఇంటర్‌ఫేస్**: ప్రొఫెషనల్, సుపరిచితమైన UI
- 👥 **బహుళ వినియోగదారుల మద్దతు**: వినియోగదారు ఖాతాలు మరియు సంభాషణ చరిత్ర
- 📁 **ఫైల్ ప్రాసెసింగ్**: పత్రాలను అప్‌లోడ్ చేసి విశ్లేషించండి
- 🔄 **మోడల్ మార్పిడి**: వివిధ మోడళ్ల మధ్య సులభంగా మారండి
- 🐳 **Docker డిప్లాయ్‌మెంట్**: ప్రొడక్షన్‌కు సిద్ధమైన కంటైనర్ సెటప్

**త్వరిత సెటప్:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## కాన్ఫిగరేషన్ సూచిక

### ఎన్విరాన్‌మెంట్ వేరియబుల్స్

| వేరియబుల్ | వివరణ | డిఫాల్ట్ | ఉదాహరణ |
|----------|-------------|---------|----------|
| `MODEL` | ఉపయోగించాల్సిన మోడల్ అలియాస్ | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local ఎండ్‌పాయింట్ | ఆటోమేటిక్‌గా గుర్తించబడుతుంది | `http://localhost:<port>` |
| `API_KEY` | API కీ (లోకల్ వినియోగానికి ఐచ్ఛికం) | `""` | `your-api-key` |

## సమస్య పరిష్కారం

### సాధారణ సమస్యలు

**Chainlit అప్లికేషన్:**

1. **సేవ అందుబాటులో లేదు:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **పోర్ట్‌ల మధ్య విభేదాలు:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python ఎన్విరాన్‌మెంట్ సమస్యలు:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU డెమో:**

1. **WebGPUకు మద్దతు లేదు:**
   - Chromeకు అప్‌డేట్ చేయండి/Edge 113+
   - WebGPUను ప్రారంభించండి: `chrome://flags/#enable-unsafe-webgpu`
   - GPU స్థితిని తనిఖీ చేయండి: `chrome://gpu`
   - డెమో స్వయంచాలకంగా CPUకి మారుతుంది

2. **మోడల్ లోడింగ్ లోపాలు:**
   - మోడల్ డౌన్‌లోడ్ కోసం ఇంటర్నెట్ కనెక్షన్ ఉందని నిర్ధారించండి
   - CORS లోపాల కోసం బ్రౌజర్ కన్సోల్‌ను తనిఖీ చేయండి
   - HTTP ద్వారా అందిస్తున్నారని నిర్ధారించండి (file: ద్వారా కాదు//)

**Open WebUI:**

1. **కనెక్షన్ నిరాకరించబడింది:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **మోడళ్లు కనిపించడం లేదు:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### ధృవీకరణ తనిఖీ జాబితా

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

## అధునాతన వినియోగం

### పనితీరు మెరుగుదల

**Chainlit:**
- అనుభూతమయ్యే పనితీరును మెరుగుపరచడానికి స్ట్రీమింగ్ ఉపయోగించండి
- అధిక సమకాలీన వినియోగం కోసం కనెక్షన్ పూలింగ్ అమలు చేయండి
- పునరావృత ప్రశ్నల కోసం మోడల్ ప్రతిస్పందనలను కాష్ చేయండి
- పెద్ద సంభాషణ చరిత్రలతో మెమరీ వినియోగాన్ని పర్యవేక్షించండి

**WebGPU:**
- గరిష్ఠ గోప్యత మరియు వేగం కోసం WebGPU ఉపయోగించండి
- చిన్న మోడళ్ల కోసం మోడల్ క్వాంటైజేషన్ అమలు చేయండి
- బ్యాక్‌గ్రౌండ్ ప్రాసెసింగ్ కోసం Web Workers ఉపయోగించండి
- కంపైల్ చేసిన మోడళ్లను బ్రౌజర్ నిల్వలో కాష్ చేయండి

**Open WebUI:**
- సంభాషణ చరిత్ర కోసం నిలకడైన వాల్యూమ్‌లను ఉపయోగించండి
- Docker కంటైనర్‌కు వనరుల పరిమితులను కాన్ఫిగర్ చేయండి
- వినియోగదారు డేటా కోసం బ్యాకప్ వ్యూహాలను అమలు చేయండి
- SSL ముగింపు కోసం రివర్స్ ప్రాక్సీని సెటప్ చేయండి

### ఇంటిగ్రేషన్ నమూనాలు

**హైబ్రిడ్ లోకల్/క్లౌడ్:**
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

**బహుళ-మాధ్యమ పైప్‌లైన్:**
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

## ప్రొడక్షన్ డిప్లాయ్‌మెంట్

### భద్రతా అంశాలు

- **API కీలు**: ఎన్విరాన్‌మెంట్ వేరియబుల్స్ ఉపయోగించండి; కోడ్‌లో ఎప్పుడూ నేరుగా రాయవద్దు
- **నెట్‌వర్క్**: ప్రొడక్షన్‌లో HTTPS ఉపయోగించండి; బృందం యాక్సెస్ కోసం VPNను పరిగణించండి
- **యాక్సెస్ నియంత్రణ**: Open WebUI కోసం ప్రామాణీకరణ అమలు చేయండి
- **డేటా గోప్యత**: ఏ డేటా లోకల్‌లో ఉంటుందో, ఏది క్లౌడ్‌కు వెళ్తుందో తనిఖీ చేయండి
- **అప్‌డేట్‌లు**: Foundry Local మరియు కంటైనర్‌లను అప్‌డేట్‌గా ఉంచండి

### పర్యవేక్షణ మరియు నిర్వహణ

- **ఆరోగ్య తనిఖీలు**: ఎండ్‌పాయింట్ పర్యవేక్షణ అమలు చేయండి
- **లాగింగ్**: అన్ని భాగాల లాగ్‌లను ఒకేచోట చేర్చండి
- **మెట్రిక్‌లు**: ప్రతిస్పందన సమయాలు, లోపాల రేట్లు, వనరుల వినియోగాన్ని ట్రాక్ చేయండి
- **బ్యాకప్**: సంభాషణ డేటా మరియు కాన్ఫిగరేషన్‌లను క్రమం తప్పకుండా బ్యాకప్ చేయండి

## సూచనలు మరియు వనరులు

### డాక్యుమెంటేషన్
- [Chainlit డాక్యుమెంటేషన్](https://docs.chainlit.io/) - ఫ్రేమ్‌వర్క్‌కు సంబంధించిన పూర్తి గైడ్
- [Foundry Local డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Microsoft అధికారిక డాక్యుమెంటేషన్
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU ఇంటిగ్రేషన్
- [Open WebUI డాక్యుమెంటేషన్](https://docs.openwebui.com/) - అధునాతన కాన్ఫిగరేషన్

### నమూనా ఫైళ్లు
- [`app.py`](../../../../../Module08/samples/04/app.py) - ప్రొడక్షన్ Chainlit అప్లికేషన్
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - విద్యా నోట్‌బుక్
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - బ్రౌజర్ ఆధారిత AI ఇన్‌ఫరెన్స్
- [`open-webui-guide.md`](./open-webui-guide.md) - పూర్తి Open WebUI సెటప్

### సంబంధిత నమూనాలు
- [సెషన్ 4 డాక్యుమెంటేషన్](../../04.CuttingEdgeModels.md) - సెషన్‌కు సంబంధించిన పూర్తి గైడ్
- [Foundry Local నమూనాలు](https://github.com/microsoft/foundry-local/tree/main/samples) - అధికారిక నమూనాలు

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->