# Voorbeeld 04: productieklare chattoepassingen met Chainlit

Een uitgebreid voorbeeld met verschillende manieren om productieklare chattoepassingen te bouwen met Microsoft Foundry Local, met moderne webinterfaces, gestreamde antwoorden en geavanceerde browsertechnologieën.

## Wat is inbegrepen

- **🚀 Chainlit-chatapp** (`app.py`): productieklare chattoepassing met streaming
- **🌐 WebGPU-demo** (`webgpu-demo/`): browsergebaseerde AI-inferentie met hardwareversnelling
- **🎨 Open WebUI-integratie** (`open-webui-guide.md`): professionele interface vergelijkbaar met ChatGPT
- **📚 Educatief notebook** (`chainlit_app.ipynb`): interactief lesmateriaal

## Snel aan de slag

### 1. Chainlit-chattoepassing

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Wordt geopend op: `http://localhost:8080`

### 2. WebGPU-browserdemo

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Wordt geopend op: `http://localhost:5173`

### 3. Open WebUI instellen

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Wordt geopend op: `http://localhost:3000`

## Architectuurpatronen

### Beslismatrix: lokaal versus cloud

| Scenario | Aanbeveling | Reden |
|----------|----------------|--------|
| **Privacygevoelige gegevens** | 🏠 Lokaal (Foundry) | Gegevens verlaten het apparaat nooit |
| **Complex redeneren** | ☁️ Cloud (Azure OpenAI) | Toegang tot grotere modellen |
| **Realtime chat** | 🏠 Lokaal (Foundry) | Lagere latentie, snellere antwoorden |
| **Documentanalyse** | 🔄 Hybride | Lokaal voor extractie, cloud voor analyse |
| **Code genereren** | 🏠 Lokaal (Foundry) | Privacy + gespecialiseerde modellen |
| **Onderzoekstaken** | ☁️ Cloud (Azure OpenAI) | Brede kennisbasis vereist |

### Technologievergelijking

| Technologie | Gebruiksscenario | Voordelen | Nadelen |
|------------|----------|------|------|
| **Chainlit** | Python-ontwikkelaars, snelle prototyping | Eenvoudig in te stellen, ondersteunt streaming | Alleen Python |
| **WebGPU** | Maximale privacy, offline scenario's | Browsernative, geen server nodig | Beperkte modelgrootte |
| **Open WebUI** | Productie-implementatie, teams | Professionele interface, gebruikersbeheer | Docker vereist |

## Vereisten

