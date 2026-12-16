# Foundry Local ako ukážka API

Táto ukážka používa Python SDK Foundry Local v2 na načítanie modelov z katalógu a spustenie voliteľnej služby HTTP a následne ukazuje možnosti priamej integrácie cez HTTP.

## Prehľad

Táto ukážka vychádza z oficiálnych postupov Microsoftu pre Foundry Local a ponúka:
- Priamu integráciu s REST API pomocou FoundryLocalManager
- Vlastnú implementáciu klienta HTTP
- Správu modelov a monitorovanie stavu
- Spracovanie streamovaných odpovedí aj odpovedí bez streamovania
- Ošetrenie chýb a logiku opakovania požiadaviek pripravené na produkčné použitie

## Požiadavky

1. **Inštalácia Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Závislosti Pythonu**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Používajte Python 3.11–3.13 so zdieľanými požiadavkami Module08.

## Architektúra

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Kľúčové funkcie

### 1. **Priama integrácia cez HTTP**
- Čisté volania REST API bez závislostí od SDK
- Vlastné overovanie a hlavičky
- Plná kontrola nad požiadavkami/a spracovaním odpovedí

### 2. **Správa modelov**
- Dynamické načítavanie a uvoľňovanie modelov
- Monitorovanie stavu a kontroly stavu
- Zhromažďovanie výkonnostných metrík

### 3. **Postupy pre produkčné prostredie**
- Mechanizmy opakovania s exponenciálnym oneskorením
- Istič na zabezpečenie odolnosti voči chybám
- Komplexné zaznamenávanie a monitorovanie

### 4. **Flexibilné spracovanie odpovedí**
- Streamované odpovede pre aplikácie v reálnom čase
- Dávkové spracovanie pre scenáre s vysokou priepustnosťou
- Vlastné parsovanie a overovanie odpovedí

## Príklady použitia

### Základná integrácia API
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

### Integrácia streamovania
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

### Monitorovanie stavu
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Štruktúra súborov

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

## Integrácia s Microsoft Foundry Local

Táto ukážka sa riadi vzorom Python SDK Foundry Local v2.5.0:

1. **Integrácia SDK**: Inicializuje `Configuration` a používa `FoundryLocalManager` singleton
2. **Koncové body REST**: Priame volania na `/v1/chat/completions` a ďalšie koncové body
3. **Overovanie**: Používa hodnotu kľúča API lokálnej služby `none`
4. **Správa modelov**: Vyhľadanie v katalógu, stiahnutie, načítanie a uvoľnenie pomocou obslužných objektov modelov
5. **Ošetrenie chýb**: Kódy chýb a odpovede odporúčané spoločnosťou Microsoft

## Začíname

1. **Inštalácia závislostí**
   ```bash
   pip install -r requirements.txt
   ```

2. **Spustenie základného príkladu**
   ```bash
   python examples/basic_usage.py
   ```

3. **Vyskúšanie streamovania**
   ```bash
   python examples/streaming.py
   ```

4. **Nastavenie pre produkčné prostredie**
   ```bash
   python examples/production.py
   ```

## Konfigurácia

Premenné prostredia na prispôsobenie:
- `FOUNDRY_MODEL`: Predvolený model, ktorý sa má použiť (predvolené: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Časový limit požiadavky v sekundách (predvolené: 30)
- `FOUNDRY_RETRIES`: Počet pokusov o opakovanie (predvolené: 3)
- `FOUNDRY_LOG_LEVEL`: Úroveň zaznamenávania (predvolené: "INFO")

## Osvedčené postupy

1. **Správa pripojení**: Opätovne používajte pripojenia HTTP, aby ste dosiahli lepší výkon
2. **Ošetrenie chýb**: Implementujte správnu logiku opakovania s exponenciálnym oneskorením
3. **Monitorovanie zdrojov**: Sledujte využitie pamäte modelmi a ich výkon
4. **Zabezpečenie**: Používajte správne overovanie aj pri lokálnych službách
5. **Testovanie**: Zahŕňajte testy jednotiek aj integračné testy

## Riešenie problémov

### Bežné problémy

**Služba neodpovedá**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Problémy s načítaním modelu**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Chyby pripojenia**
- Skontrolujte, či vybratý alias modelu existuje v katalógu SDK
- Skontrolujte nastavenia brány firewall
- Uistite sa, že sú nastavené správne hlavičky overovania

## Optimalizácia výkonu

1. **Združovanie pripojení**: Pri viacerých požiadavkách používajte objekty relácie
2. **Asynchrónne operácie**: Využívajte asyncio na súbežné požiadavky
3. **Ukladanie do vyrovnávacej pamäte**: V prípade potreby ukladajte odpovede modelu do vyrovnávacej pamäte
4. **Monitorovanie**: Sledujte časy odozvy a podľa potreby upravujte časové limity

## Čo sa naučíte

Po dokončení tejto ukážky budete rozumieť:
- Priamej integrácii REST API s Foundry Local
- Vzorom implementácie vlastného klienta HTTP
- Ošetrovaniu chýb a monitorovaniu pripraveným na produkčné použitie
- Architektúre služby Microsoft Foundry Local
- Technikám optimalizácie výkonu lokálnych služieb AI

## Ďalšie kroky

- Preskúmajte ukážku 08: Chatovacia aplikácia pre Windows 11
- Vyskúšajte ukážku 09: Orchestrácia viacerých agentov
- Pozrite si ukážku 10: Foundry Local ako integrácia nástrojov

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->