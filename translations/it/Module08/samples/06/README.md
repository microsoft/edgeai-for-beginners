# Esempio sessione 6: Modelli come strumenti

Questo esempio implementa un router minimale e un registro di strumenti che seleziona un modello in base al prompt dell’utente e chiama l’endpoint compatibile con OpenAI di Foundry Local.

## File
- `router.py`: registro semplice e routing euristico; individuazione dell’endpoint e controllo dello stato.

## Esecuzione (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Note
- Il router carica ogni modello del catalogo configurato, ne risolve l’ID della variante, avvia il servizio Web SDK opzionale e instrada le richieste usando tali ID.
- Configura tramite variabili d’ambiente:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Riferimenti
- Foundry Local (Scopri): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integra con gli SDK di inferenza: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->