# Vzorec 04: Produkcijske klepetalne aplikacije s Chainlit

Obsežen vzorec, ki prikazuje več pristopov k izdelavi produkcijsko pripravljenih klepetalnih aplikacij z uporabo Microsoft Foundry Local, s sodobnimi spletnimi vmesniki, pretočnimi odgovori in najsodobnejšimi brskalniškimi tehnologijami.

## Kaj je vključeno

- **🚀 Klepetalna aplikacija Chainlit** (`app.py`): Produkcijsko pripravljena klepetalna aplikacija s pretočnimi odgovori
- **🌐 Predstavitev WebGPU** (`webgpu-demo/`): Sklepanje z UI v brskalniku s strojno pospešitvijo
- **🎨 Integracija Open WebUI** (`open-webui-guide.md`): Profesionalni vmesnik, podoben ChatGPT
- **📚 Izobraževalni zvezek** (`chainlit_app.ipynb`): Interaktivno učno gradivo

## Hitri začetek

### 1. Klepetalna aplikacija Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Odpre se na: `http://localhost:8080`

### 2. Brskalniška predstavitev WebGPU

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Odpre se na: `http://localhost:5173`

### 3. Nastavitev Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Odpre se na: `http://localhost:3000`

## Arhitekturni vzorci

### Odločitvena matrika: lokalno ali oblak

| Scenarij | Priporočilo | Razlog |
|----------|----------------|--------|
| **Podatki, občutljivi z vidika zasebnosti** | 🏠 Lokalno (Foundry) | Podatki nikoli ne zapustijo naprave |
| **Kompleksno sklepanje** | ☁️ Oblak (Azure OpenAI) | Dostop do večjih modelov |
| **Klepet v realnem času** | 🏠 Lokalno (Foundry) | Manjša zakasnitev, hitrejši odgovori |
| **Analiza dokumentov** | 🔄 Hibridno | Lokalno za pridobivanje podatkov, oblak za analizo |
| **Ustvarjanje kode** | 🏠 Lokalno (Foundry) | Zasebnost + specializirani modeli |
| **Raziskovalne naloge** | ☁️ Oblak (Azure OpenAI) | Potrebna je obsežna baza znanja |

### Primerjava tehnologij

| Tehnologija | Primer uporabe | Prednosti | Slabosti |
|------------|----------|------|------|
| **Chainlit** | Razvijalci Python, hitro izdelovanje prototipov | Preprosta nastavitev, podpora za pretočne odgovore | Samo Python |
| **WebGPU** | Največja zasebnost, uporaba brez povezave | Deluje neposredno v brskalniku, strežnik ni potreben | Omejena velikost modela |
| **Open WebUI** | Produkcijska uvedba, ekipe | Profesionalni uporabniški vmesnik, upravljanje uporabnikov | Potreben je Docker |

## Predpogoji

