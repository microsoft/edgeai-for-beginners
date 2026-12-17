# Demo di WebGPU + ONNX Runtime

Questa demo mostra come eseguire modelli di IA direttamente nel browser usando WebGPU per l'accelerazione hardware e ONNX Runtime Web.

## Cosa mostra questa demo

- **IA basata sul browser**: Esegui i modelli interamente nel browser
- **Accelerazione WebGPU**: Inferenza con accelerazione hardware quando disponibile
- **Privacy prima di tutto**: Nessun dato lascia il tuo dispositivo
- **Nessuna installazione**: Funziona in qualsiasi browser compatibile
- **Fallback automatico**: Passa alla CPU se WebGPU non è disponibile

## Requisiti

**Compatibilità del browser:**
- Chrome/Edge 113+ con WebGPU abilitato
- Verifica lo stato di WebGPU: `chrome://gpu`
- Abilita WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Esecuzione della demo

### Opzione 1: server locale (Consigliato)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Opzione 2: Live Server di VS Code

1. Installa l'estensione "Live Server" in VS Code
2. Fai clic con il pulsante destro `index.html` → "Apri con Live Server"
3. La demo si apre automaticamente nel browser

## Cosa vedrai

1. **Rilevamento di WebGPU**: Verifica la compatibilità del browser
2. **Caricamento del modello**: Scarica e inizializza il classificatore MNIST
3. **Esecuzione dell'inferenza**: Esegue una previsione sui dati di esempio
4. **Metriche delle prestazioni**: Mostra il tempo di caricamento e la velocità di inferenza
5. **Visualizzazione dei risultati**: Attendibilità della previsione e risultati grezzi

## Prestazioni previste

| Provider di esecuzione | Caricamento del modello | Inferenza | Note |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2-5 s | ~10-50 ms | Accelerazione hardware |
| **CPU (WASM)** | ~2-5 s | ~50-200 ms | Fallback software |

## Risoluzione dei problemi

**WebGPU non disponibile:**
- Aggiorna Chrome/Edge 113+
- Abilita WebGPU in `chrome://flags`
- Verifica che i driver della GPU siano aggiornati
- La demo passerà automaticamente alla CPU

**Errori di caricamento:**
- Assicurati di usare un server HTTP (non file://)
- Verifica la connessione di rete per scaricare il modello
- Verifica che CORS non blocchi il modello ONNX

**Problemi di prestazioni:**
- WebGPU offre un notevole aumento di velocità rispetto alla CPU
- La prima esecuzione potrebbe essere più lenta a causa del download del modello
- Le esecuzioni successive usano la cache del browser

## Integrazione con Foundry Local

Questa demo WebGPU affianca Foundry Local mostrando:

- **Inferenza lato client** per la massima privacy
- **Funzionalità offline** quando Internet non è disponibile  
- **Distribuzione edge** per ambienti con risorse limitate
- **Architetture ibride** che combinano inferenza locale e sul server

Per le applicazioni di produzione, considera di:
- Usare Foundry Local per l'inferenza lato server
- Usare WebGPU per la pre-elaborazione lato client/post-elaborazione
- Implementare un instradamento intelligente tra inferenza locale/inferenza remota

## Dettagli tecnici

**Modello utilizzato:**
- Classificatore di cifre MNIST (Formato ONNX)
- Input: immagini in scala di grigi 28x28
- Output: distribuzione di probabilità a 10 classi
- Dimensione: ~500 KB (download rapido)

**ONNX Runtime Web:**
- Provider di esecuzione WebGPU per l'accelerazione GPU
- Provider di esecuzione WASM per il fallback CPU
- Ottimizzazione automatica e ottimizzazione del grafo

**API del browser:**
- WebGPU per l'accesso all'hardware
- Web Workers per l'elaborazione in background (miglioramento futuro)
- WebAssembly per calcoli efficienti

## Prossimi passi

- Prova con modelli ONNX personalizzati
- Implementa il caricamento e la classificazione di immagini reali
- Aggiungi l'inferenza in streaming per modelli più grandi
- Integra con fotocamera/input del microfono

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->