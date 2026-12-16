# Foundry Local på Windows og Mac

Denne veiledningen hjelper deg med å installere, kjøre og integrere Microsoft Foundry Local på Windows og Mac. Alle trinn og kommandoer er validert mot Microsoft Learn-dokumentasjonen.

- Kom i gang: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arkitektur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI-referanse: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrer SDK-er: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Kompiler HF-modeller (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: Lokalt kontra skyen: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Installer / oppgrader på Windows

- Installer:
```cmd
winget install Microsoft.FoundryLocal
```
- Oppgrader:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Versjonskontroll:
```cmd
foundry --version
```
     
**Installer / Mac**

**macOS**: 
Åpne en terminal og kjør følgende kommando:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Grunnleggende CLI (Tre kategorier)

- Modell:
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
- Hurtigbuffer:
```cmd
foundry cache --help
foundry cache list
```

Merknader:
- Tjenesten eksponerer et OpenAI-kompatibelt REST API. Porten til endepunktet tildeles dynamisk; bruk `foundry server status` for å finne den.
- Bruk SDK-ene for enkelhets skyld; de finner automatisk endepunktet der dette støttes.
- For Windows Foundry Local v2.5.0 løses aliaset small-chat `qwen3-0.6b` til `qwen3-0.6b-generic-cpu:4`. Bruk aliaset med CLI-en og den løste variant-ID-en i OpenAI-kompatible forespørsler. Katalogoppføringer og tilgjengelige varianter avhenger av enheten, maskinvaren og katalogtilgjengeligheten; sjekk `foundry model list` på målmaskinen.
- Se [versjonsmerknadene for Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [hurtigstartveiledningene for v2.5.0 SDK](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), og [gjeldende SDK-referanse](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Finn det lokale endepunktet (Dynamisk port)

Foundry Local tilordner en dynamisk port hver gang tjenesten starter:
```cmd
foundry server status
```
Bruk den rapporterte `http://localhost:<PORT>` som din `base_url` med OpenAI-kompatible stier (for eksempel, `/v1/chat/completions`).

## 4) Rask test med OpenAI Python SDK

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
Referanser:
- SDK-integrasjon: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Bruk din egen modell (Kompiler med Olive)

Hvis du trenger en modell som ikke finnes i katalogen, kompiler den til ONNX for Foundry Local ved hjelp av Olive.

Overordnet arbeidsflyt (se dokumentasjonen for fremgangsmåte):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentasjon:
- BYOM-kompilering: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Feilsøking

- Kontroller tjenestestatus og logger:
```cmd
foundry server status
foundry status
```
- Tøm eller flytt hurtigbufferen:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Oppdater til den nyeste forhåndsversjonen:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Relatert utvikleropplevelse for Windows

- Valg mellom lokal AI og skybasert AI i Windows, inkludert Foundry Local og Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit med Foundry Local (bruk `foundry server status` for å hente URL-en til chat-endepunktet):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Neste Windows-utvikler](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->