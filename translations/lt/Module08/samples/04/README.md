# Pavyzdys 04: gamybinės pokalbių programos su Chainlit

Išsamus pavyzdys, kuriame pateikiami keli būdai kurti gamybai paruoštas pokalbių programas naudojant Microsoft Foundry Local; jame rasite modernias žiniatinklio sąsajas, srautinius atsakymus ir pažangiausias naršyklių technologijas.

## Kas įtraukta

- **🚀 Chainlit pokalbių programa** (`app.py`): gamybai paruošta pokalbių programa su srautiniu atsakymų pateikimu
- **🌐 WebGPU demonstracija** (`webgpu-demo/`): naršyklėje veikiantis DI išvedimas su aparatinės įrangos spartinimu
- **🎨 Open WebUI integracija** (`open-webui-guide.md`): profesionali, į ChatGPT panaši sąsaja
- **📚 Mokomasis bloknotas** (`chainlit_app.ipynb`): interaktyvi mokymosi medžiaga

## Greita pradžia

### 1. Chainlit pokalbių programa

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Atidaroma adresu: `http://localhost:8080`

### 2. WebGPU demonstracinė versija naršyklėje

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Atidaroma adresu: `http://localhost:5173`

### 3. Open WebUI sąranka

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Atidaroma adresu: `http://localhost:3000`

## Architektūros šablonai

### Vietinio ir debesijos sprendimo pasirinkimo matrica

| Scenarijus | Rekomendacija | Priežastis |
|----------|----------------|--------|
| **Privatūs duomenys** | 🏠 Vietinis (Foundry) | Duomenys niekada nepalieka įrenginio |
| **Sudėtingas samprotavimas** | ☁️ Debesija (Azure OpenAI) | Prieiga prie didesnių modelių |
| **Pokalbiai realiuoju laiku** | 🏠 Vietinis (Foundry) | Mažesnė delsa, greitesni atsakymai |
| **Dokumentų analizė** | 🔄 Hibridinis | Vietinis išgavimui, debesija analizei |
| **Kodo generavimas** | 🏠 Vietinis (Foundry) | Privatumas ir specializuoti modeliai |
| **Tyrimo užduotys** | ☁️ Debesija (Azure OpenAI) | Reikia plačios žinių bazės |

### Technologijų palyginimas

| Technologija | Paskirtis | Privalumai | Trūkumai |
|------------|----------|------|------|
| **Chainlit** | Python programuotojams, greitam prototipų kūrimui | Paprasta sąranka, srautinių duomenų palaikymas | Tik Python |
| **WebGPU** | Maksimalus privatumas, veikimas neprisijungus | Veikia naršyklėje, serverio nereikia | Ribotas modelių dydis |
| **Open WebUI** | Diegimui gamybinėje aplinkoje, komandoms | Profesionali sąsaja, naudotojų valdymas | Reikalinga Docker |

## Būtinosios sąlygos

