# Workshop-notesbøger – fejlfindingsvejledning

## Indholdsfortegnelse

- [Almindelige problemer og løsninger](#common-issues-and-solutions)
- [Problemer specifikke for session 04](#session-04-specific-issues)
- [Problemer specifikke for session 05](#session-05-specific-issues)
- [Problemer specifikke for session 06](#session-06-specific-issues)
- [Hardware-specifikke problemer](#hardware-specific-issues)
- [Diagnostiske kommandoer](#diagnostic-commands)
- [Få hjælp](#getting-help)

---

## Almindelige problemer og løsninger

### 🔴 CUDA: Ikke nok hukommelse

**Fejlmeddelelse:**
```
CUDA failure 2: out of memory
```

**Grundårsag:** GPU'en har ikke nok VRAM til at indlæse modellen.

**Løsninger:**

#### Mulighed 1: Brug CPU-varianter (Anbefales)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Mulighed 2: Brug mindre modeller på GPU'en
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Mulighed 3: Frigør GPU-hukommelse
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Mulighed 4: Øg GPU-hukommelsen (hvis muligt)
- Luk browserfaner, videoredigeringsprogrammer eller andre GPU-apps
- Reducer Windows' visuelle effekter
- Brug det dedikerede grafikkort, hvis du har både et integreret og et dedikeret

---

### 🔴 APIConnectionError: Forbindelsesfejl

**Fejlmeddelelse:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Grundårsag:** Foundry Local-tjenesten kører ikke eller er ikke tilgængelig.

**Løsninger:**

#### Trin 1: Kontrollér tjenestens status
```bash
foundry server status
```

#### Trin 2: Start tjenesten, hvis den er stoppet
```bash
foundry server start
```

#### Trin 3: Kontrollér slutpunktet
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Trin 4: Indlæs de nødvendige modeller
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Trin 5: Genstart notebook-kernen
Når tjenesten er startet, og modellerne er indlæst, skal du genstarte notebook-kernen og køre alle celler igen.

---

### 🔴 Modellen blev ikke fundet i kataloget

**Fejlmeddelelse:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Grundårsag:** Modellen er ikke downloadet eller indlæst i Foundry Local.

**Løsninger:**

#### Mulighed 1: Download og indlæs modeller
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

#### Mulighed 2: Brug automatisk valg
Opdater din CATALOG til at bruge basismodellernes navne (uden `-cpu` suffiks):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK vælger automatisk den bedste variant (CPU, GPU eller NPU) til din hardware.

---

### 🔴 HttpResponseError: 500 – Kunne ikke indlæse modellen

**Fejlmeddelelse:**
```
HttpResponseError: 500 - Failed loading model
```

**Grundårsag:** Model­filen er beskadiget eller inkompatibel med hardwaren.

**Løsninger:**

#### Download modellen igen
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Brug en anden variant
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Intet modul fundet

**Fejlmeddelelse:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Grundårsag:** Pakken foundry-local-sdk er ikke installeret.

**Løsninger:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🔴 Langsom første anmodning

**Symptom:** Den første fuldførelse tager mere end 30 sekunder; efterfølgende anmodninger er hurtige.

**Grundårsag:** Dette er normal adfærd – tjenesten indlæser modellen i hukommelsen ved den første anmodning.

**Løsninger:**

#### Forudindlæs modeller
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Lad tjenesten køre
```bash
# Start service manually and leave it running
foundry server start
```

---

## Problemer specifikke for session 04

### Forkert portkonfiguration

**Problem:** Notebooken bruger et forældet eller forkert slutpunkt.

**Løsning:**

1. Kontrollér, hvilket slutpunkt Foundry Local bruger:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Opdater celle 10 i notebooken:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Genstart kernen, og kør cellerne 6, 8, 10, 12, 16, 20 og 22 igen

---

### Forkert modelvalg

**Problem:** Notebooken viser gpt-oss-20b eller qwen2.5-7b i stedet for qwen2.5-1.5b

**Løsning:**

1. Genstart notebook-kernen (rydder den gamle variabeltilstand)
2. Kør celle 10 igen (Angiv modelaliaser)
3. Kør celle 12 igen (Vis konfiguration)
4. **Bekræft:** Celle 12 bør vise `LLM Model: qwen2.5-1.5b`

---

### Den diagnostiske celle fejler

**Problem:** Celle 16 viser "❌ Foundry Local service not found!"

**Løsning:**

1. Kontrollér, at tjenesten kører:
```bash
foundry server status
```

2. Test slutpunktet manuelt:
```bash
curl http://localhost:<port>/v1/models
```

3. Hvis curl virker, men notebooken ikke gør:
   - Genstart notebook-kernen
   - Kør cellerne i rækkefølge igen: 6, 8, 10, 12, 14, 16

4. Hvis curl fejler:
   - Start tjenesten: `foundry server start`
   - Indlæs modellerne: `foundry run phi-4-mini` og `foundry run qwen2.5-1.5b`

---

### Kontrollen før kørsel fejler

**Problem:** Celle 20 viser forbindelsesfejl, selvom diagnosticeringen lykkedes

**Løsning:**

1. Kontrollér, at modellerne er indlæst:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Hvis der mangler modeller:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Kør celle 20 igen, når modellerne er indlæst

---

### Sammenligningen fejler med værdierne None

**Problem:** Celle 22 fuldføres, men viser latenstiden som None

**Løsning:**

1. Kontrollér først, at kontrollen før kørsel lykkedes (Celle 20)
2. Kør celle 22 igen – modellerne skal muligvis varmes op ved den første anmodning
3. Kontrollér, at begge modeller er indlæst: `foundry model list`

---

## Problemer specifikke for session 05

### Agenten bruger den forkerte model

**Problem:** Agenten bruger ikke den forventede model

**Løsning:**

Kontrollér konfigurationen:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Genstart kernen, hvis modellerne er forkerte.

---

### Overløb af hukommelseskontekst

**Problem:** Agentens svar bliver dårligere med tiden

**Løsning:** Dette håndteres allerede automatisk – agenterne beholder kun de seneste 6 beskeder i hukommelsen.

---

## Problemer specifikke for session 06

### Forveksling af CPU- og GPU-modeller

**Problem:** Der opstår CUDA-fejl, når standardkonfigurationen bruges

**Løsning:** Standardkonfigurationen bruger nu CPU-modeller. Hvis du ser CUDA-fejl:

1. Kontrollér, at du bruger standard-CPU-kataloget:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Genstart kernen, og kør alle celler igen

---

### Registrering af hensigt virker ikke

**Problem:** Forespørgsler sendes til de forkerte modeller

**Løsning:**

Test registrering af hensigt:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Opdater RULES, hvis mønstrene skal justeres.

---

## Hardware-specifikke problemer

### NVIDIA-GPU

**Kontrollér GPU-status:**
```bash
nvidia-smi
```

**Almindelige problemer:**
- **Forældet driver**: Opdater NVIDIA-driverne
- **Uoverensstemmelse i CUDA-version**: Geninstaller Foundry Local
- **GPU-hukommelsen er fragmenteret**: Genstart systemet

### Qualcomm-NPU

**Kontrollér NPU-status:**
```bash
foundry device info
```

**Almindelige problemer:**
- **NPU-drivere er ikke installeret**: Installer Qualcomm-NPU-drivere
- **NPU-variant er ikke tilgængelig**: Brug CPU-varianten
- **Windows-versionen er for gammel**: Opdater til den nyeste Windows 11

### Systemer med kun CPU

**Anbefalede modeller:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Tip til ydeevne:**
- Brug de mindste modeller
- Reducer max_tokens
- Vær mere tålmodig ved den første anmodning

---

## Diagnostiske kommandoer

### Kontrollér alt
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

## Få hjælp

### 1. Kontrollér logfiler
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub Issues
- Søg efter eksisterende problemer: https://github.com/microsoft/Foundry-Local/issues
- Opret et nyt problem med:
  - Fejlmeddelelse (fuld tekst)
  - Output fra `foundry server status`
  - Output fra `foundry --version`
  - GPU-/NPU-oplysninger (nvidia-smi osv.)
  - Trin til at genskabe problemet

### 3. Dokumentation
- **Hovedlager**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-reference**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Fejlfinding**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Tjekliste med hurtige løsninger

Når noget går galt, kan du prøve følgende i rækkefølge:

- [ ] Kontrollér, at tjenesten kører: `foundry server status`
- [ ] Genstart tjenesten: `foundry server stop && foundry server start`
- [ ] Kontrollér, at modellen findes: `foundry model list | grep phi-4-mini`
- [ ] Indlæs de nødvendige modeller: `foundry run phi-4-mini`
- [ ] Kontrollér GPU-hukommelsen: `nvidia-smi` (hvis du bruger NVIDIA)
- [ ] Brug et CPU-kompatibelt basisalias, f.eks. `qwen3-0.6b`; lad kataloget vælge varianten
- [ ] Genstart notebook-kernen
- [ ] Ryd notebook-output, og kør alle celler igen
- [ ] Geninstaller SDK'et: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Genstart systemet (sidste udvej)

---

## Tips til forebyggelse

### Bedste praksis

1. **Kontrollér altid tjenesten først:**
   ```bash
   foundry server status
   ```

2. **Brug CPU-varianter som standard:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Forudindlæs modeller, før du kører notebooks:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Lad tjenesten køre:**
   - Undlad at stoppe/og starte tjenesten unødigt
   - Lad den køre i baggrunden mellem sessioner

5. **Overvåg ressourcerne:**
   - Kontrollér GPU-hukommelsen før kørsel
   - Luk unødvendige GPU-programmer
   - Brug Jobliste / nvidia-smi

6. **Opdater regelmæssigt:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Sidst opdateret:** 8. oktober 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->