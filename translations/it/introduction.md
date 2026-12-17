# Introduzione all’IA edge per principianti

![Introduzione all’IA edge](../../translated_images/it/cover.eb18d1b9605d754b.webp)

Benvenuti nel vostro percorso alla scoperta dell’ **intelligenza artificiale edge** : un approccio rivoluzionario che porta la potenza dell’IA direttamente dove vengono creati i dati e devono essere prese le decisioni. Questa introduzione fornisce le basi per capire perché l’IA edge rappresenta il futuro dell’elaborazione intelligente e come padroneggiarne l’implementazione.

## Che cos’è l’IA edge?

L’IA edge segna un cambiamento fondamentale rispetto alla tradizionale elaborazione dell’IA basata sul cloud: **intelligenza locale direttamente sul dispositivo**. Invece di inviare i dati a server distanti, l’IA edge elabora le informazioni direttamente sui dispositivi edge: smartphone, sensori IoT, apparecchiature industriali, veicoli autonomi e sistemi embedded.

### Il paradigma dell’IA edge

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Quando un’applicazione esegue l’inferenza localmente invece di chiamare un servizio cloud, può evitare il round trip di rete:
- **Latenza inferiore** quando il modello e i dati necessari sono disponibili localmente; il tempo di risposta effettivo dipende dal dispositivo e dal carico di lavoro
- **Maggiore controllo sui dati** poiché un’applicazione può elaborarli localmente anziché inviarli a un servizio cloud
- **Funzionamento offline** quando l’applicazione, il modello e le relative dipendenze non richiedono una connessione di rete
- **Meno trasferimento di dati** e potenzialmente minore uso di risorse di calcolo cloud, da bilanciare con i costi dell’hardware locale, dell’energia e della manutenzione

## Perché l’IA edge è importante oggi

### La combinazione perfetta di innovazioni

Tre tendenze tecnologiche si sono unite, rendendo l’IA edge non solo possibile, ma essenziale:

1. **Rivoluzione hardware**: I chipset moderni (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) integrano oggi l’accelerazione dell’IA in dispositivi compatti ed efficienti dal punto di vista energetico
2. **Ottimizzazione dei modelli**: Modelli linguistici di piccole dimensioni (SLM) possono ridurre i requisiti di distribuzione, ma la qualità e l’uso delle risorse dipendono dal modello, dall’attività, dall’hardware e dal metodo di ottimizzazione
3. **Domanda concreta**: I settori industriali richiedono un’IA istantanea, privata e affidabile, che le soluzioni cloud non possono offrire

### Fattori aziendali determinanti

**Privacy e conformità**
- Sanità: proteggere le informazioni dei pazienti e rispettare i requisiti applicabili all’organizzazione e alla distribuzione
- Finanza: applicare i requisiti di governance e residenza dei dati all’elaborazione delle transazioni
- Manifattura: proteggere i dati operativi e proprietari dagli accessi non autorizzati

**Requisiti prestazionali**
- Veicoli autonomi: decisioni in pochi millisecondi, fondamentali per la sicurezza
- Automazione industriale: controllo qualità in tempo reale e monitoraggio della sicurezza
- Videogiochi e AR/VR: le esperienze immersive richiedono una latenza impercettibile

**Efficienza economica**
- Telecomunicazioni: elaborazione locale di milioni di letture di sensori IoT
- Commercio al dettaglio: analisi in negozio senza costi elevati di banda
- Città intelligenti: intelligenza distribuita su migliaia di dispositivi

## Settori trasformati dall’IA edge

### 🏭 **Manifattura e Industria 4.0**
- **Manutenzione predittiva**: I modelli di IA sulle apparecchiature industriali prevedono i guasti prima che si verifichino
- **Controllo qualità**: Rilevamento dei difetti in tempo reale sulle linee di produzione
- **Monitoraggio della sicurezza**: Rilevamento immediato dei pericoli e intervento
- **Catena di approvvigionamento**: Gestione intelligente delle scorte in ogni nodo

**Esempio d’uso**: Un modello locale può analizzare i dati dei sensori delle apparecchiature e aiutare a individuare condizioni che un team di manutenzione dovrà verificare.

### 🏥 **Sanità e dispositivi medici**
- **Diagnostica per immagini**: Analisi di radiografie e risonanze magnetiche basata sull’IA presso il punto di cura
- **Monitoraggio dei pazienti**: Valutazione continua dello stato di salute tramite dispositivi indossabili
- **Assistenza chirurgica**: Guida in tempo reale durante gli interventi
- **Scoperta di farmaci**: Elaborazione locale di simulazioni molecolari

**Esempio d’uso**: Un flusso di lavoro di diagnostica per immagini può eseguire un modello vicino al dispositivo per aiutare a dare priorità alle immagini da sottoporre a valutazione clinica. Qualsiasi uso clinico richiede convalida e supervisione adeguate.

