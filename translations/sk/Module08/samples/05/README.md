# Ukážka 5. relácie: Orchestrácia viacerých agentov

Táto ukážka demonštruje vzor koordinátora a špecialistov pomocou koncového bodu Foundry Local kompatibilného s OpenAI.

## Spustenie (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

Súprava SDK stiahne a načíta predvolený `qwen3-0.6b` model a potom spustí svoju voliteľnú službu HTTP.

## Riešenie problémov
- Ak VS Code označí `import specialists` ako nevyriešený v `coordinator.py`, uistite sa, že ho spúšťate ako modul a že interpreter ukazuje na `Module08/.venv`:
	- Spustite: `python -m samples.05.agents.coordinator`
	- Vyberte interpreter: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Referencie
- Foundry Local (Zistiť viac): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Prehľad Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Ukážka volania funkcií (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->