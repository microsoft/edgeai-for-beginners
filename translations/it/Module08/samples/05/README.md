# Esempio della sessione 5: orchestrazione multi-agente

Questo esempio illustra uno schema coordinatore + specialisti che usa l'endpoint compatibile con OpenAI di Foundry Local.

## Esegui (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

L'SDK scarica e carica il modello `qwen3-0.6b` predefinito, quindi avvia il servizio HTTP opzionale.

## Risoluzione dei problemi
- Se VS Code segnala `import specialists` come non risolto in `coordinator.py`, assicurati di eseguirlo come modulo e che l'interprete punti a `Module08/.venv`:
	- Esegui: `python -m samples.05.agents.coordinator`
	- Seleziona interprete: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Riferimenti
- Foundry Local (Scopri): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Panoramica di Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Esempio di chiamata di funzioni (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->