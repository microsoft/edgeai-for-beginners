# Relace 1: Začínáme s Foundry Local

## Abstrakt

Naučte se instalovat, konfigurovat a spouštět své první modely AI pomocí Microsoft Foundry Local. Tato praktická lekce vás krok za krokem seznámí s lokální inferencí: od instalace až po vytvoření první chatovací aplikace s modely jako Phi-4, Qwen a DeepSeek.

**Stav vydání:** Foundry Local je produkt ve všeobecné dostupnosti (GA), ale aktuální balíček Python SDK
je na PyPI klasifikován jako Alpha a rozhraní CLI je ve verzi Preview. Tento workshop
používá pro ukázky aktuální balíček SDK; před použitím těchto rozhraní v produkci si ověřte [stav balíčku](https://pypi.org/project/foundry-local-sdk/)
a [životní cyklus CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
.

## Cíle výuky

Na konci této lekce budete umět:

- **Instalace a konfigurace**: Nastavit Foundry Local a řádně ověřit instalaci
- **Ovládání CLI**: Používat rozhraní Foundry Local CLI ke správě a nasazování modelů
- **Spuštění prvního modelu**: Úspěšně nasadit místní model AI a pracovat s ním
- **Vytvoření chatovací aplikace**: Vytvořit základní chatovací aplikaci pomocí Python SDK Foundry Local
- **Porozumění lokální AI**: Pochopit základy lokální inference a správy modelů

## Požadavky

### Systémové požadavky

- **Windows**: Windows 11 (22H2 nebo novější) NEBO **macOS**: macOS 11+ (omezená podpora)
- **RAM**: Minimálně 8 GB, doporučeno 16 GB a více
- **Úložiště**: 10 GB a více volného místa pro modely
- **Python**: Nainstalovaná verze 3.11 nebo novější
- **Přístup správce**: Pro instalaci jsou nutná oprávnění správce

### Vývojové prostředí

- Visual Studio Code s rozšířením Python (doporučeno)
- Přístup k příkazovému řádku (PowerShell ve Windows, Terminál v macOS)
- Git pro klonování úložišť (volitelné)

## Průběh workshopu (30 minut)

### Krok 1: Instalace Foundry Local (5 minut)

#### Instalace ve Windows

Nainstalujte Foundry Local pomocí správce balíčků systému Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternativa: Stáhněte přímo z [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Instalace v macOS (Omezená podpora)

> [!NOTE]
> Podpora macOS je aktuálně ve verzi Preview. Aktuální dostupnost ověřte v oficiální dokumentaci.

Pokud je k dispozici, nainstalujte pomocí Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternativa pro uživatele macOS:**
- Použijte virtuální počítač s Windows 11 (Parallels/UTM) a postupujte podle pokynů pro Windows
- Pokud je to možné, spusťte prostřednictvím kontejneru a nakonfigurujte `FOUNDRY_LOCAL_ENDPOINT`

### Krok 2: Ověření instalace (3 minuty)

Po instalaci restartujte terminál a ověřte, že Foundry Local funguje:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Očekávaný výstup by měl obsahovat informace o verzi a dostupné příkazy.

### Krok 3: Nastavení prostředí Python (5 minut)

Vytvořte pro tento workshop vyhrazené prostředí Python:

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

### Krok 4: Spuštění prvního modelu (7 minut)

Nyní spusťme náš první model AI místně!

#### Začněte s Phi-4 Mini (Doporučený první model)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Tento příkaz model stáhne (při prvním spuštění) a automaticky spustí službu Foundry Local.

#### Zkontrolujte, co právě běží

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Vyzkoušejte různé modely

Jakmile bude phi-4-mini fungovat, vyzkoušejte i další modely:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Krok 5: Vytvoření první chatovací aplikace (10 minut)

Nyní vytvoříme aplikaci Python, která používá právě spuštěné modely.

#### Vytvoření skriptu chatu

Vytvořte nový soubor s názvem `my_first_chat.py` (nebo použijte dodanou ukázku):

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
> **Související příklady**: Pokročilejší použití najdete v těchto materiálech:
>
> - **Ukázka Pythonu**: `Workshop/samples/session01/chat_bootstrap.py` - Obsahuje streamované odpovědi a ošetření chyb
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktivní verze s podrobným vysvětlením

#### Otestování chatovací aplikace

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternativa: Použijte přímo dodané ukázky

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Nebo si prohlédněte interaktivní notebook
Otevřete workshop/notebooks/session01_chat_bootstrap.ipynb ve VS Code

Vyzkoušejte tyto příklady konverzací:

- „Co je Microsoft Foundry Local?“
- „Uveďte 3 výhody lokálního spouštění modelů AI“
- „Pomozte mi porozumět edge AI“

## Co jste zvládli

Gratulujeme! Úspěšně jste:

1. ✅ **Nainstalovali Foundry Local** a ověřili, že funguje
2. ✅ **Spustili svůj první model AI** (qwen3-0.6b) místně
3. ✅ **Vyzkoušeli různé modely** prostřednictvím příkazového řádku
4. ✅ **Vytvořili chatovací aplikaci** která se připojuje k místní AI
5. ✅ **Vyzkoušeli lokální inferenci AI** bez závislosti na cloudu

## Co se právě stalo

### Lokální inference AI

- Modely AI běží výhradně ve vašem počítači
- Žádná data se neodesílají do cloudu
- Odpovědi se generují místně pomocí procesoru/GPU
- Ochrana soukromí a zabezpečení jsou zachovány

### Správa modelů

- `foundry run` stahuje a spouští modely
- **Foundry Local SDK 2.5.0** inicializuje správce, volitelnou webovou službu a model z katalogu
- Modely se ukládají do místní mezipaměti pro budoucí použití
- Lze stáhnout více modelů, ale obvykle běží vždy jen jeden
- Služba automaticky spravuje životní cyklus modelů

### Přístupy SDK a CLI

- **Přístup přes CLI**: Ruční správa modelů pomocí `foundry run <model>`
- **Přístup přes SDK**: Inicializujte `FoundryLocalManager` pomocí `Configuration`, poté stáhněte/a načtěte model z katalogu
- **Doporučení**: Pro aplikace použijte SDK, pro testování a průzkum CLI

## Přehled běžných příkazů

### Základní příkazy CLI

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

### Doporučené modely

- **qwen3-0.6b**: Malý úvodní model, který lze spustit na procesoru
- **phi-4-mini**: Větší univerzální model
- **qwen2.5-0.5b**: Nejrychlejší inference a minimální spotřeba paměti
- **gpt-oss-20b**: Kvalitnější odpovědi, vyžaduje více prostředků
- **qwen2.5-coder-0.5b**: Optimalizováno pro programování a práci s kódem

## Řešení potíží

### „Příkaz Foundry nebyl nalezen“

**Řešení:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### „Model se nepodařilo načíst“

**Řešení:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### „Připojení k localhost bylo odmítnuto“

**Řešení:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Další kroky

### Okamžité další kroky

1. **Experimentujte** s různými modely a zadáními
2. **Upravte** svou chatovací aplikaci a vyzkoušejte různé modely
3. **Vytvářejte** vlastní zadání a testujte odpovědi
4. **Prozkoumejte** relaci 2: Vytváření aplikací RAG

### Pokročilá vzdělávací cesta

1. **Relace 2**: Vytvářejte řešení AI pomocí RAG (generování s rozšířeným vyhledáváním (Retrieval-Augmented Generation))
2. **Relace 3**: Porovnejte různé modely s otevřeným zdrojovým kódem
3. **Relace 4**: Pracujte s nejmodernějšími modely
4. **Relace 5**: Vytvářejte vícej agentní systémy AI

## Proměnné prostředí (Volitelné)

Pro pokročilejší použití můžete nastavit tyto proměnné prostředí:

| Proměnná | Účel | Příklad |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Výchozí model k použití | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Přepsání adresy URL koncového bodu | `http://localhost:<port>/v1` |

Vytvořte soubor `.env` v adresáři projektu:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Nahraďte `<port>` portem uvedeným příkazem `foundry server status`.

## Další zdroje

### Dokumentace

- [Referenční příručka Python SDK Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Průvodce instalací Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Katalog modelů](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Ukázkový kód

- **Ukázka Pythonu Session01**: `Workshop/samples/session01/chat_bootstrap.py` - Kompletní chatovací aplikace se streamováním
- **Notebook Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Interaktivní výukový program
- [Ukázka Module08 Sample 01](../Module08/samples/01/README.md) - Rychlý úvod do REST chatu
- [Ukázka Module08 Sample 02](../Module08/samples/02/README.md) - Integrace OpenAI SDK
- [Ukázka Module08 Sample 03](../Module08/samples/03/README.md) - Vyhledávání modelů a porovnávání výkonu

### Komunita

- [Diskuze Foundry Local na GitHubu](https://github.com/microsoft/Foundry-Local/discussions)
- [Komunita Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Délka relace**: 30 minut praktické práce + 15 minut otázek a odpovědí
**Úroveň obtížnosti**: Začátečník
**Požadavky**: Windows 11/macOS 11+, Python 3.11+, přístup správce

## Ukázkový scénář workshopu

### Kontext z praxe

**Scénář**: Podnikový IT tým potřebuje vyhodnotit inferenci AI přímo v zařízení při zpracování citlivé zpětné vazby od zaměstnanců, aniž by odesílal data externím službám.

**Vaším cílem**: Předvést, že místní modely AI mohou poskytovat kvalitní odpovědi s latencí kratší než sekunda a zároveň zachovat úplné soukromí dat.

### Zkušební zadání

Pomocí těchto zadání ověřte své nastavení:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Kritéria úspěchu

- ✅ Na všechna zadání přijdou odpovědi do 2 sekund
- ✅ Žádná data neopustí váš místní počítač
- ✅ Odpovědi jsou relevantní a užitečné
- ✅ Vaše chatovací aplikace funguje bez problémů

Toto ověření zajistí, že je vaše instalace Foundry Local připravena na pokročilé workshopy v relacích 2–6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->