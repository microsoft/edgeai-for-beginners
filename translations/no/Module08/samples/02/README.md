# Eksempel 02: Integrering med OpenAI SDK

Demonstrerer avansert integrering med OpenAI Python SDK, med støtte for både Microsoft Foundry Local og Azure OpenAI, strømmende svar og god feilhåndtering.

## Oversikt

Dette eksemplet viser:
- Enkel veksling mellom Foundry Local og Azure OpenAI
- Strømmende chatfullføringer for en bedre brukeropplevelse
- Riktig bruk av FoundryLocalManager SDK
- Robust feilhåndtering og reservefunksjoner
- Kodemønstre klare for produksjon

Skybanen for Azure bruker GA-versjonen av Microsoft Foundry Models v1 API. Angi
ressursendepunktet uten en bane; eksemplet legger til `/openai/v1/` og trenger ikke
kreve en `api-version` innstilling.

## Forutsetninger

- **Foundry Local**: Installert (SDK-en laster inn den valgte modellen og kan starte den valgfrie HTTP-tjenesten)
- **Python**: 3.11–3.13 med de delte Module08-avhengighetene og OpenAI SDK
- **Azure OpenAI**: Gyldig endepunkt og API-nøkkel (for inferens i skyen)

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

3. **Velg en lokal modell (valgfritt):** sett `MODEL` til et katalogalias; standardverdien er `qwen3-0.6b`.

Strømmeeksemplet viser en advarsel når modellen ikke returnerer synlig tekst eller når den når
utdatagrensen. Et vellykket HTTP-svar betyr ikke alltid at svaret er fullstendig.
Med standardmodellen Foundry Local Qwen3 legger hurtigstarten til den dokumenterte
`/no_think` bryteren og bruker minst 512 utdatatokener, slik at den korte demonstrasjonen har plass
til synlig tekst. Andre leverandører og modelaliaser beholder de eksisterende innstillingene sine.

## Bruksscenarioer

### Foundry Local (Standard)

**Alternativ 1: Bruke FoundryLocalManager (Anbefalt)**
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

## Kodearkitektur

### Fabrikkmønster for klienter

Eksemplet bruker et fabrikkmønster for å opprette passende klienter:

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

### Strømmende svar

Eksemplet viser strømming for generering av svar i sanntid:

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

## Miljøvariabler

### Konfigurasjon av Foundry Local

| Variabel | Beskrivelse | Standard | Obligatorisk |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local-alias eller Azure-distribusjonsnavn | `qwen3-0.6b` | Nei |

### Konfigurasjon av Azure OpenAI

| Variabel | Beskrivelse | Standard | Obligatorisk |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI-ressursens endepunkt | - | Ja |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API-nøkkel | - | Ja |
| `MODEL` | Azure-distribusjonsnavn | `your-deployment-name` | Ja |

## Avanserte funksjoner

### Automatisk tjenesteoppdaging

Eksemplet oppdager automatisk riktig tjeneste basert på miljøvariabler:

1. **Azure-modus**: Hvis `AZURE_OPENAI_ENDPOINT` og `AZURE_OPENAI_API_KEY` er angitt
2. **Foundry Local**: Brukes som standard når Azure-legitimasjon ikke er konfigurert

### Feilhåndtering

- Tydelige feilmeldinger for feilsøking
- Tydelige feilmeldinger for feilsøking
- Riktig håndtering av nettverksfeil
- Validering av nødvendige miljøvariabler

## Ytelseshensyn

### Avveininger mellom lokalt og skybasert

**Fordeler med Foundry Local:**
- ✅ Ingen API-kostnader
- ✅ Personvern for data (ingen data forlater enheten)
- ✅ Lav forsinkelse for støttede modeller
- ✅ Fungerer uten nett

**Fordeler med Azure OpenAI:**
- ✅ Tilgang til de nyeste store modellene
- ✅ Høyere gjennomstrømming
- ✅ Ingen lokale beregningsressurser nødvendig
- ✅ SLA på bedriftsnivå

## Feilsøking

### Vanlige problemer

1. **Feil ved import av SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure-autentiseringsfeil:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Modellen er ikke tilgjengelig:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Tilstandskontroller

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Neste trinn

- **Eksempel 03**: Modelloppdaging og ytelsestesting
- **Eksempel 04**: Bygging av en Chainlit RAG-applikasjon
- **Eksempel 05**: Orkestrering av flere agenter
- **Eksempel 06**: Ruting av modeller som verktøy

## Referanser

- [Azure OpenAI-dokumentasjon](https://learn.microsoft.com/azure/ai-services/openai/)
- [Livssyklus for Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Referanse for Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dokumentasjon for OpenAI Python SDK](https://github.com/openai/openai-python)
- [Veiledning for strømmende fullføringer](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->