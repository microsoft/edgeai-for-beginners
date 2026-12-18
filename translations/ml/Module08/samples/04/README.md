# സാമ്പിൾ 04: Chainlit ഉപയോഗിച്ചുള്ള പ്രൊഡക്ഷൻ ചാറ്റ് ആപ്ലിക്കേഷനുകൾ

Microsoft Foundry Local ഉപയോഗിച്ച് പ്രൊഡക്ഷൻ ഉപയോഗത്തിന് തയ്യാറായ ചാറ്റ് ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കുന്നതിനുള്ള വിവിധ സമീപനങ്ങൾ കാണിക്കുന്ന സമഗ്രമായ സാമ്പിൾ. ആധുനിക വെബ് ഇന്റർഫേസുകൾ, സ്ട്രീമിംഗ് പ്രതികരണങ്ങൾ, അത്യാധുനിക ബ്രൗസർ സാങ്കേതികവിദ്യകൾ എന്നിവ ഇതിൽ ഉൾപ്പെടുന്നു.

## ഇതിൽ ഉൾപ്പെടുന്നവ

- **🚀 Chainlit ചാറ്റ് ആപ്പ്** (`app.py`): സ്ട്രീമിംഗ് പിന്തുണയുള്ള പ്രൊഡക്ഷൻ-റെഡി ചാറ്റ് ആപ്ലിക്കേഷൻ
- **🌐 WebGPU ഡെമോ** (`webgpu-demo/`): ഹാർഡ്‌വെയർ ആക്സിലറേഷനോടുകൂടിയ ബ്രൗസർ അധിഷ്ഠിത AI ഇൻഫറൻസ്
- **🎨 Open WebUI സംയോജനം** (`open-webui-guide.md`): ChatGPT-യെപ്പോലുള്ള പ്രൊഫഷണൽ ഇന്റർഫേസ്
- **📚 വിദ്യാഭ്യാസ നോട്ട്ബുക്ക്** (`chainlit_app.ipynb`): സംവേദനാത്മക പഠന സാമഗ്രികൾ

## ദ്രുതാരംഭം

### 1. Chainlit ചാറ്റ് ആപ്ലിക്കേഷൻ

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

ഇവിടെ തുറക്കും: `http://localhost:8080`

### 2. WebGPU ബ്രൗസർ ഡെമോ

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

ഇവിടെ തുറക്കും: `http://localhost:5173`

### 3. Open WebUI സജ്ജീകരണം

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

ഇവിടെ തുറക്കും: `http://localhost:3000`

## ആർക്കിടെക്ചർ മാതൃകകൾ

### ലോക്കൽ അല്ലെങ്കിൽ ക്ലൗഡ് തിരഞ്ഞെടുക്കാനുള്ള തീരുമാന പട്ടിക

| സാഹചര്യം | ശുപാർശ | കാരണം |
|----------|----------------|--------|
| **സ്വകാര്യതാസംവേദനക്ഷമമായ ഡാറ്റ** | 🏠 ലോക്കൽ (Foundry) | ഡാറ്റ ഉപകരണം വിട്ടുപോകില്ല |
| **സങ്കീർണ്ണമായ യുക്തിചിന്ത** | ☁️ ക്ലൗഡ് (Azure OpenAI) | വലിയ മോഡലുകളിലേക്കുള്ള ആക്‌സസ് |
| **തത്സമയ ചാറ്റ്** | 🏠 ലോക്കൽ (Foundry) | കുറഞ്ഞ ലേറ്റൻസി, വേഗത്തിലുള്ള പ്രതികരണങ്ങൾ |
| **ഡോക്യുമെന്റ് വിശകലനം** | 🔄 ഹൈബ്രിഡ് | എക്സ്ട്രാക്ഷന് ലോക്കലും വിശകലനത്തിന് ക്ലൗഡും |
| **കോഡ് സൃഷ്ടിക്കൽ** | 🏠 ലോക്കൽ (Foundry) | സ്വകാര്യത + പ്രത്യേക ആവശ്യങ്ങൾക്കുള്ള മോഡലുകൾ |
| **ഗവേഷണ പ്രവർത്തനങ്ങൾ** | ☁️ ക്ലൗഡ് (Azure OpenAI) | വിശാലമായ അറിവുശേഖരം ആവശ്യമാണ് |

### സാങ്കേതികവിദ്യകളുടെ താരതമ്യം

