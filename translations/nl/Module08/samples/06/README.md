# Voorbeeld sessie 6: modellen als tools

Dit voorbeeld implementeert een minimale router + toolregistry die een model selecteert op basis van de gebruikersprompt en de OpenAI-compatibele endpoint van Foundry Local aanroept.

## Bestanden
- `router.py`: eenvoudige registry en heuristische routering; endpointdetectie + statuscontrole.

## Uitvoeren (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Opmerkingen
- De router laadt elk geconfigureerd catalogusmodel, bepaalt de variant-ID ervan, start de optionele SDK-webservice en routeert verzoeken met behulp van die ID's.
- Configureer via omgevingsvariabelen:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Naslag
- Foundry Local (Meer informatie): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integreren met inferentie-SDK's: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->