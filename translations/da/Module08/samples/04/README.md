# Eksempel 04: Produktionsklare chatapplikationer med Chainlit

Et omfattende eksempel, der demonstrerer flere metoder til at bygge produktionsklare chatapplikationer med Microsoft Foundry Local, moderne webgrænseflader, streamede svar og avancerede browserteknologier.

## Dette er inkluderet

- **🚀 Chainlit-chatapp** (`app.py`): Produktionsklar chatapplikation med streaming
- **🌐 WebGPU-demo** (`webgpu-demo/`): Browserbaseret AI-inferens med hardwareacceleration
- **🎨 Open WebUI-integration** (`open-webui-guide.md`): Professionel grænseflade, der minder om ChatGPT
- **📚 Undervisningsnotesbog** (`chainlit_app.ipynb`): Interaktivt undervisningsmateriale

## Hurtig start

### 1. Chainlit-chatapplikation

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Åbnes på: `http://localhost:8080`

### 2. WebGPU-browserdemo

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Åbnes på: `http://localhost:5173`

### 3. Konfiguration af Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Åbnes på: `http://localhost:3000`

## Arkitekturmønstre

### Beslutningsmatrix: lokalt eller i skyen

| Scenarie | Anbefaling | Begrundelse |
|----------|----------------|--------|
| **Følsomme data** | 🏠 Lokalt (Foundry) | Data forlader aldrig enheden |
| **Komplekse ræsonnementer** | ☁️ Skyen (Azure OpenAI) | Adgang til større modeller |
| **Chat i realtid** | 🏠 Lokalt (Foundry) | Lavere latenstid og hurtigere svar |
| **Dokumentanalyse** | 🔄 Hybrid | Lokalt til udtræk, skyen til analyse |
| **Kodegenerering** | 🏠 Lokalt (Foundry) | Privatliv + specialiserede modeller |
| **Forskningsopgaver** | ☁️ Skyen (Azure OpenAI) | Kræver en bred vidensbase |

### Sammenligning af teknologier

| Teknologi | Anvendelse | Fordele | Ulemper |
|------------|----------|------|------|
| **Chainlit** | Python-udviklere, hurtig prototyping | Nem opsætning, understøttelse af streaming | Kun Python |
| **WebGPU** | Maksimalt privatliv, offlinebrug | Indbygget i browseren, ingen server nødvendig | Begrænset modelstørrelse |
| **Open WebUI** | Produktionsudrulning, teams | Professionel brugergrænseflade, brugeradministration | Kræver Docker |

## Forudsætninger

