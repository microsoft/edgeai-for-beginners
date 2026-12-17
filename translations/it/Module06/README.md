# Capitolo 06: sistemi agentici basati su SLM: panoramica completa

Questo capitolo introduce gli agenti IA e i Small Language Models (SLM) attraverso tre lezioni: concetti sugli agenti e un'integrazione locale documentata, chiamata di funzioni e Model Context Protocol (MCP). Gli esempi distinguono il codice Python eseguibile dai confronti concettuali, così puoi verificare ogni API consultando la documentazione aggiornata.

## [Sezione 1: fondamenti degli agenti IA e dei Small Language Models](./01.IntroduceAgent.md)

La prima sezione introduce i concetti sugli agenti, i modelli di piccole dimensioni e i compromessi dell'implementazione edge. Include un esempio Python documentato che usa Microsoft Agent Framework con Foundry Local. I confronti con altri ambienti di esecuzione sono concettuali, non istruzioni di installazione né esempi di API verificati.

### Concetti chiave trattati:
- **Concetti sugli agenti**: Come collaborano modelli, strumenti e applicazioni
- **Fondamenti degli SLM**: Come le dimensioni e le capacità dei modelli locali influiscono sui requisiti del dispositivo
- **Compromessi dell'implementazione edge**: Considerazioni su formati dei modelli, hardware e inferenza locale
- **Integrazione documentata**: Un esempio Python per connettere un agente a Foundry Local

La lezione descrive altri approcci di esecuzione a livello concettuale. Non afferma che la sola elaborazione locale garantisca privacy, sicurezza o funzionamento offline.

## [Sezione 2: chiamata di funzioni nei Small Language Models](./02.FunctionCalling.md)

La seconda sezione approfondisce **le capacità di chiamata di funzioni**, il meccanismo che trasforma modelli linguistici statici in agenti IA dinamici, capaci di interagire con il mondo reale. Questo approfondimento tecnico illustra l'intero flusso di lavoro, dal rilevamento dell'intento all'integrazione della risposta.

### Aree chiave di implementazione:
- **Flusso di lavoro sistematico**: Esame dettagliato dell'integrazione degli strumenti, della definizione delle funzioni, del rilevamento dell'intento, della generazione di output JSON e dell'esecuzione esterna
- **Integrazione con Foundry Local**: Un esempio Python che usa l'SDK attuale e la struttura delle richieste di chiamata degli strumenti compatibile con OpenAI
- **Modelli concettuali**: Esempi di strumenti personalizzati, flussi di lavoro in più passaggi e convalida lato applicazione
- **Considerazioni per la produzione**: Limitazione della frequenza, registrazione di audit, misure di sicurezza e strategie di ottimizzazione delle prestazioni

La lezione distingue l'esempio eseguibile con Foundry Local dalle integrazioni concettuali o ospitate esternamente, che richiedono una propria configurazione aggiornata di pacchetti e servizi.

## [Sezione 3: Model Context Protocol (MCP) : integrazione](./03.IntroduceMCP.md)

La sezione finale introduce il **Model Context Protocol (MCP)**, uno standard aperto per connettere le applicazioni IA a strumenti e dati. Gli esempi usano l'SDK ufficiale per Python `mcp` 2.3.0 e illustrano i trasporti stdio e Streamable HTTP attualmente disponibili.

### Punti salienti dell'integrazione:
- **Architettura del protocollo**: Host, client, server e gli strumenti, le risorse e i prompt che espongono
- **Flusso attuale del protocollo**: Metadati di individuazione, richieste HTTP POST senza stato e risposte associate alla singola richiesta
- **Trasporti**: stdio per i processi secondari locali e Streamable HTTP per l'accesso di rete; il vecchio flusso GET è obsoleto
- **Sicurezza**: Convalida dell'origine, binding locale, autenticazione, output degli strumenti non attendibile e sandboxing

MCP è indipendente dalle dimensioni del modello e dal provider. La connessione a un server non rende automaticamente sicuri i suoi strumenti: l'applicazione host deve convalidare gli output e controllare le autorizzazioni.

## Implicazioni strategiche

Nel loro insieme, queste tre sezioni procedono dai fondamenti degli agenti alla chiamata di funzioni e poi all'interoperabilità tramite MCP:

- **Scelta del modello** bilancia la qualità delle attività con i vincoli del dispositivo
- **Strumenti controllati dall'applicazione** possono ampliare le capacità di un modello
- **MCP** fornisce un protocollo condiviso per connettere client e server
- **I controlli di sicurezza** restano responsabilità dell'applicazione e del server

Le lezioni usano, ove disponibile, un'integrazione locale documentata e indicano chiaramente come concettuali gli schemi di codice non verificati. Prima di adattare gli esempi a un'applicazione, verifica le versioni dei pacchetti, le capacità del modello e il comportamento di sicurezza.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->