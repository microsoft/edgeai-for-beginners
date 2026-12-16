# Eksempel 04: Produksjonsklare chatapplikasjoner med Chainlit

Et omfattende eksempel som viser flere tilnærminger til å bygge produksjonsklare chatapplikasjoner med Microsoft Foundry Local, med moderne webgrensesnitt, strømmende svar og banebrytende nettleserteknologier.

## Dette er inkludert

- **🚀 Chainlit-chatapp** (`app.py`): Produksjonsklar chatapplikasjon med strømming
- **🌐 WebGPU-demo** (`webgpu-demo/`): Nettleserbasert AI-inferens med maskinvareakselerasjon
- **🎨 Open WebUI-integrasjon** (`open-webui-guide.md`): Profesjonelt grensesnitt som ligner ChatGPT
- **📚 Opplæringsnotatbok** (`chainlit_app.ipynb`): Interaktivt opplæringsmateriell

## Hurtigstart

### 1. Chainlit-chatapplikasjon

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Åpnes på: `http://localhost:8080`

### 2. WebGPU-nettleserdemo

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Åpnes på: `http://localhost:5173`

### 3. Konfigurering av Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Åpnes på: `http://localhost:3000`

## Arkitekturmønstre

### Beslutningsmatrise for lokalt kontra sky

| Scenario | Anbefaling | Begrunnelse |
|----------|----------------|--------|
| **Personvernfølsomme data** | 🏠 Lokalt (Foundry) | Data forlater aldri enheten |
| **Kompleks resonnering** | ☁️ Sky (Azure OpenAI) | Tilgang til større modeller |
| **Sanntidschat** | 🏠 Lokalt (Foundry) | Lavere forsinkelse, raskere svar |
| **Dokumentanalyse** | 🔄 Hybrid | Lokalt for uttrekk, sky for analyse |
| **Kodegenerering** | 🏠 Lokalt (Foundry) | Personvern + spesialiserte modeller |
| **Forskningsoppgaver** | ☁️ Sky (Azure OpenAI) | Trenger en bred kunnskapsbase |

### Sammenligning av teknologier

| Teknologi | Bruksområde | Fordeler | Ulemper |
|------------|----------|------|------|
| **Chainlit** | Python-utviklere, rask prototyping | Enkel konfigurering, støtte for strømming | Bare Python |
| **WebGPU** | Maksimalt personvern, bruk uten nett | Innebygd i nettleseren, ingen server nødvendig | Begrenset modellstørrelse |
| **Open WebUI** | Produksjonsdistribusjon, team | Profesjonelt grensesnitt, brukeradministrasjon | Krever Docker |

## Forutsetninger

