# Näidis 04: tootmiskeskkonna vestlusrakendused Chainlitiga

Põhjalik näidis, mis tutvustab mitut lähenemist Microsoft Foundry Locali abil tootmiskeskkonnaks valmis vestlusrakenduste loomisele ning hõlmab tänapäevaseid veebiliideseid, voogvastuseid ja tipptasemel brauseritehnoloogiaid.

## Mida näidis sisaldab

- **🚀 Chainliti vestlusrakendus** (`app.py`): tootmiskeskkonnaks valmis vestlusrakendus voogedastusega
- **🌐 WebGPU demo** (`webgpu-demo/`): riistvarakiirendusega tehisintellekti järeldamine brauseris
- **🎨 Open WebUI integratsioon** (`open-webui-guide.md`): professionaalne ChatGPT-laadne liides
- **📚 Õppematerjalide märkmik** (`chainlit_app.ipynb`): interaktiivsed õppematerjalid

## Kiirjuhend

### 1. Chainliti vestlusrakendus

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Avaneb aadressil: `http://localhost:8080`

### 2. WebGPU brauseridemo

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Avaneb aadressil: `http://localhost:5173`

### 3. Open WebUI seadistamine

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Avaneb aadressil: `http://localhost:3000`

## Arhitektuurimustrid

### Kohaliku ja pilvelahenduse valikumaatriks

| Stsenaarium | Soovitus | Põhjus |
|----------|----------------|--------|
| **Privaatsustundlikud andmed** | 🏠 Kohalik (Foundry) | Andmed ei lahku kunagi seadmest |
| **Keerukas arutlus** | ☁️ Pilv (Azure OpenAI) | Juurdepääs suurematele mudelitele |
| **Reaalajas vestlus** | 🏠 Kohalik (Foundry) | Väiksem latentsus ja kiiremad vastused |
| **Dokumentide analüüs** | 🔄 Hübriidne | Kohalik eraldamiseks, pilv analüüsiks |
| **Koodi genereerimine** | 🏠 Kohalik (Foundry) | Privaatsus ja spetsialiseeritud mudelid |
| **Uurimisülesanded** | ☁️ Pilv (Azure OpenAI) | Vaja on laia teadmistebaasi |

### Tehnoloogiate võrdlus

| Tehnoloogia | Kasutusjuht | Eelised | Puudused |
|------------|----------|------|------|
| **Chainlit** | Pythoni arendajad, kiire prototüüpimine | Lihtne seadistamine, voogedastuse tugi | Ainult Python |
| **WebGPU** | Maksimaalne privaatsus, võrguühenduseta kasutus | Brauseripõhine, serverit pole vaja | Piiratud mudelisuurus |
| **Open WebUI** | Tootmiskeskkonda juurutamine, meeskonnad | Professionaalne kasutajaliides, kasutajahaldus | Vajab Dockerit |

## Eeltingimused

