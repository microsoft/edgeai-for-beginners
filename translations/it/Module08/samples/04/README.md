# Esempio 04: applicazioni di chat per la produzione con Chainlit

Un esempio completo che illustra diversi approcci alla creazione di applicazioni di chat pronte per la produzione usando Microsoft Foundry Local, con interfacce web moderne, risposte in streaming e tecnologie browser all’avanguardia.

## Contenuti inclusi

- **🚀 App di chat Chainlit** (`app.py`): applicazione di chat pronta per la produzione con streaming
- **🌐 Demo WebGPU** (`webgpu-demo/`): inferenza IA nel browser con accelerazione hardware
- **🎨 Integrazione con Open WebUI** (`open-webui-guide.md`): interfaccia professionale simile a ChatGPT
- **📚 Notebook didattico** (`chainlit_app.ipynb`): materiali interattivi per l’apprendimento

## Avvio rapido

### 1. Applicazione di chat Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Si apre all’indirizzo: `http://localhost:8080`

### 2. Demo WebGPU nel browser

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Si apre all’indirizzo: `http://localhost:5173`

### 3. Configurazione di Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Si apre all’indirizzo: `http://localhost:3000`

## Modelli architetturali

### Matrice decisionale: locale o cloud

| Scenario | Consiglio | Motivo |
|----------|----------------|--------|
| **Dati sensibili per la privacy** | 🏠 Locale (Foundry) | I dati non escono mai dal dispositivo |
| **Ragionamento complesso** | ☁️ Cloud (Azure OpenAI) | Accesso a modelli più grandi |
| **Chat in tempo reale** | 🏠 Locale (Foundry) | Latenza ridotta, risposte più rapide |
| **Analisi di documenti** | 🔄 Ibrido | Locale per l’estrazione, cloud per l’analisi |
| **Generazione di codice** | 🏠 Locale (Foundry) | Privacy e modelli specializzati |
| **Attività di ricerca** | ☁️ Cloud (Azure OpenAI) | È necessaria una base di conoscenze ampia |

### Confronto tra tecnologie

| Tecnologia | Caso d’uso | Vantaggi | Svantaggi |
|------------|----------|------|------|
| **Chainlit** | Sviluppatori Python, prototipazione rapida | Configurazione semplice, supporto allo streaming | Solo Python |
| **WebGPU** | Privacy massima, scenari offline | Nativo del browser, non richiede server | Dimensioni dei modelli limitate |
| **Open WebUI** | Distribuzione in produzione, team | Interfaccia professionale, gestione utenti | Richiede Docker |

## Prerequisiti

