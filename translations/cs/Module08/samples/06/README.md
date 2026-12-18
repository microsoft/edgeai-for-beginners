# Ukázka 6. relace: Modely jako nástroje

Tato ukázka implementuje minimální směrovač a registr nástrojů, který na základě uživatelského promptu vybere model a zavolá endpoint Foundry Local kompatibilní s OpenAI.

## Soubory
- `router.py`: jednoduchý registr a heuristické směrování; vyhledání endpointu a kontrola stavu.

## Spuštění (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Poznámky
- Směrovač načte každý nakonfigurovaný model z katalogu, zjistí jeho ID varianty, spustí volitelnou webovou službu SDK a směruje požadavky pomocí těchto ID.
- Konfigurace pomocí proměnných prostředí:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Odkazy
- Foundry Local (Další informace): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integrace s inferenčními sadami SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->