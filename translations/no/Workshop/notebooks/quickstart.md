# Workshop-notatbøker – hurtigstartveiledning

## Innholdsfortegnelse

- [Forutsetninger](#prerequisites)
- [Første oppsett](#initial-setup)
- [Økt 04: Sammenligning av modeller](#session-04-model-comparison)
- [Økt 05: Orkestrering med flere agenter](#session-05-multi-agent-orchestrator)
- [Økt 06: Intensjonsbasert ruting av modeller](#session-06-intent-based-model-routing)
- [Miljøvariabler](#environment-variables)
- [Vanlige kommandoer](#common-commands)

---

## Forutsetninger

### 1. Installer Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Bekreft installasjonen:**
```bash
foundry --version
```

### 2. Installer Python-avhengigheter

```bash
cd Workshop
pip install -r requirements.txt
```

Eller installer dem enkeltvis:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Første oppsett

### Start Foundry Local-tjenesten

**Kreves før du kjører en notatbok:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Forventet resultat:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Last ned og last inn modeller

Notatbøkene bruker disse modellene som standard:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### Bekreft oppsettet

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Økt 04: Sammenligning av modeller

### Formål
Sammenlign ytelsen mellom små språkmodeller (SLM) og store språkmodeller (LLM).

### Hurtigoppsett

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Kjøre notatboken

1. **Åpne** `session04_model_compare.ipynb` i VS Code eller Jupyter
2. **Start kjernen på nytt** (Kjerne → Start kjernen på nytt)
3. **Kjør alle cellene** i rekkefølge

### Viktige konfigurasjonsinnstillinger

**Standardmodeller:**
- **SLM:** `phi-4-mini` (~4 GB RAM, raskere)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, minneoptimalisert)

**Miljøvariabler (valgfritt):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Forventet resultat

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### Tilpasning

**Bruk andre modeller:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Egendefinert ledetekst:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Sjekkliste for validering

- [ ] Celle 12 viser riktige modeller (phi-4-mini, qwen2.5-1.5b)
- [ ] Celle 12 viser riktig endepunkt (port <port>)
- [ ] Diagnostikken i celle 16 består (✅ Tjenesten kjører)
- [ ] Forhåndskontrollen i celle 20 består (begge modellene er ok)
- [ ] Sammenligningen i celle 22 fullføres med ventetidsverdier
- [ ] Valideringen i celle 24 viser 🎉 ALLE KONTROLLER BESTÅTT!

### Tidsestimat
- **Første kjøring:** 5–10 minutter (inkludert nedlasting av modeller)
- **Senere kjøringer:** 1–2 minutter

---

## Økt 05: Orkestrering med flere agenter

### Formål
Demonstrer samarbeid mellom flere agenter ved hjelp av Foundry Local SDK – agentene samarbeider om å lage forbedrede resultater.

### Hurtigoppsett

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Kjøre notatboken

1. **Åpne** `session05_agents_orchestrator.ipynb`
2. **Start kjernen på nytt**
3. **Kjør alle cellene** i rekkefølge

### Viktige konfigurasjonsinnstillinger

**Standardoppsett (Samme modell for begge agentene):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Avansert oppsett (Ulike modeller):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Arkitektur

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### Forventet resultat

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### Utvidelser

**Legg til flere agenter:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Batch-testing:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Tidsestimat
- **Første kjøring:** 3–5 minutter
- **Senere kjøringer:** 1–2 minutter per spørsmål

---

## Økt 06: Intensjonsbasert ruting av modeller

### Formål
Rute ledetekster intelligent til spesialiserte modeller basert på oppdaget intensjon.

### Hurtigoppsett

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Merk:** Økt 06 bruker CPU-modeller som standard for maksimal kompatibilitet.

### Kjøre notatboken

1. **Åpne** `session06_models_router.ipynb`
2. **Start kjernen på nytt**
3. **Kjør alle cellene** i rekkefølge

### Viktige konfigurasjonsinnstillinger

**Standardkatalog (CPU-modeller):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternativ (GPU-modeller):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Intensjonsgjenkjenning

Ruteren bruker regex-mønstre for å oppdage intensjon:

| Intensjon | Eksempler på mønstre | Rutes til |
|--------|-----------------|-----------|
| `code` | «refactor», «implement function» | phi-3.5-mini |
| `classification` | «categorize», «classify this» | qwen2.5-0.5b |
| `summarize` | «summarize», «tl;dr» | qwen3-0.6b |
| `general` | Alt annet | qwen3-0.6b |

### Forventet resultat

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### Tilpasning

**Legg til egendefinert intensjon:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Aktiver sporing av tokener:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Bytte til GPU-modeller

Hvis du har minst 8 GB VRAM:

1. I **celle #6**, kommenterer du ut CPU-katalogen
2. Fjern kommentaren fra GPU-katalogen
3. Last inn GPU-modellene:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Start kjernen på nytt, og kjør notatboken på nytt

### Tidsestimat
- **Første kjøring:** 5–10 minutter (lasting av modeller)
- **Senere kjøringer:** 30–60 sekunder per test

---

## Miljøvariabler

### Global konfigurasjon

Angi før du starter Jupyter/VS Code:

**Windows (Ledetekst):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### Konfigurasjon i notatboken

Angi i starten av en hvilken som helst notatbok:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## Vanlige kommandoer

### Administrere tjenesten

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### Administrere modeller

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### Teste endepunkter

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### Diagnostikkkommandoer

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## Beste praksis

### Før du starter en notatbok

1. **Kontroller at tjenesten kjører:**
   ```bash
   foundry server status
   ```

2. **Kontroller at modellene er lastet inn:**
   ```bash
   foundry model list
   ```

3. **Start notatbokkjernen på nytt** hvis du kjører den på nytt

4. **Fjern alle utdata** for en ren kjøring

### Ressursadministrasjon

1. **Bruk CPU-modeller som standard** for kompatibilitet
2. **Bytt til GPU-modeller** bare hvis du har minst 8 GB VRAM
3. **Lukk andre GPU-programmer** før kjøring
4. **La tjenesten kjøre** mellom notatbokøktene
5. **Følg med på ressursbruken** med Oppgavebehandling / nvidia-smi

### Feilsøking

1. **Kontroller alltid tjenesten først** før du feilsøker koden
2. **Start kjernen på nytt** hvis du ser foreldede konfigurasjonsinnstillinger
3. **Kjør diagnostikkcellene på nytt** etter eventuelle endringer
4. **Kontroller at modellnavnene** samsvarer med modellene som er lastet inn
5. **Kontroller at porten for endepunktet** samsvarer med tjenestestatusen

---

## Hurtigreferanse: modellaliaser

### Vanlige modeller

| Alias | Størrelse | Best egnet til | RAM/VRAM | Varianter |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Generell chat, oppsummering | 4–6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Kodegenerering, refaktorering | 3–5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Generelle oppgaver, effektiv | 3–4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Rask, bruker få ressurser | 2–3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Klassifisering, minimalt ressursforbruk | 1–2 GB | `-cpu`, `-cuda-gpu` |

### Navngivning av varianter

- **Grunnnavn** (f.eks. `phi-4-mini`): Velger automatisk den beste varianten for maskinvaren din
- **`-cpu`**: CPU-optimalisert, fungerer overalt
- **`-cuda-gpu`**: Optimalisert for NVIDIA GPU, krever minst 8 GB VRAM
- **`-npu`**: Optimalisert for Qualcomm NPU, krever NPU-drivere

**Anbefaling:** Bruk grunnnavn (uten suffiks) og la Foundry Local velge den beste varianten automatisk.

---

## Tegn på at alt fungerer

Du er klar når du ser:

✅ `foundry server status` viser «running»
✅ `foundry model list` viser modellene du trenger
✅ Tjenesten er tilgjengelig på riktig endepunkt
✅ Helsesjekken returnerer 200 OK
✅ Diagnostikkcellene i notatboken består
✅ Ingen tilkoblingsfeil i utdataene

---

## Få hjelp

### Dokumentasjon
- **Hovedlager**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-referanse**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Feilsøking**: Se `troubleshooting.md` i denne katalogen

### GitHub-problemer
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Sist oppdatert:** 8. oktober 2025
**Versjon:** Workshop-notatbøker 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->