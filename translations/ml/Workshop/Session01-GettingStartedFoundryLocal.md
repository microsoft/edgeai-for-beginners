# സെഷൻ 1: Foundry Local ഉപയോഗിച്ച് തുടങ്ങാം

## സാരാംശം

Microsoft Foundry Local ഉപയോഗിച്ച് നിങ്ങളുടെ ആദ്യ AI മോഡലുകൾ ഇൻസ്റ്റാൾ ചെയ്യാനും കോൺഫിഗർ ചെയ്യാനും പ്രവർത്തിപ്പിക്കാനും പഠിക്കുക. ഇൻസ്റ്റാളേഷൻ മുതൽ Phi-4, Qwen, DeepSeek പോലുള്ള മോഡലുകൾ ഉപയോഗിച്ച് നിങ്ങളുടെ ആദ്യ ചാറ്റ് ആപ്ലിക്കേഷൻ നിർമ്മിക്കുന്നതുവരെ, ലോക്കൽ ഇൻഫറൻസിനുള്ള ഘട്ടംഘട്ടമായ പരിചയപ്പെടുത്തൽ ഈ പ്രായോഗിക സെഷൻ നൽകുന്നു.

**റിലീസ് നില:** Foundry Local ഒരു GA ഉൽപ്പന്നമാണ്, എന്നാൽ നിലവിലെ Python SDK
പാക്കേജ് PyPI-യിൽ Alpha ആയി വർഗ്ഗീകരിച്ചിരിക്കുന്നു; CLI Preview ആണ്. ഈ വർക്ക്‌ഷോപ്പ്
ഉദാഹരണങ്ങൾക്കായി നിലവിലെ SDK പാക്കേജ് ഉപയോഗിക്കുന്നു; ഈ ഇന്റർഫേസുകൾ പ്രൊഡക്ഷനിൽ ഉപയോഗിക്കുന്നതിന് മുമ്പ് [പാക്കേജിന്റെ നില](https://pypi.org/project/foundry-local-sdk/)
കൂടാതെ [CLI-യുടെ ലൈഫ്‌സൈക്കിൾ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
പരിശോധിക്കുക.

## പഠന ലക്ഷ്യങ്ങൾ

ഈ സെഷന്റെ അവസാനത്തോടെ നിങ്ങൾക്ക്:

- **ഇൻസ്റ്റാൾ ചെയ്ത് കോൺഫിഗർ ചെയ്യുക**: ശരിയായ ഇൻസ്റ്റാളേഷൻ പരിശോധനയോടെ Foundry Local സജ്ജീകരിക്കുക
- **CLI പ്രവർത്തനങ്ങളിൽ പ്രാവീണ്യം നേടുക**: മോഡൽ മാനേജ്മെന്റിനും വിന്യാസത്തിനുമായി Foundry Local CLI ഉപയോഗിക്കുക
- **ആദ്യ മോഡൽ പ്രവർത്തിപ്പിക്കുക**: ഒരു ലോക്കൽ AI മോഡൽ വിജയകരമായി വിന്യസിച്ച് അതുമായി സംവദിക്കുക
- **ഒരു ചാറ്റ് ആപ്പ് നിർമ്മിക്കുക**: Foundry Local Python SDK ഉപയോഗിച്ച് അടിസ്ഥാന ചാറ്റ് ആപ്ലിക്കേഷൻ സൃഷ്ടിക്കുക
- **ലോക്കൽ AI മനസ്സിലാക്കുക**: ലോക്കൽ ഇൻഫറൻസിന്റെയും മോഡൽ മാനേജ്മെന്റിന്റെയും അടിസ്ഥാനകാര്യങ്ങൾ മനസ്സിലാക്കുക

## മുൻവ്യവസ്ഥകൾ

### സിസ്റ്റം ആവശ്യകതകൾ

- **Windows**: Windows 11 (22H2 അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ്) അല്ലെങ്കിൽ **macOS**: macOS 11+ (പരിമിതമായ പിന്തുണ)
- **RAM**: കുറഞ്ഞത് 8GB; 16GB+ ശുപാർശ ചെയ്യുന്നു
- **സ്റ്റോറേജ്**: മോഡലുകൾക്കായി 10GB+ ഒഴിവുള്ള സ്ഥലം
- **Python**: 3.11 അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ് ഇൻസ്റ്റാൾ ചെയ്തിരിക്കണം
- **അഡ്മിൻ ആക്സസ്**: ഇൻസ്റ്റാളേഷനായി അഡ്മിനിസ്ട്രേറ്റർ അനുമതികൾ

### വികസന പരിസരം

- Python എക്സ്റ്റൻഷനോടുകൂടിയ Visual Studio Code (ശുപാർശ ചെയ്യുന്നു)
- കമാൻഡ് ലൈൻ ആക്സസ് (Windows-ൽ PowerShell, macOS-ൽ Terminal)
- റിപ്പോസിറ്ററികൾ ക്ലോൺ ചെയ്യാൻ Git (ഐച്ഛികം)

## വർക്ക്‌ഷോപ്പ് ക്രമം (30 മിനിറ്റ്)

### ഘട്ടം 1: Foundry Local ഇൻസ്റ്റാൾ ചെയ്യുക (5 മിനിറ്റ്)

#### Windows ഇൻസ്റ്റാളേഷൻ

Windows പാക്കേജ് മാനേജർ ഉപയോഗിച്ച് Foundry Local ഇൻസ്റ്റാൾ ചെയ്യുക:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

മറ്റൊരു മാർഗം: നേരിട്ട് ഡൗൺലോഡ് ചെയ്യുക [Microsoft Learn-ൽ നിന്ന്](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS ഇൻസ്റ്റാളേഷൻ (പരിമിതമായ പിന്തുണ)

> [!NOTE]
> macOS പിന്തുണ നിലവിൽ പ്രിവ്യൂ ഘട്ടത്തിലാണ്. ഏറ്റവും പുതിയ ലഭ്യതയ്ക്കായി ഔദ്യോഗിക ഡോക്യുമെന്റേഷൻ പരിശോധിക്കുക.

ലഭ്യമാണെങ്കിൽ, Homebrew ഉപയോഗിച്ച് ഇൻസ്റ്റാൾ ചെയ്യുക:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS ഉപയോക്താക്കൾക്കുള്ള മറ്റൊരു മാർഗം:**
- Windows 11 VM ഉപയോഗിക്കുക (Parallels/UTM) കൂടാതെ Windows ഘട്ടങ്ങൾ പിന്തുടരുക
- ലഭ്യമെങ്കിൽ കണ്ടെയ്‌നർ വഴി പ്രവർത്തിപ്പിച്ച് കോൺഫിഗർ ചെയ്യുക `FOUNDRY_LOCAL_ENDPOINT`

### ഘട്ടം 2: ഇൻസ്റ്റാളേഷൻ പരിശോധിക്കുക (3 മിനിറ്റ്)

ഇൻസ്റ്റാളേഷനുശേഷം, നിങ്ങളുടെ ടെർമിനൽ പുനരാരംഭിച്ച് Foundry Local ശരിയായി പ്രവർത്തിക്കുന്നുണ്ടെന്ന് പരിശോധിക്കുക:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ടിൽ പതിപ്പ് വിവരങ്ങളും ലഭ്യമായ കമാൻഡുകളും കാണിക്കണം.

### ഘട്ടം 3: Python പരിസരം സജ്ജീകരിക്കുക (5 മിനിറ്റ്)

ഈ വർക്ക്‌ഷോപ്പിനായി പ്രത്യേക Python പരിസരം സൃഷ്ടിക്കുക:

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

### ഘട്ടം 4: നിങ്ങളുടെ ആദ്യ മോഡൽ പ്രവർത്തിപ്പിക്കുക (7 മിനിറ്റ്)

ഇപ്പോൾ നമ്മുടെ ആദ്യ AI മോഡൽ ലോക്കലായി പ്രവർത്തിപ്പിക്കാം!

#### Phi-4 Mini ഉപയോഗിച്ച് തുടങ്ങുക (ആദ്യമായി ഉപയോഗിക്കാൻ ശുപാർശ ചെയ്യുന്ന മോഡൽ)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> ഈ കമാൻഡ് മോഡൽ ഡൗൺലോഡ് ചെയ്യുകയും (ആദ്യ തവണ) Foundry Local സേവനം സ്വയമേവ ആരംഭിക്കുകയും ചെയ്യും.

#### എന്താണ് പ്രവർത്തിക്കുന്നതെന്ന് പരിശോധിക്കുക

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### മറ്റു മോഡലുകൾ പരീക്ഷിക്കുക

phi-4-mini പ്രവർത്തിക്കുന്നുവെന്ന് ഉറപ്പാക്കിയാൽ, മറ്റ് മോഡലുകൾ പരീക്ഷിക്കുക:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### ഘട്ടം 5: നിങ്ങളുടെ ആദ്യ ചാറ്റ് ആപ്ലിക്കേഷൻ നിർമ്മിക്കുക (10 മിനിറ്റ്)

ഇപ്പോൾ നാം ഇപ്പോൾ ആരംഭിച്ച മോഡലുകൾ ഉപയോഗിക്കുന്ന ഒരു Python ആപ്ലിക്കേഷൻ സൃഷ്ടിക്കാം.

#### ചാറ്റ് സ്ക്രിപ്റ്റ് സൃഷ്ടിക്കുക

പുതിയൊരു ഫയൽ സൃഷ്ടിച്ച് അതിന് ഈ പേര് നൽകുക `my_first_chat.py` (അല്ലെങ്കിൽ നൽകിയിരിക്കുന്ന ഉദാഹരണം ഉപയോഗിക്കുക):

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
> **ബന്ധപ്പെട്ട ഉദാഹരണങ്ങൾ**: കൂടുതൽ വിപുലമായ ഉപയോഗത്തിന്, ഇവ കാണുക:
>
> - **Python ഉദാഹരണം**: `Workshop/samples/session01/chat_bootstrap.py` - സ്ട്രീമിംഗ് പ്രതികരണങ്ങളും പിശക് കൈകാര്യം ചെയ്യലും ഉൾപ്പെടുന്നു
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - വിശദമായ വിശദീകരണങ്ങളോടുകൂടിയ ഇന്ററാക്ടീവ് പതിപ്പ്

#### നിങ്ങളുടെ ചാറ്റ് ആപ്ലിക്കേഷൻ പരിശോധിക്കുക

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

മറ്റൊരു മാർഗം: നൽകിയിരിക്കുന്ന ഉദാഹരണങ്ങൾ നേരിട്ട് ഉപയോഗിക്കുക

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

അല്ലെങ്കിൽ ഇന്ററാക്ടീവ് നോട്ട്ബുക്ക് പരിശോധിക്കുക
വർക്ക്‌ഷോപ്പ്/നോട്ട്ബുക്കുകൾ/session01_chat_bootstrap.ipynb ഫയൽ VS Code-ൽ തുറക്കുക

ഈ ഉദാഹരണ സംഭാഷണങ്ങൾ പരീക്ഷിക്കുക:

- "Microsoft Foundry Local എന്താണ്?"
- "AI മോഡലുകൾ ലോക്കലായി പ്രവർത്തിപ്പിക്കുന്നതിന്റെ 3 നേട്ടങ്ങൾ പട്ടികപ്പെടുത്തുക"
- "എഡ്ജ് AI മനസ്സിലാക്കാൻ എന്നെ സഹായിക്കുക"

## നിങ്ങൾ പൂർത്തിയാക്കിയത്

അഭിനന്ദനങ്ങൾ! നിങ്ങൾ വിജയകരമായി:

1. ✅ **Foundry Local ഇൻസ്റ്റാൾ ചെയ്തു** അത് പ്രവർത്തിക്കുന്നുണ്ടെന്ന് സ്ഥിരീകരിച്ചു
2. ✅ **നിങ്ങളുടെ ആദ്യ AI മോഡൽ ആരംഭിച്ചു** (qwen3-0.6b) ലോക്കലായി
3. ✅ **വ്യത്യസ്ത മോഡലുകൾ പരീക്ഷിച്ചു** കമാൻഡ് ലൈനിലൂടെ
4. ✅ **ഒരു ചാറ്റ് ആപ്ലിക്കേഷൻ നിർമ്മിച്ചു** അത് നിങ്ങളുടെ ലോക്കൽ AI-യുമായി ബന്ധിപ്പിച്ചു
5. ✅ **ലോക്കൽ AI ഇൻഫറൻസ് അനുഭവിച്ചു** ക്ലൗഡ് ആശ്രയമില്ലാതെ

## എന്താണ് സംഭവിച്ചതെന്ന് മനസ്സിലാക്കുക

### ലോക്കൽ AI ഇൻഫറൻസ്

- നിങ്ങളുടെ AI മോഡലുകൾ പൂർണമായും നിങ്ങളുടെ കമ്പ്യൂട്ടറിൽ പ്രവർത്തിക്കുന്നു
- ഡാറ്റയൊന്നും ക്ലൗഡിലേക്ക് അയയ്ക്കില്ല
- നിങ്ങളുടെ CPU ഉപയോഗിച്ച് പ്രതികരണങ്ങൾ ലോക്കലായി സൃഷ്ടിക്കുന്നു/GPU
- സ്വകാര്യതയും സുരക്ഷയും നിലനിർത്തുന്നു

### മോഡൽ മാനേജ്മെന്റ്

- `foundry run` മോഡലുകൾ ഡൗൺലോഡ് ചെയ്ത് ആരംഭിക്കുന്നു
- **Foundry Local SDK 2.5.0** മാനേജർ, ഐച്ഛിക വെബ് സേവനം, കാറ്റലോഗ് മോഡൽ എന്നിവ ആരംഭിക്കുന്നു
- ഭാവിയിലെ ഉപയോഗത്തിനായി മോഡലുകൾ ലോക്കലായി കാഷെ ചെയ്യുന്നു
- ഒന്നിലധികം മോഡലുകൾ ഡൗൺലോഡ് ചെയ്യാമെങ്കിലും സാധാരണയായി ഒരേസമയം ഒന്ന് മാത്രമേ പ്രവർത്തിക്കൂ
- സേവനം മോഡലിന്റെ ലൈഫ്‌സൈക്കിൾ സ്വയമേവ കൈകാര്യം ചെയ്യുന്നു

### SDK, CLI സമീപനങ്ങൾ

- **CLI സമീപനം**: ഇതുപയോഗിച്ച് മാനുവലായി മോഡലുകൾ കൈകാര്യം ചെയ്യുക `foundry run <model>`
- **SDK സമീപനം**: ഇത് ആരംഭിക്കുക `FoundryLocalManager` ഉപയോഗിച്ച് `Configuration`, തുടർന്ന് ഡൗൺലോഡ് ചെയ്യുക/കാറ്റലോഗ് മോഡൽ ലോഡ് ചെയ്യുക
- **ശുപാർശ**: ആപ്ലിക്കേഷനുകൾക്കായി SDK-യും പരിശോധനയ്ക്കും പര്യവേക്ഷണത്തിനും CLI-യും ഉപയോഗിക്കുക

## സാധാരണ കമാൻഡുകളുടെ അവലംബം

### അത്യാവശ്യ CLI കമാൻഡുകൾ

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

### മോഡൽ ശുപാർശകൾ

- **qwen3-0.6b**: CPU-യിൽ പ്രവർത്തിക്കാവുന്ന ചെറിയ തുടക്ക മോഡൽ
- **phi-4-mini**: കൂടുതൽ വലുപ്പമുള്ള, പൊതുവായ ആവശ്യങ്ങൾക്കുള്ള മോഡൽ
- **qwen2.5-0.5b**: ഏറ്റവും വേഗത്തിലുള്ള ഇൻഫറൻസ്, കുറഞ്ഞ മെമ്മറി ഉപയോഗം
- **gpt-oss-20b**: കൂടുതൽ ഗുണമേന്മയുള്ള പ്രതികരണങ്ങൾ; കൂടുതൽ വിഭവങ്ങൾ ആവശ്യമാണ്
- **qwen2.5-coder-0.5b**: പ്രോഗ്രാമിംഗിനും കോഡ് ജോലികൾക്കുമായി ഒപ്റ്റിമൈസ് ചെയ്തത്

## പ്രശ്നപരിഹാരം

### "Foundry കമാൻഡ് കണ്ടെത്താനായില്ല"

**പരിഹാരം:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "മോഡൽ ലോഡ് ചെയ്യുന്നതിൽ പരാജയപ്പെട്ടു"

**പരിഹാരം:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "localhost-ൽ കണക്ഷൻ നിരസിച്ചു"

**പരിഹാരം:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## അടുത്ത ഘട്ടങ്ങൾ

### ഉടൻ ചെയ്യേണ്ട അടുത്ത കാര്യങ്ങൾ

1. **പരീക്ഷിക്കുക** വ്യത്യസ്ത മോഡലുകളും പ്രോംപ്റ്റുകളും
2. **മാറ്റം വരുത്തുക** വ്യത്യസ്ത മോഡലുകൾ പരീക്ഷിക്കാൻ നിങ്ങളുടെ ചാറ്റ് ആപ്ലിക്കേഷനിൽ
3. **സൃഷ്ടിക്കുക** നിങ്ങളുടെ സ്വന്തം പ്രോംപ്റ്റുകൾ; പ്രതികരണങ്ങൾ പരിശോധിക്കുക
4. **പര്യവേക്ഷണം ചെയ്യുക** സെഷൻ 2: RAG ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കൽ

### വിപുലമായ പഠനപാത

1. **സെഷൻ 2**: RAG ഉപയോഗിച്ച് AI പരിഹാരങ്ങൾ നിർമ്മിക്കുക (റിട്രീവൽ-ഓഗ്മെന്റഡ് ജനറേഷൻ)
2. **സെഷൻ 3**: വ്യത്യസ്ത ഓപ്പൺ സോഴ്‌സ് മോഡലുകൾ താരതമ്യം ചെയ്യുക
3. **സെഷൻ 4**: ഏറ്റവും പുതിയ മോഡലുകളുമായി പ്രവർത്തിക്കുക
4. **സെഷൻ 5**: മൾട്ടി-ഏജന്റ് AI സംവിധാനങ്ങൾ നിർമ്മിക്കുക

## പരിസ്ഥിതി വേരിയബിളുകൾ (ഐച്ഛികം)

കൂടുതൽ വിപുലമായ ഉപയോഗത്തിനായി, ഈ പരിസ്ഥിതി വേരിയബിളുകൾ സജ്ജീകരിക്കാം:

| വേരിയബിൾ | ഉദ്ദേശ്യം | ഉദാഹരണം |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | ഉപയോഗിക്കേണ്ട ഡിഫോൾട്ട് മോഡൽ | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | എൻഡ്‌പോയിന്റ് URL അസാധുവാക്കുക | `http://localhost:<port>/v1` |

ഒരു `.env` ഫയൽ നിങ്ങളുടെ പ്രോജക്റ്റ് ഡയറക്ടറിയിൽ സൃഷ്ടിക്കുക:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

ഇത് മാറ്റിസ്ഥാപിക്കുക `<port>` ഇതുപയോഗിച്ച് കാണിക്കുന്ന പോർട്ടിന്റെ മൂല്യം `foundry server status`.

## കൂടുതൽ വിഭവങ്ങൾ

### ഡോക്യുമെന്റേഷൻ

- [Foundry Local Python SDK റഫറൻസ്](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local ഇൻസ്റ്റാളേഷൻ ഗൈഡ്](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [മോഡൽ കാറ്റലോഗ്](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### സാമ്പിൾ കോഡ്

- **Session01 Python സാമ്പിൾ**: `Workshop/samples/session01/chat_bootstrap.py` സ്ട്രീമിംഗോടുകൂടിയ സമ്പൂർണ ചാറ്റ് ആപ്പ്
- **Session01 നോട്ട്ബുക്ക്**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` ഇന്ററാക്ടീവ് ട്യൂട്ടോറിയൽ
- [Module08 സാമ്പിൾ 01](../Module08/samples/01/README.md) REST ചാറ്റ് ക്വിക്ക്‌സ്റ്റാർട്ട്
- [Module08 സാമ്പിൾ 02](../Module08/samples/02/README.md) OpenAI SDK ഇന്റഗ്രേഷൻ
- [Module08 സാമ്പിൾ 03](../Module08/samples/03/README.md) മോഡൽ കണ്ടെത്തലും ബെഞ്ച്മാർക്കിങ്ങും

### കമ്മ്യൂണിറ്റി

- [Foundry Local GitHub ചർച്ചകൾ](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI കമ്മ്യൂണിറ്റി](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**സെഷൻ ദൈർഘ്യം**: 30 മിനിറ്റ് പ്രായോഗിക പരിശീലനം + 15 മിനിറ്റ് ചോദ്യോത്തരങ്ങൾ
**പ്രയാസനില**: തുടക്കക്കാർ
**മുൻവ്യവസ്ഥകൾ**: Windows 11/macOS 11+, Python 3.11+, അഡ്മിൻ ആക്സസ്

## വർക്ക്‌ഷോപ്പ് ഉദാഹരണ സാഹചര്യം

### യഥാർത്ഥ ലോക പശ്ചാത്തലം

**സാഹചര്യം**: സെൻസിറ്റീവ് ജീവനക്കാരുടെ പ്രതികരണങ്ങൾ ബാഹ്യ സേവനങ്ങളിലേക്ക് ഡാറ്റ അയയ്ക്കാതെ പ്രോസസ്സ് ചെയ്യുന്നതിനായി, ഉപകരണത്തിൽ AI ഇൻഫറൻസ് നടത്തുന്നത് വിലയിരുത്തേണ്ടതുണ്ട് ഒരു എന്റർപ്രൈസ് IT ടീമിന്.

**നിങ്ങളുടെ ലക്ഷ്യം**: പൂർണമായ ഡാറ്റാ സ്വകാര്യത നിലനിർത്തിക്കൊണ്ട്, ലോക്കൽ AI മോഡലുകൾക്ക് ഒരു സെക്കൻഡിൽ താഴെയുള്ള ലേറ്റൻസിയിൽ ഗുണമേന്മയുള്ള പ്രതികരണങ്ങൾ നൽകാനാകുമെന്ന് തെളിയിക്കുക.

### പരിശോധനാ പ്രോംപ്റ്റുകൾ

നിങ്ങളുടെ സജ്ജീകരണം സാധൂകരിക്കാൻ ഈ പ്രോംപ്റ്റുകൾ ഉപയോഗിക്കുക:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### വിജയ മാനദണ്ഡങ്ങൾ

- ✅ എല്ലാ പ്രോംപ്റ്റുകൾക്കും 2 സെക്കൻഡിനുള്ളിൽ പ്രതികരണങ്ങൾ ലഭിക്കുന്നു
- ✅ ഡാറ്റയൊന്നും നിങ്ങളുടെ ലോക്കൽ മെഷീനിൽ നിന്ന് പുറത്തുപോകുന്നില്ല
- ✅ പ്രതികരണങ്ങൾ പ്രസക്തവും സഹായകരവുമാണ്
- ✅ നിങ്ങളുടെ ചാറ്റ് ആപ്ലിക്കേഷൻ സുഗമമായി പ്രവർത്തിക്കുന്നു

ഈ സാധൂകരണം, സെഷനുകൾ 2–6-ലെ വിപുലമായ വർക്ക്‌ഷോപ്പുകൾക്കായി നിങ്ങളുടെ Foundry Local സജ്ജീകരണം തയ്യാറാണെന്ന് ഉറപ്പാക്കുന്നു.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->