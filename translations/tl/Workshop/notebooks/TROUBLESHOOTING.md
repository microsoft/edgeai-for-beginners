# Mga Notebook ng Workshop - Gabay sa Pag-troubleshoot

## Talaan ng mga Nilalaman

- [Mga Karaniwang Isyu at Solusyon](#common-issues-and-solutions)
- [Mga Partikular na Isyu sa Session 04](#session-04-specific-issues)
- [Mga Partikular na Isyu sa Session 05](#session-05-specific-issues)
- [Mga Partikular na Isyu sa Session 06](#session-06-specific-issues)
- [Mga Isyung Partikular sa Hardware](#hardware-specific-issues)
- [Mga Diagnostic na Command](#diagnostic-commands)
- [Paghingi ng Tulong](#getting-help)

---

## Mga Karaniwang Isyu at Solusyon

### 🔴 Naubusan ng Memorya ang CUDA

**Mensahe ng Error:**
```
CUDA failure 2: out of memory
```

**Pangunahing Sanhi:** Walang sapat na VRAM ang GPU para mai-load ang modelo.

**Mga Solusyon:**

#### Opsyon 1: Gumamit ng mga Bersyon para sa CPU (Inirerekomenda)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Opsyon 2: Gumamit ng Mas Maliliit na Modelo sa GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Opsyon 3: Linisin ang Memorya ng GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Opsyon 4: Dagdagan ang Memorya ng GPU (kung maaari)
- Isara ang mga tab ng browser, video editor, o iba pang app na gumagamit ng GPU
- Bawasan ang mga visual effect ng Windows
- Gamitin ang nakalaang GPU kung mayroon kang pinagsama at nakalaang GPU

---

### 🔴 APIConnectionError: Error sa Koneksyon

**Mensahe ng Error:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Pangunahing Sanhi:** Hindi tumatakbo o hindi naa-access ang serbisyo ng Foundry Local.

**Mga Solusyon:**

#### Hakbang 1: Suriin ang Katayuan ng Serbisyo
```bash
foundry server status
```

#### Hakbang 2: Simulan ang Serbisyo Kung Nakahinto
```bash
foundry server start
```

#### Hakbang 3: Tiyakin ang Endpoint
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Hakbang 4: I-load ang mga Kinakailangang Modelo
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Hakbang 5: I-restart ang Kernel ng Notebook
Pagkatapos simulan ang serbisyo at i-load ang mga modelo, i-restart ang kernel ng notebook at patakbuhing muli ang lahat ng cell.

---

### 🔴 Hindi Nahanap ang Modelo sa Catalog

**Mensahe ng Error:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Pangunahing Sanhi:** Hindi pa nada-download o na-load ang modelo sa Foundry Local.

**Mga Solusyon:**

#### Opsyon 1: I-download at I-load ang mga Modelo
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

#### Opsyon 2: Gamitin ang Mode ng Awtomatikong Pagpili
I-update ang CATALOG upang gamitin ang mga pangalan ng batayang modelo (nang walang `-cpu` suffix):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Awtomatikong pipili ang Foundry Local SDK ng pinakamainam na bersyon (CPU, GPU, o NPU) para sa iyong hardware.

---

### 🔴 HttpResponseError: 500 - Nabigong I-load ang Modelo

**Mensahe ng Error:**
```
HttpResponseError: 500 - Failed loading model
```

**Pangunahing Sanhi:** Sira ang file ng modelo o hindi ito tugma sa hardware.

**Mga Solusyon:**

#### I-download Muli ang Modelo
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Gumamit ng Ibang Bersyon
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Walang Nahanap na Module

**Mensahe ng Error:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Pangunahing Sanhi:** Hindi naka-install ang package na foundry-local-sdk.

**Mga Solusyon:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Mabagal ang Unang Kahilingan

**Sintomas:** Tumatagal nang mahigit 30 segundo ang unang completion; mabilis naman ang mga kasunod na kahilingan.

**Pangunahing Sanhi:** Normal ito — nilo-load ng serbisyo ang modelo sa memorya sa unang kahilingan.

**Mga Solusyon:**

#### I-preload ang mga Modelo
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Panatilihing Tumatakbo ang Serbisyo
```bash
# Start service manually and leave it running
foundry server start
```

---

## Mga Partikular na Isyu sa Session 04

### Maling Pagkaka-configure ng Port

**Isyu:** Gumagamit ang notebook ng luma o maling endpoint.

**Solusyon:**

1. Tingnan kung aling endpoint ang ginagamit ng Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. I-update ang Cell 10 sa notebook:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. I-restart ang kernel at patakbuhing muli ang mga cell 6, 8, 10, 12, 16, 20, 22

---

### Maling Pagpili ng Modelo

**Isyu:** gpt-oss-20b o qwen2.5-7b ang ipinapakita ng notebook sa halip na qwen2.5-1.5b

**Solusyon:**

1. I-restart ang kernel ng notebook (nililinis nito ang dating estado ng mga variable)
2. Patakbuhing muli ang Cell 10 (Itakda ang mga Alias ng Modelo)
3. Patakbuhing muli ang Cell 12 (Ipakita ang Configuration)
4. **Tiyakin:** Dapat ipakita ng Cell 12 ang `LLM Model: qwen2.5-1.5b`

---

### Nabigo ang Diagnostic Cell

**Isyu:** Ipinapakita ng Cell 16 ang "❌ Hindi nahanap ang serbisyo ng Foundry Local!"

**Solusyon:**

1. Tiyaking tumatakbo ang serbisyo:
```bash
foundry server status
```

2. Subukan nang mano-mano ang endpoint:
```bash
curl http://localhost:<port>/v1/models
```

3. Kung gumagana ang curl pero hindi ang notebook:
   - I-restart ang kernel ng notebook
   - Patakbuhing muli ang mga cell ayon sa pagkakasunod-sunod: 6, 8, 10, 12, 14, 16

4. Kung hindi gumana ang curl:
   - Simulan ang serbisyo: `foundry server start`
   - I-load ang mga modelo: `foundry run phi-4-mini` at `foundry run qwen2.5-1.5b`

---

### Nabigo ang Paunang Pagsusuri

**Isyu:** Nagpapakita ng mga error sa koneksyon ang Cell 20 kahit pumasa ang diagnostic

**Solusyon:**

1. Tiyaking na-load ang mga modelo:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Kung may nawawalang modelo:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Patakbuhing muli ang Cell 20 kapag na-load na ang mga modelo

---

### Nabigo ang Paghahambing na may mga Halagang None

**Isyu:** Nakumpleto ang Cell 22 ngunit ipinapakita nitong None ang latency

**Solusyon:**

1. Tiyaking pumasa muna ang paunang pagsusuri (Cell 20)
2. Patakbuhing muli ang Cell 22 — maaaring kailangang uminit muna ang mga modelo sa unang kahilingan
3. Tiyaking na-load ang dalawang modelo: `foundry model list`

---

## Mga Partikular na Isyu sa Session 05

### Maling Modelo ang Ginagamit ng Agent

**Isyu:** Hindi ginagamit ng agent ang inaasahang modelo

**Solusyon:**

Tiyakin ang configuration:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

I-restart ang kernel kung mali ang mga modelo.

---

### Sobra na ang Memory Context

**Isyu:** Humihina ang mga tugon ng agent habang tumatagal

**Solusyon:** Awtomatiko na itong pinamamahalaan — ang huling 6 na mensahe lang ang itinatago ng mga agent sa memorya.

---

## Mga Partikular na Isyu sa Session 06

### Pagkalito sa Modelo para sa CPU at GPU

**Isyu:** Nagkakaroon ng mga error sa CUDA kapag ginagamit ang default na configuration

**Solusyon:** Gumagamit na ngayon ng mga modelo para sa CPU ang default na configuration. Kung makakita ka ng mga error sa CUDA:

1. Tiyaking ginagamit mo ang default na catalog ng CPU:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. I-restart ang kernel at patakbuhing muli ang lahat ng cell

---

### Hindi Gumagana ang Pagtukoy sa Layunin

**Isyu:** Niruruta ang mga prompt sa maling mga modelo

**Solusyon:**

Subukan ang pagtukoy sa layunin:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

I-update ang RULES kung kailangang baguhin ang mga pattern.

---

## Mga Isyung Partikular sa Hardware

### NVIDIA GPU

**Suriin ang Katayuan ng GPU:**
```bash
nvidia-smi
```

**Mga Karaniwang Isyu:**
- **Luma na ang driver**: I-update ang mga driver ng NVIDIA
- **Hindi tugma ang bersyon ng CUDA**: I-install muli ang Foundry Local
- **Pira-piraso ang memorya ng GPU**: I-restart ang system

### Qualcomm NPU

**Suriin ang Katayuan ng NPU:**
```bash
foundry device info
```

**Mga Karaniwang Isyu:**
- **Hindi naka-install ang mga driver ng NPU**: I-install ang mga driver ng Qualcomm NPU
- **Hindi available ang bersyon para sa NPU**: Gamitin ang bersyon para sa CPU
- **Masyadong luma ang bersyon ng Windows**: Mag-update sa pinakabagong Windows 11

### Mga System na CPU Lamang

**Mga Inirerekomendang Modelo:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Mga Tip sa Pagganap:**
- Gamitin ang pinakamaliliit na modelo
- Bawasan ang max_tokens
- Maghintay nang mas matagal sa unang kahilingan

---

## Mga Diagnostic na Command

### Suriin ang Lahat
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

### Sa Python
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

## Paghingi ng Tulong

### 1. Suriin ang mga Log
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Mga Isyu sa GitHub
- Maghanap sa mga kasalukuyang isyu: https://github.com/microsoft/Foundry-Local/issues
- Gumawa ng bagong isyu na may:
  - Mensahe ng error (buong teksto)
  - Output ng `foundry server status`
  - Output ng `foundry --version`
  - impormasyon ng GPU/NPU (nvidia-smi, atbp.)
  - Mga hakbang para muling magawa ang problema

### 3. Dokumentasyon
- **Pangunahing Repository**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Sanggunian ng CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Pag-troubleshoot**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Checklist ng Mabilisang Pag-aayos

Kapag nagkaproblema, subukan ang mga ito ayon sa pagkakasunod-sunod:

- [ ] Tiyaking tumatakbo ang serbisyo: `foundry server status`
- [ ] I-restart ang serbisyo: `foundry server stop && foundry server start`
- [ ] Tiyaking umiiral ang modelo: `foundry model list | grep phi-4-mini`
- [ ] I-load ang mga kinakailangang modelo: `foundry run phi-4-mini`
- [ ] Suriin ang memorya ng GPU: `nvidia-smi` (kung NVIDIA)
- [ ] Gumamit ng batayang alias na kayang gamitin ng CPU gaya ng `qwen3-0.6b`; hayaang piliin ng catalog ang bersyon
- [ ] I-restart ang kernel ng notebook
- [ ] I-clear ang mga output ng notebook at patakbuhing muli ang lahat ng cell
- [ ] I-install muli ang SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] I-restart ang system (bilang huling paraan)

---

## Mga Tip sa Pag-iwas sa mga Problema

### Mga Pinakamahuhusay na Kasanayan

1. **Palaging suriin muna ang serbisyo:**
   ```bash
   foundry server status
   ```

2. **Gamitin bilang default ang mga bersyon para sa CPU:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **I-preload ang mga modelo bago patakbuhin ang mga notebook:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Panatilihing tumatakbo ang serbisyo:**
   - Huwag ihinto at/simulan ang serbisyo nang hindi kinakailangan
   - Hayaan itong tumakbo sa background sa pagitan ng mga session

5. **Subaybayan ang mga resource:**
   - Suriin ang memorya ng GPU bago patakbuhin
   - Isara ang mga hindi kailangang application na gumagamit ng GPU
   - Gamitin ang Task Manager / nvidia-smi

6. **Regular na mag-update:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Huling Na-update:** Oktubre 8, 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->