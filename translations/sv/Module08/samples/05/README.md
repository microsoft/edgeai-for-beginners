# Exempel från session 5: orkestrering av flera agenter

Det här exemplet visar ett mönster med en samordnare och specialister som använder Foundry Locals OpenAI-kompatibla slutpunkt.

## Kör (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK:t hämtar och läser in den förvalda `qwen3-0.6b` modellen och startar sedan dess valfria HTTP-tjänst.

## Felsökning
- Om VS Code markerar `import specialists` som olöst i `coordinator.py`, se till att du kör som en modul och att tolken pekar på `Module08/.venv`:
	- Kör: `python -m samples.05.agents.coordinator`
	- Välj tolk: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Välj tolk)

## Referenser
- Foundry Local (Läs mer): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Översikt över Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Exempel på funktionsanrop (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->