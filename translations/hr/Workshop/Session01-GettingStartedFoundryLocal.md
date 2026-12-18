# Sesija 1: Početak rada s Foundry Localom

## Sažetak

Naučite instalirati, konfigurirati i pokrenuti svoje prve modele umjetne inteligencije pomoću Microsoft Foundry Locala. Ova praktična sesija pruža detaljan uvod u lokalno izvođenje modela, od instalacije do izrade prve aplikacije za čavrljanje pomoću modela kao što su Phi-4, Qwen i DeepSeek.

**Status izdanja:** Foundry Local je proizvod opće dostupnosti, ali trenutačni Python SDK
paket na PyPI-ju klasificiran je kao Alpha, a CLI je u pretpregledu. Ova radionica
za primjere koristi trenutačni SDK paket; provjerite [status paketa](https://pypi.org/project/foundry-local-sdk/)
i [životni ciklus CLI-ja](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
prije upotrebe tih sučelja u produkciji.

## Ciljevi učenja

Do kraja ove sesije moći ćete:

- **Instalacija i konfiguracija**: Postaviti Foundry Local i ispravno provjeriti instalaciju
- **Ovladavanje CLI operacijama**: Koristiti Foundry Local CLI za upravljanje modelima i njihovu implementaciju
- **Pokretanje prvog modela**: Uspješno implementirati lokalni model umjetne inteligencije i komunicirati s njim
- **Izrada aplikacije za čavrljanje**: Izraditi osnovnu aplikaciju za čavrljanje pomoću Foundry Local Python SDK-a
- **Razumijevanje lokalne umjetne inteligencije**: Shvatiti osnove lokalnog izvođenja modela i upravljanja modelima

## Preduvjeti

### Sistemski zahtjevi

- **Windows**: Windows 11 (22H2 ili noviji) ILI **macOS**: macOS 11+ (ograničena podrška)
- **RAM**: Najmanje 8 GB, preporučuje se 16 GB ili više
- **Prostor za pohranu**: 10 GB ili više slobodnog prostora za modele
- **Python**: Instalirana verzija 3.11 ili novija
- **Administratorski pristup**: Administratorske ovlasti za instalaciju

### Razvojno okruženje

- Visual Studio Code s proširenjem za Python (preporučeno)
- Pristup naredbenom retku (PowerShell u sustavu Windows, Terminal u sustavu macOS)
- Git za kloniranje repozitorija (neobavezno)

## Tijek radionice (30 minuta)

### Korak 1: Instalacija Foundry Locala (5 minuta)

#### Instalacija u sustavu Windows

Instalirajte Foundry Local pomoću upravitelja paketa za Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Druga mogućnost: preuzmite izravno s web-mjesta [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Instalacija u sustavu macOS (Ograničena podrška)

> [!NOTE]
> Podrška za macOS trenutačno je u pretpregledu. Najnovije informacije o dostupnosti potražite u službenoj dokumentaciji.

Ako je dostupan, instalirajte ga pomoću Homebrewa:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Druga mogućnost za korisnike macOS-a:**
- Upotrijebite virtualni stroj sa sustavom Windows 11 (Parallels/UTM) i slijedite korake za Windows
- Pokrenite ga putem spremnika ako je dostupan i konfigurirajte ga `FOUNDRY_LOCAL_ENDPOINT`

### Korak 2: Provjera instalacije (3 minute)

Nakon instalacije ponovno pokrenite terminal i provjerite radi li Foundry Local:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Očekivani izlaz trebao bi prikazati informacije o verziji i dostupne naredbe.

### Korak 3: Postavljanje Python okruženja (5 minuta)

Izradite namjensko Python okruženje za ovu radionicu:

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

### Korak 4: Pokretanje prvog modela (7 minuta)

Sada pokrenimo prvi model umjetne inteligencije lokalno!

#### Započnite s Phi-4 Mini (Preporučeni prvi model)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Ova naredba preuzima model (pri prvom pokretanju) i automatski pokreće uslugu Foundry Local.

#### Provjerite što je pokrenuto

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Isprobajte različite modele

Kada phi-4-mini proradi, isprobajte i druge modele:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Korak 5: Izrada prve aplikacije za čavrljanje (10 minuta)

Sada izradimo Python aplikaciju koja upotrebljava modele koje smo upravo pokrenuli.

#### Izrada skripte za čavrljanje

Izradite novu datoteku pod nazivom `my_first_chat.py` (ili upotrijebite priloženi primjer):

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
> **Povezani primjeri**: Za napredniju upotrebu pogledajte:
>
> - **Python primjer**: `Workshop/samples/session01/chat_bootstrap.py` - Uključuje strujanje odgovora i obradu pogrešaka
> - **Jupyter bilježnica**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktivna verzija s detaljnim objašnjenjima

#### Testiranje aplikacije za čavrljanje

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Druga mogućnost: izravno upotrijebite priložene primjere

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Ili istražite interaktivnu bilježnicu
Otvorite radionicu/bilježnice/session01_chat_bootstrap.ipynb u VS Codeu

Isprobajte ove primjere razgovora:

- "Što je Microsoft Foundry Local?"
- "Navedite 3 prednosti lokalnog pokretanja modela umjetne inteligencije"
- "Pomozite mi razumjeti umjetnu inteligenciju na rubu mreže"

## Što ste postigli

Čestitamo! Uspješno ste:

1. ✅ **Instalirali Foundry Local** i provjerili da radi
2. ✅ **Pokrenuli svoj prvi model umjetne inteligencije** (qwen3-0.6b) lokalno
3. ✅ **Testirali različite modele** putem naredbenog retka
4. ✅ **Izradili aplikaciju za čavrljanje** koja se povezuje s vašom lokalnom umjetnom inteligencijom
5. ✅ **Iskusili lokalno izvođenje modela umjetne inteligencije** bez ovisnosti o oblaku

## Razumijevanje što se dogodilo

### Lokalno izvođenje modela umjetne inteligencije

- Vaši modeli umjetne inteligencije rade u cijelosti na vašem računalu
- Podaci se ne šalju u oblak
- Odgovori se generiraju lokalno pomoću procesora/grafičkog procesora
- Privatnost i sigurnost su očuvane

### Upravljanje modelima

- `foundry run` preuzima i pokreće modele
- **Foundry Local SDK 2.5.0** inicijalizira upravitelj, neobaveznu web-uslugu i model iz kataloga
- Modeli se predmemoriraju lokalno za buduću upotrebu
- Možete preuzeti više modela, no obično se istodobno izvodi samo jedan
- Usluga automatski upravlja životnim ciklusom modela

### Pristupi SDK-a i CLI-ja

- **Pristup CLI-jem**: Ručno upravljanje modelima pomoću `foundry run <model>`
- **Pristup SDK-om**: Inicijalizirajte `FoundryLocalManager` pomoću `Configuration`, a zatim preuzmite/učitajte model iz kataloga
- **Preporuka**: Za aplikacije upotrijebite SDK, a za testiranje i istraživanje CLI

## Referenca za uobičajene naredbe

### Osnovne CLI naredbe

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

### Preporuke za modele

- **qwen3-0.6b**: Mali početni model koji može raditi na procesoru
- **phi-4-mini**: Veći model opće namjene
- **qwen2.5-0.5b**: Najbrže izvođenje, minimalna upotreba memorije
- **gpt-oss-20b**: Kvalitetniji odgovori, zahtijeva više resursa
- **qwen2.5-coder-0.5b**: Optimiziran za programiranje i rad s kodom

## Otklanjanje poteškoća

### "Naredba Foundry nije pronađena"

**Rješenje:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Učitavanje modela nije uspjelo"

**Rješenje:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "Veza s localhostom odbijena"

**Rješenje:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Sljedeći koraci

### Neposredni sljedeći koraci

1. **Eksperimentirajte** s različitim modelima i upitima
2. **Izmijenite** aplikaciju za čavrljanje kako biste isprobali različite modele
3. **Izradite** vlastite upite i testirajte odgovore
4. **Istražite** Sesiju 2: Izrada RAG aplikacija

### Napredni plan učenja

1. **Sesija 2**: Izradite AI rješenja pomoću RAG-a (generiranja potpomognutog dohvaćanjem)
2. **Sesija 3**: Usporedite različite modele otvorenog koda
3. **Sesija 4**: Radite s najnovijim modelima
4. **Sesija 5**: Izradite višestruke AI sustave s agentima

## Varijable okruženja (Neobavezno)

Za napredniju upotrebu možete postaviti sljedeće varijable okruženja:

| Varijabla | Namjena | Primjer |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Zadani model za upotrebu | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Nadjačavanje URL-a krajnje točke | `http://localhost:<port>/v1` |

Izradite datoteku `.env` u direktoriju projekta:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Zamijenite `<port>` prikazanim priključkom `foundry server status`.

## Dodatni resursi

### Dokumentacija

- [Referenca za Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Vodič za instalaciju Foundry Locala](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Katalog modela](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Primjer koda

- **Python primjer za Session01**: `Workshop/samples/session01/chat_bootstrap.py` - Cjelovita aplikacija za čavrljanje s podrškom za strujanje
- **Bilježnica za Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktivni vodič
- [Primjer 01 za Module08](../Module08/samples/01/README.md) - Brzi početak rada s REST čavrljanjem
- [Primjer 02 za Module08](../Module08/samples/02/README.md) - Integracija s OpenAI SDK-om
- [Primjer 03 za Module08](../Module08/samples/03/README.md) - Otkrivanje modela i usporedno testiranje

### Zajednica

- [Rasprave na GitHubu o Foundry Localu](https://github.com/microsoft/Foundry-Local/discussions)
- [Zajednica Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Trajanje sesije**: 30 minuta praktičnog rada + 15 minuta pitanja i odgovora
**Razina težine**: Početna
**Preduvjeti**: Windows 11/macOS 11+, Python 3.11+, administratorski pristup

## Primjer scenarija radionice

### Kontekst iz stvarnog svijeta

**Scenarij**: Tim za IT u poduzeću treba procijeniti izvođenje umjetne inteligencije na uređaju radi obrade povratnih informacija zaposlenika koje sadrže osjetljive podatke, bez slanja podataka vanjskim uslugama.

**Vaš cilj**: Pokazati da lokalni modeli umjetne inteligencije mogu pružiti kvalitetne odgovore s latencijom manjom od jedne sekunde, uz očuvanje potpune privatnosti podataka.

### Probni upiti

Upotrijebite ove upite za provjeru postavljanja:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Kriteriji uspjeha

- ✅ Na sve upite dobivaju se odgovori za manje od 2 sekunde
- ✅ Nijedan podatak ne napušta vaše lokalno računalo
- ✅ Odgovori su relevantni i korisni
- ✅ Aplikacija za čavrljanje radi besprijekorno

Ova provjera potvrđuje da je vaše okruženje Foundry Local spremno za napredne radionice u sesijama 2–6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->