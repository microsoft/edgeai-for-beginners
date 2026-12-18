# Uzorak 04: Produkcijske aplikacije za razgovor s Chainlitom

Opsežan uzorak koji prikazuje više pristupa izradi produkcijski spremnih aplikacija za razgovor pomoću Microsoft Foundry Local, s modernim web-sučeljima, odgovorima u streamingu i najsuvremenijim tehnologijama preglednika.

## Što je uključeno

- **🚀 Aplikacija za razgovor Chainlit** (`app.py`): Produkcijski spremna aplikacija za razgovor s odgovorima u streamingu
- **🌐 Demo WebGPU-a** (`webgpu-demo/`): Izvođenje AI-ja u pregledniku uz hardversko ubrzanje
- **🎨 Integracija s Open WebUIjem** (`open-webui-guide.md`): Profesionalno sučelje nalik ChatGPT-u
- **📚 Obrazovna bilježnica** (`chainlit_app.ipynb`): Interaktivni materijali za učenje

## Brzi početak

### 1. Aplikacija za razgovor Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Otvara se na: `http://localhost:8080`

### 2. Demo WebGPU-a u pregledniku

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Otvara se na: `http://localhost:5173`

### 3. Postavljanje Open WebUIja

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Otvara se na: `http://localhost:3000`

## Arhitekturni obrasci

### Matrica za odlučivanje između lokalnog i oblaka

| Scenarij | Preporuka | Razlog |
|----------|----------------|--------|
| **Podaci osjetljivi na privatnost** | 🏠 Lokalno (Foundry) | Podaci nikad ne napuštaju uređaj |
| **Složeno zaključivanje** | ☁️ Oblak (Azure OpenAI) | Pristup većim modelima |
| **Razgovor u stvarnom vremenu** | 🏠 Lokalno (Foundry) | Manja latencija, brži odgovori |
| **Analiza dokumenata** | 🔄 Hibridno | Lokalno za izdvajanje, oblak za analizu |
| **Generiranje koda** | 🏠 Lokalno (Foundry) | Privatnost + specijalizirani modeli |
| **Istraživački zadaci** | ☁️ Oblak (Azure OpenAI) | Potrebna je široka baza znanja |

### Usporedba tehnologija

| Tehnologija | Slučaj upotrebe | Prednosti | Nedostaci |
|------------|----------|------|------|
| **Chainlit** | Razvojni inženjeri u Pythonu, brza izrada prototipova | Jednostavno postavljanje, podrška za streaming | Samo Python |
| **WebGPU** | Maksimalna privatnost, scenariji bez mreže | Izvorno podržano u pregledniku, poslužitelj nije potreban | Ograničena veličina modela |
| **Open WebUI** | Produkcijska implementacija, timovi | Profesionalno sučelje, upravljanje korisnicima | Potreban je Docker |

## Preduvjeti

