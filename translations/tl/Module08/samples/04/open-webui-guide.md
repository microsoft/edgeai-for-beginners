# Gabay sa Integrasyon ng Open WebUI at Foundry Local

Ipinapakita ng gabay na ito kung paano ikonekta ang Open WebUI sa Microsoft Foundry Local para magkaroon ng propesyonal na interface na tulad ng ChatGPT, gamit ang mga lokal mong AI model.

## Pangkalahatang-ideya

Nagbibigay ang Open WebUI ng moderno at madaling gamiting interface ng chat na maaaring kumonekta sa anumang API na tugma sa OpenAI. Kapag ikinonekta mo ito sa Foundry Local, makukuha mo ang mga sumusunod:

- **Propesyonal na UI**: Interface na tulad ng ChatGPT at may modernong disenyo
- **Lokal na Pagkapribado**: Sa device mo nagaganap ang lahat ng pagpoproseso
- **Pagpapalit ng Modelo**: Madaling magpalit sa iba’t ibang lokal na modelo
- **Kasaysayan ng Pag-uusap**: Nananatiling naka-save ang kasaysayan at konteksto ng chat
- **Pag-upload ng mga File**: Mga kakayahan sa pagsusuri ng dokumento at pagproseso ng file
- **Mga Custom na Persona**: Pag-customize ng mga system prompt at papel

## Mga Kinakailangan

### Kinakailangang Software

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Mag-load ng Modelo

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Mabilisang Pag-setup (Inirerekomenda)

### Hakbang 1: Patakbuhin ang Open WebUI gamit ang Docker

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

### Hakbang 2: Paunang Pag-setup

1. **Buksan ang Browser**: Pumunta sa `http://localhost:3000`
2. **Gumawa ng Account**: I-set up ang admin user (nagiging admin ang unang user)
3. **Tiyakin ang Koneksyon**: Dapat awtomatikong lumitaw ang mga modelo sa dropdown

### Hakbang 3: Subukan ang Koneksyon

1. Piliin ang iyong modelo mula sa dropdown (hal., "qwen3-0.6b")
2. Mag-type ng mensaheng pansubok: "Hello! Maaari mo bang ipakilala ang iyong sarili?"
3. Dapat kang makakita ng tuluy-tuloy na tugon mula sa iyong lokal na modelo

## Advanced na Configuration

### Mga Variable ng Kapaligiran

| Variable | Layunin | Default | Halimbawa |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Endpoint ng Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API key (kinakailangan pero hindi ginagamit nang lokal) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Encryption key ng session | awtomatikong ginagawa | `your-secret-key` |
| `ENABLE_SIGNUP` | Payagan ang pagpaparehistro ng mga bagong user | `True` | `False` |

### Manu-manong Configuration (Alternatibo)

Kung hindi gumana ang mga variable ng kapaligiran, manu-manong i-configure ito:

1. **Buksan ang Mga Setting**: I-click ang Mga Setting (icon ng gear)
2. **Pumunta sa Mga Koneksyon**: Mga Setting → Mga Koneksyon → OpenAI
3. **Itakda ang mga Detalye ng API**:
   - Batayang URL ng API: `http://host.docker.internal:<port>/v1`
   - API Key: `foundry-local-key` (gagana ang kahit anong value)
4. **I-save at Subukan**: I-click ang "I-save" at subukan gamit ang isang modelo

### Pag-iimbak ng Permanenteng Data

Para mapanatili ang mga pag-uusap at setting:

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

## Pag-troubleshoot

### Mga Problema sa Koneksyon

**Problema**: "Tinanggihan ang koneksyon" o hindi naglo-load ang mga modelo

**Mga Solusyon**:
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

### Hindi Lumilitaw ang Modelo

**Problema**: Walang ipinapakitang modelo ang Open WebUI sa dropdown

**Mga Hakbang sa Pag-debug**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Ayusin**: Tiyaking na-load nang tama ang modelo:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Mga Problema sa Network ng Docker

**Problema**: `host.docker.internal` hindi maresolba

**Solusyon para sa Windows**:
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

**Alternatibo**: Hanapin ang IP ng iyong makina:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Mga Problema sa Pagganap

**Mabagal ang mga Tugon**:
1. Tingnan kung gumagamit ang modelo ng GPU acceleration: `foundry model ls`
2. Tiyaking sapat ang mga resource ng system (RAM/memorya ng GPU)
3. Subukang gumamit ng mas maliit na modelo

**Mga Problema sa Memorya**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Gabay sa Paggamit

### Pangunahing Chat

1. **Pumili ng Modelo**: Pumili mula sa dropdown (ipinapakita rito ang mga modelo ng Foundry Local)
2. **Mag-type ng Mensahe**: Gamitin ang input ng teksto sa ibaba
3. **Ipadala**: Pindutin ang Enter o i-click ang button na Ipadala
4. **Tingnan ang Tugon**: Makita ang tuluy-tuloy na tugon nang real-time

### Mga Advanced na Feature

**Pag-upload ng File**:
1. I-click ang icon na paperclip
2. Mag-upload ng dokumento (PDF, TXT, atbp.)
3. Magtanong tungkol sa nilalaman
4. Susuriin ng modelo ang dokumento at sasagot batay rito

**Mga Custom na System Prompt**:
1. Mga Setting → Pag-personalize
2. Magtakda ng custom na system prompt
3. Lumilikha ito ng pare-parehong personalidad ng AI/pag-uugali

**Pamamahala ng Pag-uusap**:
- **Bagong Chat**: I-click ang "+" para magsimula ng bagong pag-uusap
- **Kasaysayan ng Chat**: Buksan ang mga nakaraang pag-uusap mula sa sidebar
- **I-export**: I-download ang kasaysayan ng chat bilang teksto/JSON

**Paghahambing ng mga Modelo**:
1. Magbukas ng maraming tab ng browser para sa iisang Open WebUI
2. Pumili ng magkakaibang modelo sa bawat tab
3. Ihambing ang mga tugon sa magkakaparehong prompt

### Mga Pattern ng Integrasyon

**Daloy ng Pag-develop**:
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

## Pag-deploy sa Produksyon

### Ligtas na Pag-setup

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

### Pag-setup para sa Maraming User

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

### Pagsubaybay at Pag-log

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Paglilinis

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

## Mga Susunod na Hakbang

### Mga Ideya para sa Pagpapahusay

1. **Mga Custom na Modelo**: Idagdag sa Foundry Local ang sarili mong mga modelong na-fine-tune
2. **Integrasyon ng API**: Kumonekta sa mga panlabas na API gamit ang mga function ng Open WebUI
3. **Pagproseso ng Dokumento**: Mag-set up ng mga advanced na RAG pipeline
4. **Multimodal**: I-configure ang mga vision model para sa pagsusuri ng larawan

### Mga Pagsasaalang-alang sa Pagpapalawak

- **Pagbabalanse ng Load**: Maraming instance ng Foundry Local sa likod ng reverse proxy
- **Pag-route ng Modelo**: Iba’t ibang modelo para sa iba’t ibang gamit
- **Pamamahala ng Resource**: Pag-optimize ng memorya ng GPU para sa magkakasabay na user
- **Diskarte sa Pag-backup**: Regular na pag-backup ng data ng pag-uusap at mga configuration

## Mga Sanggunian

- [Dokumentasyon ng Open WebUI](https://docs.openwebui.com/)
- [Open WebUI GitHub Repository](https://github.com/open-webui/open-webui)
- [Dokumentasyon ng Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Gabay sa Pag-install ng Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->