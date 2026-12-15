# Ukázka Foundry Local jako API

Tato ukázka používá Python SDK Foundry Local v2 k načtení modelů z katalogu a spuštění volitelné služby HTTP. Poté předvádí vzory přímé integrace přes HTTP.

## Přehled

Tato ukázka vychází z oficiálních vzorů Microsoft Foundry Local a nabízí:
- Přímou integraci s REST API pomocí FoundryLocalManager
- Vlastní implementaci klienta HTTP
- Správu modelů a sledování jejich stavu
- Zpracování streamovaných i nestreamovaných odpovědí
- Zpracování chyb a logiku opakování požadavků připravené pro produkční prostředí

## Požadavky

1. **Instalace Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Závislosti Pythonu**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Použijte Python 3.11–3.13 a sdílené požadavky Module08.

## Architektura

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Klíčové funkce

### 1. **Přímá integrace přes HTTP**
- Přímá volání REST API bez závislostí na SDK
- Vlastní ověřování a hlavičky
- Plná kontrola nad požadavky/a zpracováním odpovědí

### 2. **Správa modelů**
- Dynamické načítání a uvolňování modelů
- Sledování stavu a kontroly stavu
- Shromažďování výkonnostních metrik

### 3. **Produkční vzory**
- Mechanismy opakování požadavků s exponenciálním prodlužováním prodlev
- Přerušovač obvodu pro odolnost proti chybám
- Komplexní protokolování a monitorování

### 4. **Flexibilní zpracování odpovědí**
- Streamované odpovědi pro aplikace v reálném čase
- Dávkové zpracování pro scénáře s vysokou propustností
- Vlastní parsování a ověřování odpovědí

## Příklady použití

### Základní integrace s API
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

### Streamovaná integrace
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

### Sledování stavu
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Struktura souborů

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

## Integrace s Microsoft Foundry Local

Tato ukázka využívá vzor Python SDK Foundry Local v2.5.0:

1. **Integrace se SDK**: Inicializuje `Configuration` a používá `FoundryLocalManager` singleton
2. **Koncové body REST**: Přímá volání `/v1/chat/completions` a dalších koncových bodů
3. **Ověřování**: Používá hodnotu klíče API místní služby `none`
4. **Správa modelů**: Vyhledávání v katalogu, stahování, načítání a uvolňování prostřednictvím popisovačů modelů
5. **Zpracování chyb**: Chybové kódy a odpovědi doporučené společností Microsoft

## Začínáme

1. **Instalace závislostí**
   ```bash
   pip install -r requirements.txt
   ```

2. **Spuštění základního příkladu**
   ```bash
   python examples/basic_usage.py
   ```

3. **Vyzkoušení streamování**
   ```bash
   python examples/streaming.py
   ```

4. **Nastavení produkčního prostředí**
   ```bash
   python examples/production.py
   ```

## Konfigurace

Proměnné prostředí pro přizpůsobení:
- `FOUNDRY_MODEL`: Výchozí model, který se má použít (výchozí: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Časový limit požadavku v sekundách (výchozí: 30)
- `FOUNDRY_RETRIES`: Počet pokusů o opakování (výchozí: 3)
- `FOUNDRY_LOG_LEVEL`: Úroveň protokolování (výchozí: "INFO")

## Osvědčené postupy

1. **Správa připojení**: Pro lepší výkon znovu používejte připojení HTTP
2. **Zpracování chyb**: Implementujte správnou logiku opakování požadavků s exponenciálním prodlužováním prodlev
3. **Sledování prostředků**: Sledujte využití paměti modely a jejich výkon
4. **Zabezpečení**: Používejte řádné ověřování i u místních služeb
5. **Testování**: Zahrňte jednotkové i integrační testy

## Řešení problémů

### Časté problémy

**Služba neodpovídá**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Problémy s načítáním modelu**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Chyby připojení**
- Zkontrolujte, zda vybraný alias modelu existuje v katalogu SDK
- Zkontrolujte nastavení brány firewall
- Zajistěte správné hlavičky ověřování

## Optimalizace výkonu

1. **Sdružování připojení**: Pro více požadavků používejte objekty relace
2. **Asynchronní operace**: Pro souběžné požadavky využijte asyncio
3. **Ukládání do mezipaměti**: Vhodné odpovědi modelů ukládejte do mezipaměti
4. **Monitorování**: Sledujte dobu odezvy a upravujte časové limity

## Co se naučíte

Po dokončení této ukázky budete rozumět:
- Přímé integraci s REST API Foundry Local
- Vzorům vlastní implementace klienta HTTP
- Zpracování chyb a monitorování připraveným pro produkční prostředí
- Architektuře služby Microsoft Foundry Local
- Technikám optimalizace výkonu místních služeb AI

## Další kroky

- Prozkoumejte ukázku 08: Chatovací aplikace pro Windows 11
- Vyzkoušejte ukázku 09: Orchestrace více agentů
- Seznamte se s ukázkou 10: Integrace Foundry Local jako nástrojů

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->