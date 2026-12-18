# Praktinių užsiėmimų užrašinės – trumpas pradžios vadovas

## Turinys

- [Būtinosios sąlygos](#prerequisites)
- [Pradinė sąranka](#initial-setup)
- [04 užsiėmimas: modelių palyginimas](#session-04-model-comparison)
- [05 užsiėmimas: kelių agentų orkestratorius](#session-05-multi-agent-orchestrator)
- [06 užsiėmimas: ketinimais pagrįstas modelių maršrutizavimas](#session-06-intent-based-model-routing)
- [Aplinkos kintamieji](#environment-variables)
- [Dažniausios komandos](#common-commands)

---

## Būtinosios sąlygos

### 1. Įdiekite Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Patikrinkite, ar įdiegta:**
```bash
foundry --version
```

### 2. Įdiekite Python priklausomybes

```bash
cd Workshop
pip install -r requirements.txt
```

Arba įdiekite po vieną:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Pradinė sąranka

### Paleiskite Foundry Local tarnybą

**Būtina prieš paleidžiant bet kurią užrašinę:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Numatoma išvestis:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Atsisiųskite ir įkelkite modelius

Pagal numatytuosius nustatymus užrašinėse naudojami šie modeliai:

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

### Patikrinkite sąranką

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## 04 užsiėmimas: modelių palyginimas

### Paskirtis
Palyginkite mažųjų kalbos modelių (SLM) ir didžiųjų kalbos modelių (LLM).

### Greitoji sąranka

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Užrašinės paleidimas

1. **Atidarykite** `session04_model_compare.ipynb` VS Code arba Jupyter aplinkoje
2. **Iš naujo paleiskite branduolį** (Kernel → Restart Kernel)
3. **Paleiskite visas langelius** eilės tvarka

### Pagrindinė konfigūracija

**Numatytieji modeliai:**
- **SLM:** `phi-4-mini` (~4 GB RAM, veikia greičiau)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, optimizuotas atminčiai)

**Aplinkos kintamieji (pasirenkama):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Numatoma išvestis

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

### Tinkinimas

**Naudokite kitus modelius:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Pasirinktinė užklausa:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Patikros sąrašas

- [ ] 12 langelyje rodomi tinkami modeliai (phi-4-mini, qwen2.5-1.5b)
- [ ] 12 langelyje rodomas tinkamas galinis punktas (prievadas <port>)
- [ ] 16 langelio diagnostika sėkminga (✅ Tarnyba veikia)
- [ ] 20 langelio parengties patikra sėkminga (abu modeliai tinkami)
- [ ] 22 langelyje palyginimas baigiamas ir pateikiamos delsos reikšmės
- [ ] 24 langelio patikra rodo 🎉 ALL CHECKS PASSED!

### Numatoma trukmė
- **Pirmasis paleidimas:** 5–10 minučių (įskaitant modelių atsisiuntimą)
- **Vėlesni paleidimai:** 1–2 minutės

---

## 05 užsiėmimas: kelių agentų orkestratorius

### Paskirtis
Pademonstruokite kelių agentų bendradarbiavimą naudodami Foundry Local SDK – agentai dirba kartu, kad sukurtų patobulintus rezultatus.

### Greitoji sąranka

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Užrašinės paleidimas

1. **Atidarykite** `session05_agents_orchestrator.ipynb`
2. **Iš naujo paleiskite branduolį**
3. **Paleiskite visus langelius** eilės tvarka

### Pagrindinė konfigūracija

**Numatytoji sąranka (Abiem agentams naudojamas tas pats modelis):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Išplėstinė sąranka (Skirtingi modeliai):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Architektūra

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

### Numatoma išvestis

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

### Plėtiniai

**Pridėkite daugiau agentų:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Paketinis testavimas:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Numatoma trukmė
- **Pirmasis paleidimas:** 3–5 minutės
- **Vėlesni paleidimai:** 1–2 minutės vienam klausimui

---

## 06 užsiėmimas: ketinimais pagrįstas modelių maršrutizavimas

### Paskirtis
Išmaniai nukreipkite užklausas specializuotiems modeliams pagal nustatytą ketinimą.

### Greitoji sąranka

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Pastaba:** Pagal numatytuosius nustatymus 06 užsiėmime naudojami CPU modeliai, kad būtų užtikrintas kuo didesnis suderinamumas.

### Užrašinės paleidimas

1. **Atidarykite** `session06_models_router.ipynb`
2. **Iš naujo paleiskite branduolį**
3. **Paleiskite visus langelius** eilės tvarka

### Pagrindinė konfigūracija

**Numatytasis katalogas (CPU modeliai):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternatyva (GPU modeliai):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Ketinimo nustatymas

Maršrutizatorius naudoja regex šablonus ketinimui nustatyti:

| Ketinimas | Šablonų pavyzdžiai | Nukreipiama į |
|--------|-----------------|-----------|
| `code` | „refactor“, „implement function“ | phi-3.5-mini |
| `classification` | „categorize“, „classify this“ | qwen2.5-0.5b |
| `summarize` | „summarize“, „tl;dr“ | qwen3-0.6b |
| `general` | Visa kita | qwen3-0.6b |

### Numatoma išvestis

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

### Tinkinimas

**Pridėkite pasirinktinį ketinimą:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Įjunkite žetonų sekimą:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Perėjimas prie GPU modelių

Jei turite 8 GB ar daugiau VRAM:

1. Faile **langelyje #6**, iškomentuokite CPU katalogą
2. Panaikinkite GPU katalogo komentarą
3. Įkelkite GPU modelius:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Iš naujo paleiskite branduolį ir paleiskite užrašinę dar kartą

### Numatoma trukmė
- **Pirmasis paleidimas:** 5–10 minučių (modelių įkėlimas)
- **Vėlesni paleidimai:** 30–60 sekundžių vienam bandymui

---

## Aplinkos kintamieji

### Visuotinė konfigūracija

Nustatykite prieš paleisdami Jupyter/VS Code:

**Windows (Komandų eilutė):**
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

### Konfigūracija užrašinėje

Nustatykite bet kurios užrašinės pradžioje:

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

## Dažniausios komandos

### Tarnybos valdymas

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

### Modelių valdymas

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

### Galinių punktų testavimas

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

### Diagnostikos komandos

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

## Geroji praktika

### Prieš paleidžiant bet kurią užrašinę

1. **Patikrinkite, ar tarnyba veikia:**
   ```bash
   foundry server status
   ```

2. **Įsitikinkite, kad modeliai įkelti:**
   ```bash
   foundry model list
   ```

3. **Iš naujo paleiskite užrašinės branduolį** jei paleidžiate iš naujo

4. **Išvalykite visą išvestį** kad paleidimas būtų švarus

### Išteklių valdymas

1. **Pagal numatytuosius nustatymus naudokite CPU modelius** dėl suderinamumo
2. **Pereikite prie GPU modelių** tik jei turite 8 GB ar daugiau VRAM
3. **Uždarykite kitas GPU naudojančias programas** prieš paleisdami
4. **Palikite tarnybą veikiančią** tarp užrašinių seansų
5. **Stebėkite išteklių naudojimą** naudodami Task Manager / nvidia-smi

### Trikčių šalinimas

1. **Visada pirmiausia patikrinkite tarnybą** prieš ieškodami kodo klaidų
2. **Iš naujo paleiskite branduolį** jei matote pasenusią konfigūraciją
3. **Dar kartą paleiskite diagnostikos langelius** atlikę bet kokius pakeitimus
4. **Patikrinkite, ar modelių pavadinimai** atitinka įkeltus modelius
5. **Patikrinkite galinio punkto prievadą** ar jis atitinka tarnybos būseną

---

## Trumpa nuoroda: modelių pseudonimai

### Dažniausi modeliai

| Pseudonimas | Dydis | Geriausiai tinka | RAM/VRAM | Variantai |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Bendro pobūdžio pokalbiai, apibendrinimas | 4–6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Kodo generavimas, refaktorizavimas | 3–5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Bendrosios užduotys, našumas | 3–4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Greitas, naudoja mažai išteklių | 2–3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Klasifikavimas, minimalus išteklių naudojimas | 1–2 GB | `-cpu`, `-cuda-gpu` |

### Variantų pavadinimai

- **Bazinis pavadinimas** (pvz., `phi-4-mini`): automatiškai parenka geriausiai jūsų aparatinei įrangai tinkantį variantą
- **`-cpu`**: Optimizuotas CPU, veikia visur
- **`-cuda-gpu`**: Optimizuotas NVIDIA GPU, reikia bent 8 GB VRAM
- **`-npu`**: Optimizuotas Qualcomm NPU, reikalingos NPU tvarkyklės

**Rekomendacija:** Naudokite bazinius pavadinimus (be priesagos) ir leiskite Foundry Local automatiškai parinkti geriausiai tinkantį variantą.

---

## Sėkmingo veikimo požymiai

Galite pradėti, kai matote:

✅ `foundry server status` rodo „running“
✅ `foundry model list` rodo reikiamus modelius
✅ Tarnyba pasiekiama tinkamu galiniu punktu
✅ Sveikatos patikra grąžina 200 OK
✅ Užrašinės diagnostikos langeliai sėkmingi
✅ Išvestyje nėra ryšio klaidų

---

## Pagalba

### Dokumentacija
- **Pagrindinė saugykla**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI informacija**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Trikčių šalinimas**: Žr. `troubleshooting.md` šiame kataloge

### GitHub problemos
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Paskutinį kartą atnaujinta:** 2025 m. spalio 8 d.
**Versija:** Praktinių užsiėmimų užrašinės 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->