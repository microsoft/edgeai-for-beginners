# Workshopnotebooks - Snelstartgids

## Inhoudsopgave

- [Vereisten](#prerequisites)
- [Eerste configuratie](#initial-setup)
- [Sessie 04: Modellen vergelijken](#session-04-model-comparison)
- [Sessie 05: Orchestrator met meerdere agents](#session-05-multi-agent-orchestrator)
- [Sessie 06: Modellen routeren op basis van intentie](#session-06-intent-based-model-routing)
- [Omgevingsvariabelen](#environment-variables)
- [Veelgebruikte opdrachten](#common-commands)

---

## Vereisten

### 1. Foundry Local installeren

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Installatie controleren:**
```bash
foundry --version
```

### 2. Python-afhankelijkheden installeren

```bash
cd Workshop
pip install -r requirements.txt
```

Of installeer ze afzonderlijk:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Eerste configuratie

### Foundry Local-service starten

**Vereist voordat u een notebook uitvoert:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Verwachte uitvoer:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Modellen downloaden en laden

De notebooks gebruiken standaard deze modellen:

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

### Configuratie controleren

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sessie 04: Modellen vergelijken

### Doel
De prestaties van kleine taalmodellen (SLM) en grote taalmodellen (LLM).

### Snelle configuratie

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### De notebook uitvoeren

1. **Open** `session04_model_compare.ipynb` in VS Code of Jupyter
2. **Kernel opnieuw starten** (Kernel → Kernel opnieuw starten)
3. **Alle cellen uitvoeren** op volgorde

### Belangrijke configuratie

**Standaardmodellen:**
- **SLM:** `phi-4-mini` (~4 GB RAM, sneller)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, geoptimaliseerd voor geheugen)

**Omgevingsvariabelen (optioneel):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Verwachte uitvoer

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

### Aanpassen

**Andere modellen gebruiken:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Aangepaste prompt:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Controlelijst

- [ ] Cel 12 toont de juiste modellen (phi-4-mini, qwen2.5-1.5b)
- [ ] Cel 12 toont het juiste eindpunt (poort <port>)
- [ ] Diagnose in cel 16 slaagt (✅ Service wordt uitgevoerd)
- [ ] Controle vooraf in cel 20 slaagt (beide modellen zijn in orde)
- [ ] Vergelijking in cel 22 is voltooid en toont latentiewaarden
- [ ] Validatie in cel 24 toont 🎉 ALLE CONTROLES GESLAAGD!

### Tijdsinschatting
- **Eerste uitvoering:** 5-10 minuten (inclusief het downloaden van modellen)
- **Volgende uitvoeringen:** 1-2 minuten

---

## Sessie 05: Orchestrator met meerdere agents

### Doel
Samenwerking tussen meerdere agents demonstreren met de Foundry Local SDK - agents werken samen om verfijnde resultaten te produceren.

### Snelle configuratie

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### De notebook uitvoeren

1. **Open** `session05_agents_orchestrator.ipynb`
2. **Kernel opnieuw starten**
3. **Alle cellen uitvoeren** op volgorde

### Belangrijke configuratie

**Standaardconfiguratie (Hetzelfde model voor beide agents):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Geavanceerde configuratie (Verschillende modellen):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Architectuur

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

### Verwachte uitvoer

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

### Uitbreidingen

**Meer agents toevoegen:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Batchtests:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Tijdsinschatting
- **Eerste uitvoering:** 3-5 minuten
- **Volgende uitvoeringen:** 1-2 minuten per vraag

---

## Sessie 06: Modellen routeren op basis van intentie

### Doel
Prompts intelligent routeren naar gespecialiseerde modellen op basis van de gedetecteerde intentie.

### Snelle configuratie

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Opmerking:** Sessie 06 gebruikt standaard CPU-modellen voor maximale compatibiliteit.

### De notebook uitvoeren

1. **Open** `session06_models_router.ipynb`
2. **Kernel opnieuw starten**
3. **Alle cellen uitvoeren** op volgorde

### Belangrijke configuratie

**Standaardcatalogus (CPU-modellen):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternatief (GPU-modellen):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Intentiedetectie

De router gebruikt regex-patronen om intenties te detecteren:

| Intentie | Voorbeelden van patronen | Gerouteerd naar |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Al het overige | qwen3-0.6b |

### Verwachte uitvoer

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

### Aanpassen

**Aangepaste intentie toevoegen:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Tokenregistratie inschakelen:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Overschakelen naar GPU-modellen

Als u 8 GB of meer VRAM hebt:

1. In **cel #6**, CPU-catalogus uitcommentariëren
2. GPU-catalogus uitcommentariëren
3. GPU-modellen laden:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Start de kernel opnieuw en voer de notebook opnieuw uit

### Tijdsinschatting
- **Eerste uitvoering:** 5-10 minuten (modellen laden)
- **Volgende uitvoeringen:** 30-60 seconden per test

---

## Omgevingsvariabelen

### Algemene configuratie

Instellen voordat u Jupyter start/VS Code:

**Windows (Opdrachtprompt):**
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

### Configuratie in de notebook

Stel dit aan het begin van een notebook in:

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

## Veelgebruikte opdrachten

### Servicebeheer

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

### Modelbeheer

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

### Eindpunten testen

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

### Diagnoseopdrachten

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

## Aanbevolen werkwijzen

### Voordat u een notebook start

1. **Controleer of de service wordt uitgevoerd:**
   ```bash
   foundry server status
   ```

2. **Controleer of de modellen zijn geladen:**
   ```bash
   foundry model list
   ```

3. **Start de kernel van de notebook opnieuw** als u deze opnieuw uitvoert

4. **Wis alle uitvoer** voor een schone uitvoering

### Resourcebeheer

1. **Gebruik standaard CPU-modellen** voor compatibiliteit
2. **Schakel over naar GPU-modellen** alleen als u 8 GB of meer VRAM hebt
3. **Sluit andere GPU-toepassingen** voordat u begint
4. **Laat de service actief** tussen notebooksessies
5. **Houd het resourcegebruik in de gaten** met Taakbeheer / nvidia-smi

### Probleemoplossing

1. **Controleer altijd eerst de service** voordat u code gaat debuggen
2. **Start de kernel opnieuw** als u verouderde configuratie ziet
3. **Voer de diagnosecellen opnieuw uit** na wijzigingen
4. **Controleer of de modelnamen** overeenkomen met de geladen modellen
5. **Controleer de poort van het eindpunt** en kijk of deze overeenkomt met de servicestatus

---

## Sneloverzicht: modelaliassen

### Veelgebruikte modellen

| Alias | Grootte | Meest geschikt voor | RAM/VRAM | Varianten |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Algemene chat, samenvatten | 4-6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Code genereren, refactoren | 3-5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Algemene taken, efficiënt | 3-4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Snel, weinig resources nodig | 2-3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Classificatie, minimaal resourcegebruik | 1-2 GB | `-cpu`, `-cuda-gpu` |

### Naamgeving van varianten

- **Basisnaam** (bijv., `phi-4-mini`): selecteert automatisch de beste variant voor uw hardware
- **`-cpu`**: Geoptimaliseerd voor CPU, werkt overal
- **`-cuda-gpu`**: Geoptimaliseerd voor NVIDIA-GPU, vereist 8 GB of meer VRAM
- **`-npu`**: Geoptimaliseerd voor Qualcomm NPU, vereist NPU-stuurprogramma's

**Aanbeveling:** Gebruik basisnamen (zonder achtervoegsel) en laat Foundry Local automatisch de beste variant selecteren.

---

## Indicatoren voor een geslaagde configuratie

U bent klaar wanneer u het volgende ziet:

✅ `foundry server status` toont "running"
✅ `foundry model list` toont de vereiste modellen
✅ Service is bereikbaar via het juiste eindpunt
✅ Gezondheidscontrole retourneert 200 OK
✅ Diagnostische cellen van de notebook slagen
✅ Geen verbindingsfouten in de uitvoer

---

## Hulp krijgen

### Documentatie
- **Hoofdrepository**: https://github.com/microsoft/Foundry-Local
- **Python-SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-naslagwerk**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Probleemoplossing**: Zie `troubleshooting.md` in deze map

### GitHub-problemen
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Laatst bijgewerkt:** 8 oktober 2025
**Versie:** Workshopnotebooks 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->