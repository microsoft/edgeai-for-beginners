# Foundry Local kao primjer API-ja

Ovaj primjer koristi Python SDK za Foundry Local v2 za učitavanje modela iz kataloga i pokretanje neobavezne HTTP usluge, a zatim prikazuje obrasce izravne HTTP integracije.

## Pregled

Na temelju službenih Microsoftovih obrazaca za Foundry Local, ovaj primjer nudi:
- Izravnu integraciju s REST API-jem putem FoundryLocalManager
- Implementaciju prilagođenog HTTP klijenta
- Upravljanje modelima i praćenje stanja
- Obradu odgovora u strujanju i bez strujanja
- Obradu pogrešaka i logiku ponovnih pokušaja spremne za produkciju

## Preduvjeti

1. **Instalacija Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python ovisnosti**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Koristite Python 3.11–3.13 sa zajedničkim zahtjevima za Module08.

## Arhitektura

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Ključne značajke

### 1. **Izravna HTTP integracija**
- Izravni REST API pozivi bez ovisnosti o SDK-u
- Prilagođena autentifikacija i zaglavlja
- Potpuna kontrola nad obradom/zahtjeva i odgovora

### 2. **Upravljanje modelima**
- Dinamičko učitavanje i uklanjanje modela
- Praćenje stanja i provjera statusa
- Prikupljanje mjernih podataka o performansama

### 3. **Obrasci za produkciju**
- Mehanizmi ponovnih pokušaja s eksponencijalnim odmakom
- Prekidač kruga za otpornost na pogreške
- Sveobuhvatno zapisivanje i praćenje

### 4. **Fleksibilna obrada odgovora**
- Odgovori u strujanju za aplikacije u stvarnom vremenu
- Skupna obrada za scenarije s velikom propusnošću
- Prilagođeno raščlanjivanje i provjera odgovora

## Primjeri korištenja

### Osnovna integracija API-ja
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

### Integracija strujanja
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

### Praćenje stanja
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Struktura datoteka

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

## Integracija s Microsoft Foundry Local

Ovaj primjer slijedi obrazac Python SDK-a za Foundry Local v2.5.0:

1. **Integracija SDK-a**: Inicijalizira `Configuration` i koristi `FoundryLocalManager` singleton
2. **REST krajnje točke**: Izravni pozivi na `/v1/chat/completions` i druge krajnje točke
3. **Autentifikacija**: Koristi vrijednost API ključa lokalne usluge `none`
4. **Upravljanje modelima**: Pretraživanje kataloga, preuzimanje, učitavanje i uklanjanje modela putem njihovih rukovalaca
5. **Obrada pogrešaka**: Microsoftove preporučene šifre pogrešaka i odgovori

## Početak rada

1. **Instalirajte ovisnosti**
   ```bash
   pip install -r requirements.txt
   ```

2. **Pokrenite osnovni primjer**
   ```bash
   python examples/basic_usage.py
   ```

3. **Isprobajte strujanje**
   ```bash
   python examples/streaming.py
   ```

4. **Postavljanje za produkciju**
   ```bash
   python examples/production.py
   ```

## Konfiguracija

Varijable okruženja za prilagodbu:
- `FOUNDRY_MODEL`: Zadani model koji će se koristiti (zadano: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Istek vremena zahtjeva u sekundama (zadano: 30)
- `FOUNDRY_RETRIES`: Broj pokušaja ponavljanja (zadano: 3)
- `FOUNDRY_LOG_LEVEL`: Razina zapisivanja (zadano: "INFO")

## Najbolji postupci

1. **Upravljanje vezama**: Ponovno koristite HTTP veze za bolje performanse
2. **Obrada pogrešaka**: Implementirajte odgovarajuću logiku ponovnih pokušaja s eksponencijalnim odmakom
3. **Praćenje resursa**: Pratite potrošnju memorije i performanse modela
4. **Sigurnost**: Koristite odgovarajuću autentifikaciju čak i za lokalne usluge
5. **Testiranje**: Uključite jedinične i integracijske testove

## Otklanjanje poteškoća

### Uobičajeni problemi

**Usluga ne odgovara**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Problemi s učitavanjem modela**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Pogreške povezivanja**
- Provjerite postoji li odabrani pseudonim modela u katalogu SDK-a
- Provjerite postavke vatrozida
- Provjerite jesu li zaglavlja za autentifikaciju ispravna

## Optimizacija performansi

1. **Združivanje veza**: Za više zahtjeva koristite objekte sesije
2. **Asinkrone operacije**: Koristite asyncio za istodobne zahtjeve
3. **Predmemoriranje**: Po potrebi predmemorirajte odgovore modela
4. **Praćenje**: Pratite vremena odgovora i prilagodite vremenska ograničenja

## Ishodi učenja

Nakon dovršetka ovog primjera razumjet ćete:
- Izravnu integraciju s REST API-jem za Foundry Local
- Obrasce implementacije prilagođenog HTTP klijenta
- Obradu pogrešaka i praćenje spremne za produkciju
- Arhitekturu usluge Microsoft Foundry Local
- Tehnike optimizacije performansi za lokalne AI usluge

## Sljedeći koraci

- Istražite primjer 08: Aplikacija za čavrljanje za Windows 11
- Isprobajte primjer 09: Orkestracija više agenata
- Pogledajte primjer 10: Integracija Foundry Local kao alata

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->