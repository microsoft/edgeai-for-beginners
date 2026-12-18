# 1 sesija: darbo su Foundry Local pradžia

## Santrauka

Išmokite įdiegti, konfigūruoti ir paleisti pirmuosius DI modelius naudodami Microsoft Foundry Local. Šiame praktiniame seminare žingsnis po žingsnio susipažinsite su vietiniu išvadų generavimu – nuo diegimo iki pirmosios pokalbių programos kūrimo naudojant tokius modelius kaip Phi-4, Qwen ir DeepSeek.

**Leidimo būsena:** Foundry Local yra GA produktas, tačiau dabartinis Python SDK
paketas PyPI klasifikuojamas kaip Alpha, o CLI yra peržiūros stadijoje. Šiame seminare
pavyzdžiuose naudojamas dabartinis SDK paketas; prieš naudodami šias sąsajas gamybinėje aplinkoje, patikrinkite [paketo būseną](https://pypi.org/project/foundry-local-sdk/)
ir [CLI gyvavimo ciklą](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
.

## Mokymosi tikslai

Baigę šią sesiją galėsite:

- **Įdiegti ir konfigūruoti**: Tinkamai įdiegti Foundry Local ir patikrinti, ar diegimas pavyko
- **Įvaldyti CLI operacijas**: Naudoti Foundry Local CLI modeliams valdyti ir diegti
- **Paleisti pirmąjį modelį**: Sėkmingai įdiegti vietinį DI modelį ir su juo sąveikauti
- **Sukurti pokalbių programą**: Sukurti paprastą pokalbių programą naudojant Foundry Local Python SDK
- **Suprasti vietinį DI**: Perprasti vietinio išvadų generavimo ir modelių valdymo pagrindus

## Būtinosios sąlygos

### Sistemos reikalavimai

- **Windows**: Windows 11 (22H2 arba naujesnė versija) ARBA **macOS**: macOS 11+ (ribotas palaikymas)
- **Operatyvioji atmintis**: Mažiausiai 8 GB, rekomenduojama 16 GB ar daugiau
- **Saugykla**: Modeliams reikia bent 10 GB laisvos vietos
- **Python**: Įdiegta 3.11 arba naujesnė versija
- **Administratoriaus prieiga**: Diegimui reikalingos administratoriaus teisės

### Kūrimo aplinka

- Visual Studio Code su Python plėtiniu (rekomenduojama)
- Prieiga prie komandų eilutės (PowerShell sistemoje Windows, Terminal sistemoje macOS)
- Git saugykloms klonuoti (pasirinktinai)

## Seminaro eiga (30 minučių)

### 1 žingsnis: įdiekite Foundry Local (5 minutės)

#### Diegimas sistemoje Windows

Įdiekite Foundry Local naudodami Windows paketų tvarkytuvę:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Kita galimybė: atsisiųsti tiesiogiai iš [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Diegimas sistemoje macOS (Ribotas palaikymas)

> [!NOTE]
> Šiuo metu macOS palaikymas yra peržiūros stadijoje. Naujausią informaciją apie prieinamumą rasite oficialioje dokumentacijoje.

Jei prieinama, įdiekite naudodami Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Kita galimybė macOS naudotojams:**
- Naudokite Windows 11 virtualiąją mašiną (Parallels/UTM) ir atlikite Windows skirtus veiksmus
- Jei įmanoma, paleiskite konteineryje ir sukonfigūruokite `FOUNDRY_LOCAL_ENDPOINT`

### 2 žingsnis: patikrinkite diegimą (3 minutės)

Įdiegę iš naujo paleiskite terminalą ir patikrinkite, ar Foundry Local veikia:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Numatomoje išvestyje turėtų būti versijos informacija ir galimos komandos.

### 3 žingsnis: paruoškite Python aplinką (5 minutės)

Šiam seminarui sukurkite atskirą Python aplinką:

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

### 4 žingsnis: paleiskite pirmąjį modelį (7 minutės)

Dabar paleiskime pirmąjį DI modelį vietoje!

#### Pradėkite nuo Phi-4 Mini (Rekomenduojamas pirmasis modelis)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Ši komanda atsisiunčia modelį (pirmą kartą) ir automatiškai paleidžia Foundry Local tarnybą.

#### Patikrinkite, kas veikia

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Išbandykite kitus modelius

Kai phi-4-mini veiks, išbandykite ir kitus modelius:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### 5 žingsnis: sukurkite pirmąją pokalbių programą (10 minučių)

Dabar sukurkime Python programą, kuri naudoja ką tik paleistus modelius.

#### Sukurkite pokalbių scenarijų

Sukurkite naują failą pavadinimu `my_first_chat.py` (arba naudokite pateiktą pavyzdį):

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
> **Susiję pavyzdžiai**: Išsamesnių naudojimo pavyzdžių rasite čia:
>
> - **Python pavyzdys**: `Workshop/samples/session01/chat_bootstrap.py` - Apima atsakymų srautinį perdavimą ir klaidų apdorojimą
> - **Jupyter Notebook bloknotas**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktyvi versija su išsamiais paaiškinimais

#### Išbandykite pokalbių programą

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Kita galimybė: naudokite pateiktus pavyzdžius tiesiogiai

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Arba išbandykite interaktyvų bloknotą
Atidarykite seminaro/bloknotus/session01_chat_bootstrap.ipynb programoje VS Code

Išbandykite šiuos pokalbių pavyzdžius:

- „Kas yra Microsoft Foundry Local?“
- „Išvardykite 3 vietinio DI modelių paleidimo privalumus“
- „Padėkite man suprasti kraštinį DI“

## Ką nuveikėte

Sveikiname! Jums pavyko:

1. ✅ **Įdiegti Foundry Local** ir patikrinti, kad jis veikia
2. ✅ **Paleisti pirmąjį DI modelį** (qwen3-0.6b) vietoje
3. ✅ **Išbandyti įvairius modelius** naudojant komandų eilutę
4. ✅ **Sukurti pokalbių programą** kuri prisijungia prie jūsų vietinio DI
5. ✅ **Išbandyti vietinį DI išvadų generavimą** be priklausomybės nuo debesijos

## Kas įvyko

### Vietinis DI išvadų generavimas

- Jūsų DI modeliai veikia tik jūsų kompiuteryje
- Duomenys nesiunčiami į debesiją
- Atsakymai generuojami vietoje, naudojant jūsų CPU/GPU
- Užtikrinamas privatumas ir saugumas

### Modelių valdymas

- `foundry run` atsisiunčia ir paleidžia modelius
- **Foundry Local SDK 2.5.0** inicijuoja tvarkytuvę, pasirinktinę žiniatinklio tarnybą ir katalogo modelį
- Modeliai išsaugomi vietinėje talpykloje, kad juos būtų galima naudoti ateityje
- Galima atsisiųsti kelis modelius, tačiau paprastai vienu metu veikia tik vienas
- Tarnyba automatiškai valdo modelių gyvavimo ciklą

### SDK ir CLI naudojimo būdai

- **CLI naudojimo būdas**: Rankinis modelių valdymas naudojant `foundry run <model>`
- **SDK naudojimo būdas**: Inicijuokite `FoundryLocalManager` naudodami `Configuration`, tada atsisiųskite/ir įkelkite katalogo modelį
- **Rekomendacija**: Programoms naudokite SDK, o bandymams ir tyrinėjimui – CLI

## Dažniausiai naudojamų komandų žinynas

### Svarbiausios CLI komandos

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

### Rekomenduojami modeliai

- **qwen3-0.6b**: Nedidelis pradinis modelis, veikiantis su CPU
- **phi-4-mini**: Didesnis bendrosios paskirties modelis
- **qwen2.5-0.5b**: Greičiausias išvadų generavimas ir minimalus atminties naudojimas
- **gpt-oss-20b**: Kokybiškesni atsakymai, reikia daugiau išteklių
- **qwen2.5-coder-0.5b**: Optimizuotas programavimui ir darbui su kodu

## Trikčių šalinimas

### „Foundry komanda nerasta“

**Sprendimas:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### „Nepavyko įkelti modelio“

**Sprendimas:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### „Ryšys su localhost atmestas“

**Sprendimas:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Tolesni žingsniai

### Kiti veiksmai

1. **Išbandykite** įvairius modelius ir užklausas
2. **Pakeiskite** savo pokalbių programą, kad galėtumėte išbandyti skirtingus modelius
3. **Sukurkite** savo užklausas ir išbandykite atsakymus
4. **Susipažinkite su** 2 sesija: RAG programų kūrimas

### Pažangesnio mokymosi kelias

1. **2 sesija**: Kurkite DI sprendimus naudodami RAG (paieška papildytas generavimas)
2. **3 sesija**: Palyginkite įvairius atvirojo kodo modelius
3. **4 sesija**: Dirbkite su pažangiausiais modeliais
4. **5 sesija**: Kurkite kelių agentų DI sistemas

## Aplinkos kintamieji (Pasirinktinai)

Norėdami naudoti daugiau funkcijų, galite nustatyti šiuos aplinkos kintamuosius:

| Kintamasis | Paskirtis | Pavyzdys |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Numatytasis naudotinas modelis | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Nepaisyti galinio punkto URL | `http://localhost:<port>/v1` |

Sukurkite `.env` failą projekto kataloge:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Pakeiskite `<port>` prievadu, kurį rodo `foundry server status`.

## Papildomi ištekliai

### Dokumentacija

- [Foundry Local Python SDK žinynas](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local diegimo vadovas](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Modelių katalogas](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Pavyzdinis kodas

- **Session01 Python pavyzdys**: `Workshop/samples/session01/chat_bootstrap.py` - Visa pokalbių programa su srautiniu perdavimu
- **Session01 bloknotas**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktyvus vadovėlis
- [Module08 Sample 01](../Module08/samples/01/README.md) - Greitasis REST pokalbių programos pradžios vadovas
- [Module08 Sample 02](../Module08/samples/02/README.md) - OpenAI SDK integravimas
- [Module08 Sample 03](../Module08/samples/03/README.md) - Modelių paieška ir našumo vertinimas

### Bendruomenė

- [Foundry Local diskusijos GitHub platformoje](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure DI bendruomenė](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Sesijos trukmė**: 30 minučių praktinio darbo + 15 minučių klausimams ir atsakymams
**Sudėtingumo lygis**: Pradedantiesiems
**Būtinosios sąlygos**: Windows 11/macOS 11+, Python 3.11+, administratoriaus prieiga

## Seminaro pavyzdinis scenarijus

### Kontekstas iš realaus pasaulio

**Scenarijus**: Įmonės IT komandai reikia įvertinti DI išvadų generavimą įrenginyje, kad būtų galima apdoroti konfidencialius darbuotojų atsiliepimus nesiunčiant duomenų išorinėms tarnyboms.

**Jūsų tikslas**: Pademonstruoti, kad vietiniai DI modeliai gali pateikti kokybiškus atsakymus greičiau nei per sekundę ir kartu užtikrinti visišką duomenų privatumą.

### Bandomosios užklausos

Naudokite šias užklausas konfigūracijai patikrinti:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Sėkmės kriterijai

- ✅ Į visas užklausas atsakoma greičiau nei per 2 sekundes
- ✅ Nė vienas duomuo nepalieka jūsų vietinio kompiuterio
- ✅ Atsakymai yra aktualūs ir naudingi
- ✅ Pokalbių programa veikia sklandžiai

Šis patikrinimas užtikrina, kad jūsų Foundry Local aplinka paruošta 2–6 sesijų pažangesniems seminarams.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->