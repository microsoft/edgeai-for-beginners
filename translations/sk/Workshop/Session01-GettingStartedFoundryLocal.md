# Relácia 1: Začíname s Foundry Local

## Prehľad

Naučte sa nainštalovať, nakonfigurovať a spustiť svoje prvé modely AI pomocou Microsoft Foundry Local. Táto praktická relácia ponúka podrobný úvod do lokálnej inferencie – od inštalácie až po vytvorenie prvej chatovacej aplikácie s použitím modelov ako Phi-4, Qwen a DeepSeek.

**Stav vydania:** Foundry Local je produkt so všeobecnou dostupnosťou (GA), ale aktuálny Python SDK
balík je na PyPI klasifikovaný ako Alpha a CLI je vo verzii Preview. Tento workshop
vo svojich ukážkach používa aktuálny balík SDK; pred použitím týchto rozhraní v produkcii si overte [stav balíka](https://pypi.org/project/foundry-local-sdk/)
a [životný cyklus CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
.

## Ciele vzdelávania

Na konci tejto relácie budete vedieť:

- **Inštalácia a konfigurácia**: Nastaviť Foundry Local a správne overiť inštaláciu
- **Ovládanie CLI**: Používať CLI Foundry Local na správu a nasadzovanie modelov
- **Spustenie prvého modelu**: Úspešne nasadiť lokálny model AI a komunikovať s ním
- **Vytvorenie chatovacej aplikácie**: Vytvoriť základnú chatovaciu aplikáciu pomocou Python SDK Foundry Local
- **Pochopenie lokálnej AI**: Osvojiť si základy lokálnej inferencie a správy modelov

## Predpoklady

### Systémové požiadavky

- **Windows**: Windows 11 (22H2 alebo novší) ALEBO **macOS**: macOS 11+ (obmedzená podpora)
- **RAM**: Minimálne 8 GB, odporúča sa 16 GB alebo viac
- **Úložisko**: Aspoň 10 GB voľného miesta pre modely
- **Python**: Nainštalovaná verzia 3.11 alebo novšia
- **Prístup správcu**: Na inštaláciu sú potrebné oprávnenia správcu

### Vývojové prostredie

- Visual Studio Code s rozšírením Python (odporúča sa)
- Prístup k príkazovému riadku (PowerShell v systéme Windows, Terminal v systéme macOS)
- Git na klonovanie repozitárov (voliteľné)

## Priebeh workshopu (30 minút)

### Krok 1: Inštalácia Foundry Local (5 minút)

#### Inštalácia v systéme Windows

Nainštalujte Foundry Local pomocou správcu balíkov pre Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternatíva: Stiahnite si ho priamo z [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Inštalácia v systéme macOS (Obmedzená podpora)

> [!NOTE]
> Podpora systému macOS je momentálne vo fáze Preview. Najnovšie informácie o dostupnosti nájdete v oficiálnej dokumentácii.

Ak je k dispozícii, nainštalujte ho pomocou Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternatíva pre používateľov macOS:**
- Použite virtuálny počítač so systémom Windows 11 (Parallels/UTM) a postupujte podľa krokov pre Windows
- Ak je to možné, spustite ho v kontajneri a nakonfigurujte ho `FOUNDRY_LOCAL_ENDPOINT`

### Krok 2: Overenie inštalácie (3 minúty)

Po inštalácii reštartujte terminál a overte, či Foundry Local funguje:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Očakávaný výstup by mal zobrazovať informácie o verzii a dostupné príkazy.

### Krok 3: Nastavenie prostredia Python (5 minút)

Vytvorte vyhradené prostredie Python pre tento workshop:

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

### Krok 4: Spustenie prvého modelu (7 minút)

Teraz spustíme náš prvý model AI lokálne!

#### Začnite s Phi-4 Mini (Odporúčaný prvý model)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Tento príkaz stiahne model (pri prvom spustení) a automaticky spustí službu Foundry Local.

#### Overte, čo práve beží

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Vyskúšajte rôzne modely

Keď bude phi-4-mini fungovať, vyskúšajte aj ďalšie modely:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Krok 5: Vytvorenie prvej chatovacej aplikácie (10 minút)

Teraz vytvoríme aplikáciu Python, ktorá používa práve spustené modely.

#### Vytvorenie chatovacieho skriptu

Vytvorte nový súbor s názvom `my_first_chat.py` (alebo použite poskytnutú ukážku):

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
> **Súvisiace príklady**: Pokročilejšie použitie nájdete v týchto materiáloch:
>
> - **Ukážka pre Python**: `Workshop/samples/session01/chat_bootstrap.py` – obsahuje streamované odpovede a spracovanie chýb
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` – interaktívna verzia s podrobnými vysvetleniami

#### Testovanie chatovacej aplikácie

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternatíva: Použite priamo poskytnuté ukážky

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Alebo si pozrite interaktívny notebook
Otvorte v priečinku workshopu/notebooks/session01_chat_bootstrap.ipynb vo VS Code

Vyskúšajte tieto ukážkové konverzácie:

- „Čo je Microsoft Foundry Local?“
- „Uveď 3 výhody lokálneho spúšťania modelov AI“
- „Pomôž mi porozumieť edge AI“

## Čo ste dosiahli

Gratulujeme! Úspešne ste:

1. ✅ **Nainštalovali Foundry Local** a overili, že funguje
2. ✅ **Spustili svoj prvý model AI** (qwen3-0.6b) lokálne
3. ✅ **Vyskúšali rôzne modely** pomocou príkazového riadka
4. ✅ **Vytvorili chatovaciu aplikáciu** ktorá sa pripája k vašej lokálnej AI
5. ✅ **Vyskúšali lokálnu inferenciu AI** bez závislosti od cloudu

## Čo sa stalo

### Lokálna inferencia AI

- Modely AI bežia výlučne vo vašom počítači
- Žiadne údaje sa neposielajú do cloudu
- Odpovede sa generujú lokálne pomocou procesora/GPU
- Súkromie a bezpečnosť sú zachované

### Správa modelov

- `foundry run` sťahuje a spúšťa modely
- **Foundry Local SDK 2.5.0** inicializuje správcu, voliteľnú webovú službu a model z katalógu
- Modely sa ukladajú lokálne do vyrovnávacej pamäte na budúce použitie
- Možno stiahnuť viacero modelov, no zvyčajne naraz beží iba jeden
- Služba automaticky spravuje životný cyklus modelov

### Prístupy cez SDK a CLI

- **Prístup cez CLI**: Manuálna správa modelov pomocou `foundry run <model>`
- **Prístup cez SDK**: Inicializujte `FoundryLocalManager` pomocou `Configuration`, potom stiahnite/a načítajte model z katalógu
- **Odporúčanie**: Pre aplikácie používajte SDK, na testovanie a skúmanie CLI

## Prehľad bežných príkazov

### Základné príkazy CLI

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

### Odporúčané modely

- **qwen3-0.6b**: Malý štartovací model vhodný na použitie s procesorom
- **phi-4-mini**: Väčší univerzálny model
- **qwen2.5-0.5b**: Najrýchlejšia inferencia, minimálne využitie pamäte
- **gpt-oss-20b**: Kvalitnejšie odpovede, vyžaduje viac zdrojov
- **qwen2.5-coder-0.5b**: Optimalizovaný na programovanie a prácu s kódom

## Riešenie problémov

### „Príkaz Foundry sa nenašiel“

**Riešenie:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### „Model sa nepodarilo načítať“

**Riešenie:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### „Pripojenie k localhost bolo odmietnuté“

**Riešenie:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Ďalšie kroky

### Čo urobiť ďalej

1. **Experimentujte** s rôznymi modelmi a výzvami
2. **Upravte** svoju chatovaciu aplikáciu a vyskúšajte rôzne modely
3. **Vytvorte** vlastné výzvy a otestujte odpovede
4. **Preskúmajte** reláciu 2: Vytváranie aplikácií RAG

### Pokročilé vzdelávanie

1. **Relácia 2**: Vytváranie riešení AI pomocou RAG (generovanie s rozšíreným vyhľadávaním)
2. **Relácia 3**: Porovnanie rôznych modelov s otvoreným zdrojovým kódom
3. **Relácia 4**: Práca s najmodernejšími modelmi
4. **Relácia 5**: Vytváranie viacreťazcových systémov AI

## Premenné prostredia (Voliteľné)

Pokročilejšie použitie umožňujú tieto premenné prostredia:

| Premenná | Účel | Príklad |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Predvolený model na použitie | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Prepíše URL koncového bodu | `http://localhost:<port>/v1` |

Vytvorte súbor `.env` v adresári svojho projektu:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Nahraďte `<port>` portom zobrazeným v `foundry server status`.

## Ďalšie zdroje

### Dokumentácia

- [Referencia k Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Návod na inštaláciu Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Katalóg modelov](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Ukážkový kód

- **Ukážka Pythonu pre reláciu 01**: `Workshop/samples/session01/chat_bootstrap.py` – kompletná chatovacia aplikácia so streamovaním
- **Notebook pre reláciu 01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` – interaktívny kurz
- [Ukážka 01 modulu 08](../Module08/samples/01/README.md) – rýchly úvod do REST chatovania
- [Ukážka 02 modulu 08](../Module08/samples/02/README.md) – integrácia OpenAI SDK
- [Ukážka 03 modulu 08](../Module08/samples/03/README.md) – vyhľadávanie a porovnávanie modelov

### Komunita

- [Diskusie na GitHube Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Komunita Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Trvanie relácie**: 30 minút praktickej práce + 15 minút otázok a odpovedí
**Úroveň náročnosti**: Začiatočník
**Predpoklady**: Windows 11/macOS 11+, Python 3.11+, prístup správcu

## Ukážkový scenár workshopu

### Kontext z praxe

**Scenár**: Tím podnikových IT potrebuje vyhodnotiť inferenciu AI priamo v zariadení na spracovanie citlivej spätnej väzby od zamestnancov bez odosielania údajov externým službám.

**Váš cieľ**: Ukázať, že lokálne modely AI dokážu poskytovať kvalitné odpovede s latenciou kratšou než jedna sekunda pri zachovaní úplného súkromia údajov.

### Skúšobné výzvy

Pomocou týchto výziev overte svoje nastavenie:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Kritériá úspechu

- ✅ Na všetky výzvy prídu odpovede do 2 sekúnd
- ✅ Žiadne údaje neopustia váš lokálny počítač
- ✅ Odpovede sú relevantné a užitočné
- ✅ Chatovacia aplikácia funguje bez problémov

Týmto overením sa uistíte, že vaše nastavenie Foundry Local je pripravené na pokročilé workshopy v reláciách 2 až 6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->