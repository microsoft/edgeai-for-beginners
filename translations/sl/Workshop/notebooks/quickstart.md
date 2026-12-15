# Delovni zvezki za delavnico – hitri začetek

## Kazalo

- [Predpogoji](#prerequisites)
- [Začetna nastavitev](#initial-setup)
- [4. srečanje: primerjava modelov](#session-04-model-comparison)
- [5. srečanje: orkestrator z več agenti](#session-05-multi-agent-orchestrator)
- [6. srečanje: usmerjanje modelov na podlagi namena](#session-06-intent-based-model-routing)
- [Spremenljivke okolja](#environment-variables)
- [Pogosti ukazi](#common-commands)

---

## Predpogoji

### 1. Namestite Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Preverite namestitev:**
```bash
foundry --version
```

### 2. Namestite odvisnosti Pythona

```bash
cd Workshop
pip install -r requirements.txt
```

Lahko pa jih namestite posamezno:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Začetna nastavitev

### Zaženite storitev Foundry Local

**Obvezno pred zagonom katerega koli zvezka:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Pričakovani izhod:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Prenesite in naložite modele

Zvezki privzeto uporabljajo te modele:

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

### Preverite nastavitev

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## 4. srečanje: primerjava modelov

### Namen
Primerjajte zmogljivost majhnih jezikovnih modelov (SLM) in velikih jezikovnih modelov (LLM).

### Hitra nastavitev

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Zagon zvezka

1. **Odprite** `session04_model_compare.ipynb` v VS Code ali Jupyterju
2. **Znova zaženite jedro** (Jedro → Znova zaženi jedro)
3. **Zaženite vse celice** v pravilnem vrstnem redu

### Ključna konfiguracija

**Privzeti modeli:**
- **SLM:** `phi-4-mini` (~4 GB RAM-a, hitrejši)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM-a, optimiziran za pomnilnik)

**Spremenljivke okolja (neobvezno):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Pričakovani izhod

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

### Prilagajanje

**Uporabite druge modele:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Poziv po meri:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Kontrolni seznam za preverjanje

- [ ] Celica 12 prikazuje pravilne modele (phi-4-mini, qwen2.5-1.5b)
- [ ] Celica 12 prikazuje pravilno končno točko (vrata <port>)
- [ ] Diagnostika v celici 16 je uspešna (✅ Storitev deluje)
- [ ] Preverjanje pred zagonom v celici 20 je uspešno (oba modela sta v redu)
- [ ] Primerjava v celici 22 se zaključi z vrednostmi zakasnitve
- [ ] Preverjanje v celici 24 prikaže 🎉 VSA PREVERJANJA SO USPEŠNA!

### Predvideni čas
- **Prvi zagon:** 5–10 minut (vključno s prenosom modelov)
- **Naslednji zagoni:** 1–2 minuti

---

## 5. srečanje: orkestrator z več agenti

### Namen
Prikaz sodelovanja več agentov z uporabo Foundry Local SDK – agenti sodelujejo pri ustvarjanju izboljšanih rezultatov.

### Hitra nastavitev

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Zagon zvezka

1. **Odprite** `session05_agents_orchestrator.ipynb`
2. **Znova zaženite jedro**
3. **Zaženite vse celice** v pravilnem vrstnem redu

### Ključna konfiguracija

**Privzeta nastavitev (Isti model za oba agenta):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Napredna nastavitev (Različna modela):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Arhitektura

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

### Pričakovani izhod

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

### Razširitve

**Dodajte več agentov:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Paketno testiranje:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Predvideni čas
- **Prvi zagon:** 3–5 minut
- **Naslednji zagoni:** 1–2 minuti na vprašanje

---

## 6. srečanje: usmerjanje modelov na podlagi namena

### Namen
Pametno usmerite pozive k specializiranim modelom glede na zaznani namen.

### Hitra nastavitev

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Opomba:** V 6. srečanju so privzeto uporabljeni modeli CPU za največjo združljivost.

### Zagon zvezka

1. **Odprite** `session06_models_router.ipynb`
2. **Znova zaženite jedro**
3. **Zaženite vse celice** v pravilnem vrstnem redu

### Ključna konfiguracija

**Privzeti katalog (Modeli CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Druga možnost (Modeli GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Zaznavanje namena

Usmerjevalnik uporablja vzorce regex za zaznavanje namena:

| Namen | Primeri vzorcev | Usmerjeno na |
|--------|-----------------|-----------|
| `code` | »refactor«, »implement function« | phi-3.5-mini |
| `classification` | »categorize«, »classify this« | qwen2.5-0.5b |
| `summarize` | »summarize«, »tl;dr« | qwen3-0.6b |
| `general` | Vse drugo | qwen3-0.6b |

### Pričakovani izhod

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

### Prilagajanje

**Dodajte namen po meri:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Omogočite sledenje žetonom:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Prehod na modele GPU

Če imate vsaj 8 GB VRAM-a:

1. V **celici #6**, zakomentirajte katalog CPU
2. Odkomentirajte katalog GPU
3. Naložite modele GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Znova zaženite jedro in ponovno zaženite zvezek

### Predvideni čas
- **Prvi zagon:** 5–10 minut (nalaganje modelov)
- **Naslednji zagoni:** 30–60 sekund na preskus

---

## Spremenljivke okolja

### Globalna konfiguracija

Nastavite pred zagonom Jupyterja/VS Code:

**Windows (Ukazni poziv):**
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

### Konfiguracija v zvezku

Nastavite na začetku katerega koli zvezka:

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

## Pogosti ukazi

### Upravljanje storitve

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

### Upravljanje modelov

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

### Preskušanje končnih točk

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

### Diagnostični ukazi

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

## Najboljše prakse

### Pred začetkom katerega koli zvezka

1. **Preverite, ali storitev deluje:**
   ```bash
   foundry server status
   ```

2. **Preverite, ali so modeli naloženi:**
   ```bash
   foundry model list
   ```

3. **Znova zaženite jedro zvezka** če ga zaženete znova

4. **Počistite vse izhode** za čist zagon

### Upravljanje virov

1. **Privzeto uporabite modele CPU** za združljivost
2. **Preklopite na modele GPU** samo, če imate vsaj 8 GB VRAM-a
3. **Zaprite druge aplikacije GPU** pred zagonom
4. **Storitev naj ostane zagnana** med sejami zvezka
5. **Spremljajte porabo virov** z Upraviteljem opravil / nvidia-smi

### Odpravljanje težav

1. **Vedno najprej preverite storitev** pred odpravljanjem napak v kodi
2. **Znova zaženite jedro** če opazite zastarelo konfiguracijo
3. **Ponovno zaženite diagnostične celice** po vseh spremembah
4. **Preverite imena modelov** da se ujemajo z naloženimi modeli
5. **Preverite vrata končne točke** da se ujemajo s stanjem storitve

---

## Hitri referenčni pregled: vzdevki modelov

### Pogosti modeli

| Vzdevek | Velikost | Najprimernejša uporaba | RAM/VRAM | Različice |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Splošni klepet, povzemanje | 4–6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Ustvarjanje kode, preoblikovanje | 3–5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Splošna opravila, učinkovito delovanje | 3–4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Hitro delovanje, majhna poraba virov | 2–3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Klasifikacija, minimalna poraba virov | 1–2 GB | `-cpu`, `-cuda-gpu` |

### Poimenovanje različic

- **Osnovno ime** (npr. `phi-4-mini`): Samodejno izbere najprimernejšo različico za vašo strojno opremo
- **`-cpu`**: Optimizirano za CPU, deluje povsod
- **`-cuda-gpu`**: Optimizirano za grafične procesorje NVIDIA, zahteva vsaj 8 GB VRAM-a
- **`-npu`**: Optimizirano za NPU Qualcomm, zahteva gonilnike za NPU

**Priporočilo:** Uporabite osnovna imena (brez pripone) in prepustite Foundry Local, da samodejno izbere najprimernejšo različico.

---

## Znaki uspeha

Pripravljeni ste, ko vidite:

✅ `foundry server status` prikazuje »running«
✅ `foundry model list` prikazuje zahtevane modele
✅ Storitev je dosegljiva na pravilni končni točki
✅ Preverjanje stanja vrne 200 OK
✅ Diagnostične celice zvezka so uspešne
✅ V izhodu ni napak pri povezavi

---

## Pomoč

### Dokumentacija
- **Glavni repozitorij**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referenca za CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Odpravljanje težav**: Glejte `troubleshooting.md` v tem imeniku

### Težave v GitHubu
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Zadnja posodobitev:** 8. oktober 2025
**Različica:** Delovni zvezki za delavnico 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->