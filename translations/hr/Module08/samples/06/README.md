# Primjer za sesiju 6: modeli kao alati

Ovaj primjer implementira minimalni usmjerivač + registar alata koji odabire model na temelju korisničkog upita i poziva krajnju točku servisa Foundry Local kompatibilnu s OpenAI-jem.

## Datoteke
- `router.py`: jednostavan registar i usmjeravanje heuristikama; otkrivanje krajnje točke + provjera stanja.

## Pokretanje (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Napomene
- Usmjerivač učitava svaki konfigurirani model iz kataloga, pronalazi njegov ID varijante, pokreće neobaveznu web-uslugu SDK-a i usmjerava zahtjeve pomoću tih ID-jeva.
- Konfigurirajte putem varijabli okruženja:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Reference
- Foundry Local (Saznajte): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integrirajte sa SDK-ovima za inferenciju: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->