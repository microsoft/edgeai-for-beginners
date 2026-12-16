# Eksempel 02: OpenAI SDK-integration

Viser avanceret integration med OpenAI Python SDK og understøtter både Microsoft Foundry Local og Azure OpenAI med streaming-svar og korrekt fejlhåndtering.

## Oversigt

Dette eksempel viser:
- Problemfrit skift mellem Foundry Local og Azure OpenAI
- Streaming af chatfuldførelser for en bedre brugeroplevelse
- Korrekt brug af FoundryLocalManager SDK
- Robust fejlhåndtering og reservefunktioner
- Kodeeksempler, der er klar til produktion

Azure-cloudstien bruger GA-versionen af Microsoft Foundry Models v1 API. Angiv
ressourceendepunktet uden en sti; eksemplet tilføjer `/openai/v1/` og skal ikke
kræve en `api-version` indstilling.

## Forudsætninger

- **Foundry Local**: Installeret (SDK'et indlæser den valgte model og kan starte den valgfrie HTTP-tjeneste)
- **Python**: 3.11–3.13 med de fælles Module08-afhængigheder og OpenAI SDK
- **Azure OpenAI**: Gyldigt endepunkt og API-nøgle (til cloudinferens)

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

3. **Vælg en lokal model (valgfrit):** indstil `MODEL` til et katalogalias; standardværdien er `qwen3-0.6b`.

Streamingeksemplet advarer, når modellen ikke returnerer synlig tekst eller når sin
outputgrænse. Et vellykket HTTP-svar betyder ikke altid, at svaret er komplet.
Med standardmodellen Foundry Local Qwen3 tilføjer quickstarten den dokumenterede
`/no_think` kontakt og bruger mindst 512 outputtokens, så den korte demo har plads
til synlig tekst. Andre udbydere og modelaliaser beholder deres eksisterende indstillinger.

## Anvendelsesscenarier

### Foundry Local (Standard)

**Mulighed 1: Brug af FoundryLocalManager (Anbefalet)**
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

### Klientfabriksmønster

Eksemplet bruger et fabriksmønster til at oprette passende klienter:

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

### Streaming-svar

Eksemplet viser streaming til generering af svar i realtid:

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

### Konfiguration af Foundry Local

| Variabel | Beskrivelse | Standard | Påkrævet |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local-alias eller Azure-implementeringsnavn | `qwen3-0.6b` | Nej |

### Konfiguration af Azure OpenAI

| Variabel | Beskrivelse | Standard | Påkrævet |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI-ressourceendepunkt | - | Ja |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API-nøgle | - | Ja |
| `MODEL` | Azure-implementeringsnavn | `your-deployment-name` | Ja |

## Avancerede funktioner

### Automatisk tjenesteidentifikation

Eksemplet registrerer automatisk den relevante tjeneste ud fra miljøvariablerne:

1. **Azure-tilstand**: Hvis `AZURE_OPENAI_ENDPOINT` og `AZURE_OPENAI_API_KEY` er angivet
2. **Foundry Local**: Bruges som standard, når Azure-legitimationsoplysninger ikke er konfigureret

### Fejlhåndtering

- Tydelige fejlmeddelelser til fejlfinding
- Tydelige fejlmeddelelser til fejlfinding
- Korrekt undtagelseshåndtering ved netværksproblemer
- Validering af påkrævede miljøvariabler

## Ydelsesovervejelser

### Afvejninger mellem lokalt og cloud

**Fordele ved Foundry Local:**
- ✅ Ingen API-omkostninger
- ✅ Databeskyttelse (ingen data forlader enheden)
- ✅ Lav latenstid for understøttede modeller
- ✅ Fungerer offline

**Fordele ved Azure OpenAI:**
- ✅ Adgang til de nyeste store modeller
- ✅ Højere gennemløb
- ✅ Intet behov for lokal beregningskapacitet
- ✅ SLA i virksomhedsklasse

## Fejlfinding

### Almindelige problemer

1. **Fejl ved import af SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure-godkendelsesfejl:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Model ikke tilgængelig:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Tilstandstjek

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Næste trin

- **Eksempel 03**: Modelopdagelse og benchmarking
- **Eksempel 04**: Oprettelse af en Chainlit RAG-applikation
- **Eksempel 05**: Orkestrering af flere agenter
- **Eksempel 06**: Routing af modeller som værktøjer

## Referencer

- [Dokumentation til Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Livscyklus for Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Reference til Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dokumentation til OpenAI Python SDK](https://github.com/openai/openai-python)
- [Vejledning til streaming af fuldførelser](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->