- **Foundry Local**: Geïnstalleerd en actief ([Downloaden](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 tot 3.13 met virtuele omgeving
- **Chainlit**: 2.12.0, geïnstalleerd via `Module08/requirements.txt`
- **Model**: Een compatibel lokaal model, zoals `qwen3-0.6b`
- **Browser**: Chrome/Edge met WebGPU-ondersteuning voor demo's
- **Docker**: Voor Open WebUI (optioneel)

## Installatie en configuratie

### 1. Python-omgeving instellen

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local instellen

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

## Voorbeeldtoepassingen

### Chainlit-chattoepassing

**Functies:**
- 🚀 **Realtime streaming**: Tokens verschijnen terwijl ze worden gegenereerd
- 🛡️ **Robuuste foutafhandeling**: Geleidelijke terugval en herstel
- 🎨 **Moderne interface**: Professionele chatinterface, direct klaar voor gebruik
- 🔧 **Flexibele configuratie**: Omgevingsvariabelen en automatische detectie
- 📱 **Responsief ontwerp**: Werkt op desktop en mobiele apparaten

**Snel aan de slag:**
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

### WebGPU-browserdemo

**Functies:**
- 🌐 **Browsernative AI**: Geen server vereist; draait volledig in de browser
- ⚡ **WebGPU-versnelling**: Hardwareversnelling wanneer beschikbaar
- 🔒 **Maximale privacy**: Gegevens verlaten uw apparaat nooit
- 🎯 **Geen installatie**: Werkt in elke compatibele browser
- 🔄 **Geleidelijke terugval**: Schakelt over op de CPU als WebGPU niet beschikbaar is

**Uitvoeren:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI-integratie

**Functies:**
- 🎨 **Interface vergelijkbaar met ChatGPT**: Professionele, vertrouwde interface
- 👥 **Ondersteuning voor meerdere gebruikers**: Gebruikersaccounts en gespreksgeschiedenis
- 📁 **Bestandsverwerking**: Documenten uploaden en analyseren
- 🔄 **Van model wisselen**: Eenvoudig wisselen tussen verschillende modellen
- 🐳 **Implementatie met Docker**: Productieklaar gecontaineriseerd installatiepakket

**Snel instellen:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Configuratiereferentie

### Omgevingsvariabelen

| Variabele | Beschrijving | Standaard | Voorbeeld |
|----------|-------------|---------|----------|
| `MODEL` | Te gebruiken modelalias | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local-eindpunt | Automatisch gedetecteerd | `http://localhost:<port>` |
| `API_KEY` | API-sleutel (optioneel voor lokaal gebruik) | `""` | `your-api-key` |

## Probleemoplossing

### Veelvoorkomende problemen

**Chainlit-toepassing:**

1. **Service niet beschikbaar:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Poortconflicten:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Problemen met de Python-omgeving:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU-demo:**

1. **WebGPU wordt niet ondersteund:**
   - Werk Chrome bij naar/Edge 113+
   - WebGPU inschakelen: `chrome://flags/#enable-unsafe-webgpu`
   - GPU-status controleren: `chrome://gpu`
   - De demo schakelt automatisch over op de CPU

2. **Fouten bij het laden van modellen:**
   - Zorg voor een internetverbinding om het model te downloaden
   - Controleer de browserconsole op CORS-fouten
   - Controleer of u de toepassing via HTTP aanbiedt (niet via file://)

**Open WebUI:**

1. **Verbinding geweigerd:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modellen worden niet weergegeven:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Validatiechecklist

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

## Geavanceerd gebruik

### Prestatieoptimalisatie

**Chainlit:**
- Gebruik streaming voor betere ervaren prestaties
- Implementeer verbindingspooling voor hoge gelijktijdigheid
- Cache modelantwoorden voor herhaalde vragen
- Houd het geheugengebruik in de gaten bij lange gespreksgeschiedenissen

**WebGPU:**
- Gebruik WebGPU voor maximale privacy en snelheid
- Implementeer modelkwantisering voor kleinere modellen
- Gebruik Web Workers voor achtergrondverwerking
- Cache gecompileerde modellen in browseropslag

**Open WebUI:**
- Gebruik persistente volumes voor de gespreksgeschiedenis
- Configureer resourcelimieten voor de Docker-container
- Implementeer back-upstrategieën voor gebruikersgegevens
- Stel een reverseproxy in voor SSL-beëindiging

### Integratiepatronen

**Hybride lokaal/cloud:**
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

**Multimodale pijplijn:**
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

## Productie-implementatie

### Beveiligingsoverwegingen

- **API-sleutels**: Gebruik omgevingsvariabelen; hardcode ze nooit
- **Netwerk**: Gebruik HTTPS in productie en overweeg een VPN voor teamtoegang
- **Toegangsbeheer**: Implementeer verificatie voor Open WebUI
- **Gegevensprivacy**: Controleer welke gegevens lokaal blijven en welke naar de cloud gaan
- **Updates**: Houd Foundry Local en containers up-to-date

### Monitoring en onderhoud

- **Statuscontroles**: Implementeer endpointmonitoring
- **Logboekregistratie**: Centraliseer logboeken van alle componenten
- **Metrieken**: Houd reactietijden, foutpercentages en resourcegebruik bij
- **Back-up**: Maak regelmatig een back-up van gespreksgegevens en configuraties

## Naslagmateriaal en bronnen

### Documentatie
- [Chainlit-documentatie](https://docs.chainlit.io/) - Volledige frameworkhandleiding
- [Foundry Local-documentatie](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Officiële Microsoft-documentatie
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU-integratie
- [Open WebUI-documentatie](https://docs.openwebui.com/) - Geavanceerde configuratie

### Voorbeeldbestanden
- [`app.py`](../../../../../Module08/samples/04/app.py) - Productieklare Chainlit-toepassing
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Educatief notebook
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Browsergebaseerde AI-inferentie
- [`open-webui-guide.md`](./open-webui-guide.md) - Volledige configuratie van Open WebUI

### Verwante voorbeelden
- [Documentatie van sessie 4](../../04.CuttingEdgeModels.md) - Volledige sessiehandleiding
- [Foundry Local-voorbeelden](https://github.com/microsoft/foundry-local/tree/main/samples) - Officiële voorbeelden

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->