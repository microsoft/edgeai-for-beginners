# Primjer sesije 5: orkestracija više agenata

Ovaj primjer prikazuje obrazac koordinatora i specijalista koji upotrebljava krajnju točku Foundry Local kompatibilnu s OpenAI-jem.

## Pokreni (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK preuzima i učitava zadani `qwen3-0.6b` model, a zatim pokreće svoju neobaveznu HTTP uslugu.

## Otklanjanje poteškoća
- Ako VS Code označi `import specialists` kao nerazriješeno u `coordinator.py`, provjerite pokrećete li ga kao modul i upućuje li interpreter na `Module08/.venv`:
	- Pokreni: `python -m samples.05.agents.coordinator`
	- Odaberi interpreter: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Reference
- Foundry Local (Saznajte više): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Pregled usluge Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Primjer pozivanja funkcija (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->