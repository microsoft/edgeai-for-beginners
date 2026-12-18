# Halimbawa 04: Mga Production Chat Application gamit ang Chainlit

Isang komprehensibong halimbawa na nagpapakita ng iba’t ibang paraan ng pagbuo ng mga chat application na handa para sa production gamit ang Microsoft Foundry Local, na nagtatampok ng mga modernong web interface, streaming response, at makabagong teknolohiya ng browser.

## Mga Kasama

- **🚀 Chainlit Chat App** (`app.py`): Chat application na handa para sa production at may streaming
- **🌐 WebGPU Demo** (`webgpu-demo/`): AI inference na nakabatay sa browser at may hardware acceleration
- **🎨 Integrasyon ng Open WebUI** (`open-webui-guide.md`): Propesyonal na interface na kahawig ng ChatGPT
- **📚 Pang-edukasyong Notebook** (`chainlit_app.ipynb`): Mga interaktibong materyal sa pag-aaral

## Mabilisang Pagsisimula

### 1. Chainlit Chat Application

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Magbubukas sa: `http://localhost:8080`

### 2. WebGPU Browser Demo

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Magbubukas sa: `http://localhost:5173`

### 3. Pag-setup ng Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Magbubukas sa: `http://localhost:3000`

## Mga Pattern ng Arkitektura

### Talahanayan ng Pagpapasya: Local o Cloud

| Sitwasyon | Rekomendasyon | Dahilan |
|----------|----------------|--------|
| **Data na Sensitibo sa Privacy** | 🏠 Local (Foundry) | Hindi umaalis sa device ang data |
| **Masalimuot na Pangangatwiran** | ☁️ Cloud (Azure OpenAI) | May access sa mas malalaking modelo |
| **Real-time na Chat** | 🏠 Local (Foundry) | Mas mababang latency at mas mabilis na mga tugon |
| **Pagsusuri ng Dokumento** | 🔄 Hybrid | Local para sa pagkuha ng data, cloud para sa pagsusuri |
| **Pagbuo ng Code** | 🏠 Local (Foundry) | Privacy + mga espesyalisadong modelo |
| **Mga Gawaing Pananaliksik** | ☁️ Cloud (Azure OpenAI) | Kailangan ng malawak na kaalaman |

### Paghahambing ng mga Teknolohiya

| Teknolohiya | Gamit | Mga Bentahe | Mga Disbentahe |
|------------|----------|------|------|
| **Chainlit** | Para sa mga Python developer, mabilisang pagbuo ng prototype | Madaling i-setup, may suporta sa streaming | Python lang |
| **WebGPU** | Pinakamataas na privacy, mga sitwasyong offline | Katutubo sa browser, hindi kailangan ng server | Limitado ang laki ng modelo |
| **Open WebUI** | Pag-deploy sa production, mga team | Propesyonal na UI, pamamahala ng user | Nangangailangan ng Docker |

## Mga Kinakailangan

