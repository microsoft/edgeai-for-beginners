# Ukážka 6: Modely ako nástroje

Táto ukážka implementuje jednoduchý smerovač a register nástrojov, ktoré na základe používateľského promptu vyberú model a zavolajú koncový bod Foundry Local kompatibilný s OpenAI.

## Súbory
- `router.py`: jednoduchý register a heuristické smerovanie; zisťovanie koncového bodu a kontrola stavu.

## Spustenie (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Poznámky
- Smerovač načíta každý nakonfigurovaný model z katalógu, zistí jeho ID variantu, spustí voliteľnú webovú službu SDK a smeruje požiadavky pomocou týchto ID.
- Konfigurácia pomocou premenných prostredia:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Referencie
- Foundry Local (Ďalšie informácie): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integrácia so súpravami SDK na inferenciu: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->