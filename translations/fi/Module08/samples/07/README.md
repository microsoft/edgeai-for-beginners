# Foundry Local API-esimerkkinä

Tässä esimerkissä käytetään Foundry Local v2 Python SDK:ta luettelomallien lataamiseen ja valinnaisen HTTP-palvelun käynnistämiseen. Lisäksi esitellään suoran HTTP-integraation toimintamalleja.

## Yleiskatsaus

Tämä esimerkki perustuu Microsoftin virallisiin Foundry Local -toimintamalleihin ja tarjoaa seuraavat ominaisuudet:
- Suora REST API -integraatio FoundryLocalManagerin kanssa
- Mukautettu HTTP-asiakastoteutus
- Mallien hallinta ja kunnon seuranta
- Suoratoistettujen ja suoratoistamattomien vastausten käsittely
- Tuotantokäyttöön soveltuva virheenkäsittely ja uudelleenyrityslogiikka

## Edellytykset

1. **Foundry Localin asennus**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python-riippuvuudet**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Käytä Python-versiota 3.11–3.13 yhdessä jaettujen Module08-vaatimusten kanssa.

## Arkkitehtuuri

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Tärkeimmät ominaisuudet

### 1. **Suora HTTP-integraatio**
- Puhtaat REST API -kutsut ilman SDK-riippuvuuksia
- Mukautettu todennus ja otsakkeet
- Täysi hallinta pyyntöjen/ja vastausten käsittelyyn

### 2. **Mallien hallinta**
- Mallien dynaaminen lataaminen ja poistaminen
- Kunnon seuranta ja tilantarkistukset
- Suorituskykymittareiden kerääminen

### 3. **Tuotantokäytännöt**
- Uudelleenyritysmekanismit eksponentiaalisella viiveellä
- Vikasietoisuutta parantava piirikatkaisija
- Kattava lokitus ja valvonta

### 4. **Joustava vastausten käsittely**
- Suoratoistovastaukset reaaliaikaisiin sovelluksiin
- Eräkäsittely suuren läpimenon tilanteisiin
- Mukautettu vastausten jäsennys ja validointi

## Käyttöesimerkkejä

### API-integraation perusteet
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

### Suoratoistointegraatio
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

### Kunnon seuranta
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Tiedostorakenne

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

## Microsoft Foundry Local -integraatio

Tässä esimerkissä noudatetaan Foundry Local v2.5.0 Python SDK:n toimintamallia:

1. **SDK-integraatio**: Alustaa `Configuration` ja käyttää `FoundryLocalManager` yksittäistä ilmentymää
2. **REST-päätepisteet**: Suorat kutsut `/v1/chat/completions` ja muihin päätepisteisiin
3. **Todennus**: Käyttää paikallisen palvelun API-avaimen arvoa `none`
4. **Mallien hallinta**: Mallien haku luettelosta, lataus, käyttöönotto ja poistaminen mallikahvojen avulla
5. **Virheenkäsittely**: Microsoftin suosittelemat virhekoodit ja vastaukset

## Aloittaminen

1. **Asenna riippuvuudet**
   ```bash
   pip install -r requirements.txt
   ```

2. **Suorita perusesimerkki**
   ```bash
   python examples/basic_usage.py
   ```

3. **Kokeile suoratoistoa**
   ```bash
   python examples/streaming.py
   ```

4. **Tuotantoasetukset**
   ```bash
   python examples/production.py
   ```

## Määritys

Mukautettavat ympäristömuuttujat:
- `FOUNDRY_MODEL`: Käytettävä oletusmalli (oletus: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Pyynnön aikakatkaisu sekunteina (oletus: 30)
- `FOUNDRY_RETRIES`: Uudelleenyritysten määrä (oletus: 3)
- `FOUNDRY_LOG_LEVEL`: Lokituksen taso (oletus: "INFO")

## Parhaat käytännöt

1. **Yhteyksien hallinta**: Käytä HTTP-yhteyksiä uudelleen suorituskyvyn parantamiseksi
2. **Virheenkäsittely**: Toteuta asianmukainen uudelleenyrityslogiikka eksponentiaalisella viiveellä
3. **Resurssien valvonta**: Seuraa mallin muistin käyttöä ja suorituskykyä
4. **Tietoturva**: Käytä asianmukaista todennusta myös paikallisissa palveluissa
5. **Testaus**: Sisällytä sekä yksikkö- että integraatiotestit

## Vianmääritys

### Yleisiä ongelmia

**Palvelu ei vastaa**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Mallin latausongelmat**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Yhteysvirheet**
- Tarkista, että valittu mallialias on SDK:n luettelossa
- Tarkista palomuuriasetukset
- Varmista, että todennusotsakkeet ovat oikein

## Suorituskyvyn optimointi

1. **Yhteyksien yhdistäminen**: Käytä istunto-olioita useille pyynnöille
2. **Asynkroniset toiminnot**: Hyödynnä asyncioa samanaikaisissa pyynnöissä
3. **Välimuisti**: Tallenna mallien vastaukset välimuistiin tarvittaessa
4. **Valvonta**: Seuraa vastausaikoja ja säädä aikakatkaisuja

## Oppimistavoitteet

Tämän esimerkin suoritettuasi ymmärrät seuraavat asiat:
- Suora REST API -integraatio Foundry Localin kanssa
- Mukautetun HTTP-asiakkaan toteutusmallit
- Tuotantokäyttöön soveltuva virheenkäsittely ja valvonta
- Microsoft Foundry Local -palvelun arkkitehtuuri
- Paikallisten tekoälypalveluiden suorituskyvyn optimointitekniikat

## Seuraavat vaiheet

- Tutustu esimerkkiin 08: Windows 11 -keskustelusovellus
- Kokeile esimerkkiä 09: Moniagenttinen orkestrointi
- Tutustu esimerkkiin 10: Foundry Local työkalujen integrointiin

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->