# വർക്ക്‌ഷോപ്പ് നോട്ട്ബുക്കുകൾ - പ്രശ്നപരിഹാര മാർഗ്ഗദർശി

## ഉള്ളടക്കപ്പട്ടിക

- [സാധാരണ പ്രശ്നങ്ങളും പരിഹാരങ്ങളും](#common-issues-and-solutions)
- [സെഷൻ 04-ലെ പ്രത്യേക പ്രശ്നങ്ങൾ](#session-04-specific-issues)
- [സെഷൻ 05-ലെ പ്രത്യേക പ്രശ്നങ്ങൾ](#session-05-specific-issues)
- [സെഷൻ 06-ലെ പ്രത്യേക പ്രശ്നങ്ങൾ](#session-06-specific-issues)
- [ഹാർഡ്‌വെയർ-നിർദ്ദിഷ്ട പ്രശ്നങ്ങൾ](#hardware-specific-issues)
- [ഡയഗ്നോസ്റ്റിക് കമാൻഡുകൾ](#diagnostic-commands)
- [സഹായം തേടൽ](#getting-help)

---

## സാധാരണ പ്രശ്നങ്ങളും പരിഹാരങ്ങളും

### 🔴 CUDA മെമ്മറി തീർന്നു

**പിശക് സന്ദേശം:**
```
CUDA failure 2: out of memory
```

**മൂലകാരണം:** മോഡൽ ലോഡ് ചെയ്യാൻ GPU-യിൽ മതിയായ VRAM ഇല്ല.

**പരിഹാരങ്ങൾ:**

#### ഓപ്ഷൻ 1: CPU പതിപ്പുകൾ ഉപയോഗിക്കുക (ശുപാർശ ചെയ്യുന്നത്)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### ഓപ്ഷൻ 2: GPU-യിൽ ചെറിയ മോഡലുകൾ ഉപയോഗിക്കുക
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### ഓപ്ഷൻ 3: GPU മെമ്മറി മായ്ക്കുക
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### ഓപ്ഷൻ 4: GPU മെമ്മറി വർധിപ്പിക്കുക (സാധ്യമെങ്കിൽ)
- ബ്രൗസർ ടാബുകൾ, വീഡിയോ എഡിറ്ററുകൾ, അല്ലെങ്കിൽ മറ്റ് GPU ആപ്പുകൾ അടയ്ക്കുക
- Windows ദൃശ്യപ്രഭാവങ്ങൾ കുറയ്ക്കുക
- ഇന്റഗ്രേറ്റഡ് GPU-യ്ക്കൊപ്പം ഡെഡിക്കേറ്റഡ് GPU ഉണ്ടെങ്കിൽ അത് ഉപയോഗിക്കുക

---

### 🔴 APIConnectionError: കണക്ഷൻ പിശക്

**പിശക് സന്ദേശം:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**മൂലകാരണം:** Foundry Local സേവനം പ്രവർത്തിക്കുന്നില്ല അല്ലെങ്കിൽ അതിലേക്ക് പ്രവേശിക്കാനാകുന്നില്ല.

**പരിഹാരങ്ങൾ:**

#### ഘട്ടം 1: സേവനത്തിന്റെ നില പരിശോധിക്കുക
```bash
foundry server status
```

#### ഘട്ടം 2: നിർത്തിയിട്ടുണ്ടെങ്കിൽ സേവനം ആരംഭിക്കുക
```bash
foundry server start
```

#### ഘട്ടം 3: എൻഡ്‌പോയിന്റ് പരിശോധിക്കുക
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### ഘട്ടം 4: ആവശ്യമായ മോഡലുകൾ ലോഡ് ചെയ്യുക
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### ഘട്ടം 5: നോട്ട്ബുക്ക് കേർണൽ പുനരാരംഭിക്കുക
സേവനം ആരംഭിച്ച് മോഡലുകൾ ലോഡ് ചെയ്ത ശേഷം, നോട്ട്ബുക്ക് കേർണൽ പുനരാരംഭിച്ച് എല്ലാ സെല്ലുകളും വീണ്ടും പ്രവർത്തിപ്പിക്കുക.

---

### 🔴 കാറ്റലോഗിൽ മോഡൽ കണ്ടെത്താനായില്ല

**പിശക് സന്ദേശം:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**മൂലകാരണം:** Foundry Local-ൽ മോഡൽ ഡൗൺലോഡ് ചെയ്തിട്ടില്ല അല്ലെങ്കിൽ ലോഡ് ചെയ്തിട്ടില്ല.

**പരിഹാരങ്ങൾ:**

#### ഓപ്ഷൻ 1: മോഡലുകൾ ഡൗൺലോഡ് ചെയ്ത് ലോഡ് ചെയ്യുക
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### ഓപ്ഷൻ 2: സ്വയമേവ തിരഞ്ഞെടുക്കുന്ന മോഡ് ഉപയോഗിക്കുക
അടിസ്ഥാന മോഡൽ പേരുകൾ ഉപയോഗിക്കുന്നതിന് നിങ്ങളുടെ CATALOG പുതുക്കുക (ഇല്ലാതെ `-cpu` പ്രത്യയം):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK ഏറ്റവും അനുയോജ്യമായ പതിപ്പ് സ്വയമേവ തിരഞ്ഞെടുക്കും (CPU, GPU, അല്ലെങ്കിൽ NPU) നിങ്ങളുടെ ഹാർഡ്‌വെയറിന്.

---

### 🔴 HttpResponseError: 500 - മോഡൽ ലോഡ് ചെയ്യുന്നതിൽ പരാജയപ്പെട്ടു

**പിശക് സന്ദേശം:**
```
HttpResponseError: 500 - Failed loading model
```

**മൂലകാരണം:** മോഡൽ ഫയൽ കേടായിരിക്കുന്നു അല്ലെങ്കിൽ ഹാർഡ്‌വെയറുമായി പൊരുത്തപ്പെടുന്നില്ല.

**പരിഹാരങ്ങൾ:**

#### മോഡൽ വീണ്ടും ഡൗൺലോഡ് ചെയ്യുക
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### മറ്റൊരു പതിപ്പ് ഉപയോഗിക്കുക
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: മൊഡ്യൂൾ കണ്ടെത്തിയില്ല

**പിശക് സന്ദേശം:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**മൂലകാരണം:** foundry-local-sdk പാക്കേജ് ഇൻസ്റ്റാൾ ചെയ്തിട്ടില്ല.

**പരിഹാരങ്ങൾ:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � ആദ്യ അഭ്യർത്ഥന മന്ദഗതിയിൽ

**ലക്ഷണം:** ആദ്യ പൂർത്തീകരണത്തിന് 30+ സെക്കൻഡ് എടുക്കും; തുടർന്നുള്ള അഭ്യർത്ഥനകൾ വേഗത്തിലായിരിക്കും.

**മൂലകാരണം:** ഇത് സാധാരണമാണ് - ആദ്യ അഭ്യർത്ഥനയിൽ സേവനം മോഡൽ മെമ്മറിയിലേക്ക് ലോഡ് ചെയ്യുകയാണ്.

**പരിഹാരങ്ങൾ:**

#### മോഡലുകൾ മുൻകൂട്ടി ലോഡ് ചെയ്യുക
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### സേവനം പ്രവർത്തിച്ചുകൊണ്ടിരിക്കാൻ അനുവദിക്കുക
```bash
# Start service manually and leave it running
foundry server start
```

---

## സെഷൻ 04-ലെ പ്രത്യേക പ്രശ്നങ്ങൾ

### തെറ്റായ പോർട്ട് കോൺഫിഗറേഷൻ

**പ്രശ്നം:** നോട്ട്ബുക്ക് കാലഹരണപ്പെട്ടതോ തെറ്റായതോ ആയ എൻഡ്‌പോയിന്റാണ് ഉപയോഗിക്കുന്നത്.

**പരിഹാരം:**

1. Foundry Local ഉപയോഗിക്കുന്ന എൻഡ്‌പോയിന്റ് ഏതെന്ന് പരിശോധിക്കുക:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. നോട്ട്ബുക്കിലെ സെൽ 10 പുതുക്കുക:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. കേർണൽ പുനരാരംഭിച്ച് 6, 8, 10, 12, 16, 20, 22 സെല്ലുകൾ വീണ്ടും പ്രവർത്തിപ്പിക്കുക

---

### തെറ്റായ മോഡൽ തിരഞ്ഞെടുക്കൽ

**പ്രശ്നം:** നോട്ട്ബുക്ക് qwen2.5-1.5b-യ്ക്ക് പകരം gpt-oss-20b അല്ലെങ്കിൽ qwen2.5-7b കാണിക്കുന്നു

**പരിഹാരം:**

1. നോട്ട്ബുക്ക് കേർണൽ പുനരാരംഭിക്കുക (പഴയ വേരിയബിൾ നില മായ്ക്കുന്നു)
2. സെൽ 10 വീണ്ടും പ്രവർത്തിപ്പിക്കുക (മോഡൽ അപരനാമങ്ങൾ സജ്ജമാക്കുക)
3. സെൽ 12 വീണ്ടും പ്രവർത്തിപ്പിക്കുക (കോൺഫിഗറേഷൻ പ്രദർശിപ്പിക്കുക)
4. **പരിശോധിക്കുക:** സെൽ 12 ഇതു കാണിക്കണം `LLM Model: qwen2.5-1.5b`

---

### ഡയഗ്നോസ്റ്റിക് സെൽ പരാജയപ്പെടുന്നു

**പ്രശ്നം:** സെൽ 16-ൽ "❌ Foundry Local സേവനം കണ്ടെത്തിയില്ല!"

**പരിഹാരം:**

1. സേവനം പ്രവർത്തിക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക:
```bash
foundry server status
```

2. എൻഡ്‌പോയിന്റ് നേരിട്ട് പരിശോധിക്കുക:
```bash
curl http://localhost:<port>/v1/models
```

3. curl പ്രവർത്തിക്കുമ്പോഴും നോട്ട്ബുക്ക് പ്രവർത്തിക്കുന്നില്ലെങ്കിൽ:
   - നോട്ട്ബുക്ക് കേർണൽ പുനരാരംഭിക്കുക
   - സെല്ലുകൾ ക്രമത്തിൽ വീണ്ടും പ്രവർത്തിപ്പിക്കുക: 6, 8, 10, 12, 14, 16

4. curl പരാജയപ്പെട്ടാൽ:
   - സേവനം ആരംഭിക്കുക: `foundry server start`
   - മോഡലുകൾ ലോഡ് ചെയ്യുക: `foundry run phi-4-mini` എന്നിട്ട് `foundry run qwen2.5-1.5b`

---

### പ്രാരംഭ പരിശോധന പരാജയപ്പെടുന്നു

**പ്രശ്നം:** ഡയഗ്നോസ്റ്റിക് പരിശോധന വിജയിച്ചിട്ടും സെൽ 20-ൽ കണക്ഷൻ പിശകുകൾ കാണിക്കുന്നു

**പരിഹാരം:**

1. മോഡലുകൾ ലോഡ് ചെയ്തിട്ടുണ്ടെന്ന് പരിശോധിക്കുക:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. മോഡലുകൾ ലഭ്യമല്ലെങ്കിൽ:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. മോഡലുകൾ ലോഡ് ചെയ്ത ശേഷം സെൽ 20 വീണ്ടും പ്രവർത്തിപ്പിക്കുക

---

### താരതമ്യം None മൂല്യങ്ങളോടെ പരാജയപ്പെടുന്നു

**പ്രശ്നം:** സെൽ 22 പൂർത്തിയാകുന്നു, പക്ഷേ ലാറ്റൻസി None ആയി കാണിക്കുന്നു

**പരിഹാരം:**

1. ആദ്യം പ്രാരംഭ പരിശോധന വിജയിച്ചിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക (സെൽ 20)
2. സെൽ 22 വീണ്ടും പ്രവർത്തിപ്പിക്കുക - ആദ്യ അഭ്യർത്ഥനയിൽ മോഡലുകൾ സജ്ജമാകാൻ സമയം വേണ്ടിവന്നേക്കാം
3. രണ്ട് മോഡലുകളും ലോഡ് ചെയ്തിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക: `foundry model list`

---

## സെഷൻ 05-ലെ പ്രത്യേക പ്രശ്നങ്ങൾ

### ഏജന്റ് തെറ്റായ മോഡൽ ഉപയോഗിക്കുന്നു

**പ്രശ്നം:** ഏജന്റ് പ്രതീക്ഷിച്ച മോഡൽ ഉപയോഗിക്കുന്നില്ല

**പരിഹാരം:**

കോൺഫിഗറേഷൻ പരിശോധിക്കുക:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

മോഡലുകൾ തെറ്റാണെങ്കിൽ കേർണൽ പുനരാരംഭിക്കുക.

---

### മെമ്മറി സന്ദർഭം നിറഞ്ഞുകവിയുന്നു

**പ്രശ്നം:** കാലക്രമേണ ഏജന്റിന്റെ പ്രതികരണങ്ങളുടെ ഗുണനിലവാരം കുറയുന്നു

**പരിഹാരം:** ഇത് ഇതിനകം സ്വയമേവ കൈകാര്യം ചെയ്യുന്നു - ഏജന്റുകൾ മെമ്മറിയിൽ അവസാനത്തെ 6 സന്ദേശങ്ങൾ മാത്രം സൂക്ഷിക്കുന്നു.

---

## സെഷൻ 06-ലെ പ്രത്യേക പ്രശ്നങ്ങൾ

### CPU-യും GPU-യും ഉപയോഗിക്കുന്ന മോഡലുകളിലെ ആശയക്കുഴപ്പം

**പ്രശ്നം:** ഡിഫോൾട്ട് കോൺഫിഗറേഷൻ ഉപയോഗിക്കുമ്പോൾ CUDA പിശകുകൾ ലഭിക്കുന്നു

**പരിഹാരം:** ഡിഫോൾട്ട് കോൺഫിഗറേഷൻ ഇപ്പോൾ CPU മോഡലുകളാണ് ഉപയോഗിക്കുന്നത്. CUDA പിശകുകൾ കാണുകയാണെങ്കിൽ:

1. ഡിഫോൾട്ട് CPU കാറ്റലോഗാണ് ഉപയോഗിക്കുന്നതെന്ന് ഉറപ്പാക്കുക:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. കേർണൽ പുനരാരംഭിച്ച് എല്ലാ സെല്ലുകളും വീണ്ടും പ്രവർത്തിപ്പിക്കുക

---

### ഉദ്ദേശ്യം കണ്ടെത്തൽ പ്രവർത്തിക്കുന്നില്ല

**പ്രശ്നം:** പ്രോംപ്റ്റുകൾ തെറ്റായ മോഡലുകളിലേക്ക് അയയ്ക്കപ്പെടുന്നു

**പരിഹാരം:**

ഉദ്ദേശ്യം കണ്ടെത്തൽ പരിശോധിക്കുക:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

പാറ്റേണുകളിൽ മാറ്റം ആവശ്യമുണ്ടെങ്കിൽ RULES പുതുക്കുക.

---

## ഹാർഡ്‌വെയർ-നിർദ്ദിഷ്ട പ്രശ്നങ്ങൾ

### NVIDIA GPU

**GPU നില പരിശോധിക്കുക:**
```bash
nvidia-smi
```

**സാധാരണ പ്രശ്നങ്ങൾ:**
- **ഡ്രൈവർ കാലഹരണപ്പെട്ടിരിക്കുന്നു**: NVIDIA ഡ്രൈവറുകൾ പുതുക്കുക
- **CUDA പതിപ്പ് പൊരുത്തപ്പെടുന്നില്ല**: Foundry Local വീണ്ടും ഇൻസ്റ്റാൾ ചെയ്യുക
- **GPU മെമ്മറി വിഘടിച്ചിരിക്കുന്നു**: സിസ്റ്റം പുനരാരംഭിക്കുക

### Qualcomm NPU

**NPU നില പരിശോധിക്കുക:**
```bash
foundry device info
```

**സാധാരണ പ്രശ്നങ്ങൾ:**
- **NPU ഡ്രൈവറുകൾ ഇൻസ്റ്റാൾ ചെയ്തിട്ടില്ല**: Qualcomm NPU ഡ്രൈവറുകൾ ഇൻസ്റ്റാൾ ചെയ്യുക
- **NPU പതിപ്പ് ലഭ്യമല്ല**: CPU പതിപ്പ് ഉപയോഗിക്കുക
- **Windows പതിപ്പ് വളരെ പഴയതാണ്**: ഏറ്റവും പുതിയ Windows 11-ലേക്ക് പുതുക്കുക

### CPU മാത്രമുള്ള സിസ്റ്റങ്ങൾ

**ശുപാർശ ചെയ്യുന്ന മോഡലുകൾ:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**പ്രകടനത്തിനുള്ള നുറുങ്ങുകൾ:**
- ഏറ്റവും ചെറിയ മോഡലുകൾ ഉപയോഗിക്കുക
- കുറയ്ക്കുക max_tokens
- ആദ്യ അഭ്യർത്ഥനയ്ക്ക് കൂടുതൽ സമയം അനുവദിക്കുക

---

## ഡയഗ്നോസ്റ്റിക് കമാൻഡുകൾ

### എല്ലാം പരിശോധിക്കുക
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### Python-ൽ
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## സഹായം തേടൽ

### 1. ലോഗുകൾ പരിശോധിക്കുക
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub പ്രശ്നങ്ങൾ
- നിലവിലുള്ള പ്രശ്നങ്ങൾ തിരയുക: https://github.com/microsoft/Foundry-Local/issues
- ഇവ ഉൾപ്പെടുത്തി പുതിയ പ്രശ്നം സൃഷ്ടിക്കുക:
  - പിശക് സന്ദേശത്തിന്റെ (പൂർണ്ണ വാചകം)
  - ഇതിന്റെ ഔട്ട്പുട്ട് `foundry server status`
  - ഇതിന്റെ ഔട്ട്പുട്ട് `foundry --version`
  - GPU/NPU വിവരങ്ങൾ (nvidia-smi തുടങ്ങിയവ.)
  - പുനരാവർത്തിക്കാനുള്ള ഘട്ടങ്ങൾ

### 3. ഡോക്യുമെന്റേഷൻ
- **പ്രധാന റിപ്പോസിറ്ററി**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI റഫറൻസ്**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **പ്രശ്നപരിഹാരം**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## ദ്രുത പരിഹാരങ്ങളുടെ ചെക്ക്ലിസ്റ്റ്

പ്രശ്നങ്ങൾ ഉണ്ടാകുമ്പോൾ, താഴെപ്പറയുന്നവ ക്രമത്തിൽ പരീക്ഷിക്കുക:

- [ ] സേവനം പ്രവർത്തിക്കുന്നുണ്ടെന്ന് പരിശോധിക്കുക: `foundry server status`
- [ ] സേവനം പുനരാരംഭിക്കുക: `foundry server stop && foundry server start`
- [ ] മോഡൽ നിലവിലുണ്ടെന്ന് ഉറപ്പാക്കുക: `foundry model list | grep phi-4-mini`
- [ ] ആവശ്യമായ മോഡലുകൾ ലോഡ് ചെയ്യുക: `foundry run phi-4-mini`
- [ ] GPU മെമ്മറി പരിശോധിക്കുക: `nvidia-smi` (NVIDIA ആണെങ്കിൽ)
- [ ] ഇതുപോലുള്ള CPU-യ്ക്ക് അനുയോജ്യമായ അടിസ്ഥാന അപരനാമം ഉപയോഗിക്കുക `qwen3-0.6b`; പതിപ്പ് കാറ്റലോഗ് തിരഞ്ഞെടുക്കട്ടെ
- [ ] നോട്ട്ബുക്ക് കേർണൽ പുനരാരംഭിക്കുക
- [ ] നോട്ട്ബുക്ക് ഔട്ട്പുട്ടുകൾ മായ്ച്ച് എല്ലാ സെല്ലുകളും വീണ്ടും പ്രവർത്തിപ്പിക്കുക
- [ ] SDK വീണ്ടും ഇൻസ്റ്റാൾ ചെയ്യുക: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] സിസ്റ്റം റീബൂട്ട് ചെയ്യുക (അവസാന മാർഗം)

---

## പ്രശ്നങ്ങൾ തടയാനുള്ള നുറുങ്ങുകൾ

### മികച്ച രീതികൾ

1. **എല്ലായ്പ്പോഴും ആദ്യം സേവനം പരിശോധിക്കുക:**
   ```bash
   foundry server status
   ```

2. **ഡിഫോൾട്ടായി CPU പതിപ്പുകൾ ഉപയോഗിക്കുക:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **നോട്ട്ബുക്കുകൾ പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് മോഡലുകൾ മുൻകൂട്ടി ലോഡ് ചെയ്യുക:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **സേവനം പ്രവർത്തിച്ചുകൊണ്ടിരിക്കാൻ അനുവദിക്കുക:**
   - നിർത്തുകയോ/സേവനം അനാവശ്യമായി ആരംഭിക്കുകയോ ചെയ്യരുത്
   - സെഷനുകൾക്കിടയിൽ അത് പശ്ചാത്തലത്തിൽ പ്രവർത്തിക്കാൻ അനുവദിക്കുക

5. **വിഭവങ്ങൾ നിരീക്ഷിക്കുക:**
   - പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് GPU മെമ്മറി പരിശോധിക്കുക
   - ആവശ്യമില്ലാത്ത GPU ആപ്ലിക്കേഷനുകൾ അടയ്ക്കുക
   - Task Manager ഉപയോഗിക്കുക / nvidia-smi

6. **പതിവായി പുതുക്കുക:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**അവസാനം പുതുക്കിയത്:** 2025 ഒക്ടോബർ 8

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->