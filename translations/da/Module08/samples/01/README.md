# Eksempel 01: Hurtig chat via OpenAI SDK

Et enkelt chateksempel, der viser, hvordan du bruger OpenAI SDK med Microsoft Foundry Local til lokal AI-inferens.

## Oversigt

Dette eksempel viser, hvordan du kan:
- Bruge OpenAI Python SDK med Foundry Local
- Håndtere både Azure OpenAI- og lokale Foundry-konfigurationer
- Implementere korrekt fejlhåndtering og fallbackstrategier
- Bruge FoundryLocalManager til tjenesteadministration

## Forudsætninger

- **Foundry Local**: Installeret og tilgængelig på PATH
- **Python**: 3.11–3.13 (delte Module08-afhængigheder)
- **Model**: Et modelalias, der er tilgængeligt i Foundry Local (standard: `qwen3-0.6b`)

## Installation

1. **Konfigurer Python-miljøet:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Installer afhængigheder:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Vælg en model (valgfrit):** indstillet `MODEL` til et katalogalias i Foundry Local. SDK'en downloader og indlæser den.

## Brug

### Foundry Local (Standard)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Skyforløbet bruger den generelt tilgængelige Microsoft Foundry Models v1 API på
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; det er ikke nødvendigt at angive en dateret API-version.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Kodefunktioner

### Integration af FoundryLocalManager

Eksemplet bruger det officielle Foundry Local SDK til korrekt tjenesteadministration:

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

### Fejlhåndtering

Eksemplet rapporterer fejl ved indlæsning af modeller og fejl i anmodninger. Azure OpenAI er stadig tilgængelig, når dets slutpunkt og nøgle er konfigureret.

## Miljøvariabler

| Variabel | Beskrivelse | Standard | Påkrævet |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local-alias eller Azure-implementeringsnavn | `qwen3-0.6b` | Nej |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI-ressourceslutpunkt uden `/openai/v1/` | - | Til Azure |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API-nøgle | - | Til Azure |

## Fejlfinding

### Almindelige problemer

1. **Fejl ved import af SDK:** installer de fastlåste Module08-afhængigheder.

2. **Forbindelsen blev afvist:**
   - Bekræft, at det valgte katalogalias er tilgængeligt, og at det lokale runtime-miljø er installeret.

3. **Modellen blev ikke fundet:**
   - Vis tilgængelige modeller: `foundry model ls`
   - Kontrollér aliaset med `manager.catalog.list_models()` og prøv at downloade igen.

### Verificering

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Referencer

- [Foundry Local-dokumentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local på GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-kompatibel API-reference](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->