# Exempel 04: Produktionsklara chattapplikationer med Chainlit

Ett omfattande exempel som visar flera sätt att bygga produktionsklara chattapplikationer med Microsoft Foundry Local, med moderna webbgränssnitt, strömmande svar och avancerad webbläsarteknik.

## Det här ingår

- **🚀 Chainlit-chattapp** (`app.py`): Produktionsklar chattapplikation med strömmande svar
- **🌐 WebGPU-demo** (`webgpu-demo/`): Webbläsarbaserad AI-inferens med hårdvaruacceleration
- **🎨 Open WebUI-integration** (`open-webui-guide.md`): Professionellt gränssnitt i ChatGPT-stil
- **📚 Pedagogisk anteckningsbok** (`chainlit_app.ipynb`): Interaktivt utbildningsmaterial

## Snabbstart

### 1. Chainlit-chattapplikation

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Öppnas på: `http://localhost:8080`

### 2. WebGPU-webbläsardemo

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Öppnas på: `http://localhost:5173`

### 3. Konfigurera Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Öppnas på: `http://localhost:3000`

## Arkitekturmönster

### Beslutstabell: lokalt eller molnet

| Scenario | Rekommendation | Orsak |
|----------|----------------|--------|
| **Känsliga personuppgifter** | 🏠 Lokalt (Foundry) | Data lämnar aldrig enheten |
| **Komplexa resonemang** | ☁️ Molnet (Azure OpenAI) | Åtkomst till större modeller |
| **Chatt i realtid** | 🏠 Lokalt (Foundry) | Lägre latens, snabbare svar |
| **Dokumentanalys** | 🔄 Hybrid | Lokalt för extrahering, molnet för analys |
| **Kodgenerering** | 🏠 Lokalt (Foundry) | Sekretess + specialiserade modeller |
| **Forskningsuppgifter** | ☁️ Molnet (Azure OpenAI) | Behöver en bred kunskapsbas |

### Teknikjämförelse

| Teknik | Användningsområde | Fördelar | Nackdelar |
|------------|----------|------|------|
| **Chainlit** | Python-utvecklare, snabb prototypframtagning | Enkel konfiguration, stöd för strömning | Endast Python |
| **WebGPU** | Maximal sekretess, scenarier utan internetanslutning | Inbyggt i webbläsaren, ingen server behövs | Begränsad modellstorlek |
| **Open WebUI** | Produktionsdriftsättning, team | Professionellt gränssnitt, användarhantering | Kräver Docker |

## Förutsättningar

