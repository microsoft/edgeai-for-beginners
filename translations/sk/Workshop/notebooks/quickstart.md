# Zápisníky workshopu – stručná príručka

## Obsah

- [Predpoklady](#prerequisites)
- [Úvodné nastavenie](#initial-setup)
- [Lekcia 04: Porovnanie modelov](#session-04-model-comparison)
- [Lekcia 05: Orchestrátor viacerých agentov](#session-05-multi-agent-orchestrator)
- [Lekcia 06: Smerovanie modelov podľa zámeru](#session-06-intent-based-model-routing)
- [Premenné prostredia](#environment-variables)
- [Bežné príkazy](#common-commands)

---

## Predpoklady

### 1. Nainštalujte Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Overenie inštalácie:**
```bash
foundry --version
```

### 2. Nainštalujte závislosti Pythonu

```bash
cd Workshop
pip install -r requirements.txt
```

Alebo ich nainštalujte jednotlivo:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Úvodné nastavenie

### Spustenie služby Foundry Local

**Vyžaduje sa pred spustením ľubovoľného zápisníka:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Očakávaný výstup:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Stiahnutie a načítanie modelov

Zápisníky predvolene používajú tieto modely:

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

### Overenie nastavenia

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Lekcia 04: Porovnanie modelov

### Účel
Porovnanie výkonu medzi malými jazykovými modelmi (SLM) a veľkými jazykovými modelmi (LLM).

### Rýchle nastavenie

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Spustenie zápisníka

1. **Otvorte** `session04_model_compare.ipynb` vo VS Code alebo Jupyteri
2. **Reštartujte jadro** (Jadro → Reštartovať jadro)
3. **Spustite všetky bunky** v poradí

### Kľúčová konfigurácia

**Predvolené modely:**
- **SLM:** `phi-4-mini` (~4 GB RAM, rýchlejší)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, optimalizovaný na pamäť)

**Premenné prostredia (voliteľné):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Očakávaný výstup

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

### Prispôsobenie

**Použitie iných modelov:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Vlastná výzva:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Kontrolný zoznam overenia

- [ ] Bunka 12 zobrazuje správne modely (phi-4-mini, qwen2.5-1.5b)
- [ ] Bunka 12 zobrazuje správny koncový bod (port <port>)
- [ ] Diagnostika v bunke 16 prejde (✅ Služba je spustená)
- [ ] Kontrola pred spustením v bunke 20 prejde (oba modely sú v poriadku)
- [ ] Porovnanie v bunke 22 sa dokončí a zobrazí hodnoty latencie
- [ ] Overenie v bunke 24 zobrazí 🎉 VŠETKY KONTROLY PREŠLI!

### Odhadovaný čas
- **Prvé spustenie:** 5 – 10 minút (vrátane stiahnutia modelov)
- **Ďalšie spustenia:** 1 – 2 minúty

---

## Lekcia 05: Orchestrátor viacerých agentov

### Účel
Ukážka spolupráce viacerých agentov pomocou Foundry Local SDK – agenti spolupracujú na vytváraní kvalitnejších výstupov.

### Rýchle nastavenie

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Spustenie zápisníka

1. **Otvorte** `session05_agents_orchestrator.ipynb`
2. **Reštartujte jadro**
3. **Spustite všetky bunky** v poradí

### Kľúčová konfigurácia

**Predvolené nastavenie (Rovnaký model pre oboch agentov):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Rozšírené nastavenie (Rôzne modely):**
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

### Očakávaný výstup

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

### Rozšírenia

**Pridanie ďalších agentov:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Dávkové testovanie:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Odhadovaný čas
- **Prvé spustenie:** 3 – 5 minút
- **Ďalšie spustenia:** 1 – 2 minúty na otázku

---

## Lekcia 06: Smerovanie modelov podľa zámeru

### Účel
Inteligentne smerujte výzvy k špecializovaným modelom na základe rozpoznaného zámeru.

### Rýchle nastavenie

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Poznámka:** Lekcia 06 predvolene používa modely pre CPU, aby sa zaistila maximálna kompatibilita.

### Spustenie zápisníka

1. **Otvorte** `session06_models_router.ipynb`
2. **Reštartujte jadro**
3. **Spustite všetky bunky** v poradí

### Kľúčová konfigurácia

**Predvolený katalóg (Modely pre CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternatíva (Modely pre GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Rozpoznávanie zámeru

Smerovač používa na rozpoznávanie zámeru vzory regex:

| Zámer | Príklady vzorov | Smeruje na |
|--------|-----------------|-----------|
| `code` | „refactor“, „implement function“ | phi-3.5-mini |
| `classification` | „categorize“, „classify this“ | qwen2.5-0.5b |
| `summarize` | „summarize“, „tl;dr“ | qwen3-0.6b |
| `general` | Všetko ostatné | qwen3-0.6b |

### Očakávaný výstup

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

### Prispôsobenie

**Pridanie vlastného zámeru:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Povolenie sledovania tokenov:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Prechod na modely pre GPU

Ak máte aspoň 8 GB VRAM:

1. V **bunke #6**, zakomentujte katalóg CPU
2. Odkomentujte katalóg GPU
3. Načítajte modely GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Reštartujte jadro a znova spustite zápisník

### Odhadovaný čas
- **Prvé spustenie:** 5 – 10 minút (načítanie modelov)
- **Ďalšie spustenia:** 30 – 60 sekúnd na test

---

## Premenné prostredia

### Globálna konfigurácia

Nastavte pred spustením Jupyteru/VS Code:

**Windows (Príkazový riadok):**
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

### Konfigurácia v zápisníku

Nastavte na začiatku ľubovoľného zápisníka:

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

## Bežné príkazy

### Správa služby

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

### Správa modelov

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

### Testovanie koncových bodov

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

### Diagnostické príkazy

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

## Osvedčené postupy

### Pred spustením ľubovoľného zápisníka

1. **Skontrolujte, či je služba spustená:**
   ```bash
   foundry server status
   ```

2. **Overte, či sú modely načítané:**
   ```bash
   foundry model list
   ```

3. **Reštartujte jadro zápisníka** pri opätovnom spustení

4. **Vymažte všetky výstupy** aby bolo spustenie čisté

### Správa zdrojov

1. **Predvolene používajte modely pre CPU** kvôli kompatibilite
2. **Prejdite na modely pre GPU** iba ak máte aspoň 8 GB VRAM
3. **Zatvorte ostatné aplikácie využívajúce GPU** pred spustením
4. **Nechajte službu spustenú** medzi jednotlivými reláciami zápisníka
5. **Sledujte využitie zdrojov** pomocou Správcu úloh / nvidia-smi

### Riešenie problémov

1. **Vždy najprv skontrolujte službu** až potom hľadajte chyby v kóde
2. **Reštartujte jadro** ak sa zobrazí zastaraná konfigurácia
3. **Znova spustite diagnostické bunky** po každej zmene
4. **Skontrolujte názvy modelov** musia zodpovedať načítaným modelom
5. **Overte port koncového bodu** musí zodpovedať stavu služby

---

## Rýchla referencia: aliasy modelov

### Bežné modely

| Alias | Veľkosť | Najvhodnejšie použitie | RAM/VRAM | Varianty |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Všeobecný chat, sumarizácia | 4 – 6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Generovanie kódu, refaktoring | 3 – 5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Všeobecné úlohy, efektívnosť | 3 – 4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Rýchly, nízke nároky na zdroje | 2 – 3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Klasifikácia, minimálne nároky na zdroje | 1 – 2 GB | `-cpu`, `-cuda-gpu` |

### Označovanie variantov

- **Základný názov** (napr. `phi-4-mini`): Automaticky vyberie najvhodnejší variant pre váš hardvér
- **`-cpu`**: Optimalizovaný pre CPU, funguje všade
- **`-cuda-gpu`**: Optimalizovaný pre GPU NVIDIA, vyžaduje aspoň 8 GB VRAM
- **`-npu`**: Optimalizovaný pre NPU Qualcomm, vyžaduje ovládače NPU

**Odporúčanie:** Používajte základné názvy (bez prípony) a nechajte Foundry Local automaticky vybrať najvhodnejší variant.

---

## Indikátory úspechu

Všetko je pripravené, keď sa zobrazí:

✅ `foundry server status` zobrazuje stav „running“
✅ `foundry model list` zobrazuje požadované modely
✅ Služba je dostupná na správnom koncovom bode
✅ Kontrola stavu vracia 200 OK
✅ Diagnostické bunky zápisníka prejdú
✅ Vo výstupe sa nevyskytujú chyby pripojenia

---

## Získanie pomoci

### Dokumentácia
- **Hlavné úložisko**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referencia CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Riešenie problémov**: Pozrite si `troubleshooting.md` v tomto adresári

### Problémy na GitHube
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Posledná aktualizácia:** 8. októbra 2025
**Verzia:** Zápisníky workshopu 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->