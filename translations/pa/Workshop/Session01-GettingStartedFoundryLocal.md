# ਸੈਸ਼ਨ 1: Foundry Local ਨਾਲ ਸ਼ੁਰੂਆਤ

## ਸੰਖੇਪ

Microsoft Foundry Local ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਆਪਣੇ ਪਹਿਲੇ AI ਮਾਡਲਾਂ ਨੂੰ ਇੰਸਟਾਲ ਕਰਨਾ, ਸੰਰਚਿਤ ਕਰਨਾ ਅਤੇ ਚਲਾਉਣਾ ਸਿੱਖੋ। ਇਹ ਵਿਹਾਰਕ ਸੈਸ਼ਨ ਸਥਾਨਕ ਇਨਫਰੈਂਸ ਦੀ ਕਦਮ-ਦਰ-ਕਦਮ ਜਾਣ-ਪਛਾਣ ਕਰਵਾਉਂਦਾ ਹੈ—ਇੰਸਟਾਲੇਸ਼ਨ ਤੋਂ ਲੈ ਕੇ Phi-4, Qwen ਅਤੇ DeepSeek ਵਰਗੇ ਮਾਡਲਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਆਪਣੀ ਪਹਿਲੀ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਉਣ ਤੱਕ।

**ਰਿਲੀਜ਼ ਸਥਿਤੀ:** Foundry Local ਇੱਕ GA ਉਤਪਾਦ ਹੈ, ਪਰ ਮੌਜੂਦਾ Python SDK
ਪੈਕੇਜ PyPI 'ਤੇ Alpha ਵਜੋਂ ਵਰਗੀਕ੍ਰਿਤ ਹੈ ਅਤੇ CLI Preview ਹੈ। ਇਹ ਵਰਕਸ਼ਾਪ
ਆਪਣੇ ਨਮੂਨਿਆਂ ਲਈ ਮੌਜੂਦਾ SDK ਪੈਕੇਜ ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ; ਉਤਪਾਦਨ ਵਿੱਚ ਇਨ੍ਹਾਂ ਇੰਟਰਫੇਸਾਂ ਦੀ ਵਰਤੋਂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ [ਪੈਕੇਜ ਦੀ ਸਥਿਤੀ](https://pypi.org/project/foundry-local-sdk/)
ਅਤੇ [CLI ਜੀਵਨ-ਚੱਕਰ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
ਦੀ ਜਾਂਚ ਕਰੋ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਸੈਸ਼ਨ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ:

- **ਇੰਸਟਾਲ ਅਤੇ ਸੰਰਚਿਤ ਕਰੋ**: ਇੰਸਟਾਲੇਸ਼ਨ ਦੀ ਢੁੱਕਵੀਂ ਪੁਸ਼ਟੀ ਕਰਦੇ ਹੋਏ Foundry Local ਸੈਟ ਅੱਪ ਕਰੋ
- **CLI ਕਾਰਵਾਈਆਂ ਵਿੱਚ ਨਿਪੁੰਨ ਬਣੋ**: ਮਾਡਲਾਂ ਦੇ ਪ੍ਰਬੰਧਨ ਅਤੇ ਤੈਨਾਤੀ ਲਈ Foundry Local CLI ਵਰਤੋ
- **ਆਪਣਾ ਪਹਿਲਾ ਮਾਡਲ ਚਲਾਓ**: ਸਥਾਨਕ AI ਮਾਡਲ ਨੂੰ ਸਫਲਤਾਪੂਰਵਕ ਤੈਨਾਤ ਕਰੋ ਅਤੇ ਉਸ ਨਾਲ ਸੰਵਾਦ ਕਰੋ
- **ਚੈਟ ਐਪ ਬਣਾਓ**: Foundry Local Python SDK ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇੱਕ ਮੁੱਢਲੀ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਓ
- **ਸਥਾਨਕ AI ਨੂੰ ਸਮਝੋ**: ਸਥਾਨਕ ਇਨਫਰੈਂਸ ਅਤੇ ਮਾਡਲ ਪ੍ਰਬੰਧਨ ਦੇ ਬੁਨਿਆਦੀ ਸਿਧਾਂਤ ਸਮਝੋ

## ਪੂਰਵ-ਲੋੜਾਂ

### ਸਿਸਟਮ ਦੀਆਂ ਲੋੜਾਂ

- **Windows**: Windows 11 (22H2 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ) ਜਾਂ **macOS**: macOS 11+ (ਸੀਮਿਤ ਸਹਾਇਤਾ)
- **RAM**: ਘੱਟੋ-ਘੱਟ 8GB, 16GB+ ਦੀ ਸਿਫ਼ਾਰਸ਼
- **ਸਟੋਰੇਜ**: ਮਾਡਲਾਂ ਲਈ 10GB+ ਖਾਲੀ ਥਾਂ
- **Python**: 3.11 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ ਇੰਸਟਾਲ ਹੋਵੇ
- **ਪ੍ਰਸ਼ਾਸਕ ਪਹੁੰਚ**: ਇੰਸਟਾਲੇਸ਼ਨ ਲਈ ਪ੍ਰਸ਼ਾਸਕ ਦੇ ਵਿਸ਼ੇਸ਼ ਅਧਿਕਾਰ

### ਵਿਕਾਸ ਵਾਤਾਵਰਣ

- Python ਐਕਸਟੈਂਸ਼ਨ ਸਮੇਤ Visual Studio Code (ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ)
- ਕਮਾਂਡ ਲਾਈਨ ਪਹੁੰਚ (Windows 'ਤੇ PowerShell, macOS 'ਤੇ Terminal)
- ਰਿਪੋਜ਼ਟਰੀਆਂ ਕਲੋਨ ਕਰਨ ਲਈ Git (ਵਿਕਲਪਿਕ)

## ਵਰਕਸ਼ਾਪ ਦੀ ਰੂਪਰੇਖਾ (30 ਮਿੰਟ)

### ਕਦਮ 1: Foundry Local ਇੰਸਟਾਲ ਕਰੋ (5 ਮਿੰਟ)

#### Windows ਇੰਸਟਾਲੇਸ਼ਨ

Windows ਪੈਕੇਜ ਮੈਨੇਜਰ ਦੀ ਵਰਤੋਂ ਕਰਕੇ Foundry Local ਇੰਸਟਾਲ ਕਰੋ:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

ਵਿਕਲਪ: ਇੱਥੋਂ ਸਿੱਧਾ ਡਾਊਨਲੋਡ ਕਰੋ [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS ਇੰਸਟਾਲੇਸ਼ਨ (ਸੀਮਿਤ ਸਹਾਇਤਾ)

> [!NOTE]
> macOS ਲਈ ਸਹਾਇਤਾ ਇਸ ਵੇਲੇ ਪ੍ਰੀਵਿਊ ਵਿੱਚ ਹੈ। ਨਵੀਨਤਮ ਉਪਲਬਧਤਾ ਲਈ ਅਧਿਕਾਰਤ ਦਸਤਾਵੇਜ਼ ਵੇਖੋ।

ਜੇ ਉਪਲਬਧ ਹੋਵੇ, ਤਾਂ Homebrew ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇੰਸਟਾਲ ਕਰੋ:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS ਵਰਤੋਂਕਾਰਾਂ ਲਈ ਵਿਕਲਪ:**
- Windows 11 VM ਵਰਤੋ (Parallels/UTM) ਅਤੇ Windows ਵਾਲੇ ਕਦਮ ਅਪਣਾਓ
- ਜੇ ਉਪਲਬਧ ਹੋਵੇ ਤਾਂ ਕੰਟੇਨਰ ਰਾਹੀਂ ਚਲਾਓ ਅਤੇ ਸੰਰਚਿਤ ਕਰੋ `FOUNDRY_LOCAL_ENDPOINT`

### ਕਦਮ 2: ਇੰਸਟਾਲੇਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ (3 ਮਿੰਟ)

ਇੰਸਟਾਲੇਸ਼ਨ ਤੋਂ ਬਾਅਦ, ਆਪਣਾ ਟਰਮੀਨਲ ਮੁੜ ਚਾਲੂ ਕਰੋ ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ Foundry Local ਠੀਕ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰ ਰਿਹਾ ਹੈ:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

ਉਮੀਦ ਕੀਤੇ ਆਉਟਪੁੱਟ ਵਿੱਚ ਸੰਸਕਰਣ ਦੀ ਜਾਣਕਾਰੀ ਅਤੇ ਉਪਲਬਧ ਕਮਾਂਡਾਂ ਦਿਖਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ।

### ਕਦਮ 3: Python ਵਾਤਾਵਰਣ ਸੈਟ ਅੱਪ ਕਰੋ (5 ਮਿੰਟ)

ਇਸ ਵਰਕਸ਼ਾਪ ਲਈ ਇੱਕ ਸਮਰਪਿਤ Python ਵਾਤਾਵਰਣ ਬਣਾਓ:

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

### ਕਦਮ 4: ਆਪਣਾ ਪਹਿਲਾ ਮਾਡਲ ਚਲਾਓ (7 ਮਿੰਟ)

ਹੁਣ ਆਓ ਆਪਣਾ ਪਹਿਲਾ AI ਮਾਡਲ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਈਏ!

#### Phi-4 Mini ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ (ਪਹਿਲੇ ਮਾਡਲ ਵਜੋਂ ਸਿਫ਼ਾਰਸ਼ੀ)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> ਇਹ ਕਮਾਂਡ ਮਾਡਲ ਨੂੰ ਡਾਊਨਲੋਡ ਕਰਦੀ ਹੈ (ਪਹਿਲੀ ਵਾਰ) ਅਤੇ Foundry Local ਸੇਵਾ ਆਪਣੇ ਆਪ ਸ਼ੁਰੂ ਕਰਦੀ ਹੈ।

#### ਚੱਲ ਰਹੇ ਮਾਡਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### ਵੱਖ-ਵੱਖ ਮਾਡਲ ਅਜ਼ਮਾਓ

ਜਦੋਂ phi-4-mini ਠੀਕ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਨ ਲੱਗੇ, ਤਾਂ ਹੋਰ ਮਾਡਲ ਅਜ਼ਮਾਓ:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### ਕਦਮ 5: ਆਪਣੀ ਪਹਿਲੀ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਓ (10 ਮਿੰਟ)

ਹੁਣ ਆਓ ਇੱਕ Python ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਈਏ ਜੋ ਹੁਣੇ ਸ਼ੁਰੂ ਕੀਤੇ ਮਾਡਲਾਂ ਦੀ ਵਰਤੋਂ ਕਰੇ।

#### ਚੈਟ ਸਕ੍ਰਿਪਟ ਬਣਾਓ

ਇੱਕ ਨਵੀਂ ਫ਼ਾਈਲ ਬਣਾਓ ਜਿਸਦਾ ਨਾਮ `my_first_chat.py` (ਜਾਂ ਦਿੱਤਾ ਹੋਇਆ ਨਮੂਨਾ ਵਰਤੋ):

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
> **ਸੰਬੰਧਿਤ ਉਦਾਹਰਨਾਂ**: ਵਧੇਰੇ ਉੱਨਤ ਵਰਤੋਂ ਲਈ, ਇਹ ਵੇਖੋ:
>
> - **Python ਨਮੂਨਾ**: `Workshop/samples/session01/chat_bootstrap.py` - ਇਸ ਵਿੱਚ ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬ ਅਤੇ ਗਲਤੀ ਸੰਭਾਲ ਸ਼ਾਮਲ ਹਨ
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - ਵਿਸਤ੍ਰਿਤ ਵਿਆਖਿਆਵਾਂ ਵਾਲਾ ਇੰਟਰਐਕਟਿਵ ਸੰਸਕਰਣ

#### ਆਪਣੀ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

ਵਿਕਲਪ: ਦਿੱਤੇ ਹੋਏ ਨਮੂਨੇ ਸਿੱਧੇ ਵਰਤੋ

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

ਜਾਂ ਇੰਟਰਐਕਟਿਵ ਨੋਟਬੁੱਕ ਵੇਖੋ
ਵਰਕਸ਼ਾਪ/ਨੋਟਬੁੱਕਾਂ/session01_chat_bootstrap.ipynb ਨੂੰ VS Code ਵਿੱਚ ਖੋਲ੍ਹੋ

ਇਹ ਉਦਾਹਰਨੀ ਗੱਲਬਾਤਾਂ ਅਜ਼ਮਾਓ:

- "Microsoft Foundry Local ਕੀ ਹੈ?"
- "ਸਥਾਨਕ ਤੌਰ 'ਤੇ AI ਮਾਡਲ ਚਲਾਉਣ ਦੇ 3 ਲਾਭ ਦੱਸੋ"
- "ਐਜ AI ਸਮਝਣ ਵਿੱਚ ਮੇਰੀ ਮਦਦ ਕਰੋ"

## ਤੁਸੀਂ ਕੀ ਹਾਸਲ ਕੀਤਾ

ਵਧਾਈਆਂ! ਤੁਸੀਂ ਸਫਲਤਾਪੂਰਵਕ:

1. ✅ **Foundry Local ਇੰਸਟਾਲ ਕੀਤਾ** ਅਤੇ ਪੁਸ਼ਟੀ ਕੀਤੀ ਕਿ ਇਹ ਕੰਮ ਕਰ ਰਿਹਾ ਹੈ
2. ✅ **ਆਪਣਾ ਪਹਿਲਾ AI ਮਾਡਲ ਸ਼ੁਰੂ ਕੀਤਾ** (qwen3-0.6b) ਸਥਾਨਕ ਤੌਰ 'ਤੇ
3. ✅ **ਵੱਖ-ਵੱਖ ਮਾਡਲਾਂ ਦੀ ਜਾਂਚ ਕੀਤੀ** ਕਮਾਂਡ ਲਾਈਨ ਰਾਹੀਂ
4. ✅ **ਇੱਕ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਈ** ਜੋ ਤੁਹਾਡੇ ਸਥਾਨਕ AI ਨਾਲ ਜੁੜਦੀ ਹੈ
5. ✅ **ਸਥਾਨਕ AI ਇਨਫਰੈਂਸ ਦਾ ਅਨੁਭਵ ਕੀਤਾ** ਕਲਾਊਡ 'ਤੇ ਨਿਰਭਰ ਹੋਏ ਬਿਨਾਂ

## ਇਹ ਸਮਝਣਾ ਕਿ ਕੀ ਹੋਇਆ

### ਸਥਾਨਕ AI ਇਨਫਰੈਂਸ

- ਤੁਹਾਡੇ AI ਮਾਡਲ ਪੂਰੀ ਤਰ੍ਹਾਂ ਤੁਹਾਡੇ ਕੰਪਿਊਟਰ 'ਤੇ ਚੱਲਦੇ ਹਨ
- ਕੋਈ ਡਾਟਾ ਕਲਾਊਡ 'ਤੇ ਨਹੀਂ ਭੇਜਿਆ ਜਾਂਦਾ
- ਜਵਾਬ ਤੁਹਾਡੇ CPU ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਤਿਆਰ ਹੁੰਦੇ ਹਨ/GPU
- ਗੋਪਨੀਯਤਾ ਅਤੇ ਸੁਰੱਖਿਆ ਕਾਇਮ ਰਹਿੰਦੀ ਹੈ

### ਮਾਡਲ ਪ੍ਰਬੰਧਨ

- `foundry run` ਮਾਡਲਾਂ ਨੂੰ ਡਾਊਨਲੋਡ ਕਰਦਾ ਅਤੇ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ
- **Foundry Local SDK 2.5.0** ਮੈਨੇਜਰ, ਵਿਕਲਪਿਕ ਵੈੱਬ ਸੇਵਾ ਅਤੇ ਕੈਟਾਲੌਗ ਮਾਡਲ ਨੂੰ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ
- ਮਾਡਲ ਭਵਿੱਖ ਵਿੱਚ ਵਰਤੋਂ ਲਈ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਕੈਸ਼ ਕੀਤੇ ਜਾਂਦੇ ਹਨ
- ਕਈ ਮਾਡਲ ਡਾਊਨਲੋਡ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ, ਪਰ ਆਮ ਤੌਰ 'ਤੇ ਇੱਕ ਸਮੇਂ ਇੱਕ ਹੀ ਚੱਲਦਾ ਹੈ
- ਸੇਵਾ ਮਾਡਲ ਦੇ ਜੀਵਨ-ਚੱਕਰ ਦਾ ਆਪਣੇ ਆਪ ਪ੍ਰਬੰਧਨ ਕਰਦੀ ਹੈ

### SDK ਅਤੇ CLI ਦੇ ਤਰੀਕੇ

- **CLI ਤਰੀਕਾ**: ਇਸ ਨਾਲ ਮਾਡਲਾਂ ਦਾ ਹੱਥੀਂ ਪ੍ਰਬੰਧਨ `foundry run <model>`
- **SDK ਤਰੀਕਾ**: ਸ਼ੁਰੂ ਕਰੋ `FoundryLocalManager` ਦੇ ਨਾਲ `Configuration`, ਫਿਰ ਡਾਊਨਲੋਡ ਕਰੋ/ਕੈਟਾਲੌਗ ਮਾਡਲ ਲੋਡ ਕਰੋ
- **ਸਿਫ਼ਾਰਸ਼**: ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ SDK ਵਰਤੋ, ਅਤੇ ਜਾਂਚ ਤੇ ਖੋਜ ਲਈ CLI

## ਆਮ ਕਮਾਂਡਾਂ ਦਾ ਹਵਾਲਾ

### ਜ਼ਰੂਰੀ CLI ਕਮਾਂਡਾਂ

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

### ਮਾਡਲਾਂ ਬਾਰੇ ਸਿਫ਼ਾਰਸ਼ਾਂ

- **qwen3-0.6b**: CPU 'ਤੇ ਚੱਲ ਸਕਣ ਵਾਲਾ ਛੋਟਾ ਸ਼ੁਰੂਆਤੀ ਮਾਡਲ
- **phi-4-mini**: ਵੱਡਾ, ਆਮ ਵਰਤੋਂ ਲਈ ਮਾਡਲ
- **qwen2.5-0.5b**: ਸਭ ਤੋਂ ਤੇਜ਼ ਇਨਫਰੈਂਸ, ਘੱਟੋ-ਘੱਟ ਮੈਮੋਰੀ ਦੀ ਵਰਤੋਂ
- **gpt-oss-20b**: ਵਧੀਆ ਗੁਣਵੱਤਾ ਵਾਲੇ ਜਵਾਬ, ਵਧੇਰੇ ਸਰੋਤਾਂ ਦੀ ਲੋੜ
- **qwen2.5-coder-0.5b**: ਪ੍ਰੋਗਰਾਮਿੰਗ ਅਤੇ ਕੋਡ ਸੰਬੰਧੀ ਕੰਮਾਂ ਲਈ ਅਨੁਕੂਲਿਤ

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

### "Foundry ਕਮਾਂਡ ਨਹੀਂ ਮਿਲੀ"

**ਹੱਲ:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "ਮਾਡਲ ਲੋਡ ਨਹੀਂ ਹੋ ਸਕਿਆ"

**ਹੱਲ:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "localhost ਨਾਲ ਕਨੈਕਸ਼ਨ ਅਸਵੀਕਾਰ ਕੀਤਾ ਗਿਆ"

**ਹੱਲ:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## ਅਗਲੇ ਕਦਮ

### ਅਗਲੀਆਂ ਤੁਰੰਤ ਕਾਰਵਾਈਆਂ

1. **ਅਜ਼ਮਾਓ** ਵੱਖ-ਵੱਖ ਮਾਡਲ ਅਤੇ ਪ੍ਰੌਂਪਟ
2. **ਸੋਧੋ** ਵੱਖ-ਵੱਖ ਮਾਡਲ ਅਜ਼ਮਾਉਣ ਲਈ ਆਪਣੀ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ
3. **ਬਣਾਓ** ਆਪਣੇ ਪ੍ਰੌਂਪਟ ਅਤੇ ਜਵਾਬਾਂ ਦੀ ਜਾਂਚ ਕਰੋ
4. **ਪੜਚੋਲ ਕਰੋ** ਸੈਸ਼ਨ 2: RAG ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣਾ

### ਉੱਨਤ ਸਿੱਖਣ ਦਾ ਰਾਹ

1. **ਸੈਸ਼ਨ 2**: RAG ਨਾਲ AI ਹੱਲ ਬਣਾਓ (Retrieval-Augmented Generation)
2. **ਸੈਸ਼ਨ 3**: ਵੱਖ-ਵੱਖ ਓਪਨ-ਸੋਰਸ ਮਾਡਲਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ
3. **ਸੈਸ਼ਨ 4**: ਅਤਿ-ਆਧੁਨਿਕ ਮਾਡਲਾਂ ਨਾਲ ਕੰਮ ਕਰੋ
4. **ਸੈਸ਼ਨ 5**: ਮਲਟੀ-ਏਜੰਟ AI ਸਿਸਟਮ ਬਣਾਓ

## ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ (ਵਿਕਲਪਿਕ)

ਵਧੇਰੇ ਉੱਨਤ ਵਰਤੋਂ ਲਈ, ਤੁਸੀਂ ਇਹ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸੈਟ ਕਰ ਸਕਦੇ ਹੋ:

| ਵੇਰੀਏਬਲ | ਉਦੇਸ਼ | ਉਦਾਹਰਨ |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | ਵਰਤਣ ਲਈ ਡਿਫ਼ਾਲਟ ਮਾਡਲ | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | ਐਂਡਪੋਇੰਟ URL ਨੂੰ ਓਵਰਰਾਈਡ ਕਰੋ | `http://localhost:<port>/v1` |

ਇੱਕ `.env` ਫ਼ਾਈਲ ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਬਣਾਓ:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

ਬਦਲੋ `<port>` ਨਾਲ, ਜੋ `foundry server status`.

## ਵੱਲੋਂ ਦਿਖਾਏ ਗਏ ਪੋਰਟ ਨਾਲ

### ਵਾਧੂ ਸਰੋਤ

- [Foundry Local Python SDK ਸੰਦਰਭ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [ਮਾਡਲ ਕੈਟਾਲੌਗ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### ਨਮੂਨਾ ਕੋਡ

- **Session01 Python ਨਮੂਨਾ**: `Workshop/samples/session01/chat_bootstrap.py` - ਸਟ੍ਰੀਮਿੰਗ ਸਮੇਤ ਪੂਰੀ ਚੈਟ ਐਪ
- **Session01 ਨੋਟਬੁੱਕ**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - ਇੰਟਰਐਕਟਿਵ ਟਿਊਟੋਰਿਅਲ
- [Module08 ਨਮੂਨਾ 01](../Module08/samples/01/README.md) - REST ਚੈਟ ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ
- [Module08 ਨਮੂਨਾ 02](../Module08/samples/02/README.md) - OpenAI SDK ਏਕੀਕਰਨ
- [Module08 ਨਮੂਨਾ 03](../Module08/samples/03/README.md) - ਮਾਡਲ ਖੋਜ ਅਤੇ ਬੈਂਚਮਾਰਕਿੰਗ

### ਭਾਈਚਾਰਾ

- [Foundry Local GitHub ਵਿਚਾਰ-ਵਟਾਂਦਰੇ](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI ਭਾਈਚਾਰਾ](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**ਸੈਸ਼ਨ ਦੀ ਮਿਆਦ**: 30 ਮਿੰਟ ਵਿਹਾਰਕ ਅਭਿਆਸ + 15 ਮਿੰਟ ਸਵਾਲ-ਜਵਾਬ
**ਮੁਸ਼ਕਲ ਦਾ ਪੱਧਰ**: ਸ਼ੁਰੂਆਤੀ
**ਪੂਰਵ-ਲੋੜਾਂ**: Windows 11/macOS 11+, Python 3.11+, ਪ੍ਰਸ਼ਾਸਕ ਪਹੁੰਚ

## ਵਰਕਸ਼ਾਪ ਦੇ ਉਦਾਹਰਨ ਦਾ ਦ੍ਰਿਸ਼

### ਅਸਲ-ਦੁਨੀਆ ਦਾ ਸੰਦਰਭ

**ਦ੍ਰਿਸ਼**: ਇੱਕ ਐਂਟਰਪ੍ਰਾਈਜ਼ IT ਟੀਮ ਨੂੰ ਸੰਵੇਦਨਸ਼ੀਲ ਕਰਮਚਾਰੀ ਫੀਡਬੈਕ ਦੀ ਪ੍ਰਕਿਰਿਆ ਲਈ, ਡਾਟਾ ਬਾਹਰੀ ਸੇਵਾਵਾਂ ਨੂੰ ਭੇਜੇ ਬਿਨਾਂ, ਡਿਵਾਈਸ 'ਤੇ AI ਇਨਫਰੈਂਸ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨਾ ਹੈ।

**ਤੁਹਾਡਾ ਟੀਚਾ**: ਦਿਖਾਓ ਕਿ ਸਥਾਨਕ AI ਮਾਡਲ ਪੂਰੀ ਡਾਟਾ ਗੋਪਨੀਯਤਾ ਕਾਇਮ ਰੱਖਦੇ ਹੋਏ, ਇੱਕ ਸਕਿੰਟ ਤੋਂ ਘੱਟ ਦੇਰੀ ਨਾਲ ਗੁਣਵੱਤਾ ਵਾਲੇ ਜਵਾਬ ਦੇ ਸਕਦੇ ਹਨ।

### ਜਾਂਚ ਲਈ ਪ੍ਰੌਂਪਟ

ਆਪਣੇ ਸੈਟਅੱਪ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਇਹ ਪ੍ਰੌਂਪਟ ਵਰਤੋ:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ

- ✅ ਸਾਰੇ ਪ੍ਰੌਂਪਟਾਂ ਦੇ ਜਵਾਬ 2 ਸਕਿੰਟਾਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਵਿੱਚ ਮਿਲਦੇ ਹਨ
- ✅ ਕੋਈ ਡਾਟਾ ਤੁਹਾਡੀ ਸਥਾਨਕ ਮਸ਼ੀਨ ਤੋਂ ਬਾਹਰ ਨਹੀਂ ਜਾਂਦਾ
- ✅ ਜਵਾਬ ਢੁੱਕਵੇਂ ਅਤੇ ਮਦਦਗਾਰ ਹਨ
- ✅ ਤੁਹਾਡੀ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ ਸੁਚਾਰੂ ਢੰਗ ਨਾਲ ਕੰਮ ਕਰਦੀ ਹੈ

ਇਹ ਪੁਸ਼ਟੀ ਯਕੀਨੀ ਬਣਾਉਂਦੀ ਹੈ ਕਿ ਤੁਹਾਡਾ Foundry Local ਸੈਟਅੱਪ ਸੈਸ਼ਨ 2–6 ਦੀਆਂ ਉੱਨਤ ਵਰਕਸ਼ਾਪਾਂ ਲਈ ਤਿਆਰ ਹੈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->