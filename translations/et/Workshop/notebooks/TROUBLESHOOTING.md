# Töötoa märkmikud – tõrkeotsingu juhend

## Sisukord

- [Levinud probleemid ja lahendused](#common-issues-and-solutions)
- [Seansi 04 konkreetsed probleemid](#session-04-specific-issues)
- [Seansi 05 konkreetsed probleemid](#session-05-specific-issues)
- [Seansi 06 konkreetsed probleemid](#session-06-specific-issues)
- [Riistvarapõhised probleemid](#hardware-specific-issues)
- [Diagnostikakäsud](#diagnostic-commands)
- [Abi saamine](#getting-help)

---

## Levinud probleemid ja lahendused

### 🔴 CUDA mälu on otsas

**Veateade:**
```
CUDA failure 2: out of memory
```

**Algpõhjus:** GPU-l pole mudeli laadimiseks piisavalt videomälu.

**Lahendused:**

#### Valik 1: kasuta CPU-versioone (Soovitatav)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Valik 2: kasuta GPU-l väiksemaid mudeleid
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Valik 3: vabasta GPU mälu
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Valik 4: suurenda GPU mälu (kui võimalik)
- Sulge brauseri vahelehed, videotöötlusprogrammid ja muud GPU-d kasutavad rakendused
- Vähenda Windowsi visuaalefekte
- Kasuta spetsiaalset GPU-d, kui sul on nii integreeritud kui ka spetsiaalne GPU

---

### 🔴 APIConnectionError: ühenduse viga

**Veateade:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Algpõhjus:** Foundry Locali teenus ei tööta või pole kättesaadav.

**Lahendused:**

#### 1. samm: kontrolli teenuse olekut
```bash
foundry server status
```

#### 2. samm: käivita peatatud teenus
```bash
foundry server start
```

#### 3. samm: kontrolli lõpp-punkti
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### 4. samm: laadi vajalikud mudelid
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 5. samm: taaskäivita märkmiku kernel
Pärast teenuse käivitamist ja mudelite laadimist taaskäivita märkmiku kernel ning käivita kõik lahtrid uuesti.

---

### 🔴 Mudelit kataloogist ei leitud

**Veateade:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Algpõhjus:** Mudelit pole Foundry Localis alla laaditud ega laaditud.

**Lahendused:**

#### Valik 1: laadi mudelid alla ja laadi need sisse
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

#### Valik 2: kasuta automaatse valiku režiimi
Muuda CATALOG nii, et kasutusel oleksid baasmudelite nimed (ilma `-cpu` järelliiteta):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK valib automaatselt parima variandi (CPU, GPU või NPU) sinu riistvara jaoks.

---

### 🔴 HttpResponseError: 500 – mudeli laadimine nurjus

**Veateade:**
```
HttpResponseError: 500 - Failed loading model
```

**Algpõhjus:** Mudelifail on rikutud või riistvaraga ühildumatu.

**Lahendused:**

#### Laadi mudel uuesti alla
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Kasuta teist varianti
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: moodulit ei leitud

**Veateade:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Algpõhjus:** Pakett foundry-local-sdk pole installitud.

**Lahendused:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Esimene päring on aeglane

**Sümptom:** Esimese päringu täitmine võtab üle 30 sekundi, järgnevad päringud on kiired.

**Algpõhjus:** See on tavapärane: teenus laadib mudeli esimese päringu korral mällu.

**Lahendused:**

#### Laadi mudelid eellaadimisega sisse
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Hoia teenus töös
```bash
# Start service manually and leave it running
foundry server start
```

---

## Seansi 04 konkreetsed probleemid

### Vale pordi konfiguratsioon

**Probleem:** Märkmik kasutab aegunud või valet lõpp-punkti.

**Lahendus:**

1. Kontrolli, millist lõpp-punkti Foundry Local kasutab:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Uuenda märkmiku lahtrit 10:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Taaskäivita kernel ja käivita lahtrid 6, 8, 10, 12, 16, 20 ja 22 uuesti

---

### Vale mudeli valik

**Probleem:** Märkmikus kuvatakse qwen2.5-1.5b asemel gpt-oss-20b või qwen2.5-7b

**Lahendus:**

1. Taaskäivita märkmiku kernel (see tühjendab vanade muutujate oleku)
2. Käivita lahter 10 uuesti (Määra mudelite aliased)
3. Käivita lahter 12 uuesti (Kuva konfiguratsioon)
4. **Kontrolli:** Lahtris 12 peaks olema näha `LLM Model: qwen2.5-1.5b`

---

### Diagnostikalahter nurjub

**Probleem:** Lahtris 16 kuvatakse „❌ Foundry Locali teenust ei leitud!"

**Lahendus:**

1. Kontrolli, kas teenus töötab:
```bash
foundry server status
```

2. Testi lõpp-punkti käsitsi:
```bash
curl http://localhost:<port>/v1/models
```

3. Kui curl töötab, kuid märkmik mitte:
   - Taaskäivita märkmiku kernel
   - Käivita lahtrid järjekorras uuesti: 6, 8, 10, 12, 14, 16

4. Kui curl nurjub:
   - Käivita teenus: `foundry server start`
   - Laadi mudelid: `foundry run phi-4-mini` ja `foundry run qwen2.5-1.5b`

---

### Eelkontroll nurjub

**Probleem:** Lahtris 20 kuvatakse ühenduse vigu, kuigi diagnostika läbis kontrolli

**Lahendus:**

1. Kontrolli, kas mudelid on laaditud:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Kui mudelid puuduvad:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Kui mudelid on laaditud, käivita lahter 20 uuesti

---

### Võrdlus nurjub väärtustega None

**Probleem:** Lahtri 22 käivitamine lõpeb, kuid latentsuse väärtus on None

**Lahendus:**

1. Kontrolli esmalt, kas eelkontroll õnnestus (lahtris 20)
2. Käivita lahter 22 uuesti – mudelid võivad vajada esimese päringu ajal soojenemist
3. Kontrolli, kas mõlemad mudelid on laaditud: `foundry model list`

---

## Seansi 05 konkreetsed probleemid

### Agent kasutab valet mudelit

**Probleem:** Agent ei kasuta eeldatud mudelit

**Lahendus:**

Kontrolli konfiguratsiooni:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Kui mudelid on valed, taaskäivita kernel.

---

### Mälukonteksti ületäitumine

**Probleem:** Agendi vastused muutuvad aja jooksul kehvemaks

**Lahendus:** See on juba automaatselt lahendatud – agendid hoiavad mälus ainult viimased 6 sõnumit.

---

## Seansi 06 konkreetsed probleemid

### Segadus CPU- ja GPU-mudelite vahel

**Probleem:** Vaikekonfiguratsiooni kasutamisel ilmnevad CUDA vead

**Lahendus:** Vaikekonfiguratsioon kasutab nüüd CPU-mudeleid. Kui näed CUDA vigu:

1. Kontrolli, kas kasutad CPU vaikekataloogi:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Taaskäivita kernel ja käivita kõik lahtrid uuesti

---

### Kavatsuse tuvastamine ei tööta

**Probleem:** Viibad suunatakse valedele mudelitele

**Lahendus:**

Testi kavatsuse tuvastamist:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Vajaduse korral muuda mustreid ja uuenda RULES-i.

---

## Riistvarapõhised probleemid

### NVIDIA GPU

**Kontrolli GPU olekut:**
```bash
nvidia-smi
```

**Levinud probleemid:**
- **Draiver on aegunud**: Uuenda NVIDIA draivereid
- **CUDA versioon ei ühti**: Installi Foundry Local uuesti
- **GPU mälu on killustunud**: Taaskäivita süsteem

### Qualcommi NPU

**Kontrolli NPU olekut:**
```bash
foundry device info
```

**Levinud probleemid:**
- **NPU draiverid pole installitud**: Installi Qualcommi NPU draiverid
- **NPU variant pole saadaval**: Kasuta CPU varianti
- **Windowsi versioon on liiga vana**: Uuenda uusimale Windows 11 versioonile

### Ainult CPU-ga süsteemid

**Soovitatavad mudelid:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Jõudluse näpunäited:**
- Kasuta kõige väiksemaid mudeleid
- Vähenda max_tokens
- Ole esimese päringu ajal kannatlikum

---

## Diagnostikakäsud

### Kontrolli kõike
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

### Pythonis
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

## Abi saamine

### 1. Kontrolli logisid
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHubi probleemid
- Otsi olemasolevaid probleeme: https://github.com/microsoft/Foundry-Local/issues
- Loo uus probleem, lisades:
  - Veateade (täistekstina)
  - Väljund käsust `foundry server status`
  - Väljund käsust `foundry --version`
  - GPU/NPU teave (nvidia-smi jne)
  - Probleemi taasesitamise sammud

### 3. Dokumentatsioon
- **Peamine hoidla**: https://github.com/microsoft/Foundry-Local
- **Pythoni SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI viitedokumentatsioon**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Tõrkeotsing**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Kiirparanduste kontrollnimekiri

Probleemide korral proovi järgmisi samme selles järjekorras:

- [ ] Kontrolli, kas teenus töötab: `foundry server status`
- [ ] Taaskäivita teenus: `foundry server stop && foundry server start`
- [ ] Kontrolli, kas mudel on olemas: `foundry model list | grep phi-4-mini`
- [ ] Laadi vajalikud mudelid: `foundry run phi-4-mini`
- [ ] Kontrolli GPU mälu: `nvidia-smi` (NVIDIA korral)
- [ ] Kasuta CPU-võimekusega baasmudeli aliast, näiteks `qwen3-0.6b`; lase kataloogil variant valida
- [ ] Taaskäivita märkmiku kernel
- [ ] Tühjenda märkmiku väljundid ja käivita kõik lahtrid uuesti
- [ ] Installi SDK uuesti: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Taaskäivita süsteem (viimase abinõuna)

---

## Ennetusnõuanded

### Head tavad

1. **Kontrolli alati kõigepealt teenust:**
   ```bash
   foundry server status
   ```

2. **Kasuta vaikimisi CPU variante:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Laadi mudelid enne märkmike käivitamist eellaadimisega sisse:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Hoia teenus töös:**
   - Ära peata ega/käivita teenust tarbetult
   - Jäta see seansside vahel taustal töötama

5. **Jälgi ressursse:**
   - Kontrolli GPU mälu enne käivitamist
   - Sulge mittevajalikud GPU-d kasutavad rakendused
   - Kasuta tegumihaldurit / nvidia-smi

6. **Uuenda regulaarselt:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Viimati uuendatud:** 8. oktoober 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->