# Workshop Notebooks - Gida fọ́rọ̀ṣòro

## Atọ́ka Àkóónú

- [Àwọn ìṣòro tó wọ́pọ̀ àti ojútùú wọn](#common-issues-and-solutions)
- [Àwọn ìṣòro pàtó ti Session 04](#session-04-specific-issues)
- [Àwọn ìṣòro pàtó ti Session 05](#session-05-specific-issues)
- [Àwọn ìṣòro pàtó ti Session 06](#session-06-specific-issues)
- [Àwọn ìṣòro tó jẹ mọ́ hardware](#hardware-specific-issues)
- [Àwọn àṣẹ ìṣàyẹ̀wò](#diagnostic-commands)
- [Bí o ṣe lè rí ìrànlọ́wọ́](#getting-help)

---

## Àwọn ìṣòro tó wọ́pọ̀ àti ojútùú wọn

### 🔴 CUDA Kò Ní Memory Tó

**Ọ̀rọ̀ àṣìṣe:**
```
CUDA failure 2: out of memory
```

**Ohun tó fa á:** GPU kò ní VRAM tó láti gbé model wọlé.

**Àwọn ojútùú:**

#### Ọ̀nà 1: Lo CPU Variants (A ṣeduro èyí)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Ọ̀nà 2: Lo Àwọn Model Kékeré lórí GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Ọ̀nà 3: Pa GPU Memory Rẹ́
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Ọ̀nà 4: Mú GPU Memory Kún Sí I (bí ó bá ṣeé ṣe)
- Pa browser tabs, video editors tàbí àwọn app GPU míì
- Dín àwọn visual effects Windows kù
- Lo GPU tó yà sọ́tọ̀ bí o bá ní integrated àti dedicated

---

### 🔴 APIConnectionError: Àṣìṣe Asopọ̀

**Ọ̀rọ̀ àṣìṣe:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Ohun tó fa á:** Iṣẹ́ Foundry Local kò ṣiṣẹ́ tàbí o kò lè wọlé sí i.

**Àwọn ojútùú:**

#### Ìgbésẹ̀ 1: Ṣàyẹ̀wò Ipò Iṣẹ́
```bash
foundry server status
```

#### Ìgbésẹ̀ 2: Bẹ̀rẹ̀ Iṣẹ́ Bí Ó Bá Dúró
```bash
foundry server start
```

#### Ìgbésẹ̀ 3: Jẹ́rìí Endpoint
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Ìgbésẹ̀ 4: Gbé Àwọn Model Tó Ṣe Pàtàkì Wọlé
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Ìgbésẹ̀ 5: Tun Notebook Kernel Bẹ̀rẹ̀
Lẹ́yìn tó o bá bẹ̀rẹ̀ iṣẹ́ náà tí o sì gbé àwọn model wọlé, tún notebook kernel bẹ̀rẹ̀, kí o sì tún ṣiṣẹ́ gbogbo àwọn cell.

---

### 🔴 A Kò Rí Model Nínú Catalog

**Ọ̀rọ̀ àṣìṣe:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Ohun tó fa á:** A kò tíì download tàbí load model sínú Foundry Local.

**Àwọn ojútùú:**

#### Ọ̀nà 1: Download àti Load Àwọn Model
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

#### Ọ̀nà 2: Lo Auto-Selection Mode
Ṣe àtúnṣe CATALOG rẹ kí ó lo àwọn orúkọ base model (láìsí `-cpu` suffix):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK máa yan variant tó dára jù fúnra rẹ̀ (CPU, GPU tàbí NPU) fún hardware rẹ.

---

### 🔴 HttpResponseError: 500 - Gbé Model Kò Ṣeé Ṣe

**Ọ̀rọ̀ àṣìṣe:**
```
HttpResponseError: 500 - Failed loading model
```

**Ohun tó fa á:** File model ti bàjẹ́ tàbí kò bá hardware mu.

**Àwọn ojútùú:**

#### Download Model Náà Lẹ́ẹ̀kan Sí I
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Lo Variant Mìíràn
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: A Kò Rí Module

**Ọ̀rọ̀ àṣìṣe:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Ohun tó fa á:** A kò fi package foundry-local-sdk sínú ẹ̀rọ.

**Àwọn ojútùú:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Ìbéèrè Àkọ́kọ́ Tó Lọ́ra

**Ohun tó ṣẹlẹ̀:** Completion àkọ́kọ́ gba ìṣẹ́jú-àáyá 30 tàbí jù bẹ́ẹ̀ lọ, àwọn ìbéèrè tó tẹ̀lé sì yára.

**Ohun tó fa á:** Èyí jẹ́ ohun tó máa ń ṣẹlẹ̀ - iṣẹ́ náà ń gbé model sínú memory nígbà ìbéèrè àkọ́kọ́.

**Àwọn ojútùú:**

#### Gbé Àwọn Model Wọlé Ṣáájú
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Jẹ́ Kí Iṣẹ́ Náà Máa Ṣiṣẹ́
```bash
# Start service manually and leave it running
foundry server start
```

---

## Àwọn ìṣòro pàtó ti Session 04

### Ìṣètò Port Kò Tọ́

**Ìṣòro:** Notebook náà ń lo endpoint tó ti gbọ́ tàbí tí kò tọ́.

**Ojútùú:**

1. Ṣàyẹ̀wò endpoint tí Foundry Local ń lò:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Ṣe àtúnṣe Cell 10 nínú notebook náà:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Tun kernel bẹ̀rẹ̀, kí o sì tún ṣiṣẹ́ àwọn cell 6, 8, 10, 12, 16, 20, 22

---

### Yíyan Model Kò Tọ́

**Ìṣòro:** Notebook náà ń fi gpt-oss-20b tàbí qwen2.5-7b hàn dípò qwen2.5-1.5b

**Ojútùú:**

1. Tun notebook kernel bẹ̀rẹ̀ (ó máa pa ipò variable àtijọ́ rẹ́)
2. Tún Cell 10 ṣiṣẹ́ (Ṣètò Model Aliases)
3. Tún Cell 12 ṣiṣẹ́ (Fi Configuration Hàn)
4. **Jẹ́rìí:** Cell 12 yẹ kí ó fi hàn `LLM Model: qwen2.5-1.5b`

---

### Diagnostic Cell Kò Ṣiṣẹ́

**Ìṣòro:** Cell 16 fi “❌ A kò rí iṣẹ́ Foundry Local hàn!"

**Ojútùú:**

1. Jẹ́rìí pé iṣẹ́ náà ń ṣiṣẹ́:
```bash
foundry server status
```

2. Dán endpoint wò fúnra rẹ:
```bash
curl http://localhost:<port>/v1/models
```

3. Bí curl bá ṣiṣẹ́ ṣùgbọ́n notebook kò ṣiṣẹ́:
   - Tun notebook kernel bẹ̀rẹ̀
   - Tún àwọn cell ṣiṣẹ́ ní ìtẹ̀lé yìí: 6, 8, 10, 12, 14, 16

4. Bí curl kò bá ṣiṣẹ́:
   - Bẹ̀rẹ̀ iṣẹ́ náà: `foundry server start`
   - Gbé àwọn model wọlé: `foundry run phi-4-mini` àti `foundry run qwen2.5-1.5b`

---

### Pre-flight Check Kò Ṣiṣẹ́

**Ìṣòro:** Cell 20 ń fi àṣìṣe asopọ̀ hàn bó tilẹ̀ jẹ́ pé diagnostic kọjá

**Ojútùú:**

1. Ṣàyẹ̀wò pé a ti load àwọn model:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Bí àwọn model kò bá sí:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Tún Cell 20 ṣiṣẹ́ lẹ́yìn tí a bá ti load àwọn model

---

### Ìfiwéra Kò Ṣiṣẹ́, Ó Ń Fi None Hàn

**Ìṣòro:** Cell 22 parí ṣùgbọ́n ó fi None hàn fún latency

**Ojútùú:**

1. Ṣàyẹ̀wò pé pre-flight ti kọjá kọ́kọ́ (Cell 20)
2. Tún Cell 22 ṣiṣẹ́ - ó lè gba àkókò díẹ̀ kí àwọn model tó múra fún ìbéèrè àkọ́kọ́
3. Jẹ́rìí pé a ti load àwọn model méjèèjì: `foundry model list`

---

## Àwọn ìṣòro pàtó ti Session 05

### Agent Ń Lo Model Tí Kò Tọ́

**Ìṣòro:** Agent kò lo model tí o retí

**Ojútùú:**

Jẹ́rìí configuration:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Tun kernel bẹ̀rẹ̀ bí àwọn model kò bá tọ́.

---

### Memory Context Kún Jù

**Ìṣòro:** Ìdáhùn agent ń burú sí i bí àkókò ṣe ń lọ

**Ojútùú:** A ti bójú tó èyí fúnra rẹ̀ - àwọn agent máa ń pa àwọn message 6 tó kẹ́yìn mọ́ sínú memory nìkan.

---

## Àwọn ìṣòro pàtó ti Session 06

### Ìdàrúdàpọ̀ Model CPU àti GPU

**Ìṣòro:** O ń rí àwọn àṣìṣe CUDA nígbà tó o bá lo configuration àkọ́kọ́

**Ojútùú:** Configuration àkọ́kọ́ ti ń lo àwọn model CPU báyìí. Bí o bá rí àwọn àṣìṣe CUDA:

1. Jẹ́rìí pé o ń lo catalog CPU àkọ́kọ́:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Tun kernel bẹ̀rẹ̀, kí o sì tún ṣiṣẹ́ gbogbo àwọn cell

---

### Ìṣàyẹ̀wò Èrò Kò Ṣiṣẹ́

**Ìṣòro:** A ń darí prompts sí àwọn model tí kò tọ́

**Ojútùú:**

Dán ìṣàyẹ̀wò èrò wò:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Ṣe àtúnṣe RULES bí àwọn pattern bá nílò àtúnṣe.

---

## Àwọn ìṣòro tó jẹ mọ́ hardware

### NVIDIA GPU

**Ṣàyẹ̀wò Ipò GPU:**
```bash
nvidia-smi
```

**Àwọn ìṣòro tó wọ́pọ̀:**
- **Driver ti gbọ́**: Ṣe àtúnṣe àwọn NVIDIA driver
- **CUDA version kò bá ara mu**: Tun Foundry Local fi sí ẹ̀rọ
- **GPU memory ti pínyà káàkiri**: Tun system bẹ̀rẹ̀

### Qualcomm NPU

**Ṣàyẹ̀wò Ipò NPU:**
```bash
foundry device info
```

**Àwọn ìṣòro tó wọ́pọ̀:**
- **A kò fi NPU driver sí ẹ̀rọ**: Fi Qualcomm NPU driver sí ẹ̀rọ
- **NPU variant kò sí**: Lo CPU variant
- **Windows version ti gbọ́ jù**: Ṣe àtúnṣe sí Windows 11 tuntun jù

### Àwọn System Tó Ní CPU Nìkan

**Àwọn Model Tí A Ṣeduro:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Àwọn Ìmọ̀ràn Fún Iṣẹ́ Tó Yára:**
- Lo àwọn model tó kéré jù
- Dín kù max_tokens
- Ní sùúrù sí i fún ìbéèrè àkọ́kọ́

---

## Àwọn àṣẹ ìṣàyẹ̀wò

### Ṣàyẹ̀wò Ohun Gbogbo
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

### Nínú Python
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

## Bí o ṣe lè rí ìrànlọ́wọ́

### 1. Ṣàyẹ̀wò Logs
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub Issues
- Wá àwọn issue tó ti wà tẹ́lẹ̀: https://github.com/microsoft/Foundry-Local/issues
- Ṣẹ̀dá issue tuntun pẹ̀lú:
  - Ọ̀rọ̀ àṣìṣe (ọ̀rọ̀ rẹ̀ lápapọ̀)
  - Àbájáde ti `foundry server status`
  - Àbájáde ti `foundry --version`
  - GPU/ìsọfúnni NPU (nvidia-smi àti bẹ́ẹ̀ bẹ́ẹ̀ lọ.)
  - Àwọn ìgbésẹ̀ láti tún ìṣòro náà ṣẹlẹ̀

### 3. Ìwé Ìtọ́sọ́nà
- **Repository Àkọ́kọ́**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Ìtọ́kasí CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Fọ́rọ̀ṣòro**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Àtòjọ Ṣíṣe Àtúnṣe Kíákíá

Tí nǹkan bá lọ kò dáa, gbìyànjú àwọn wọ̀nyí ní ìtẹ̀lé:

- [ ] Ṣàyẹ̀wò pé iṣẹ́ náà ń ṣiṣẹ́: `foundry server status`
- [ ] Tun iṣẹ́ náà bẹ̀rẹ̀: `foundry server stop && foundry server start`
- [ ] Jẹ́rìí pé model náà wà: `foundry model list | grep phi-4-mini`
- [ ] Gbé àwọn model tó yẹ wọlé: `foundry run phi-4-mini`
- [ ] Ṣàyẹ̀wò GPU memory: `nvidia-smi` (bí NVIDIA bá jẹ́)
- [ ] Lo base alias tó lè ṣiṣẹ́ lórí CPU bíi `qwen3-0.6b`; jẹ́ kí catalog yan variant náà
- [ ] Tun notebook kernel bẹ̀rẹ̀
- [ ] Pa àwọn àbájáde notebook rẹ́, kí o sì tún ṣiṣẹ́ gbogbo àwọn cell
- [ ] Tun SDK fi sí ẹ̀rọ: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Tun system bẹ̀rẹ̀ (ṣe èyí bí ọ̀nà ìkẹyìn)

---

## Àwọn Ìmọ̀ràn Láti Dènà Ìṣòro

### Àwọn Ọ̀nà Tó Dára Jù Lọ

1. **Máa kọ́kọ́ ṣàyẹ̀wò iṣẹ́ náà ní gbogbo ìgbà:**
   ```bash
   foundry server status
   ```

2. **Máa lo CPU variants gẹ́gẹ́ bí àṣàyàn àkọ́kọ́:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Gbé àwọn model wọlé ṣáájú kí o tó ṣiṣẹ́ notebook:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Jẹ́ kí iṣẹ́ náà máa ṣiṣẹ́:**
   - Má ṣe dá iṣẹ́ dúró tàbí/bẹ̀rẹ̀ rẹ̀ láìnídìí
   - Jẹ́ kí ó máa ṣiṣẹ́ ní abẹ́lẹ̀ láàárín àwọn ìgbà iṣẹ́

5. **Bójútó àwọn ohun èlò system:**
   - Ṣàyẹ̀wò GPU memory kí o tó ṣiṣẹ́
   - Pa àwọn app GPU tí kò pọndandan
   - Lo Task Manager / nvidia-smi

6. **Máa ṣe àtúnṣe déédéé:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Ìgbà Tí A Ṣe Àtúnṣe Kẹ́yìn:** October 8, 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->