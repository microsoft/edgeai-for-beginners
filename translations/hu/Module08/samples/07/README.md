# Foundry Local API-ként – példa

Ez a példa a Foundry Local v2 Python SDK-t használja katalógusmodellek betöltésére és az opcionális HTTP-szolgáltatás elindítására, majd közvetlen HTTP-integrációs mintákat mutat be.

## Áttekintés

A Microsoft hivatalos Foundry Local-mintái alapján ez a példa a következőket mutatja be:
- Közvetlen REST API-integráció a FoundryLocalManager használatával
- Egyéni HTTP-kliens megvalósítása
- Modellkezelés és állapotfelügyelet
- Streaming és nem streaming válaszok kezelése
- Éles környezetben is használható hibakezelés és újrapróbálkozási logika

## Előfeltételek

1. **A Foundry Local telepítése**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python-függőségek**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Használja a Python 3.11–3.13-as verzióját a megosztott Module08 követelményfájllal.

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

## Főbb funkciók

### 1. **Közvetlen HTTP-integráció**
- Tiszta REST API-hívások SDK-függőségek nélkül
- Egyéni hitelesítés és fejlécek
- Teljes körű vezérlés a kérések/és válaszok kezelése felett

### 2. **Modellkezelés**
- Modellek dinamikus betöltése és eltávolítása
- Állapotfelügyelet és állapotellenőrzések
- Teljesítménymutatók gyűjtése

### 3. **Éles környezetre jellemző minták**
- Újrapróbálkozási mechanizmusok exponenciális várakozással
- Megszakító mechanizmus a hibatűrés érdekében
- Átfogó naplózás és felügyelet

### 4. **Rugalmas válaszkezelés**
- Streaming válaszok valós idejű alkalmazásokhoz
- Kötegelt feldolgozás nagy áteresztőképességű helyzetekhez
- Egyéni válaszfeldolgozás és -érvényesítés

## Használati példák

### Alapvető API-integráció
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

### Streamingintegráció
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

### Állapotfelügyelet
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Fájlszerkezet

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

## Integráció a Microsoft Foundry Locallal

Ez a példa a Foundry Local v2.5.0 Python SDK mintáját követi:

1. **SDK-integráció**: Inicializálja a `Configuration` és használja a `FoundryLocalManager` egypéldányos példányt
2. **REST-végpontok**: Közvetlen hívások a `/v1/chat/completions` és más végpontokhoz
3. **Hitelesítés**: A helyi szolgáltatás API-kulcsának értékét használja `none`
4. **Modellkezelés**: Katalóguskeresés, letöltés, betöltés és eltávolítás modellkezelőkön keresztül
5. **Hibakezelés**: A Microsoft által ajánlott hibakódok és válaszok

## Első lépések

1. **Függőségek telepítése**
   ```bash
   pip install -r requirements.txt
   ```

2. **Alapvető példa futtatása**
   ```bash
   python examples/basic_usage.py
   ```

3. **Streaming kipróbálása**
   ```bash
   python examples/streaming.py
   ```

4. **Éles környezet beállítása**
   ```bash
   python examples/production.py
   ```

## Konfiguráció

Testreszabáshoz használható környezeti változók:
- `FOUNDRY_MODEL`: Alapértelmezésben használandó modell (alapértelmezett: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Kérés időtúllépése másodpercben (alapértelmezett: 30)
- `FOUNDRY_RETRIES`: Újrapróbálkozások száma (alapértelmezett: 3)
- `FOUNDRY_LOG_LEVEL`: Naplózási szint (alapértelmezett: "INFO")

## Bevált gyakorlatok

1. **Kapcsolatkezelés**: A jobb teljesítmény érdekében használja újra a HTTP-kapcsolatokat
2. **Hibakezelés**: Alkalmazzon megfelelő újrapróbálkozási logikát exponenciális várakozással
3. **Erőforrás-felügyelet**: Kövesse nyomon a modell memóriahasználatát és teljesítményét
4. **Biztonság**: Használjon megfelelő hitelesítést a helyi szolgáltatások esetében is
5. **Tesztelés**: Készítsen egység- és integrációs teszteket is

## Hibaelhárítás

### Gyakori problémák

**A szolgáltatás nem válaszol**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Modellbetöltési problémák**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Kapcsolódási hibák**
- Ellenőrizze, hogy a kiválasztott modellalias létezik-e az SDK katalógusában
- Ellenőrizze a tűzfalbeállításokat
- Győződjön meg róla, hogy a hitelesítési fejlécek megfelelőek

## Teljesítményoptimalizálás

1. **Kapcsolatkészletezés**: Több kéréshez használjon munkamenet-objektumokat
2. **Aszinkron műveletek**: Használja ki az asyncio lehetőségeit párhuzamos kérésekhez
3. **Gyorsítótárazás**: Szükség esetén tárolja gyorsítótárban a modell válaszait
4. **Felügyelet**: Kövesse nyomon a válaszidőket, és ennek megfelelően módosítsa az időtúllépéseket

## Tanulási eredmények

A példa elvégzése után meg fogja érteni a következőket:
- Közvetlen REST API-integráció a Foundry Locallal
- Egyéni HTTP-kliens-megvalósítási minták
- Éles környezetben is használható hibakezelés és felügyelet
- A Microsoft Foundry Local szolgáltatásarchitektúrája
- Helyi MI-szolgáltatások teljesítményoptimalizálási technikái

## Következő lépések

- Tekintse meg a 08. példát: Csevegőalkalmazás Windows 11-re
- Próbálja ki a 09. példát: Többügynökös összehangolás
- Ismerje meg a 10. példát: Foundry Local integráció eszközökként

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->