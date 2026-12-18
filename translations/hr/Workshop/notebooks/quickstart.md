# Radne bilježnice radionice – kratki vodič za početak

## Sadržaj

- [Preduvjeti](#prerequisites)
- [Početno postavljanje](#initial-setup)
- [Sesija 04: Usporedba modela](#session-04-model-comparison)
- [Sesija 05: Orkestrator s više agenata](#session-05-multi-agent-orchestrator)
- [Sesija 06: Usmjeravanje modela na temelju namjere](#session-06-intent-based-model-routing)
- [Varijable okruženja](#environment-variables)
- [Uobičajene naredbe](#common-commands)

---

## Preduvjeti

### 1. Instalirajte Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Provjera instalacije:**
```bash
foundry --version
```

### 2. Instalirajte ovisnosti za Python

```bash
cd Workshop
pip install -r requirements.txt
```

Ili ih instalirajte pojedinačno:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Početno postavljanje

### Pokretanje usluge Foundry Local

**Obavezno prije pokretanja bilo koje bilježnice:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Očekivani izlaz:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Preuzimanje i učitavanje modela

Bilježnice prema zadanim postavkama upotrebljavaju ove modele:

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

### Provjera postavljanja

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sesija 04: Usporedba modela

### Svrha
Usporedba performansi malih jezičnih modela (SLM) i velikih jezičnih modela (LLM).

### Brzo postavljanje

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Pokretanje bilježnice

1. **Otvorite** `session04_model_compare.ipynb` u VS Codeu ili Jupyteru
2. **Ponovno pokrenite jezgru** (Jezgra → Ponovno pokreni jezgru)
3. **Pokrenite sve ćelije** redoslijedom

### Ključna konfiguracija

**Zadani modeli:**
- **SLM:** `phi-4-mini` (~4 GB RAM-a, brži)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM-a, optimiziran za memoriju)

**Varijable okruženja (neobavezno):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Očekivani izlaz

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

### Prilagodba

**Upotrijebite druge modele:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Prilagođeni upit:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Kontrolni popis za provjeru

- [ ] Ćelija 12 prikazuje ispravne modele (phi-4-mini, qwen2.5-1.5b)
- [ ] Ćelija 12 prikazuje ispravnu krajnju točku (priključak <port>)
- [ ] Dijagnostika u ćeliji 16 prolazi (✅ Usluga je pokrenuta)
- [ ] Provjera prije pokretanja u ćeliji 20 prolazi (oba su modela u redu)
- [ ] Usporedba u ćeliji 22 završava s prikazanim vrijednostima latencije
- [ ] Provjera u ćeliji 24 prikazuje 🎉 SVE PROVJERE SU USPJEŠNE!

### Procjena vremena
- **Prvo pokretanje:** 5–10 minuta (uključujući preuzimanje modela)
- **Naknadna pokretanja:** 1–2 minute

---

## Sesija 05: Orkestrator s više agenata

### Svrha
Prikaz suradnje više agenata pomoću Foundry Local SDK-a – agenti surađuju kako bi dobili dorađene rezultate.

### Brzo postavljanje

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Pokretanje bilježnice

1. **Otvorite** `session05_agents_orchestrator.ipynb`
2. **Ponovno pokrenite jezgru**
3. **Pokrenite sve ćelije** redoslijedom

### Ključna konfiguracija

**Zadano postavljanje (Isti model za oba agenta):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Napredno postavljanje (Različiti modeli):**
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

### Očekivani izlaz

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

### Proširenja

**Dodajte još agenata:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Grupno testiranje:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Procjena vremena
- **Prvo pokretanje:** 3–5 minuta
- **Naknadna pokretanja:** 1–2 minute po pitanju

---

## Sesija 06: Usmjeravanje modela na temelju namjere

### Svrha
Inteligentno usmjeravanje upita specijaliziranim modelima na temelju prepoznate namjere.

### Brzo postavljanje

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Napomena:** Sesija 06 prema zadanim postavkama upotrebljava modele za CPU radi najveće kompatibilnosti.

### Pokretanje bilježnice

1. **Otvorite** `session06_models_router.ipynb`
2. **Ponovno pokrenite jezgru**
3. **Pokrenite sve ćelije** redoslijedom

### Ključna konfiguracija

**Zadani katalog (CPU modeli):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternativa (GPU modeli):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Prepoznavanje namjere

Usmjerivač upotrebljava regex uzorke za prepoznavanje namjere:

| Namjera | Primjeri uzoraka | Usmjereno na |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Sve ostalo | qwen3-0.6b |

### Očekivani izlaz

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

### Prilagodba

**Dodajte prilagođenu namjeru:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Omogućite praćenje tokena:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Prebacivanje na GPU modele

Ako imate najmanje 8 GB VRAM-a:

1. U **ćeliji #6**, zakomentirajte CPU katalog
2. Otkomentirajte GPU katalog
3. Učitajte GPU modele:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Ponovno pokrenite jezgru i ponovno pokrenite bilježnicu

### Procjena vremena
- **Prvo pokretanje:** 5–10 minuta (učitavanje modela)
- **Naknadna pokretanja:** 30–60 sekundi po testu

---

## Varijable okruženja

### Globalna konfiguracija

Postavite prije pokretanja Jupytera/VS Code:

**Windows (Naredbeni redak):**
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

### Konfiguracija unutar bilježnice

Postavite na početku bilo koje bilježnice:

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

## Uobičajene naredbe

### Upravljanje uslugom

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

### Upravljanje modelima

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

### Testiranje krajnjih točaka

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

### Dijagnostičke naredbe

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

## Najbolji postupci

### Prije pokretanja bilo koje bilježnice

1. **Provjerite je li usluga pokrenuta:**
   ```bash
   foundry server status
   ```

2. **Provjerite jesu li modeli učitani:**
   ```bash
   foundry model list
   ```

3. **Ponovno pokrenite jezgru bilježnice** ako je ponovno pokrećete

4. **Očistite sve izlaze** radi čistog pokretanja

### Upravljanje resursima

1. **Prema zadanim postavkama upotrebljavajte CPU modele** radi kompatibilnosti
2. **Prebacite se na GPU modele** samo ako imate najmanje 8 GB VRAM-a
3. **Zatvorite ostale GPU aplikacije** prije pokretanja
4. **Ostavite uslugu pokrenutom** između sesija bilježnice
5. **Pratite potrošnju resursa** pomoću Upravitelja zadataka / nvidia-smi

### Otklanjanje poteškoća

1. **Uvijek najprije provjerite uslugu** prije otklanjanja pogrešaka u kodu
2. **Ponovno pokrenite jezgru** ako primijetite zastarjelu konfiguraciju
3. **Ponovno pokrenite dijagnostičke ćelije** nakon svih promjena
4. **Provjerite nazive modela** odgovaraju li učitanim modelima
5. **Provjerite priključak krajnje točke** odgovara li statusu usluge

---

## Brzi pregled: pseudonimi modela

### Uobičajeni modeli

| Pseudonim | Veličina | Najprikladnije za | RAM/VRAM | Varijante |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Opći razgovor, sažimanje | 4–6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Generiranje koda, refaktoriranje | 3–5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Opći zadaci, učinkovitost | 3–4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Brz, mala potrošnja resursa | 2–3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Klasifikacija, minimalna potrošnja resursa | 1–2 GB | `-cpu`, `-cuda-gpu` |

### Nazivi varijanti

- **Osnovni naziv** (npr. `phi-4-mini`): Automatski odabire najbolju varijantu za vaš hardver
- **`-cpu`**: Optimiziran za CPU, radi posvuda
- **`-cuda-gpu`**: Optimiziran za NVIDIA GPU, zahtijeva najmanje 8 GB VRAM-a
- **`-npu`**: Optimiziran za Qualcomm NPU, zahtijeva upravljačke programe za NPU

**Preporuka:** Upotrebljavajte osnovne nazive (bez sufiksa) i prepustite Foundry Localu da automatski odabere najbolju varijantu.

---

## Pokazatelji uspjeha

Spremni ste kad vidite:

✅ `foundry server status` prikazuje "running"
✅ `foundry model list` prikazuje potrebne modele
✅ Usluga je dostupna na ispravnoj krajnjoj točki
✅ Provjera ispravnosti vraća 200 OK
✅ Dijagnostičke ćelije bilježnice prolaze
✅ U izlazu nema pogrešaka povezivanja

---

## Zatražite pomoć

### Dokumentacija
- **Glavni repozitorij**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI referenca**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Otklanjanje poteškoća**: Pogledajte `troubleshooting.md` u ovom direktoriju

### GitHub Issues
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Zadnje ažuriranje:** 8. listopada 2025.
**Verzija:** Radne bilježnice radionice 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->