# 1. sessioon: Foundry Localiga alustamine

## Ülevaade

Õppige installima, konfigureerima ja käivitama oma esimesi tehisintellekti mudeleid Microsoft Foundry Locali abil. See praktiline sessioon tutvustab samm-sammult kohalikku järeldamist alates installimisest kuni esimese vestlusrakenduse loomiseni, kasutades selliseid mudeleid nagu Phi-4, Qwen ja DeepSeek.

**Väljalaske olek:** Foundry Local on GA-toode, kuid praegune Python SDK
pakett on PyPI-s klassifitseeritud Alpha-ks ja CLI on Preview. See töötuba
kasutab näidetes praegust SDK paketti; enne nende liideste [paketi olekut](https://pypi.org/project/foundry-local-sdk/)
ja [CLI elutsüklit](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
tootmiskeskkonnas kasutamist kontrollige.

## Õpieesmärgid

Selle sessiooni lõpuks oskate:

- **Installimine ja konfigureerimine**: Seadistada Foundry Locali ja kontrollida installi korrektsust
- **CLI toimingute valdamine**: Kasutada Foundry Locali CLI-d mudelite haldamiseks ja juurutamiseks
- **Esimese mudeli käivitamine**: Juurutada kohalik tehisintellekti mudel ja sellega suhelda
- **Vestlusrakenduse loomine**: Luua Foundry Locali Python SDK abil lihtne vestlusrakendus
- **Kohaliku tehisintellekti mõistmine**: Mõista kohaliku järeldamise ja mudelite haldamise põhialuseid

## Eeltingimused

### Süsteeminõuded

- **Windows**: Windows 11 (22H2 või uuem) VÕI **macOS**: macOS 11+ (piiratud tugi)
- **RAM**: Vähemalt 8 GB, soovitatavalt 16 GB või rohkem
- **Salvestusruum**: Mudelite jaoks vähemalt 10 GB vaba ruumi
- **Python**: Installitud versioon 3.11 või uuem
- **Administraatori juurdepääs**: Installimiseks on vaja administraatoriõigusi

### Arenduskeskkond

- Visual Studio Code koos Pythoni laiendiga (soovitatav)
- Juurdepääs käsureale (Windowsis PowerShell, macOS-is Terminal)
- Git hoidlate kloonimiseks (valikuline)

## Töötoa kava (30 minutit)

### 1. samm: Foundry Locali installimine (5 minutit)

#### Windowsi installimine

Installige Foundry Local Windowsi paketihalduri abil:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternatiiv: laadige otse alla aadressilt [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS-i installimine (Piiratud tugi)

> [!NOTE]
> macOS-i tugi on praegu eelvaates. Uusima saadavuse kohta vaadake ametlikku dokumentatsiooni.

Kui see on saadaval, installige Homebrew abil:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternatiiv macOS-i kasutajatele:**
- Kasutage Windows 11 virtuaalmasinat (Parallels/UTM) ja järgige Windowsi juhiseid
- Käivitage võimaluse korral konteineris ja seadistage see `FOUNDRY_LOCAL_ENDPOINT`

### 2. samm: installi kontrollimine (3 minutit)

Pärast installimist taaskäivitage terminal ja kontrollige, kas Foundry Local töötab:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Oodatav väljund peaks kuvama versiooniteavet ja saadaolevaid käske.

### 3. samm: Pythoni keskkonna seadistamine (5 minutit)

Looge selle töötoa jaoks eraldi Pythoni keskkond:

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

### 4. samm: esimese mudeli käivitamine (7 minutit)

Nüüd käivitame esimese tehisintellekti mudeli kohalikult!

#### Alustage Phi-4 Miniga (Soovitatav esimene mudel)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> See käsk laadib mudeli alla (esimesel korral) ja käivitab Foundry Locali teenuse automaatselt.

#### Kontrollige, mis töötab

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Proovige teisi mudeleid

Kui phi-4-mini töötab, katsetage ka teisi mudeleid:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### 5. samm: esimese vestlusrakenduse loomine (10 minutit)

Nüüd loome Pythoni rakenduse, mis kasutab äsja käivitatud mudeleid.

#### Vestlusskripti loomine

Looge uus fail nimega `my_first_chat.py` (või kasutage kaasasolevat näidet):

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
> **Seotud näited**: Täpsemat kasutust vaadake siit:
>
> - **Pythoni näidis**: `Workshop/samples/session01/chat_bootstrap.py` - Sisaldab voogvastuseid ja veakäsitlust
> - **Jupyteri märkmik**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktiivne versioon üksikasjalike selgitustega

#### Vestlusrakenduse testimine

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternatiiv: kasutage kaasasolevaid näiteid otse

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Või tutvuge interaktiivse märkmikuga
Avage töötoa/notebooks/session01_chat_bootstrap.ipynb VS Code'is

Proovige neid näidisvestlusi:

- „Mis on Microsoft Foundry Local?”
- „Loetle 3 eelist, mida annab tehisintellekti mudelite kohalik käitamine”
- „Aita mul mõista servatehisintellekti”

## Mida saavutasite

Palju õnne! Olete edukalt:

1. ✅ **installinud Foundry Locali** ja kontrollinud, et see töötab
2. ✅ **käivitanud oma esimese tehisintellekti mudeli** (qwen3-0.6b) kohalikult
3. ✅ **testinud erinevaid mudeleid** käsurea kaudu
4. ✅ **loonud vestlusrakenduse** mis loob ühenduse teie kohaliku tehisintellektiga
5. ✅ **kogenud kohalikku tehisintellekti järeldamist** ilma pilveteenustest sõltumata

## Toimunu mõistmine

### Kohalik tehisintellekti järeldamine

- Teie tehisintellekti mudelid töötavad täielikult teie arvutis
- Andmeid ei saadeta pilve
- Vastused luuakse kohalikult, kasutades teie protsessorit/GPU-d
- Privaatsus ja turvalisus on tagatud

### Mudelite haldamine

- `foundry run` laadib alla ja käivitab mudeleid
- **Foundry Local SDK 2.5.0** käivitab halduri, valikulise veebiteenuse ja kataloogis oleva mudeli
- Mudelid salvestatakse edaspidiseks kasutamiseks kohalikku vahemällu
- Alla saab laadida mitu mudelit, kuid tavaliselt töötab korraga üks
- Teenus haldab mudeli elutsüklit automaatselt

### SDK- ja CLI-lähenemised

- **CLI-lähenemine**: Mudelite käsitsi haldamine käsuga `foundry run <model>`
- **SDK-lähenemine**: Initsialiseerige `FoundryLocalManager` abil `Configuration`, seejärel laadige alla/ja laadige kataloogis olev mudel
- **Soovitus**: Kasutage SDK-d rakenduste jaoks ning CLI-d testimiseks ja katsetamiseks

## Levinud käskude teatmik

### Olulised CLI-käsud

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

### Soovitused mudelite valimiseks

- **qwen3-0.6b**: Väike algajale sobiv protsessoriga töötav mudel
- **phi-4-mini**: Suurem üldotstarbeline mudel
- **qwen2.5-0.5b**: Kiireim järeldamine ja minimaalne mälukasutus
- **gpt-oss-20b**: Kvaliteetsemad vastused, vajab rohkem ressursse
- **qwen2.5-coder-0.5b**: Optimeeritud programmeerimiseks ja koodiga seotud ülesanneteks

## Tõrkeotsing

### „Foundry käsku ei leitud”

**Lahendus:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### „Mudeli laadimine nurjus”

**Lahendus:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### „Ühendusest keelduti aadressil localhost”

**Lahendus:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Järgmised sammud

### Järgmised tegevused

1. **Katsetage** erinevaid mudeleid ja viipasid
2. **Muutke** oma vestlusrakendust, et proovida erinevaid mudeleid
3. **Looge** oma viipasid ja katsetage vastuseid
4. **Tutvuge** 2. sessiooniga: RAG-rakenduste loomine

### Edasijõudnute õpitee

1. **2. sessioon**: Looge tehisintellektilahendusi RAG-i abil (täiendatud otsinguga genereerimine)
2. **3. sessioon**: Võrrelge erinevaid avatud lähtekoodiga mudeleid
3. **4. sessioon**: Töötage tipptasemel mudelitega
4. **5. sessioon**: Looge mitme agendiga tehisintellektisüsteeme

## Keskkonnamuutujad (Valikuline)

Täpsema kasutuse jaoks saate määrata järgmised keskkonnamuutujad:

| Muutuja | Eesmärk | Näide |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Vaikimisi kasutatav mudel | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Teenuse lõpp-punkti URL-i alistamine | `http://localhost:<port>/v1` |

Looge oma projekti kataloogis `.env` fail:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Asendage `<port>` pordiga, mida näitab `foundry server status`.

## Lisaressursid

### Dokumentatsioon

- [Foundry Locali Python SDK viitedokumentatsioon](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Locali installimisjuhend](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Mudelite kataloog](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Näidiskood

- **Session01 Pythoni näidis**: `Workshop/samples/session01/chat_bootstrap.py` Täielik vestlusrakendus voogvastustega
- **Session01 märkmik**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` Interaktiivne õppejuhend
- [Module08 Sample 01](../Module08/samples/01/README.md) REST-vestluse kiirjuhend
- [Module08 Sample 02](../Module08/samples/02/README.md) OpenAI SDK integratsioon
- [Module08 Sample 03](../Module08/samples/03/README.md) Mudelite avastamine ja võrdlustestimine

### Kogukond

- [Foundry Locali GitHubi arutelud](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI kogukond](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Sessiooni kestus**: 30 minutit praktilist tööd + 15 minutit küsimusi ja vastuseid
**Raskusaste**: Algaja
**Eeltingimused**: Windows 11/macOS 11+, Python 3.11+, administraatori juurdepääs

## Töötoa näidisstsenaarium

### Elulähedane kontekst

**Stsenaarium**: Ettevõtte IT-meeskond peab hindama seadmesisest tehisintellekti järeldamist, et töödelda tundlikku töötajate tagasisidet andmeid välistele teenustele saatmata.

**Teie eesmärk**: Näidake, et kohalikud tehisintellekti mudelid suudavad anda kvaliteetseid vastuseid alla sekundilise viivitusega, säilitades samal ajal täieliku andmekaitse.

### Testviibad

Kasutage seadistuse kontrollimiseks järgmisi viipasid:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Edu kriteeriumid

- ✅ Kõik viibad saavad vastuse vähem kui 2 sekundiga
- ✅ Andmed ei lahku teie kohalikust arvutist
- ✅ Vastused on asjakohased ja abistavad
- ✅ Teie vestlusrakendus töötab sujuvalt

See kontroll tagab, et teie Foundry Locali seadistus on 2.–6. sessiooni edasijõudnute töötubadeks valmis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->