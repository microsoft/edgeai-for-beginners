# Workshop-notesbøger – Hurtig startvejledning

## Indholdsfortegnelse

- [Forudsætninger](#prerequisites)
- [Indledende opsætning](#initial-setup)
- [Session 04: Sammenligning af modeller](#session-04-model-comparison)
- [Session 05: Orkestrering med flere agenter](#session-05-multi-agent-orchestrator)
- [Session 06: Intentsbaseret modelrouting](#session-06-intent-based-model-routing)
- [Miljøvariabler](#environment-variables)
- [Almindelige kommandoer](#common-commands)

---

## Forudsætninger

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

**Bekræft installationen:**
```bash
foundry --version
```

### 2. Installer Python-afhængigheder

```bash
cd Workshop
pip install -r requirements.txt
```

Eller installer enkeltvis:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Indledende opsætning

### Start Foundry Local-tjenesten

**Påkrævet, før du kører en notesbog:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Forventet output:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Download og indlæs modeller

Notesbøgerne bruger som standard disse modeller:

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

### Bekræft opsætningen

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Session 04: Sammenligning af modeller

### Formål
Sammenlign ydeevnen mellem små sprogmodeller (SLM) og store sprogmodeller (LLM).

### Hurtig opsætning

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Kørsel af notesbogen

1. **Åbn** `session04_model_compare.ipynb` i VS Code eller Jupyter
2. **Genstart kernen** (Kernel → Restart Kernel)
3. **Kør alle celler** i rækkefølge

### Vigtige konfigurationsindstillinger

**Standardmodeller:**
- **SLM:** `phi-4-mini` (~4 GB RAM, hurtigere)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, hukommelsesoptimeret)

**Miljøvariabler (valgfrit):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Forventet output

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

**Brug andre modeller:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Brugerdefineret prompt:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Valideringstjekliste

- [ ] Celle 12 viser de korrekte modeller (phi-4-mini, qwen2.5-1.5b)
- [ ] Celle 12 viser det korrekte slutpunkt (port <port>)
- [ ] Diagnostikken i celle 16 består (✅ Tjenesten kører)
- [ ] Kontrollen før kørsel i celle 20 består (begge modeller er OK)
- [ ] Sammenligningen i celle 22 fuldføres med latenstidsværdier
- [ ] Valideringen i celle 24 viser 🎉 ALLE KONTROLLER BESTÅET!

### Tidsestimat
- **Første kørsel:** 5-10 minutter (inklusive download af modeller)
- **Efterfølgende kørsler:** 1-2 minutter

---

## Session 05: Orkestrering med flere agenter

### Formål
Demonstrér samarbejde mellem flere agenter ved hjælp af Foundry Local SDK – agenterne arbejder sammen om at skabe forbedrede resultater.

### Hurtig opsætning

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Kørsel af notesbogen

1. **Åbn** `session05_agents_orchestrator.ipynb`
2. **Genstart kernen**
3. **Kør alle celler** i rækkefølge

### Vigtige konfigurationsindstillinger

**Standardopsætning (Samme model for begge agenter):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Avanceret opsætning (Forskellige modeller):**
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

### Forventet output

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

### Udvidelser

**Tilføj flere agenter:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Batchtest:**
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
- **Første kørsel:** 3-5 minutter
- **Efterfølgende kørsler:** 1-2 minutter pr. spørgsmål

---

## Session 06: Intentsbaseret modelrouting

### Formål
Dirigér prompts intelligent til specialiserede modeller baseret på den registrerede hensigt.

### Hurtig opsætning

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Bemærk:** Session 06 bruger som standard CPU-modeller for at sikre maksimal kompatibilitet.

### Kørsel af notesbogen

1. **Åbn** `session06_models_router.ipynb`
2. **Genstart kernen**
3. **Kør alle celler** i rækkefølge

### Vigtige konfigurationsindstillinger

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

### Registrering af hensigt

Routeren bruger regex-mønstre til at registrere hensigt:

| Hensigt | Eksempler på mønstre | Sendes til |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Alt andet | qwen3-0.6b |

### Forventet output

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

**Tilføj brugerdefineret hensigt:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Aktivér tokenregistrering:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Skift til GPU-modeller

Hvis du har mindst 8 GB VRAM:

1. I **celle #6**, skal du udkommentere CPU-kataloget
2. Fjern kommentaren fra GPU-kataloget
3. Indlæs GPU-modeller:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Genstart kernen, og kør notesbogen igen

### Tidsestimat
- **Første kørsel:** 5-10 minutter (indlæsning af modeller)
- **Efterfølgende kørsler:** 30-60 sekunder pr. test

---

## Miljøvariabler

### Global konfiguration

Angiv før du starter Jupyter/VS Code:

**Windows (Kommandoprompt):**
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

### Konfiguration i notesbogen

Angiv i starten af enhver notesbog:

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

## Almindelige kommandoer

### Administration af tjenesten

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

### Administration af modeller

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

### Test af slutpunkter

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

### Diagnostiske kommandoer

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

## Bedste praksis

### Før du starter en notesbog

1. **Kontrollér, at tjenesten kører:**
   ```bash
   foundry server status
   ```

2. **Bekræft, at modellerne er indlæst:**
   ```bash
   foundry model list
   ```

3. **Genstart notesbogens kerne** hvis du kører igen

4. **Ryd alle output** for en ren kørsel

### Ressourcestyring

1. **Brug CPU-modeller som standard** for kompatibilitet
2. **Skift til GPU-modeller** kun hvis du har mindst 8 GB VRAM
3. **Luk andre GPU-programmer** før kørsel
4. **Lad tjenesten køre** mellem notesbogssessioner
5. **Overvåg ressourceforbruget** med Jobliste / nvidia-smi

### Fejlfinding

1. **Kontrollér altid tjenesten først** før du fejlsøger kode
2. **Genstart kernen** hvis du ser forældet konfiguration
3. **Kør de diagnostiske celler igen** efter ændringer
4. **Kontrollér, at modelnavnene** stemmer overens med de indlæste modeller
5. **Bekræft porten for slutpunktet** stemmer overens med tjenestens status

---

## Hurtig reference: modelaliasser

### Almindelige modeller

| Alias | Størrelse | Bedst til | RAM/VRAM | Varianter |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Generel chat, opsummering | 4-6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Kodegenerering, refaktorering | 3-5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Generelle opgaver, effektiv | 3-4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Hurtig, få ressourcer | 2-3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Klassificering, minimalt ressourceforbrug | 1-2 GB | `-cpu`, `-cuda-gpu` |

### Navngivning af varianter

- **Basisnavn** (f.eks. `phi-4-mini`): Vælger automatisk den bedste variant til din hardware
- **`-cpu`**: CPU-optimeret, fungerer overalt
- **`-cuda-gpu`**: Optimeret til NVIDIA GPU, kræver mindst 8 GB VRAM
- **`-npu`**: Optimeret til Qualcomm NPU, kræver NPU-drivere

**Anbefaling:** Brug basisnavne (uden suffiks) og lad Foundry Local automatisk vælge den bedste variant.

---

## Tegn på, at alt fungerer

Du er klar, når du ser:

✅ `foundry server status` viser "running"
✅ `foundry model list` viser de påkrævede modeller
✅ Tjenesten er tilgængelig på det korrekte slutpunkt
✅ Sundhedstjekket returnerer 200 OK
✅ Notesbogens diagnostiske celler består
✅ Ingen forbindelsesfejl i outputtet

---

## Få hjælp

### Dokumentation
- **Hovedlager**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-reference**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Fejlfinding**: Se `troubleshooting.md` i denne mappe

### GitHub-problemer
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Senest opdateret:** 8. oktober 2025
**Version:** Workshop-notesbøger 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->