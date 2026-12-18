# Integrationsvejledning til Open WebUI + Foundry Local

Denne vejledning viser, hvordan du forbinder Open WebUI med Microsoft Foundry Local for at få et professionelt, ChatGPT-lignende interface drevet af dine lokale AI-modeller.

## Oversigt

Open WebUI har et moderne, brugervenligt chatinterface, der kan forbindes til ethvert OpenAI-kompatibelt API. Når du forbinder det med Foundry Local, får du:

- **Professionelt brugerinterface**: ChatGPT-lignende interface med moderne design
- **Lokal databeskyttelse**: Al behandling foregår på din enhed
- **Skift af modeller**: Skift nemt mellem forskellige lokale modeller
- **Samtalehistorik**: Vedvarende chathistorik og kontekst
- **Filoverførsler**: Mulighed for dokumentanalyse og filbehandling
- **Tilpassede personaer**: Tilpasning af systemprompter og roller

## Forudsætninger

### Påkrævet software

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Indlæs en model

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Hurtig opsætning (Anbefalet)

### Trin 1: Kør Open WebUI med Docker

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

### Trin 2: Første opsætning

1. **Åbn browseren**: Gå til `http://localhost:3000`
2. **Opret en konto**: Opret en administratorbruger (den første bruger bliver administrator)
3. **Bekræft forbindelsen**: Modellerne bør automatisk blive vist i rullemenuen

### Trin 3: Test forbindelsen

1. Vælg din model i rullemenuen (f.eks. "qwen3-0.6b")
2. Skriv en testbesked: "Hej! Kan du præsentere dig selv?"
3. Du bør se et løbende svar fra din lokale model

## Avanceret konfiguration

### Miljøvariabler

| Variabel | Formål | Standard | Eksempel |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local-slutpunkt | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API-nøgle (påkrævet, men bruges ikke lokalt) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Sessionskrypteringsnøgle | genereres automatisk | `your-secret-key` |
| `ENABLE_SIGNUP` | Tillad nye brugerregistreringer | `True` | `False` |

### Manuel konfiguration (Alternativ)

Hvis miljøvariablerne ikke fungerer, skal du konfigurere det manuelt:

1. **Åbn indstillinger**: Klik på Indstillinger (tandhjulsikon)
2. **Gå til Forbindelser**: Indstillinger → Forbindelser → OpenAI
3. **Angiv API-oplysninger**:
   - API-basis-URL: `http://host.docker.internal:<port>/v1`
   - API-nøgle: `foundry-local-key` (enhver værdi fungerer)
4. **Gem og test**: Klik på "Gem", og test derefter med en model

### Vedvarende datalagring

Sådan gemmer du samtaler og indstillinger permanent:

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

## Fejlfinding

### Forbindelsesproblemer

**Problem**: "Forbindelse afvist" eller modeller indlæses ikke

**Løsninger**:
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

### Model vises ikke

**Problem**: Open WebUI viser ingen modeller i rullemenuen

**Fejlfindingstrin**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Løsning**: Sørg for, at modellen er indlæst korrekt:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Problemer med Docker-netværket

**Problem**: `host.docker.internal` kan ikke slås op

**Løsning til Windows**:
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

**Alternativ**: Find din computers IP-adresse:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Problemer med ydeevnen

**Langsomme svar**:
1. Kontrollér, at modellen bruger GPU-acceleration: `foundry model ls`
2. Kontrollér, at der er tilstrækkelige systemressourcer (RAM/GPU-hukommelse)
3. Overvej at bruge en mindre model til test

**Hukommelsesproblemer**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Brugervejledning

### Grundlæggende chat

1. **Vælg model**: Vælg i rullemenuen (viser Foundry Local-modeller)
2. **Skriv besked**: Brug tekstfeltet nederst
3. **Send**: Tryk på Enter, eller klik på knappen Send
4. **Se svar**: Se svaret løbende i realtid

### Avancerede funktioner

**Filoverførsel**:
1. Klik på papirclipsikonet
2. Overfør dokument (PDF, TXT osv.)
3. Stil spørgsmål om indholdet
4. Modellen analyserer og svarer på baggrund af dokumentet

**Tilpassede systemprompter**:
1. Indstillinger → Personalisering
2. Angiv en tilpasset systemprompt
3. Skaber en ensartet AI-personlighed/adfærd

**Samtalehåndtering**:
- **Ny chat**: Klik på "+" for at starte en ny samtale
- **Chathistorik**: Få adgang til tidligere samtaler fra sidepanelet
- **Eksportér**: Download chathistorikken som tekst/JSON

**Sammenligning af modeller**:
1. Åbn flere browserfaner med samme Open WebUI
2. Vælg forskellige modeller i hver fane
3. Sammenlign svar på de samme prompter

### Integrationsmønstre

**Udviklingsarbejdsgang**:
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

## Produktionsudrulning

### Sikker opsætning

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

### Opsætning til flere brugere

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

### Overvågning og logning

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Oprydning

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

## Næste trin

### Idéer til forbedringer

1. **Tilpassede modeller**: Tilføj dine egne finjusterede modeller til Foundry Local
2. **API-integration**: Opret forbindelse til eksterne API'er via Open WebUI-funktioner
3. **Dokumentbehandling**: Opsæt avancerede RAG-pipelines
4. **Multimodal**: Konfigurer visionsmodeller til billedanalyse

### Overvejelser ved skalering

- **Belastningsfordeling**: Flere Foundry Local-instanser bag en reverseproxy
- **Modelrouting**: Forskellige modeller til forskellige anvendelser
- **Ressourcestyring**: Optimering af GPU-hukommelse til samtidige brugere
- **Sikkerhedskopieringsstrategi**: Regelmæssig sikkerhedskopiering af samtaledata og konfigurationer

## Referencer

- [Open WebUI-dokumentation](https://docs.openwebui.com/)
- [Open WebUI GitHub-arkiv](https://github.com/open-webui/open-webui)
- [Foundry Local-dokumentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Installationsvejledning til Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->