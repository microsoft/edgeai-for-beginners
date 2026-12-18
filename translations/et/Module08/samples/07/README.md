# Foundry Local API näidis

See näidis kasutab Foundry Local v2 Python SDK-d kataloogimudelite laadimiseks ja valikulise HTTP-teenuse käivitamiseks ning demonstreerib seejärel otsese HTTP-integratsiooni mustreid.

## Ülevaade

Microsofti ametlikel Foundry Locali mustritel põhinev näidis pakub järgmist:
- Otsene REST API integratsioon FoundryLocalManageriga
- Kohandatud HTTP-kliendi teostus
- Mudelite haldus ja seisundi jälgimine
- Voogedastusega ja voogedastuseta vastuste käsitlemine
- Tootmiskõlblik veakäsitlus ja korduskatsete loogika

## Eeltingimused

1. **Foundry Locali installimine**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Pythoni sõltuvused**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Kasutage Pythoni versiooni 3.11–3.13 koos ühiste Module08 nõuetega.

## Arhitektuur

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Põhifunktsioonid

### 1. **Otsene HTTP-integratsioon**
- REST API päringud ilma SDK sõltuvusteta
- Kohandatud autentimine ja päised
- Päringu ja/vastuse käsitlemise täielik kontroll

### 2. **Mudelite haldus**
- Mudelite dünaamiline laadimine ja mahalaadimine
- Seisundi jälgimine ja oleku kontrollimine
- Jõudlusmõõdikute kogumine

### 3. **Tootmismustrid**
- Korduskatsete mehhanismid eksponentsiaalse ooteajaga
- Tõrketaluvuse kaitselüliti
- Põhjalik logimine ja seire

### 4. **Paindlik vastuste käsitlemine**
- Voogvastused reaalajarakenduste jaoks
- Pakktöötlus suure läbilaskevõimega olukordade jaoks
- Kohandatud vastuste parsimine ja valideerimine

## Kasutusnäited

### API põhiintegratsioon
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

### Voogedastuse integratsioon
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

### Seisundi jälgimine
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Failistruktuur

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

## Microsoft Foundry Locali integratsioon

See näidis järgib Foundry Local v2.5.0 Python SDK mustrit:

1. **SDK integreerimine**: Initsialiseerib `Configuration` ja kasutab `FoundryLocalManager` üksikeksemplari
2. **REST-lõpp-punktid**: Otsesed päringud aadressile `/v1/chat/completions` ja teistele lõpp-punktidele
3. **Autentimine**: Kasutab kohaliku teenuse API võtme väärtust `none`
4. **Mudelite haldus**: Kataloogiotsing, allalaadimine, laadimine ja mahalaadimine mudelikäepidemete kaudu
5. **Veakäsitlus**: Microsofti soovitatud veakoodid ja vastused

## Alustamine

1. **Sõltuvuste installimine**
   ```bash
   pip install -r requirements.txt
   ```

2. **Põhinäite käivitamine**
   ```bash
   python examples/basic_usage.py
   ```

3. **Proovi voogedastust**
   ```bash
   python examples/streaming.py
   ```

4. **Tootmiskeskkonna seadistus**
   ```bash
   python examples/production.py
   ```

## Konfiguratsioon

Keskkonnamuutujad kohandamiseks:
- `FOUNDRY_MODEL`: Kasutatav vaikemudel (vaikeväärtus: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Päringu ajalõpp sekundites (vaikeväärtus: 30)
- `FOUNDRY_RETRIES`: Korduskatsete arv (vaikeväärtus: 3)
- `FOUNDRY_LOG_LEVEL`: Logimise tase (vaikeväärtus: "INFO")

## Parimad tavad

1. **Ühenduste haldus**: Parema jõudluse saavutamiseks kasutage HTTP-ühendusi uuesti
2. **Veakäsitlus**: Rakendage eksponentsiaalse ooteajaga korrektne korduskatsete loogika
3. **Ressursside jälgimine**: Jälgige mudeli mälukasutust ja jõudlust
4. **Turvalisus**: Kasutage korrektset autentimist ka kohalike teenuste puhul
5. **Testimine**: Lisage nii ühik- kui ka integratsioonitestid

## Tõrkeotsing

### Levinud probleemid

**Teenus ei vasta**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Mudeli laadimise probleemid**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Ühenduse vead**
- Kontrollige, kas valitud mudelialias on SDK kataloogis olemas
- Kontrollige tulemüüri sätteid
- Veenduge, et autentimispäised oleksid õiged

## Jõudluse optimeerimine

1. **Ühenduste koondamine**: Kasutage mitme päringu jaoks seansiobjekte
2. **Asünkroonsed toimingud**: Kasutage samaaegsete päringute jaoks asyncio-t
3. **Vahemällu salvestamine**: Salvestage mudeli vastused vajaduse korral vahemällu
4. **Seire**: Jälgige vastamisaegu ja kohandage ajalõppe

## Õpitulemused

Pärast selle näidise läbimist mõistate järgmist:
- Otsene REST API integratsioon Foundry Localiga
- Kohandatud HTTP-kliendi teostuse mustrid
- Tootmiskõlblik veakäsitlus ja seire
- Microsoft Foundry Locali teenuse arhitektuur
- Kohalike tehisintellektiteenuste jõudluse optimeerimise tehnikad

## Järgmised sammud

- Tutvuge näidisega 08: Windows 11 vestlusrakendus
- Proovige näidist 09: mitme agendi orkestreerimine
- Õppige näidisest 10: Foundry Locali kasutamine tööriistade integratsioonina

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->