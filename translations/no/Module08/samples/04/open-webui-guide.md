# Veiledning for integrering av Open WebUI og Foundry Local

Denne veiledningen viser hvordan du kobler Open WebUI til Microsoft Foundry Local for å få et profesjonelt, ChatGPT-lignende grensesnitt drevet av dine lokale AI-modeller.

## Oversikt

Open WebUI tilbyr et moderne og brukervennlig chatgrensesnitt som kan kobles til alle OpenAI-kompatible API-er. Når du kobler det til Foundry Local, får du:

- **Profesjonelt brukergrensesnitt**: ChatGPT-lignende grensesnitt med moderne design
- **Lokal personvern**: All behandling skjer på enheten din
- **Bytte mellom modeller**: Enkelt å bytte mellom ulike lokale modeller
- **Samtalehistorikk**: Vedvarende chatthistorikk og kontekst
- **Filopplasting**: Mulighet for dokumentanalyse og filbehandling
- **Tilpassede personaer**: Tilpasning av systeminstruksjoner og roller

## Forutsetninger

### Nødvendig programvare

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Last inn en modell

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Rask konfigurering (Anbefalt)

### Trinn 1: Kjør Open WebUI med Docker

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

### Trinn 2: Førstegangsoppsett

1. **Åpne nettleseren**: Gå til `http://localhost:3000`
2. **Opprett en konto**: Konfigurer en administratorkonto (Den første brukeren blir administrator)
3. **Bekreft tilkoblingen**: Modeller skal vises automatisk i rullegardinmenyen

### Trinn 3: Test tilkoblingen

1. Velg modellen din fra rullegardinmenyen (f.eks. «qwen3-0.6b»)
2. Skriv en testmelding: «Hei! Kan du presentere deg selv?»
3. Du skal se et løpende svar fra den lokale modellen din

## Avansert konfigurering

### Miljøvariabler

| Variabel | Formål | Standard | Eksempel |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local-endepunkt | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API-nøkkel (påkrevd, men brukes ikke lokalt) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Krypteringsnøkkel for økten | genereres automatisk | `your-secret-key` |
| `ENABLE_SIGNUP` | Tillat nye brukerregistreringer | `True` | `False` |

### Manuell konfigurering (Alternativ)

Hvis miljøvariablene ikke fungerer, kan du konfigurere manuelt:

1. **Åpne innstillinger**: Klikk på Innstillinger (tannhjulikon)
2. **Gå til Tilkoblinger**: Innstillinger → Tilkoblinger → OpenAI
3. **Angi API-detaljer**:
   - API-bas URL: `http://host.docker.internal:<port>/v1`
   - API-nøkkel: `foundry-local-key` (en hvilken som helst verdi fungerer)
4. **Lagre og test**: Klikk på «Lagre», og test deretter med en modell

### Vedvarende datalagring

Slik lagrer du samtaler og innstillinger permanent:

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

## Feilsøking

### Tilkoblingsproblemer

**Problem**: "Tilkobling avslått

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

### Modellen vises ikke

**Problem**: Open WebUI viser ingen modeller i rullegardinmenyen

**Feilsøkingstrinn**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Løsning**: Kontroller at modellen er lastet inn riktig:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Problemer med Docker-nettverk

**Problem**: `host.docker.internal` blir ikke funnet

**Løsning for Windows**:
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

**Alternativ**: Finn IP-adressen til maskinen din:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Ytelsesproblemer

**Trege svar**:
1. Kontroller at modellen bruker GPU-akselerasjon: `foundry model ls`
2. Kontroller at systemressursene er tilstrekkelige (RAM/GPU-minne)
3. Vurder å bruke en mindre modell til testing

**Minneproblemer**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Bruksveiledning

### Grunnleggende chat

1. **Velg modell**: Velg fra rullegardinmenyen (viser Foundry Local-modeller)
2. **Skriv en melding**: Bruk tekstfeltet nederst
3. **Send**: Trykk på Enter eller klikk på Send-knappen
4. **Vis svar**: Se svaret strømmes i sanntid

### Avanserte funksjoner

**Filopplasting**:
1. Klikk på bindersikonet
2. Last opp et dokument (PDF, TXT osv.)
3. Still spørsmål om innholdet
4. Modellen analyserer dokumentet og svarer basert på innholdet

**Tilpassede systeminstruksjoner**:
1. Innstillinger → Personalisering
2. Angi en egendefinert systeminstruksjon
3. Gir AI-en en konsistent personlighet/og atferd

**Samtaleadministrasjon**:
- **Ny chat**: Klikk på «+» for å starte en ny samtale
- **Chatthistorikk**: Gå til tidligere samtaler fra sidepanelet
- **Eksporter**: Last ned chatthistorikken som tekst/JSON

**Sammenligning av modeller**:
1. Åpne flere nettleserfaner med samme Open WebUI
2. Velg ulike modeller i hver fane
3. Sammenlign svar på de samme instruksjonene

### Integrasjonsmønstre

**Utviklingsarbeidsflyt**:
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

## Produksjonsdistribusjon

### Sikkert oppsett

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

### Oppsett for flere brukere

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

### Overvåking og logging

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Opprydding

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

## Neste trinn

### Ideer til forbedringer

1. **Egendefinerte modeller**: Legg til dine egne finjusterte modeller i Foundry Local
2. **API-integrering**: Koble til eksterne API-er via Open WebUI-funksjoner
3. **Dokumentbehandling**: Sett opp avanserte RAG-pipelines
4. **Multimodalitet**: Konfigurer synsmodeller for bildeanalyse

### Hensyn ved skalering

- **Lastbalansering**: Flere Foundry Local-instanser bak en omvendt proxy
- **Modellruting**: Ulike modeller for ulike bruksområder
- **Ressursadministrasjon**: Optimalisering av GPU-minne for samtidige brukere
- **Sikkerhetskopieringsstrategi**: Regelmessig sikkerhetskopiering av samtaledata og konfigurasjoner

## Referanser

- [Open WebUI-dokumentasjon](https://docs.openwebui.com/)
- [Open WebUI GitHub-repositorium](https://github.com/open-webui/open-webui)
- [Foundry Local-dokumentasjon](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Installasjonsveiledning for Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->