- **Foundry Local**: Installeret og kører ([Download](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 til 3.13 med virtuelt miljø
- **Chainlit**: 2.12.0, installeret fra `Module08/requirements.txt`
- **Model**: En kompatibel lokal model, f.eks. `qwen3-0.6b`
- **Browser**: Chrome/Edge med WebGPU-understøttelse til demoer
- **Docker**: Til Open WebUI (valgfrit)

## Installation og opsætning

### 1. Opsætning af Python-miljø

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Opsætning af Foundry Local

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

## Eksempelapplikationer

### Chainlit-chatapplikation

**Funktioner:**
- 🚀 **Streaming i realtid**: Tokens vises, efterhånden som de genereres
- 🛡️ **Robust fejlhåndtering**: Problemfri degradering og genoprettelse
- 🎨 **Moderne brugergrænseflade**: Professionel chatgrænseflade direkte fra start
- 🔧 **Fleksibel konfiguration**: Miljøvariabler og automatisk registrering
- 📱 **Responsivt design**: Fungerer på computere og mobilenheder

**Hurtig start:**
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

**Funktioner:**
- 🌐 **AI indbygget i browseren**: Ingen server nødvendig, kører udelukkende i browseren
- ⚡ **WebGPU-acceleration**: Hardwareacceleration, når den er tilgængelig
- 🔒 **Maksimalt privatliv**: Data forlader aldrig din enhed
- 🎯 **Ingen installation**: Fungerer i alle kompatible browsere
- 🔄 **Problemfri reservefunktion**: Bruger CPU'en, hvis WebGPU ikke er tilgængelig

**Kørsel:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI-integration

**Funktioner:**
- 🎨 **ChatGPT-lignende grænseflade**: Professionel og velkendt brugergrænseflade
- 👥 **Understøttelse af flere brugere**: Brugerkonti og samtalehistorik
- 📁 **Filbehandling**: Upload og analysér dokumenter
- 🔄 **Skift mellem modeller**: Nem overgang mellem forskellige modeller
- 🐳 **Docker-udrulning**: Produktionsklar opsætning i containere

**Hurtig opsætning:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Konfigurationsreference

### Miljøvariabler

| Variabel | Beskrivelse | Standard | Eksempel |
|----------|-------------|---------|----------|
| `MODEL` | Modelalias, der skal bruges | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local-slutpunkt | Registreres automatisk | `http://localhost:<port>` |
| `API_KEY` | API-nøgle (valgfrit ved lokal brug) | `""` | `your-api-key` |

## Fejlfinding

### Almindelige problemer

**Chainlit-applikation:**

1. **Tjenesten er ikke tilgængelig:**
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

1. **WebGPU understøttes ikke:**
   - Opdatér til Chrome/Edge 113+
   - Aktivér WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Kontrollér GPU-status: `chrome://gpu`
   - Demoen skifter automatisk til CPU

2. **Fejl ved indlæsning af modeller:**
   - Sørg for internetforbindelse, så modellen kan downloades
   - Se efter CORS-fejl i browserens konsol
   - Kontrollér, at du bruger HTTP (ikke file://)

**Open WebUI:**

1. **Forbindelsen blev afvist:**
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

### Valideringstjekliste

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

## Avanceret brug

### Optimering af ydeevne

**Chainlit:**
- Brug streaming for at opleve hurtigere svartider
- Implementér forbindelsespuljer ved høj samtidighed
- Cachelagr modellsvar på gentagne forespørgsler
- Overvåg hukommelsesforbruget ved lange samtalehistorikker

**WebGPU:**
- Brug WebGPU for maksimalt privatliv og hastighed
- Implementér modelkvantisering for mindre modeller
- Brug Web Workers til baggrundsbehandling
- Cachelagr kompilerede modeller i browserens lager

**Open WebUI:**
- Brug permanente diskenheder til samtalehistorikken
- Konfigurér ressourcegrænser for Docker-containeren
- Implementér strategier til sikkerhedskopiering af brugerdata
- Opsæt en reverseproxy til SSL-afslutning

### Integrationsmønstre

**Hybrid lokalt/i skyen:**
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

## Produktionsudrulning

### Sikkerhedsovervejelser

- **API-nøgler**: Brug miljøvariabler; hardkod dem aldrig
- **Netværk**: Brug HTTPS i produktion, og overvej VPN til teamadgang
- **Adgangskontrol**: Implementér godkendelse for Open WebUI
- **Databeskyttelse**: Gennemgå, hvilke data der forbliver lokalt, og hvilke der sendes til skyen
- **Opdateringer**: Hold Foundry Local og containere opdaterede

### Overvågning og vedligeholdelse

- **Tilstandstjek**: Implementér overvågning af slutpunkter
- **Logning**: Saml logfiler fra alle komponenter centralt
- **Målinger**: Følg svartider, fejlrater og ressourceforbrug
- **Sikkerhedskopiering**: Regelmæssig sikkerhedskopiering af samtaledata og konfigurationer

## Referencer og ressourcer

### Dokumentation
- [Chainlit-dokumentation](https://docs.chainlit.io/) - Komplet vejledning til frameworket
- [Foundry Local-dokumentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Officiel Microsoft-dokumentation
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU-integration
- [Open WebUI-dokumentation](https://docs.openwebui.com/) - Avanceret konfiguration

### Eksempelfiler
- [`app.py`](../../../../../Module08/samples/04/app.py) - Produktionsklar Chainlit-applikation
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Undervisningsnotesbog
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Browserbaseret AI-inferens
- [`open-webui-guide.md`](./open-webui-guide.md) - Komplet opsætning af Open WebUI

### Relaterede eksempler
- [Dokumentation til session 4](../../04.CuttingEdgeModels.md) - Komplet sessionsvejledning
- [Foundry Local-eksempler](https://github.com/microsoft/foundry-local/tree/main/samples) - Officielle eksempler

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->