- **Foundry Local**: Installert og kjører ([Last ned](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 til 3.13 med virtuelt miljø
- **Chainlit**: 2.12.0, installert fra `Module08/requirements.txt`
- **Modell**: En kompatibel lokal modell, for eksempel `qwen3-0.6b`
- **Nettleser**: Chrome/Edge med WebGPU-støtte for demoer
- **Docker**: For Open WebUI (valgfritt)

## Installasjon og konfigurering

### 1. Konfigurering av Python-miljø

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Konfigurering av Foundry Local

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

## Eksempelapplikasjoner

### Chainlit-chatapplikasjon

**Funksjoner:**
- 🚀 **Sanntidsstrømming**: Tokener vises etter hvert som de genereres
- 🛡️ **Robust feilhåndtering**: Problemfri degradering og gjenoppretting
- 🎨 **Moderne grensesnitt**: Profesjonelt chatgrensesnitt rett ut av esken
- 🔧 **Fleksibel konfigurering**: Miljøvariabler og automatisk gjenkjenning
- 📱 **Responsivt design**: Fungerer på stasjonære og mobile enheter

**Hurtigstart:**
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

### WebGPU-nettleserdemo

**Funksjoner:**
- 🌐 **AI innebygd i nettleseren**: Ingen server nødvendig, kjører helt i nettleseren
- ⚡ **WebGPU-akselerasjon**: Maskinvareakselerasjon når det er tilgjengelig
- 🔒 **Maksimalt personvern**: Data forlater aldri enheten din
- 🎯 **Ingen installasjon**: Fungerer i alle kompatible nettlesere
- 🔄 **Problemfri reservefunksjon**: Bruker CPU i stedet hvis WebGPU ikke er tilgjengelig

**Kjører:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI-integrasjon

**Funksjoner:**
- 🎨 **Grensesnitt som ligner ChatGPT**: Profesjonelt og velkjent grensesnitt
- 👥 **Støtte for flere brukere**: Brukerkontoer og samtalelogg
- 📁 **Filbehandling**: Last opp og analyser dokumenter
- 🔄 **Bytte av modell**: Enkelt å bytte mellom ulike modeller
- 🐳 **Docker-distribusjon**: Produksjonsklar, containerbasert konfigurering

**Hurtigkonfigurering:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Konfigurasjonsreferanse

### Miljøvariabler

| Variabel | Beskrivelse | Standard | Eksempel |
|----------|-------------|---------|----------|
| `MODEL` | Modellalias som skal brukes | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local-endepunkt | Oppdages automatisk | `http://localhost:<port>` |
| `API_KEY` | API-nøkkel (valgfritt for lokalt bruk) | `""` | `your-api-key` |

## Feilsøking

### Vanlige problemer

**Chainlit-applikasjon:**

1. **Tjenesten er ikke tilgjengelig:**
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

3. **Problemer med Python-miljøet:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU-demo:**

1. **WebGPU støttes ikke:**
   - Oppdater til Chrome/Edge 113+
   - Aktiver WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Kontroller GPU-status: `chrome://gpu`
   - Demoen bruker automatisk CPU som reserve

2. **Feil ved lasting av modell:**
   - Sørg for internettilkobling for nedlasting av modellen
   - Se etter CORS-feil i nettleserkonsollen
   - Kontroller at du bruker HTTP (ikke file://)

**Open WebUI:**

1. **Tilkobling avvist:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modeller vises ikke:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Valideringssjekkliste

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

## Avansert bruk

### Ytelsesoptimalisering

**Chainlit:**
- Bruk strømming for å gi en bedre opplevd ytelse
- Implementer tilkoblingspooling for høy samtidighet
- Bufre modellsvar for gjentatte spørringer
- Overvåk minnebruk ved lange samtalehistorikker

**WebGPU:**
- Bruk WebGPU for maksimalt personvern og høy hastighet
- Implementer modellkvantisering for mindre modeller
- Bruk Web Workers til bakgrunnsbehandling
- Bufre kompilerte modeller i nettleserlagringen

**Open WebUI:**
- Bruk vedvarende volumer for samtaleloggen
- Konfigurer ressursgrenser for Docker-containeren
- Implementer strategier for sikkerhetskopiering av brukerdata
- Konfigurer en omvendt proxy for SSL-terminering

### Integrasjonsmønstre

**Hybrid, lokalt/sky:**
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

**Multimodal datapipeline:**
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

## Produksjonsdistribusjon

### Sikkerhetshensyn

- **API-nøkler**: Bruk miljøvariabler, aldri hardkod verdier
- **Nettverk**: Bruk HTTPS i produksjon, og vurder VPN for teamtilgang
- **Tilgangskontroll**: Implementer autentisering for Open WebUI
- **Personvern for data**: Kontroller hvilke data som forblir lokale, og hvilke som sendes til skyen
- **Oppdateringer**: Hold Foundry Local og containere oppdatert

### Overvåking og vedlikehold

- **Tilstandskontroller**: Implementer overvåking av endepunkter
- **Logging**: Samle logger fra alle komponenter på ett sted
- **Måltall**: Følg med på svartider, feilrater og ressursbruk
- **Sikkerhetskopiering**: Regelmessig sikkerhetskopiering av samtaledata og konfigurasjoner

## Referanser og ressurser

### Dokumentasjon
- [Chainlit-dokumentasjon](https://docs.chainlit.io/) - Komplett veiledning til rammeverket
- [Foundry Local-dokumentasjon](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Offisiell Microsoft-dokumentasjon
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU-integrasjon
- [Open WebUI-dokumentasjon](https://docs.openwebui.com/) - Avansert konfigurering

### Eksempelfiler
- [`app.py`](../../../../../Module08/samples/04/app.py) - Produksjonsklar Chainlit-applikasjon
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Opplæringsnotatbok
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Nettleserbasert AI-inferens
- [`open-webui-guide.md`](./open-webui-guide.md) - Komplett konfigurering av Open WebUI

### Relaterte eksempler
- [Dokumentasjon for økt 4](../../04.CuttingEdgeModels.md) - Komplett veiledning til økten
- [Foundry Local-eksempler](https://github.com/microsoft/foundry-local/tree/main/samples) - Offisielle eksempler

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->