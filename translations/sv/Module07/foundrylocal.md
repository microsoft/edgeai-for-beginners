# Foundry Local på Windows och Mac

Den här guiden hjälper dig att installera, köra och integrera Microsoft Foundry Local på Windows och Mac. Alla steg och kommandon har validerats mot Microsoft Learn-dokumentationen.

- Kom igång: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arkitektur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI-referens: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrera SDK:er: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Kompilera HF-modeller (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: lokalt jämfört med molnet: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Installera / Uppgradera på Windows

- Installera:
```cmd
winget install Microsoft.FoundryLocal
```
- Uppgradera:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Kontrollera version:
```cmd
foundry --version
```
     
**Installera / Mac**

**macOS**: 
Öppna en terminal och kör följande kommando:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Grunderna i CLI (Tre kategorier)

- Modell:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Tjänst:
```cmd
foundry server --help
foundry server status
foundry status
```
- Cache:
```cmd
foundry cache --help
foundry cache list
```

Anteckningar:
- Tjänsten exponerar ett OpenAI-kompatibelt REST-API. Porten för slutpunkten tilldelas dynamiskt; använd `foundry server status` för att hitta den.
- Använd SDK:erna för enkelhets skull; där det stöds hanterar de automatiskt identifieringen av slutpunkten.
- För Windows Foundry Local v2.5.0 `qwen3-0.6b` motsvarar `qwen3-0.6b-generic-cpu:4`. Använd aliaset med CLI:t och det lösta variant-ID:t i OpenAI-kompatibla begäranden. Katalogposter och användbara varianter beror på enheten, maskinvaran och katalogens tillgänglighet; kontrollera `foundry model list` på måldatorn.
- Se [versionsinformationen för Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [snabbstarterna för v2.5.0 SDK](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), och [den aktuella SDK-referensen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Identifiera den lokala slutpunkten (Dynamisk port)

Foundry Local tilldelar en dynamisk port varje gång tjänsten startar:
```cmd
foundry server status
```
Använd den rapporterade `http://localhost:<PORT>` som din `base_url` med OpenAI-kompatibla sökvägar (till exempel, `/v1/chat/completions`).

## 4) Snabbtest via OpenAI Python SDK

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
Referenser:
- SDK-integration: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Ta med din egen modell (Kompilera med Olive)

Om du behöver en modell som inte finns i katalogen kan du kompilera den till ONNX för Foundry Local med Olive.

Övergripande arbetsflöde (se dokumentationen för stegen):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentation:
- BYOM-kompilering: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Felsökning

- Kontrollera tjänstens status och loggar:
```cmd
foundry server status
foundry status
```
- Rensa eller flytta cache:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Uppdatera till den senaste förhandsversionen:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Relaterat till Windows Developer Experience

- Alternativ för lokal kontra molnbaserad AI i Windows, inklusive Foundry Local och Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit med Foundry Local (använd `foundry server status` för att hämta URL:en till chattens slutpunkt):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Nästa steg för Windows-utvecklare](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->