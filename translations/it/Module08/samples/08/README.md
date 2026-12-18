# Esempio di chat per Windows 11 - Foundry Local

Questo esempio Electron fornisce una piccola interfaccia desktop di chat per un modello in esecuzione
sul computer. Electron combina un'interfaccia web con un'applicazione desktop.
Inizia qui per esplorare il caricamento dei modelli, le richieste di chat e un bridge limitato
tra l'interfaccia e il processo principale dell'applicazione.

L'esempio usa l'SDK JavaScript di Foundry Local **2.5.0**. Avvia il servizio HTTP locale opzionale dell'SDK
e invia richieste compatibili con OpenAI usando l'ID del modello **risolto
ID**, non l'alias del catalogo. Non usa un modello cloud né richiede una chiave cloud.

## Prerequisiti

Usa Windows 11 su hardware x64 o ARM64, con almeno 8 GB di RAM e 10 GB di spazio libero
di archiviazione. I modelli più grandi richiedono più memoria. È necessario l'accesso a Internet per installare
le dipendenze e scaricare un modello; le risposte vengono generate localmente.

Installa [Node.js 26 LTS](https://nodejs.org/en/download) con npm **11.21.3 o versione successiva**,
e Git. Per i controlli riportati di seguito sono stati usati Node.js 26.15.0 e npm 11.21.3. Il pacchetto
supporta Node.js 22.12 o versioni successive, ma usa una versione LTS supportata anziché una
versione fuori supporto. Electron è una dipendenza del progetto, quindi non è necessario installare
Electron globalmente.

Per i controlli facoltativi del catalogo da riga di comando, installa Foundry Local **2.5.0**
seguendo le istruzioni disponibili in [Foundry Local](https://foundrylocal.ai).
L'applicazione usa il proprio gestore SDK; avviare un server CLI separato non
configura l'endpoint dell'applicazione.

## Configurazione ed esecuzione

Apri PowerShell nel repository clonato, quindi passa alla directory dell'esempio.
Esegui i comandi successivi da questa directory, in modo che usino il manifest dell'esempio.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` installa le versioni esatte delle dipendenze indicate in `package-lock.json`. Il
manifest registra anche l'approvazione dello script d'installazione nativo di Foundry Local, esaminato
per le versioni recenti di npm. Questo esempio crea programmi d'installazione NSIS ed eseguibili
portatili, quindi non ha bisogno dei pacchetti del programma d'installazione Squirrel di electron-builder.
La `.npmrc` dell'esempio imposta `legacy-peer-deps=true`, impedendo a npm di installare automaticamente
questi pacchetti peer non utilizzati. Esegui i comandi npm da questa directory
in modo che npm applichi questa impostazione.

Al primo avvio vengono scaricati e caricati `qwen3-0.6b` prima dell'apertura della finestra.
L'operazione può richiedere diversi minuti. La disponibilità nel catalogo dipende dall'hardware
e può variare; la presenza di un modello locale nell'elenco non garantisce alcuna politica cloud relativa al ciclo di vita
o alla deprecazione.

Seleziona **Modello locale** e **Carica modello** per cambiare modello. Inserisci una domanda e
seleziona **Invia messaggio**. Le risposte appaiono al termine della generazione (questa interfaccia
non trasmette i token in streaming). **Nuova conversazione** cancella il contesto della chat corrente.
Anche il cambio di modello avvia una nuova conversazione.

### Versioni delle dipendenze

Il file di lock registra le versioni testate riportate di seguito (verificate il 13 dicembre 2026).
Electron e OpenAI usano intervalli con accento circonflesso nel manifest, consentendo gli aggiornamenti all'interno
della stessa versione principale quando aggiorni deliberatamente il file di lock. `npm ci`
continua a usare le versioni testate.

| Pacchetto | Versione testata | Ultima versione GA verificata |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Le ultime versioni GA, Electron 45.7.0 e OpenAI 7.74.0, non sono ancora state
convalidate con questo esempio. Non sono necessari pacchetti di anteprima. L'app usa
il modulo integrato di Node.js `crypto.randomUUID()` anziché una dipendenza UUID separata.

## Come è strutturato l'esempio

Il renderer è la pagina web visualizzata all'interno di Electron. Non può accedere a Node.js né
direttamente al modello. Lo script preload espone un insieme limitato di metodi di
comunicazione (IPC) per consentire alla pagina di richiedere il caricamento dei modelli e la chat.

```text
08/
|-- README.md
|-- .npmrc                      Skips unused Squirrel peer packages
|-- package.json
|-- package-lock.json           Exact dependency versions and integrity hashes
|-- electron.js                 Main process, SDK manager, chat and local storage
|-- preload.js                  Restricted IPC bridge
|-- src/
|   |-- index.html              Chat form and model selector
|   |-- styles.css              System-font light/dark styling
|   `-- app.js                  Renderer events and conversation context
|-- scripts/
|   `-- smoke.cjs               Isolated Electron and native SDK startup check
`-- __tests__/
    |-- external-links.test.js  External-link policy regression tests
    `-- setup.test.js           Setup and preload contract checks
```

L'SDK risolve l'alias del catalogo, scarica e carica il modello selezionato e
avvia il servizio web integrato. Il processo principale passa `model.id` al client OpenAI.
Gli handle dei modelli restano nel processo principale; solo le informazioni serializzabili sui modelli
attraversano il bridge IPC.

L'SDK OpenAI supporta ancora `chat.completions.create()`, che corrisponde all'endpoint di Foundry
Local `/v1/chat/completions` . L'aggiornamento del client non richiede di
passare questo esempio a un'API cloud. `electron-store` ora espone un'esportazione predefinita di un modulo ES
, a cui si accede come `.default` dal processo principale CommonJS.

## Sviluppo e creazione dei pacchetti

Usa la modalità di sviluppo per aprire gli strumenti di sviluppo di Electron. I test unitari usano il
runner di test integrato di Node.js e non richiedono un framework di test separato.

```powershell
npm run dev
npm test
npm run test:smoke
```

Il test di fumo apre l'applicazione reale con un profilo temporaneo per le impostazioni,
carica l'SDK nativo, controlla il catalogo e il bridge preload, quindi termina. Non
scarica un modello né genera una risposta e lascia inalterate le chat salvate.
I test unitari inviano inoltre una vera richiesta dell'SDK OpenAI a un server di test locale;
tale controllo non è un test di inferenza del modello. Non è configurato alcun comando
di lint JavaScript.

Crea i pacchetti su Windows per i target Windows, usando la stessa architettura del
computer su cui hai installato le dipendenze (x64 su x64, ARM64 su ARM64). La
fase di installazione dell'SDK prepara le librerie native per quel computer; non riutilizzare la sua
`node_modules` directory per un'architettura diversa. Viene usata l'icona predefinita di Electron;
non sono necessarie icone personalizzate né risorse per il programma d'installazione. L'archivio applicativo
(ASAR) è disabilitato in questo esempio, così i percorsi delle librerie native dell'SDK puntano a
file effettivamente presenti sul disco.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Il programma d'installazione non è firmato e questo esempio didattico non dispone di un servizio di pubblicazione
degli aggiornamenti né di una dipendenza da un programma di aggiornamento automatico. Non è un'applicazione
pronta per la produzione.

Su Windows 11 x64, l'installazione pulita, tutti i 10 test unitari/API, il test di fumo Electron
endpoint HTTP nativo `/v1/models` , la build non compressa e i pacchetti NSIS
e portatili hanno superato i controlli. Dopo l'aggiornamento delle dipendenze degli strumenti di compilazione descritto
di seguito, l'installazione pulita, i test unitari/API, il test di fumo, la build non compressa
e i pacchetti NSIS e portatili hanno superato di nuovo i controlli. La build non compressa
conteneva gli stessi file di prima dell'aggiornamento. Il download del modello e l'inferenza della chat,
l'installazione dell'eseguibile generato e il funzionamento su ARM64 non sono stati
convalidati.

### Override delle dipendenze degli strumenti di compilazione

electron-builder 26.18.1, l'ultima versione stabile, dipende da versioni di
`tar`, `glob` e `minimatch` per cui sono note vulnerabilità. Questi pacchetti sono usati solo
dagli strumenti di compilazione, non dall'applicazione in esecuzione. Il `overrides` campo
in `package.json` aggiorna il builder alle versioni più recenti già usate dalla
prossima versione principale di electron-builder:

| Override | Effetto |
| --- | --- |
| `@electron/asar` `^4.3.4` | Sostituisce `glob` 7 con `glob` 14.0.6 o versioni successive |
| `@electron/universal` `^3.0.6` | Usa ASAR 4; necessario solo per le build universali macOS |
| `minimatch` `^11.0.8` per `app-builder-lib` | Sostituisce il `minimatch` 10 |
| `tar` `^8.0.2` del builder con `app-builder-lib` | Il builder estrae gli strumenti di compilazione scaricati usando `tar` |

La voce `node-gyp` mantiene `node-gyp` alla versione `tar` 7. node-gyp 12.4.0, usato da
`@electron/rebuild` 4.2.1, non riesce a scaricare gli header di Node.js con `tar` 8.
node-gyp 13.2.0 aggiunge il supporto `tar` 8. Quando questa versione sarà disponibile, aggiungi un
`node-gyp` `^13.2.0` override, rimuovi la voce `tar` 7 e porta l'intervallo alla
`engines.node` versione compatibile con node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Questo esempio usa librerie native precompilate, quindi la creazione dei pacchetti non esegue node-gyp.

Esegui `npm audit` per controllare le vulnerabilità delle dipendenze. Il 13 dicembre 2026, l'audit completo
ha segnalato **1 vulnerabilità grave** : `tar` 7.5.24, usata solo da `node-gyp`
tramite `@electron/rebuild`. `npm audit --omit=dev` ha segnalato **zero vulnerabilità**. Non
eseguire `npm audit fix --force` alla cieca: può modificare la toolchain testata.

## Risoluzione dei problemi e archiviazione dei dati

Se l'avvio non riesce, l'applicazione mostra una finestra di dialogo d'errore. Controlla il messaggio,
lo spazio disponibile su disco, l'accesso alla rete per il download iniziale e il catalogo
dei modelli. Puoi esaminare gli alias disponibili con `foundry model list` se è installata la CLI
opzionale. Se l'alias predefinito non è disponibile, aggiorna il
`model` valore predefinito in `electron.js` prima del primo avvio.

Le impostazioni e la cronologia delle conversazioni sono memorizzate da `electron-store` nella directory dei dati dell'applicazione per utente di Electron. Questi dati
non sono **crittografati.**. La chiusura
dell'applicazione scarica il modello corrente dalla memoria e rilascia il relativo gestore SDK.
Non inserire informazioni sensibili in questo esempio didattico.

Se hai già avviato una versione precedente, modificare il valore predefinito nel codice sorgente non
sostituisce una selezione del modello salvata. A applicazione chiusa, fai una copia di backup e rimuovi
il file `config.json` dalla cartella `Foundry Local Chat` oppure
`foundry-local-chat-windows11` dalla directory `%APPDATA%` per reimpostare le impostazioni
e la cronologia. Il nome esatto della cartella dipende da come è stato avviato Electron.

Il passaggio al cloud, l'esportazione delle conversazioni, gli effetti Mica, gli aggiornamenti automatici e
i test end-to-end non sono implementati né configurati in questo esempio. La relativa
Content Security Policy blocca le connessioni di rete del renderer; le richieste al modello
vengono effettuate solo dal processo principale.

## Continua a imparare

Esplora [l'esempio 09](../09/README.md) per l'orchestrazione multi-agente oppure
[l'esempio 10](../10/README.md) per l'integrazione degli strumenti. Per le API dell'SDK, consulta la
[documentazione di Foundry Local JavaScript SDK v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->