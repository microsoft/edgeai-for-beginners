# Integrationsguide för Open WebUI + Foundry Local

Den här guiden visar hur du ansluter Open WebUI till Microsoft Foundry Local för att få ett professionellt gränssnitt som liknar ChatGPT och drivs av dina lokala AI-modeller.

## Översikt

Open WebUI har ett modernt och användarvänligt chattgränssnitt som kan anslutas till alla API:er som är kompatibla med OpenAI. Genom att ansluta det till Foundry Local får du:

- **Professionellt gränssnitt**: ChatGPT-liknande gränssnitt med modern design
- **Lokal integritet**: All bearbetning sker på din enhet
- **Växla mellan modeller**: Enkelt att växla mellan olika lokala modeller
- **Konversationshistorik**: Beständig chatthistorik och kontext
- **Filuppladdningar**: Möjlighet att analysera dokument och bearbeta filer
- **Anpassade profiler**: Systemprompter och anpassning av roller

## Förutsättningar

### Programvara som krävs

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Läs in en modell

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Snabbkonfiguration (Rekommenderas)

### Steg 1: Kör Open WebUI med Docker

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

### Steg 2: Första konfigurationen

1. **Öppna webbläsaren**: Gå till `http://localhost:3000`
2. **Skapa ett konto**: Skapa en administratörsanvändare (den första användaren blir administratör)
3. **Verifiera anslutningen**: Modellerna bör visas automatiskt i listrutan

### Steg 3: Testa anslutningen

1. Välj din modell i listrutan (t.ex. "qwen3-0.6b")
2. Skriv ett testmeddelande: "Hej! Kan du presentera dig?"
3. Du bör se ett strömmande svar från din lokala modell

## Avancerad konfiguration

### Miljövariabler

| Variabel | Syfte | Standardvärde | Exempel |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local-slutpunkt | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API-nyckel (krävs men används inte lokalt) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Krypteringsnyckel för sessioner | genereras automatiskt | `your-secret-key` |
| `ENABLE_SIGNUP` | Tillåt registrering av nya användare | `True` | `False` |

### Manuell konfiguration (Alternativ)

Om miljövariablerna inte fungerar kan du konfigurera det manuellt:

1. **Öppna inställningarna**: Klicka på Inställningar (kugghjulsikon)
2. **Gå till Anslutningar**: Inställningar → Anslutningar → OpenAI
3. **Ange API-information**:
   - API-bas-URL: `http://host.docker.internal:<port>/v1`
   - API-nyckel: `foundry-local-key` (valfritt värde fungerar)
4. **Spara och testa**: Klicka på "Spara" och testa sedan med en modell

### Beständig datalagring

Så här sparar du konversationer och inställningar:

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

## Felsökning

### Anslutningsproblem

**Problem**: "Anslutningen nekas" eller modeller läses inte in

**Lösningar**:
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

### Modellen visas inte

**Problem**: Open WebUI visar inga modeller i listrutan

**Felsökningssteg**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Åtgärd**: Kontrollera att modellen har lästs in korrekt:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Problem med Docker-nätverk

**Problem**: `host.docker.internal` kan inte slås upp

**Lösning för Windows**:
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

**Alternativ**: Ta reda på datorns IP-adress:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Prestandaproblem

**Långsamma svar**:
1. Kontrollera att modellen använder GPU-acceleration: `foundry model ls`
2. Kontrollera att systemresurserna räcker till (RAM/GPU-minne)
3. Överväg att använda en mindre modell vid testning

**Minnesproblem**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Användarhandbok

### Grundläggande chatt

1. **Välj modell**: Välj i listrutan (visar Foundry Local-modeller)
2. **Skriv ett meddelande**: Använd textfältet längst ned
3. **Skicka**: Tryck på Retur eller klicka på knappen Skicka
4. **Visa svaret**: Se det strömmande svaret i realtid

### Avancerade funktioner

**Filuppladdning**:
1. Klicka på gemikonen
2. Ladda upp ett dokument (PDF, TXT osv.)
3. Ställ frågor om innehållet
4. Modellen analyserar dokumentet och svarar utifrån det

**Anpassade systemprompter**:
1. Inställningar → Anpassning
2. Ange en anpassad systemprompt
3. Skapar en konsekvent AI-personlighet/och ett konsekvent beteende

**Hantera konversationer**:
- **Ny chatt**: Klicka på "+" för att starta en ny konversation
- **Chatthistorik**: Öppna tidigare konversationer från sidofältet
- **Exportera**: Ladda ned chatthistoriken som text/JSON

**Jämföra modeller**:
1. Öppna flera webbläsarflikar med samma Open WebUI
2. Välj olika modeller i varje flik
3. Jämför svaren på samma prompter

### Integrationsmönster

**Utvecklingsarbetsflöde**:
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

## Produktionsdriftsättning

### Säker konfiguration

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

### Konfiguration för flera användare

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

### Övervakning och loggning

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Rensa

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

## Nästa steg

### Förslag på förbättringar

1. **Anpassade modeller**: Lägg till dina egna finjusterade modeller i Foundry Local
2. **API-integration**: Anslut till externa API:er via Open WebUI-funktioner
3. **Dokumentbearbetning**: Konfigurera avancerade RAG-pipelines
4. **Multimodalt**: Konfigurera visionsmodeller för bildanalys

### Skalningsöverväganden

- **Lastbalansering**: Flera Foundry Local-instanser bakom en omvänd proxy
- **Modellroutning**: Olika modeller för olika användningsområden
- **Resurshantering**: Optimering av GPU-minne för samtidiga användare
- **Säkerhetskopieringsstrategi**: Regelbunden säkerhetskopiering av konversationsdata och konfigurationer

## Referenser

- [Dokumentation för Open WebUI](https://docs.openwebui.com/)
- [Open WebUI GitHub-repository](https://github.com/open-webui/open-webui)
- [Dokumentation för Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Installationsguide för Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->