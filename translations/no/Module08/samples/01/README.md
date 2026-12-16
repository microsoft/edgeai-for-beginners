# Eksempel 01: Rask chat med OpenAI SDK

Et enkelt chatteeksempel som viser hvordan du bruker OpenAI SDK med Microsoft Foundry Local til lokal AI-inferens.

## Oversikt

Dette eksemplet viser hvordan du kan:
- Bruke OpenAI Python SDK med Foundry Local
- Håndtere både Azure OpenAI- og lokale Foundry-konfigurasjoner
- Implementere riktig feilhåndtering og reservealternativer
- Bruke FoundryLocalManager til tjenesteadministrasjon

## Forutsetninger

- **Foundry Local**: Installert og tilgjengelig i PATH
- **Python**: 3.11–3.13 (delte Module08-krav)
- **Modell**: Et modellalias som er tilgjengelig i Foundry Local (standard: `qwen3-0.6b`)

## Installasjon

1. **Konfigurer Python-miljøet:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Installer avhengigheter:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Velg en modell (valgfritt):** sett `MODEL` til et katalogalias i Foundry Local. SDK-et laster ned og laster inn modellen.

## Bruk

### Foundry Local (Standard)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Skyalternativet bruker det allment tilgjengelige Microsoft Foundry Models v1 API-et på
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; det er ikke nødvendig med en datert API-versjonsinnstilling.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Kodefunksjoner

### Integrasjon med FoundryLocalManager

Eksemplet bruker det offisielle Foundry Local SDK-et for riktig tjenesteadministrasjon:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Feilhåndtering

Eksemplet rapporterer feil ved lasting av modeller og forespørsler. Azure OpenAI er fortsatt tilgjengelig når endepunktet og nøkkelen er konfigurert.

## Miljøvariabler

| Variabel | Beskrivelse | Standard | Obligatorisk |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local-alias eller Azure-distribusjonsnavn | `qwen3-0.6b` | Nei |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI-ressursens endepunkt, uten `/openai/v1/` | - | For Azure |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API-nøkkel | - | For Azure |

## Feilsøking

### Vanlige problemer

1. **Feil ved import av SDK:** installer de låste Module08-kravene.

2. **Tilkoblingen ble avvist:**
   - Bekreft at det valgte katalogaliaset er tilgjengelig, og at den lokale kjøretidsmiljøet er installert.

3. **Fant ikke modellen:**
   - Vis tilgjengelige modeller: `foundry model ls`
   - Kontroller aliaset med `manager.catalog.list_models()` og prøv nedlastingen på nytt.

### Verifisering

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Referanser

- [Foundry Local-dokumentasjon](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local på GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-kompatibel API-referanse](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->