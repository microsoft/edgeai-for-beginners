# Foundry Local bilang Halimbawa ng API

Ginagamit ng halimbawang ito ang Foundry Local v2 Python SDK upang mag-load ng mga modelo mula sa catalog at simulan ang opsyonal nitong HTTP service, at pagkatapos ay ipinapakita ang mga pattern ng direktang integrasyon sa HTTP.

## Pangkalahatang-ideya

Batay sa mga opisyal na pattern ng Foundry Local ng Microsoft, ibinibigay ng halimbawang ito ang mga sumusunod:
- Direktang integrasyon sa REST API gamit ang FoundryLocalManager
- Pasadyang implementasyon ng HTTP client
- Pamamahala ng modelo at pagsubaybay sa kalusugan
- Pangangasiwa sa mga streaming at hindi streaming na tugon
- Pangangasiwa ng error at lohika sa muling pagsubok na handa para sa produksyon

## Mga Kinakailangan

1. **Pag-install ng Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Mga Dependency ng Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Gamitin ang Python 3.11–3.13 kasama ang mga kinakailangan sa shared na Module08.

## Arkitektura

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Mahahalagang Feature

### 1. **Direktang Integrasyon sa HTTP**
- Mga purong tawag sa REST API nang walang dependency sa SDK
- Pasadyang authentication at mga header
- Ganap na kontrol sa pangangasiwa ng/kahilingan at tugon

### 2. **Pamamahala ng Modelo**
- Dynamic na pag-load at pag-unload ng modelo
- Pagsubaybay sa kalusugan at pagsusuri ng status
- Pangangalap ng mga sukatan ng performance

### 3. **Mga Pattern para sa Produksyon**
- Mga mekanismo ng muling pagsubok na may palugit na exponential backoff
- Circuit breaker para sa fault tolerance
- Komprehensibong pag-log at pagsubaybay

### 4. **Flexible na Pangangasiwa sa Tugon**
- Mga streaming na tugon para sa mga real-time na application
- Pagproseso ng batch para sa mga sitwasyong nangangailangan ng mataas na throughput
- Pasadyang pag-parse at pagpapatunay ng tugon

## Mga Halimbawa ng Paggamit

### Pangunahing Integrasyon sa API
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

### Integrasyon ng Streaming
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

### Pagsubaybay sa Kalusugan
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Istruktura ng File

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

## Integrasyon sa Microsoft Foundry Local

Sinusunod ng halimbawang ito ang pattern ng Foundry Local v2.5.0 Python SDK:

1. **Integrasyon sa SDK**: Nag-i-initialize ng `Configuration` at ginagamit ang `FoundryLocalManager` singleton
2. **Mga REST Endpoint**: Mga direktang tawag sa `/v1/chat/completions` at iba pang endpoint
3. **Authentication**: Ginagamit ang halaga ng API key ng lokal na serbisyo `none`
4. **Pamamahala ng Modelo**: Paghahanap sa catalog, pag-download, pag-load, at pag-unload gamit ang mga model handle
5. **Pangangasiwa ng Error**: Mga code ng error at tugon na inirerekomenda ng Microsoft

## Pagsisimula

1. **Mag-install ng mga Dependency**
   ```bash
   pip install -r requirements.txt
   ```

2. **Patakbuhin ang Pangunahing Halimbawa**
   ```bash
   python examples/basic_usage.py
   ```

3. **Subukan ang Streaming**
   ```bash
   python examples/streaming.py
   ```

4. **Pag-setup para sa Produksyon**
   ```bash
   python examples/production.py
   ```

## Configuration

Mga variable ng environment para sa pag-customize:
- `FOUNDRY_MODEL`: Default na modelong gagamitin (default: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Timeout ng kahilingan sa segundo (default: 30)
- `FOUNDRY_RETRIES`: Bilang ng mga pagtatangkang muli (default: 3)
- `FOUNDRY_LOG_LEVEL`: Antas ng pag-log (default: "INFO")

## Mga Pinakamahusay na Kasanayan

1. **Pamamahala ng Koneksyon**: Gumamit muli ng mga koneksyong HTTP para sa mas mahusay na performance
2. **Pangangasiwa ng Error**: Magpatupad ng wastong lohika sa muling pagsubok na may palugit na exponential backoff
3. **Pagsubaybay sa Resource**: Subaybayan ang paggamit ng memorya ng modelo at performance
4. **Seguridad**: Gumamit ng wastong authentication kahit para sa mga lokal na serbisyo
5. **Pagsubok**: Magsama ng mga unit test at integration test

## Pag-troubleshoot

### Mga Karaniwang Isyu

**Hindi Tumutugon ang Serbisyo**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Mga Isyu sa Pag-load ng Modelo**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Mga Error sa Koneksyon**
- Tiyaking umiiral sa SDK catalog ang alias ng napiling modelo
- Suriin ang mga setting ng firewall
- Tiyaking wasto ang mga header ng authentication

## Pag-optimize ng Performance

1. **Pag-pool ng Koneksyon**: Gumamit ng mga session object para sa maraming kahilingan
2. **Mga Asynchronous na Operasyon**: Gamitin ang asyncio para sa magkakasabay na kahilingan
3. **Pag-cache**: I-cache ang mga tugon ng modelo kung naaangkop
4. **Pagsubaybay**: Subaybayan ang mga oras ng pagtugon at isaayos ang mga timeout

## Mga Kinalabasan ng Pagkatuto

Pagkatapos makumpleto ang halimbawang ito, mauunawaan mo ang mga sumusunod:
- Direktang integrasyon sa REST API gamit ang Foundry Local
- Mga pattern ng pasadyang implementasyon ng HTTP client
- Pangangasiwa ng error at pagsubaybay na handa para sa produksyon
- Arkitektura ng serbisyo ng Microsoft Foundry Local
- Mga teknik sa pag-optimize ng performance para sa mga lokal na serbisyo ng AI

## Mga Susunod na Hakbang

- Tuklasin ang Sample 08: Windows 11 Chat Application
- Subukan ang Sample 09: Multi-Agent Orchestration
- Alamin ang Sample 10: Foundry Local bilang Integrasyon ng Tools

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->