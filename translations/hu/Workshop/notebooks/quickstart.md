# Workshop-notebookok – gyors útmutató

## Tartalomjegyzék

- [Előfeltételek](#prerequisites)
- [Kezdeti beállítás](#initial-setup)
- [04. alkalom: modellek összehasonlítása](#session-04-model-comparison)
- [05. alkalom: többügynökös orchestrátor](#session-05-multi-agent-orchestrator)
- [06. alkalom: szándékalapú modell-útválasztás](#session-06-intent-based-model-routing)
- [Környezeti változók](#environment-variables)
- [Gyakori parancsok](#common-commands)

---

## Előfeltételek

### 1. A Foundry Local telepítése

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**A telepítés ellenőrzése:**
```bash
foundry --version
```

### 2. Python-függőségek telepítése

```bash
cd Workshop
pip install -r requirements.txt
```

Vagy telepítsd őket egyenként:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Kezdeti beállítás

### A Foundry Local szolgáltatás elindítása

**Bármely notebook futtatása előtt kötelező:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Várt kimenet:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Modellek letöltése és betöltése

A notebookok alapértelmezés szerint ezeket a modelleket használják:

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

### A beállítás ellenőrzése

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## 04. alkalom: modellek összehasonlítása

### Cél
A kis nyelvi modellek (SLM) és a nagy nyelvi modellek (LLM).

### Gyors beállítás

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### A notebook futtatása

1. **Nyisd meg a következőt:** `session04_model_compare.ipynb` a VS Code-ban vagy a Jupyterben
2. **Indítsd újra a kernelt** (Kernel → Kernel újraindítása)
3. **Futtasd az összes cellát** sorrendben

### Főbb beállítások

**Alapértelmezett modellek:**
- **SLM:** `phi-4-mini` (~4 GB RAM, gyorsabb)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, memóriára optimalizálva)

**Környezeti változók (nem kötelező):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Várt kimenet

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

### Testreszabás

**Más modellek használata:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Egyéni prompt:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Ellenőrzőlista

- [ ] A 12. cellában a megfelelő modellek jelennek meg (phi-4-mini, qwen2.5-1.5b)
- [ ] A 12. cellában a megfelelő végpont jelenik meg (port <port>)
- [ ] A 16. cella diagnosztikája sikeres (✅ A szolgáltatás fut)
- [ ] A 20. cella előzetes ellenőrzése sikeres (mindkét modell rendben)
- [ ] A 22. cellában befejeződik az összehasonlítás, és megjelennek a késleltetési értékek
- [ ] A 24. cella ellenőrzése ezt mutatja: 🎉 MINDEN ELLENŐRZÉS SIKERES!

### Becsült idő
- **Első futtatás:** 5–10 perc (a modellek letöltésével együtt)
- **Későbbi futtatások:** 1–2 perc

---

## 05. alkalom: többügynökös orchestrátor

### Cél
A többügynökös együttműködés bemutatása a Foundry Local SDK használatával – az ügynökök együtt dolgoznak a finomított eredmények létrehozásán.

### Gyors beállítás

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### A notebook futtatása

1. **Nyisd meg a következőt:** `session05_agents_orchestrator.ipynb`
2. **Indítsd újra a kernelt**
3. **Futtasd az összes cellát** sorrendben

### Főbb beállítások

**Alapértelmezett beállítás (Ugyanaz a modell mindkét ügynökhöz):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Speciális beállítás (Különböző modellek):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Architektúra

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

### Várt kimenet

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

### Bővítési lehetőségek

**További ügynökök hozzáadása:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Kötegelt tesztelés:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Becsült idő
- **Első futtatás:** 3–5 perc
- **Későbbi futtatások:** kérdésenként 1–2 perc

---

## 06. alkalom: szándékalapú modell-útválasztás

### Cél
A promptok intelligens irányítása speciális modellekhez az észlelt szándék alapján.

### Gyors beállítás

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Megjegyzés:** A 06. alkalom alapértelmezés szerint CPU-modelleket használ a maximális kompatibilitás érdekében.

### A notebook futtatása

1. **Nyisd meg a következőt:** `session06_models_router.ipynb`
2. **Indítsd újra a kernelt**
3. **Futtasd az összes cellát** sorrendben

### Főbb beállítások

**Alapértelmezett modellkatalógus (CPU-modellek):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternatíva (GPU-modellek):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Szándékfelismerés

Az útválasztó regex-mintákkal észleli a szándékot:

| Szándék | Példák mintákra | Ide irányítva |
|--------|-----------------|-----------|
| `code` | „refactor”, „implement function” | phi-3.5-mini |
| `classification` | „categorize”, „classify this” | qwen2.5-0.5b |
| `summarize` | „summarize”, „tl;dr” | qwen3-0.6b |
| `general` | Minden más | qwen3-0.6b |

### Várt kimenet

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

### Testreszabás

**Egyéni szándék hozzáadása:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Tokenkövetés engedélyezése:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Váltás GPU-modellekre

Ha legalább 8 GB VRAM-mal rendelkezel:

1. A(z) **cellában #6**, kommenteld ki a CPU-katalógust
2. Vedd ki a megjegyzésből a GPU-katalógust
3. Töltsd be a GPU-modelleket:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Indítsd újra a kernelt, majd futtasd újra a notebookot

### Becsült idő
- **Első futtatás:** 5–10 perc (modellbetöltéssel együtt)
- **Későbbi futtatások:** tesztenként 30–60 másodperc

---

## Környezeti változók

### Globális konfiguráció

A Jupyter elindítása előtt állítsd be/VS Code:

**Windows (Parancssor):**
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

### Notebookon belüli konfiguráció

Állítsd be bármely notebook elején:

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

## Gyakori parancsok

### Szolgáltatás kezelése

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

### Modellek kezelése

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

### Végpontok tesztelése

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

### Diagnosztikai parancsok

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

## Bevált módszerek

### Bármely notebook elindítása előtt

1. **Ellenőrizd, hogy fut-e a szolgáltatás:**
   ```bash
   foundry server status
   ```

2. **Ellenőrizd, hogy be vannak-e töltve a modellek:**
   ```bash
   foundry model list
   ```

3. **Indítsd újra a notebook kernelét** újrafuttatás esetén

4. **Töröld az összes kimenetet** a tiszta futtatáshoz

### Erőforrás-kezelés

1. **Alapértelmezés szerint használj CPU-modelleket** a kompatibilitás érdekében
2. **Válts GPU-modellekre** csak akkor, ha legalább 8 GB VRAM-mal rendelkezel
3. **Zárd be a többi GPU-t használó alkalmazást** futtatás előtt
4. **Hagyd futni a szolgáltatást** a notebook-munkamenetek között
5. **Kövesd nyomon az erőforrás-használatot** a Feladatkezelővel / nvidia-smi

### Hibaelhárítás

1. **Mindig először a szolgáltatást ellenőrizd** mielőtt a kódban keresnéd a hibát
2. **Indítsd újra a kernelt** ha elavult konfigurációt látsz
3. **Futtasd újra a diagnosztikai cellákat** bármilyen módosítás után
4. **Ellenőrizd a modellneveket** hogy megfeleljenek a betöltött modelleknek
5. **Ellenőrizd a végpont portját** hogy megfeleljen a szolgáltatás állapotának

---

## Gyors áttekintés: modellálnevek

### Gyakori modellek

| Álnév | Méret | Ajánlott felhasználás | RAM/VRAM | Változatok |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Általános csevegés, összefoglalás | 4–6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Kódgenerálás, refaktorálás | 3–5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Általános feladatok, hatékony működés | 3–4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Gyors, alacsony erőforrás-igényű | 2–3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Osztályozás, minimális erőforrás-igény | 1–2 GB | `-cpu`, `-cuda-gpu` |

### A változatok elnevezése

- **Alapnév** (például: `phi-4-mini`): automatikusan kiválasztja a hardveredhez legmegfelelőbb változatot
- **`-cpu`**: CPU-ra optimalizált, mindenhol működik
- **`-cuda-gpu`**: NVIDIA GPU-ra optimalizált, legalább 8 GB VRAM szükséges
- **`-npu`**: Qualcomm NPU-ra optimalizált, NPU-illesztőprogramok szükségesek

**Javaslat:** Használd az alapneveket (utótag nélkül) így a Foundry Local automatikusan kiválasztja a legmegfelelőbb változatot.

---

## A siker jelei

Akkor állsz készen, ha ezt látod:

✅ `foundry server status` „running” állapotot jelez
✅ `foundry model list` megjelennek a szükséges modellek
✅ A szolgáltatás a megfelelő végponton érhető el
✅ Az állapotellenőrzés 200 OK választ ad
✅ A notebook diagnosztikai cellái sikeresek
✅ Nincsenek kapcsolódási hibák a kimenetben

---

## Segítségkérés

### Dokumentáció
- **Fő adattár**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-referencia**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Hibaelhárítás**: Lásd: `troubleshooting.md` ebben a könyvtárban

### GitHub-problémák
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Utolsó frissítés:** 2025. október 8.
**Verzió:** Workshop-notebookok 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->