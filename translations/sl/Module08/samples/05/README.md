# Primer 5. seje: orkestracija več agentov

Ta primer prikazuje vzorec koordinatorja in specializiranih agentov z uporabo končne točke Foundry Local, združljive z OpenAI.

## Zaženite (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK prenese in naloži privzeti `qwen3-0.6b` model, nato pa zažene njegovo izbirno storitev HTTP.

## Odpravljanje težav
- Če VS Code označi `import specialists` kot nerazrešeno v `coordinator.py`, poskrbite, da ga zaženete kot modul in da interpreter kaže na `Module08/.venv`:
	- Zaženite: `python -m samples.05.agents.coordinator`
	- Izberite interpreter: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Reference
- Foundry Local (Več informacij): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Pregled Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Primer klicanja funkcij (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->