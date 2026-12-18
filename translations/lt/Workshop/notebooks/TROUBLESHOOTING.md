# Workshop užrašinės – trikčių šalinimo vadovas

## Turinys

- [Dažniausios problemos ir sprendimai](#common-issues-and-solutions)
- [4 sesijos specifinės problemos](#session-04-specific-issues)
- [5 sesijos specifinės problemos](#session-05-specific-issues)
- [6 sesijos specifinės problemos](#session-06-specific-issues)
- [Su aparatine įranga susijusios problemos](#hardware-specific-issues)
- [Diagnostikos komandos](#diagnostic-commands)
- [Kur kreiptis pagalbos](#getting-help)

---

## Dažniausios problemos ir sprendimai

### 🔴 CUDA atminties nepakanka

**Klaidos pranešimas:**
```
CUDA failure 2: out of memory
```

**Pagrindinė priežastis:** GPU nepakanka VRAM modeliui įkelti.

**Sprendimai:**

#### 1 parinktis: naudokite CPU variantus (Rekomenduojama)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### 2 parinktis: naudokite mažesnius modelius GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### 3 parinktis: išvalykite GPU atmintį
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### 4 parinktis: padidinkite GPU atmintį (jei įmanoma)
- Uždarykite naršyklės skirtukus, vaizdo įrašų redagavimo programas ir kitas GPU naudojančias programas
- Sumažinkite „Windows“ vaizdo efektus
- Jei turite integruotą ir atskirą GPU, naudokite atskirą

---

### 🔴 APIConnectionError: ryšio klaida

**Klaidos pranešimas:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Pagrindinė priežastis:** Foundry Local tarnyba neveikia arba yra nepasiekiama.

**Sprendimai:**

#### 1 veiksmas: patikrinkite tarnybos būseną
```bash
foundry server status
```

#### 2 veiksmas: paleiskite sustabdytą tarnybą
```bash
foundry server start
```

#### 3 veiksmas: patikrinkite galinį punktą
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### 4 veiksmas: įkelkite reikiamus modelius
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 5 veiksmas: iš naujo paleiskite užrašinės branduolį
Paleidę tarnybą ir įkėlę modelius, iš naujo paleiskite užrašinės branduolį ir vėl vykdykite visus langelius.

---

### 🔴 Kataloge nerastas modelis

**Klaidos pranešimas:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Pagrindinė priežastis:** Modelis nėra atsisiųstas arba įkeltas į Foundry Local.

**Sprendimai:**

#### 1 parinktis: atsisiųskite ir įkelkite modelius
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

#### 2 parinktis: naudokite automatinio parinkimo režimą
Atnaujinkite CATALOG, kad būtų naudojami bazinių modelių pavadinimai (be `-cpu` priesagos):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK automatiškai parinks tinkamiausią variantą (CPU, GPU arba NPU) jūsų aparatinei įrangai.

---

### 🔴 HttpResponseError: 500 – nepavyko įkelti modelio

**Klaidos pranešimas:**
```
HttpResponseError: 500 - Failed loading model
```

**Pagrindinė priežastis:** Modelio failas sugadintas arba nesuderinamas su aparatine įranga.

**Sprendimai:**

#### Atsisiųskite modelį iš naujo
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Naudokite kitą variantą
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: nerastas modulis

**Klaidos pranešimas:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Pagrindinė priežastis:** Nepa įdiegtas paketas foundry-local-sdk.

**Sprendimai:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Lėta pirmoji užklausa

**Požymis:** Pirmasis atsakymas sugeneruojamas per 30 ar daugiau sekundžių, o kitos užklausos apdorojamos greitai.

**Pagrindinė priežastis:** Tai įprasta – pirmą kartą gavusi užklausą tarnyba įkelia modelį į atmintį.

**Sprendimai:**

#### Iš anksto įkelkite modelius
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Palikite tarnybą veikiančią
```bash
# Start service manually and leave it running
foundry server start
```

---

## 4 sesijos specifinės problemos

### Netinkama prievado konfigūracija

**Problema:** Užrašinėje naudojamas pasenęs arba neteisingas galinis punktas.

**Sprendimas:**

1. Patikrinkite, kurį galinį punktą naudoja Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Atnaujinkite 10 langelį užrašinėje:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Iš naujo paleiskite branduolį ir pakartotinai vykdykite 6, 8, 10, 12, 16, 20 ir 22 langelius

---

### Pasirinktas netinkamas modelis

**Problema:** Užrašinėje vietoj qwen2.5-1.5b rodomas gpt-oss-20b arba qwen2.5-7b

**Sprendimas:**

1. Iš naujo paleiskite užrašinės branduolį (taip išvaloma sena kintamųjų būsena)
2. Pakartotinai vykdykite 10 langelį (Nustatykite modelių pseudonimus)
3. Pakartotinai vykdykite 12 langelį (Rodyti konfigūraciją)
4. **Patikrinkite:** 12 langelyje turėtų būti rodoma `LLM Model: qwen2.5-1.5b`

---

### Diagnostikos langelio vykdymas nepavyksta

**Problema:** 16 langelyje rodoma „❌ Foundry Local tarnyba nerasta!"

**Sprendimas:**

1. Patikrinkite, ar tarnyba veikia:
```bash
foundry server status
```

2. Patikrinkite galinį punktą rankiniu būdu:
```bash
curl http://localhost:<port>/v1/models
```

3. Jei curl veikia, o užrašinė – ne:
   - Iš naujo paleiskite užrašinės branduolį
   - Pakartotinai vykdykite langelius iš eilės: 6, 8, 10, 12, 14, 16

4. Jei curl neveikia:
   - Paleiskite tarnybą: `foundry server start`
   - Įkelkite modelius: `foundry run phi-4-mini` ir `foundry run qwen2.5-1.5b`

---

### Nepavyksta atlikti pirminės patikros

**Problema:** 20 langelyje rodomos ryšio klaidos, nors diagnostika buvo sėkminga

**Sprendimas:**

1. Patikrinkite, ar modeliai įkelti:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Jei trūksta modelių:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Įkėlę modelius, pakartotinai vykdykite 20 langelį

---

### Palyginti nepavyksta, rodomos None reikšmės

**Problema:** 22 langelio vykdymas baigtas, tačiau delsa rodoma kaip None

**Sprendimas:**

1. Pirmiausia patikrinkite, ar pirminė patikra buvo sėkminga (20 langelis)
2. Pakartotinai vykdykite 22 langelį – pirmą kartą pateikus užklausą modeliams gali reikėti įšilti
3. Patikrinkite, ar įkelti abu modeliai: `foundry model list`

---

## 5 sesijos specifinės problemos

### Agentas naudoja netinkamą modelį

**Problema:** Agentas naudoja ne tą modelį, kurio tikimasi

**Sprendimas:**

Patikrinkite konfigūraciją:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Jei modeliai neteisingi, iš naujo paleiskite branduolį.

---

### Viršyta atminties konteksto talpa

**Problema:** Laikui bėgant agento atsakymai prastėja

**Sprendimas:** Tai jau tvarkoma automatiškai – agentai atmintyje išsaugo tik paskutines 6 žinutes.

---

## 6 sesijos specifinės problemos

### Painiojami CPU ir GPU modeliai

**Problema:** Naudojant numatytąją konfigūraciją gaunamos CUDA klaidos

**Sprendimas:** Numatytojoje konfigūracijoje dabar naudojami CPU modeliai. Jei matote CUDA klaidų:

1. Patikrinkite, ar naudojate numatytąjį CPU katalogą:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Iš naujo paleiskite branduolį ir pakartotinai vykdykite visus langelius

---

### Neveikia ketinimų aptikimas

**Problema:** Raginimai nukreipiami netinkamiems modeliams

**Sprendimas:**

Patikrinkite ketinimų aptikimą:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Jei reikia pakoreguoti šablonus, atnaujinkite RULES.

---

## Su aparatine įranga susijusios problemos

### NVIDIA GPU

**Patikrinkite GPU būseną:**
```bash
nvidia-smi
```

**Dažniausios problemos:**
- **Pasenusi tvarkyklė**: Atnaujinkite NVIDIA tvarkykles
- **CUDA versijų nesuderinamumas**: Iš naujo įdiekite Foundry Local
- **GPU atmintis suskaidyta**: Paleiskite sistemą iš naujo

### Qualcomm NPU

**Patikrinkite NPU būseną:**
```bash
foundry device info
```

**Dažniausios problemos:**
- **Neįdiegtos NPU tvarkyklės**: Įdiekite Qualcomm NPU tvarkykles
- **NPU variantas nepasiekiamas**: Naudokite CPU variantą
- **Per sena „Windows“ versija**: Atnaujinkite į naujausią „Windows 11“ versiją

### Tik CPU turinčios sistemos

**Rekomenduojami modeliai:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Našumo patarimai:**
- Naudokite mažiausius modelius
- Sumažinkite max_tokens
- Pirmajai užklausai skirkite daugiau laiko

---

## Diagnostikos komandos

### Viską patikrinkite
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

### Python aplinkoje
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

## Kur kreiptis pagalbos

### 1. Patikrinkite žurnalus
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. „GitHub“ problemos
- Ieškokite esamų problemų: https://github.com/microsoft/Foundry-Local/issues
- Pateikite naują problemą, nurodydami:
  - Klaidos pranešimą (visą tekstą)
  - Komandos `foundry server status`
  - Komandos `foundry --version`
  - GPU/NPU informaciją (nvidia-smi ir kt.)
  - Veiksmus, kuriais galima atkurti problemą

### 3. Dokumentacija
- **Pagrindinė saugykla**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI nuoroda**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Trikčių šalinimas**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Greitųjų pataisų kontrolinis sąrašas

Jei iškyla problemų, bandykite šiuos veiksmus iš eilės:

- [ ] Patikrinkite, ar tarnyba veikia: `foundry server status`
- [ ] Paleiskite tarnybą iš naujo: `foundry server stop && foundry server start`
- [ ] Patikrinkite, ar modelis yra: `foundry model list | grep phi-4-mini`
- [ ] Įkelkite reikiamus modelius: `foundry run phi-4-mini`
- [ ] Patikrinkite GPU atmintį: `nvidia-smi` (jei naudojate NVIDIA)
- [ ] Naudokite bazinį pseudonimą, suderinamą su CPU, pvz., `qwen3-0.6b`; leiskite katalogui parinkti variantą
- [ ] Iš naujo paleiskite užrašinės branduolį
- [ ] Išvalykite užrašinės išvestis ir pakartotinai vykdykite visus langelius
- [ ] Iš naujo įdiekite SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Paleiskite sistemą iš naujo (kraštutinė priemonė)

---

## Prevencijos patarimai

### Geriausia praktika

1. **Visada pirmiausia patikrinkite tarnybą:**
   ```bash
   foundry server status
   ```

2. **Pagal numatytuosius nustatymus naudokite CPU variantus:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Prieš paleisdami užrašines iš anksto įkelkite modelius:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Palikite tarnybą veikiančią:**
   - Be reikalo nestabdykite/ir nepaleiskite tarnybos
   - Tarp sesijų palikite ją veikti fone

5. **Stebėkite išteklius:**
   - Prieš vykdydami patikrinkite GPU atmintį
   - Uždarykite nereikalingas GPU naudojančias programas
   - Naudokite Task Manager / nvidia-smi

6. **Reguliariai atnaujinkite:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Paskutinį kartą atnaujinta:** 2025 m. spalio 8 d.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->