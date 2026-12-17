# Notebook del workshop - Guida alla risoluzione dei problemi

## Indice

- [Problemi comuni e soluzioni](#common-issues-and-solutions)
- [Problemi specifici della sessione 04](#session-04-specific-issues)
- [Problemi specifici della sessione 05](#session-05-specific-issues)
- [Problemi specifici della sessione 06](#session-06-specific-issues)
- [Problemi specifici dell'hardware](#hardware-specific-issues)
- [Comandi diagnostici](#diagnostic-commands)
- [Richiedere assistenza](#getting-help)

---

## Problemi comuni e soluzioni

### 🔴 Memoria CUDA esaurita

**Messaggio di errore:**
```
CUDA failure 2: out of memory
```

**Causa principale:** La GPU non dispone di VRAM sufficiente per caricare il modello.

**Soluzioni:**

#### Opzione 1: usare varianti per CPU (Consigliato)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Opzione 2: usare modelli più piccoli sulla GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Opzione 3: liberare memoria della GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Opzione 4: aumentare la memoria della GPU (se possibile)
- Chiudi le schede del browser, gli editor video o altre app che usano la GPU
- Riduci gli effetti visivi di Windows
- Usa la GPU dedicata, se hai una GPU integrata e una dedicata

---

### 🔴 APIConnectionError: errore di connessione

**Messaggio di errore:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Causa principale:** Il servizio Foundry Local non è in esecuzione o non è accessibile.

**Soluzioni:**

#### Passaggio 1: controllare lo stato del servizio
```bash
foundry server status
```

#### Passaggio 2: avviare il servizio se è arrestato
```bash
foundry server start
```

#### Passaggio 3: verificare l'endpoint
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Passaggio 4: caricare i modelli richiesti
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Passaggio 5: riavviare il kernel del notebook
Dopo aver avviato il servizio e caricato i modelli, riavvia il kernel del notebook ed esegui di nuovo tutte le celle.

---

### 🔴 Modello non trovato nel catalogo

**Messaggio di errore:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Causa principale:** Il modello non è stato scaricato o caricato in Foundry Local.

**Soluzioni:**

#### Opzione 1: scaricare e caricare i modelli
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Opzione 2: usare la modalità di selezione automatica
Aggiorna CATALOG per usare i nomi dei modelli di base (senza `-cpu` suffisso):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK selezionerà automaticamente la variante migliore (CPU, GPU o NPU) per il tuo hardware.

---

### 🔴 HttpResponseError: 500 - Caricamento del modello non riuscito

**Messaggio di errore:**
```
HttpResponseError: 500 - Failed loading model
```

**Causa principale:** Il file del modello è danneggiato o incompatibile con l'hardware.

**Soluzioni:**

#### Scarica di nuovo il modello
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Usa una variante diversa
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: nessun modulo trovato

**Messaggio di errore:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Causa principale:** Il pacchetto foundry-local-sdk non è installato.

**Soluzioni:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🐌 Prima richiesta lenta

**Sintomo:** La prima generazione richiede oltre 30 secondi, mentre le richieste successive sono veloci.

**Causa principale:** È un comportamento normale: alla prima richiesta il servizio carica il modello in memoria.

**Soluzioni:**

#### Precarica i modelli
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Mantieni il servizio in esecuzione
```bash
# Start service manually and leave it running
foundry server start
```

---

## Problemi specifici della sessione 04

### Configurazione della porta errata

**Problema:** Il notebook usa un endpoint obsoleto o errato.

**Soluzione:**

1. Controlla quale endpoint sta usando Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Aggiorna la cella 10 del notebook:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Riavvia il kernel ed esegui di nuovo le celle 6, 8, 10, 12, 16, 20, 22

---

### Selezione del modello errata

**Problema:** Il notebook mostra gpt-oss-20b o qwen2.5-7b invece di qwen2.5-1.5b

**Soluzione:**

1. Riavvia il kernel del notebook (cancella lo stato delle vecchie variabili)
2. Esegui di nuovo la cella 10 (Imposta gli alias dei modelli)
3. Esegui di nuovo la cella 12 (Visualizza la configurazione)
4. **Verifica:** La cella 12 dovrebbe mostrare `LLM Model: qwen2.5-1.5b`

---

### La cella diagnostica non riesce

**Problema:** La cella 16 mostra "❌ Servizio Foundry Local non trovato!"

**Soluzione:**

1. Verifica che il servizio sia in esecuzione:
```bash
foundry server status
```

2. Verifica manualmente l'endpoint:
```bash
curl http://localhost:<port>/v1/models
```

3. Se curl funziona ma il notebook no:
   - Riavvia il kernel del notebook
   - Esegui di nuovo le celle nell'ordine: 6, 8, 10, 12, 14, 16

4. Se curl non funziona:
   - Avvia il servizio: `foundry server start`
   - Carica i modelli: `foundry run phi-4-mini` e `foundry run qwen2.5-1.5b`

---

### Controllo preliminare non riuscito

**Problema:** La cella 20 mostra errori di connessione nonostante il controllo diagnostico sia riuscito

**Soluzione:**

1. Controlla che i modelli siano caricati:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Se mancano dei modelli:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Esegui di nuovo la cella 20 dopo aver caricato i modelli

---

### Confronto non riuscito: valori None

**Problema:** La cella 22 viene eseguita, ma mostra la latenza come None

**Soluzione:**

1. Controlla prima che il controllo preliminare sia riuscito (Cella 20)
2. Esegui di nuovo la cella 22: potrebbe essere necessario riscaldare i modelli alla prima richiesta
3. Verifica che entrambi i modelli siano caricati: `foundry model list`

---

## Problemi specifici della sessione 05

### L'agente usa il modello sbagliato

**Problema:** L'agente non usa il modello previsto

**Soluzione:**

Verifica la configurazione:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Riavvia il kernel se i modelli non sono corretti.

---

### Overflow del contesto di memoria

**Problema:** Le risposte dell'agente peggiorano nel tempo

**Soluzione:** È già gestito automaticamente: gli agenti conservano in memoria solo gli ultimi 6 messaggi.

---

## Problemi specifici della sessione 06

### Confusione tra modelli CPU e GPU

**Problema:** Si verificano errori CUDA usando la configurazione predefinita

**Soluzione:** La configurazione predefinita ora usa modelli per CPU. Se visualizzi errori CUDA:

1. Verifica che sia in uso il catalogo CPU predefinito:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Riavvia il kernel ed esegui di nuovo tutte le celle

---

### Rilevamento dell'intento non funzionante

**Problema:** I prompt vengono indirizzati ai modelli sbagliati

**Soluzione:**

Verifica il rilevamento dell'intento:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Aggiorna RULES se è necessario modificare i modelli.

---

## Problemi specifici dell'hardware

### GPU NVIDIA

**Controlla lo stato della GPU:**
```bash
nvidia-smi
```

**Problemi comuni:**
- **Driver obsoleto**: Aggiorna i driver NVIDIA
- **Versione di CUDA non corrispondente**: Reinstalla Foundry Local
- **Memoria della GPU frammentata**: Riavvia il sistema

### NPU Qualcomm

**Controlla lo stato della NPU:**
```bash
foundry device info
```

**Problemi comuni:**
- **Driver della NPU non installati**: Installa i driver della NPU Qualcomm
- **Variante NPU non disponibile**: Usa la variante CPU
- **Versione di Windows troppo obsoleta**: Aggiorna all'ultima versione di Windows 11

### Sistemi con sola CPU

**Modelli consigliati:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Suggerimenti sulle prestazioni:**
- Usa i modelli più piccoli
- Riduci max_tokens
- Abbi pazienza durante la prima richiesta

---

## Comandi diagnostici

### Controlla tutto
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### In Python
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## Richiedere assistenza

### 1. Controlla i log
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Problemi su GitHub
- Cerca tra i problemi esistenti: https://github.com/microsoft/Foundry-Local/issues
- Crea un nuovo problema includendo:
  - Messaggio di errore (testo completo)
  - Output di `foundry server status`
  - Output di `foundry --version`
  - GPU/informazioni NPU (nvidia-smi, ecc.)
  - Passaggi per riprodurre il problema

### 3. Documentazione
- **Repository principale**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Riferimento CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Risoluzione dei problemi**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Elenco di controllo per le soluzioni rapide

Quando qualcosa non funziona, prova questi passaggi nell'ordine indicato:

- [ ] Verifica che il servizio sia in esecuzione: `foundry server status`
- [ ] Riavvia il servizio: `foundry server stop && foundry server start`
- [ ] Verifica che il modello esista: `foundry model list | grep phi-4-mini`
- [ ] Carica i modelli richiesti: `foundry run phi-4-mini`
- [ ] Controlla la memoria della GPU: `nvidia-smi` (se NVIDIA)
- [ ] Usa un alias di base compatibile con la CPU, ad esempio `qwen3-0.6b`; lascia che il catalogo selezioni la variante
- [ ] Riavvia il kernel del notebook
- [ ] Cancella gli output del notebook ed esegui di nuovo tutte le celle
- [ ] Reinstalla SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Riavvia il sistema (come ultima risorsa)

---

## Suggerimenti per la prevenzione

### Procedure consigliate

1. **Controlla sempre prima il servizio:**
   ```bash
   foundry server status
   ```

2. **Usa per impostazione predefinita le varianti CPU:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Precarica i modelli prima di eseguire i notebook:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Mantieni il servizio in esecuzione:**
   - Non arrestare e/avviare il servizio senza necessità
   - Lascialo in esecuzione in background tra una sessione e l'altra

5. **Monitora le risorse:**
   - Controlla la memoria della GPU prima di procedere
   - Chiudi le applicazioni GPU non necessarie
   - Usa Gestione attività / nvidia-smi

6. **Aggiorna regolarmente:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Ultimo aggiornamento:** 8 ottobre 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->