- **Foundry Local**: Nameščen in zagnan ([Prenos](https://aka.ms/foundry-local-installer))
- **Python**: Od 3.11 do 3.13 z navideznim okoljem
- **Chainlit**: 2.12.0, nameščen iz `Module08/requirements.txt`
- **Model**: Združljiv lokalni model, na primer `qwen3-0.6b`
- **Brskalnik**: Chrome/Edge s podporo za WebGPU za predstavitve
- **Docker**: Za Open WebUI (izbirno)

## Namestitev in nastavitev

### 1. Nastavitev okolja Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Nastavitev Foundry Local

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

## Vzorčne aplikacije

### Klepetalna aplikacija Chainlit

**Funkcije:**
- 🚀 **Pretočno predvajanje v realnem času**: Žetoni se prikazujejo sproti med ustvarjanjem
- 🛡️ **Zanesljiva obravnava napak**: Nemoteno delovanje in obnovitev
- 🎨 **Sodoben uporabniški vmesnik**: Profesionalni klepetalni vmesnik, pripravljen za uporabo
- 🔧 **Prilagodljiva konfiguracija**: Spremenljivke okolja in samodejno zaznavanje
- 📱 **Prilagodljiva zasnova**: Deluje na namiznih in mobilnih napravah

**Hitri začetek:**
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

### Brskalniška predstavitev WebGPU

**Funkcije:**
- 🌐 **UI neposredno v brskalniku**: Strežnik ni potreben; vse deluje v brskalniku
- ⚡ **Pospeševanje z WebGPU**: Strojno pospeševanje, kadar je na voljo
- 🔒 **Največja zasebnost**: Podatki nikoli ne zapustijo vaše naprave
- 🎯 **Brez namestitve**: Deluje v vsakem združljivem brskalniku
- 🔄 **Nemoten preklop**: Če WebGPU ni na voljo, se uporabi procesor

**Zagon:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Integracija Open WebUI

**Funkcije:**
- 🎨 **Vmesnik, podoben ChatGPT**: Profesionalen in znan uporabniški vmesnik
- 👥 **Podpora za več uporabnikov**: Uporabniški računi in zgodovina pogovorov
- 📁 **Obdelava datotek**: Nalaganje in analiza dokumentov
- 🔄 **Preklapljanje med modeli**: Preprosto preklapljanje med različnimi modeli
- 🐳 **Uvedba z Dockerjem**: Produkcijsko pripravljena nastavitev v vsebnikih

**Hitra nastavitev:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Referenca konfiguracije

### Spremenljivke okolja

| Spremenljivka | Opis | Privzeto | Primer |
|----------|-------------|---------|----------|
| `MODEL` | Vzdevek modela za uporabo | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Končna točka Foundry Local | Samodejno zaznano | `http://localhost:<port>` |
| `API_KEY` | Ključ API-ja (za lokalno uporabo ni obvezen) | `""` | `your-api-key` |

## Odpravljanje težav

### Pogoste težave

**Aplikacija Chainlit:**

1. **Storitev ni na voljo:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Spori glede vrat:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Težave z okoljem Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Predstavitev WebGPU:**

1. **WebGPU ni podprt:**
   - Posodobite brskalnik na Chrome/Edge 113 ali novejši
   - Omogočite WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Preverite stanje grafičnega procesorja: `chrome://gpu`
   - Predstavitev bo samodejno prešla na uporabo procesorja

2. **Napake pri nalaganju modela:**
   - Za prenos modela zagotovite internetno povezavo
   - V konzoli brskalnika preverite napake CORS
   - Preverite, ali vsebino strežete prek HTTP (ne prek file://)

**Open WebUI:**

1. **Povezava zavrnjena:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modeli niso prikazani:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Kontrolni seznam za preverjanje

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

## Napredna uporaba

### Optimizacija zmogljivosti

**Chainlit:**
- Za boljši zaznani odzivni čas uporabite pretočno predvajanje
- Pri veliki sočasnosti vzpostavite skupno rabo povezav
- Odgovore modela predpomnite za ponavljajoče se poizvedbe
- Pri dolgih zgodovinah pogovorov spremljajte porabo pomnilnika

**WebGPU:**
- Za največjo zasebnost in hitrost uporabite WebGPU
- Za manjše modele uporabite kvantizacijo modela
- Za obdelavo v ozadju uporabite spletne delavce
- Prevedene modele predpomnite v shrambi brskalnika

**Open WebUI:**
- Za zgodovino pogovorov uporabite trajne nosilce podatkov
- Nastavite omejitve virov za vsebnik Docker
- Vzpostavite strategije varnostnega kopiranja uporabniških podatkov
- Za zaključek SSL nastavite povratni posredniški strežnik

### Vzorci integracije

**Hibridno: lokalno/oblak:**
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

**Večmodalni cevovod:**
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

## Produkcijska uvedba

### Varnostni vidiki

- **Ključi API**: Uporabljajte spremenljivke okolja; nikoli jih ne zapišite neposredno v kodo
- **Omrežje**: V produkciji uporabljajte HTTPS; za dostop ekipe razmislite o VPN-u
- **Nadzor dostopa**: Za Open WebUI uvedite preverjanje pristnosti
- **Zasebnost podatkov**: Preverite, kateri podatki ostanejo lokalni in kateri se pošljejo v oblak
- **Posodobitve**: Foundry Local in vsebnike posodabljajte

### Spremljanje in vzdrževanje

- **Preverjanje stanja**: Uvedite spremljanje končnih točk
- **Beleženje**: Centralizirajte dnevnike vseh komponent
- **Meritve**: Spremljajte odzivne čase, stopnje napak in porabo virov
- **Varnostno kopiranje**: Redno varnostno kopirajte podatke pogovorov in konfiguracije

## Reference in viri

### Dokumentacija
- [Dokumentacija Chainlit](https://docs.chainlit.io/) - Popoln vodnik po ogrodju
- [Dokumentacija Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Uradna Microsoftova dokumentacija
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Integracija WebGPU
- [Dokumentacija Open WebUI](https://docs.openwebui.com/) - Napredna konfiguracija

### Vzorčne datoteke
- [`app.py`](../../../../../Module08/samples/04/app.py) - Produkcijska aplikacija Chainlit
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Izobraževalni zvezek
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Sklepanje z UI v brskalniku
- [`open-webui-guide.md`](./open-webui-guide.md) - Celotna nastavitev Open WebUI

### Sorodni vzorci
- [Dokumentacija 4. srečanja](../../04.CuttingEdgeModels.md) - Popoln vodnik po srečanju
- [Vzorci Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Uradni vzorci

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->