# 5. sessiooni näidis: mitme agendi orkestreerimine

See näidis tutvustab koordinaatori ja spetsialistide mustrit, kasutades Foundry Locali OpenAI-ga ühilduvat lõpp-punkti.

## Käivita (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK laadib alla ja laadib vaikimisi `qwen3-0.6b` mudeli ning käivitab seejärel valikulise HTTP-teenuse.

## Tõrkeotsing
- Kui VS Code märgib `import specialists` lahendamata failis `coordinator.py`, veendu, et käivitad moodulina ja interpretaator osutab `Module08/.venv`:
	- Käivita: `python -m samples.05.agents.coordinator`
	- Vali interpretaator: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Viited
- Foundry Local (Lisateave): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agentsi ülevaade: https://learn.microsoft.com/azure/ai-services/agents/overview
- Funktsioonide väljakutsumise näidis (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->