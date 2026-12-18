# Ukážka 04: Produkčné chatovacie aplikácie s Chainlit

Komplexná ukážka predstavujúca viacero prístupov k vytváraniu produkčne pripravených chatovacích aplikácií pomocou Microsoft Foundry Local. Zahŕňa moderné webové rozhrania, streamované odpovede a najnovšie technológie prehliadačov.

## Čo obsahuje

- **🚀 Chatovacia aplikácia Chainlit** (`app.py`): Produkčne pripravená chatovacia aplikácia so streamovaním
- **🌐 Ukážka WebGPU** (`webgpu-demo/`): Odvodzovanie pomocou AI v prehliadači s hardvérovou akceleráciou
- **🎨 Integrácia Open WebUI** (`open-webui-guide.md`): Profesionálne rozhranie podobné ChatGPT
- **📚 Vzdelávací zápisník** (`chainlit_app.ipynb`): Interaktívne vzdelávacie materiály

## Rýchly začiatok

### 1. Chatovacia aplikácia Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Otvára sa na: `http://localhost:8080`

### 2. Ukážka WebGPU v prehliadači

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Otvára sa na: `http://localhost:5173`

### 3. Nastavenie Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Otvára sa na: `http://localhost:3000`

## Architektonické vzory

### Rozhodovacia matica: lokálne alebo cloudové riešenie

| Scenár | Odporúčanie | Dôvod |
|----------|----------------|--------|
| **Údaje citlivé z hľadiska ochrany súkromia** | 🏠 Lokálne (Foundry) | Údaje nikdy neopustia zariadenie |
| **Komplexné uvažovanie** | ☁️ Cloud (Azure OpenAI) | Prístup k väčším modelom |
| **Chat v reálnom čase** | 🏠 Lokálne (Foundry) | Nižšia latencia a rýchlejšie odpovede |
| **Analýza dokumentov** | 🔄 Hybridne | Lokálne na extrakciu, cloud na analýzu |
| **Generovanie kódu** | 🏠 Lokálne (Foundry) | Ochrana súkromia + špecializované modely |
| **Výskumné úlohy** | ☁️ Cloud (Azure OpenAI) | Vyžaduje sa rozsiahla znalostná báza |

### Porovnanie technológií

| Technológia | Prípad použitia | Výhody | Nevýhody |
|------------|----------|------|------|
| **Chainlit** | Vývojári v jazyku Python, rýchle prototypovanie | Jednoduché nastavenie, podpora streamovania | Iba Python |
| **WebGPU** | Maximálne súkromie, scenáre bez pripojenia | Natívne v prehliadači, server nie je potrebný | Obmedzená veľkosť modelu |
| **Open WebUI** | Produkčné nasadenie, tímy | Profesionálne používateľské rozhranie, správa používateľov | Vyžaduje Docker |

## Predpoklady

