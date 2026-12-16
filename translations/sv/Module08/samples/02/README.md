# Exempel 02: OpenAI SDK-integrering

Visar avancerad integrering med OpenAI Python SDK, med stöd för både Microsoft Foundry Local och Azure OpenAI, strömmande svar och korrekt felhantering.

## Översikt

Det här exemplet visar:
- Smidigt byte mellan Foundry Local och Azure OpenAI
- Strömmande chattsvar för en bättre användarupplevelse
- Korrekt användning av FoundryLocalManager SDK
- Robust felhantering och reservlösningar
- Kodmönster redo för produktion

Sökvägen för Azure-molnet använder GA-versionen av Microsoft Foundry Models v1 API. Ange
resursslutpunkten utan en sökväg; exemplet lägger till `/openai/v1/` och kräver inte
någon `api-version` -inställning.

## Förutsättningar

- **Foundry Local**: Installerat (SDK:n läser in den valda modellen och kan starta den valfria HTTP-tjänsten)
- **Python**: 3.11–3.13 med de gemensamma kraven för Module08 och OpenAI SDK
- **Azure OpenAI**: Giltig slutpunkt och API-nyckel (för inferens i molnet)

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

3. **Välj en lokal modell (valfritt):** ange `MODEL` som ett katalogalias; standardvärdet är `qwen3-0.6b`.

Det strömmande exemplet visar en varning om modellen inte returnerar någon synlig text eller når sin
utdatagräns. Ett lyckat HTTP-svar betyder inte alltid att svaret är fullständigt.
Med standardmodellen Qwen3 i Foundry Local lägger snabbstarten till den dokumenterade
`/no_think` växeln och använder minst 512 utdatatoken så att den korta demonstrationen har utrymme
för synlig text. Andra leverantörer och modellalias behåller sina befintliga inställningar.

## Användningsscenarier

### Foundry Local (Standard)

**Alternativ 1: Använda FoundryLocalManager (Rekommenderas)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Kodarkitektur

### Klientfabriksmönster

Exemplet använder ett fabriksmönster för att skapa lämpliga klienter:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Strömmande svar

Exemplet visar strömning för svarsgenerering i realtid:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Miljövariabler

### Konfiguration av Foundry Local

| Variabel | Beskrivning | Standardvärde | Krävs |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local-alias eller Azure-distributionsnamn | `qwen3-0.6b` | Nej |

### Konfiguration av Azure OpenAI

| Variabel | Beskrivning | Standardvärde | Krävs |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Slutpunkt för Azure OpenAI-resurs | - | Ja |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API-nyckel | - | Ja |
| `MODEL` | Azure-distributionsnamn | `your-deployment-name` | Ja |

## Avancerade funktioner

### Automatisk tjänsteidentifiering

Exemplet identifierar automatiskt lämplig tjänst utifrån miljövariablerna:

1. **Azure-läge**: Om `AZURE_OPENAI_ENDPOINT` och `AZURE_OPENAI_API_KEY` är angivna
2. **Foundry Local**: Används som standard när Azure-autentiseringsuppgifter inte är konfigurerade

### Felhantering

- Tydliga felmeddelanden för felsökning
- Tydliga felmeddelanden för felsökning
- Korrekt hantering av undantag vid nätverksproblem
- Validering av obligatoriska miljövariabler

## Prestandaöverväganden

### Avvägningar mellan lokalt och molnet

**Fördelar med Foundry Local:**
- ✅ Inga API-kostnader
- ✅ Dataintegritet (inga data lämnar enheten)
- ✅ Låg latens för modeller som stöds
- ✅ Fungerar offline

**Fördelar med Azure OpenAI:**
- ✅ Tillgång till de senaste stora modellerna
- ✅ Högre genomströmning
- ✅ Inga krav på lokal beräkningskapacitet
- ✅ SLA på företagsnivå

## Felsökning

### Vanliga problem

1. **Fel vid import av SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Autentiseringsfel i Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Modellen är inte tillgänglig:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Hälsokontroller

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Nästa steg

- **Exempel 03**: Modellidentifiering och prestandamätning
- **Exempel 04**: Bygga en Chainlit RAG-applikation
- **Exempel 05**: Orkestrering av flera agenter
- **Exempel 06**: Routning med modeller som verktyg

## Referenser

- [Azure OpenAI-dokumentation](https://learn.microsoft.com/azure/ai-services/openai/)
- [Livscykeln för Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Referens för Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dokumentation för OpenAI Python SDK](https://github.com/openai/openai-python)
- [Guide till strömmande kompletteringar](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->