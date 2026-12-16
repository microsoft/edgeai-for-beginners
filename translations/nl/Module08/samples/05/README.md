# Sessie 5-voorbeeld: orkestratie met meerdere agents

Dit voorbeeld laat een patroon met een coördinator en specialisten zien, met behulp van het OpenAI-compatibele endpoint van Foundry Local.

## Uitvoeren (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

De SDK downloadt en laadt het standaardmodel `qwen3-0.6b` , en start vervolgens de optionele HTTP-service.

## Probleemoplossing
- Als VS Code `import specialists` onopgelost meldt in `coordinator.py`, zorg er dan voor dat je dit als module uitvoert en dat de interpreter verwijst naar `Module08/.venv`:
	- Uitvoeren: `python -m samples.05.agents.coordinator`
	- Interpreter selecteren: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Verwijzingen
- Foundry Local (Meer informatie): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Overzicht van Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Voorbeeld van functieaanroepen (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->