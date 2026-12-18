# 1. seja: Začetek uporabe Foundry Local

## Povzetek

Naučite se namestiti, konfigurirati in zagnati prve modele umetne inteligence z Microsoft Foundry Local. Ta praktična seja ponuja uvod po korakih v lokalno izvajanje sklepanja, od namestitve do izdelave prve aplikacije za klepet z modeli, kot so Phi-4, Qwen in DeepSeek.

**Stanje izdaje:** Foundry Local je izdelek splošne razpoložljivosti (GA), vendar je trenutni paket Python SDK
na PyPI označen kot Alpha, CLI pa je v predogledu. Ta delavnica
za primere uporablja trenutni paket SDK; pred uporabo teh vmesnikov v produkciji preverite [stanje paketa](https://pypi.org/project/foundry-local-sdk/)
in [življenjski cikel CLI-ja](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
za uporabo v produkciji.

## Učni cilji

Ob koncu te seje boste znali:

- **Namestitev in konfiguracija**: Nastaviti Foundry Local in ustrezno preveriti namestitev
- **Obvladovanje operacij CLI**: Uporabljati Foundry Local CLI za upravljanje modelov in uvajanje
- **Zagon prvega modela**: Uspešno uvesti lokalni model umetne inteligence in komunicirati z njim
- **Izdelava aplikacije za klepet**: Ustvariti osnovno aplikacijo za klepet s Python SDK-jem za Foundry Local
- **Razumevanje lokalne umetne inteligence**: Razumeti osnove lokalnega izvajanja sklepanja in upravljanja modelov

## Predpogoji

### Sistemske zahteve

- **Windows**: Windows 11 (22H2 ali novejši) ALI **macOS**: macOS 11+ (omejena podpora)
- **RAM**: Najmanj 8 GB, priporočeno 16 GB ali več
- **Prostor za shranjevanje**: 10 GB ali več prostega prostora za modele
- **Python**: Nameščena različica 3.11 ali novejša
- **Skrbniški dostop**: Skrbniške pravice za namestitev

### Razvojno okolje

- Visual Studio Code z razširitvijo za Python (priporočeno)
- Dostop do ukazne vrstice (PowerShell v sistemu Windows, Terminal v sistemu macOS)
- Git za kloniranje repozitorijev (neobvezno)

## Potek delavnice (30 minut)

### 1. korak: Namestitev Foundry Local (5 minut)

#### Namestitev v sistemu Windows

Namestite Foundry Local z upraviteljem paketov za Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Druga možnost: prenesite neposredno s spletnega mesta [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Namestitev v sistemu macOS (Omejena podpora)

> [!NOTE]
> Podpora za macOS je trenutno v predogledu. Najnovejše informacije o razpoložljivosti preverite v uradni dokumentaciji.

Če je na voljo, namestite s programom Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Druga možnost za uporabnike macOS:**
- Uporabite navidezni stroj z Windows 11 (Parallels/UTM) in sledite korakom za Windows
- Če je na voljo, zaženite v vsebniku in ga konfigurirajte `FOUNDRY_LOCAL_ENDPOINT`

### 2. korak: Preverjanje namestitve (3 minute)

Po namestitvi znova zaženite terminal in preverite, ali Foundry Local deluje:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Pričakovani izpis mora prikazati informacije o različici in razpoložljive ukaze.

### 3. korak: Nastavitev okolja Python (5 minut)

Za to delavnico ustvarite ločeno okolje Python:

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

### 4. korak: Zagon prvega modela (7 minut)

Zdaj pa lokalno zaženimo prvi model umetne inteligence!

#### Začnite z modelom Phi-4 Mini (Prvi priporočeni model)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Ta ukaz prvič prenese model (ob prvem zagonu) in samodejno zažene storitev Foundry Local.

#### Preverjanje trenutno zagnanih elementov

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Preizkusite različne modele

Ko model phi-4-mini deluje, preizkusite še druge modele:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### 5. korak: Izdelava prve aplikacije za klepet (10 minut)

Zdaj ustvarimo aplikacijo Python, ki uporablja pravkar zagnane modele.

#### Ustvarjanje skripta za klepet

Ustvarite novo datoteko z imenom `my_first_chat.py` (ali uporabite priloženi primer):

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
> **Povezani primeri**: Za naprednejšo uporabo glejte:
>
> - **Primer Python**: `Workshop/samples/session01/chat_bootstrap.py` - Vključuje pretočne odgovore in obravnavo napak
> - **Zvezek Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktivna različica s podrobnimi razlagami

#### Preizkus aplikacije za klepet

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Druga možnost: neposredno uporabite priložene primere

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Ali pa raziščite interaktivni zvezek
Odprite delavnico/zvezki/session01_chat_bootstrap.ipynb v VS Code

Preizkusite te primere pogovora:

- »Kaj je Microsoft Foundry Local?«
- »Naštej 3 prednosti lokalnega izvajanja modelov umetne inteligence.«
- »Pomagaj mi razumeti robno umetno inteligenco.«

## Kaj ste dosegli

Čestitamo! Uspešno ste:

1. ✅ **namestili Foundry Local** in preverili, da deluje
2. ✅ **zagnali svoj prvi model umetne inteligence** (qwen3-0.6b) lokalno
3. ✅ **preizkusili različne modele** prek ukazne vrstice
4. ✅ **izdelali aplikacijo za klepet** ki se povezuje z lokalno umetno inteligenco
5. ✅ **preizkusili lokalno izvajanje sklepanja z umetno inteligenco** brez odvisnosti od oblaka

## Razumevanje delovanja

### Lokalno izvajanje sklepanja z umetno inteligenco

- Vaši modeli umetne inteligence se izvajajo v celoti v vašem računalniku
- Podatki se ne pošiljajo v oblak
- Odgovori se ustvarjajo lokalno z uporabo procesorja/grafičnega procesorja
- Zasebnost in varnost sta zagotovljeni

### Upravljanje modelov

- `foundry run` prenese in zažene modele
- **Foundry Local SDK 2.5.0** inicializira upravitelja, neobvezno spletno storitev in model iz kataloga
- Modeli se shranijo v lokalni predpomnilnik za prihodnjo uporabo
- Prenesete lahko več modelov, vendar se običajno hkrati izvaja le eden
- Storitev samodejno upravlja življenjski cikel modela

### Pristopa SDK in CLI

- **Pristop CLI**: Ročno upravljanje modelov z uporabo `foundry run <model>`
- **Pristop SDK**: Inicializirajte `FoundryLocalManager` z uporabo `Configuration`, nato prenesite/in naložite model iz kataloga
- **Priporočilo**: Za aplikacije uporabite SDK, za preizkušanje in raziskovanje pa CLI

## Pregled pogostih ukazov

### Osnovni ukazi CLI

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

### Priporočeni modeli

- **qwen3-0.6b**: Majhen začetni model, ki lahko deluje na procesorju
- **phi-4-mini**: Večji model za splošno uporabo
- **qwen2.5-0.5b**: Najhitrejše izvajanje sklepanja in minimalna poraba pomnilnika
- **gpt-oss-20b**: Kakovostnejši odgovori, vendar zahteva več virov
- **qwen2.5-coder-0.5b**: Optimiziran za programiranje in delo s kodo

## Odpravljanje težav

### »Ukaza Foundry ni mogoče najti«

**Rešitev:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### »Nalaganje modela ni uspelo«

**Rešitev:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### »Povezava z localhost je bila zavrnjena«

**Rešitev:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Naslednji koraki

### Takojšnji naslednji koraki

1. **Preizkusite** različne modele in pozive
2. **Spremenite** aplikacijo za klepet in preizkusite različne modele
3. **Ustvarite** lastne pozive in preizkusite odgovore
4. **Raziščite** 2. sejo: Izdelava aplikacij RAG

### Napredna učna pot

1. **2. seja**: Izdelava rešitev umetne inteligence z RAG (generiranje z razširjenim priklicem informacij)
2. **3. seja**: Primerjava različnih odprtokodnih modelov
3. **4. seja**: Delo z najsodobnejšimi modeli
4. **5. seja**: Izdelava večagentnih sistemov umetne inteligence

## Spremenljivke okolja (Neobvezno)

Za naprednejšo uporabo lahko nastavite te spremenljivke okolja:

| Spremenljivka | Namen | Primer |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Privzeti model za uporabo | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Preglasitev URL-ja končne točke | `http://localhost:<port>/v1` |

Ustvarite datoteko `.env` v imeniku projekta:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Zamenjajte `<port>` z vrati, ki jih prikaže `foundry server status`.

## Dodatni viri

### Dokumentacija

- [Referenca za Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Vodnik za namestitev Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Katalog modelov](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Vzorčna koda

- **Primer Python za sejo 01**: `Workshop/samples/session01/chat_bootstrap.py` - Popolna aplikacija za klepet s pretočnimi odgovori
- **Zvezek za sejo 01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktivna vadnica
- [Primer Module08 Sample 01](../Module08/samples/01/README.md) - Hiter začetek za klepet REST
- [Primer Module08 Sample 02](../Module08/samples/02/README.md) - Integracija OpenAI SDK
- [Primer Module08 Sample 03](../Module08/samples/03/README.md) - Odkrivanje in primerjalno testiranje modelov

### Skupnost

- [Razprave na GitHubu o Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Skupnost Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Trajanje seje**: 30 minut praktičnega dela + 15 minut za vprašanja in odgovore
**Zahtevnost**: Začetna
**Predpogoji**: Windows 11/macOS 11+, Python 3.11+, skrbniški dostop

## Primer scenarija delavnice

### Kontekst iz resničnega sveta

**Scenarij**: Ekipa za informacijsko tehnologijo v podjetju mora oceniti lokalno izvajanje sklepanja z umetno inteligenco za obdelavo zaupnih povratnih informacij zaposlenih, ne da bi podatke pošiljala zunanjim storitvam.

**Vaš cilj**: Pokazati, da lahko lokalni modeli umetne inteligence zagotovijo kakovostne odgovore v manj kot sekundi, hkrati pa ohranijo popolno zasebnost podatkov.

### Pozivi za preizkus

S temi pozivi preverite, ali je vaša nastavitev pravilna:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Merila uspešnosti

- ✅ Na vse pozive prejmete odgovore v manj kot 2 sekundah
- ✅ Podatki ne zapustijo vašega lokalnega računalnika
- ✅ Odgovori so ustrezni in koristni
- ✅ Aplikacija za klepet deluje tekoče

S tem preverjanjem zagotovite, da je vaša nastavitev Foundry Local pripravljena na napredne delavnice v 2.–6. seji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->