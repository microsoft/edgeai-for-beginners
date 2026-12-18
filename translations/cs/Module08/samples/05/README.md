# Ukázka z 5. relace: Orchestrace více agentů

Tato ukázka předvádí vzor koordinátora a specialistů pomocí koncového bodu Foundry Local kompatibilního s OpenAI.

## Spustit (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

Sada SDK stáhne a načte výchozí `qwen3-0.6b` model a poté spustí volitelnou službu HTTP.

## Řešení problémů
- Pokud VS Code označí `import specialists` jako nevyřešené v `coordinator.py`, ujistěte se, že spouštíte modul a že interpret odkazuje na `Module08/.venv`:
	- Spustit: `python -m samples.05.agents.coordinator`
	- Vybrat interpret: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Vybrat interpret)

## Reference
- Foundry Local (Další informace): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Přehled Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Ukázka volání funkcí (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->