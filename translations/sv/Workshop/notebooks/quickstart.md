# Workshop-anteckningsböcker – snabbstartsguide

## Innehållsförteckning

- [Förutsättningar](#prerequisites)
- [Initial konfiguration](#initial-setup)
- [Session 04: Modelljämförelse](#session-04-model-comparison)
- [Session 05: Orkestrering med flera agenter](#session-05-multi-agent-orchestrator)
- [Session 06: Intentbaserad modellrouting](#session-06-intent-based-model-routing)
- [Miljövariabler](#environment-variables)
- [Vanliga kommandon](#common-commands)

---

## Förutsättningar

### 1. Installera Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verifiera installationen:**
```bash
foundry --version
```

### 2. Installera Python-beroenden

```bash
cd Workshop
pip install -r requirements.txt
```

Eller installera dem en i taget:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Initial konfiguration

### Starta Foundry Local-tjänsten

**Krävs innan du kör någon notebook:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Förväntad utdata:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Ladda ned och läs in modeller

Notebook-filerna använder dessa modeller som standard:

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

### Verifiera konfigurationen

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Session 04: Modelljämförelse

### Syfte
Jämför prestandan mellan små språkmodeller (SLM) och stora språkmodeller (LLM).

### Snabb konfiguration

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Köra notebook-filen

1. **Öppna** `session04_model_compare.ipynb` i VS Code eller Jupyter
2. **Starta om kärnan** (Kärna → Starta om kärnan)
3. **Kör alla celler** i ordning

### Viktig konfiguration

**Standardmodeller:**
- **SLM:** `phi-4-mini` (~4 GB RAM, snabbare)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, minnesoptimerad)

**Miljövariabler (valfritt):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Förväntad utdata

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

### Anpassning

**Använd andra modeller:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Anpassad prompt:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Valideringschecklista

- [ ] Cell 12 visar rätt modeller (phi-4-mini, qwen2.5-1.5b)
- [ ] Cell 12 visar rätt slutpunkt (port <port>)
- [ ] Diagnostiken i cell 16 godkänns (✅ Tjänsten körs)
- [ ] Förkontrollen i cell 20 godkänns (båda modellerna fungerar)
- [ ] Jämförelsen i cell 22 slutförs med latensvärden
- [ ] Valideringen i cell 24 visar 🎉 ALLA KONTROLLER GODKÄNDES!

### Tidsåtgång
- **Första körningen:** 5–10 minuter (inklusive nedladdning av modeller)
- **Efterföljande körningar:** 1–2 minuter

---

## Session 05: Orkestrering med flera agenter

### Syfte
Visa samarbete mellan flera agenter med Foundry Local SDK – agenterna samarbetar för att ta fram förfinade resultat.

### Snabb konfiguration

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Köra notebook-filen

1. **Öppna** `session05_agents_orchestrator.ipynb`
2. **Starta om kärnan**
3. **Kör alla celler** i ordning

### Viktig konfiguration

**Standardkonfiguration (Samma modell för båda agenterna):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Avancerad konfiguration (Olika modeller):**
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

### Förväntad utdata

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

### Utökningar

**Lägg till fler agenter:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Testning i batch:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Tidsåtgång
- **Första körningen:** 3–5 minuter
- **Efterföljande körningar:** 1–2 minuter per fråga

---

## Session 06: Intentbaserad modellrouting

### Syfte
Dirigera promptar intelligent till specialiserade modeller utifrån identifierad avsikt.

### Snabb konfiguration

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Obs!:** Session 06 använder CPU-modeller som standard för maximal kompatibilitet.

### Köra notebook-filen

1. **Öppna** `session06_models_router.ipynb`
2. **Starta om kärnan**
3. **Kör alla celler** i ordning

### Viktig konfiguration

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

### Avsiktsidentifiering

Routern använder regex-mönster för att identifiera avsikter:

| Avsikt | Exempel på mönster | Dirigeras till |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Allt annat | qwen3-0.6b |

### Förväntad utdata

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

### Anpassning

**Lägg till anpassad avsikt:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Aktivera tokenregistrering:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Byta till GPU-modeller

Om du har minst 8 GB VRAM:

1. I **cell #6**, kommentera bort CPU-katalogen
2. Avkommentera GPU-katalogen
3. Läs in GPU-modeller:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Starta om kärnan och kör notebook-filen igen

### Tidsåtgång
- **Första körningen:** 5–10 minuter (inläsning av modeller)
- **Efterföljande körningar:** 30–60 sekunder per test

---

## Miljövariabler

### Global konfiguration

Ange före start av Jupyter/VS Code:

**Windows (Kommandotolken):**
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

### Konfiguration i notebook-filen

Ange i början av valfri notebook:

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

## Vanliga kommandon

### Tjänstehantering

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

### Modellhantering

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

### Testa slutpunkter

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

### Diagnostikkommandon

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

## Bästa praxis

### Innan du startar en notebook

1. **Kontrollera att tjänsten körs:**
   ```bash
   foundry server status
   ```

2. **Verifiera att modellerna är inlästa:**
   ```bash
   foundry model list
   ```

3. **Starta om notebook-kärnan** om du kör igen

4. **Rensa alla utdata** för en ren körning

### Resurshantering

1. **Använd CPU-modeller som standard** för kompatibilitet
2. **Byt till GPU-modeller** endast om du har minst 8 GB VRAM
3. **Stäng andra GPU-program** innan du kör
4. **Låt tjänsten fortsätta köras** mellan notebook-sessioner
5. **Övervaka resursanvändningen** med Aktivitetshanteraren / nvidia-smi

### Felsökning

1. **Kontrollera alltid tjänsten först** innan du felsöker kod
2. **Starta om kärnan** om du ser en inaktuell konfiguration
3. **Kör diagnostikcellerna igen** efter alla ändringar
4. **Kontrollera modellnamnen** så att de stämmer med modellerna som lästs in
5. **Verifiera slutpunktens port** så att den stämmer med tjänstens status

---

## Snabbreferens: modellalias

### Vanliga modeller

| Alias | Storlek | Bäst för | RAM/VRAM | Varianter |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Allmän chatt, sammanfattning | 4–6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Kodgenerering, refaktorering | 3–5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Allmänna uppgifter, effektiv | 3–4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Snabb, låg resursåtgång | 2–3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Klassificering, minimal resursåtgång | 1–2 GB | `-cpu`, `-cuda-gpu` |

### Variantnamn

- **Basnamn** (t.ex. `phi-4-mini`): Väljer automatiskt den bästa varianten för din maskinvara
- **`-cpu`**: CPU-optimerad, fungerar överallt
- **`-cuda-gpu`**: Optimerad för NVIDIA-GPU, kräver minst 8 GB VRAM
- **`-npu`**: Optimerad för Qualcomm NPU, kräver NPU-drivrutiner

**Rekommendation:** Använd basnamn (utan suffix) och låt Foundry Local automatiskt välja den bästa varianten.

---

## Tecken på att allt fungerar

Du är redo när du ser:

✅ `foundry server status` visar "running"
✅ `foundry model list` visar de modeller du behöver
✅ Tjänsten är tillgänglig på rätt slutpunkt
✅ Hälsokontrollen returnerar 200 OK
✅ Notebookens diagnostikceller godkänns
✅ Inga anslutningsfel i utdata

---

## Få hjälp

### Dokumentation
- **Huvudlagringsplats**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-referens**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Felsökning**: Se `troubleshooting.md` i den här katalogen

### GitHub-ärenden
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Senast uppdaterad:** 8 oktober 2025
**Version:** Workshop-anteckningsböcker 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->