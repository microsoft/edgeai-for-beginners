# Session 6-eksempel: Modeller som værktøjer

Dette eksempel implementerer en minimal router og et værktøjsregister, der vælger en model baseret på brugerens prompt og kalder Foundry Locals OpenAI-kompatible slutpunkt.

## Filer
- `router.py`: simpelt register og heuristisk routing; registrering af slutpunkt og sundhedstjek.

## Kør (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Noter
- Routeren indlæser hver konfigureret katalogmodel, finder dens variant-id, starter den valgfrie SDK-webtjeneste og dirigerer anmodninger ved hjælp af disse id'er.
- Konfigurer via miljøvariabler:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Referencer
- Foundry Local (Lær): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integrer med inferens-SDK'er: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->