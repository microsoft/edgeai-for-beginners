# Foundry Local som API-eksempel

Dette eksemplet bruker Foundry Local v2 Python SDK til å laste inn modeller fra katalogen og starte den valgfrie HTTP-tjenesten, og demonstrerer deretter direkte HTTP-integrasjonsmønstre.

## Oversikt

Basert på Microsofts offisielle Foundry Local-mønstre inneholder dette eksemplet:
- Direkte REST API-integrasjon med FoundryLocalManager
- Egendefinert HTTP-klientimplementering
- Modelladministrasjon og helsetilstandsovervåking
- Håndtering av strømmede og ikke-strømmede svar
- Feilhåndtering og logikk for nye forsøk, klar for produksjon

## Forutsetninger

1. **Installasjon av Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python-avhengigheter**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Bruk Python 3.11–3.13 med de delte Module08-avhengighetene.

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

## Nøkkelfunksjoner

### 1. **Direkte HTTP-integrasjon**
- Rene REST API-kall uten SDK-avhengigheter
- Egendefinert autentisering og headere
- Full kontroll over forespørsels/og svarhåndtering

### 2. **Modelladministrasjon**
- Dynamisk innlasting og utlasting av modeller
- Helsetilstandsovervåking og statussjekker
- Innsamling av ytelsesmålinger

### 3. **Produksjonsmønstre**
- Mekanismer for nye forsøk med eksponentiell tilbakekobling
- Kretsbryter for feiltoleranse
- Omfattende logging og overvåking

### 4. **Fleksibel svarhåndtering**
- Strømmede svar for sanntidsapplikasjoner
- Batchbehandling for scenarier med høy gjennomstrømming
- Egendefinert svaranalyse og validering

## Brukseksempler

### Grunnleggende API-integrasjon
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

### Strømmeintegrasjon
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

### Helsetilstandsovervåking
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

## Microsoft Foundry Local-integrasjon

Dette eksemplet følger mønsteret for Foundry Local v2.5.0 Python SDK:

1. **SDK-integrasjon**: Initialiserer `Configuration` og bruker `FoundryLocalManager` singletonen
2. **REST-endepunkter**: Direkte kall til `/v1/chat/completions` og andre endepunkter
3. **Autentisering**: Bruker API-nøkkelverdien for den lokale tjenesten `none`
4. **Modelladministrasjon**: Oppslag i katalogen samt nedlasting, innlasting og utlasting via modellreferanser
5. **Feilhåndtering**: Microsoft-anbefalte feilkoder og svar

## Kom i gang

1. **Installer avhengigheter**
   ```bash
   pip install -r requirements.txt
   ```

2. **Kjør det grunnleggende eksemplet**
   ```bash
   python examples/basic_usage.py
   ```

3. **Prøv strømming**
   ```bash
   python examples/streaming.py
   ```

4. **Produksjonsoppsett**
   ```bash
   python examples/production.py
   ```

## Konfigurasjon

Miljøvariabler for tilpasning:
- `FOUNDRY_MODEL`: Standardmodell som skal brukes (standard: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Tidsavbrudd for forespørsler i sekunder (standard: 30)
- `FOUNDRY_RETRIES`: Antall forsøk på nytt (standard: 3)
- `FOUNDRY_LOG_LEVEL`: Loggingsnivå (standard: "INFO")

## Beste praksis

1. **Tilkoblingsadministrasjon**: Gjenbruk HTTP-tilkoblinger for bedre ytelse
2. **Feilhåndtering**: Implementer god logikk for nye forsøk med eksponentiell tilbakekobling
3. **Ressursovervåking**: Følg med på modellens minnebruk og ytelse
4. **Sikkerhet**: Bruk riktig autentisering, også for lokale tjenester
5. **Testing**: Inkluder både enhets- og integrasjonstester

## Feilsøking

### Vanlige problemer

**Tjenesten svarer ikke**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Problemer med innlasting av modeller**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Tilkoblingsfeil**
- Kontroller at aliaset for den valgte modellen finnes i SDK-katalogen
- Kontroller brannmurinnstillingene
- Sørg for at autentiseringsheadere er riktige

## Ytelsesoptimalisering

1. **Tilkoblingspooling**: Bruk sesjonsobjekter for flere forespørsler
2. **Asynkrone operasjoner**: Bruk asyncio for samtidige forespørsler
3. **Bufring**: Bufre modellsvar der det er hensiktsmessig
4. **Overvåking**: Følg med på svartider og juster tidsavbrudd

## Læringsutbytte

Når du har fullført dette eksemplet, vil du forstå:
- Direkte REST API-integrasjon med Foundry Local
- Mønstre for egendefinert HTTP-klientimplementering
- Feilhåndtering og overvåking som er klar for produksjon
- Arkitekturen til Microsoft Foundry Local-tjenesten
- Teknikker for ytelsesoptimalisering av lokale AI-tjenester

## Neste trinn

- Utforsk eksempel 08: Chatprogram for Windows 11
- Prøv eksempel 09: Orkestrering av flere agenter
- Lær om eksempel 10: Foundry Local som verktøyintegrasjon

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->