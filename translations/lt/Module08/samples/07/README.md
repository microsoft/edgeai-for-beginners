# Foundry Local kaip API pavyzdys

Šiame pavyzdyje naudojamas Foundry Local v2 Python SDK katalogo modeliams įkelti ir pasirinktinei HTTP paslaugai paleisti, o tada parodomi tiesioginės integracijos per HTTP būdai.

## Apžvalga

Remiantis oficialiais Microsoft Foundry Local šablonais, šiame pavyzdyje pateikiama:
- Tiesioginė integracija su REST API naudojant FoundryLocalManager
- Pasirinktinė HTTP kliento realizacija
- Modelių valdymas ir veikimo būklės stebėjimas
- Srautinių ir ne srautinių atsakymų apdorojimas
- Paruoštas naudoti produkcinėje aplinkoje klaidų apdorojimas ir pakartojimo logika

## Būtinosios sąlygos

1. **Foundry Local įdiegimas**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python priklausomybės**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Naudokite Python 3.11–3.13 ir bendrąsias Module08 priklausomybes.

## Architektūra

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Pagrindinės funkcijos

### 1. **Tiesioginė integracija per HTTP**
- Tiesioginiai REST API iškvietimai be SDK priklausomybių
- Pasirinktinis autentifikavimas ir antraštės
- Visiška užklausų/atsakymų apdorojimo kontrolė

### 2. **Modelių valdymas**
- Dinaminis modelių įkėlimas ir iškėlimas
- Veikimo būklės stebėjimas ir būsenos tikrinimas
- Našumo metrikų rinkimas

### 3. **Produkcinei aplinkai skirti šablonai**
- Pakartojimo mechanizmai su eksponentiniu laukimu
- Atsparumą gedimams užtikrinantis grandinės pertraukiklis
- Išsamus registravimas ir stebėjimas

### 4. **Lankstus atsakymų apdorojimas**
- Srautiniai atsakymai realiojo laiko programoms
- Paketinis apdorojimas didelio pralaidumo scenarijams
- Pasirinktinis atsakymų analizavimas ir tikrinimas

## Naudojimo pavyzdžiai

### Pagrindinė integracija su API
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

### Srautinė integracija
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

### Veikimo būklės stebėjimas
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Failų struktūra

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

## Integracija su Microsoft Foundry Local

Šiame pavyzdyje laikomasi Foundry Local v2.5.0 Python SDK šablono:

1. **Integracija su SDK**: Inicializuoja `Configuration` ir naudoja `FoundryLocalManager` singletoną
2. **REST galiniai punktai**: Tiesioginiai iškvietimai į `/v1/chat/completions` ir kitus galinius punktus
3. **Autentifikavimas**: Naudojama vietinės paslaugos API rakto reikšmė `none`
4. **Modelių valdymas**: Modelių paieška kataloge, atsisiuntimas, įkėlimas ir iškėlimas naudojant modelių nuorodas
5. **Klaidų apdorojimas**: Microsoft rekomenduojami klaidų kodai ir atsakymai

## Darbo pradžia

1. **Įdiekite priklausomybes**
   ```bash
   pip install -r requirements.txt
   ```

2. **Paleiskite pagrindinį pavyzdį**
   ```bash
   python examples/basic_usage.py
   ```

3. **Išbandykite srautinį apdorojimą**
   ```bash
   python examples/streaming.py
   ```

4. **Paruošimas produkcinei aplinkai**
   ```bash
   python examples/production.py
   ```

## Konfigūracija

Tinkinti skirtieji aplinkos kintamieji:
- `FOUNDRY_MODEL`: Numatytojo naudojamo modelio pavadinimas (numatytoji reikšmė: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Užklausos skirtasis laikas sekundėmis (numatytoji reikšmė: 30)
- `FOUNDRY_RETRIES`: Pakartotinių bandymų skaičius (numatytoji reikšmė: 3)
- `FOUNDRY_LOG_LEVEL`: Registravimo lygis (numatytoji reikšmė: "INFO")

## Geriausia praktika

1. **Ryšių valdymas**: Kad našumas būtų geresnis, pakartotinai naudokite HTTP ryšius
2. **Klaidų apdorojimas**: Įdiekite tinkamą pakartojimo logiką su eksponentiniu laukimu
3. **Išteklių stebėjimas**: Stebėkite modelio atminties naudojimą ir našumą
4. **Sauga**: Tinkamai autentifikuokite net ir vietines paslaugas
5. **Testavimas**: Įtraukite ir vienetų, ir integravimo testus

## Trikčių šalinimas

### Dažniausios problemos

**Paslauga neatsako**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Modelio įkėlimo problemos**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Ryšio klaidos**
- Patikrinkite, ar pasirinktas modelio slapyvardis yra SDK kataloge
- Patikrinkite užkardos nustatymus
- Įsitikinkite, kad naudojamos tinkamos autentifikavimo antraštės

## Našumo optimizavimas

1. **Ryšių telkinio naudojimas**: Kelioms užklausoms naudokite seanso objektus
2. **Asinchroninės operacijos**: Naudokite asyncio lygiagrečioms užklausoms
3. **Podėliavimas**: Kai tinka, įrašykite modelio atsakymus į podėlį
4. **Stebėjimas**: Stebėkite atsakymų laiką ir atitinkamai koreguokite skirtuosius laikus

## Ko išmoksite

Baigę šį pavyzdį suprasite:
- Tiesioginę integraciją su Foundry Local REST API
- Pasirinktinio HTTP kliento realizavimo šablonus
- Produkcinei aplinkai skirtą klaidų apdorojimą ir stebėjimą
- Microsoft Foundry Local paslaugos architektūrą
- Vietinių DI paslaugų našumo optimizavimo būdus

## Tolesni veiksmai

- Išnagrinėkite 08 pavyzdį: „Windows 11“ pokalbių programa
- Išbandykite 09 pavyzdį: kelių agentų orkestravimas
- Išmokite pagal 10 pavyzdį: Foundry Local integravimas kaip įrankių

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->