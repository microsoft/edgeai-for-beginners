# Foundry Local als API-voorbeeld

Dit voorbeeld gebruikt de Foundry Local v2 Python SDK om catalogusmodellen te laden en de optionele HTTP-service te starten. Vervolgens laat het directe HTTP-integratiepatronen zien.

## Overzicht

Op basis van de officiële Foundry Local-patronen van Microsoft biedt dit voorbeeld:
- Directe REST API-integratie met FoundryLocalManager
- Implementatie van een aangepaste HTTP-client
- Modelbeheer en statusbewaking
- Afhandeling van streaming- en niet-streamingreacties
- Foutafhandeling en herhalingslogica, klaar voor productie

## Vereisten

1. **Installatie van Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python-afhankelijkheden**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Gebruik Python 3.11–3.13 met de gedeelde vereisten van Module08.

## Architectuur

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Belangrijkste functies

### 1. **Directe HTTP-integratie**
- Zuivere REST API-aanroepen zonder SDK-afhankelijkheden
- Aangepaste authenticatie en headers
- Volledige controle over de verwerking van/aanvragen en reacties

### 2. **Modelbeheer**
- Dynamisch laden en ontladen van modellen
- Statusbewaking en statuscontroles
- Verzameling van prestatiestatistieken

### 3. **Productiepatronen**
- Herhalingsmechanismen met exponentiële vertraging
- Circuit breaker voor fouttolerantie
- Uitgebreide logboekregistratie en bewaking

### 4. **Flexibele afhandeling van reacties**
- Streamingreacties voor realtime toepassingen
- Batchverwerking voor scenario's met hoge doorvoer
- Aangepaste verwerking en validatie van reacties

## Gebruiksvoorbeelden

### Basisintegratie van de API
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

### Streamingintegratie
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

### Statusbewaking
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Bestandsstructuur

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

## Microsoft Foundry Local-integratie

Dit voorbeeld volgt het patroon van de Foundry Local v2.5.0 Python SDK:

1. **SDK-integratie**: Initialiseert `Configuration` en gebruikt de `FoundryLocalManager` singleton
2. **REST-eindpunten**: Directe aanroepen naar `/v1/chat/completions` en andere eindpunten
3. **Authenticatie**: Gebruikt de API-sleutelwaarde van de lokale service `none`
4. **Modelbeheer**: Opzoeken in de catalogus, downloaden, laden en ontladen via modelhandles
5. **Foutafhandeling**: Door Microsoft aanbevolen foutcodes en reacties

## Aan de slag

1. **Afhankelijkheden installeren**
   ```bash
   pip install -r requirements.txt
   ```

2. **Basisvoorbeeld uitvoeren**
   ```bash
   python examples/basic_usage.py
   ```

3. **Streaming uitproberen**
   ```bash
   python examples/streaming.py
   ```

4. **Productieconfiguratie**
   ```bash
   python examples/production.py
   ```

## Configuratie

Omgevingsvariabelen voor aanpassing:
- `FOUNDRY_MODEL`: Standaardmodel dat moet worden gebruikt (standaard: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Time-out voor aanvragen in seconden (standaard: 30)
- `FOUNDRY_RETRIES`: Aantal herhaalpogingen (standaard: 3)
- `FOUNDRY_LOG_LEVEL`: Logboekregistratieniveau (standaard: "INFO")

## Aanbevolen procedures

1. **Verbindingsbeheer**: Herbruik HTTP-verbindingen voor betere prestaties
2. **Foutafhandeling**: Implementeer de juiste herhalingslogica met exponentiële vertraging
3. **Bronbewaking**: Houd het geheugengebruik en de prestaties van modellen bij
4. **Beveiliging**: Gebruik de juiste authenticatie, ook voor lokale services
5. **Testen**: Neem zowel unit- als integratietests op

## Probleemoplossing

### Veelvoorkomende problemen

**Service reageert niet**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Problemen met het laden van modellen**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Verbindingsfouten**
- Controleer of de geselecteerde modelalias in de SDK-catalogus bestaat
- Controleer de firewallinstellingen
- Zorg voor de juiste authenticatieheaders

## Prestatieoptimalisatie

1. **Verbindingspooling**: Gebruik sessieobjecten voor meerdere aanvragen
2. **Asynchrone bewerkingen**: Gebruik asyncio voor gelijktijdige aanvragen
3. **Caching**: Cache modelreacties waar dat gepast is
4. **Bewaking**: Houd reactietijden bij en pas time-outs aan

## Leerresultaten

Na het voltooien van dit voorbeeld begrijpt u:
- Directe REST API-integratie met Foundry Local
- Patronen voor de implementatie van aangepaste HTTP-clients
- Foutafhandeling en bewaking die klaar zijn voor productie
- De architectuur van de Microsoft Foundry Local-service
- Technieken voor prestatieoptimalisatie van lokale AI-services

## Volgende stappen

- Verken voorbeeld 08: Chattoepassing voor Windows 11
- Probeer voorbeeld 09: Orkestratie van meerdere agents
- Bekijk voorbeeld 10: Foundry Local als tools-integratie

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->