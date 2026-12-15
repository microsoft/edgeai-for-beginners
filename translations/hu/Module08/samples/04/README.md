# 04. minta: Éles környezetben használható csevegőalkalmazások Chainlittel

Átfogó minta, amely bemutatja az éles környezetben használható csevegőalkalmazások Microsoft Foundry Local segítségével történő létrehozásának különféle módjait modern webes felületekkel, folyamatos válaszokkal és korszerű böngészőtechnológiákkal.

## Mit tartalmaz

- **🚀 Chainlit csevegőalkalmazás** (`app.py`): Éles környezetben használható csevegőalkalmazás folyamatos válaszokkal
- **🌐 WebGPU-demó** (`webgpu-demo/`): Böngészőalapú MI-következtetés hardveres gyorsítással
- **🎨 Open WebUI-integráció** (`open-webui-guide.md`): Professzionális, ChatGPT-szerű felület
- **📚 Oktatási jegyzetfüzet** (`chainlit_app.ipynb`): Interaktív tananyagok

## Gyors kezdés

### 1. Chainlit csevegőalkalmazás

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Megnyílik itt: `http://localhost:8080`

### 2. WebGPU böngészős demó

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Megnyílik itt: `http://localhost:5173`

### 3. Open WebUI beállítása

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Megnyílik itt: `http://localhost:3000`

## Architekturális minták

### Helyi vagy felhőalapú megoldás döntési mátrixa

| Forgatókönyv | Javaslat | Indoklás |
|----------|----------------|--------|
| **Adatvédelem szempontjából érzékeny adatok** | 🏠 Helyi (Foundry) | Az adatok soha nem hagyják el az eszközt |
| **Összetett érvelés** | ☁️ Felhő (Azure OpenAI) | Hozzáférés nagyobb modellekhez |
| **Valós idejű csevegés** | 🏠 Helyi (Foundry) | Kisebb késleltetés, gyorsabb válaszok |
| **Dokumentumelemzés** | 🔄 Hibrid | Helyben a kinyeréshez, felhőben az elemzéshez |
| **Kódgenerálás** | 🏠 Helyi (Foundry) | Adatvédelem + speciális modellek |
| **Kutatási feladatok** | ☁️ Felhő (Azure OpenAI) | Széles körű tudásbázis szükséges |

### Technológiák összehasonlítása

| Technológia | Felhasználási terület | Előnyök | Hátrányok |
|------------|----------|------|------|
| **Chainlit** | Python-fejlesztők, gyors prototípuskészítés | Egyszerű beállítás, folyamatos válaszok támogatása | Csak Python |
| **WebGPU** | Maximális adatvédelem, offline használat | Böngészőbe épített, nincs szükség szerverre | Korlátozott modellméret |
| **Open WebUI** | Éles környezetbe telepítés, csapatok | Professzionális felület, felhasználókezelés | Docker szükséges |

## Előfeltételek

