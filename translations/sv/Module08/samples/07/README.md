# Foundry Local som API-exempel

Det här exemplet använder Foundry Local v2 Python SDK för att läsa in katalogmodeller och starta den valfria HTTP-tjänsten, och visar sedan mönster för direkt HTTP-integration.

## Översikt

Det här exemplet bygger på Microsofts officiella mönster för Foundry Local och innehåller:
- Direkt REST API-integration med FoundryLocalManager
- Egen HTTP-klientimplementation
- Modellhantering och hälsokontroll
- Hantering av strömmande och icke-strömmande svar
- Färdig för produktion: felhantering och logik för nya försök

## Förutsättningar

1. **Installation av Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python-beroenden**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Använd Python 3.11–3.13 med de gemensamma beroendena i Module08.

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

## Viktiga funktioner

### 1. **Direkt HTTP-integration**
- Rena REST API-anrop utan SDK-beroenden
- Anpassad autentisering och anpassade headers
- Full kontroll över begäran/och svarshantering

### 2. **Modellhantering**
- Dynamisk inläsning och urladdning av modeller
- Hälsokontroll och statuskontroller
- Insamling av prestandamått

### 3. **Produktionsmönster**
- Mekanismer för nya försök med exponentiell backoff
- Kretsbrytare för feltolerans
- Omfattande loggning och övervakning

### 4. **Flexibel svarshantering**
- Strömmande svar för realtidsapplikationer
- Batchbearbetning för scenarier med högt dataflöde
- Anpassad svarstolkning och validering

## Användningsexempel

### Grundläggande API-integration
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

### Strömmande integration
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

### Hälsokontroll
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

Det här exemplet följer mönstret för Foundry Local v2.5.0 Python SDK:

1. **SDK-integration**: Initierar `Configuration` och använder `FoundryLocalManager` singleton-instansen
2. **REST-slutpunkter**: Direkta anrop till `/v1/chat/completions` och andra slutpunkter
3. **Autentisering**: Använder den lokala tjänstens API-nyckelvärde `none`
4. **Modellhantering**: Sökning i katalogen, hämtning, inläsning och urladdning via modellhandtag
5. **Felhantering**: Felkoder och svar som rekommenderas av Microsoft

## Kom igång

1. **Installera beroenden**
   ```bash
   pip install -r requirements.txt
   ```

2. **Kör grundexemplet**
   ```bash
   python examples/basic_usage.py
   ```

3. **Prova strömning**
   ```bash
   python examples/streaming.py
   ```

4. **Produktionskonfiguration**
   ```bash
   python examples/production.py
   ```

## Konfiguration

Miljövariabler för anpassning:
- `FOUNDRY_MODEL`: Standardmodell att använda (standard: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Tidsgräns för begäran i sekunder (standard: 30)
- `FOUNDRY_RETRIES`: Antal försök (standard: 3)
- `FOUNDRY_LOG_LEVEL`: Loggningsnivå (standard: "INFO")

## Bästa praxis

1. **Anslutningshantering**: Återanvänd HTTP-anslutningar för bättre prestanda
2. **Felhantering**: Implementera lämplig logik för nya försök med exponentiell backoff
3. **Resursövervakning**: Håll koll på modellens minnesanvändning och prestanda
4. **Säkerhet**: Använd lämplig autentisering även för lokala tjänster
5. **Testning**: Inkludera både enhets- och integrationstester

## Felsökning

### Vanliga problem

**Tjänsten svarar inte**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Problem med att läsa in modeller**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Anslutningsfel**
- Kontrollera att det valda modellaliaset finns i SDK-katalogen
- Kontrollera brandväggsinställningarna
- Se till att autentiseringsheaders är korrekt inställda

## Prestandaoptimering

1. **Anslutningspoolning**: Använd sessionsobjekt för flera begäranden
2. **Asynkrona åtgärder**: Använd asyncio för samtidiga begäranden
3. **Cachelagring**: Cachelagra modellsvar när det är lämpligt
4. **Övervakning**: Håll koll på svarstider och justera tidsgränserna

## Läranderesultat

När du har slutfört det här exemplet kommer du att förstå:
- Direkt REST API-integration med Foundry Local
- Mönster för egen HTTP-klientimplementation
- Felhantering och övervakning redo för produktion
- Microsoft Foundry Locals tjänstearkitektur
- Tekniker för prestandaoptimering av lokala AI-tjänster

## Nästa steg

- Utforska exempel 08: Chattprogram för Windows 11
- Prova exempel 09: Orkestrering av flera agenter
- Läs mer i exempel 10: Foundry Local som verktygsintegration

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->