# Exemplul 04: Aplicații de chat pentru producție cu Chainlit

Un exemplu cuprinzător care demonstrează mai multe abordări pentru crearea unor aplicații de chat pregătite pentru producție folosind Microsoft Foundry Local, cu interfețe web moderne, răspunsuri în flux și tehnologii de browser de ultimă generație.

## Ce este inclus

- **🚀 Aplicație de chat Chainlit** (`app.py`): aplicație de chat pregătită pentru producție, cu răspunsuri în flux
- **🌐 Demonstrație WebGPU** (`webgpu-demo/`): inferență AI în browser, cu accelerare hardware
- **🎨 Integrare Open WebUI** (`open-webui-guide.md`): interfață profesională, similară cu ChatGPT
- **📚 Notă educațională** (`chainlit_app.ipynb`): materiale interactive de învățare

## Pornire rapidă

### 1. Aplicația de chat Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Se deschide la: `http://localhost:8080`

### 2. Demonstrație WebGPU în browser

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Se deschide la: `http://localhost:5173`

### 3. Configurarea Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Se deschide la: `http://localhost:3000`

## Modele de arhitectură

### Matrice de decizie: local sau cloud

| Scenariu | Recomandare | Motiv |
|----------|----------------|--------|
| **Date sensibile din punctul de vedere al confidențialității** | 🏠 Local (Foundry) | Datele nu părăsesc niciodată dispozitivul |
| **Raționament complex** | ☁️ Cloud (Azure OpenAI) | Acces la modele mai mari |
| **Chat în timp real** | 🏠 Local (Foundry) | Latență mai mică, răspunsuri mai rapide |
| **Analiza documentelor** | 🔄 Hibrid | Local pentru extragere, cloud pentru analiză |
| **Generarea de cod** | 🏠 Local (Foundry) | Confidențialitate + modele specializate |
| **Sarcini de cercetare** | ☁️ Cloud (Azure OpenAI) | Este necesară o bază largă de cunoștințe |

### Comparație între tehnologii

| Tehnologie | Scenariu de utilizare | Avantaje | Dezavantaje |
|------------|----------|------|------|
| **Chainlit** | Dezvoltatori Python, prototipare rapidă | Configurare ușoară, suport pentru răspunsuri în flux | Doar Python |
| **WebGPU** | Confidențialitate maximă, scenarii offline | Nativ în browser, nu este nevoie de server | Dimensiune limitată a modelului |
| **Open WebUI** | Implementare în producție, echipe | Interfață profesională, gestionarea utilizatorilor | Necesită Docker |

## Cerințe preliminare

