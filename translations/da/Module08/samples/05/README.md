# Eksempel på session 5: Orkestrering af flere agenter

Dette eksempel viser et mønster med en koordinator og specialister ved hjælp af Foundry Locals OpenAI-kompatible slutpunkt.

## Kør (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK'et downloader og indlæser standard- `qwen3-0.6b` modellen og starter derefter dens valgfrie HTTP-tjeneste.

## Fejlfinding
- Hvis VS Code markerer `import specialists` som uløst i `coordinator.py`, skal du sørge for, at du kører det som et modul, og at fortolkeren peger på `Module08/.venv`:
	- Kør: `python -m samples.05.agents.coordinator`
	- Vælg fortolker: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Referencer
- Foundry Local (Læs mere): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Oversigt over Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Eksempel på funktionskald (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->