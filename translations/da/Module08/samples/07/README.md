# Foundry Local som API-eksempel

Dette eksempel bruger Foundry Local v2 Python SDK til at indlæse modeller fra kataloget og starte den valgfrie HTTP-tjeneste, og demonstrerer derefter direkte HTTP-integrationsmønstre.

## Oversigt

Baseret på Microsofts officielle Foundry Local-mønstre indeholder dette eksempel:
- Direkte REST API-integration med FoundryLocalManager
- Brugerdefineret HTTP-klientimplementering
- Modelstyring og tilstandsovervågning
- Håndtering af svar med og uden streaming
- Produktionsklar fejlhåndtering og genforsøgslogik

## Forudsætninger

1. **Installation af Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python-afhængigheder**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Brug Python 3.11–3.13 sammen med de fælles Module08-afhængigheder.

## Arkitektur

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Nøglefunktioner

### 1. **Direkte HTTP-integration**
- Rene REST API-kald uden SDK-afhængigheder
- Brugerdefineret godkendelse og headers
- Fuld kontrol over håndtering af/anmodninger og svar

### 2. **Modelstyring**
- Dynamisk indlæsning og aflæsning af modeller
- Tilstandsovervågning og statuskontrol
- Indsamling af ydelsesmålinger

### 3. **Produktionsmønstre**
- Genforsøgsmekanismer med eksponentiel backoff
- Kredsløbsafbryder til fejltolerance
- Omfattende logføring og overvågning

### 4. **Fleksibel håndtering af svar**
- Streaming af svar til realtidsapplikationer
- Batchbehandling til scenarier med høj gennemstrømning
- Brugerdefineret parsing og validering af svar

## Eksempler på brug

### Grundlæggende API-integration
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Streaming-integration
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### Tilstandsovervågning
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Filstruktur

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Microsoft Foundry Local-integration

Dette eksempel følger mønstret for Foundry Local v2.5.0 Python SDK:

1. **SDK-integration**: Initialiserer `Configuration` og bruger singletonen `FoundryLocalManager` singleton
2. **REST-endpoints**: Direkte kald til `/v1/chat/completions` og andre endpoints
3. **Godkendelse**: Bruger værdien af den lokale tjenestes API-nøgle `none`
4. **Modelstyring**: Opslag i kataloget samt download, indlæsning og aflæsning via modelhandles
5. **Fejlhåndtering**: Fejlkoder og svar anbefalet af Microsoft

## Kom godt i gang

1. **Installer afhængigheder**
   ```bash
   pip install -r requirements.txt
   ```

2. **Kør det grundlæggende eksempel**
   ```bash
   python examples/basic_usage.py
   ```

3. **Prøv streaming**
   ```bash
   python examples/streaming.py
   ```

4. **Produktionsopsætning**
   ```bash
   python examples/production.py
   ```

## Konfiguration

Miljøvariabler til tilpasning:
- `FOUNDRY_MODEL`: Standardmodel, der skal bruges (standard: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Timeout for anmodninger i sekunder (standard: 30)
- `FOUNDRY_RETRIES`: Antal genforsøg (standard: 3)
- `FOUNDRY_LOG_LEVEL`: Logføringsniveau (standard: "INFO")

## Bedste praksis

1. **Forbindelsesstyring**: Genbrug HTTP-forbindelser for at opnå bedre ydeevne
2. **Fejlhåndtering**: Implementer korrekt genforsøgslogik med eksponentiel backoff
3. **Ressourceovervågning**: Hold øje med modellens hukommelsesforbrug og ydeevne
4. **Sikkerhed**: Brug korrekt godkendelse, også for lokale tjenester
5. **Test**: Medtag både enheds- og integrationstest

## Fejlfinding

### Almindelige problemer

**Tjenesten svarer ikke**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Problemer med indlæsning af modeller**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Forbindelsesfejl**
- Kontrollér, at det valgte modelalias findes i SDK-kataloget
- Kontrollér firewallindstillingerne
- Sørg for, at godkendelsesheaders er korrekte

## Ydelsesoptimering

1. **Forbindelsespooling**: Brug sessionsobjekter til flere anmodninger
2. **Asynkrone operationer**: Udnyt asyncio til samtidige anmodninger
3. **Caching**: Cachelagr modelsvar, hvor det er relevant
4. **Overvågning**: Hold øje med svartider, og justér timeouts

## Læringsmål

Når du har gennemført dette eksempel, vil du forstå:
- Direkte REST API-integration med Foundry Local
- Mønstre for brugerdefineret HTTP-klientimplementering
- Produktionsklar fejlhåndtering og overvågning
- Microsoft Foundry Locals tjenestearkitektur
- Teknikker til ydelsesoptimering af lokale AI-tjenester

## Næste trin

- Udforsk eksempel 08: Chatprogram til Windows 11
- Prøv eksempel 09: Orkestrering af flere agenter
- Læs om eksempel 10: Foundry Local som værktøjsintegration

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->