- **Foundry Local**: Instalat și în execuție ([Descărcare](https://aka.ms/foundry-local-installer))
- **Python**: 3.11–3.13 cu mediu virtual
- **Chainlit**: 2.12.0, instalat din `Module08/requirements.txt`
- **Model**: Un model local compatibil, precum `qwen3-0.6b`
- **Browser**: Chrome/Edge cu suport WebGPU pentru demonstrații
- **Docker**: Pentru Open WebUI (opțional)

## Instalare și configurare

### 1. Configurarea mediului Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configurarea Foundry Local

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

## Aplicații demonstrative

### Aplicație de chat Chainlit

**Caracteristici:**
- 🚀 **Redare în flux în timp real**: Tokenurile apar pe măsură ce sunt generate
- 🛡️ **Gestionarea robustă a erorilor**: Degradare elegantă și recuperare
- 🎨 **Interfață modernă**: Interfață profesională de chat, gata de utilizare
- 🔧 **Configurare flexibilă**: Variabile de mediu și detectare automată
- 📱 **Design adaptabil**: Funcționează pe computere desktop și dispozitive mobile

**Pornire rapidă:**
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

### Demonstrație WebGPU în browser

**Caracteristici:**
- 🌐 **AI nativă în browser**: Nu necesită server, rulează în întregime în browser
- ⚡ **Accelerare WebGPU**: Accelerare hardware atunci când este disponibilă
- 🔒 **Confidențialitate maximă**: Datele nu părăsesc niciodată dispozitivul
- 🎯 **Fără instalare**: Funcționează în orice browser compatibil
- 🔄 **Alternativă elegantă**: Folosește CPU-ul dacă WebGPU nu este disponibil

**Rulare:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Integrare Open WebUI

**Caracteristici:**
- 🎨 **Interfață similară cu ChatGPT**: Interfață profesională și familiară
- 👥 **Suport pentru mai mulți utilizatori**: Conturi de utilizator și istoric al conversațiilor
- 📁 **Procesarea fișierelor**: Încarcă și analizează documente
- 🔄 **Schimbarea modelului**: Schimbare ușoară între diferite modele
- 🐳 **Implementare Docker**: Configurare containerizată, pregătită pentru producție

**Configurare rapidă:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Referință de configurare

### Variabile de mediu

| Variabilă | Descriere | Valoare implicită | Exemplu |
|----------|-------------|---------|----------|
| `MODEL` | Aliasul modelului de utilizat | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Punctul final Foundry Local | Detectat automat | `http://localhost:<port>` |
| `API_KEY` | Cheie API (opțională pentru utilizare locală) | `""` | `your-api-key` |

## Depanare

### Probleme frecvente

**Aplicația Chainlit:**

1. **Serviciul nu este disponibil:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Conflicte de porturi:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Probleme cu mediul Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Demonstrația WebGPU:**

1. **WebGPU nu este acceptat:**
   - Actualizează la Chrome/Edge 113+
   - Activează WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Verifică starea GPU-ului: `chrome://gpu`
   - Demonstrația va trece automat la CPU ca alternativă

2. **Erori la încărcarea modelului:**
   - Asigură-te că există o conexiune la internet pentru descărcarea modelului
   - Verifică dacă există erori CORS în consola browserului
   - Asigură-te că îl servești prin HTTP (nu prin file://)

**Open WebUI:**

1. **Conexiune refuzată:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modelele nu apar:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Listă de verificare pentru validare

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

## Utilizare avansată

### Optimizarea performanței

**Chainlit:**
- Folosește răspunsuri în flux pentru o performanță percepută mai bună
- Implementează gruparea conexiunilor pentru concurență ridicată
- Memorează în cache răspunsurile modelului pentru interogări repetate
- Monitorizează utilizarea memoriei pentru istorii lungi ale conversațiilor

**WebGPU:**
- Folosește WebGPU pentru confidențialitate și viteză maxime
- Implementează cuantizarea modelului pentru modele mai mici
- Folosește Web Workers pentru procesarea în fundal
- Memorează modelele compilate în cache-ul browserului

**Open WebUI:**
- Folosește volume persistente pentru istoricul conversațiilor
- Configurează limitele de resurse pentru containerul Docker
- Implementează strategii de backup pentru datele utilizatorilor
- Configurează un proxy invers pentru terminarea SSL

### Modele de integrare

**Local hibrid/Cloud:**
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

**Flux de lucru multimodal:**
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

## Implementare în producție

### Considerații de securitate

- **Chei API**: Folosește variabile de mediu, nu le codifica niciodată direct
- **Rețea**: Folosește HTTPS în producție și ia în considerare un VPN pentru accesul echipei
- **Controlul accesului**: Implementează autentificarea pentru Open WebUI
- **Confidențialitatea datelor**: Verifică ce date rămân local și care ajung în cloud
- **Actualizări**: Menține Foundry Local și containerele actualizate

### Monitorizare și întreținere

- **Verificări de stare**: Implementează monitorizarea punctelor finale
- **Jurnalizare**: Centralizează jurnalele tuturor componentelor
- **Indicatori**: Urmărește timpii de răspuns, ratele de eroare și utilizarea resurselor
- **Backup**: Copii de rezervă regulate ale datelor conversațiilor și configurațiilor

## Referințe și resurse

### Documentație
- [Documentația Chainlit](https://docs.chainlit.io/) - Ghid complet al cadrului de lucru
- [Documentația Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Documentația oficială Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Integrarea WebGPU
- [Documentația Open WebUI](https://docs.openwebui.com/) - Configurare avansată

### Fișiere demonstrative
- [`app.py`](../../../../../Module08/samples/04/app.py) - Aplicație Chainlit pentru producție
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Notă educațională
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Inferență AI în browser
- [`open-webui-guide.md`](./open-webui-guide.md) - Configurare completă Open WebUI

### Exemple conexe
- [Documentația sesiunii 4](../../04.CuttingEdgeModels.md) - Ghid complet al sesiunii
- [Exemple Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Exemple oficiale

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->