- **Foundry Local**: Paigaldatud ja käivitatud ([Laadi alla](https://aka.ms/foundry-local-installer))
- **Python**: 3.11–3.13 koos virtuaalkeskkonnaga
- **Chainlit**: 2.12.0, paigaldatud käsuga `Module08/requirements.txt`
- **Mudel**: Ühilduv kohalik mudel, näiteks `qwen3-0.6b`
- **Brauser**: Chrome/Edge WebGPU toega demode jaoks
- **Docker**: Open WebUI jaoks (valikuline)

## Paigaldamine ja seadistamine

### 1. Pythoni keskkonna seadistamine

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Locali seadistamine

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

## Näidisrakendused

### Chainliti vestlusrakendus

**Funktsioonid:**
- 🚀 **Reaalajas voogedastus**: Märgid ilmuvad genereerimise ajal
- 🛡️ **Töökindel veakäsitlus**: Sujuv jätkamine ja taastamine
- 🎨 **Tänapäevane kasutajaliides**: Professionaalne vestlusliides kohe kasutamiseks valmis
- 🔧 **Paindlik seadistamine**: Keskkonnamuutujad ja automaattuvastus
- 📱 **Kohanduv kujundus**: Töötab nii lauaarvutites kui ka mobiilseadmetes

**Kiirjuhend:**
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

### WebGPU brauseridemo

**Funktsioonid:**
- 🌐 **Brauseripõhine tehisintellekt**: Serverit pole vaja, töötab täielikult brauseris
- ⚡ **WebGPU kiirendus**: Riistvarakiirendus, kui see on saadaval
- 🔒 **Maksimaalne privaatsus**: Andmed ei lahku kunagi sinu seadmest
- 🎯 **Paigaldamist pole vaja**: Töötab mis tahes ühilduvas brauseris
- 🔄 **Sujuv varulahendus**: WebGPU puudumisel kasutatakse protsessorit

**Käivitamine:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI integratsioon

**Funktsioonid:**
- 🎨 **ChatGPT-laadne liides**: Professionaalne ja tuttav kasutajaliides
- 👥 **Mitme kasutaja tugi**: Kasutajakontod ja vestluste ajalugu
- 📁 **Failide töötlemine**: Dokumentide üleslaadimine ja analüüsimine
- 🔄 **Mudeli vahetamine**: Lihtne eri mudelite vahel vahetamine
- 🐳 **Dockeriga juurutamine**: Tootmiskeskkonnaks valmis konteinerlahendus

**Kiirseadistus:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Seadistuse teatmik

### Keskkonnamuutujad

| Muutuja | Kirjeldus | Vaikeväärtus | Näide |
|----------|-------------|---------|----------|
| `MODEL` | Kasutatav mudeli alias | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Locali lõpp-punkt | Tuvastatakse automaatselt | `http://localhost:<port>` |
| `API_KEY` | API-võti (kohalikus kasutuses valikuline) | `""` | `your-api-key` |

## Tõrkeotsing

### Levinud probleemid

**Chainliti rakendus:**

1. **Teenus pole saadaval:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Pordikonfliktid:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Probleemid Pythoni keskkonnaga:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU demo:**

1. **WebGPU-d ei toetata:**
   - Uuenda Chrome'ile/Edge 113 või uuem
   - Luba WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Kontrolli GPU olekut: `chrome://gpu`
   - Demo kasutab vajaduse korral automaatselt protsessorit

2. **Probleemid mudeli laadimisega:**
   - Veendu, et mudeli allalaadimiseks oleks internetiühendus
   - Kontrolli brauseri konsoolist CORS-vigu
   - Veendu, et kasutad HTTP kaudu serveerimist (mitte file://)

**Open WebUI:**

1. **Ühendusest keelduti:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Mudeleid ei kuvata:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Valideerimise kontrollnimekiri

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

## Täpsem kasutus

### Jõudluse optimeerimine

**Chainlit:**
- Kasuta vooedastust, et jõudlus tunduks parem
- Suure samaaegse koormuse korral kasuta ühenduste puhverdamist
- Vahemällu salvesta korduvate päringute mudelivastused
- Jälgi mälukasutust pikkade vestlusajalugude puhul

**WebGPU:**
- Kasuta WebGPU-d maksimaalse privaatsuse ja kiiruse saavutamiseks
- Kasuta väiksemate mudelite jaoks mudelite kvantimist
- Kasuta taustatöötluseks Web Workereid
- Salvesta kompileeritud mudelid brauseri salvestusruumi vahemällu

**Open WebUI:**
- Kasuta vestlusajaloo jaoks püsiköiteid
- Määra Dockeri konteineri ressursipiirangud
- Rakenda kasutajaandmete varundusstrateegiad
- Seadista SSL-i lõpetamiseks pöördproksi

### Integratsioonimustrid

**Hübriidne kohalik lahendus/Pilv:**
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

**Multimodaalne töötlusahel:**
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

## Tootmiskeskkonda juurutamine

### Turvalisusega seotud kaalutlused

- **API-võtmed**: Kasuta keskkonnamuutujaid, ära kunagi kirjuta võtmeid otse koodi
- **Võrk**: Kasuta tootmiskeskkonnas HTTPS-i; kaalu meeskonna juurdepääsuks VPN-i
- **Juurdepääsu kontroll**: Rakenda Open WebUI jaoks autentimine
- **Andmete privaatsus**: Auditeeri, millised andmed jäävad kohalikuks ja millised lähevad pilve
- **Uuendused**: Hoia Foundry Local ja konteinerid ajakohasena

### Seire ja hooldus

- **Tervisekontrollid**: Rakenda lõpp-punktide seire
- **Logimine**: Koonda kõigi komponentide logid
- **Mõõdikud**: Jälgi vastuseaegu, veamäärasid ja ressursikasutust
- **Varundamine**: Varunda regulaarselt vestlusandmeid ja seadistusi

## Viited ja ressursid

### Dokumentatsioon
- [Chainliti dokumentatsioon](https://docs.chainlit.io/) - Täielik raamistiku juhend
- [Foundry Locali dokumentatsioon](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Microsofti ametlik dokumentatsioon
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU integratsioon
- [Open WebUI dokumentatsioon](https://docs.openwebui.com/) - Täpsem seadistamine

### Näidisfailid
- [`app.py`](../../../../../Module08/samples/04/app.py) - Tootmiskeskkonna Chainliti rakendus
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Õppematerjalide märkmik
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Brauseripõhine tehisintellekti järeldamine
- [`open-webui-guide.md`](./open-webui-guide.md) - Open WebUI täielik seadistamine

### Seotud näited
- [4. sessiooni dokumentatsioon](../../04.CuttingEdgeModels.md) - Sessiooni täielik juhend
- [Foundry Locali näited](https://github.com/microsoft/foundry-local/tree/main/samples) - Ametlikud näited

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->