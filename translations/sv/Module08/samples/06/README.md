# Exempel för session 6: Modeller som verktyg

Det här exemplet implementerar en minimal router och ett verktygsregister som väljer en modell baserat på användarens prompt och anropar Foundry Locals OpenAI-kompatibla slutpunkt.

## Filer
- `router.py`: enkelt register och heuristisk routning; identifiering av slutpunkt + hälsokontroll.

## Körning (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Anteckningar
- Routern läser in varje konfigurerad katalogmodell, fastställer dess variant-ID, startar den valfria SDK-webbtjänsten och routar förfrågningar med hjälp av dessa ID:n.
- Konfigurera via miljövariabler:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Referenser
- Foundry Local (Läs mer): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integrera med inferens-SDK:er: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->