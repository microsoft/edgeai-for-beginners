# Esimerkki 02: OpenAI SDK:n integrointi

Esittelee edistyneen integroinnin OpenAI Python SDK:hon. Se tukee sekä Microsoft Foundry Localia että Azure OpenAIta, suoratoistovastauksia ja asianmukaista virheenkäsittelyä.

## Yleiskatsaus

Tämä esimerkki esittelee seuraavat ominaisuudet:
- Sujuva siirtyminen Foundry Localin ja Azure OpenAI -palvelun välillä
- Suoratoistettavat keskustelun täydennykset käyttökokemuksen parantamiseksi
- FoundryLocalManager SDK:n asianmukainen käyttö
- Luotettava virheenkäsittely ja varamekanismit
- Tuotantokäyttöön valmiit koodikäytännöt

Azure-pilvipolku käyttää yleisesti saatavilla olevaa Microsoft Foundry Models v1 -rajapintaa. Aseta
resurssin päätepiste ilman polkua; esimerkki lisää `/openai/v1/` eikä
vaadi `api-version` asetusta.

## Edellytykset

- **Foundry Local**: Asennettu (SDK lataa valitun mallin ja voi käynnistää valinnaisen HTTP-palvelun)
- **Python**: 3.11–3.13, jaetut Module08-vaatimukset ja OpenAI SDK
- **Azure OpenAI**: Kelvollinen päätepiste ja API-avain (pilvipäättelyä varten)

## Asennus

1. **Määritä Python-ympäristö:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Asenna riippuvuudet:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Valitse paikallinen malli (valinnainen):** aseta `MODEL` luettelon aliakseksi; oletusarvo on `qwen3-0.6b`.

Suoratoistoesimerkki varoittaa, jos malli ei palauta näkyvää tekstiä tai saavuttaa
tulostusrajansa. Onnistunut HTTP-vastaus ei aina tarkoita, että vastaus on valmis.
Foundry Localin oletusarvoisella Qwen3-mallilla pika-aloitus lisää dokumentoidun
`/no_think` valitsimen ja käyttää vähintään 512 tulostustokenia, jotta lyhyeen esittelyyn mahtuu
näkyvää tekstiä. Muut palveluntarjoajat ja mallialiakset säilyttävät nykyiset asetuksensa.

## Käyttöskenaariot

### Foundry Local (Oletus)

**Vaihtoehto 1: FoundryLocalManagerin käyttö (Suositeltu)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Koodiarkkitehtuuri

### Asiakastehtaan rakenne

Esimerkissä käytetään tehdasrakennetta sopivien asiakkaiden luomiseen:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Suoratoistovastaukset

Esimerkissä havainnollistetaan suoratoistoa vastausten luomiseksi reaaliajassa:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Ympäristömuuttujat

### Foundry Localin määritys

| Muuttuja | Kuvaus | Oletusarvo | Pakollinen |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local -alias tai Azure-käyttöönoton nimi | `qwen3-0.6b` | Ei |

### Azure OpenAI -määritys

| Muuttuja | Kuvaus | Oletusarvo | Pakollinen |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI -resurssin päätepiste | - | Kyllä |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI -palvelun API-avain | - | Kyllä |
| `MODEL` | Azure-käyttöönoton nimi | `your-deployment-name` | Kyllä |

## Edistyneet ominaisuudet

### Palvelun automaattinen etsintä

Esimerkki tunnistaa sopivan palvelun automaattisesti ympäristömuuttujien perusteella:

1. **Azure-tila**: Jos `AZURE_OPENAI_ENDPOINT` ja `AZURE_OPENAI_API_KEY` on asetettu
2. **Foundry Local**: Käytetään oletusarvoisesti, jos Azure-tunnistetietoja ei ole määritetty

### Virheenkäsittely

- Selkeät virheilmoitukset vianmääritystä varten
- Selkeät virheilmoitukset vianmääritystä varten
- Verkko-ongelmien asianmukainen poikkeustenkäsittely
- Pakollisten ympäristömuuttujien kelpoisuuden tarkistus

## Suorituskykyyn liittyviä huomioita

### Paikallisen ja pilvipalvelun väliset kompromissit

**Foundry Localin edut:**
- ✅ Ei API-kustannuksia
- ✅ Tietosuoja (tiedot eivät poistu laitteesta)
- ✅ Pieni viive tuetuilla malleilla
- ✅ Toimii offline-tilassa

**Azure OpenAI -palvelun edut:**
- ✅ Pääsy uusimpiin suuriin malleihin
- ✅ Suurempi läpimenokapasiteetti
- ✅ Ei paikallisen laskentatehon vaatimuksia
- ✅ Yritystason SLA

## Vianmääritys

### Yleisiä ongelmia

1. **SDK:n tuontivirhe:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure-todennusvirheet:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Malli ei ole käytettävissä:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Kuntotarkistukset

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Seuraavat vaiheet

- **Esimerkki 03**: Mallien etsintä ja vertailuanalyysi
- **Esimerkki 04**: Chainlit RAG -sovelluksen rakentaminen
- **Esimerkki 05**: Moniagenttinen orkestrointi
- **Esimerkki 06**: Mallit työkaluina -reititys

## Viitteet

- [Azure OpenAI -dokumentaatio](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 -rajapinnan elinkaari](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK:n viiteopas](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK:n dokumentaatio](https://github.com/openai/openai-python)
- [Suoratoistettavien täydennysten opas](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->