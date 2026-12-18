# Workshop-anteckningsböcker – felsökningsguide

## Innehållsförteckning

- [Vanliga problem och lösningar](#common-issues-and-solutions)
- [Specifika problem i session 04](#session-04-specific-issues)
- [Specifika problem i session 05](#session-05-specific-issues)
- [Specifika problem i session 06](#session-06-specific-issues)
- [Maskinvaruspecifika problem](#hardware-specific-issues)
- [Diagnostikkommandon](#diagnostic-commands)
- [Få hjälp](#getting-help)

---

## Vanliga problem och lösningar

### 🔴 CUDA: slut på minne

**Felmeddelande:**
```
CUDA failure 2: out of memory
```

**Grundorsak:** GPU:n har inte tillräckligt med VRAM för att läsa in modellen.

**Lösningar:**

#### Alternativ 1: Använd CPU-varianter (Rekommenderas)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Alternativ 2: Använd mindre modeller på GPU:n
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Alternativ 3: Frigör GPU-minne
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Alternativ 4: Öka GPU-minnet (om möjligt)
- Stäng webbläsarflikar, videoredigerare och andra GPU-appar
- Minska Windows visuella effekter
- Använd den dedikerade GPU:n om du har både integrerad och dedikerad grafik

---

### 🔴 APIConnectionError: Anslutningsfel

**Felmeddelande:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Grundorsak:** Foundry Local-tjänsten körs inte eller går inte att nå.

**Lösningar:**

#### Steg 1: Kontrollera tjänstens status
```bash
foundry server status
```

#### Steg 2: Starta tjänsten om den har stoppats
```bash
foundry server start
```

#### Steg 3: Verifiera slutpunkten
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Steg 4: Läs in de modeller som krävs
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Steg 5: Starta om notebook-kärnan
När du har startat tjänsten och läst in modellerna startar du om notebook-kärnan och kör alla celler igen.

---

### 🔴 Modellen finns inte i katalogen

**Felmeddelande:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Grundorsak:** Modellen har inte hämtats eller lästs in i Foundry Local.

**Lösningar:**

#### Alternativ 1: Hämta och läs in modeller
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

#### Alternativ 2: Använd automatiskt val
Uppdatera CATALOG så att basmodellnamn används (utan `-cpu` suffix):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK väljer automatiskt den bästa varianten (CPU, GPU eller NPU) för din maskinvara.

---

### 🔴 HttpResponseError: 500 – Det gick inte att läsa in modellen

**Felmeddelande:**
```
HttpResponseError: 500 - Failed loading model
```

**Grundorsak:** Modellfilen är skadad eller inkompatibel med maskinvaran.

**Lösningar:**

#### Hämta modellen igen
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Använd en annan variant
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Ingen modul hittades

**Felmeddelande:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Grundorsak:** Paketet foundry-local-sdk är inte installerat.

**Lösningar:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🔴 Första begäran är långsam

**Symptom:** Den första kompletteringen tar över 30 sekunder, medan efterföljande begäranden går snabbt.

**Grundorsak:** Det här är normalt – tjänsten läser in modellen i minnet vid den första begäran.

**Lösningar:**

#### Förläs in modeller
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Låt tjänsten fortsätta köras
```bash
# Start service manually and leave it running
foundry server start
```

---

## Specifika problem i session 04

### Fel portkonfiguration

**Problem:** Notebooken använder en föråldrad eller felaktig slutpunkt.

**Lösning:**

1. Kontrollera vilken slutpunkt Foundry Local använder:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Uppdatera cell 10 i notebooken:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Starta om kärnan och kör cellerna 6, 8, 10, 12, 16, 20 och 22 igen

---

### Fel modell har valts

**Problem:** Notebooken visar gpt-oss-20b eller qwen2.5-7b i stället för qwen2.5-1.5b

**Lösning:**

1. Starta om notebook-kärnan (rensar gammalt variabeltillstånd)
2. Kör cell 10 igen (Ange modellalias)
3. Kör cell 12 igen (Visa konfigurationen)
4. **Verifiera:** Cell 12 ska visa `LLM Model: qwen2.5-1.5b`

---

### Diagnostikcellen misslyckas

**Problem:** Cell 16 visar "❌ Foundry Local-tjänsten hittades inte!"

**Lösning:**

1. Kontrollera att tjänsten körs:
```bash
foundry server status
```

2. Testa slutpunkten manuellt:
```bash
curl http://localhost:<port>/v1/models
```

3. Om curl fungerar men notebooken inte gör det:
   - Starta om notebook-kärnan
   - Kör cellerna i ordning igen: 6, 8, 10, 12, 14 och 16

4. Om curl inte fungerar:
   - Starta tjänsten: `foundry server start`
   - Läs in modellerna: `foundry run phi-4-mini` och `foundry run qwen2.5-1.5b`

---

### Förkontrollen misslyckas

**Problem:** Cell 20 visar anslutningsfel trots att diagnostiken lyckades

**Lösning:**

1. Kontrollera att modellerna har lästs in:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Om modeller saknas:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Kör cell 20 igen när modellerna har lästs in

---

### Jämförelsen misslyckas med värdena None

**Problem:** Cell 22 körs klart men visar latensen som None

**Lösning:**

1. Kontrollera först att förkontrollen har godkänts (Cell 20)
2. Kör cell 22 igen – modellerna kan behöva värmas upp vid den första begäran
3. Kontrollera att båda modellerna har lästs in: `foundry model list`

---

## Specifika problem i session 05

### Agenten använder fel modell

**Problem:** Agenten använder inte den förväntade modellen

**Lösning:**

Verifiera konfigurationen:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Starta om kärnan om modellerna är felaktiga.

---

### Minneskontexten svämmar över

**Problem:** Agentens svar blir sämre med tiden

**Lösning:** Det hanteras redan automatiskt – agenterna behåller bara de 6 senaste meddelandena i minnet.

---

## Specifika problem i session 06

### Förväxling mellan CPU- och GPU-modeller

**Problem:** CUDA-fel uppstår med standardkonfigurationen

**Lösning:** Standardkonfigurationen använder nu CPU-modeller. Om du ser CUDA-fel:

1. Kontrollera att du använder standardkatalogen för CPU:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Starta om kärnan och kör alla celler igen

---

### Avsiktsidentifieringen fungerar inte

**Problem:** Frågor dirigeras till fel modeller

**Lösning:**

Testa avsiktsidentifieringen:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Uppdatera RULES om mönstren behöver justeras.

---

## Maskinvaruspecifika problem

### NVIDIA-GPU

**Kontrollera GPU-status:**
```bash
nvidia-smi
```

**Vanliga problem:**
- **Föråldrad drivrutin**: Uppdatera NVIDIA-drivrutinerna
- **Fel CUDA-version**: Installera om Foundry Local
- **GPU-minnet är fragmenterat**: Starta om systemet

### Qualcomm-NPU

**Kontrollera NPU-status:**
```bash
foundry device info
```

**Vanliga problem:**
- **NPU-drivrutinerna är inte installerade**: Installera Qualcomm NPU-drivrutinerna
- **NPU-varianten är inte tillgänglig**: Använd CPU-varianten
- **Windows-versionen är för gammal**: Uppdatera till den senaste versionen av Windows 11

### System med enbart CPU

**Rekommenderade modeller:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Prestandatips:**
- Använd de minsta modellerna
- Minska max_tokens
- Ha större tålamod vid den första begäran

---

## Diagnostikkommandon

### Kontrollera allt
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

### I Python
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

## Få hjälp

### 1. Kontrollera loggarna
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub-ärenden
- Sök efter befintliga ärenden: https://github.com/microsoft/Foundry-Local/issues
- Skapa ett nytt ärende med:
  - Felmeddelandet (hela texten)
  - Utdata från `foundry server status`
  - Utdata från `foundry --version`
  - GPU-/NPU-information (nvidia-smi med mera.)
  - Steg för att återskapa problemet

### 3. Dokumentation
- **Huvudlagringsplats**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-referens**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Felsökning**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Checklista med snabba lösningar

När något går fel kan du prova följande i den här ordningen:

- [ ] Kontrollera att tjänsten körs: `foundry server status`
- [ ] Starta om tjänsten: `foundry server stop && foundry server start`
- [ ] Verifiera att modellen finns: `foundry model list | grep phi-4-mini`
- [ ] Läs in modellerna som krävs: `foundry run phi-4-mini`
- [ ] Kontrollera GPU-minnet: `nvidia-smi` (om du använder NVIDIA)
- [ ] Använd ett CPU-kompatibelt basalias, till exempel `qwen3-0.6b`; låt katalogen välja varianten
- [ ] Starta om notebook-kärnan
- [ ] Rensa utdata från notebooken och kör alla celler igen
- [ ] Installera om SDK:t: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Starta om systemet (sista utvägen)

---

## Tips för att förebygga problem

### Bästa praxis

1. **Kontrollera alltid tjänsten först:**
   ```bash
   foundry server status
   ```

2. **Använd CPU-varianter som standard:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Läs in modeller innan du kör notebook-filer:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Låt tjänsten fortsätta köras:**
   - Stoppa inte/och starta tjänsten i onödan
   - Låt den köras i bakgrunden mellan sessionerna

5. **Övervaka resurserna:**
   - Kontrollera GPU-minnet innan du kör
   - Stäng onödiga GPU-program
   - Använd Aktivitetshanteraren / nvidia-smi

6. **Uppdatera regelbundet:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Senast uppdaterad:** 8 oktober 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->