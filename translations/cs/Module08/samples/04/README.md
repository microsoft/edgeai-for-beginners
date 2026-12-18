# Ukázka 04: Produkční chatovací aplikace s Chainlit

Komplexní ukázka představující několik přístupů k vytváření produkčně připravených chatovacích aplikací pomocí Microsoft Foundry Local, včetně moderních webových rozhraní, streamovaných odpovědí a nejmodernějších technologií prohlížeče.

## Co ukázka obsahuje

- **🚀 Chatovací aplikace Chainlit** (`app.py`): Produkčně připravená chatovací aplikace se streamováním
- **🌐 Ukázka WebGPU** (`webgpu-demo/`): Odvozování pomocí AI v prohlížeči s hardwarovou akcelerací
- **🎨 Integrace Open WebUI** (`open-webui-guide.md`): Profesionální rozhraní podobné ChatGPT
- **📚 Vzdělávací notebook** (`chainlit_app.ipynb`): Interaktivní výukové materiály

## Rychlý start

### 1. Chatovací aplikace Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Otevře se na adrese: `http://localhost:8080`

### 2. Ukázka WebGPU v prohlížeči

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Otevře se na adrese: `http://localhost:5173`

### 3. Nastavení Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Otevře se na adrese: `http://localhost:3000`

## Architektonické vzory

### Rozhodovací matice: místní vs. cloud

| Scénář | Doporučení | Důvod |
|----------|----------------|--------|
| **Data citlivá z hlediska ochrany soukromí** | 🏠 Místní (Foundry) | Data nikdy neopustí zařízení |
| **Komplexní uvažování** | ☁️ Cloud (Azure OpenAI) | Přístup k větším modelům |
| **Chat v reálném čase** | 🏠 Místní (Foundry) | Nižší latence a rychlejší odpovědi |
| **Analýza dokumentů** | 🔄 Hybridní | Místně pro extrakci, cloud pro analýzu |
| **Generování kódu** | 🏠 Místní (Foundry) | Ochrana soukromí + specializované modely |
| **Výzkumné úlohy** | ☁️ Cloud (Azure OpenAI) | Je potřeba široká znalostní báze |

### Srovnání technologií

| Technologie | Případ použití | Výhody | Nevýhody |
|------------|----------|------|------|
| **Chainlit** | Vývojáři v Pythonu, rychlé prototypování | Snadné nastavení, podpora streamování | Pouze Python |
| **WebGPU** | Maximální ochrana soukromí, použití offline | Nativní podpora v prohlížeči, server není potřeba | Omezená velikost modelu |
| **Open WebUI** | Produkční nasazení, týmy | Profesionální rozhraní, správa uživatelů | Vyžaduje Docker |

## Požadavky

