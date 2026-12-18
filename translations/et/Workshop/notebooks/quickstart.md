# Workshopi märkmikud – kiirjuhend

## Sisukord

- [Eeltingimused](#prerequisites)
- [Esialgne seadistamine](#initial-setup)
- [Sessioon 04: mudelite võrdlus](#session-04-model-comparison)
- [Sessioon 05: mitme agendiga orkestreerija](#session-05-multi-agent-orchestrator)
- [Sessioon 06: kavatsuspõhine mudelite suunamine](#session-06-intent-based-model-routing)
- [Keskkonnamuutujad](#environment-variables)
- [Levinud käsud](#common-commands)

---

## Eeltingimused

### 1. Foundry Locali installimine

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Installimise kontrollimine:**
```bash
foundry --version
```

### 2. Pythoni sõltuvuste installimine

```bash
cd Workshop
pip install -r requirements.txt
```

Või installige need ükshaaval:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Esialgne seadistamine

### Foundry Locali teenuse käivitamine

**Vajalik enne mis tahes märkmiku käivitamist:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Eeldatav väljund:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Mudelid allalaadimine ja laadimine

Märkmikud kasutavad vaikimisi järgmisi mudeleid:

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

### Seadistuse kontrollimine

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sessioon 04: mudelite võrdlus

### Eesmärk
Võrrelge väikeste keelemudelite jõudlust (SLM-i) ja suurte keelemudelitega (LLM-iga).

### Kiirseadistus

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Märkmiku käivitamine

1. **Avage** `session04_model_compare.ipynb` VS Code’is või Jupyteris
2. **Taaskäivitage kernel** (Kernel → Restart Kernel)
3. **Käivitage kõik lahtrid** järjekorras

### Olulised seaded

**Vaikemudelid:**
- **SLM:** `phi-4-mini` (~4 GB muutmälu, kiirem)
- **LLM:** `qwen2.5-1.5b` (~3 GB muutmälu, optimeeritud mälukasutuseks)

**Keskkonnamuutujad (valikuline):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Eeldatav väljund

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

### Kohandamine

**Teiste mudelite kasutamine:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Kohandatud viip:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Kontroll-loend

- [ ] Lahter 12 näitab õigeid mudeleid (phi-4-mini, qwen2.5-1.5b)
- [ ] Lahter 12 näitab õiget lõpp-punkti (port <port>)
- [ ] Lahtri 16 diagnostika õnnestub (✅ Teenus töötab)
- [ ] Lahtri 20 eelkontroll õnnestub (mõlemad mudelid korras)
- [ ] Lahtris 22 lõpeb võrdlus latentsusväärtustega
- [ ] Lahtri 24 valideerimine näitab 🎉 KÕIK KONTROLLID LÄBITUD!

### Ajakulu hinnang
- **Esimene käivitus:** 5–10 minutit (koos mudelite allalaadimisega)
- **Järgmised käivitused:** 1–2 minutit

---

## Sessioon 05: mitme agendiga orkestreerija

### Eesmärk
Näidata Foundry Locali SDK abil mitme agendi koostööd – agendid töötavad koos, et luua viimistletud väljundeid.

### Kiirseadistus

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Märkmiku käivitamine

1. **Avage** `session05_agents_orchestrator.ipynb`
2. **Taaskäivitage kernel**
3. **Käivitage kõik lahtrid** järjekorras

### Olulised seaded

**Vaikeseadistus (Mõlema agendi jaoks sama mudel):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Täpsem seadistus (Erinevad mudelid):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Arhitektuur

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

### Eeldatav väljund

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

### Laiendused

**Lisage agente:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Pakktestimine:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Ajakulu hinnang
- **Esimene käivitus:** 3–5 minutit
- **Järgmised käivitused:** 1–2 minutit küsimuse kohta

---

## Sessioon 06: kavatsuspõhine mudelite suunamine

### Eesmärk
Suunake viibad tuvastatud kavatsuse alusel nutikalt spetsialiseeritud mudelitele.

### Kiirseadistus

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Märkus:** Sessioonis 06 kasutatakse maksimaalse ühilduvuse tagamiseks vaikimisi protsessorimudeleid.

### Märkmiku käivitamine

1. **Avage** `session06_models_router.ipynb`
2. **Taaskäivitage kernel**
3. **Käivitage kõik lahtrid** järjekorras

### Olulised seaded

**Vaikekataloog (Protsessorimudelid):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternatiiv (Graafikaprotsessorimudelid):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Kavatsuse tuvastamine

Suunaja kasutab kavatsuse tuvastamiseks regex-mustreid:

| Kavatsus | Mustrinäited | Suunatakse mudelile |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Kõik muu | qwen3-0.6b |

### Eeldatav väljund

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

### Kohandamine

**Kohandatud kavatsuse lisamine:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Märkide jälgimise lubamine:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Graafikaprotsessorimudelite kasutuselevõtt

Kui teil on vähemalt 8 GB VRAM-i:

1. Jaotises **lahter #6**, kommenteerige protsessorikataloog välja
2. Eemaldage graafikaprotsessorikataloogi kommentaar
3. Laadige graafikaprotsessorimudelid:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Taaskäivitage kernel ja käivitage märkmik uuesti

### Ajakulu hinnang
- **Esimene käivitus:** 5–10 minutit (mudelite laadimiseks)
- **Järgmised käivitused:** 30–60 sekundit testi kohta

---

## Keskkonnamuutujad

### Üldine seadistus

Määrake enne Jupyteri käivitamist/VS Code:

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

### Märkmikusisene seadistus

Määrake mis tahes märkmiku alguses:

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

## Levinud käsud

### Teenuse haldamine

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

### Mudelite haldamine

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

### Lõpp-punktide testimine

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

### Diagnostikakäsud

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

## Head tavad

### Enne mis tahes märkmiku käivitamist

1. **Kontrollige, kas teenus töötab:**
   ```bash
   foundry server status
   ```

2. **Veenduge, et mudelid on laaditud:**
   ```bash
   foundry model list
   ```

3. **Taaskäivitage märkmiku kernel** kui käivitate uuesti

4. **Tühjendage kõik väljundid** puhta käivituse jaoks

### Ressursside haldamine

1. **Kasutage vaikimisi protsessorimudeleid** ühilduvuse tagamiseks
2. **Lülituge graafikaprotsessorimudelitele** ainult siis, kui teil on vähemalt 8 GB VRAM-i
3. **Sulgege muud graafikaprotsessorit kasutavad rakendused** enne käivitamist
4. **Hoidke teenus töös** märkmikuseansside vahel
5. **Jälgige ressursikasutust** tegumihalduri abil / nvidia-smi abil

### Tõrkeotsing

1. **Kontrollige alati kõigepealt teenust** enne koodi silumist
2. **Taaskäivitage kernel** kui näete aegunud seadistust
3. **Käivitage diagnostikalahtrid uuesti** pärast muudatusi
4. **Kontrollige, kas mudelite nimed** vastavad laaditud mudelitele
5. **Kontrollige lõpp-punkti porti** kas see vastab teenuse olekule

---

## Kiirviide: mudelite aliased

### Levinud mudelid

| Alias | Suurus | Sobib kõige paremini | Muutmälu/VRAM | Variandid |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Üldvestlus, kokkuvõtete tegemine | 4–6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3,5B | Koodi genereerimine, refaktoreerimine | 3–5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Üldised ülesanded, tõhus kasutus | 3–4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1,5B | Kiire, väike ressursikulu | 2–3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0,5B | Klassifitseerimine, minimaalne ressursikulu | 1–2 GB | `-cpu`, `-cuda-gpu` |

### Variantide nimetamine

- **Põhinimi** (nt `phi-4-mini`): valib automaatselt teie riistvarale sobivaima variandi
- **`-cpu`**: Protsessorile optimeeritud, töötab kõikjal
- **`-cuda-gpu`**: NVIDIA graafikaprotsessorile optimeeritud, vajab vähemalt 8 GB VRAM-i
- **`-npu`**: Qualcommi NPU-le optimeeritud, vajab NPU draivereid

**Soovitus:** Kasutage põhinimesid (ilma järelliiteta) ja laske Foundry Localil automaatselt parim variant valida.

---

## Edu märgid

Olete valmis, kui näete järgmist:

✅ `foundry server status` näitab olekut „running“
✅ `foundry model list` näitab vajalikke mudeleid
✅ Teenus on õige lõpp-punkti kaudu kättesaadav
✅ Tervisekontroll tagastab 200 OK
✅ Märkmiku diagnostikalahtrid õnnestuvad
✅ Väljundis pole ühendusevigu

---

## Abi saamine

### Dokumentatsioon
- **Peamine hoidla**: https://github.com/microsoft/Foundry-Local
- **Pythoni SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI viide**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Tõrkeotsing**: Vaadake `troubleshooting.md` selles kataloogis

### GitHubi probleemid
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Viimati uuendatud:** 8. oktoober 2025
**Versioon:** Workshop Notebooks 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->