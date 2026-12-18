# Guida all’integrazione di Open WebUI e Foundry Local

Questa guida mostra come collegare Open WebUI a Microsoft Foundry Local per ottenere un’interfaccia professionale simile a ChatGPT, basata sui modelli di IA locali.

## Panoramica

Open WebUI offre un’interfaccia di chat moderna e intuitiva, collegabile a qualsiasi API compatibile con OpenAI. Collegandola a Foundry Local, otterrai:

- **Interfaccia professionale**: Interfaccia simile a ChatGPT con un design moderno
- **Privacy locale**: Tutta l’elaborazione avviene sul tuo dispositivo
- **Cambio di modello**: Passaggio semplice tra diversi modelli locali
- **Cronologia delle conversazioni**: Cronologia chat e contesto persistenti
- **Caricamento di file**: Funzionalità di analisi dei documenti ed elaborazione dei file
- **Profili personalizzati**: Personalizzazione dei prompt di sistema e dei ruoli

## Prerequisiti

### Software necessario

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Caricare un modello

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Configurazione rapida (Consigliata)

### Passaggio 1: eseguire Open WebUI con Docker

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### Passaggio 2: configurazione iniziale

1. **Apri il browser**: Vai all’indirizzo `http://localhost:3000`
2. **Crea un account**: Configura l’utente amministratore (il primo utente diventa amministratore)
3. **Verifica la connessione**: I modelli dovrebbero apparire automaticamente nel menu a discesa

### Passaggio 3: testare la connessione

1. Seleziona il modello dal menu a discesa (ad es. «qwen3-0.6b»)
2. Scrivi un messaggio di prova: «Ciao! Puoi presentarti? »
3. Dovresti vedere una risposta in streaming dal tuo modello locale

## Configurazione avanzata

### Variabili d’ambiente

| Variabile | Scopo | Predefinito | Esempio |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Endpoint di Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Chiave API (obbligatoria, ma non utilizzata in locale) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Chiave di crittografia della sessione | generata automaticamente | `your-secret-key` |
| `ENABLE_SIGNUP` | Consenti la registrazione di nuovi utenti | `True` | `False` |

### Configurazione manuale (Alternativa)

Se le variabili d’ambiente non funzionano, configura manualmente:

1. **Apri le impostazioni**: Fai clic su Impostazioni (icona a forma di ingranaggio)
2. **Vai a Connessioni**: Impostazioni → Connessioni → OpenAI
3. **Imposta i dettagli dell’API**:
   - URL di base dell’API: `http://host.docker.internal:<port>/v1`
   - Chiave API: `foundry-local-key` (va bene qualsiasi valore)
4. **Salva e verifica**: Fai clic su «Salva», quindi prova con un modello

### Archiviazione persistente dei dati

Per conservare le conversazioni e le impostazioni:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Risoluzione dei problemi

### Problemi di connessione

**Problema**: "Connessione rifiutata» oppure i modelli non vengono caricati

**Soluzioni**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### Il modello non appare

**Problema**: Open WebUI non mostra modelli nel menu a discesa

**Passaggi di debug**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Soluzione**: Assicurati che il modello sia stato caricato correttamente:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Problemi di rete Docker

**Problema**: `host.docker.internal` non viene risolto

**Soluzione per Windows**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**Alternativa**: Trova l’indirizzo IP della tua macchina:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Problemi di prestazioni

**Risposte lente**:
1. Verifica che il modello utilizzi l’accelerazione GPU: `foundry model ls`
2. Verifica che le risorse di sistema siano sufficienti (RAM/memoria GPU)
3. Per i test, valuta l’uso di un modello più piccolo

**Problemi di memoria**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Guida all’uso

### Chat di base

1. **Seleziona un modello**: Scegli dal menu a discesa (mostra i modelli di Foundry Local)
2. **Scrivi un messaggio**: Usa il campo di testo in basso
3. **Invia**: Premi Invio oppure fai clic sul pulsante Invia
4. **Visualizza la risposta**: Vedi la risposta in streaming in tempo reale

### Funzionalità avanzate

**Caricamento di file**:
1. Fai clic sull’icona della graffetta
2. Carica un documento (PDF, TXT ecc.)
3. Fai domande sul contenuto
4. Il modello analizzerà il documento e risponderà in base al suo contenuto

**Prompt di sistema personalizzati**:
1. Impostazioni → Personalizzazione
2. Imposta un prompt di sistema personalizzato
3. Crea una personalità coerente per l’IA/comportamento

**Gestione delle conversazioni**:
- **Nuova chat**: Fai clic su «+» per iniziare una nuova conversazione
- **Cronologia chat**: Accedi alle conversazioni precedenti dalla barra laterale
- **Esporta**: Scarica la cronologia della chat come testo/JSON

**Confronto tra modelli**:
1. Apri più schede del browser con la stessa istanza di Open WebUI
2. Seleziona modelli diversi in ciascuna scheda
3. Confronta le risposte agli stessi prompt

### Modelli di integrazione

**Flusso di lavoro di sviluppo**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## Distribuzione in produzione

### Configurazione sicura

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### Configurazione multiutente

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### Monitoraggio e registrazione

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Pulizia

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## Passaggi successivi

### Idee per miglioramenti

1. **Modelli personalizzati**: Aggiungi i tuoi modelli ottimizzati a Foundry Local
2. **Integrazione API**: Collegati ad API esterne tramite le funzioni di Open WebUI
3. **Elaborazione dei documenti**: Configura pipeline RAG avanzate
4. **Multimodalità**: Configura modelli di visione per l’analisi delle immagini

### Considerazioni sulla scalabilità

- **Bilanciamento del carico**: Più istanze di Foundry Local dietro un proxy inverso
- **Instradamento dei modelli**: Modelli diversi per casi d’uso diversi
- **Gestione delle risorse**: Ottimizzazione della memoria GPU per utenti simultanei
- **Strategia di backup**: Backup regolare dei dati delle conversazioni e delle configurazioni

## Riferimenti

- [Documentazione di Open WebUI](https://docs.openwebui.com/)
- [Repository GitHub di Open WebUI](https://github.com/open-webui/open-webui)
- [Documentazione di Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Guida all’installazione di Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->