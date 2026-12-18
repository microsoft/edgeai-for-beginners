# Open WebUI ir Foundry Local integravimo vadovas

Šiame vadove parodyta, kaip prijungti Open WebUI prie Microsoft Foundry Local ir gauti profesionalią, į ChatGPT panašią sąsają, veikiančią su jūsų vietiniais DI modeliais.

## Apžvalga

Open WebUI suteikia modernią, patogią pokalbių sąsają, kurią galima prijungti prie bet kurios su OpenAI suderinamos API. Prijungę ją prie Foundry Local, gausite:

- **Profesionali sąsaja**: Į ChatGPT panaši sąsaja su moderniu dizainu
- **Vietinis privatumas**: Visas apdorojimas vyksta jūsų įrenginyje
- **Modelių perjungimas**: Lengva perjungti skirtingus vietinius modelius
- **Pokalbių istorija**: Išsaugoma pokalbių istorija ir kontekstas
- **Failų įkėlimas**: Dokumentų analizės ir failų apdorojimo galimybės
- **Tinkintos asmenybės**: Sistemos raginimų ir vaidmens tinkinimas

## Būtinosios sąlygos

### Reikalinga programinė įranga

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Įkelti modelį

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Greitoji sąranka (Rekomenduojama)

### 1 žingsnis: paleiskite Open WebUI naudodami Docker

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

### 2 žingsnis: pradinis nustatymas

1. **Atidarykite naršyklę**: Eikite adresu `http://localhost:3000`
2. **Sukurkite paskyrą**: Sukurkite administratoriaus naudotoją (pirmasis naudotojas tampa administratoriumi)
3. **Patikrinkite ryšį**: Modeliai turėtų būti automatiškai rodomi išskleidžiamajame sąraše

### 3 žingsnis: išbandykite ryšį

1. Išskleidžiamajame sąraše pasirinkite modelį (pvz., „qwen3-0.6b“)
2. Įveskite bandomąją žinutę: „Sveiki! Ar galite prisistatyti?
3. Turėtumėte matyti srautinį vietinio modelio atsakymą

## Išplėstinė konfigūracija

### Aplinkos kintamieji

| Kintamasis | Paskirtis | Numatytoji reikšmė | Pavyzdys |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local galinis punktas | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API raktas (reikalingas, bet vietoje nenaudojamas) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Seanso šifravimo raktas | sugeneruojamas automatiškai | `your-secret-key` |
| `ENABLE_SIGNUP` | Leisti registruoti naujus naudotojus | `True` | `False` |

### Rankinė konfigūracija (Alternatyva)

Jei aplinkos kintamieji neveikia, konfigūruokite rankiniu būdu:

1. **Atidarykite nustatymus**: Spustelėkite „Settings“ (krumpliaračio piktograma)
2. **Eikite į ryšių skiltį**: Nustatymai → Ryšiai → OpenAI
3. **Nustatykite API informaciją**:
   - API bazinis URL: `http://host.docker.internal:<port>/v1`
   - API raktas: `foundry-local-key` (tinka bet kokia reikšmė)
4. **Išsaugokite ir išbandykite**: Spustelėkite „Save“, tada išbandykite su modeliu

### Nuolatinis duomenų saugojimas

Jei norite išsaugoti pokalbius ir nustatymus:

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

## Trikčių šalinimas

### Ryšio problemos

**Problema**: "Ryšys atmestas“ arba modeliai neįkeliami

**Sprendimai**:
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

### Modelis nerodomas

**Problema**: Open WebUI išskleidžiamajame sąraše nerodo jokių modelių

**Derinimo veiksmai**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Sprendimas**: Įsitikinkite, kad modelis tinkamai įkeltas:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker tinklo problemos

**Problema**: `host.docker.internal` nepavyksta nustatyti

**Windows sprendimas**:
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

**Alternatyva**: Sužinokite savo kompiuterio IP adresą:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Našumo problemos

**Lėti atsakymai**:
1. Patikrinkite, ar modelis naudoja GPU spartinimą: `foundry model ls`
2. Patikrinkite, ar pakanka sistemos išteklių (RAM/GPU atmintis)
3. Bandymams apsvarstykite galimybę naudoti mažesnį modelį

**Atminties problemos**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Naudojimo vadovas

### Paprastas pokalbis

1. **Pasirinkite modelį**: Pasirinkite iš išskleidžiamojo sąrašo (rodomi Foundry Local modeliai)
2. **Įveskite žinutę**: Naudokite apačioje esantį teksto lauką
3. **Siųsti**: Paspauskite Enter arba spustelėkite mygtuką „Siųsti“
4. **Peržiūrėkite atsakymą**: Stebėkite atsakymą realiuoju laiku

### Išplėstinės funkcijos

**Failo įkėlimas**:
1. Spustelėkite sąvaržėlės piktogramą
2. Įkelkite dokumentą (PDF, TXT ir kt.)
3. Užduokite klausimų apie turinį
4. Modelis išanalizuos dokumentą ir atsakys pagal jo turinį

**Tinkinti sistemos raginimai**:
1. Nustatymai → Personalizavimas
2. Nustatykite tinkintą sistemos raginimą
3. Sukuria nuoseklią DI asmenybę/elgseną

**Pokalbių tvarkymas**:
- **Naujas pokalbis**: Spustelėkite „+“, kad pradėtumėte naują pokalbį
- **Pokalbių istorija**: Ankstesnius pokalbius rasite šoninėje juostoje
- **Eksportuoti**: Atsisiųskite pokalbių istoriją kaip tekstą/JSON

**Modelių palyginimas**:
1. Atidarykite kelis tos pačios Open WebUI egzemplioriaus naršyklės skirtukus
2. Kiekviename skirtuke pasirinkite skirtingą modelį
3. Palyginkite atsakymus į tuos pačius raginimus

### Integravimo šablonai

**Kūrimo eiga**:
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

## Diegimas gamybinėje aplinkoje

### Saugi sąranka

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

### Kelių naudotojų sąranka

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

### Stebėjimas ir žurnalų registravimas

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Valymas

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

## Tolesni veiksmai

### Tobulinimo idėjos

1. **Tinkinti modeliai**: Pridėkite savo tiksliai suderintus modelius prie Foundry Local
2. **API integravimas**: Prijunkite išorines API naudodami Open WebUI funkcijas
3. **Dokumentų apdorojimas**: Sukonfigūruokite išplėstinius RAG procesus
4. **Daugiarūšis apdorojimas**: Sukonfigūruokite vaizdo modelius vaizdams analizuoti

### Mastelio didinimo aspektai

- **Apkrovos balansavimas**: Keli Foundry Local egzemplioriai už atvirkštinio tarpinio serverio
- **Modelių parinkimas**: Skirtingi modeliai skirtingoms naudojimo situacijoms
- **Išteklių valdymas**: GPU atminties optimizavimas, kai vienu metu naudojasi keli naudotojai
- **Atsarginių kopijų strategija**: Reguliariai kurkite pokalbių duomenų ir konfigūracijų atsargines kopijas

## Nuorodos

- [Open WebUI dokumentacija](https://docs.openwebui.com/)
- [Open WebUI GitHub saugykla](https://github.com/open-webui/open-webui)
- [Foundry Local dokumentacija](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker diegimo vadovas](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->