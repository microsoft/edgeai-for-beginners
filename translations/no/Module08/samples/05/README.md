# Eksempel fra økt 5: Orkestrering av flere agenter

Dette eksemplet viser et mønster med en koordinator og spesialister ved hjelp av Foundry Locals OpenAI-kompatible endepunkt.

## Kjør (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK-en laster ned og laster inn `qwen3-0.6b` som standardmodell, og starter deretter den valgfrie HTTP-tjenesten.

## Feilsøking
- Hvis VS Code markerer `import specialists` som uavklart i `coordinator.py`, sørg for at du kjører som en modul og at tolken peker til `Module08/.venv`:
	- Kjør: `python -m samples.05.agents.coordinator`
	- Velg tolk: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Referanser
- Foundry Local (Lær): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Oversikt over Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Eksempel på funksjonskall (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->