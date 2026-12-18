# Caiete de atelier - Ghid de pornire rapidă

## Cuprins

- [Cerințe preliminare](#prerequisites)
- [Configurare inițială](#initial-setup)
- [Sesiunea 04: Compararea modelelor](#session-04-model-comparison)
- [Sesiunea 05: Orchestrator multi-agent](#session-05-multi-agent-orchestrator)
- [Sesiunea 06: Rutarea modelelor bazată pe intenție](#session-06-intent-based-model-routing)
- [Variabile de mediu](#environment-variables)
- [Comenzi uzuale](#common-commands)

---

## Cerințe preliminare

### 1. Instalați Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verificarea instalării:**
```bash
foundry --version
```

### 2. Instalați dependențele Python

```bash
cd Workshop
pip install -r requirements.txt
```

Sau instalați-le individual:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Configurare inițială

### Porniți serviciul Foundry Local

**Obligatoriu înainte de a rula orice notebook:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Rezultatul așteptat:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Descărcați și încărcați modelele

Notebookurile folosesc în mod implicit aceste modele:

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

### Verificarea configurării

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sesiunea 04: Compararea modelelor

### Scop
Comparați performanța dintre modelele lingvistice mici (SLM) și modelele lingvistice mari (LLM).

### Configurare rapidă

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Rularea notebookului

1. **Deschideți** `session04_model_compare.ipynb` în VS Code sau Jupyter
2. **Reporniți nucleul** (Kernel → Restart Kernel)
3. **Rulați toate celulele** în ordine

### Configurarea principală

**Modele implicite:**
- **SLM:** `phi-4-mini` (~4 GB RAM, mai rapid)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, optimizat pentru memorie)

**Variabile de mediu (opțional):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Rezultatul așteptat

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

### Personalizare

**Folosiți alte modele:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Solicitare personalizată:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Listă de verificare

- [ ] Celula 12 afișează modelele corecte (phi-4-mini, qwen2.5-1.5b)
- [ ] Celula 12 afișează punctul final corect (portul <port>)
- [ ] Verificarea de diagnosticare din celula 16 trece (✅ Serviciul rulează)
- [ ] Verificarea preliminară din celula 20 trece (ambele modele sunt în regulă)
- [ ] Comparația din celula 22 se încheie cu valorile latenței
- [ ] Validarea din celula 24 afișează 🎉 TOATE VERIFICĂRILE AU TRECUT!

### Estimare de timp
- **Prima rulare:** 5-10 minute (inclusiv descărcarea modelelor)
- **Rulările următoare:** 1-2 minute

---

## Sesiunea 05: Orchestrator multi-agent

### Scop
Demonstrarea colaborării dintre mai mulți agenți folosind Foundry Local SDK - agenții lucrează împreună pentru a produce rezultate îmbunătățite.

### Configurare rapidă

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Rularea notebookului

1. **Deschideți** `session05_agents_orchestrator.ipynb`
2. **Reporniți nucleul**
3. **Rulați toate celulele** în ordine

### Configurarea principală

**Configurare implicită (Același model pentru ambii agenți):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Configurare avansată (Modele diferite):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Arhitectură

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

### Rezultatul așteptat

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

### Extensii

**Adăugați mai mulți agenți:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Testare în lot:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Estimare de timp
- **Prima rulare:** 3-5 minute
- **Rulările următoare:** 1-2 minute pentru fiecare întrebare

---

## Sesiunea 06: Rutarea modelelor bazată pe intenție

### Scop
Rutarea inteligentă a solicitărilor către modele specializate, în funcție de intenția detectată.

### Configurare rapidă

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Notă:** În mod implicit, Sesiunea 06 folosește modele CPU pentru compatibilitate maximă.

### Rularea notebookului

1. **Deschideți** `session06_models_router.ipynb`
2. **Reporniți nucleul**
3. **Rulați toate celulele** în ordine

### Configurarea principală

**Catalog implicit (Modele CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternativă (Modele GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Detectarea intenției

Routerul folosește modele regex pentru a detecta intenția:

| Intenție | Exemple de modele | Rutare către |
|--------|-----------------|-----------|
| `code` | „refactor”, „implement function” | phi-3.5-mini |
| `classification` | „categorize”, „classify this” | qwen2.5-0.5b |
| `summarize` | „summarize”, „tl;dr” | qwen3-0.6b |
| `general` | Orice altceva | qwen3-0.6b |

### Rezultatul așteptat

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

### Personalizare

**Adăugați o intenție personalizată:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Activați urmărirea tokenurilor:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Trecerea la modelele GPU

Dacă aveți cel puțin 8 GB de VRAM:

1. În **celula #6**, comentați catalogul CPU
2. Decomentați catalogul GPU
3. Încărcați modelele GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Reporniți nucleul și rulați din nou notebookul

### Estimare de timp
- **Prima rulare:** 5-10 minute (încărcarea modelelor)
- **Rulările următoare:** 30-60 de secunde pentru fiecare test

---

## Variabile de mediu

### Configurare globală

Setați înainte de a porni Jupyter/VS Code:

**Windows (Command Prompt):**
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

### Configurare în notebook

Setați la începutul oricărui notebook:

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

## Comenzi uzuale

### Gestionarea serviciului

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

### Gestionarea modelelor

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

### Testarea punctelor finale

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

### Comenzi de diagnosticare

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

## Cele mai bune practici

### Înainte de a porni orice notebook

1. **Verificați dacă serviciul rulează:**
   ```bash
   foundry server status
   ```

2. **Verificați dacă modelele sunt încărcate:**
   ```bash
   foundry model list
   ```

3. **Reporniți nucleul notebookului** dacă îl rulați din nou

4. **Ștergeți toate rezultatele** pentru o rulare curată

### Gestionarea resurselor

1. **Folosiți modelele CPU în mod implicit** pentru compatibilitate
2. **Treceți la modelele GPU** numai dacă aveți cel puțin 8 GB de VRAM
3. **Închideți celelalte aplicații GPU** înainte de rulare
4. **Mențineți serviciul pornit** între sesiunile de notebook
5. **Monitorizați utilizarea resurselor** cu Managerul de activități / nvidia-smi

### Depanare

1. **Verificați întotdeauna mai întâi serviciul** înainte de a depana codul
2. **Reporniți nucleul** dacă observați o configurare învechită
3. **Rulați din nou celulele de diagnosticare** după orice modificare
4. **Verificați numele modelelor** să corespundă celor încărcate
5. **Verificați portul punctului final** să corespundă stării serviciului

---

## Referință rapidă: aliasuri de modele

### Modele uzuale

| Alias | Dimensiune | Potrivit pentru | RAM/VRAM | Variante |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Conversații generale, rezumare | 4-6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Generare de cod, refactorizare | 3-5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Sarcini generale, eficient | 3-4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Rapid, consum redus de resurse | 2-3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Clasificare, consum minim de resurse | 1-2 GB | `-cpu`, `-cuda-gpu` |

### Denumirea variantelor

- **Nume de bază** (de ex., `phi-4-mini`): Selectează automat varianta optimă pentru hardware-ul dvs.
- **`-cpu`**: Optimizat pentru CPU, funcționează oriunde
- **`-cuda-gpu`**: Optimizat pentru GPU NVIDIA, necesită cel puțin 8 GB de VRAM
- **`-npu`**: Optimizat pentru NPU Qualcomm, necesită drivere NPU

**Recomandare:** Folosiți numele de bază (fără sufix) și permiteți-i lui Foundry Local să selecteze automat cea mai bună variantă.

---

## Indicatori de succes

Sunteți gata când vedeți:

✅ `foundry server status` afișează „running”
✅ `foundry model list` afișează modelele de care aveți nevoie
✅ Serviciul este accesibil la punctul final corect
✅ Verificarea stării returnează 200 OK
✅ Celulele de diagnosticare ale notebookului trec
✅ Nicio eroare de conexiune în rezultat

---

## Obțineți ajutor

### Documentație
- **Depozitul principal**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referință CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Depanare**: Consultați `troubleshooting.md` din acest director

### Probleme pe GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Ultima actualizare:** 8 octombrie 2025
**Versiune:** Caiete de atelier 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->