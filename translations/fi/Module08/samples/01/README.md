# Esimerkki 01: Nopea keskustelu OpenAI SDK:n avulla

Yksinkertainen keskusteluesimerkki, joka havainnollistaa OpenAI SDK:n käyttöä Microsoft Foundry Localin kanssa paikalliseen tekoälypäättelyyn.

## Yleiskatsaus

Tässä esimerkissä näytetään, miten voit:
- käyttää OpenAI Python SDK:ta Foundry Localin kanssa
- käsitellä sekä Azure OpenAI- että paikallisia Foundry-kokoonpanoja
- toteuttaa asianmukaisen virheenkäsittelyn ja varastrategiat
- käyttää FoundryLocalManageria palvelun hallintaan

## Edellytykset

- **Foundry Local**: Asennettuna ja käytettävissä PATH-ympäristömuuttujassa
- **Python**: 3.11–3.13 (jaettua Module08-vaatimustiedostoa)
- **Malli**: Foundry Localissa käytettävissä oleva mallialias (oletus: `qwen3-0.6b`)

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

3. **Valitse malli (valinnainen):** aseta `MODEL` Foundry Local -luettelon aliakseksi. SDK lataa ja ottaa sen käyttöön.

## Käyttö

### Foundry Local (Oletus)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Pilvipolussa käytetään yleisesti saatavilla olevaa Microsoft Foundry Models v1 -rajapintaa osoitteessa
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; päivättyä API-versioasetusta ei tarvita.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Koodin ominaisuudet

### FoundryLocalManager-integraatio

Esimerkissä käytetään virallista Foundry Local SDK:ta palvelun asianmukaiseen hallintaan:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Virheenkäsittely

Esimerkissä ilmoitetaan mallin lataus- ja pyyntövirheistä. Azure OpenAI on edelleen käytettävissä, kun sen päätepiste ja avain on määritetty.

## Ympäristömuuttujat

| Muuttuja | Kuvaus | Oletusarvo | Pakollinen |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local -alias tai Azure-käyttöönoton nimi | `qwen3-0.6b` | Ei |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI -resurssin päätepiste ilman `/openai/v1/` | - | Azurea käytettäessä |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI -ohjelmointirajapinnan avain | - | Azurea käytettäessä |

## Vianmääritys

### Yleisiä ongelmia

1. **SDK:n tuontivirhe:** asenna lukitut Module08-riippuvuudet.

2. **Yhteys evätty:**
   - Varmista, että valittu luettelon alias on käytettävissä ja paikallinen suoritusaika on asennettu.

3. **Mallia ei löydy:**
   - Luettele käytettävissä olevat mallit: `foundry model ls`
   - Tarkista alias komennolla `manager.catalog.list_models()` ja yritä latausta uudelleen.

### Vahvistus

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Viitteet

- [Foundry Local -dokumentaatio](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHubissa](https://github.com/microsoft/Foundry-Local)
- [OpenAI-yhteensopivan rajapinnan viite](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->