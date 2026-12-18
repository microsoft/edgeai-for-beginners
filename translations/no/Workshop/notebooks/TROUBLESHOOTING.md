# Workshop-notatbøker – feilsøkingsveiledning

## Innholdsfortegnelse

- [Vanlige problemer og løsninger](#common-issues-and-solutions)
- [Problemer som er spesifikke for økt 04](#session-04-specific-issues)
- [Problemer som er spesifikke for økt 05](#session-05-specific-issues)
- [Problemer som er spesifikke for økt 06](#session-06-specific-issues)
- [Maskinvarespesifikke problemer](#hardware-specific-issues)
- [Diagnosekommandoer](#diagnostic-commands)
- [Få hjelp](#getting-help)

---

## Vanlige problemer og løsninger

### 🔴 Ikke nok CUDA-minne

**Feilmelding:**
```
CUDA failure 2: out of memory
```

**Årsak:** GPU-en har ikke nok VRAM til å laste inn modellen.

**Løsninger:**

#### Alternativ 1: Bruk CPU-varianter (Anbefalt)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Alternativ 2: Bruk mindre modeller på GPU-en
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Alternativ 3: Frigjør GPU-minne
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Alternativ 4: Øk GPU-minnet (hvis mulig)
- Lukk nettleserfaner, videoredigeringsprogrammer eller andre GPU-apper
- Reduser Windows' visuelle effekter
- Bruk dedikert GPU hvis du har både integrert og dedikert grafikk

---

### 🔴 APIConnectionError: Tilkoblingsfeil

**Feilmelding:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Årsak:** Foundry Local-tjenesten kjører ikke eller er ikke tilgjengelig.

**Løsninger:**

#### Trinn 1: Kontroller tjenestestatus
```bash
foundry server status
```

#### Trinn 2: Start tjenesten hvis den er stoppet
```bash
foundry server start
```

#### Trinn 3: Kontroller endepunktet
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Trinn 4: Last inn nødvendige modeller
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Trinn 5: Start notatbokkjernen på nytt
Når tjenesten er startet og modellene er lastet inn, starter du notatbokkjernen på nytt og kjører alle cellene på nytt.

---

### 🔴 Modellen finnes ikke i katalogen

**Feilmelding:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Årsak:** Modellen er ikke lastet ned eller lastet inn i Foundry Local.

**Løsninger:**

#### Alternativ 1: Last ned og last inn modeller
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

#### Alternativ 2: Bruk automatisk valgmodus
Oppdater CATALOG slik at den bruker basismodellnavn (uten `-cpu` suffiks):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK velger automatisk den beste varianten (CPU, GPU eller NPU) for maskinvaren din.

---

### 🔴 HttpResponseError: 500 – Kunne ikke laste inn modellen

**Feilmelding:**
```
HttpResponseError: 500 - Failed loading model
```

**Årsak:** Modellfilen er skadet eller inkompatibel med maskinvaren.

**Løsninger:**

#### Last ned modellen på nytt
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Bruk en annen variant
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Ingen modul funnet

**Feilmelding:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Årsak:** Pakken foundry-local-sdk er ikke installert.

**Løsninger:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Treg første forespørsel

**Symptom:** Den første fullføringen tar over 30 sekunder, mens påfølgende forespørsler går raskt.

**Årsak:** Dette er normal oppførsel – tjenesten laster modellen inn i minnet ved den første forespørselen.

**Løsninger:**

#### Last inn modeller på forhånd
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### La tjenesten fortsette å kjøre
```bash
# Start service manually and leave it running
foundry server start
```

---

## Problemer som er spesifikke for økt 04

### Feil portkonfigurasjon

**Problem:** Notatboken bruker et utdatert eller feil endepunkt.

**Løsning:**

1. Kontroller hvilket endepunkt Foundry Local bruker:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Oppdater celle 10 i notatboken:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Start kjernen på nytt, og kjør cellene 6, 8, 10, 12, 16, 20 og 22 på nytt

---

### Feil modell valgt

**Problem:** Notatboken viser gpt-oss-20b eller qwen2.5-7b i stedet for qwen2.5-1.5b

**Løsning:**

1. Start notatbokkjernen på nytt (fjerner gammel variabeltilstand)
2. Kjør celle 10 på nytt (Angi modellaliaser)
3. Kjør celle 12 på nytt (Vis konfigurasjonen)
4. **Kontroller:** Celle 12 skal vise `LLM Model: qwen2.5-1.5b`

---

### Diagnosecellen mislykkes

**Problem:** Celle 16 viser «❌ Foundry Local service not found!"

**Løsning:**

1. Kontroller at tjenesten kjører:
```bash
foundry server status
```

2. Test endepunktet manuelt:
```bash
curl http://localhost:<port>/v1/models
```

3. Hvis curl fungerer, men ikke notatboken:
   - Start notatbokkjernen på nytt
   - Kjør cellene i rekkefølge på nytt: 6, 8, 10, 12, 14, 16

4. Hvis curl mislykkes:
   - Start tjenesten: `foundry server start`
   - Last inn modeller: `foundry run phi-4-mini` og `foundry run qwen2.5-1.5b`

---

### Kontrollen før kjøring mislykkes

**Problem:** Celle 20 viser tilkoblingsfeil selv om diagnosen var vellykket

**Løsning:**

1. Kontroller at modellene er lastet inn:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Hvis modeller mangler:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Kjør celle 20 på nytt etter at modellene er lastet inn

---

### Sammenligningen mislykkes med None-verdier

**Problem:** Celle 22 fullføres, men viser ventetid som None

**Løsning:**

1. Kontroller først at kontrollen før kjøring ble bestått (Celle 20)
2. Kjør celle 22 på nytt – modellene må kanskje varmes opp ved første forespørsel
3. Kontroller at begge modellene er lastet inn: `foundry model list`

---

## Problemer som er spesifikke for økt 05

### Agenten bruker feil modell

**Problem:** Agenten bruker ikke forventet modell

**Løsning:**

Kontroller konfigurasjonen:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Start kjernen på nytt hvis modellene er feil.

---

### Overflyt i minnekonteksten

**Problem:** Agentens svar blir dårligere over tid

**Løsning:** Dette håndteres allerede automatisk – agentene beholder bare de siste 6 meldingene i minnet.

---

## Problemer som er spesifikke for økt 06

### Forvirring mellom CPU- og GPU-modeller

**Problem:** CUDA-feil oppstår når standardkonfigurasjonen brukes

**Løsning:** Standardkonfigurasjonen bruker nå CPU-modeller. Hvis du ser CUDA-feil:

1. Kontroller at du bruker standard CPU-katalogen:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Start kjernen på nytt, og kjør alle cellene på nytt

---

### Gjenkjenning av hensikt fungerer ikke

**Problem:** Forespørsler sendes til feil modeller

**Løsning:**

Test gjenkjenning av hensikt:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Oppdater RULES hvis mønstrene må justeres.

---

## Maskinvarespesifikke problemer

### NVIDIA-GPU

**Kontroller GPU-status:**
```bash
nvidia-smi
```

**Vanlige problemer:**
- **Utdatert driver**: Oppdater NVIDIA-driverne
- **Feil CUDA-versjon**: Installer Foundry Local på nytt
- **GPU-minnet er fragmentert**: Start systemet på nytt

### Qualcomm-NPU

**Kontroller NPU-status:**
```bash
foundry device info
```

**Vanlige problemer:**
- **NPU-drivere er ikke installert**: Installer Qualcomm NPU-drivere
- **NPU-variant er ikke tilgjengelig**: Bruk CPU-varianten
- **Windows-versjonen er for gammel**: Oppdater til nyeste Windows 11

### Systemer med bare CPU

**Anbefalte modeller:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Ytelsestips:**
- Bruk de minste modellene
- Reduser max_tokens
- Vær mer tålmodig ved den første forespørselen

---

## Diagnosekommandoer

### Kontroller alt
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

## Få hjelp

### 1. Kontroller logger
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub-problemer
- Søk etter eksisterende problemer: https://github.com/microsoft/Foundry-Local/issues
- Opprett et nytt problem med:
  - Feilmelding (hele teksten)
  - Utdata fra `foundry server status`
  - Utdata fra `foundry --version`
  - GPU-/NPU-informasjon (nvidia-smi osv.)
  - Trinn for å gjenskape problemet

### 3. Dokumentasjon
- **Hovedlager**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-referanse**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Feilsøking**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Sjekkliste for raske løsninger

Når noe går galt, kan du prøve dette i rekkefølge:

- [ ] Kontroller at tjenesten kjører: `foundry server status`
- [ ] Start tjenesten på nytt: `foundry server stop && foundry server start`
- [ ] Kontroller at modellen finnes: `foundry model list | grep phi-4-mini`
- [ ] Last inn nødvendige modeller: `foundry run phi-4-mini`
- [ ] Kontroller GPU-minnet: `nvidia-smi` (hvis du bruker NVIDIA)
- [ ] Bruk et basealias som støtter CPU, for eksempel `qwen3-0.6b`; la katalogen velge varianten
- [ ] Start notatbokkjernen på nytt
- [ ] Tøm utdataene fra notatboken, og kjør alle cellene på nytt
- [ ] Installer SDK-en på nytt: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Start systemet på nytt (siste utvei)

---

## Tips for å forebygge problemer

### Beste praksis

1. **Kontroller alltid tjenesten først:**
   ```bash
   foundry server status
   ```

2. **Bruk CPU-varianter som standard:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Last inn modeller på forhånd før du kjører notatbøker:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **La tjenesten fortsette å kjøre:**
   - Ikke stopp/og start tjenesten unødvendig
   - La den kjøre i bakgrunnen mellom øktene

5. **Overvåk ressursbruken:**
   - Kontroller GPU-minnet før kjøring
   - Lukk unødvendige GPU-apper
   - Bruk Oppgavebehandling / nvidia-smi

6. **Oppdater regelmessig:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Sist oppdatert:** 8. oktober 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->