# ಅಧಿವೇಶನ 1: Foundry Local ಪ್ರಾರಂಭಿಸುವುದು

## ಸಾರಾಂಶ

Microsoft Foundry Local ಬಳಸಿ ನಿಮ್ಮ ಮೊದಲ AI ಮಾದರಿಗಳನ್ನು ಸ್ಥಾಪಿಸುವುದು, ಕಾನ್ಫಿಗರ್ ಮಾಡುವುದು ಮತ್ತು ರನ್ ಮಾಡುವುದನ್ನು ಕಲಿಯಿರಿ. ಈ ಪ್ರಾಯೋಗಿಕ ಅಧಿವೇಶನವು ಸ್ಥಳೀಯ ಇನ್‌ಫರೆನ್ಸ್‌ನ ಹಂತ-ಹಂತದ ಪರಿಚಯವನ್ನು ಒದಗಿಸುತ್ತದೆ. ಸ್ಥಾಪನೆಯಿಂದ ಹಿಡಿದು Phi-4, Qwen ಮತ್ತು DeepSeek ಮಾದರಿಗಳನ್ನು ಬಳಸಿಕೊಂಡು ನಿಮ್ಮ ಮೊದಲ ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸುವವರೆಗೆ ಇದು ಒಳಗೊಂಡಿದೆ.