- **Foundry Local**: Nainstalováno a spuštěno ([Stáhnout](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 až 3.13 s virtuálním prostředím
- **Chainlit**: 2.12.0, nainstalováno z `Module08/requirements.txt`
- **Model**: Kompatibilní místní model, například `qwen3-0.6b`
- **Prohlížeč**: Chrome/Edge s podporou WebGPU pro ukázky
- **Docker**: Pro Open WebUI (volitelné)

## Instalace a nastavení

### 1. Nastavení prostředí Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Nastavení Foundry Local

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

## Ukázkové aplikace

### Chatovací aplikace Chainlit

**Funkce:**
- 🚀 **Streamování v reálném čase**: Tokeny se zobrazují průběžně při generování
- 🛡️ **Robustní zpracování chyb**: Elegantní degradace funkcí a obnova
- 🎨 **Moderní uživatelské rozhraní**: Profesionální chatovací rozhraní připravené k použití
- 🔧 **Flexibilní konfigurace**: Proměnné prostředí a automatická detekce
- 📱 **Responzivní design**: Funguje na počítačích i mobilních zařízeních

**Rychlý start:**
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

### Ukázka WebGPU v prohlížeči

**Funkce:**
- 🌐 **AI nativně v prohlížeči**: Není potřeba server, vše běží v prohlížeči
- ⚡ **Akcelerace WebGPU**: Hardwarová akcelerace, je-li k dispozici
- 🔒 **Maximální ochrana soukromí**: Žádná data nikdy neopustí vaše zařízení
- 🎯 **Bez instalace**: Funguje v každém kompatibilním prohlížeči
- 🔄 **Elegantní záložní řešení**: Pokud není WebGPU k dispozici, použije se procesor

**Spuštění:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Integrace Open WebUI

**Funkce:**
- 🎨 **Rozhraní podobné ChatGPT**: Profesionální a známé rozhraní
- 👥 **Podpora více uživatelů**: Uživatelské účty a historie konverzací
- 📁 **Zpracování souborů**: Nahrávání a analýza dokumentů
- 🔄 **Přepínání modelů**: Snadné přepínání mezi různými modely
- 🐳 **Nasazení Dockeru**: Produkčně připravené kontejnerizované nastavení

**Rychlé nastavení:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Přehled konfigurace

### Proměnné prostředí

| Proměnná | Popis | Výchozí hodnota | Příklad |
|----------|-------------|---------|----------|
| `MODEL` | Alias modelu, který se má použít | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Koncový bod Foundry Local | Zjišťuje se automaticky | `http://localhost:<port>` |
| `API_KEY` | Klíč API (pro místní použití volitelné) | `""` | `your-api-key` |

## Řešení potíží

### Časté problémy

**Aplikace Chainlit:**

1. **Služba není dostupná:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Konflikty portů:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Problémy s prostředím Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Ukázka WebGPU:**

1. **WebGPU není podporováno:**
   - Aktualizujte na Chrome/Edge 113+
   - Povolte WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Zkontrolujte stav GPU: `chrome://gpu`
   - Ukázka automaticky přejde na procesor

2. **Chyby při načítání modelu:**
   - Zajistěte připojení k internetu pro stažení modelu
   - V konzoli prohlížeče zkontrolujte chyby CORS
   - Ověřte, že obsah poskytujete přes HTTP (nikoli file://)

**Open WebUI:**

1. **Připojení odmítnuto:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modely se nezobrazují:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Kontrolní seznam ověření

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

## Pokročilé použití

### Optimalizace výkonu

**Chainlit:**
- Pro lepší vnímaný výkon používejte streamování
- Při vysokém počtu souběžných požadavků implementujte sdružování připojení
- U opakovaných dotazů ukládejte odpovědi modelu do mezipaměti
- U rozsáhlé historie konverzací sledujte využití paměti

**WebGPU:**
- Pro maximální ochranu soukromí a rychlost používejte WebGPU
- U menších modelů implementujte kvantizaci
- Pro zpracování na pozadí používejte Web Workers
- Kompilované modely ukládejte do mezipaměti prohlížeče

**Open WebUI:**
- Pro historii konverzací používejte trvalé svazky
- Nakonfigurujte limity prostředků pro kontejner Docker
- Implementujte strategie zálohování uživatelských dat
- Pro ukončení SSL nastavte reverzní proxy

### Vzory integrace

**Hybridní místní/cloudové:**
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

**Multimodální kanál zpracování:**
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

## Produkční nasazení

### Bezpečnostní hlediska

- **Klíče API**: Používejte proměnné prostředí, nikdy klíče nezapisujte přímo do kódu
- **Síť**: V produkčním prostředí používejte HTTPS, pro týmový přístup zvažte VPN
- **Řízení přístupu**: Implementujte ověřování uživatelů pro Open WebUI
- **Ochrana osobních údajů**: Prověřte, která data zůstávají místně a která odcházejí do cloudu
- **Aktualizace**: Udržujte Foundry Local a kontejnery aktualizované

### Monitorování a údržba

- **Kontroly stavu**: Implementujte monitorování koncových bodů
- **Protokolování**: Centralizujte protokoly ze všech komponent
- **Metriky**: Sledujte dobu odezvy, míru chyb a využití prostředků
- **Zálohování**: Pravidelně zálohujte data konverzací a konfigurace

## Odkazy a zdroje

### Dokumentace
- [Dokumentace Chainlit](https://docs.chainlit.io/) - Kompletní průvodce frameworkem
- [Dokumentace Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Oficiální dokumentace Microsoftu
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Integrace WebGPU
- [Dokumentace Open WebUI](https://docs.openwebui.com/) - Pokročilá konfigurace

### Soubory ukázky
- [`app.py`](../../../../../Module08/samples/04/app.py) - Produkční aplikace Chainlit
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Vzdělávací notebook
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Odvozování pomocí AI v prohlížeči
- [`open-webui-guide.md`](./open-webui-guide.md) - Kompletní nastavení Open WebUI

### Související ukázky
- [Dokumentace k relaci 4](../../04.CuttingEdgeModels.md) - Kompletní průvodce relací
- [Ukázky Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Oficiální ukázky

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->