- **Foundry Local**: Installato e in esecuzione ([Scarica](https://aka.ms/foundry-local-installer))
- **Python**: Dalla versione 3.11 alla 3.13 con ambiente virtuale
- **Chainlit**: 2.12.0, installato da `Module08/requirements.txt`
- **Modello**: Un modello locale compatibile, ad esempio `qwen3-0.6b`
- **Browser**: Chrome/Edge con supporto WebGPU per le demo
- **Docker**: Per Open WebUI (facoltativo)

## Installazione e configurazione

### 1. Configurazione dell’ambiente Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configurazione di Foundry Local

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## Applicazioni di esempio

### Applicazione di chat Chainlit

**Funzionalità:**
- 🚀 **Streaming in tempo reale**: I token vengono visualizzati man mano che sono generati
- 🛡️ **Gestione degli errori robusta**: Degradazione graduale e ripristino
- 🎨 **Interfaccia moderna**: Interfaccia di chat professionale pronta all’uso
- 🔧 **Configurazione flessibile**: Variabili d’ambiente e rilevamento automatico
- 📱 **Design adattivo**: Funziona su computer desktop e dispositivi mobili

**Avvio rapido:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### Demo WebGPU nel browser

**Funzionalità:**
- 🌐 **IA nativa del browser**: Non richiede un server, viene eseguita interamente nel browser
- ⚡ **Accelerazione WebGPU**: Accelerazione hardware quando disponibile
- 🔒 **Privacy massima**: I dati non escono mai dal dispositivo
- 🎯 **Nessuna installazione**: Funziona in qualsiasi browser compatibile
- 🔄 **Fallback graduale**: Usa la CPU se WebGPU non è disponibile

**Esecuzione:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Integrazione con Open WebUI

**Funzionalità:**
- 🎨 **Interfaccia simile a ChatGPT**: Interfaccia professionale e familiare
- 👥 **Supporto multiutente**: Account utente e cronologia delle conversazioni
- 📁 **Elaborazione dei file**: Carica e analizza documenti
- 🔄 **Cambio di modello**: Passaggio semplice da un modello all’altro
- 🐳 **Distribuzione con Docker**: Configurazione containerizzata pronta per la produzione

**Configurazione rapida:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Riferimento alla configurazione

### Variabili d’ambiente

| Variabile | Descrizione | Valore predefinito | Esempio |
|----------|-------------|---------|----------|
| `MODEL` | Alias del modello da usare | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Endpoint Foundry Local | Rilevato automaticamente | `http://localhost:<port>` |
| `API_KEY` | Chiave API (facoltativa per l’uso locale) | `""` | `your-api-key` |

## Risoluzione dei problemi

### Problemi comuni

**Applicazione Chainlit:**

1. **Servizio non disponibile:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Conflitti di porte:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Problemi con l’ambiente Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Demo WebGPU:**

1. **WebGPU non supportato:**
   - Aggiorna a Chrome/Edge 113 o versione successiva
   - Attiva WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Controlla lo stato della GPU: `chrome://gpu`
   - La demo passerà automaticamente alla CPU

2. **Errori durante il caricamento del modello:**
   - Assicurati di disporre di una connessione Internet per scaricare il modello
   - Controlla nella console del browser la presenza di errori CORS
   - Verifica di usare HTTP per la distribuzione (non file://)

**Open WebUI:**

1. **Connessione rifiutata:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **I modelli non vengono visualizzati:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Elenco di verifica

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## Uso avanzato

### Ottimizzazione delle prestazioni

**Chainlit:**
- Usa lo streaming per migliorare le prestazioni percepite
- Implementa il pooling delle connessioni per gestire un’elevata concorrenza
- Memorizza nella cache le risposte del modello per le richieste ripetute
- Monitora l’utilizzo della memoria con cronologie di conversazione estese

**WebGPU:**
- Usa WebGPU per ottenere la massima privacy e velocità
- Implementa la quantizzazione del modello per ridurne le dimensioni
- Usa Web Workers per l’elaborazione in background
- Memorizza i modelli compilati nella cache del browser

**Open WebUI:**
- Usa volumi persistenti per la cronologia delle conversazioni
- Configura i limiti delle risorse per il container Docker
- Definisci strategie di backup per i dati degli utenti
- Configura un proxy inverso per terminare SSL

### Modelli di integrazione

**Ibrido: locale/cloud:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**Pipeline multimodale:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## Distribuzione in produzione

### Considerazioni sulla sicurezza

- **Chiavi API**: Usa variabili d’ambiente, non inserirle mai direttamente nel codice
- **Rete**: Usa HTTPS in produzione e valuta una VPN per l’accesso del team
- **Controllo degli accessi**: Implementa l’autenticazione per Open WebUI
- **Privacy dei dati**: Verifica quali dati restano in locale e quali vengono inviati al cloud
- **Aggiornamenti**: Mantieni aggiornati Foundry Local e i container

### Monitoraggio e manutenzione

- **Controlli di integrità**: Implementa il monitoraggio degli endpoint
- **Registrazione**: Centralizza i log di tutti i componenti
- **Metriche**: Monitora tempi di risposta, tassi di errore e utilizzo delle risorse
- **Backup**: Esegui regolarmente il backup dei dati delle conversazioni e delle configurazioni

## Riferimenti e risorse

### Documentazione
- [Documentazione di Chainlit](https://docs.chainlit.io/) - Guida completa al framework
- [Documentazione di Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Documentazione ufficiale Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Integrazione WebGPU
- [Documentazione di Open WebUI](https://docs.openwebui.com/) - Configurazione avanzata

### File di esempio
- [`app.py`](../../../../../Module08/samples/04/app.py) - Applicazione Chainlit per la produzione
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Notebook didattico
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Inferenza IA nel browser
- [`open-webui-guide.md`](./open-webui-guide.md) - Configurazione completa di Open WebUI

### Esempi correlati
- [Documentazione della sessione 4](../../04.CuttingEdgeModels.md) - Guida completa alla sessione
- [Esempi di Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Esempi ufficiali

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->