# Open WebUI ja Foundry Locali integreerimise juhend

See juhend näitab, kuidas ühendada Open WebUI Microsoft Foundry Localiga, et saada professionaalne ChatGPT-laadne kasutajaliides, mida käitavad sinu kohalikud tehisintellekti mudelid.

## Ülevaade

Open WebUI pakub tänapäevast ja kasutajasõbralikku vestlusliidest, mida saab ühendada mis tahes OpenAI-ga ühilduva API-ga. Kui ühendad selle Foundry Localiga, saad järgmised võimalused:

- **Professionaalne kasutajaliides**: Tänapäevase kujundusega ChatGPT-laadne kasutajaliides
- **Kohalik privaatsus**: Kogu andmetöötlus toimub sinu seadmes
- **Mudelite vahetamine**: Erinevate kohalike mudelite vahel lihtne vahetamine
- **Vestluste ajalugu**: Vestluste ajaloo ja konteksti säilitamine
- **Failide üleslaadimine**: Dokumentide analüüsimise ja failide töötlemise võimalused
- **Kohandatud persoonad**: Süsteemiviibad ja rollide kohandamine

## Eeltingimused

### Vajalik tarkvara

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Mudeli laadimine

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Kiirseadistus (Soovitatav)

### 1. samm: käivita Open WebUI Dockeriga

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

### 2. samm: algseadistus

1. **Ava brauser**: Liigu aadressile `http://localhost:3000`
2. **Loo konto**: Seadista administraatori kasutaja (esimesest kasutajast saab administraator)
3. **Kontrolli ühendust**: Mudelid peaksid automaatselt ripploendisse ilmuma

### 3. samm: testi ühendust

1. Vali ripploendist oma mudel (nt „qwen3-0.6b“)
2. Sisesta testimiseks sõnum: „Tere! Kas tutvustaksid ennast?“
3. Näed oma kohaliku mudeli voogedastatavat vastust

## Täpsem seadistamine

### Keskkonnamuutujad

| Muutuja | Eesmärk | Vaikeväärtus | Näide |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Locali lõpp-punkt | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API-võti (nõutav, kuid kohalikult kasutamata) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Seansi krüptimisvõti | automaatselt loodud | `your-secret-key` |
| `ENABLE_SIGNUP` | Luba uute kasutajate registreerimine | `True` | `False` |

### Käsitsi seadistamine (Alternatiiv)

Kui keskkonnamuutujad ei toimi, seadista käsitsi:

1. **Ava seaded**: Klõpsa valikul Settings (hammasrattaikoon)
2. **Liigu jaotisse Connections**: Settings → Connections → OpenAI
3. **Määra API üksikasjad**:
   - API baasaadress: `http://host.docker.internal:<port>/v1`
   - API-võti: `foundry-local-key` (sobib mis tahes väärtus)
4. **Salvesta ja testi**: Klõpsa „Save“ ja testi seejärel mudeliga

### Püsiv andmesalvestus

Vestluste ja seadete säilitamiseks:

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

## Tõrkeotsing

### Ühendusprobleemid

**Probleem**: "Ühendusest keelduti“ või mudeleid ei laadita

**Lahendused**:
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

### Mudelit ei kuvata

**Probleem**: Open WebUI ripploendis pole ühtegi mudelit

**Silumise toimingud**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Lahendus**: Veendu, et mudel oleks õigesti laaditud:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Dockeri võrgu probleemid

**Probleem**: `host.docker.internal` ei lahene

**Windowsi lahendus**:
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

**Alternatiiv**: Leia oma arvuti IP-aadress:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Jõudlusprobleemid

**Aeglased vastused**:
1. Kontrolli, kas mudel kasutab GPU kiirendust: `foundry model ls`
2. Veendu, et süsteemiressursse oleks piisavalt (RAM/GPU mälu)
3. Kaalu testimiseks väiksema mudeli kasutamist

**Mäluprobleemid**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Kasutusjuhend

### Põhivestlus

1. **Vali mudel**: Vali ripploendist (kuvab Foundry Locali mudeleid)
2. **Sisesta sõnum**: Kasuta allosas olevat tekstisisestusvälja
3. **Saada**: Vajuta sisestusklahvi või klõpsa nuppu Send
4. **Vaata vastust**: Vaata vastuse voogedastust reaalajas

### Täiustatud funktsioonid

**Faili üleslaadimine**:
1. Klõpsa kirjaklambriikoonil
2. Laadi dokument üles (PDF, TXT jne)
3. Esita dokumendi sisu kohta küsimusi
4. Mudel analüüsib dokumenti ja vastab selle põhjal

**Kohandatud süsteemiviibad**:
1. Settings → Personalization
2. Määra kohandatud süsteemiviip
3. Loob järjepideva tehisintellekti isiksuse/käitumise

**Vestluste haldamine**:
- **Uus vestlus**: Uue vestluse alustamiseks klõpsa „+“
- **Vestluste ajalugu**: Ava külgribalt varasemad vestlused
- **Ekspordi**: Laadi vestlusajalugu tekstina alla/JSON

**Mudelite võrdlus**:
1. Ava sama Open WebUI mitmel brauseri vahekaardil
2. Vali igal vahekaardil erinev mudel
3. Võrdle vastuseid samadele viipadele

### Integreerimismustrid

**Arenduse töövoog**:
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

## Tootmiskeskkonda juurutamine

### Turvaline seadistus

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

### Mitme kasutaja seadistus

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

### Seire ja logimine

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Puhastamine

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

## Järgmised sammud

### Täiendusideed

1. **Kohandatud mudelid**: Lisa Foundry Locali enda peenhäälestatud mudelid
2. **API-integratsioon**: Ühenda Open WebUI funktsioonide kaudu väliste API-dega
3. **Dokumentide töötlemine**: Seadista täiustatud RAG-konveierid
4. **Mitmemodaalne kasutus**: Seadista pildianalüüsiks nägemismudelid

### Skaleerimisega arvestamine

- **Koormuse tasakaalustamine**: Mitu Foundry Locali eksemplari pöördpuhverserveri taga
- **Mudelite suunamine**: Erinevad mudelid eri kasutusjuhtudeks
- **Ressursside haldamine**: GPU mälu optimeerimine samaaegsete kasutajate jaoks
- **Varundusstrateegia**: Vestlusandmete ja konfiguratsioonide regulaarne varundamine

## Viited

- [Open WebUI dokumentatsioon](https://docs.openwebui.com/)
- [Open WebUI GitHubi hoidla](https://github.com/open-webui/open-webui)
- [Foundry Locali dokumentatsioon](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dockeri paigaldusjuhend](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->