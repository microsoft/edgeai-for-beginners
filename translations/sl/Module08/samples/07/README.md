# Foundry Local kot primer API-ja

Ta primer uporablja Python SDK Foundry Local v2 za nalaganje modelov iz kataloga in zagon izbirne storitve HTTP, nato pa prikaže načine neposredne integracije prek HTTP.

## Pregled

Ta primer, ki temelji na uradnih vzorcih za Foundry Local podjetja Microsoft, vključuje:
- neposredno integracijo z REST API-jem prek FoundryLocalManager
- izvedbo odjemalca HTTP po meri
- upravljanje modelov in spremljanje stanja
- obravnavo pretočnih odgovorov in odgovorov brez pretakanja
- obravnavo napak in logiko ponovnih poskusov, pripravljeni za produkcijsko okolje

## Predpogoji

1. **Namestitev Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Odvisnosti Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Uporabite Python 3.11–3.13 ter skupne zahteve za Module08.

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

## Ključne funkcije

### 1. **Neposredna integracija prek HTTP**
- Neposredni klici REST API-ja brez odvisnosti od SDK-ja
- Preverjanje pristnosti in glave po meri
- zahtevami/odgovori

### 2. **Upravljanje modelov**
- Dinamično nalaganje in odstranjevanje modelov
- Spremljanje stanja in preverjanje statusa
- Zbiranje meritev zmogljivosti

### 3. **Vzorci za produkcijsko okolje**
- Mehanizmi ponovnih poskusov z eksponentnim povečevanjem intervala
- Odklopnik za odpornost na napake
- Obsežno beleženje in spremljanje

### 4. **Prilagodljiva obravnava odgovorov**
- Pretočni odgovori za aplikacije v realnem času
- Paketna obdelava za scenarije z veliko prepustnostjo
- Razčlenjevanje in preverjanje odgovorov po meri

## Primeri uporabe

### Osnovna integracija z API-jem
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

### Integracija pretočnega prenosa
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

### Spremljanje stanja
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Struktura datotek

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

## Integracija z Microsoft Foundry Local

Ta primer sledi vzorcu Python SDK-ja Foundry Local v2.5.0:

1. **Integracija s SDK-jem**: Inicializira `Configuration` in uporablja `FoundryLocalManager` enkratno instanco
2. **Končne točke REST**: Neposredni klici na `/v1/chat/completions` in druge končne točke
3. **Preverjanje pristnosti**: Uporablja vrednost ključa API-ja lokalne storitve `none`
4. **Upravljanje modelov**: Iskanje v katalogu, prenos, nalaganje in odstranjevanje prek ročic modelov
5. **Obravnava napak**: Kode napak in odgovori, ki jih priporoča Microsoft

## Začetek

1. **Namestite odvisnosti**
   ```bash
   pip install -r requirements.txt
   ```

2. **Zaženite osnovni primer**
   ```bash
   python examples/basic_usage.py
   ```

3. **Preizkusite pretočni prenos**
   ```bash
   python examples/streaming.py
   ```

4. **Nastavitev za produkcijsko okolje**
   ```bash
   python examples/production.py
   ```

## Konfiguracija

Spremenljivke okolja za prilagajanje:
- `FOUNDRY_MODEL`: Privzeti model za uporabo (privzeto: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Časovna omejitev zahteve v sekundah (privzeto: 30)
- `FOUNDRY_RETRIES`: Število ponovnih poskusov (privzeto: 3)
- `FOUNDRY_LOG_LEVEL`: Raven beleženja (privzeto: "INFO")

## Najboljše prakse

1. **Upravljanje povezav**: Za boljšo zmogljivost ponovno uporabite povezave HTTP
2. **Obravnava napak**: Uvedite ustrezno logiko ponovnih poskusov z eksponentnim povečevanjem intervala
3. **Spremljanje virov**: Spremljajte porabo pomnilnika modelov in njihovo zmogljivost
4. **Varnost**: Tudi za lokalne storitve uporabite ustrezno preverjanje pristnosti
5. **Testiranje**: Vključite tako teste enot kot integracijske teste

## Odpravljanje težav

### Pogoste težave

**Storitev se ne odziva**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Težave pri nalaganju modela**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Napake pri povezavi**
- Preverite, ali izbrani vzdevek modela obstaja v katalogu SDK-ja
- Preverite nastavitve požarnega zidu
- Zagotovite ustrezne glave za preverjanje pristnosti

## Optimizacija zmogljivosti

1. **Združevanje povezav**: Za več zahtev uporabite objekte seje
2. **Asinhrone operacije**: Za sočasne zahteve uporabite asyncio
3. **Predpomnjenje**: Po potrebi predpomnite odgovore modela
4. **Spremljanje**: Spremljajte čase odziva in prilagajajte časovne omejitve

## Kaj se boste naučili

Po končanem delu s tem primerom boste razumeli:
- neposredno integracijo z REST API-jem Foundry Local
- načine izvedbe odjemalca HTTP po meri
- obravnavo napak in spremljanje, pripravljena za produkcijsko okolje
- arhitekturo storitve Microsoft Foundry Local
- tehnike optimizacije zmogljivosti za lokalne storitve AI

## Naslednji koraki

- Raziščite primer 08: Aplikacija za klepet v sistemu Windows 11
- Preizkusite primer 09: Orkestracija več agentov
- Spoznajte primer 10: Foundry Local kot integracija orodij

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->