# Exempel 01: Snabbchatt med OpenAI SDK

Ett enkelt chatexempel som visar hur du använder OpenAI SDK med Microsoft Foundry Local för lokal AI-inferens.

## Översikt

Det här exemplet visar hur du kan:
- Använda OpenAI Python SDK med Foundry Local
- Hantera både Azure OpenAI- och lokala Foundry-konfigurationer
- Implementera korrekt felhantering och reservstrategier
- Använda FoundryLocalManager för tjänstehantering

## Förutsättningar

- **Foundry Local**: Installerat och tillgängligt i PATH
- **Python**: 3.11–3.13 (delade Module08-krav)
- **Modell**: Ett modellalias som är tillgängligt i Foundry Local (default: `qwen3-0.6b`)

## Installation

1. **Konfigurera Python-miljön:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Installera beroenden:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Välj en modell (valfritt):** ställ in `MODEL` på ett katalogalias i Foundry Local. SDK:t laddar ned och läser in modellen.

## Användning

### Foundry Local (Standard)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Molnsökvägen använder det allmänt tillgängliga Microsoft Foundry Models v1 API på
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; en inställning för ett daterat API-version behövs inte.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Kodfunktioner

### Integration med FoundryLocalManager

Exemplet använder det officiella Foundry Local SDK:t för korrekt tjänstehantering:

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

### Felhantering

Exemplet rapporterar fel vid inläsning av modeller och förfrågningar. Azure OpenAI är fortsatt tillgängligt när dess slutpunkt och nyckel är konfigurerade.

## Miljövariabler

| Variabel | Beskrivning | Standardvärde | Obligatorisk |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local-alias eller Azure-distributionsnamn | `qwen3-0.6b` | Nej |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI-resursslutpunkt, utan `/openai/v1/` | - | För Azure |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API-nyckel | - | För Azure |

## Felsökning

### Vanliga problem

1. **Fel vid import av SDK:** installera de låsta Module08-kraven.

2. **Anslutningen nekades:**
   - Kontrollera att det valda katalogaliaset är tillgängligt och att den lokala körmiljön är installerad.

3. **Modellen hittades inte:**
   - Lista tillgängliga modeller: `foundry model ls`
   - Kontrollera aliaset med `manager.catalog.list_models()` och försök ladda ned igen.

### Verifiering

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Referenser

- [Dokumentation för Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local på GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-kompatibel API-referens](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->