- **Foundry Local**: Naka-install at tumatakbo ([I-download](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 hanggang 3.13 na may virtual environment
- **Chainlit**: 2.12.0, na-install mula sa `Module08/requirements.txt`
- **Modelo**: Isang katugmang lokal na modelo, gaya ng `qwen3-0.6b`
- **Browser**: Chrome/Edge na may suporta sa WebGPU para sa mga demo
- **Docker**: Para sa Open WebUI (opsyonal)

## Pag-install at Pag-setup

### 1. Pag-setup ng Python Environment

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Pag-setup ng Foundry Local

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

## Mga Sample na Application

### Chainlit Chat Application

**Mga Feature:**
- 🚀 **Real-time na Streaming**: Lumalabas ang mga token habang binubuo ang mga ito
- 🛡️ **Matatag na Pangangasiwa ng Error**: Maayos na pag-angkop at pagbawi
- 🎨 **Modernong UI**: Propesyonal na chat interface na magagamit agad
- 🔧 **Nababaluktot na Configuration**: Mga environment variable at awtomatikong pag-detect
- 📱 **Responsive na Disenyo**: Gumagana sa desktop at mga mobile device

**Mabilisang Pagsisimula:**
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

### WebGPU Browser Demo

**Mga Feature:**
- 🌐 **AI na katutubo sa browser**: Hindi kailangan ng server; ganap na tumatakbo sa browser
- ⚡ **WebGPU Acceleration**: Hardware acceleration kapag available
- 🔒 **Pinakamataas na Privacy**: Hindi kailanman umaalis sa iyong device ang data
- 🎯 **Walang Kailangang I-install**: Gumagana sa anumang katugmang browser
- 🔄 **Maayos na Paglipat**: Gumagamit ng CPU kung hindi available ang WebGPU

**Pagpapatakbo:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Integrasyon ng Open WebUI

**Mga Feature:**
- 🎨 **Interface na kahawig ng ChatGPT**: Propesyonal at pamilyar na UI
- 👥 **Suporta sa Maramihang User**: Mga user account at history ng pag-uusap
- 📁 **Pagproseso ng File**: Mag-upload at magsuri ng mga dokumento
- 🔄 **Pagpapalit ng Modelo**: Madaling magpalit sa iba’t ibang modelo
- 🐳 **Pag-deploy ng Docker**: Nakahanda para sa production na setup na naka-container

**Mabilisang Pag-setup:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Sanggunian sa Configuration

### Mga Environment Variable

| Variable | Paglalarawan | Default | Halimbawa |
|----------|-------------|---------|----------|
| `MODEL` | Alias ng modelong gagamitin | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Endpoint ng Foundry Local | Awtomatikong natukoy | `http://localhost:<port>` |
| `API_KEY` | API key (opsyonal para sa local) | `""` | `your-api-key` |

## Pag-troubleshoot

### Mga Karaniwang Isyu

**Chainlit Application:**

1. **Hindi available ang serbisyo:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Mga salungatan sa port:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Mga isyu sa Python environment:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU Demo:**

1. **Hindi sinusuportahan ang WebGPU:**
   - Mag-update sa Chrome/Edge 113+
   - Paganahin ang WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Tingnan ang status ng GPU: `chrome://gpu`
   - Awtomatikong gagamit ng CPU ang demo bilang fallback

2. **Mga error sa pag-load ng modelo:**
   - Tiyaking may koneksyon sa internet para ma-download ang modelo
   - Tingnan ang browser console kung may mga error sa CORS
   - Tiyaking HTTP ang ginagamit sa pag-serve (hindi file://)

**Open WebUI:**

1. **Tinanggihan ang koneksyon:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Hindi lumalabas ang mga modelo:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Checklist ng Pagpapatunay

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

## Mas Abanteng Paggamit

### Pag-optimize ng Performance

**Chainlit:**
- Gumamit ng streaming para mas mabilis itong maramdaman ng user
- Magpatupad ng connection pooling para sa mataas na concurrency
- I-cache ang mga tugon ng modelo para sa mga paulit-ulit na query
- Subaybayan ang paggamit ng memory kapag mahahaba ang history ng pag-uusap

**WebGPU:**
- Gumamit ng WebGPU para sa pinakamataas na privacy at bilis
- Magpatupad ng quantization ng modelo para sa mas maliliit na modelo
- Gumamit ng Web Workers para sa pagproseso sa background
- I-cache ang mga pinagsama-samang modelo sa storage ng browser

**Open WebUI:**
- Gumamit ng mga persistent volume para sa history ng pag-uusap
- I-configure ang mga limitasyon sa resource para sa Docker container
- Magpatupad ng mga estratehiya sa pag-backup ng data ng user
- Mag-setup ng reverse proxy para sa pagwawakas ng SSL

### Mga Pattern ng Integrasyon

**Hybrid na Local/Cloud:**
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

**Multi-Modal Pipeline:**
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

## Pag-deploy sa Production

### Mga Pagsasaalang-alang sa Seguridad

- **Mga API Key**: Gumamit ng mga environment variable; huwag kailanman ilagay nang direkta sa code
- **Network**: Gumamit ng HTTPS sa production; isaalang-alang ang VPN para sa access ng team
- **Kontrol sa Access**: Magpatupad ng authentication para sa Open WebUI
- **Privacy ng Data**: Suriin kung aling data ang nananatiling local at alin ang ipinapadala sa cloud
- **Mga Update**: Panatilihing updated ang Foundry Local at mga container

### Pagsubaybay at Pagpapanatili

- **Mga Pagsusuri ng Kalusugan**: Magpatupad ng pagsubaybay sa endpoint
- **Pagla-log**: Pagsama-samahin ang mga log mula sa lahat ng component
- **Mga Sukatan**: Subaybayan ang mga oras ng pagtugon, rate ng error, at paggamit ng resource
- **Pag-backup**: Regular na pag-backup ng data ng pag-uusap at mga configuration

## Mga Sanggunian at Resource

### Dokumentasyon
- [Dokumentasyon ng Chainlit](https://docs.chainlit.io/) - Kumpletong gabay sa framework
- [Dokumentasyon ng Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Opisyal na dokumentasyon ng Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Integrasyon ng WebGPU
- [Dokumentasyon ng Open WebUI](https://docs.openwebui.com/) - Mas abanteng configuration

### Mga Sample na File
- [`app.py`](../../../../../Module08/samples/04/app.py) - Production Chainlit application
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Pang-edukasyong notebook
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - AI inference na nakabatay sa browser
- [`open-webui-guide.md`](./open-webui-guide.md) - Kumpletong setup ng Open WebUI

### Mga Kaugnay na Sample
- [Dokumentasyon ng Session 4](../../04.CuttingEdgeModels.md) - Kumpletong gabay sa session
- [Mga Sample ng Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Mga opisyal na sample

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->