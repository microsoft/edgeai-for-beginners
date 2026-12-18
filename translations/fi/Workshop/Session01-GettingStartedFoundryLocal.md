# Istunto 1: Aloittaminen Foundry Localin kanssa

## Tiivistelmä

Opi asentamaan, määrittämään ja suorittamaan ensimmäiset tekoälymallisi Microsoft Foundry Localin avulla. Tämä käytännönläheinen istunto esittelee paikallisen päättelyn vaihe vaiheelta: asennuksesta ensimmäisen keskustelusovelluksen rakentamiseen Phi-4-, Qwen- ja DeepSeek-mallien avulla.

**Julkaisutilanne:** Foundry Local on yleisesti saatavilla oleva tuote, mutta nykyinen Python SDK
-paketti on luokiteltu PyPI:ssä alfavaiheeseen ja CLI on esiversiossa. Tämä työpaja
käyttää esimerkeissään nykyistä SDK-pakettia; tarkista [paketin tila](https://pypi.org/project/foundry-local-sdk/)
ja [CLI:n elinkaari](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
ennen kuin käytät näitä rajapintoja tuotannossa.

## Oppimistavoitteet

Tämän istunnon päätteeksi osaat:

- **Asentaminen ja määrittäminen**: Määrittää Foundry Localin ja varmistaa asennuksen asianmukaisesti
- **CLI-toimintojen hallinta**: Käyttää Foundry Localin CLI:tä mallien hallintaan ja käyttöönottoon
- **Ensimmäisen mallin suorittaminen**: Ottaa paikallinen tekoälymalli käyttöön ja olla vuorovaikutuksessa sen kanssa
- **Keskustelusovelluksen rakentaminen**: Luoda yksinkertaisen keskustelusovelluksen Foundry Local Python SDK:lla
- **Paikallisen tekoälyn ymmärtäminen**: Ymmärtää paikallisen päättelyn ja mallien hallinnan perusteet

## Edellytykset

### Järjestelmävaatimukset

- **Windows**: Windows 11 (22H2 tai uudempi) TAI **macOS**: macOS 11+ (rajoitettu tuki)
- **RAM-muisti**: Vähintään 8 Gt, suositus 16 Gt tai enemmän
- **Tallennustila**: Vapaata tilaa malleille vähintään 10 Gt
- **Python**: Asennettuna versio 3.11 tai uudempi
- **Järjestelmänvalvojan käyttöoikeudet**: Asennus edellyttää järjestelmänvalvojan oikeuksia

### Kehitysympäristö

- Visual Studio Code Python-laajennuksella (suositellaan)
- Komentorivin käyttöoikeus (PowerShell Windowsissa, Pääte macOS:ssä)
- Git tietovarastojen kloonaamiseen (valinnainen)

## Työpajan kulku (30 minuuttia)

### Vaihe 1: Foundry Localin asentaminen (5 minuuttia)

#### Asennus Windowsiin

Asenna Foundry Local Windowsin paketinhallinnan avulla:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Vaihtoehto: lataa suoraan osoitteesta [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Asennus macOS:ään (Rajoitettu tuki)

> [!NOTE]
> macOS-tuki on tällä hetkellä esiversiossa. Tarkista uusimmat saatavuustiedot virallisesta dokumentaatiosta.

Jos se on saatavilla, asenna Homebrew'n avulla:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Vaihtoehto macOS-käyttäjille:**
- Käytä Windows 11 -virtuaalikonetta (Parallels/UTM) ja noudata Windows-ohjeita
- Suorita säilössä, jos se on mahdollista, ja määritä asetukset `FOUNDRY_LOCAL_ENDPOINT`

### Vaihe 2: Asennuksen tarkistaminen (3 minuuttia)

Käynnistä pääte uudelleen asennuksen jälkeen ja varmista, että Foundry Local toimii:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Odotetun tulosteen pitäisi näyttää versiotiedot ja käytettävissä olevat komennot.

### Vaihe 3: Python-ympäristön määrittäminen (5 minuuttia)

Luo tätä työpajaa varten oma Python-ympäristö:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Vaihe 4: Ensimmäisen mallin suorittaminen (7 minuuttia)

Suoritetaan nyt ensimmäinen tekoälymallimme paikallisesti!

#### Aloita Phi-4 Minillä (Suositeltu ensimmäinen malli)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Tämä komento lataa mallin (ensimmäisellä käyttökerralla) ja käynnistää Foundry Local -palvelun automaattisesti.

#### Tarkista käynnissä olevat prosessit

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Kokeile muita malleja

Kun phi-4-mini toimii, kokeile myös muita malleja:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Vaihe 5: Ensimmäisen keskustelusovelluksen rakentaminen (10 minuuttia)

Luodaan nyt Python-sovellus, joka käyttää juuri käynnistämiämme malleja.

#### Luo keskusteluskripti

Luo uusi tiedosto nimeltä `my_first_chat.py` (tai käytä mukana toimitettua esimerkkiä):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **Aiheeseen liittyviä esimerkkejä**: Lisätietoja edistyneemmästä käytöstä:
>
> - **Python-esimerkki**: `Workshop/samples/session01/chat_bootstrap.py` - Sisältää suoratoistovastaukset ja virheenkäsittelyn
> - **Jupyter-muistikirja**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Vuorovaikutteinen versio, jossa on yksityiskohtaiset selitykset

#### Testaa keskustelusovellustasi

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Vaihtoehto: käytä mukana toimitettuja esimerkkejä suoraan

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Tai tutustu vuorovaikutteiseen muistikirjaan
Avaa työpajan/notebooks/session01_chat_bootstrap.ipynb VS Codessa

Kokeile näitä esimerkkikeskusteluja:

- "Mikä on Microsoft Foundry Local?"
- "Luettele kolme paikallisesti suoritettavien tekoälymallien etua"
- "Auta minua ymmärtämään reunalaskentaan perustuvaa tekoälyä"

## Mitä sait aikaan

Onnittelut! Olet onnistuneesti:

1. ✅ **Asentanut Foundry Localin** ja varmistanut, että se toimii
2. ✅ **Käynnistänyt ensimmäisen tekoälymallisi** (qwen3-0.6b) paikallisesti
3. ✅ **Testannut eri malleja** komentorivin kautta
4. ✅ **Rakentanut keskustelusovelluksen** joka muodostaa yhteyden paikalliseen tekoälyysi
5. ✅ **Kokeillut paikallista tekoälypäättelyä** ilman pilvipalveluriippuvuuksia

## Mitä tapahtui

### Paikallinen tekoälypäättely

- Tekoälymallisi suoritetaan kokonaan tietokoneellasi
- Tietoja ei lähetetä pilveen
- Vastaukset luodaan paikallisesti CPU:ta/tai GPU:ta käyttäen
- Yksityisyys ja tietoturva säilyvät

### Mallien hallinta

- `foundry run` lataa ja käynnistää mallit
- **Foundry Local SDK 2.5.0** alustaa hallinnan, valinnaisen verkkopalvelun ja luettelossa olevan mallin
- Mallit tallennetaan paikallisesti välimuistiin tulevaa käyttöä varten
- Useita malleja voidaan ladata, mutta tavallisesti vain yksi on käynnissä kerrallaan
- Palvelu hallitsee mallien elinkaarta automaattisesti

### SDK:n ja CLI:n käyttötavat

- **CLI-tapa**: Mallien manuaalinen hallinta komennolla `foundry run <model>`
- **SDK-tapa**: Alusta `FoundryLocalManager` käyttäen `Configuration`, lataa sitten/ja lataa luettelossa oleva malli
- **Suositus**: Käytä SDK:ta sovelluksissa ja CLI:tä testaamiseen ja kokeiluun

## Yleisten komentojen viite

### Tärkeimmät CLI-komennot

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### Mallisuositukset

- **qwen3-0.6b**: Pieni aloitusmalli, joka toimii suorittimella
- **phi-4-mini**: Suurempi yleiskäyttöinen malli
- **qwen2.5-0.5b**: Nopein päättely, vähäinen muistinkäyttö
- **gpt-oss-20b**: Laadukkaammat vastaukset, vaatii enemmän resursseja
- **qwen2.5-coder-0.5b**: Optimoitu ohjelmointiin ja kooditehtäviin

## Vianmääritys

### "Foundry-komentoa ei löydy"

**Ratkaisu:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Mallin lataaminen epäonnistui"

**Ratkaisu:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "Yhteys localhost-osoitteeseen hylättiin"

**Ratkaisu:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Seuraavat vaiheet

### Välittömät seuraavat toimet

1. **Kokeile** eri malleja ja kehotteita
2. **Muokkaa** keskustelusovellustasi ja kokeile eri malleja
3. **Luo** omia kehotteita ja testaa vastauksia
4. **Tutustu** istuntoon 2: RAG-sovellusten rakentaminen

### Edistynyt oppimispolku

1. **Istunto 2**: Rakenna tekoälyratkaisuja RAG:n avulla (hakuavusteinen generointi)
2. **Istunto 3**: Vertaa erilaisia avoimen lähdekoodin malleja
3. **Istunto 4**: Käytä huipputason malleja
4. **Istunto 5**: Rakenna moniagenttisia tekoälyjärjestelmiä

## Ympäristömuuttujat (Valinnainen)

Edistyneempää käyttöä varten voit määrittää nämä ympäristömuuttujat:

| Muuttuja | Käyttötarkoitus | Esimerkki |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Oletuksena käytettävä malli | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Ohita päätepisteen URL-osoite | `http://localhost:<port>/v1` |

Luo `.env` tiedosto projektihakemistoosi:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Korvaa `<port>` portilla, jonka komento näyttää `foundry server status`.

## Lisäresurssit

### Dokumentaatio

- [Foundry Local Python SDK:n viite](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Localin asennusopas](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Malliluettelo](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Esimerkkikoodi

- **Istunto 01:n Python-esimerkki**: `Workshop/samples/session01/chat_bootstrap.py` - Täydellinen keskustelusovellus suoratoistolla
- **Istunto 01:n muistikirja**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Vuorovaikutteinen opas
- [Moduulin 08 esimerkki 01](../Module08/samples/01/README.md) - REST-keskustelun pikaopas
- [Moduulin 08 esimerkki 02](../Module08/samples/02/README.md) - OpenAI SDK -integrointi
- [Moduulin 08 esimerkki 03](../Module08/samples/03/README.md) - Mallien etsintä ja vertailutestaus

### Yhteisö

- [Foundry Localin GitHub-keskustelut](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI -yhteisö](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Istunnon kesto**: 30 minuuttia käytännön harjoittelua + 15 minuuttia kysymyksiä ja vastauksia
**Vaikeustaso**: Aloittelija
**Edellytykset**: Windows 11/macOS 11+, Python 3.11+, järjestelmänvalvojan käyttöoikeudet

## Työpajan esimerkkitilanne

### Todellisen maailman tilanne

**Tilanne**: Yrityksen IT-tiimin on arvioitava laitteessa suoritettavaa tekoälypäättelyä arkaluonteisen työntekijäpalautteen käsittelyyn ilman tietojen lähettämistä ulkoisiin palveluihin.

**Tavoitteesi**: Osoita, että paikalliset tekoälymallit voivat tuottaa laadukkaita vastauksia alle sekunnin viiveellä ja samalla säilyttää tietojen täydellisen yksityisyyden.

### Testikehotteet

Vahvista määrityksesi näiden kehotteiden avulla:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Onnistumisen kriteerit

- ✅ Kaikki kehotteet saavat vastauksen alle kahdessa sekunnissa
- ✅ Mitään tietoja ei poistu paikalliselta tietokoneeltasi
- ✅ Vastaukset ovat asiaankuuluvia ja hyödyllisiä
- ✅ Keskustelusovelluksesi toimii sujuvasti

Tämä tarkistus varmistaa, että Foundry Local -määrityksesi on valmis istuntojen 2–6 edistyneisiin työpajoihin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->