# Taccuini del workshop - Guida introduttiva

## Indice

- [Prerequisiti](#prerequisites)
- [Configurazione iniziale](#initial-setup)
- [Sessione 04: confronto tra modelli](#session-04-model-comparison)
- [Sessione 05: orchestratore multi-agente](#session-05-multi-agent-orchestrator)
- [Sessione 06: instradamento dei modelli basato sull'intento](#session-06-intent-based-model-routing)
- [Variabili di ambiente](#environment-variables)
- [Comandi comuni](#common-commands)

---

## Prerequisiti

### 1. Installa Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verifica dell'installazione:**
```bash
foundry --version
```

### 2. Installa le dipendenze Python

```bash
cd Workshop
pip install -r requirements.txt
```

Oppure installale singolarmente:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Configurazione iniziale

### Avvia il servizio Foundry Local

**Obbligatorio prima di eseguire qualsiasi taccuino:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Output previsto:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Scarica e carica i modelli

I taccuini usano questi modelli per impostazione predefinita:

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

### Verifica della configurazione

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sessione 04: confronto tra modelli

### Obiettivo
Confronta le prestazioni dei modelli linguistici di piccole dimensioni (SLM) e dei modelli linguistici di grandi dimensioni (LLM).

### Configurazione rapida

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Esecuzione del taccuino

1. **Apri** `session04_model_compare.ipynb` in VS Code o Jupyter
2. **Riavvia il kernel** (Kernel → Riavvia kernel)
3. **Esegui tutte le celle** in ordine

### Configurazione principale

**Modelli predefiniti:**
- **SLM:** `phi-4-mini` (~4 GB di RAM, più veloce)
- **LLM:** `qwen2.5-1.5b` (~3 GB di RAM, ottimizzato per la memoria)

**Variabili di ambiente (facoltativo):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Output previsto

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

### Personalizzazione

**Usa modelli diversi:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Prompt personalizzato:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Lista di controllo per la convalida

- [ ] La cella 12 mostra i modelli corretti (phi-4-mini, qwen2.5-1.5b)
- [ ] La cella 12 mostra l'endpoint corretto (porta <port>)
- [ ] La diagnostica della cella 16 viene superata (✅ Il servizio è in esecuzione)
- [ ] Il controllo preliminare della cella 20 viene superato (entrambi i modelli sono ok)
- [ ] Il confronto della cella 22 termina mostrando i valori di latenza
- [ ] La convalida della cella 24 mostra 🎉 TUTTI I CONTROLLI SUPERATI!

### Tempo stimato
- **Prima esecuzione:** 5-10 minuti (incluso il download dei modelli)
- **Esecuzioni successive:** 1-2 minuti

---

## Sessione 05: orchestratore multi-agente

### Obiettivo
Mostra la collaborazione multi-agente usando Foundry Local SDK: gli agenti lavorano insieme per produrre risultati perfezionati.

### Configurazione rapida

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Esecuzione del taccuino

1. **Apri** `session05_agents_orchestrator.ipynb`
2. **Riavvia il kernel**
3. **Esegui tutte le celle** in ordine

### Configurazione principale

**Configurazione predefinita (Stesso modello per entrambi gli agenti):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Configurazione avanzata (Modelli diversi):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Architettura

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

### Output previsto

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

### Estensioni

**Aggiungi altri agenti:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Test in batch:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Tempo stimato
- **Prima esecuzione:** 3-5 minuti
- **Esecuzioni successive:** 1-2 minuti per domanda

---

## Sessione 06: instradamento dei modelli basato sull'intento

### Obiettivo
Instrada in modo intelligente i prompt verso modelli specializzati in base all'intento rilevato.

### Configurazione rapida

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Nota:** La sessione 06 usa per impostazione predefinita modelli CPU per garantire la massima compatibilità.

### Esecuzione del taccuino

1. **Apri** `session06_models_router.ipynb`
2. **Riavvia il kernel**
3. **Esegui tutte le celle** in ordine

### Configurazione principale

**Catalogo predefinito (Modelli CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternativa (Modelli GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Rilevamento dell'intento

Il router usa espressioni regolari per rilevare l'intento:

| Intento | Esempi di pattern | Instradato a |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Tutto il resto | qwen3-0.6b |

### Output previsto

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

### Personalizzazione

**Aggiungi un intento personalizzato:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Abilita il tracciamento dei token:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Passaggio ai modelli GPU

Se hai almeno 8 GB di VRAM:

1. In **Cella #6**, commenta il catalogo CPU
2. Rimuovi il commento dal catalogo GPU
3. Carica i modelli GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Riavvia il kernel e riesegui il taccuino

### Tempo stimato
- **Prima esecuzione:** 5-10 minuti (caricamento dei modelli)
- **Esecuzioni successive:** 30-60 secondi per test

---

## Variabili di ambiente

### Configurazione globale

Imposta prima di avviare Jupyter/VS Code:

**Windows (Prompt dei comandi):**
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

### Configurazione nel taccuino

Imposta all'inizio di qualsiasi taccuino:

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

## Comandi comuni

### Gestione del servizio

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

### Gestione dei modelli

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

### Test degli endpoint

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

### Comandi diagnostici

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

## Procedure consigliate

### Prima di avviare qualsiasi taccuino

1. **Controlla che il servizio sia in esecuzione:**
   ```bash
   foundry server status
   ```

2. **Verifica che i modelli siano caricati:**
   ```bash
   foundry model list
   ```

3. **Riavvia il kernel del taccuino** se lo esegui di nuovo

4. **Cancella tutti gli output** per un'esecuzione pulita

### Gestione delle risorse

1. **Usa i modelli CPU per impostazione predefinita** per garantire la compatibilità
2. **Passa ai modelli GPU** solo se hai almeno 8 GB di VRAM
3. **Chiudi le altre applicazioni GPU** prima dell'esecuzione
4. **Mantieni il servizio in esecuzione** tra una sessione del taccuino e l'altra
5. **Monitora l'utilizzo delle risorse** con Gestione attività / nvidia-smi

### Risoluzione dei problemi

1. **Controlla sempre prima il servizio** prima di eseguire il debug del codice
2. **Riavvia il kernel** se rilevi una configurazione obsoleta
3. **Esegui di nuovo le celle diagnostiche** dopo ogni modifica
4. **Controlla che i nomi dei modelli** corrispondano a quelli caricati
5. **Verifica che la porta dell'endpoint** corrisponda allo stato del servizio

---

## Riferimento rapido: alias dei modelli

### Modelli comuni

| Alias | Dimensioni | Ideale per | RAM/VRAM | Varianti |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Chat generica, riepiloghi | 4-6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Generazione e refactoring del codice | 3-5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Attività generiche, efficiente | 3-4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Veloce, poche risorse | 2-3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Classificazione, uso minimo di risorse | 1-2 GB | `-cpu`, `-cuda-gpu` |

### Nomi delle varianti

- **Nome di base** (ad es., `phi-4-mini`): seleziona automaticamente la variante più adatta al tuo hardware
- **`-cpu`**: Ottimizzato per CPU, funziona ovunque
- **`-cuda-gpu`**: Ottimizzato per GPU NVIDIA, richiede almeno 8 GB di VRAM
- **`-npu`**: Ottimizzato per NPU Qualcomm, richiede i driver NPU

**Consiglio:** Usa i nomi di base (senza suffisso) e lascia che Foundry Local selezioni automaticamente la variante più adatta.

---

## Indicatori di esito positivo

La configurazione è pronta quando vedi:

✅ `foundry server status` mostra "running"
✅ `foundry model list` mostra i modelli richiesti
✅ Servizio raggiungibile all'endpoint corretto
✅ Il controllo dello stato restituisce 200 OK
✅ Le celle diagnostiche del taccuino vengono superate
✅ Nessun errore di connessione nell'output

---

## Assistenza

### Documentazione
- **Repository principale**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Riferimento CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Risoluzione dei problemi**: Consulta `troubleshooting.md` in questa directory

### Problemi su GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Ultimo aggiornamento:** 8 ottobre 2025
**Versione:** Taccuini del workshop 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->