- **Foundry Local**: Telepítve és fut ([Letöltés](https://aka.ms/foundry-local-installer))
- **Python**: 3.11–3.13 virtuális környezettel
- **Chainlit**: 2.12.0, telepítés innen: `Module08/requirements.txt`
- **Modell**: Kompatibilis helyi modell, például `qwen3-0.6b`
- **Böngésző**: Chrome/Edge WebGPU-támogatással a demókhoz
- **Docker**: Az Open WebUI-hoz (nem kötelező)

## Telepítés és beállítás

### 1. Python-környezet beállítása

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local beállítása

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

## Mintabeli alkalmazások

### Chainlit csevegőalkalmazás

**Funkciók:**
- 🚀 **Valós idejű adatfolyam**: A tokenek a létrehozásukkal egy időben jelennek meg
- 🛡️ **Robusztus hibakezelés**: Zökkenőmentes működés és helyreállítás
- 🎨 **Modern felhasználói felület**: Professzionális csevegőfelület azonnal, külön beállítás nélkül
- 🔧 **Rugalmas konfiguráció**: Környezeti változók és automatikus felismerés
- 📱 **Reszponzív kialakítás**: Asztali és mobileszközökön is működik

**Gyors kezdés:**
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

### WebGPU böngészős demó

**Funkciók:**
- 🌐 **Böngészőbe épített MI**: Nincs szükség szerverre, teljes egészében a böngészőben fut
- ⚡ **WebGPU-gyorsítás**: Hardveres gyorsítás, ha rendelkezésre áll
- 🔒 **Maximális adatvédelem**: Az adatok soha nem hagyják el az eszközt
- 🎯 **Telepítés nélkül**: Bármely kompatibilis böngészőben működik
- 🔄 **Zökkenőmentes tartalékmegoldás**: WebGPU hiányában CPU-ra vált

**Futtatás:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI-integráció

**Funkciók:**
- 🎨 **ChatGPT-szerű felület**: Professzionális, megszokott felület
- 👥 **Többfelhasználós támogatás**: Felhasználói fiókok és beszélgetési előzmények
- 📁 **Fájlfeldolgozás**: Dokumentumok feltöltése és elemzése
- 🔄 **Modellváltás**: Egyszerű váltás különböző modellek között
- 🐳 **Docker-telepítés**: Éles környezetben használható, konténerizált beállítás

**Gyors beállítás:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Konfigurációs referencia

### Környezeti változók

| Változó | Leírás | Alapértelmezett | Példa |
|----------|-------------|---------|----------|
| `MODEL` | Használandó modellalias | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local-végpont | Automatikusan felismerve | `http://localhost:<port>` |
| `API_KEY` | API-kulcs (helyi használathoz nem kötelező) | `""` | `your-api-key` |

## Hibaelhárítás

### Gyakori problémák

**Chainlit-alkalmazás:**

1. **A szolgáltatás nem érhető el:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Portütközések:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python-környezettel kapcsolatos problémák:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU-demó:**

1. **A WebGPU nem támogatott:**
   - Frissítsen a Chrome-ra/Edge 113 vagy újabb verzióra
   - WebGPU engedélyezése: `chrome://flags/#enable-unsafe-webgpu`
   - GPU-állapot ellenőrzése: `chrome://gpu`
   - A demó automatikusan CPU-ra vált

2. **Modellbetöltési hibák:**
   - Gondoskodjon internetkapcsolatról a modell letöltéséhez
   - Ellenőrizze a böngésző konzolját CORS-hibák után
   - Győződjön meg arról, hogy HTTP-n keresztül szolgálja ki (ne file:-ként//)

**Open WebUI:**

1. **A kapcsolat visszautasítva:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **A modellek nem jelennek meg:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Ellenőrzőlista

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

## Haladó használat

### Teljesítményoptimalizálás

**Chainlit:**
- Használjon adatfolyamot az észlelt teljesítmény javításához
- Nagy párhuzamosság esetén alkalmazzon kapcsolat-újrafelhasználást
- Ismétlődő lekérdezések esetén gyorsítótárazza a modell válaszait
- Nagy beszélgetési előzmények mellett figyelje a memóriahasználatot

**WebGPU:**
- A maximális adatvédelem és sebesség érdekében használja a WebGPU-t
- Kisebb modellekhez alkalmazzon modellkvantálást
- Használjon Web Workereket a háttérfeldolgozáshoz
- Gyorsítótárazza a lefordított modelleket a böngésző tárhelyén

**Open WebUI:**
- Használjon állandó köteteket a beszélgetési előzmények tárolásához
- Állítson be erőforráskorlátokat a Docker-konténerhez
- Alkalmazzon biztonsági mentési stratégiákat a felhasználói adatokhoz
- Állítson be fordított proxyt az SSL-termináláshoz

### Integrációs minták

**Hibrid helyi/felhőalapú:**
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

**Többmodalitású adatfeldolgozási folyamat:**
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

## Éles környezetbe telepítés

### Biztonsági szempontok

- **API-kulcsok**: Használjon környezeti változókat, soha ne írja be közvetlenül a kódba
- **Hálózat**: Éles környezetben használjon HTTPS-t, csapatok hozzáféréséhez pedig fontolja meg a VPN-t
- **Hozzáférés-vezérlés**: Valósítson meg hitelesítést az Open WebUI-hoz
- **Adatvédelem**: Ellenőrizze, mely adatok maradnak helyben, és melyek kerülnek a felhőbe
- **Frissítések**: Tartsa naprakészen a Foundry Localt és a konténereket

### Felügyelet és karbantartás

- **Állapotellenőrzések**: Valósítson meg végpontfelügyeletet
- **Naplózás**: Összesítse az összetevőkből származó naplókat
- **Metrikák**: Kövesse nyomon a válaszidőket, a hibaarányt és az erőforrás-használatot
- **Biztonsági mentés**: Készítsen rendszeres biztonsági mentést a beszélgetési adatokról és a konfigurációkról

## Hivatkozások és források

### Dokumentáció
- [Chainlit-dokumentáció](https://docs.chainlit.io/) - A keretrendszer teljes útmutatója
- [Foundry Local-dokumentáció](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Hivatalos Microsoft-dokumentáció
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU-integráció
- [Open WebUI-dokumentáció](https://docs.openwebui.com/) - Speciális konfiguráció

### Mintafájlok
- [`app.py`](../../../../../Module08/samples/04/app.py) - Éles környezetben használható Chainlit-alkalmazás
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Oktatási jegyzetfüzet
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Böngészőalapú MI-következtetés
- [`open-webui-guide.md`](./open-webui-guide.md) - Teljes Open WebUI-beállítás

### Kapcsolódó minták
- [4. alkalom dokumentációja](../../04.CuttingEdgeModels.md) - Az alkalom teljes útmutatója
- [Foundry Local-minták](https://github.com/microsoft/foundry-local/tree/main/samples) - Hivatalos minták

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->