- **Foundry Local**: Įdiegta ir veikia ([Atsisiųsti](https://aka.ms/foundry-local-installer))
- **Python**: Nuo 3.11 iki 3.13, su virtualiąja aplinka
- **Chainlit**: 2.12.0, įdiegta naudojant `Module08/requirements.txt`
- **Modelis**: Suderinamas vietinis modelis, pvz., `qwen3-0.6b`
- **Naršyklė**: Chrome/Edge su WebGPU palaikymu demonstracijoms
- **Docker**: Skirta Open WebUI (pasirinktinai)

## Diegimas ir sąranka

### 1. Python aplinkos sąranka

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local sąranka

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

## Pavyzdinės programos

### Chainlit pokalbių programa

**Funkcijos:**
- 🚀 **Srautinis pateikimas realiuoju laiku**: Žetonai rodomi juos generuojant
- 🛡️ **Patikimas klaidų apdorojimas**: Sklandus veikimo pablogėjimas ir atkūrimas
- 🎨 **Moderni sąsaja**: Iš karto paruošta naudoti profesionali pokalbių sąsaja
- 🔧 **Lanksti konfigūracija**: Aplinkos kintamieji ir automatinis aptikimas
- 📱 **Prisitaikantis dizainas**: Veikia staliniuose ir mobiliuosiuose įrenginiuose

**Greita pradžia:**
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

### WebGPU demonstracija naršyklėje

**Funkcijos:**
- 🌐 **DI veikia naršyklėje**: Serverio nereikia, viskas vyksta naršyklėje
- ⚡ **WebGPU spartinimas**: Aparatinės įrangos spartinimas, kai įmanomas
- 🔒 **Maksimalus privatumas**: Duomenys niekada nepalieka jūsų įrenginio
- 🎯 **Nereikia diegti**: Veikia bet kurioje suderinamoje naršyklėje
- 🔄 **Sklandus perėjimas prie atsarginio veikimo režimo**: Jei WebGPU nepasiekiamas, naudojamas CPU

**Paleidimas:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI integracija

**Funkcijos:**
- 🎨 **Į ChatGPT panaši sąsaja**: Profesionali, pažįstama sąsaja
- 👥 **Kelių naudotojų palaikymas**: Naudotojų paskyros ir pokalbių istorija
- 📁 **Failų apdorojimas**: Įkelkite ir analizuokite dokumentus
- 🔄 **Modelių perjungimas**: Lengvas skirtingų modelių perjungimas
- 🐳 **Diegimas naudojant Docker**: Gamybai paruošta, konteinerizuota sąranka

**Greita sąranka:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Konfigūracijos žinynas

### Aplinkos kintamieji

| Kintamasis | Aprašas | Numatytoji reikšmė | Pavyzdys |
|----------|-------------|---------|----------|
| `MODEL` | Naudotinas modelio pseudonimas | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local galinis punktas | Aptinkama automatiškai | `http://localhost:<port>` |
| `API_KEY` | API raktas (vietiniam naudojimui neprivaloma) | `""` | `your-api-key` |

## Trikčių šalinimas

### Dažnos problemos

**Chainlit programa:**

1. **Tarnyba nepasiekiama:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Prievadų konfliktai:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python aplinkos problemos:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU demonstracija:**

1. **WebGPU nepalaikomas:**
   - Atnaujinkite į Chrome/Edge 113+
   - Įgalinkite WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Patikrinkite GPU būseną: `chrome://gpu`
   - Demonstracinė versija automatiškai pereis prie CPU

2. **Modelio įkėlimo klaidos:**
   - Įsitikinkite, kad modelio atsisiuntimui yra interneto ryšys
   - Naršyklės konsolėje patikrinkite, ar nėra CORS klaidų
   - Įsitikinkite, kad pateikiate per HTTP (ne per file://)

**Open WebUI:**

1. **Ryšys atmestas:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modeliai nerodomi:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Patikros sąrašas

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

## Išplėstinis naudojimas

### Našumo optimizavimas

**Chainlit:**
- Naudokite srautinį pateikimą, kad našumas atrodytų geresnis
- Didelio lygiagretumo atveju įdiekite ryšių telkimą
- Talpykloje saugokite modelio atsakymus į pasikartojančias užklausas
- Stebėkite atminties naudojimą, kai pokalbių istorija ilga

**WebGPU:**
- Naudokite WebGPU, kad užtikrintumėte maksimalų privatumą ir greitį
- Mažesniems modeliams taikykite modelių kvantavimą
- Foniniam apdorojimui naudokite Web Workers
- Kompiliuotus modelius saugokite naršyklės atmintinėje

**Open WebUI:**
- Pokalbių istorijai naudokite nuolatinius tomus
- Docker konteineriui nustatykite išteklių apribojimus
- Įdiekite naudotojų duomenų atsarginių kopijų kūrimo strategijas
- SSL užbaigimui nustatykite atvirkštinį tarpinį serverį

### Integravimo šablonai

**Hibridinis vietinis/debesijos:**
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

**Daugiarūšis konvejeris:**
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

## Diegimas gamybinėje aplinkoje

### Saugumo aspektai

- **API raktai**: Naudokite aplinkos kintamuosius, niekada neįrašykite reikšmių tiesiai į kodą
- **Tinklas**: Gamybinėje aplinkoje naudokite HTTPS; komandos prieigai apsvarstykite VPN
- **Prieigos kontrolė**: Open WebUI įdiekite autentifikavimą
- **Duomenų privatumas**: Patikrinkite, kurie duomenys lieka vietoje, o kurie siunčiami į debesiją
- **Naujinimai**: Atnaujinkite Foundry Local ir konteinerius

### Stebėjimas ir priežiūra

- **Veikimo patikros**: Įdiekite galinių punktų stebėjimą
- **Žurnalai**: Centralizuokite visų komponentų žurnalus
- **Rodikliai**: Stebėkite atsakymo trukmę, klaidų dažnį ir išteklių naudojimą
- **Atsarginės kopijos**: Reguliariai kurkite pokalbių duomenų ir konfigūracijų atsargines kopijas

## Nuorodos ir ištekliai

### Dokumentacija
- [Chainlit dokumentacija](https://docs.chainlit.io/) - Išsamus sistemos vadovas
- [Foundry Local dokumentacija](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Oficiali Microsoft dokumentacija
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU integracija
- [Open WebUI dokumentacija](https://docs.openwebui.com/) - Išplėstinė konfigūracija

### Pavyzdiniai failai
- [`app.py`](../../../../../Module08/samples/04/app.py) - Gamybai paruošta Chainlit programa
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Mokomasis bloknotas
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Naršyklėje veikiantis DI išvedimas
- [`open-webui-guide.md`](./open-webui-guide.md) - Išsami Open WebUI sąranka

### Susiję pavyzdžiai
- [4 sesijos dokumentacija](../../04.CuttingEdgeModels.md) - Išsamus sesijos vadovas
- [Foundry Local pavyzdžiai](https://github.com/microsoft/foundry-local/tree/main/samples) - Oficialūs pavyzdžiai

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->