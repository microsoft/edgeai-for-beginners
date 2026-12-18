# Modulo 08 Esempi: Guida allo sviluppo locale con Foundry

## Panoramica

Questa raccolta completa illustra sia gli approcci con **Foundry Local SDK** sia quelli con i **comandi shell** per creare applicazioni IA pronte per la produzione. Ogni esempio mostra diversi aspetti dello sviluppo di IA edge, dalla semplice integrazione REST ai sistemi multi-agente avanzati.

Gli esempi Python usano Foundry Local Python SDK 2.5.0. Inizializzano
`FoundryLocalManager`, scaricano esplicitamente/e caricano un modello dal catalogo, avviano il
servizio HTTP opzionale e usano `manager.urls[0]` per le richieste compatibili con OpenAI.
I client esterni possono usare l'endpoint indicato da `foundry server status`.

## Approccio di sviluppo: SDK o comandi shell

### Usa Foundry Local SDK quando:

- **Controllo programmatico**: Hai bisogno del pieno controllo sul ciclo di vita degli agenti, sulla valutazione o sui flussi di lavoro di distribuzione
- **Strumenti personalizzati**: Crei automazioni basate su Foundry Local (CI/Integrazione CD, orchestrazione multi-agente)
- **Accesso granulare**: Richiedi metadati dettagliati degli agenti, controllo delle versioni o controllo dell'esecutore di valutazione
- **Integrazione con Python**: Lavori in ambienti incentrati su Python o incorpori la logica di Foundry in applicazioni più ampie
- **Flussi di lavoro aziendali**: Implementi flussi di lavoro modulari e pipeline di valutazione riproducibili, in linea con le architetture di riferimento Microsoft

### Usa i comandi shell quando:

- **Test rapidi**: Esegui test locali rapidi, avvii manualmente gli agenti o verifichi la configurazione
- **Semplicità della CLI**: Hai bisogno di semplici operazioni CLI per avviare/e arrestare gli agenti, controllare i log o eseguire valutazioni di base
- **Automazione leggera**: Crei script per semplici automazioni senza dover integrare completamente l'SDK
- **Iterazione rapida**: Esegui cicli di debug e sviluppo, soprattutto in ambienti con risorse limitate o distribuzioni a livello di gruppo di risorse
- **Configurazione e convalida**: Configurazione iniziale dell'ambiente e verifiche rapide

## Procedure consigliate e flusso di lavoro raccomandato

In base ai principi di gestione del ciclo di vita degli agenti, tracciamento delle dipendenze e riproducibilità con privilegi minimi:

### Fase 1: Fondamenti e configurazione
1. **Inizia con i comandi shell** per la configurazione iniziale e una convalida rapida
2. **Verifica l'ambiente** usando gli strumenti CLI e una distribuzione di base del modello
3. **Verifica la connettività** con semplici chiamate REST e controlli di integrità

### Fase 2: Sviluppo e integrazione
1. **Passa all'SDK** per flussi di lavoro scalabili e tracciabili
2. **Implementa il controllo programmatico** per interazioni complesse con gli agenti
3. **Crea strumenti personalizzati** per modelli pronti per la community e l'integrazione con Azure OpenAI

### Fase 3: Produzione e scalabilità
1. **Approccio ibrido** combinando la CLI per le operazioni e l'SDK per la logica dell'applicazione
2. **Integrazione aziendale** con pipeline di monitoraggio, registrazione e distribuzione
3. **Contributo alla community** tramite modelli riutilizzabili e procedure consigliate

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->