- **Foundry Local**: Instaliran i pokrenut ([Preuzmi](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 do 3.13 s virtualnim okruženjem
- **Chainlit**: 2.12.0, instaliran iz `Module08/requirements.txt`
- **Model**: Kompatibilan lokalni model, kao što je `qwen3-0.6b`
- **Preglednik**: Chrome/Edge s podrškom za WebGPU za demo-verzije
- **Docker**: Za Open WebUI (neobavezno)

## Instalacija i postavljanje

### 1. Postavljanje Python okruženja

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Postavljanje Foundry Local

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

## Primjeri aplikacija

### Aplikacija za razgovor Chainlit

**Značajke:**
- 🚀 **Streaming u stvarnom vremenu**: Tokeni se prikazuju dok se generiraju
- 🛡️ **Robusno rukovanje pogreškama**: Uredno smanjenje funkcionalnosti i oporavak
- 🎨 **Moderno sučelje**: Profesionalno sučelje za razgovor odmah po instalaciji
- 🔧 **Fleksibilna konfiguracija**: Varijable okruženja i automatsko otkrivanje
- 📱 **Responzivni dizajn**: Radi na stolnim računalima i mobilnim uređajima

**Brzi početak:**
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

### Demo WebGPU-a u pregledniku

**Značajke:**
- 🌐 **AI izvorno podržan u pregledniku**: Poslužitelj nije potreban, sve se izvodi u pregledniku
- ⚡ **Ubrzanje WebGPU-om**: Hardversko ubrzanje kada je dostupno
- 🔒 **Maksimalna privatnost**: Podaci nikad ne napuštaju vaš uređaj
- 🎯 **Bez instalacije**: Radi u svakom kompatibilnom pregledniku
- 🔄 **Uredno prebacivanje na rezervnu opciju**: Prelazi na CPU ako WebGPU nije dostupan

**Pokretanje:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Integracija s Open WebUIjem

**Značajke:**
- 🎨 **Sučelje nalik ChatGPT-u**: Profesionalno, poznato sučelje
- 👥 **Podrška za više korisnika**: Korisnički računi i povijest razgovora
- 📁 **Obrada datoteka**: Prenesite i analizirajte dokumente
- 🔄 **Promjena modela**: Jednostavno prebacivanje između različitih modela
- 🐳 **Implementacija putem Dockera**: Produkcijski spremno okruženje u kontejneru

**Brzo postavljanje:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Referenca konfiguracije

### Varijable okruženja

| Varijabla | Opis | Zadano | Primjer |
|----------|-------------|---------|----------|
| `MODEL` | Pseudonim modela koji će se upotrebljavati | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Krajnja točka Foundry Local | Automatski otkriveno | `http://localhost:<port>` |
| `API_KEY` | API ključ (neobavezno za lokalnu upotrebu) | `""` | `your-api-key` |

## Rješavanje problema

### Česti problemi

**Aplikacija Chainlit:**

1. **Usluga nije dostupna:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Sukobi priključaka:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Problemi s Python okruženjem:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Demo WebGPU-a:**

1. **WebGPU nije podržan:**
   - Ažurirajte na Chrome/Edge 113+
   - Omogućite WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Provjerite status GPU-a: `chrome://gpu`
   - Demo će se automatski prebaciti na CPU

2. **Pogreške pri učitavanju modela:**
   - Provjerite internetsku vezu za preuzimanje modela
   - Provjerite ima li u konzoli preglednika pogrešaka CORS
   - Provjerite poslužujete li putem HTTP-a (ne putem file://)

**Open WebUI:**

1. **Veza je odbijena:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modeli se ne prikazuju:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Kontrolni popis za provjeru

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

## Napredna upotreba

### Optimizacija performansi

**Chainlit:**
- Upotrebljavajte streaming za bolji dojam odziva
- Implementirajte udruživanje veza za visoku istodobnost
- Predmemorirajte odgovore modela za ponovljene upite
- Pratite upotrebu memorije uz duge povijesti razgovora

**WebGPU:**
- Upotrebljavajte WebGPU za maksimalnu privatnost i brzinu
- Implementirajte kvantizaciju modela za manje modele
- Upotrebljavajte Web Workere za pozadinsku obradu
- Predmemorirajte kompajlirane modele u pohrani preglednika

**Open WebUI:**
- Upotrebljavajte trajne sveske za povijest razgovora
- Konfigurirajte ograničenja resursa za Dockerov kontejner
- Implementirajte strategije sigurnosnog kopiranja korisničkih podataka
- Postavite obrnuti proxy za završetak SSL-a

### Obrasci integracije

**Hibridno lokalno/u oblaku:**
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

**Višemodalni cjevovod:**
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

## Produkcijska implementacija

### Sigurnosna razmatranja

- **API ključevi**: Upotrebljavajte varijable okruženja, nikad ih nemojte izravno zapisivati u kod
- **Mreža**: U produkciji upotrebljavajte HTTPS; za timski pristup razmotrite VPN
- **Kontrola pristupa**: Implementirajte autentifikaciju za Open WebUI
- **Privatnost podataka**: Provjerite koji podaci ostaju lokalno, a koji se šalju u oblak
- **Ažuriranja**: Redovito ažurirajte Foundry Local i kontejnere

### Nadzor i održavanje

- **Provjere ispravnosti**: Implementirajte nadzor krajnjih točaka
- **Zapisivanje događaja**: Centralizirajte zapisnike iz svih komponenti
- **Metrički podaci**: Pratite vrijeme odgovora, stopu pogrešaka i upotrebu resursa
- **Sigurnosno kopiranje**: Redovito sigurnosno kopirajte podatke razgovora i konfiguracije

## Reference i resursi

### Dokumentacija
- [Dokumentacija za Chainlit](https://docs.chainlit.io/) - Potpuni vodič za okvir
- [Dokumentacija za Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Službena Microsoftova dokumentacija
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Integracija s WebGPU-om
- [Dokumentacija za Open WebUI](https://docs.openwebui.com/) - Napredna konfiguracija

### Datoteke uzorka
- [`app.py`](../../../../../Module08/samples/04/app.py) - Produkcijska aplikacija Chainlit
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Obrazovna bilježnica
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Izvođenje AI-ja u pregledniku
- [`open-webui-guide.md`](./open-webui-guide.md) - Potpuno postavljanje Open WebUIja

### Povezani uzorci
- [Dokumentacija za sesiju 4](../../04.CuttingEdgeModels.md) - Potpuni vodič za sesiju
- [Uzorci za Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Službeni uzorci

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->