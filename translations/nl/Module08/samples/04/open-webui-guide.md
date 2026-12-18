# Integratiehandleiding voor Open WebUI en Foundry Local

Deze handleiding laat zien hoe je Open WebUI verbindt met Microsoft Foundry Local voor een professionele, ChatGPT-achtige interface die wordt aangedreven door je lokale AI-modellen.

## Overzicht

Open WebUI biedt een moderne, gebruiksvriendelijke chatinterface die verbinding kan maken met elke API die compatibel is met OpenAI. Door deze te verbinden met Foundry Local krijg je:

- **Professionele interface**: ChatGPT-achtige interface met een modern ontwerp
- **Lokale privacy**: Alle verwerking vindt plaats op je apparaat
- **Van model wisselen**: Eenvoudig wisselen tussen verschillende lokale modellen
- **Gespreksgeschiedenis**: Blijvende chatgeschiedenis en context
- **Bestanden uploaden**: Mogelijkheden voor documentanalyse en bestandsverwerking
- **Aangepaste persona's**: Systeemprompts en aanpassing van rollen

## Vereisten

### Vereiste software

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Een model laden

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Snelle installatie (Aanbevolen)

### Stap 1: Open WebUI uitvoeren met Docker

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

### Stap 2: Eerste configuratie

1. **Browser openen**: Ga naar `http://localhost:3000`
2. **Account aanmaken**: Een beheerdersgebruiker instellen (de eerste gebruiker wordt beheerder)
3. **Verbinding controleren**: Modellen zouden automatisch in de vervolgkeuzelijst moeten verschijnen

### Stap 3: De verbinding testen

1. Selecteer je model in de vervolgkeuzelijst (bijv. "qwen3-0.6b")
2. Typ een testbericht: "Hallo! Kun je jezelf voorstellen?"
3. Je zou een streamingantwoord van je lokale model moeten zien

## Geavanceerde configuratie

### Omgevingsvariabelen

| Variabele | Doel | Standaard | Voorbeeld |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local-eindpunt | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API-sleutel (vereist, maar lokaal niet gebruikt) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Sessieversleutel voor versleuteling | automatisch gegenereerd | `your-secret-key` |
| `ENABLE_SIGNUP` | Registratie van nieuwe gebruikers toestaan | `True` | `False` |

### Handmatige configuratie (Alternatief)

Als omgevingsvariabelen niet werken, configureer je dit handmatig:

1. **Instellingen openen**: Klik op Instellingen (tandwielpictogram)
2. **Ga naar Verbindingen**: Instellingen → Verbindingen → OpenAI
3. **API-gegevens instellen**:
   - API-basis-URL: `http://host.docker.internal:<port>/v1`
   - API-sleutel: `foundry-local-key` (elke waarde werkt)
4. **Opslaan en testen**: Klik op "Opslaan" en test vervolgens met een model

### Permanente gegevensopslag

Zo behoud je gesprekken en instellingen:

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

## Problemen oplossen

### Verbindingsproblemen

**Probleem**: "Verbinding geweigerd" of modellen worden niet geladen

**Oplossingen**:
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

### Model wordt niet weergegeven

**Probleem**: Open WebUI toont geen modellen in de vervolgkeuzelijst

**Stappen voor foutopsporing**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Oplossing**: Controleer of het model correct is geladen:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Problemen met Docker-netwerk

**Probleem**: `host.docker.internal` wordt niet omgezet

**Oplossing voor Windows**:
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

**Alternatief**: Het IP-adres van je computer achterhalen:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Prestatieproblemen

**Trage reacties**:
1. Controleer of het model GPU-versnelling gebruikt: `foundry model ls`
2. Controleer of er voldoende systeembronnen beschikbaar zijn (RAM/GPU-geheugen)
3. Overweeg een kleiner model te gebruiken om te testen

**Geheugenproblemen**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Gebruikershandleiding

### Basischat

1. **Model selecteren**: Kies uit de vervolgkeuzelijst (toont Foundry Local-modellen)
2. **Bericht typen**: Gebruik het tekstinvoerveld onderaan
3. **Verzenden**: Druk op Enter of klik op de knop Verzenden
4. **Reactie bekijken**: Bekijk het streamingantwoord in realtime

### Geavanceerde functies

**Bestand uploaden**:
1. Klik op het paperclip-pictogram
2. Document uploaden (PDF, TXT enz.)
3. Stel vragen over de inhoud
4. Het model analyseert het document en reageert op basis daarvan

**Aangepaste systeemprompts**:
1. Instellingen → Personalisatie
2. Een aangepaste systeemprompt instellen
3. Zorgt voor een consistente AI-persoonlijkheid/gedrag

**Gespreksbeheer**:
- **Nieuwe chat**: Klik op "+" om een nieuw gesprek te beginnen
- **Chatgeschiedenis**: Open eerdere gesprekken via de zijbalk
- **Exporteren**: Download de chatgeschiedenis als tekst/JSON

**Modellen vergelijken**:
1. Open meerdere browsertabbladen met dezelfde Open WebUI
2. Selecteer in elk tabblad een ander model
3. Vergelijk reacties op dezelfde prompts

### Integratiepatronen

**Ontwikkelworkflow**:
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

## Implementatie in productie

### Beveiligde configuratie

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

### Configuratie voor meerdere gebruikers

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

### Monitoring en logboekregistratie

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Opruimen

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

## Volgende stappen

### Ideeën voor uitbreidingen

1. **Aangepaste modellen**: Voeg je eigen verfijnde modellen toe aan Foundry Local
2. **API-integratie**: Maak via Open WebUI-functies verbinding met externe API's
3. **Documentverwerking**: Stel geavanceerde RAG-pipelines in
4. **Multimodaal**: Configureer vision-modellen voor beeldanalyse

### Overwegingen bij opschalen

- **Load balancing**: Meerdere Foundry Local-instanties achter een reverse proxy
- **Modelroutering**: Verschillende modellen voor verschillende gebruikssituaties
- **Bronnenbeheer**: Optimalisatie van GPU-geheugen voor gelijktijdige gebruikers
- **Back-upstrategie**: Maak regelmatig een back-up van gespreksgegevens en configuraties

## Verwijzingen

- [Documentatie van Open WebUI](https://docs.openwebui.com/)
- [GitHub-repository van Open WebUI](https://github.com/open-webui/open-webui)
- [Documentatie van Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Installatiehandleiding voor Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->