| സാങ്കേതികവിദ്യ | ഉപയോഗ സാഹചര്യം | ഗുണങ്ങൾ | ദോഷങ്ങൾ |
|------------|----------|------|------|
| **Chainlit** | Python ഡെവലപ്പർമാർ, ദ്രുത പ്രോട്ടോടൈപ്പിംഗ് | എളുപ്പമുള്ള സജ്ജീകരണം, സ്ട്രീമിംഗ് പിന്തുണ | Python മാത്രം |
| **WebGPU** | പരമാവധി സ്വകാര്യത, ഓഫ്‌ലൈൻ സാഹചര്യങ്ങൾ | ബ്രൗസറിൽ തന്നെ പ്രവർത്തിക്കുന്നു, സെർവർ ആവശ്യമില്ല | മോഡൽ വലുപ്പം പരിമിതമാണ് |
| **Open WebUI** | പ്രൊഡക്ഷൻ വിന്യാസം, ടീമുകൾ | പ്രൊഫഷണൽ UI, ഉപയോക്തൃ മാനേജ്മെന്റ് | Docker ആവശ്യമാണ് |

## മുൻവ്യവസ്ഥകൾ

- **Foundry Local**: ഇൻസ്റ്റാൾ ചെയ്ത് പ്രവർത്തിപ്പിച്ചിരിക്കണം ([ഡൗൺലോഡ് ചെയ്യുക](https://aka.ms/foundry-local-installer))
- **Python**: വെർച്വൽ എൻവയോൺമെന്റിൽ 3.11 മുതൽ 3.13 വരെ
- **Chainlit**: 2.12.0, ഇവിടെ നിന്ന് ഇൻസ്റ്റാൾ ചെയ്തത് `Module08/requirements.txt`
- **മോഡൽ**: ഇതുപോലുള്ള അനുയോജ്യമായ ഒരു ലോക്കൽ മോഡൽ `qwen3-0.6b`
- **ബ്രൗസർ**: Chrome/ഡെമോകൾക്കായി WebGPU പിന്തുണയുള്ള Edge
- **Docker**: Open WebUI-ക്കായി (ഐച്ഛികം)

## ഇൻസ്റ്റാളേഷനും സജ്ജീകരണവും

### 1. Python എൻവയോൺമെന്റ് സജ്ജീകരണം

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local സജ്ജീകരണം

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

## സാമ്പിൾ ആപ്ലിക്കേഷനുകൾ

### Chainlit ചാറ്റ് ആപ്ലിക്കേഷൻ

**സവിശേഷതകൾ:**
- 🚀 **തത്സമയ സ്ട്രീമിംഗ്**: ടോക്കണുകൾ സൃഷ്ടിക്കപ്പെടുന്നതനുസരിച്ച് ദൃശ്യമാകും
- 🛡️ **ശക്തമായ പിശക് കൈകാര്യംചെയ്യൽ**: തടസ്സമില്ലാത്ത പ്രവർത്തനക്ഷയവും വീണ്ടെടുക്കലും
- 🎨 **ആധുനിക UI**: ഉടൻ ലഭ്യമാകുന്ന പ്രൊഫഷണൽ ചാറ്റ് ഇന്റർഫേസ്
- 🔧 **വഴക്കമുള്ള കോൺഫിഗറേഷൻ**: എൻവയോൺമെന്റ് വേരിയബിളുകളും സ്വയമേവ കണ്ടെത്തലും
- 📱 **പ്രതികരണക്ഷമമായ ഡിസൈൻ**: ഡെസ്ക്ടോപ്പിലും മൊബൈൽ ഉപകരണങ്ങളിലും പ്രവർത്തിക്കുന്നു

**ദ്രുതാരംഭം:**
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

### WebGPU ബ്രൗസർ ഡെമോ

**സവിശേഷതകൾ:**
- 🌐 **ബ്രൗസറിൽ തന്നെ പ്രവർത്തിക്കുന്ന AI**: സെർവർ ആവശ്യമില്ല, പൂർണമായും ബ്രൗസറിൽ പ്രവർത്തിക്കുന്നു
- ⚡ **WebGPU ആക്സിലറേഷൻ**: ലഭ്യമാകുമ്പോൾ ഹാർഡ്‌വെയർ ആക്സിലറേഷൻ
- 🔒 **പരമാവധി സ്വകാര്യത**: ഡാറ്റ ഒരിക്കലും നിങ്ങളുടെ ഉപകരണം വിട്ടുപോകില്ല
- 🎯 **ഇൻസ്റ്റാളേഷൻ ആവശ്യമില്ല**: അനുയോജ്യമായ ഏത് ബ്രൗസറിലും പ്രവർത്തിക്കുന്നു
- 🔄 **തടസ്സമില്ലാത്ത പകരംവ്യവസ്ഥ**: WebGPU ലഭ്യമല്ലെങ്കിൽ CPU-യിലേക്ക് മാറും

**പ്രവർത്തിപ്പിക്കൽ:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI സംയോജനം

**സവിശേഷതകൾ:**
- 🎨 **ChatGPT-യെപ്പോലുള്ള ഇന്റർഫേസ്**: പ്രൊഫഷണലും പരിചിതവുമായ UI
- 👥 **ഒന്നിലധികം ഉപയോക്താക്കൾക്കുള്ള പിന്തുണ**: ഉപയോക്തൃ അക്കൗണ്ടുകളും സംഭാഷണ ചരിത്രവും
- 📁 **ഫയൽ പ്രോസസ്സിംഗ്**: ഡോക്യുമെന്റുകൾ അപ്‌ലോഡ് ചെയ്ത് വിശകലനം ചെയ്യുക
- 🔄 **മോഡൽ മാറ്റൽ**: വ്യത്യസ്ത മോഡലുകൾക്കിടയിൽ എളുപ്പത്തിൽ മാറാം
- 🐳 **Docker വിന്യാസം**: പ്രൊഡക്ഷന് തയ്യാറായ കണ്ടെയ്‌നർ അധിഷ്ഠിത സജ്ജീകരണം

**ദ്രുത സജ്ജീകരണം:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## കോൺഫിഗറേഷൻ റഫറൻസ്

### എൻവയോൺമെന്റ് വേരിയബിളുകൾ

| വേരിയബിൾ | വിവരണം | സ്ഥിരസ്ഥിതി | ഉദാഹരണം |
|----------|-------------|---------|----------|
| `MODEL` | ഉപയോഗിക്കേണ്ട മോഡൽ അപരനാമം | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local എൻഡ്‌പോയിന്റ് | സ്വയമേവ കണ്ടെത്തിയത് | `http://localhost:<port>` |
| `API_KEY` | API കീ (ലോക്കൽ ഉപയോഗത്തിന് ഐച്ഛികം) | `""` | `your-api-key` |

## പ്രശ്നപരിഹാരം

### സാധാരണ പ്രശ്നങ്ങൾ

**Chainlit ആപ്ലിക്കേഷൻ:**

1. **സേവനം ലഭ്യമല്ല:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **പോർട്ട് തർക്കങ്ങൾ:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python എൻവയോൺമെന്റ് പ്രശ്നങ്ങൾ:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU ഡെമോ:**

1. **WebGPU പിന്തുണയില്ല:**
   - Chrome-ലേക്ക് അപ്‌ഡേറ്റ് ചെയ്യുക/Edge 113+
   - WebGPU പ്രവർത്തനക്ഷമമാക്കുക: `chrome://flags/#enable-unsafe-webgpu`
   - GPU നില പരിശോധിക്കുക: `chrome://gpu`
   - ഡെമോ സ്വയമേവ CPU-യിലേക്ക് മാറും

2. **മോഡൽ ലോഡുചെയ്യുന്നതിലെ പിശകുകൾ:**
   - മോഡൽ ഡൗൺലോഡ് ചെയ്യാൻ ഇന്റർനെറ്റ് കണക്ഷൻ ഉറപ്പാക്കുക
   - CORS പിശകുകൾക്കായി ബ്രൗസർ കൺസോൾ പരിശോധിക്കുക
   - HTTP വഴിയാണ് സെർവ് ചെയ്യുന്നതെന്ന് ഉറപ്പാക്കുക (file: വഴിയല്ല//)

**Open WebUI:**

1. **കണക്ഷൻ നിരസിച്ചു:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **മോഡലുകൾ ദൃശ്യമാകുന്നില്ല:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### പരിശോധനാ പട്ടിക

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

## നൂതന ഉപയോഗം

### പ്രകടന ഒപ്റ്റിമൈസേഷൻ

**Chainlit:**
- പ്രകടനം മെച്ചപ്പെട്ടതായി തോന്നാൻ സ്ട്രീമിംഗ് ഉപയോഗിക്കുക
- ഉയർന്ന കൺകറൻസിക്കായി കണക്ഷൻ പൂലിംഗ് നടപ്പിലാക്കുക
- ആവർത്തിച്ചുള്ള ചോദ്യങ്ങൾക്കായി മോഡൽ പ്രതികരണങ്ങൾ കാഷെ ചെയ്യുക
- ദൈർഘ്യമേറിയ സംഭാഷണ ചരിത്രങ്ങളുള്ളപ്പോൾ മെമ്മറി ഉപയോഗം നിരീക്ഷിക്കുക

**WebGPU:**
- പരമാവധി സ്വകാര്യതയ്ക്കും വേഗത്തിനുമായി WebGPU ഉപയോഗിക്കുക
- ചെറിയ മോഡലുകൾക്കായി മോഡൽ ക്വാണ്ടൈസേഷൻ നടപ്പിലാക്കുക
- പശ്ചാത്തല പ്രോസസ്സിംഗിന് Web Workers ഉപയോഗിക്കുക
- കംപൈൽ ചെയ്ത മോഡലുകൾ ബ്രൗസർ സ്റ്റോറേജിൽ കാഷെ ചെയ്യുക

**Open WebUI:**
- സംഭാഷണ ചരിത്രത്തിനായി സ്ഥിരമായ വോള്യങ്ങൾ ഉപയോഗിക്കുക
- Docker കണ്ടെയ്‌നറിനായി വിഭവ പരിധികൾ ക്രമീകരിക്കുക
- ഉപയോക്തൃ ഡാറ്റയ്ക്കായി ബാക്കപ്പ് തന്ത്രങ്ങൾ നടപ്പിലാക്കുക
- SSL അവസാനിപ്പിക്കലിനായി റിവേഴ്‌സ് പ്രോക്സി സജ്ജീകരിക്കുക

### സംയോജന മാതൃകകൾ

**ഹൈബ്രിഡ് ലോക്കൽ/ക്ലൗഡ്:**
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

**മൾട്ടി-മോഡൽ പൈപ്പ്‌ലൈൻ:**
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

## പ്രൊഡക്ഷൻ വിന്യാസം

### സുരക്ഷാ പരിഗണനകൾ

- **API കീകൾ**: എൻവയോൺമെന്റ് വേരിയബിളുകൾ ഉപയോഗിക്കുക; ഒരിക്കലും കോഡിൽ നേരിട്ട് ചേർക്കരുത്
- **നെറ്റ്‌വർക്ക്**: പ്രൊഡക്ഷനിൽ HTTPS ഉപയോഗിക്കുക; ടീം ആക്‌സസിനായി VPN പരിഗണിക്കുക
- **ആക്‌സസ് നിയന്ത്രണം**: Open WebUI-ക്കായി പ്രാമാണീകരണം നടപ്പിലാക്കുക
- **ഡാറ്റാ സ്വകാര്യത**: ഏത് ഡാറ്റയാണ് ലോക്കലായി നിലനിൽക്കുന്നതെന്നും ക്ലൗഡിലേക്ക് പോകുന്നതെന്നും ഓഡിറ്റ് ചെയ്യുക
- **അപ്‌ഡേറ്റുകൾ**: Foundry Local-ഉം കണ്ടെയ്‌നറുകളും അപ്‌ഡേറ്റ് ചെയ്തുനിർത്തുക

### നിരീക്ഷണവും പരിപാലനവും

- **ആരോഗ്യ പരിശോധനകൾ**: എൻഡ്‌പോയിന്റ് നിരീക്ഷണം നടപ്പിലാക്കുക
- **ലോഗിംഗ്**: എല്ലാ ഘടകങ്ങളിൽ നിന്നുമുള്ള ലോഗുകൾ കേന്ദ്രീകരിക്കുക
- **മെട്രിക്കുകൾ**: പ്രതികരണ സമയം, പിശക് നിരക്കുകൾ, വിഭവ ഉപയോഗം എന്നിവ നിരീക്ഷിക്കുക
- **ബാക്കപ്പ്**: സംഭാഷണ ഡാറ്റയുടെയും കോൺഫിഗറേഷനുകളുടെയും പതിവ് ബാക്കപ്പ്

## റഫറൻസുകളും വിഭവങ്ങളും

### ഡോക്യുമെന്റേഷൻ
- [Chainlit ഡോക്യുമെന്റേഷൻ](https://docs.chainlit.io/) - സമ്പൂർണ്ണ ഫ്രെയിംവർക്ക് ഗൈഡ്
- [Foundry Local ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Microsoft-ന്റെ ഔദ്യോഗിക ഡോക്യുമെന്റേഷൻ
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU സംയോജനം
- [Open WebUI ഡോക്യുമെന്റേഷൻ](https://docs.openwebui.com/) - നൂതന കോൺഫിഗറേഷൻ

### സാമ്പിൾ ഫയലുകൾ
- [`app.py`](../../../../../Module08/samples/04/app.py) - പ്രൊഡക്ഷൻ Chainlit ആപ്ലിക്കേഷൻ
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - വിദ്യാഭ്യാസ നോട്ട്ബുക്ക്
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - ബ്രൗസർ അധിഷ്ഠിത AI ഇൻഫറൻസ്
- [`open-webui-guide.md`](./open-webui-guide.md) - സമ്പൂർണ്ണ Open WebUI സജ്ജീകരണം

### ബന്ധപ്പെട്ട സാമ്പിളുകൾ
- [സെഷൻ 4 ഡോക്യുമെന്റേഷൻ](../../04.CuttingEdgeModels.md) - സമ്പൂർണ്ണ സെഷൻ ഗൈഡ്
- [Foundry Local സാമ്പിളുകൾ](https://github.com/microsoft/foundry-local/tree/main/samples) - ഔദ്യോഗിക സാമ്പിളുകൾ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->