- **Foundry Local**: Installerat och igång ([Ladda ned](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 till 3.13 med virtuell miljö
- **Chainlit**: 2.12.0, installerat från `Module08/requirements.txt`
- **Modell**: En kompatibel lokal modell, till exempel `qwen3-0.6b`
- **Webbläsare**: Chrome/Edge med WebGPU-stöd för demonstrationer
- **Docker**: För Open WebUI (valfritt)

## Installation och konfiguration

### 1. Konfigurera Python-miljön

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Konfigurera Foundry Local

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

## Exempelapplikationer

### Chainlit-chattapplikation

**Funktioner:**
- 🚀 **Strömning i realtid**: Token visas allt eftersom de genereras
- 🛡️ **Robust felhantering**: Smidig degradering och återhämtning
- 🎨 **Modernt gränssnitt**: Professionellt chattgränssnitt direkt ur lådan
- 🔧 **Flexibel konfiguration**: Miljövariabler och automatisk identifiering
- 📱 **Responsiv design**: Fungerar på datorer och mobila enheter

**Snabbstart:**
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

### WebGPU-webbläsardemo

**Funktioner:**
- 🌐 **AI inbyggd i webbläsaren**: Ingen server krävs, körs helt i webbläsaren
- ⚡ **WebGPU-acceleration**: Hårdvaruacceleration när den är tillgänglig
- 🔒 **Maximal sekretess**: Data lämnar aldrig din enhet
- 🎯 **Ingen installation**: Fungerar i alla kompatibla webbläsare
- 🔄 **Smidig reservlösning**: Använder CPU:n om WebGPU inte är tillgängligt

**Köra:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI-integration

**Funktioner:**
- 🎨 **Gränssnitt i ChatGPT-stil**: Professionellt och välbekant gränssnitt
- 👥 **Stöd för flera användare**: Användarkonton och konversationshistorik
- 📁 **Filhantering**: Ladda upp och analysera dokument
- 🔄 **Byta modell**: Enkelt att växla mellan olika modeller
- 🐳 **Docker-driftsättning**: Produktionsklar containerbaserad konfiguration

**Snabb konfiguration:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Konfigurationsreferens

### Miljövariabler

| Variabel | Beskrivning | Standardvärde | Exempel |
|----------|-------------|---------|----------|
| `MODEL` | Modellalias som ska användas | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local-slutpunkt | Identifieras automatiskt | `http://localhost:<port>` |
| `API_KEY` | API-nyckel (valfritt för lokal användning) | `""` | `your-api-key` |

## Felsökning

### Vanliga problem

**Chainlit-applikation:**

1. **Tjänsten är inte tillgänglig:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Portkonflikter:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Problem med Python-miljön:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU-demo:**

1. **WebGPU stöds inte:**
   - Uppdatera till Chrome/Edge 113+
   - Aktivera WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Kontrollera GPU-status: `chrome://gpu`
   - Demot växlar automatiskt till CPU

2. **Fel vid inläsning av modell:**
   - Kontrollera att internetanslutningen fungerar för nedladdning av modellen
   - Kontrollera webbläsarkonsolen efter CORS-fel
   - Kontrollera att du använder HTTP (inte file://)

**Open WebUI:**

1. **Anslutningen nekades:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modeller visas inte:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Valideringschecklista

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

## Avancerad användning

### Prestandaoptimering

**Chainlit:**
- Använd strömning för att förbättra den upplevda prestandan
- Implementera anslutningspoolning för hög samtidighet
- Cachelagra modellsvar för återkommande frågor
- Övervaka minnesanvändningen vid långa konversationshistoriker

**WebGPU:**
- Använd WebGPU för maximal sekretess och hastighet
- Implementera modellkvantisering för mindre modeller
- Använd Web Workers för bakgrundsbearbetning
- Cachelagra kompilerade modeller i webbläsarens lagring

**Open WebUI:**
- Använd beständiga volymer för konversationshistorik
- Konfigurera resursbegränsningar för Docker-containern
- Implementera strategier för säkerhetskopiering av användardata
- Konfigurera en omvänd proxy för SSL-terminering

### Integrationsmönster

**Hybrid: lokalt/molnet:**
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

**Multimodal pipeline:**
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

## Produktionsdriftsättning

### Säkerhetsöverväganden

- **API-nycklar**: Använd miljövariabler, hårdkoda aldrig
- **Nätverk**: Använd HTTPS i produktion och överväg VPN för teamåtkomst
- **Åtkomstkontroll**: Implementera autentisering för Open WebUI
- **Datasekretess**: Granska vilka data som stannar lokalt respektive skickas till molnet
- **Uppdateringar**: Håll Foundry Local och containrar uppdaterade

### Övervakning och underhåll

- **Hälsokontroller**: Implementera övervakning av slutpunkter
- **Loggning**: Samla loggar från alla komponenter centralt
- **Mätvärden**: Följ svarstider, felfrekvenser och resursanvändning
- **Säkerhetskopiering**: Regelbunden säkerhetskopiering av konversationsdata och konfigurationer

## Referenser och resurser

### Dokumentation
- [Chainlit-dokumentation](https://docs.chainlit.io/) - Fullständig ramverksguide
- [Foundry Local-dokumentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Officiell Microsoft-dokumentation
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU-integration
- [Open WebUI-dokumentation](https://docs.openwebui.com/) - Avancerad konfiguration

### Exempelfiler
- [`app.py`](../../../../../Module08/samples/04/app.py) - Produktionsklar Chainlit-applikation
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Pedagogisk anteckningsbok
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Webbläsarbaserad AI-inferens
- [`open-webui-guide.md`](./open-webui-guide.md) - Fullständig konfiguration av Open WebUI

### Relaterade exempel
- [Dokumentation för session 4](../../04.CuttingEdgeModels.md) - Fullständig sessionsguide
- [Foundry Local-exempel](https://github.com/microsoft/foundry-local/tree/main/samples) - Officiella exempel

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->