### 🚗 **Sistemi autonomi e trasporti**
- **Veicoli a guida autonoma**: Decisioni in una frazione di secondo per la navigazione e la sicurezza
- **Gestione del traffico**: Controllo intelligente degli incroci e del flusso del traffico
- **Gestione delle flotte**: Ottimizzazione dei percorsi e monitoraggio dello stato dei veicoli in tempo reale
- **Logistica**: Robot autonomi per magazzini e sistemi di consegna

**Esempio d’uso**: Un veicolo può elaborare localmente i dati dei sensori per supportare la navigazione e le funzioni di assistenza alla guida. I sistemi critici per la sicurezza richiedono una convalida rigorosa.

### 🏙️ **Città intelligenti e infrastrutture**
- **Sicurezza pubblica**: Rilevamento delle minacce e intervento di emergenza in tempo reale
- **Gestione dell’energia**: Ottimizzazione delle reti intelligenti e integrazione delle energie rinnovabili
- **Monitoraggio ambientale**: Monitoraggio della qualità dell’aria, dell’inquinamento acustico e del clima
- **Pianificazione urbana**: Analisi del flusso del traffico e ottimizzazione delle infrastrutture

**Esempio d’uso**: Un sistema di gestione del traffico può elaborare localmente i dati di telecamere o sensori e condividere solo le informazioni necessarie alla gestione del traffico.

### 📱 **Tecnologie consumer e dispositivi mobili**
- **IA sugli smartphone**: Fotografia migliorata, assistenti vocali e personalizzazione
- **Case intelligenti**: Sistemi intelligenti di automazione e sicurezza
- **Dispositivi indossabili**: Monitoraggio della salute e ottimizzazione dell’attività fisica
- **Videogiochi**: Miglioramento della grafica in tempo reale e ottimizzazione del gioco

**Esempio d’uso**: Telefoni e PC possono eseguire localmente modelli di immagini e linguistici per funzioni come il miglioramento delle immagini o la traduzione.

## Modelli linguistici di piccole dimensioni: il motore dell’IA edge

### Cosa sono i modelli linguistici di piccole dimensioni (SLM)?

I modelli linguistici di piccole dimensioni (SLM) sono modelli linguistici progettati o adattati per usare meno risorse rispetto a molti modelli linguistici di grandi dimensioni. Dimensioni e capacità variano da un modello all’altro:

- **Phi-4**: Un modello della famiglia con 14 miliardi di parametri, progettato per attività di ragionamento e linguaggio
- **Gemma 3**: La famiglia di modelli di Google, con dimensioni e capacità diverse a seconda delle varianti
- **Mistral**: Una famiglia di modelli linguistici; verificare la licenza del modello scelto e i requisiti di distribuzione
- **Qwen**: Una famiglia di modelli multilingue, con capacità e licenze che variano a seconda della versione

### I vantaggi degli SLM

| Caratteristica | Modelli linguistici di grandi dimensioni | Modelli linguistici di piccole dimensioni |
|------------|----------------------|----------------------|
| **Dimensioni** | Spesso grandi, ma variano a seconda del modello | Spesso più piccoli, ma variano a seconda del modello |
| **Memoria** | Dipende dal modello, dal contesto e dalla configurazione di esecuzione | Dipende dal modello, dalla quantizzazione, dal contesto e dal runtime |
| **Velocità di inferenza** | Da misurare per il modello e il carico di lavoro | Da misurare sul dispositivo di destinazione e per il carico di lavoro |
| **Distribuzione** | Solitamente ospitati su server | Possono essere eseguiti su PC, telefoni o dispositivi embedded che soddisfano i relativi requisiti |
| **Costi** | Possono includere costi ricorrenti di hosting e utilizzo | Evitano alcuni costi di inferenza nel cloud, ma richiedono comunque hardware locale ed energia |
| **Privacy** | La gestione dei dati dipende dal servizio e dalla configurazione | L’elaborazione locale può mantenere i dati sul dispositivo, se l’applicazione è configurata in tal senso |

### Verifica realistica delle prestazioni

Gli SLM possono svolgere attività utili su hardware con risorse limitate, ma non esiste un singolo valore di prestazioni valido per tutti i modelli e le attività. Confrontate i candidati usando prompt rappresentativi e misurate latenza, qualità e uso delle risorse sull’hardware previsto per la distribuzione.

A seconda del modello e del runtime, le applicazioni basate su SLM possono supportare conversazioni, assistenza nella programmazione, traduzione e riepilogo di documenti.

## Obiettivi di apprendimento

Al termine di questo corso EdgeAI per principianti, sarete in grado di:

### 🎯 **Conoscenze fondamentali**
- Comprendere i fattori tecnici e aziendali che spingono ad adottare l’IA edge
- Confrontare le architetture di IA edge e cloud e i relativi casi d’uso appropriati
- Individuare le caratteristiche e le capacità delle diverse famiglie di SLM
- Analizzare i requisiti hardware per la distribuzione dell’IA edge

### 🛠️ **Competenze tecniche**
- Distribuire SLM su diverse piattaforme (Windows, dispositivi mobili, sistemi embedded, architetture ibride cloud-edge)
- Ottimizzare i modelli per i vincoli dell’edge usando quantizzazione, pruning e compressione
- Implementare applicazioni di IA edge pronte per la produzione, con monitoraggio e scalabilità
- Creare sistemi multi-agente e framework per le chiamate di funzione per flussi di lavoro complessi

### 🏗️ **Implementazione pratica**
- Creare applicazioni di chat con selezione locale dei modelli e gestione delle conversazioni
- Sviluppare sistemi RAG (generazione aumentata dal recupero) con elaborazione locale dei documenti
- Creare router di modelli che scelgano in modo intelligente tra modelli di IA specializzati
- Progettare framework API con streaming, monitoraggio dello stato e gestione degli errori

### 🚀 **Distribuzione in produzione**
- Creare pipeline SLMOps per il controllo delle versioni, i test e la distribuzione dei modelli
- Implementare le migliori pratiche di sicurezza per le applicazioni di IA edge
- Progettare architetture scalabili che bilancino l’elaborazione edge e cloud
- Creare strategie di monitoraggio e manutenzione per i sistemi di IA edge in produzione

## Risultati di apprendimento

Al termine del corso, sarete in grado di:

### **Padronanza tecnica**
✅ **Distribuire soluzioni di IA edge pronte per la produzione** su piattaforme Windows, mobili ed embedded  
✅ **Valutare l’ottimizzazione dei modelli per i vincoli dell’edge**, inclusi gli effetti su dimensioni, latenza e qualità delle attività
✅ **Creare sistemi di agenti intelligenti** con chiamate di funzione e orchestrazione di più modelli  
✅ **Creare architetture ibride edge-cloud scalabili** per applicazioni aziendali

### **Applicazioni industriali**
✅ **Progettare soluzioni per la manifattura** per la manutenzione predittiva e il controllo qualità  
✅ **Sviluppare applicazioni sanitarie** con elaborazione dei dati dei pazienti conforme ai requisiti di privacy  
✅ **Creare sistemi automobilistici** per decisioni in tempo reale e sicurezza  
✅ **Creare infrastrutture per città intelligenti** per il monitoraggio del traffico, della sicurezza e dell’ambiente

### **Avanzamento di carriera**
✅ **Architetto di soluzioni EdgeAI**: Progettare strategie complete per l’IA edge  
✅ **Ingegnere ML (Specializzazione edge)**: Ottimizzare e distribuire modelli in ambienti edge  
✅ **Sviluppatore di IA per IoT**: Creare sistemi IoT intelligenti con elaborazione locale  
✅ **Sviluppatore di IA per dispositivi mobili**: Creare applicazioni mobili basate sull’IA con inferenza locale

## Struttura del corso

Questo corso segue un **percorso progressivo verso la padronanza**:

### **Fase 1: Fondamenti** (Moduli 01-02)
Costruire una comprensione concettuale ed esplorare le famiglie di modelli

### **Fase 2: Implementazione** (Moduli 03-04) 
Padroneggiare le tecniche di distribuzione e ottimizzazione

### **Fase 3: Produzione** (Moduli 05-06)
Apprendere SLMOps e i framework avanzati per agenti

### **Fase 4: Specializzazione** (Moduli 07-08)
Implementazione specifica per piattaforma ed esempi completi

## Indicatori di successo

Monitorate i vostri progressi con questi risultati concreti:

- **Progetti per il portfolio**: Completare e documentare una o più applicazioni di esempio
- **Benchmark delle prestazioni**: Misurare la latenza dei modelli e l’uso delle risorse sul dispositivo edge scelto
- **Piattaforme di destinazione**: Applicazioni in esecuzione su piattaforme Windows, mobili ed embedded
- **Prontezza aziendale**: Soluzioni con framework di monitoraggio, scalabilità e sicurezza

## Per iniziare

Pronti a trasformare la vostra comprensione della distribuzione dell’IA? Il vostro percorso inizia con **[Modulo 01: Fondamenti di EdgeAI](./Module01/README.md)**, dove esplorerete le basi tecniche che rendono possibile l’IA edge e analizzerete casi di studio reali di aziende leader del settore.

**Prossimo passo**: [📚 Modulo 01 - Fondamenti di EdgeAI →](./Module01/README.md)

---

**Il futuro dell’IA è locale, immediato e privato. Padroneggiate l’IA edge per creare la prossima generazione di applicazioni intelligenti.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->