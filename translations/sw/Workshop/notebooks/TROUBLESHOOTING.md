# Madaftari ya Warsha - Mwongozo wa Utatuzi wa Matatizo

## Yaliyomo

- [Matatizo ya Kawaida na Suluhisho](#common-issues-and-solutions)
- [Matatizo Mahususi ya Kipindi cha 04](#session-04-specific-issues)
- [Matatizo Mahususi ya Kipindi cha 05](#session-05-specific-issues)
- [Matatizo Mahususi ya Kipindi cha 06](#session-06-specific-issues)
- [Matatizo Mahususi ya Vifaa](#hardware-specific-issues)
- [Amri za Utambuzi](#diagnostic-commands)
- [Kupata Usaidizi](#getting-help)

---

## Matatizo ya Kawaida na Suluhisho

### 🔴 CUDA: Kumbukumbu Imekwisha

**Ujumbe wa Hitilafu:**
```
CUDA failure 2: out of memory
```

**Sababu Kuu:** GPU haina VRAM ya kutosha kupakia modeli.

**Suluhisho:**

#### Chaguo la 1: Tumia Matoleo ya CPU (Inapendekezwa)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Chaguo la 2: Tumia Modeli Ndogo kwenye GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Chaguo la 3: Futa Kumbukumbu ya GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Chaguo la 4: Ongeza Kumbukumbu ya GPU (ikiwezekana)
- Funga vichupo vya kivinjari, vihariri video au programu nyingine za GPU
- Punguza madoido ya mwonekano ya Windows
- Tumia GPU maalumu ikiwa una GPU jumuishi na maalumu

---

### 🔴 APIConnectionError: Hitilafu ya Muunganisho

**Ujumbe wa Hitilafu:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Sababu Kuu:** Huduma ya Foundry Local haifanyi kazi au haipatikani.

**Suluhisho:**

#### Hatua ya 1: Angalia Hali ya Huduma
```bash
foundry server status
```

#### Hatua ya 2: Anzisha Huduma Ikiwa Imesimama
```bash
foundry server start
```

#### Hatua ya 3: Thibitisha Endpoint
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Hatua ya 4: Pakia Modeli Zinazohitajika
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Hatua ya 5: Anzisha Upya Kernel ya Daftari
Baada ya kuanzisha huduma na kupakia modeli, anzisha upya kernel ya daftari na utekeleze seli zote tena.

---

### 🔴 Modeli Haipatikani Kwenye Katalogi

**Ujumbe wa Hitilafu:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Sababu Kuu:** Modeli haijapakuliwa au kupakiwa kwenye Foundry Local.

**Suluhisho:**

#### Chaguo la 1: Pakua na Upakie Modeli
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

#### Chaguo la 2: Tumia Hali ya Uteuzi Otomatiki
Sasisha CATALOG yako ili itumie majina ya modeli msingi (bila `-cpu` kiambishi tamati):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK itachagua kiotomatiki toleo linalofaa zaidi (CPU, GPU au NPU) kwa maunzi yako.

---

### 🔴 HttpResponseError: 500 - Imeshindwa Kupakia Modeli

**Ujumbe wa Hitilafu:**
```
HttpResponseError: 500 - Failed loading model
```

**Sababu Kuu:** Faili ya modeli imeharibika au haiendani na maunzi.

**Suluhisho:**

#### Pakua Modeli Tena
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Tumia Toleo Tofauti
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Hakuna Moduli Iliyopatikana

**Ujumbe wa Hitilafu:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Sababu Kuu:** Kifurushi cha foundry-local-sdk hakijasakinishwa.

**Suluhisho:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### ⚠ Ombi la Kwanza ni Polepole

**Dalili:** Ukamilishaji wa kwanza huchukua zaidi ya sekunde 30; maombi yanayofuata huwa ya haraka.

**Sababu Kuu:** Hii ni tabia ya kawaida - huduma hupakia modeli kwenye kumbukumbu inapopokea ombi la kwanza.

**Suluhisho:**

#### Pakia Modeli Mapema
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Wacha Huduma Iendelee Kufanya Kazi
```bash
# Start service manually and leave it running
foundry server start
```

---

## Matatizo Mahususi ya Kipindi cha 04

### Usanidi Usio Sahihi wa Port

**Tatizo:** Daftari linatumia endpoint iliyopitwa na wakati au isiyo sahihi.

**Suluhisho:**

1. Angalia endpoint ambayo Foundry Local inatumia:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Sasisha Seli ya 10 kwenye daftari:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Anzisha upya kernel na utekeleze seli za 6, 8, 10, 12, 16, 20, 22 tena

---

### Uteuzi Usio Sahihi wa Modeli

**Tatizo:** Daftari linaonyesha gpt-oss-20b au qwen2.5-7b badala ya qwen2.5-1.5b

**Suluhisho:**

1. Anzisha upya kernel ya daftari (hufuta hali ya zamani ya vigeu)
2. Tekeleza Seli ya 10 tena (Weka Majina Mbadala ya Modeli)
3. Tekeleza Seli ya 12 tena (Onyesha Usanidi)
4. **Thibitisha:** Seli ya 12 inapaswa kuonyesha `LLM Model: qwen2.5-1.5b`

---

### Seli ya Utambuzi Inashindwa

**Tatizo:** Seli ya 16 inaonyesha "❌ Huduma ya Foundry Local haikupatikana!"

**Suluhisho:**

1. Thibitisha kuwa huduma inafanya kazi:
```bash
foundry server status
```

2. Jaribu endpoint mwenyewe:
```bash
curl http://localhost:<port>/v1/models
```

3. Ikiwa curl inafanya kazi lakini daftari halifanyi:
   - Anzisha upya kernel ya daftari
   - Tekeleza seli kwa mpangilio: 6, 8, 10, 12, 14, 16

4. Ikiwa curl inashindwa:
   - Anzisha huduma: `foundry server start`
   - Pakia modeli: `foundry run phi-4-mini` na `foundry run qwen2.5-1.5b`

---

### Ukaguzi wa Awali Unashindwa

**Tatizo:** Seli ya 20 inaonyesha hitilafu za muunganisho ingawa ukaguzi wa utambuzi ulifaulu

**Suluhisho:**

1. Angalia ikiwa modeli zimepakiwa:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Ikiwa modeli hazipo:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Tekeleza Seli ya 20 tena baada ya modeli kupakiwa

---

### Ulinganisho Unashindwa na Thamani za None

**Tatizo:** Seli ya 22 inakamilika lakini inaonyesha muda wa kusubiri kama None

**Suluhisho:**

1. Kwanza hakikisha ukaguzi wa awali ulifaulu (Seli ya 20)
2. Tekeleza Seli ya 22 tena - huenda modeli zinahitaji kupata joto katika ombi la kwanza
3. Thibitisha kuwa modeli zote mbili zimepakiwa: `foundry model list`

---

## Matatizo Mahususi ya Kipindi cha 05

### Wakala Unatumia Modeli Isiyo Sahihi

**Tatizo:** Wakala hatumii modeli iliyotarajiwa

**Suluhisho:**

Thibitisha usanidi:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Anzisha upya kernel ikiwa modeli si sahihi.

---

### Muktadha wa Kumbukumbu Umezidi Kikomo

**Tatizo:** Majibu ya wakala yanazidi kuwa mabaya kadiri muda unavyopita

**Suluhisho:** Tayari hushughulikiwa kiotomatiki - mawakala huhifadhi ujumbe 6 wa mwisho pekee kwenye kumbukumbu.

---

## Matatizo Mahususi ya Kipindi cha 06

### Mkanganyiko wa Modeli za CPU na GPU

**Tatizo:** Kupata hitilafu za CUDA unapotumia usanidi chaguomsingi

**Suluhisho:** Usanidi chaguomsingi sasa hutumia modeli za CPU. Ukiona hitilafu za CUDA:

1. Thibitisha kuwa unatumia katalogi chaguomsingi ya CPU:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Anzisha upya kernel na utekeleze seli zote tena

---

### Utambuzi wa Nia Haufanyi Kazi

**Tatizo:** Maelekezo yanaelekezwa kwa modeli zisizo sahihi

**Suluhisho:**

Jaribu utambuzi wa nia:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Sasisha RULES ikiwa mifumo inahitaji kurekebishwa.

---

## Matatizo Mahususi ya Vifaa

### GPU ya NVIDIA

**Angalia Hali ya GPU:**
```bash
nvidia-smi
```

**Matatizo ya Kawaida:**
- **Kiendeshi kimepitwa na wakati**: Sasisha viendeshi vya NVIDIA
- **Toleo la CUDA halilingani**: Sakinisha upya Foundry Local
- **Kumbukumbu ya GPU imegawanyika**: Anzisha upya mfumo

### NPU ya Qualcomm

**Angalia Hali ya NPU:**
```bash
foundry device info
```

**Matatizo ya Kawaida:**
- **Viendeshi vya NPU havijasakinishwa**: Sakinisha viendeshi vya NPU vya Qualcomm
- **Toleo la NPU halipatikani**: Tumia toleo la CPU
- **Toleo la Windows ni la zamani mno**: Sasisha hadi Windows 11 ya hivi karibuni

### Mifumo ya CPU Pekee

**Modeli Zinazopendekezwa:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Vidokezo vya Utendaji:**
- Tumia modeli ndogo zaidi
- Punguza max_tokens
- Kuwa na subira zaidi kwa ombi la kwanza

---

## Amri za Utambuzi

### Angalia Kila Kitu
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

### Kwenye Python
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

## Kupata Usaidizi

### 1. Angalia Kumbukumbu za Matukio
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Masuala ya GitHub
- Tafuta masuala yaliyopo: https://github.com/microsoft/Foundry-Local/issues
- Fungua suala jipya lenye:
  - Ujumbe wa hitilafu (maandishi kamili)
  - Matokeo ya `foundry server status`
  - Matokeo ya `foundry --version`
  - taarifa za GPU/NPU (nvidia-smi, n.k.)
  - Hatua za kurudia tatizo

### 3. Nyaraka
- **Hazina Kuu**: https://github.com/microsoft/Foundry-Local
- **SDK ya Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Rejeleo la CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Utatuzi wa Matatizo**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Orodha ya Kukagua ya Marekebisho ya Haraka

Mambo yanapoharibika, jaribu haya kwa mpangilio:

- [ ] Angalia ikiwa huduma inafanya kazi: `foundry server status`
- [ ] Anzisha upya huduma: `foundry server stop && foundry server start`
- [ ] Thibitisha kuwa modeli ipo: `foundry model list | grep phi-4-mini`
- [ ] Pakia modeli zinazohitajika: `foundry run phi-4-mini`
- [ ] Angalia kumbukumbu ya GPU: `nvidia-smi` (ikiwa unatumia NVIDIA)
- [ ] Tumia jina mbadala la msingi linaloweza kutumia CPU kama vile `qwen3-0.6b`; acha katalogi ichague toleo
- [ ] Anzisha upya kernel ya daftari
- [ ] Futa matokeo ya daftari na utekeleze seli zote tena
- [ ] Sakinisha upya SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Washa upya mfumo (hatua ya mwisho)

---

## Vidokezo vya Kuzuia Matatizo

### Mbinu Bora

1. **Kagua huduma kwanza kila wakati:**
   ```bash
   foundry server status
   ```

2. **Tumia matoleo ya CPU kwa chaguomsingi:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Pakia modeli mapema kabla ya kuendesha madaftari:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Acha huduma iendelee kufanya kazi:**
   - Usisimamishe/wala kuanzisha huduma bila sababu
   - Iache iendelee nyuma ya pazia kati ya vipindi

5. **Fuatilia rasilimali:**
   - Angalia kumbukumbu ya GPU kabla ya kuendesha
   - Funga programu zisizohitajika za GPU
   - Tumia Kidhibiti Kazi / nvidia-smi

6. **Sasisha mara kwa mara:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Ilisasishwa Mara ya Mwisho:** 8 Oktoba, 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->