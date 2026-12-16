# Foundry Local på Windows og Mac

Denne vejledning hjælper dig med at installere, køre og integrere Microsoft Foundry Local på Windows og Mac. Alle trin og kommandoer er valideret i forhold til Microsoft Learn-dokumentationen.

- Kom godt i gang: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arkitektur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI-reference: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrer SDK'er: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Kompiler HF-modeller (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: lokalt kontra cloud: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Installation / Opgradering på Windows

- Installation:
```cmd
winget install Microsoft.FoundryLocal
```
- Opgradering:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Versionskontrol:
```cmd
foundry --version
```
     
**Installation / Mac**

**macOS**: 
Åbn en terminal, og kør følgende kommando:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Grundlæggende CLI (Tre kategorier)

- Model:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Tjeneste:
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

Bemærkninger:
- Tjenesten eksponerer en OpenAI-kompatibel REST API. Porten for endpointet tildeles dynamisk; brug `foundry server status` for at finde den.
- Brug SDK'erne for nemheds skyld; hvor det understøttes, håndterer de automatisk registrering af endpointet.
- I Windows Foundry Local v2.5.0 `qwen3-0.6b` opløses til `qwen3-0.6b-generic-cpu:4`. Brug aliaset med CLI'en og det opløste variant-id i OpenAI-kompatible forespørgsler. Katalogposter og tilgængelige varianter afhænger af enheden, hardwaren og katalogets tilgængelighed; kontrollér `foundry model list` på målmaskinen.
- Se [versionsnoterne til Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [hurtigstartvejledningerne til v2.5.0 SDK](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), og [den aktuelle SDK-reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Find det lokale endpoint (Dynamisk port)

Foundry Local tildeler en dynamisk port, hver gang tjenesten startes:
```cmd
foundry server status
```
Brug den rapporterede `http://localhost:<PORT>` som din `base_url` med OpenAI-kompatible stier (for eksempel, `/v1/chat/completions`).

## 4) Hurtig test via OpenAI Python SDK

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
Referencer:
- SDK-integration: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Medbring din egen model (Kompilering med Olive)

Hvis du har brug for en model, der ikke findes i kataloget, skal du kompilere den til ONNX for Foundry Local ved hjælp af Olive.

Overordnet forløb (se dokumentationen for trinene):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentation:
- BYOM-kompilering: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Fejlfinding

- Kontrollér tjenestestatus og logfiler:
```cmd
foundry server status
foundry status
```
- Ryd cachen, eller flyt den:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Opdater til den nyeste forhåndsvisningsversion:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Relateret til Windows Developer Experience

- Valg af lokal kontra cloudbaseret AI i Windows, herunder Foundry Local og Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit med Foundry Local (brug `foundry server status` for at hente chat-endpointets URL):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Næste Windows-udvikler](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->