- **Foundry Local**: Nainštalované a spustené ([Stiahnuť](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 až 3.13 s virtuálnym prostredím
- **Chainlit**: 2.12.0, nainštalovaný z `Module08/requirements.txt`
- **Model**: Kompatibilný lokálny model, napríklad `qwen3-0.6b`
- **Prehliadač**: Chrome/Edge s podporou WebGPU pre ukážky
- **Docker**: Pre Open WebUI (voliteľné)

## Inštalácia a nastavenie

### 1. Nastavenie prostredia Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Nastavenie Foundry Local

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

## Ukážkové aplikácie

### Chatovacia aplikácia Chainlit

**Funkcie:**
- 🚀 **Streamovanie v reálnom čase**: Tokeny sa zobrazujú počas generovania
- 🛡️ **Robustné spracovanie chýb**: Plynulé zníženie funkčnosti a obnova
- 🎨 **Moderné používateľské rozhranie**: Profesionálne chatovacie rozhranie pripravené na okamžité použitie
- 🔧 **Flexibilná konfigurácia**: Premenné prostredia a automatická detekcia
- 📱 **Responzívny dizajn**: Funguje na stolových počítačoch aj mobilných zariadeniach

**Rýchly začiatok:**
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

### Ukážka WebGPU v prehliadači

**Funkcie:**
- 🌐 **Natívna AI v prehliadači**: Server nie je potrebný, všetko beží v prehliadači
- ⚡ **Akcelerácia WebGPU**: Hardvérová akcelerácia, ak je dostupná
- 🔒 **Maximálne súkromie**: Žiadne údaje nikdy neopustia vaše zariadenie
- 🎯 **Bez inštalácie**: Funguje v každom kompatibilnom prehliadači
- 🔄 **Plynulé prepnutie**: Ak WebGPU nie je dostupné, použije sa procesor

**Spustenie:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Integrácia Open WebUI

**Funkcie:**
- 🎨 **Rozhranie podobné ChatGPT**: Profesionálne a známe používateľské rozhranie
- 👥 **Podpora viacerých používateľov**: Používateľské účty a história konverzácií
- 📁 **Spracovanie súborov**: Nahrávanie a analýza dokumentov
- 🔄 **Prepínanie modelov**: Jednoduché prepínanie medzi rôznymi modelmi
- 🐳 **Nasadenie pomocou Docker**: Kontajnerizované nastavenie pripravené na produkčné použitie

**Rýchle nastavenie:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Referenčné informácie o konfigurácii

### Premenné prostredia

| Premenná | Popis | Predvolená hodnota | Príklad |
|----------|-------------|---------|----------|
| `MODEL` | Alias modelu, ktorý sa má použiť | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Koncový bod Foundry Local | Zistí sa automaticky | `http://localhost:<port>` |
| `API_KEY` | Kľúč API (pre lokálne použitie voliteľný) | `""` | `your-api-key` |

## Riešenie problémov

### Bežné problémy

**Aplikácia Chainlit:**

1. **Služba nie je dostupná:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Konflikty portov:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Problémy s prostredím Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Ukážka WebGPU:**

1. **WebGPU nie je podporované:**
   - Aktualizujte na Chrome/alebo Edge 113+
   - Povoľte WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Skontrolujte stav GPU: `chrome://gpu`
   - Ukážka sa automaticky prepne na procesor

2. **Chyby pri načítavaní modelu:**
   - Na stiahnutie modelu sa uistite, že máte internetové pripojenie
   - Skontrolujte chyby CORS v konzole prehliadača
   - Overte, že obsah poskytujete cez HTTP (nie cez file:////)

**Open WebUI:**

1. **Pripojenie odmietnuté:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modely sa nezobrazujú:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Kontrolný zoznam overenia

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

## Pokročilé použitie

### Optimalizácia výkonu

**Chainlit:**
- Na dosiahnutie lepšie vnímaného výkonu používajte streamovanie
- Pri vysokej súbežnosti implementujte združovanie pripojení
- Odpovede modelu na opakované požiadavky ukladajte do vyrovnávacej pamäte
- Pri dlhých históriách konverzácií sledujte využitie pamäte

**WebGPU:**
- Na dosiahnutie maximálneho súkromia a rýchlosti používajte WebGPU
- Pri menších modeloch implementujte kvantizáciu modelu
- Na spracovanie na pozadí používajte Web Workers
- Kompilované modely ukladajte do vyrovnávacej pamäte prehliadača

**Open WebUI:**
- Na uchovávanie histórie konverzácií používajte trvalé zväzky
- Nastavte limity zdrojov pre kontajner Docker
- Implementujte stratégie zálohovania používateľských údajov
- Nastavte reverzný proxy server na ukončenie SSL

### Vzory integrácie

**Hybridné lokálne riešenie/cloudové riešenie:**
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

**Multimodálny kanál spracovania:**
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

## Produkčné nasadenie

### Bezpečnostné aspekty

- **Kľúče API**: Používajte premenné prostredia, nikdy ich nezapisujte priamo do kódu
- **Sieť**: V produkčnom prostredí používajte HTTPS; pre tímový prístup zvážte VPN
- **Riadenie prístupu**: Implementujte overovanie totožnosti pre Open WebUI
- **Ochrana súkromia údajov**: Skontrolujte, ktoré údaje zostávajú lokálne a ktoré sa odosielajú do cloudu
- **Aktualizácie**: Udržiavajte Foundry Local a kontajnery aktualizované

### Monitorovanie a údržba

- **Kontroly stavu**: Implementujte monitorovanie koncových bodov
- **Zaznamenávanie**: Centralizujte protokoly zo všetkých komponentov
- **Metriky**: Sledujte časy odozvy, mieru chýb a využitie zdrojov
- **Zálohovanie**: Pravidelne zálohujte údaje konverzácií a konfigurácie

## Referencie a zdroje

### Dokumentácia
- [Dokumentácia Chainlit](https://docs.chainlit.io/) – Kompletná príručka k frameworku
- [Dokumentácia Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) – Oficiálna dokumentácia Microsoftu
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) – Integrácia WebGPU
- [Dokumentácia Open WebUI](https://docs.openwebui.com/) – Pokročilá konfigurácia

### Ukážkové súbory
- [`app.py`](../../../../../Module08/samples/04/app.py) – Produkčná aplikácia Chainlit
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) – Vzdelávací zápisník
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) – Odvodzovanie pomocou AI v prehliadači
- [`open-webui-guide.md`](./open-webui-guide.md) – Kompletné nastavenie Open WebUI

### Súvisiace ukážky
- [Dokumentácia k relácii 4](../../04.CuttingEdgeModels.md) – Kompletná príručka k relácii
- [Ukážky Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) – Oficiálne ukážky

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->