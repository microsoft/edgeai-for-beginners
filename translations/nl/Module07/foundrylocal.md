# Foundry Local op Windows en Mac

Deze handleiding helpt je Microsoft Foundry Local te installeren, uit te voeren en te integreren op Windows en Mac. Alle stappen en opdrachten zijn gevalideerd aan de hand van de documentatie van Microsoft Learn.

- Aan de slag: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architectuur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI-referentie: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK's integreren: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF-modellen compileren (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: lokaal vs. cloud: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Installeren / Upgraden op Windows

- Installeren:
```cmd
winget install Microsoft.FoundryLocal
```
- Upgraden:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Versie controleren:
```cmd
foundry --version
```
     
**Installeren / Mac**

**macOS**: 
Open een terminal en voer de volgende opdracht uit:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI-basisbeginselen (Drie categorieën)

- Model:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Service:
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

Opmerkingen:
- De service biedt een OpenAI-compatibele REST API. De endpointpoort wordt dynamisch toegewezen; gebruik `foundry server status` om deze te achterhalen.
- Gebruik de SDK's voor extra gemak; waar dit wordt ondersteund, achterhalen ze automatisch het endpoint.
- Voor Windows Foundry Local v2.5.0 wordt de alias small-chat `qwen3-0.6b` omgezet in `qwen3-0.6b-generic-cpu:4`. Gebruik de alias met de CLI en de opgeloste variant-ID in OpenAI-compatibele aanvragen. Catalogusvermeldingen en beschikbare varianten zijn afhankelijk van het apparaat, de hardware en de beschikbaarheid van de catalogus; controleer `foundry model list` dit op de doelcomputer.
- Bekijk de [releaseopmerkingen voor Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [snelstartgidsen voor de v2.5.0 SDK](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), en de [actuele SDK-referentie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Het lokale endpoint achterhalen (Dynamische poort)

Foundry Local wijst telkens wanneer de service wordt gestart een dynamische poort toe:
```cmd
foundry server status
```
Gebruik de gerapporteerde `http://localhost:<PORT>` als je `base_url` met OpenAI-compatibele paden (bijvoorbeeld, `/v1/chat/completions`).

## 4) Snelle test met de OpenAI Python-SDK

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
Verwijzingen:
- SDK-integratie: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Je eigen model gebruiken (Compileren met Olive)

Als je een model nodig hebt dat niet in de catalogus staat, compileer het dan met Olive naar ONNX voor Foundry Local.

Globale stappen (raadpleeg de documentatie voor de stappen):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Documentatie:
- BYOM-compilatie: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Probleemoplossing

- Controleer de servicestatus en logboeken:
```cmd
foundry server status
foundry status
```
- Cache wissen of verplaatsen:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Bijwerken naar de nieuwste previewversie:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Gerelateerde Windows Developer Experience

- Keuzes voor lokale AI of cloud-AI in Windows, waaronder Foundry Local en Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit met Foundry Local (gebruik `foundry server status` om de URL van het chat-endpoint op te halen):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Volgende: Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->