**ಬಿಡುಗಡೆ ಸ್ಥಿತಿ:** Foundry Local GA ಉತ್ಪನ್ನವಾಗಿದೆ, ಆದರೆ ಪ್ರಸ್ತುತ Python SDK
ಪ್ಯಾಕೇಜ್ PyPIಯಲ್ಲಿ Alpha ಎಂದು ವರ್ಗೀಕರಿಸಲಾಗಿದೆ ಮತ್ತು CLI Preview ಹಂತದಲ್ಲಿದೆ. ಈ ಕಾರ್ಯಾಗಾರವು ತನ್ನ ಉದಾಹರಣೆಗಳಿಗಾಗಿ ಪ್ರಸ್ತುತ SDK ಪ್ಯಾಕೇಜ್
ಅನ್ನು ಬಳಸುತ್ತದೆ; ಉತ್ಪಾದನೆಯಲ್ಲಿ ಈ ಇಂಟರ್‌ಫೇಸ್‌ಗಳನ್ನು ಬಳಸುವ ಮೊದಲು [ಪ್ಯಾಕೇಜ್ ಸ್ಥಿತಿ](https://pypi.org/project/foundry-local-sdk/)
ಮತ್ತು [CLI ಜೀವನಚಕ್ರ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
ವನ್ನು ಪರಿಶೀಲಿಸಿ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ಅಧಿವೇಶನದ ಅಂತ್ಯದ ವೇಳೆಗೆ, ನೀವು:

- **ಸ್ಥಾಪಿಸಿ ಮತ್ತು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ**: ಸರಿಯಾದ ಸ್ಥಾಪನಾ ಪರಿಶೀಲನೆಯೊಂದಿಗೆ Foundry Local ಅನ್ನು ಸಿದ್ಧಪಡಿಸಿ
- **CLI ಕಾರ್ಯಾಚರಣೆಗಳಲ್ಲಿ ಪರಿಣತಿ ಗಳಿಸಿ**: ಮಾದರಿ ನಿರ್ವಹಣೆ ಮತ್ತು ನಿಯೋಜನೆಗಾಗಿ Foundry Local CLI ಬಳಸಿ
- **ನಿಮ್ಮ ಮೊದಲ ಮಾದರಿಯನ್ನು ರನ್ ಮಾಡಿ**: ಸ್ಥಳೀಯ AI ಮಾದರಿಯನ್ನು ಯಶಸ್ವಿಯಾಗಿ ನಿಯೋಜಿಸಿ ಅದರೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಿ
- **ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸಿ**: Foundry Local Python SDK ಬಳಸಿ ಮೂಲಭೂತ ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್ ರಚಿಸಿ
- **ಸ್ಥಳೀಯ AIಯನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ**: ಸ್ಥಳೀಯ ಇನ್‌ಫರೆನ್ಸ್ ಮತ್ತು ಮಾದರಿ ನಿರ್ವಹಣೆಯ ಮೂಲತತ್ವಗಳನ್ನು ಗ್ರಹಿಸಿ

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

### ಸಿಸ್ಟಮ್ ಅವಶ್ಯಕತೆಗಳು

- **Windows**: Windows 11 (22H2 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ) ಅಥವಾ **macOS**: macOS 11+ (ಸೀಮಿತ ಬೆಂಬಲ)
- **RAM**: ಕನಿಷ್ಠ 8GB, 16GB+ ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ
- **ಸಂಗ್ರಹಣೆ**: ಮಾದರಿಗಳಿಗಾಗಿ 10GB+ ಖಾಲಿ ಸ್ಥಳ
- **Python**: 3.11 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಸ್ಥಾಪಿತವಾಗಿರಬೇಕು
- **ನಿರ್ವಾಹಕ ಪ್ರವೇಶ**: ಸ್ಥಾಪನೆಗಾಗಿ ನಿರ್ವಾಹಕರ ಸವಲತ್ತುಗಳು

### ಅಭಿವೃದ್ಧಿ ಪರಿಸರ

- Python ವಿಸ್ತರಣೆಯೊಂದಿಗೆ Visual Studio Code (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)
- ಆಜ್ಞಾ ಸಾಲಿನ ಪ್ರವೇಶ (Windowsನಲ್ಲಿ PowerShell, macOSನಲ್ಲಿ Terminal)
- ರೆಪೊಸಿಟರಿಗಳನ್ನು ಕ್ಲೋನ್ ಮಾಡಲು Git (ಐಚ್ಛಿಕ)

## ಕಾರ್ಯಾಗಾರದ ಹಂತಗಳು (30 ನಿಮಿಷಗಳು)

### ಹಂತ 1: Foundry Local ಸ್ಥಾಪಿಸಿ (5 ನಿಮಿಷಗಳು)

#### Windows ಸ್ಥಾಪನೆ

Windows ಪ್ಯಾಕೇಜ್ ಮ್ಯಾನೇಜರ್ ಬಳಸಿ Foundry Local ಸ್ಥಾಪಿಸಿ:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

ಪರ್ಯಾಯ: ಇದರಿಂದ ನೇರವಾಗಿ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS ಸ್ಥಾಪನೆ (ಸೀಮಿತ ಬೆಂಬಲ)

> [!NOTE]
> macOS ಬೆಂಬಲವು ಪ್ರಸ್ತುತ ಪೂರ್ವವೀಕ್ಷಣೆಯಲ್ಲಿದೆ. ಇತ್ತೀಚಿನ ಲಭ್ಯತೆಗಾಗಿ ಅಧಿಕೃತ ದಸ್ತಾವೇಜನ್ನು ಪರಿಶೀಲಿಸಿ.

ಲಭ್ಯವಿದ್ದರೆ, Homebrew ಬಳಸಿ ಸ್ಥಾಪಿಸಿ:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS ಬಳಕೆದಾರರಿಗೆ ಪರ್ಯಾಯ:**
- Windows 11 VM ಬಳಸಿ (Parallels/UTM) ಮತ್ತು Windows ಹಂತಗಳನ್ನು ಅನುಸರಿಸಿ
- ಲಭ್ಯವಿದ್ದರೆ ಕಂಟೇನರ್ ಮೂಲಕ ರನ್ ಮಾಡಿ ಮತ್ತು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ `FOUNDRY_LOCAL_ENDPOINT`

### ಹಂತ 2: ಸ್ಥಾಪನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ (3 ನಿಮಿಷಗಳು)

ಸ್ಥಾಪನೆಯ ನಂತರ, ನಿಮ್ಮ ಟರ್ಮಿನಲ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ ಮತ್ತು Foundry Local ಸರಿಯಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ ಆವೃತ್ತಿಯ ಮಾಹಿತಿ ಮತ್ತು ಲಭ್ಯವಿರುವ ಆಜ್ಞೆಗಳು ಕಾಣಬೇಕು.

### ಹಂತ 3: Python ಪರಿಸರವನ್ನು ಸಿದ್ಧಪಡಿಸಿ (5 ನಿಮಿಷಗಳು)

ಈ ಕಾರ್ಯಾಗಾರಕ್ಕಾಗಿ ಮೀಸಲಾದ Python ಪರಿಸರವನ್ನು ರಚಿಸಿ:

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

### ಹಂತ 4: ನಿಮ್ಮ ಮೊದಲ ಮಾದರಿಯನ್ನು ರನ್ ಮಾಡಿ (7 ನಿಮಿಷಗಳು)

ಈಗ ನಮ್ಮ ಮೊದಲ AI ಮಾದರಿಯನ್ನು ಸ್ಥಳೀಯವಾಗಿ ರನ್ ಮಾಡೋಣ!

#### Phi-4 Miniಯಿಂದ ಪ್ರಾರಂಭಿಸಿ (ಮೊದಲ ಮಾದರಿಯಾಗಿ ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> ಈ ಆಜ್ಞೆಯು ಮಾದರಿಯನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ (ಮೊದಲ ಬಾರಿ) ಮತ್ತು Foundry Local ಸೇವೆಯನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪ್ರಾರಂಭಿಸುತ್ತದೆ.

#### ಏನು ಚಾಲನೆಯಲ್ಲಿದೆ ಎಂದು ಪರಿಶೀಲಿಸಿ

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### ಬೇರೆ ಮಾದರಿಗಳನ್ನು ಪ್ರಯತ್ನಿಸಿ

phi-4-mini ಕಾರ್ಯನಿರ್ವಹಿಸಿದ ನಂತರ, ಇತರ ಮಾದರಿಗಳೊಂದಿಗೆ ಪ್ರಯೋಗಿಸಿ:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### ಹಂತ 5: ನಿಮ್ಮ ಮೊದಲ ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸಿ (10 ನಿಮಿಷಗಳು)

ನಾವು ಈಗಷ್ಟೇ ಪ್ರಾರಂಭಿಸಿದ ಮಾದರಿಗಳನ್ನು ಬಳಸುವ Python ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ರಚಿಸೋಣ.

#### ಚಾಟ್ ಸ್ಕ್ರಿಪ್ಟ್ ರಚಿಸಿ

ಎಂಬ ಹೆಸರಿನ ಹೊಸ ಫೈಲ್ ರಚಿಸಿ `my_first_chat.py` (ಅಥವಾ ಒದಗಿಸಿರುವ ಮಾದರಿಯನ್ನು ಬಳಸಿ):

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
> **ಸಂಬಂಧಿತ ಉದಾಹರಣೆಗಳು**: ಹೆಚ್ಚು ಸುಧಾರಿತ ಬಳಕೆಗೆ, ಇವುಗಳನ್ನು ನೋಡಿ:
>
> - **Python ಮಾದರಿ**: `Workshop/samples/session01/chat_bootstrap.py` - ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರತಿಕ್ರಿಯೆಗಳು ಮತ್ತು ದೋಷ ನಿರ್ವಹಣೆ ಒಳಗೊಂಡಿದೆ
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - ವಿವರವಾದ ವಿವರಣೆಗಳಿರುವ ಸಂವಾದಾತ್ಮಕ ಆವೃತ್ತಿ

#### ನಿಮ್ಮ ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್ ಪರೀಕ್ಷಿಸಿ

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

ಪರ್ಯಾಯ: ಒದಗಿಸಿರುವ ಮಾದರಿಗಳನ್ನು ನೇರವಾಗಿ ಬಳಸಿ

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

ಅಥವಾ ಸಂವಾದಾತ್ಮಕ ನೋಟ್‌ಬುಕ್ ಅನ್ನು ಅನ್ವೇಷಿಸಿ
ಕಾರ್ಯಾಗಾರದ/ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು/session01_chat_bootstrap.ipynb ಅನ್ನು VS Codeನಲ್ಲಿ ತೆರೆಯಿರಿ

ಈ ಉದಾಹರಣೆಯ ಸಂಭಾಷಣೆಗಳನ್ನು ಪ್ರಯತ್ನಿಸಿ:

- "Microsoft Foundry Local ಎಂದರೇನು?"
- "AI ಮಾದರಿಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ರನ್ ಮಾಡುವ 3 ಪ್ರಯೋಜನಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ"
- "ಎಡ್ಜ್ AIಯನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು ನನಗೆ ಸಹಾಯ ಮಾಡಿ"

## ನೀವು ಸಾಧಿಸಿರುವುದು

ಅಭಿನಂದನೆಗಳು! ನೀವು ಯಶಸ್ವಿಯಾಗಿ:

1. ✅ **Foundry Local ಸ್ಥಾಪಿಸಿದ್ದೀರಿ** ಮತ್ತು ಅದು ಸರಿಯಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆಯೆಂದು ಪರಿಶೀಲಿಸಿದ್ದೀರಿ
2. ✅ **ನಿಮ್ಮ ಮೊದಲ AI ಮಾದರಿಯನ್ನು ಪ್ರಾರಂಭಿಸಿದ್ದೀರಿ** (qwen3-0.6b) ಸ್ಥಳೀಯವಾಗಿ
3. ✅ **ವಿವಿಧ ಮಾದರಿಗಳನ್ನು ಪರೀಕ್ಷಿಸಿದ್ದೀರಿ** ಆಜ್ಞಾ ಸಾಲಿನ ಮೂಲಕ
4. ✅ **ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸಿದ್ದೀರಿ** ಅದು ನಿಮ್ಮ ಸ್ಥಳೀಯ AIಗೆ ಸಂಪರ್ಕಿಸುತ್ತದೆ
5. ✅ **ಸ್ಥಳೀಯ AI ಇನ್‌ಫರೆನ್ಸ್ ಅನುಭವಿಸಿದ್ದೀರಿ** ಕ್ಲೌಡ್ ಅವಲಂಬನೆಗಳಿಲ್ಲದೆ

## ಏನಾಯಿತು ಎಂಬುದನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು

### ಸ್ಥಳೀಯ AI ಇನ್‌ಫರೆನ್ಸ್

- ನಿಮ್ಮ AI ಮಾದರಿಗಳು ಸಂಪೂರ್ಣವಾಗಿ ನಿಮ್ಮ ಕಂಪ್ಯೂಟರ್‌ನಲ್ಲೇ ರನ್ ಆಗುತ್ತವೆ
- ಯಾವುದೇ ಡೇಟಾವನ್ನು ಕ್ಲೌಡ್‌ಗೆ ಕಳುಹಿಸುವುದಿಲ್ಲ
- ನಿಮ್ಮ CPU ಬಳಸಿ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿಯೇ ರಚಿಸಲಾಗುತ್ತದೆ/GPU
- ಗೌಪ್ಯತೆ ಮತ್ತು ಭದ್ರತೆಯನ್ನು ಕಾಪಾಡಲಾಗುತ್ತದೆ

### ಮಾದರಿ ನಿರ್ವಹಣೆ

- `foundry run` ಮಾದರಿಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ ಪ್ರಾರಂಭಿಸುತ್ತದೆ
- **Foundry Local SDK 2.5.0** ಮ್ಯಾನೇಜರ್, ಐಚ್ಛಿಕ ವೆಬ್ ಸೇವೆ ಮತ್ತು ಕ್ಯಾಟಲಾಗ್ ಮಾದರಿಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ
- ಭವಿಷ್ಯದ ಬಳಕೆಗಾಗಿ ಮಾದರಿಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಕ್ಯಾಶ್ ಮಾಡಲಾಗುತ್ತದೆ
- ಹಲವು ಮಾದರಿಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಬಹುದು, ಆದರೆ ಸಾಮಾನ್ಯವಾಗಿ ಒಂದೇ ಸಮಯದಲ್ಲಿ ಒಂದನ್ನು ಮಾತ್ರ ರನ್ ಮಾಡಲಾಗುತ್ತದೆ
- ಸೇವೆಯು ಮಾದರಿಯ ಜೀವನಚಕ್ರವನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ನಿರ್ವಹಿಸುತ್ತದೆ

### SDK ಮತ್ತು CLI ವಿಧಾನಗಳು

- **CLI ವಿಧಾನ**: ಇದರೊಂದಿಗೆ ಕೈಯಾರೆ ಮಾದರಿ ನಿರ್ವಹಣೆ `foundry run <model>`
- **SDK ವಿಧಾನ**: ಇದನ್ನು ಪ್ರಾರಂಭಿಸಿ `FoundryLocalManager` ಇದರೊಂದಿಗೆ `Configuration`, ನಂತರ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ/ಕ್ಯಾಟಲಾಗ್ ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡಿ
- **ಶಿಫಾರಸು**: ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗಾಗಿ SDK ಬಳಸಿ, ಪರೀಕ್ಷೆ ಮತ್ತು ಅನ್ವೇಷಣೆಗಾಗಿ CLI ಬಳಸಿ

## ಸಾಮಾನ್ಯ ಆಜ್ಞೆಗಳ ಉಲ್ಲೇಖ

### ಅತ್ಯಗತ್ಯ CLI ಆಜ್ಞೆಗಳು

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

### ಮಾದರಿ ಶಿಫಾರಸುಗಳು

- **qwen3-0.6b**: CPUಯಲ್ಲಿ ರನ್ ಮಾಡಬಹುದಾದ, ಆರಂಭಿಕರಿಗಾಗಿ ಸೂಕ್ತವಾದ ಸಣ್ಣ ಮಾದರಿ
- **phi-4-mini**: ಹೆಚ್ಚು ದೊಡ್ಡದಾದ ಸಾಮಾನ್ಯ ಉದ್ದೇಶದ ಮಾದರಿ
- **qwen2.5-0.5b**: ಅತಿ ವೇಗದ ಇನ್‌ಫರೆನ್ಸ್, ಕನಿಷ್ಠ ಮೆಮೊರಿ ಬಳಕೆ
- **gpt-oss-20b**: ಉತ್ತಮ ಗುಣಮಟ್ಟದ ಪ್ರತಿಕ್ರಿಯೆಗಳು, ಹೆಚ್ಚಿನ ಸಂಪನ್ಮೂಲಗಳ ಅಗತ್ಯವಿದೆ
- **qwen2.5-coder-0.5b**: ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಮತ್ತು ಕೋಡ್ ಕಾರ್ಯಗಳಿಗಾಗಿ ಆಪ್ಟಿಮೈಸ್ ಮಾಡಲಾಗಿದೆ

## ದೋಷನಿವಾರಣೆ

### "Foundry ಆಜ್ಞೆ ಕಂಡುಬಂದಿಲ್ಲ"

**ಪರಿಹಾರ:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡಲು ವಿಫಲವಾಗಿದೆ"

**ಪರಿಹಾರ:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "localhostನಲ್ಲಿ ಸಂಪರ್ಕ ನಿರಾಕರಿಸಲಾಗಿದೆ"

**ಪರಿಹಾರ:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## ಮುಂದಿನ ಹಂತಗಳು

### ತಕ್ಷಣದ ಮುಂದಿನ ಕ್ರಮಗಳು

1. **ಪ್ರಯೋಗಿಸಿ** ವಿಭಿನ್ನ ಮಾದರಿಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳೊಂದಿಗೆ
2. **ಮಾರ್ಪಡಿಸಿ** ವಿಭಿನ್ನ ಮಾದರಿಗಳನ್ನು ಪ್ರಯತ್ನಿಸಲು ನಿಮ್ಮ ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು
3. **ರಚಿಸಿ** ನಿಮ್ಮದೇ ಆದ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ
4. **ಅನ್ವೇಷಿಸಿ** ಅಧಿವೇಶನ 2: RAG ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು

### ಸುಧಾರಿತ ಕಲಿಕೆಯ ಮಾರ್ಗ

1. **ಅಧಿವೇಶನ 2**: RAG ಬಳಸಿ AI ಪರಿಹಾರಗಳನ್ನು ನಿರ್ಮಿಸಿ (ಪುನಃಪಡೆಯುವಿಕೆ-ವರ್ಧಿತ ಉತ್ಪಾದನೆ)
2. **ಅಧಿವೇಶನ 3**: ವಿಭಿನ್ನ ಮುಕ್ತ-ಮೂಲ ಮಾದರಿಗಳನ್ನು ಹೋಲಿಸಿ
3. **ಅಧಿವೇಶನ 4**: ಅತ್ಯಾಧುನಿಕ ಮಾದರಿಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡಿ
4. **ಅಧಿವೇಶನ 5**: ಬಹು-ಏಜೆಂಟ್ AI ವ್ಯವಸ್ಥೆಗಳನ್ನು ನಿರ್ಮಿಸಿ

## ಪರಿಸರ ಚರಗಳು (ಐಚ್ಛಿಕ)

ಹೆಚ್ಚು ಸುಧಾರಿತ ಬಳಕೆಗಾಗಿ, ನೀವು ಈ ಪರಿಸರ ಚರಗಳನ್ನು ಹೊಂದಿಸಬಹುದು:

| ಚರ | ಉದ್ದೇಶ | ಉದಾಹರಣೆ |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | ಬಳಸಬೇಕಾದ ಡೀಫಾಲ್ಟ್ ಮಾದರಿ | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | ಎಂಡ್‌ಪಾಯಿಂಟ್ URL ಅನ್ನು ಅತಿಕ್ರಮಿಸಿ | `http://localhost:<port>/v1` |

ರಚಿಸಿ `.env` ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಫೈಲ್:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

ಬದಲಾಯಿಸಿ `<port>` ಇದರ ಮೂಲಕ ತೋರಿಸಿರುವ ಪೋರ್ಟ್‌ನೊಂದಿಗೆ `foundry server status`.

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

### ದಸ್ತಾವೇಜು

- [Foundry Local Python SDK ಉಲ್ಲೇಖ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local ಸ್ಥಾಪನಾ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### ಮಾದರಿ ಕೋಡ್

- **Session01 Python ಮಾದರಿ**: `Workshop/samples/session01/chat_bootstrap.py` - ಸ್ಟ್ರೀಮಿಂಗ್ ಹೊಂದಿರುವ ಸಂಪೂರ್ಣ ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್
- **Session01 Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - ಸಂವಾದಾತ್ಮಕ ಟ್ಯುಟೋರಿಯಲ್
- [Module08 ಮಾದರಿ 01](../Module08/samples/01/README.md) - REST ಚಾಟ್ ತ್ವರಿತ ಪ್ರಾರಂಭ
- [Module08 ಮಾದರಿ 02](../Module08/samples/02/README.md) - OpenAI SDK ಏಕೀಕರಣ
- [Module08 ಮಾದರಿ 03](../Module08/samples/03/README.md) - ಮಾದರಿ ಅನ್ವೇಷಣೆ ಮತ್ತು ಬೆಂಚ್‌ಮಾರ್ಕಿಂಗ್

### ಸಮುದಾಯ

- [Foundry Local GitHub ಚರ್ಚೆಗಳು](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI ಸಮುದಾಯ](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**ಅಧಿವೇಶನದ ಅವಧಿ**: 30 ನಿಮಿಷಗಳ ಪ್ರಾಯೋಗಿಕ ಅಭ್ಯಾಸ + 15 ನಿಮಿಷಗಳ ಪ್ರಶ್ನೋತ್ತರ
**ಕಷ್ಟದ ಮಟ್ಟ**: ಆರಂಭಿಕ
**ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು**: Windows 11/macOS 11+, Python 3.11+, ನಿರ್ವಾಹಕ ಪ್ರವೇಶ

## ಕಾರ್ಯಾಗಾರದ ಉದಾಹರಣೆ ಸನ್ನಿವೇಶ

### ನೈಜ ಜಗತ್ತಿನ ಸಂದರ್ಭ

**ಸನ್ನಿವೇಶ**: ಸೂಕ್ಷ್ಮ ಉದ್ಯೋಗಿ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಬಾಹ್ಯ ಸೇವೆಗಳಿಗೆ ಡೇಟಾ ಕಳುಹಿಸದೆ ಸಂಸ್ಕರಿಸಲು, ಸಾಧನದಲ್ಲಿಯೇ AI ಇನ್‌ಫರೆನ್ಸ್ ಅನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡಬೇಕಾದ ಅಗತ್ಯ ಒಂದು ಎಂಟರ್‌ಪ್ರೈಸ್ IT ತಂಡಕ್ಕಿದೆ.

**ನಿಮ್ಮ ಗುರಿ**: ಸಂಪೂರ್ಣ ಡೇಟಾ ಗೌಪ್ಯತೆಯನ್ನು ಕಾಯ್ದುಕೊಳ್ಳುತ್ತಾ, ಸ್ಥಳೀಯ AI ಮಾದರಿಗಳು ಒಂದು ಸೆಕೆಂಡಿಗಿಂತ ಕಡಿಮೆ ವಿಳಂಬದಲ್ಲಿ ಗುಣಮಟ್ಟದ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಒದಗಿಸಬಲ್ಲವು ಎಂದು ಪ್ರದರ್ಶಿಸಿ.

### ಪರೀಕ್ಷಾ ಪ್ರಾಂಪ್ಟ್‌ಗಳು

ನಿಮ್ಮ ಸೆಟಪ್ ಅನ್ನು ದೃಢೀಕರಿಸಲು ಈ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬಳಸಿ:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು

- ✅ ಎಲ್ಲಾ ಪ್ರಾಂಪ್ಟ್‌ಗಳಿಗೆ 2 ಸೆಕೆಂಡುಗಳೊಳಗೆ ಪ್ರತಿಕ್ರಿಯೆ ದೊರೆಯುತ್ತದೆ
- ✅ ಯಾವುದೇ ಡೇಟಾ ನಿಮ್ಮ ಸ್ಥಳೀಯ ಯಂತ್ರದಿಂದ ಹೊರಹೋಗುವುದಿಲ್ಲ
- ✅ ಪ್ರತಿಕ್ರಿಯೆಗಳು ಸಂಬಂಧಿತವೂ ಸಹಾಯಕವೂ ಆಗಿವೆ
- ✅ ನಿಮ್ಮ ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್ ಸರಾಗವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ

ಈ ದೃಢೀಕರಣವು ಅಧಿವೇಶನಗಳು 2–6ರ ಮುಂದುವರಿದ ಕಾರ್ಯಾಗಾರಗಳಿಗೆ ನಿಮ್ಮ Foundry Local ಸೆಟಪ್ ಸಿದ್ಧವಾಗಿದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸುತ್ತದೆ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->