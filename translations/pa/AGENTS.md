# AGENTS.md

> **ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ EdgeAI ਵਿੱਚ ਯੋਗਦਾਨ ਦੇਣ ਦੀ ਡਿਵੈਲਪਰ ਗਾਈਡ**
> 
> ਇਹ ਦਸਤਾਵੇਜ਼ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਨਾਲ ਕੰਮ ਕਰਨ ਵਾਲੇ ਡਿਵੈਲਪਰਾਂ, AI ਏਜੰਟਾਂ ਅਤੇ ਯੋਗਦਾਨਕਾਰਾਂ ਲਈ ਵਿਸਤ੍ਰਿਤ ਜਾਣਕਾਰੀ ਦਿੰਦਾ ਹੈ। ਇਸ ਵਿੱਚ ਸੈੱਟਅੱਪ, ਵਿਕਾਸ ਵਰਕਫ਼ਲੋ, ਟੈਸਟਿੰਗ ਅਤੇ ਸਰਵੋਤਮ ਅਭਿਆਸ ਸ਼ਾਮਲ ਹਨ।
> 
> **ਆਖਰੀ ਵਾਰ ਅੱਪਡੇਟ ਕੀਤਾ**: 12 ਦਸੰਬਰ, 2026 | **ਦਸਤਾਵੇਜ਼ ਵਰਜਨ**: 3.1

## ਵਿਸ਼ਾ-ਸੂਚੀ

- [ਪ੍ਰੋਜੈਕਟ ਬਾਰੇ](#project-overview)
- [ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਬਣਤਰ](#repository-structure)
- [ਪੂਰਵ-ਲੋੜਾਂ](#prerequisites)
- [ਸੈੱਟਅੱਪ ਕਮਾਂਡਾਂ](#setup-commands)
- [ਵਿਕਾਸ ਵਰਕਫ਼ਲੋ](#development-workflow)
- [ਟੈਸਟਿੰਗ ਨਿਰਦੇਸ਼](#testing-instructions)
- [ਕੋਡ ਸ਼ੈਲੀ ਸੰਬੰਧੀ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼](#code-style-guidelines)
- [ਪੁੱਲ ਰਿਕਵੈਸਟ ਸੰਬੰਧੀ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼](#pull-request-guidelines)
- [ਅਨੁਵਾਦ ਪ੍ਰਣਾਲੀ](#translation-system)
- [Foundry Local ਏਕੀਕਰਨ](#foundry-local-integration)
- [ਬਿਲਡ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ](#build-and-deployment)
- [ਆਮ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਉਨ੍ਹਾਂ ਦਾ ਨਿਪਟਾਰਾ](#common-issues-and-troubleshooting)
- [ਵਾਧੂ ਸਰੋਤ](#additional-resources)
- [ਪ੍ਰੋਜੈਕਟ-ਵਿਸ਼ੇਸ਼ ਨੋਟ](#project-specific-notes)
- [ਮਦਦ ਲਵੋ](#getting-help)

## ਪ੍ਰੋਜੈਕਟ ਬਾਰੇ

EdgeAI for Beginners ਇੱਕ ਵਿਸਤ੍ਰਿਤ ਸਿੱਖਿਆਤਮਕ ਰਿਪੋਜ਼ਟਰੀ ਹੈ, ਜੋ Small Language Models ਨਾਲ Edge AI ਵਿਕਾਸ ਸਿਖਾਉਂਦੀ ਹੈ (SLMs). ਇਸ ਕੋਰਸ ਵਿੱਚ EdgeAI ਦੇ ਬੁਨਿਆਦੀ ਸਿਧਾਂਤ, ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ, ਅਨੁਕੂਲਨ ਤਕਨੀਕਾਂ ਅਤੇ Microsoft Foundry Local ਅਤੇ ਵੱਖ-ਵੱਖ AI ਫਰੇਮਵਰਕਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦਿਆਂ ਉਤਪਾਦਨ-ਲਈ-ਤਿਆਰ ਲਾਗੂਕਰਨ ਸ਼ਾਮਲ ਹਨ।

**ਮੁੱਖ ਤਕਨੀਕਾਂ:**
- ਆਮ ਨਮੂਨਿਆਂ ਲਈ Python 3.8+; Foundry Local SDK ਨਮੂਨਿਆਂ ਲਈ Python 3.11+
- .NET C# (AI/ML ਨਮੂਨੇ)
- JavaScript/Electron ਨਾਲ Node.js (ਡੈਸਕਟਾਪ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI ਫਰੇਮਵਰਕ: LangChain, Semantic Kernel, Chainlit
- ਮਾਡਲ ਅਨੁਕੂਲਨ: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਕਿਸਮ:** 8 ਮੋਡੀਊਲਾਂ ਅਤੇ 10 ਵਿਸਤ੍ਰਿਤ ਨਮੂਨਾ ਐਪਲੀਕੇਸ਼ਨਾਂ ਵਾਲੀ ਸਿੱਖਿਆਤਮਕ ਸਮੱਗਰੀ ਦੀ ਰਿਪੋਜ਼ਟਰੀ

**ਆਰਕੀਟੈਕਚਰ:** ਬਹੁ-ਮੋਡੀਊਲ ਸਿੱਖਣ ਦਾ ਰਾਹ, ਜਿਸ ਵਿੱਚ ਐਜ AI ਡਿਪਲੌਇਮੈਂਟ ਦੇ ਤਰੀਕੇ ਦਿਖਾਉਂਦੇ ਵਿਹਾਰਕ ਨਮੂਨੇ ਹਨ

## ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਬਣਤਰ

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## ਪੂਰਵ-ਲੋੜਾਂ

### ਲੋੜੀਂਦੇ ਟੂਲ

- **Python 3.11+** - Foundry Local SDK 2.5.0 ਦੇ ਨਮੂਨਿਆਂ ਲਈ; ਹੋਰ ਉਦਾਹਰਨਾਂ ਦੀਆਂ ਆਪਣੀਆਂ ਲੋੜਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ
- **Node.js 16+** - Electron ਨਮੂਨਾ ਐਪਲੀਕੇਸ਼ਨ ਲਈ
- **Git** - ਵਰਜਨ ਕੰਟਰੋਲ ਲਈ
- **Microsoft Foundry Local** - AI ਮਾਡਲਾਂ ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਉਣ ਲਈ

### ਸਿਫ਼ਾਰਸ਼ ਕੀਤੇ ਟੂਲ

- **Visual Studio Code** - Python, Jupyter ਅਤੇ Pylance ਐਕਸਟੈਂਸ਼ਨਾਂ ਨਾਲ
- **Windows Terminal** - ਕਮਾਂਡ-ਲਾਈਨ ਦਾ ਬਿਹਤਰ ਅਨੁਭਵ ਲੈਣ ਲਈ (Windows ਵਰਤੋਂਕਾਰਾਂ ਲਈ)
- **Docker** - ਕੰਟੇਨਰ-ਆਧਾਰਿਤ ਵਿਕਾਸ ਲਈ (ਵਿਕਲਪਿਕ)

### ਸਿਸਟਮ ਲੋੜਾਂ

- **RAM**: ਘੱਟੋ-ਘੱਟ 8GB; ਕਈ ਮਾਡਲਾਂ ਵਾਲੇ ਦ੍ਰਿਸ਼ਾਂ ਲਈ 16GB+ ਦੀ ਸਿਫ਼ਾਰਸ਼
- **ਸਟੋਰੇਜ**: ਮਾਡਲਾਂ ਅਤੇ ਨਿਰਭਰਤਾਵਾਂ ਲਈ 10GB+ ਖਾਲੀ ਥਾਂ
- **OS**: Windows 10/11, macOS 11+ ਜਾਂ Linux (Ubuntu 20.04+)
- **ਹਾਰਡਵੇਅਰ**: AVX2 ਸਮਰਥਨ ਵਾਲਾ CPU; GPU (CUDA, Qualcomm NPU) ਵਿਕਲਪਿਕ ਪਰ ਸਿਫ਼ਾਰਸ਼ੀ

### ਲੋੜੀਂਦਾ ਗਿਆਨ

- Python ਪ੍ਰੋਗਰਾਮਿੰਗ ਦੀ ਮੁੱਢਲੀ ਸਮਝ
- ਕਮਾਂਡ-ਲਾਈਨ ਇੰਟਰਫੇਸਾਂ ਨਾਲ ਜਾਣ-ਪਛਾਣ
- AI ਦੀ ਸਮਝ/ML ਸੰਕਲਪ (ਨਮੂਨਿਆਂ ਦੇ ਵਿਕਾਸ ਲਈ)
- Git ਵਰਕਫ਼ਲੋ ਅਤੇ ਪੁੱਲ ਰਿਕਵੈਸਟ ਪ੍ਰਕਿਰਿਆਵਾਂ

## ਸੈੱਟਅੱਪ ਕਮਾਂਡਾਂ

### ਰਿਪੋਜ਼ਟਰੀ ਸੈੱਟਅੱਪ

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python ਨਮੂਨਾ ਸੈੱਟਅੱਪ (Module08 ਅਤੇ Workshop ਨਮੂਨੇ)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Node.js ਨਮੂਨਾ ਸੈੱਟਅੱਪ (ਨਮੂਨਾ 08 - Windows Chat ਐਪ)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Foundry Local ਸੈੱਟਅੱਪ

ਨਮੂਨੇ ਚਲਾਉਣ ਲਈ Foundry Local ਲਾਜ਼ਮੀ ਹੈ। ਅਧਿਕਾਰਤ ਰਿਪੋਜ਼ਟਰੀ ਤੋਂ ਡਾਊਨਲੋਡ ਅਤੇ ਇੰਸਟਾਲ ਕਰੋ:

**ਇੰਸਟਾਲੇਸ਼ਨ:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **ਹੱਥੀਂ**: ਇੱਥੋਂ ਡਾਊਨਲੋਡ ਕਰੋ [ਰੀਲੀਜ਼ ਪੰਨਾ](https://github.com/microsoft/Foundry-Local/releases)

**ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**ਨੋਟ**: Foundry Local ਤੁਹਾਡੇ ਹਾਰਡਵੇਅਰ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ ਮਾਡਲ ਰੂਪ ਆਪਣੇ ਆਪ ਚੁਣਦਾ ਹੈ (CUDA GPU, Qualcomm NPU ਜਾਂ CPU).

### GA ਸਥਿਤੀ ਅਤੇ API ਮਾਰਗਦਰਸ਼ਨ

- Microsoft ਨੇ Foundry Local ਨੂੰ ਆਮ ਉਪਲਬਧਤਾ ਵਜੋਂ ਘੋਸ਼ਿਤ ਕੀਤਾ ਹੈ, ਪਰ ਇਹ ਨਾ ਮੰਨੋ ਕਿ ਹਰ SDK ਜਾਂ ਟੂਲ ਦਾ ਜੀਵਨ-ਚੱਕਰ ਇੱਕੋ ਜਿਹਾ ਹੈ। 2026-12-13 ਤੱਕ, ਨਵਾਂ Python ਪੈਕੇਜ `foundry-local-sdk` 2.5.0, PyPI 'ਤੇ Alpha ਵਜੋਂ ਵਰਗੀਕ੍ਰਿਤ ਹੈ; ਪਹਿਲਾਂ ਵਾਲਾ 1.2.4 ਪੈਕੇਜ ਵੀ Alpha ਵਜੋਂ ਵਰਗੀਕ੍ਰਿਤ ਹੈ। ਇਨ੍ਹਾਂ ਨਮੂਨਿਆਂ ਲਈ ਨਿਰਧਾਰਤ 2.5.0 ਪੈਕੇਜ ਵਰਤੋ, ਪਰ ਇਸ ਦੇ Python API ਨੂੰ Alpha ਹੀ ਦੱਸੋ, ਜਦੋਂ ਤੱਕ ਅਧਿਕਾਰਤ ਪੈਕੇਜ ਮੈਟਾਡੇਟਾ GA ਰੀਲੀਜ਼ ਦੀ ਪੁਸ਼ਟੀ ਨਾ ਕਰੇ।
- Foundry Local CLI, Microsoft Learn ਵਿੱਚ Preview ਹੈ। ਨਵਾਂ CLI ਰੀਲੀਜ਼ ਹੈ `cli-preview-0.14.0`; CLI ਨਿਰਦੇਸ਼ਾਂ ਨੂੰ Preview ਦੱਸੋ, GA ਨਹੀਂ।
- ਕੋਰਸ ਦੀਆਂ Azure ਕਲਾਉਡ ਉਦਾਹਰਨਾਂ ਆਮ ਤੌਰ 'ਤੇ ਉਪਲਬਧ Microsoft Foundry Models v1 OpenAI-ਅਨੁਕੂਲ API ਵਰਤਦੀਆਂ ਹਨ। ਬੇਸ URL ਨੂੰ ਇਹ ਸੈੱਟ ਕਰੋ `<resource-endpoint>/openai/v1/`; ਮਿਆਦ ਵਾਲਾ `api-version` ਪੈਰਾਮੀਟਰ ਨਾ ਜੋੜੋ। ਕੋਰਸ ਇਸ ਵੇਲੇ ਇਸ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰਦਾ `azure-ai-projects`, ਇਸ ਲਈ ਇਸ ਨੂੰ ਨਾ ਵਰਤੀ ਜਾਣ ਵਾਲੀ ਨਿਰਭਰਤਾ ਵਜੋਂ ਨਾ ਜੋੜੋ।
- ਕੋਰਸ ਦੇ ਵਾਤਾਵਰਣਾਂ ਵਿੱਚ Python OpenAI ਕਲਾਇੰਟ ਦਾ ਘੱਟੋ-ਘੱਟ ਵਰਜਨ ਹੈ `3.68.0`. ਇਸ ਘੱਟੋ-ਘੱਟ ਵਰਜਨ ਨੂੰ requirements ਫ਼ਾਈਲਾਂ ਅਤੇ notebook ਇੰਸਟਾਲੇਸ਼ਨ ਸੈੱਲਾਂ ਵਿੱਚ ਇੱਕੋ ਜਿਹਾ ਰੱਖੋ।

ਅਧਿਕਾਰਤ ਸਥਿਤੀ ਦੇ ਹਵਾਲੇ:

- [Foundry Local GA ਘੋਸ਼ਣਾ](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI 'ਤੇ Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI ਹਵਾਲਾ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API ਜੀਵਨ-ਚੱਕਰ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI 'ਤੇ OpenAI Python SDK](https://pypi.org/project/openai/)

## ਵਿਕਾਸ ਵਰਕਫ਼ਲੋ

### ਸਮੱਗਰੀ ਦਾ ਵਿਕਾਸ

ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਮੁੱਖ ਤੌਰ 'ਤੇ **Markdown ਸਿੱਖਿਆਤਮਕ ਸਮੱਗਰੀ**. ਸ਼ਾਮਲ ਹੈ। ਬਦਲਾਅ ਕਰਦੇ ਸਮੇਂ:

1. ਸੰਬੰਧਿਤ ਮੋਡੀਊਲ ਡਾਇਰੈਕਟਰੀਆਂ ਵਿੱਚ `.md` ਫ਼ਾਈਲਾਂ ਸੋਧੋ
2. ਮੌਜੂਦਾ ਫ਼ਾਰਮੈਟਿੰਗ ਦੇ ਢੰਗ ਅਪਣਾਓ
3. ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਕੋਡ ਉਦਾਹਰਨਾਂ ਸਹੀ ਅਤੇ ਪਰਖੀਆਂ ਹੋਈਆਂ ਹਨ
4. ਲੋੜ ਪੈਣ 'ਤੇ ਅਨੁਸਾਰੀ ਅਨੁਵਾਦਿਤ ਸਮੱਗਰੀ ਅੱਪਡੇਟ ਕਰੋ (ਜਾਂ ਆਟੋਮੇਸ਼ਨ ਨੂੰ ਇਹ ਕਰਨ ਦਿਓ)

### ਨਮੂਨਾ ਐਪਲੀਕੇਸ਼ਨ ਦਾ ਵਿਕਾਸ

Module08 ਦੇ Python ਨਮੂਨਿਆਂ ਲਈ (ਨਮੂਨੇ 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop ਦੇ Python ਨਮੂਨਿਆਂ ਲਈ:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron ਨਮੂਨੇ ਲਈ (ਨਮੂਨਾ 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### ਨਮੂਨਾ ਐਪਲੀਕੇਸ਼ਨਾਂ ਦੀ ਜਾਂਚ

Python ਨਮੂਨਿਆਂ ਵਿੱਚ ਸਵੈਚਾਲਿਤ ਟੈਸਟ ਨਹੀਂ ਹਨ, ਪਰ ਇਨ੍ਹਾਂ ਨੂੰ ਚਲਾ ਕੇ ਜਾਂਚਿਆ ਜਾ ਸਕਦਾ ਹੈ:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron ਨਮੂਨੇ ਵਿੱਚ ਟੈਸਟਾਂ ਦਾ ਢਾਂਚਾ ਹੈ:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## ਟੈਸਟਿੰਗ ਨਿਰਦੇਸ਼

### ਸਮੱਗਰੀ ਦੀ ਜਾਂਚ

ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦ ਵਰਕਫ਼ਲੋ ਵਰਤੇ ਜਾਂਦੇ ਹਨ। ਅਨੁਵਾਦਾਂ ਲਈ ਹੱਥੀਂ ਟੈਸਟਿੰਗ ਦੀ ਲੋੜ ਨਹੀਂ।

**ਸਮੱਗਰੀ ਵਿੱਚ ਬਦਲਾਅ ਲਈ ਹੱਥੀਂ ਜਾਂਚ:**
1. ਝਲਕ ਵੇਖ ਕੇ Markdown ਦੀ ਰੈਂਡਰਿੰਗ ਜਾਂਚੋ `.md` ਫ਼ਾਈਲਾਂ
2. ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਸਾਰੇ ਲਿੰਕ ਸਹੀ ਟਿਕਾਣਿਆਂ 'ਤੇ ਜਾਂਦੇ ਹਨ
3. ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਦਿੱਤੇ ਕੋਡ ਸਨਿੱਪਟ ਪਰਖੋ
4. ਜਾਂਚੋ ਕਿ ਤਸਵੀਰਾਂ ਠੀਕ ਤਰ੍ਹਾਂ ਲੋਡ ਹੁੰਦੀਆਂ ਹਨ

### ਨਮੂਨਾ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਜਾਂਚ

**Module08/ਨਮੂਨੇ/08 (Electron ਐਪ) ਦੀ ਵਿਆਪਕ ਜਾਂਚ ਕੀਤੀ ਜਾਂਦੀ ਹੈ:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Python ਨਮੂਨਿਆਂ ਦੀ ਹੱਥੀਂ ਜਾਂਚ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## ਕੋਡ ਸ਼ੈਲੀ ਸੰਬੰਧੀ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼

### Markdown ਸਮੱਗਰੀ

- ਸਿਰਲੇਖਾਂ ਦਾ ਇਕਸਾਰ ਦਰਜਾਬੰਦੀ ਕ੍ਰਮ ਵਰਤੋ (# ਸਿਰਲੇਖ ਲਈ, ## ਮੁੱਖ ਭਾਗਾਂ ਲਈ, ### ਉਪ-ਭਾਗਾਂ ਲਈ)
- ਭਾਸ਼ਾ ਦਰਸਾਉਣ ਵਾਲੇ ਨਿਸ਼ਾਨਾਂ ਨਾਲ ਕੋਡ ਬਲਾਕ ਸ਼ਾਮਲ ਕਰੋ: ```python, ```bash, ```javascript
- ਟੇਬਲਾਂ, ਸੂਚੀਆਂ ਅਤੇ ਜ਼ੋਰ ਦੇਣ ਲਈ ਮੌਜੂਦਾ ਫ਼ਾਰਮੈਟਿੰਗ ਦੀ ਪਾਲਣਾ ਕਰੋ
- ਲਾਈਨਾਂ ਪੜ੍ਹਨਯੋਗ ਰੱਖੋ (ਟੀਚਾ ਰੱਖੋ ~80-100 ਅੱਖਰਾਂ ਦਾ, ਪਰ ਇਹ ਸਖ਼ਤ ਨਿਯਮ ਨਹੀਂ)
- ਅੰਦਰੂਨੀ ਹਵਾਲਿਆਂ ਲਈ ਸਾਪੇਖ ਲਿੰਕ ਵਰਤੋ

### Python ਕੋਡ ਸ਼ੈਲੀ

- PEP 8 ਨਿਯਮਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ
- ਜਿੱਥੇ ਢੁੱਕਵਾਂ ਹੋਵੇ, ਟਾਈਪ ਹਿੰਟ ਵਰਤੋ
- ਫੰਕਸ਼ਨਾਂ ਅਤੇ ਕਲਾਸਾਂ ਲਈ docstring ਸ਼ਾਮਲ ਕਰੋ
- ਅਰਥਪੂਰਨ ਵੇਰੀਏਬਲ ਨਾਂ ਵਰਤੋ
- ਫੰਕਸ਼ਨਾਂ ਨੂੰ ਇੱਕ ਕੰਮ 'ਤੇ ਕੇਂਦਰਿਤ ਅਤੇ ਸੰਖੇਪ ਰੱਖੋ

### JavaScript/Node.js ਕੋਡ ਸ਼ੈਲੀ

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**ਮੁੱਖ ਨਿਯਮ:**
- ਨਮੂਨਾ 08 ਵਿੱਚ ESLint ਸੰਰਚਨਾ ਦਿੱਤੀ ਗਈ ਹੈ
- ਕੋਡ ਫ਼ਾਰਮੈਟਿੰਗ ਲਈ Prettier
- ਆਧੁਨਿਕ ES6+ ਸਿੰਟੈਕਸ ਵਰਤੋ
- ਕੋਡਬੇਸ ਵਿੱਚ ਮੌਜੂਦਾ ਢੰਗਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ

## ਪੁੱਲ ਰਿਕਵੈਸਟ ਸੰਬੰਧੀ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼

### ਯੋਗਦਾਨ ਵਰਕਫ਼ਲੋ

1. **ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਫੋਰਕ ਬਣਾਓ** ਅਤੇ ਇਸ ਤੋਂ ਨਵੀਂ ਬ੍ਰਾਂਚ ਬਣਾਓ `main`
2. **ਆਪਣੇ ਬਦਲਾਅ ਕਰੋ** ਕੋਡ ਸ਼ੈਲੀ ਸੰਬੰਧੀ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼ਾਂ ਦੀ ਪਾਲਣਾ ਕਰਦਿਆਂ
3. **ਚੰਗੀ ਤਰ੍ਹਾਂ ਟੈਸਟ ਕਰੋ** ਉੱਪਰ ਦਿੱਤੇ ਟੈਸਟਿੰਗ ਨਿਰਦੇਸ਼ਾਂ ਅਨੁਸਾਰ
4. **ਸਪਸ਼ਟ ਸੁਨੇਹਿਆਂ ਨਾਲ ਕਮਿਟ ਕਰੋ** conventional commits ਫ਼ਾਰਮੈਟ ਦੀ ਪਾਲਣਾ ਕਰਦਿਆਂ
5. **ਆਪਣੇ ਫੋਰਕ 'ਤੇ ਪੁਸ਼ ਕਰੋ** ਅਤੇ ਪੁੱਲ ਰਿਕਵੈਸਟ ਬਣਾਓ
6. **ਫੀਡਬੈਕ ਦਾ ਜਵਾਬ ਦਿਓ** ਸਮੀਖਿਆ ਦੌਰਾਨ ਰੱਖ-ਰਖਾਅ ਕਰਨ ਵਾਲਿਆਂ ਵੱਲੋਂ ਦਿੱਤੇ

### ਬ੍ਰਾਂਚ ਦੇ ਨਾਂਕਰਨ ਦਾ ਨਿਯਮ

- `feature/<module>-<description>` - ਨਵੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਜਾਂ ਸਮੱਗਰੀ ਲਈ
- `fix/<module>-<description>` - ਬੱਗ ਠੀਕ ਕਰਨ ਲਈ
- `docs/<description>` - ਦਸਤਾਵੇਜ਼ੀ ਸੁਧਾਰਾਂ ਲਈ
- `refactor/<description>` - ਕੋਡ ਰੀਫੈਕਟਰਿੰਗ ਲਈ

### ਕਮਿਟ ਸੁਨੇਹੇ ਦਾ ਫ਼ਾਰਮੈਟ

ਦੀ ਪਾਲਣਾ ਕਰੋ [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**ਉਦਾਹਰਨਾਂ:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### ਸਿਰਲੇਖ ਦਾ ਫ਼ਾਰਮੈਟ
```
[ModuleXX] Brief description of change
```
ਜਾਂ
```
[Module08/samples/XX] Description for sample changes
```

### ਆਚਾਰ ਸੰਹਿਤਾ

ਸਾਰੇ ਯੋਗਦਾਨਕਾਰਾਂ ਨੂੰ ਇਸ ਦੀ ਪਾਲਣਾ ਕਰਨੀ ਲਾਜ਼ਮੀ ਹੈ [Microsoft Open Source ਆਚਾਰ ਸੰਹਿਤਾ](https://opensource.microsoft.com/codeofconduct/). ਯੋਗਦਾਨ ਦੇਣ ਤੋਂ ਪਹਿਲਾਂ [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ਦੀ ਸਮੀਖਿਆ ਕਰੋ।

### ਜਮ੍ਹਾਂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ

**ਸਮੱਗਰੀ ਵਿੱਚ ਬਦਲਾਅ ਲਈ:**
- ਸਾਰੀਆਂ ਸੋਧੀਆਂ Markdown ਫ਼ਾਈਲਾਂ ਦੀ ਝਲਕ ਵੇਖੋ
- ਜਾਂਚੋ ਕਿ ਲਿੰਕ ਅਤੇ ਤਸਵੀਰਾਂ ਕੰਮ ਕਰਦੇ ਹਨ
- ਟਾਈਪਿੰਗ ਅਤੇ ਵਿਆਕਰਨ ਦੀਆਂ ਗ਼ਲਤੀਆਂ ਜਾਂਚੋ

**ਨਮੂਨਾ ਕੋਡ ਵਿੱਚ ਬਦਲਾਅ ਲਈ (Module08/ਨਮੂਨੇ/08):**
```bash
npm run lint
npm test
```

**Python ਨਮੂਨਿਆਂ ਵਿੱਚ ਬਦਲਾਅ ਲਈ:**
- ਜਾਂਚੋ ਕਿ ਨਮੂਨਾ ਸਫ਼ਲਤਾਪੂਰਵਕ ਚੱਲਦਾ ਹੈ
- ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਗ਼ਲਤੀ ਸੰਭਾਲਣ ਦੀ ਵਿਵਸਥਾ ਕੰਮ ਕਰਦੀ ਹੈ
- Foundry Local ਨਾਲ ਅਨੁਕੂਲਤਾ ਜਾਂਚੋ

### ਸਮੀਖਿਆ ਪ੍ਰਕਿਰਿਆ

- ਸਿੱਖਿਆਤਮਕ ਸਮੱਗਰੀ ਦੇ ਬਦਲਾਅ ਦੀ ਸਹੀਪਣ ਅਤੇ ਸਪਸ਼ਟਤਾ ਲਈ ਸਮੀਖਿਆ ਹੁੰਦੀ ਹੈ
- ਕੋਡ ਨਮੂਨਿਆਂ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਲਈ ਜਾਂਚ ਕੀਤੀ ਜਾਂਦੀ ਹੈ
- ਅਨੁਵਾਦ ਦੇ ਅੱਪਡੇਟ GitHub Actions ਵੱਲੋਂ ਆਪਣੇ ਆਪ ਸੰਭਾਲੇ ਜਾਂਦੇ ਹਨ

## ਅਨੁਵਾਦ ਪ੍ਰਣਾਲੀ

**ਮਹੱਤਵਪੂਰਨ:** ਇਹ ਰਿਪੋਜ਼ਟਰੀ GitHub Actions ਰਾਹੀਂ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦ ਵਰਤਦੀ ਹੈ।

- ਅਨੁਵਾਦ ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਹਨ `/translations/` ਡਾਇਰੈਕਟਰੀ (50+ ਭਾਸ਼ਾਵਾਂ)
- ਇਸ ਵਰਕਫ਼ਲੋ ਰਾਹੀਂ ਸਵੈਚਾਲਿਤ `co-op-translator.yml` ਵਰਕਫ਼ਲੋ
- **ਅਨੁਵਾਦ ਫ਼ਾਈਲਾਂ ਨੂੰ ਹੱਥੀਂ ਸੋਧੋ ਨਾ** - ਇਹ ਮੁੜ ਲਿਖੀਆਂ ਜਾਣਗੀਆਂ
- ਸਿਰਫ਼ ਰੂਟ ਅਤੇ ਮੋਡੀਊਲ ਡਾਇਰੈਕਟਰੀਆਂ ਦੀਆਂ ਅੰਗਰੇਜ਼ੀ ਸਰੋਤ ਫ਼ਾਈਲਾਂ ਸੋਧੋ
- ਪੁਸ਼ ਕਰਨ 'ਤੇ ਅਨੁਵਾਦ ਆਪਣੇ ਆਪ ਬਣਾਏ ਜਾਂਦੇ ਹਨ `main` ਬ੍ਰਾਂਚ

## Foundry Local ਏਕੀਕਰਨ

ਜ਼ਿਆਦਾਤਰ Module08 ਨਮੂਨਿਆਂ ਲਈ Microsoft Foundry Local ਚੱਲਦਾ ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ।

### ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਸੈੱਟਅੱਪ

**Foundry Local ਇੰਸਟਾਲ ਕਰੋ:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK ਇੰਸਟਾਲ ਕਰੋ:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local ਸ਼ੁਰੂ ਕਰਨਾ
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK ਦੀ ਵਰਤੋਂ (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Foundry Local ਦੀ ਪੁਸ਼ਟੀ
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### ਨਮੂਨਿਆਂ ਲਈ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

ਜ਼ਿਆਦਾਤਰ ਨਮੂਨੇ ਇਹ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਵਰਤਦੇ ਹਨ:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**ਨੋਟ**: Foundry Local SDK 2.5.0 ਮੂਲ ਰੂਪ ਵਿੱਚ ਇਨਫ਼ਰੈਂਸ ਨੂੰ ਪ੍ਰਕਿਰਿਆ ਦੇ ਅੰਦਰ ਚਲਾਉਂਦਾ ਹੈ। OpenAI-ਅਨੁਕੂਲ HTTP ਵਰਤਣ ਵਾਲੇ ਨਮੂਨਿਆਂ ਲਈ ਵਿਕਲਪਿਕ ਵੈੱਬ ਸੇਵਾ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਸ਼ੁਰੂ ਕਰਨੀ ਅਤੇ ਇਸ ਦਾ ਦਿੱਤਾ URL ਵਰਤਣਾ ਲਾਜ਼ਮੀ ਹੈ। ਕੈਟਾਲਾਗ ਉਪਨਾਮ ਅਤੇ ਉਪਲਬਧ ਰੂਪ ਹਾਰਡਵੇਅਰ 'ਤੇ ਨਿਰਭਰ ਕਰਦੇ ਹਨ ਅਤੇ ਸਮੇਂ ਨਾਲ ਬਦਲ ਸਕਦੇ ਹਨ। Python ਪੈਕੇਜ Alpha ਵਜੋਂ ਵਰਗੀਕ੍ਰਿਤ ਹੈ; CLI Preview ਹੈ।

## ਬਿਲਡ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ

### ਸਮੱਗਰੀ ਡਿਪਲੌਇਮੈਂਟ

ਇਹ ਰਿਪੋਜ਼ਟਰੀ ਮੁੱਖ ਤੌਰ 'ਤੇ ਦਸਤਾਵੇਜ਼ੀ ਸਮੱਗਰੀ ਹੈ - ਸਮੱਗਰੀ ਲਈ ਬਿਲਡ ਪ੍ਰਕਿਰਿਆ ਦੀ ਲੋੜ ਨਹੀਂ।

### ਨਮੂਨਾ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਉਣਾ

**Electron ਐਪਲੀਕੇਸ਼ਨ (Module08/ਨਮੂਨੇ/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Python ਨਮੂਨੇ:**
ਬਿਲਡ ਪ੍ਰਕਿਰਿਆ ਦੀ ਲੋੜ ਨਹੀਂ - ਨਮੂਨੇ ਸਿੱਧੇ Python ਇੰਟਰਪ੍ਰੀਟਰ ਨਾਲ ਚਲਾਏ ਜਾਂਦੇ ਹਨ।

## ਆਮ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਉਨ੍ਹਾਂ ਦਾ ਨਿਪਟਾਰਾ

> **ਸੁਝਾਅ**: ਵੇਖੋ [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) ਵਿੱਚ ਜਾਣੀਆਂ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਹੱਲ ਦਿੱਤੇ ਹਨ।

### ਗੰਭੀਰ ਸਮੱਸਿਆਵਾਂ (ਕੰਮ ਰੋਕਣ ਵਾਲੀ)

#### Foundry Local ਨਹੀਂ ਚੱਲ ਰਿਹਾ
**ਸਮੱਸਿਆ:** ਕਨੈਕਸ਼ਨ ਦੀਆਂ ਗ਼ਲਤੀਆਂ ਕਾਰਨ ਨਮੂਨੇ ਨਹੀਂ ਚੱਲਦੇ

**ਹੱਲ:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### ਆਮ ਸਮੱਸਿਆਵਾਂ (ਦਰਮਿਆਨੀ)

#### Python ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ
**ਸਮੱਸਿਆ:** ਮੋਡੀਊਲ ਇੰਪੋਰਟ ਦੀਆਂ ਗ਼ਲਤੀਆਂ

**ਹੱਲ:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron ਬਿਲਡ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ
**ਸਮੱਸਿਆ:** npm install ਜਾਂ ਬਿਲਡ ਅਸਫ਼ਲਤਾਵਾਂ

**ਹੱਲ:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### ਵਰਕਫ਼ਲੋ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ (ਮਾਮੂਲੀ)

#### ਅਨੁਵਾਦ ਵਰਕਫ਼ਲੋ ਦੇ ਟਕਰਾਅ
**ਸਮੱਸਿਆ:** ਅਨੁਵਾਦ PR ਦਾ ਤੁਹਾਡੇ ਬਦਲਾਵਾਂ ਨਾਲ ਟਕਰਾਅ

**ਹੱਲ:**
- ਸਿਰਫ਼ ਅੰਗਰੇਜ਼ੀ ਸਰੋਤ ਫ਼ਾਈਲਾਂ ਸੋਧੋ
- ਅਨੁਵਾਦਾਂ ਨੂੰ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦ ਵਰਕਫ਼ਲੋ ਰਾਹੀਂ ਸੰਭਾਲਣ ਦਿਓ
- ਜੇ ਟਕਰਾਅ ਹੋਵੇ, ਤਾਂ ਮਿਲਾਓ `main` ਅਨੁਵਾਦ ਮਿਲਾਏ ਜਾਣ ਤੋਂ ਬਾਅਦ ਆਪਣੀ ਬ੍ਰਾਂਚ ਵਿੱਚ

#### ਮਾਡਲ ਡਾਊਨਲੋਡ ਅਸਫ਼ਲਤਾਵਾਂ
**ਸਮੱਸਿਆ:** Foundry Local ਮਾਡਲ ਡਾਊਨਲੋਡ ਨਹੀਂ ਕਰ ਸਕਦਾ

**ਹੱਲ:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## ਵਾਧੂ ਸਰੋਤ

### ਸਿੱਖਣ ਦੇ ਰਾਹ
- **ਸ਼ੁਰੂਆਤੀ ਪੱਧਰ:** ਮੋਡੀਊਲ 01-02 (7-9 ਘੰਟੇ)
- **ਦਰਮਿਆਨਾ ਪੱਧਰ:** ਮੋਡੀਊਲ 03-04 (9-11 ਘੰਟੇ)
- **ਉੱਨਤ ਪੱਧਰ:** ਮੋਡੀਊਲ 05-07 (12-15 ਘੰਟੇ)
- **ਮਾਹਰ ਪੱਧਰ:** ਮੋਡੀਊਲ 08 (8-10 ਘੰਟੇ)
- **ਵਿਹਾਰਕ ਵਰਕਸ਼ਾਪ:** ਵਰਕਸ਼ਾਪ ਸਮੱਗਰੀ (6-8 ਘੰਟੇ)

### ਮੋਡੀਊਲਾਂ ਦੀ ਮੁੱਖ ਸਮੱਗਰੀ
- **Module01:** EdgeAI ਦੇ ਬੁਨਿਆਦੀ ਸਿਧਾਂਤ ਅਤੇ ਅਸਲ-ਦੁਨੀਆ ਦੇ ਕੇਸ ਅਧਿਐਨ
- **Module02:** ਛੋਟੇ ਭਾਸ਼ਾ ਮਾਡਲ (SLM) ਪਰਿਵਾਰ ਅਤੇ ਆਰਕੀਟੈਕਚਰ
- **Module03:** ਸਥਾਨਕ ਅਤੇ ਕਲਾਉਡ ਡਿਪਲੌਇਮੈਂਟ ਰਣਨੀਤੀਆਂ
- **Module04:** ਕਈ ਫਰੇਮਵਰਕਾਂ ਨਾਲ ਮਾਡਲ ਅਨੁਕੂਲਨ (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - ਉਤਪਾਦਨ ਕਾਰਜ-ਸੰਚਾਲਨ
- **Module06:** AI ਏਜੰਟ ਅਤੇ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ
- **Module07:** ਪਲੇਟਫਾਰਮ-ਵਿਸ਼ੇਸ਼ ਲਾਗੂਕਰਨ
- **Module08:** 10 ਵਿਸਤ੍ਰਿਤ ਨਮੂਨਿਆਂ ਵਾਲਾ Foundry Local ਟੂਲਕਿੱਟ

### ਬਾਹਰੀ ਨਿਰਭਰਤਾਵਾਂ
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI-ਅਨੁਕੂਲ API ਵਾਲਾ ਸਥਾਨਕ AI ਮਾਡਲ ਰਨਟਾਈਮ
  - [ਦਸਤਾਵੇਜ਼](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - ਅਨੁਕੂਲਨ ਫਰੇਮਵਰਕ
- [Microsoft Olive](https://microsoft.github.io/Olive/) - ਮਾਡਲ ਅਨੁਕੂਲਨ ਟੂਲਕਿੱਟ
- [OpenVINO](https://docs.openvino.ai/) - Intel ਦਾ ਅਨੁਕੂਲਨ ਟੂਲਕਿੱਟ

## ਪ੍ਰੋਜੈਕਟ-ਵਿਸ਼ੇਸ਼ ਨੋਟਸ

### Module08 ਨਮੂਨਾ ਐਪਲੀਕੇਸ਼ਨਾਂ

ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ 10 ਵਿਸਤ੍ਰਿਤ ਨਮੂਨਾ ਐਪਲੀਕੇਸ਼ਨਾਂ ਸ਼ਾਮਲ ਹਨ:

1. **01-REST Chat Quickstart** - OpenAI SDK ਦਾ ਬੁਨਿਆਦੀ ਏਕੀਕਰਨ
2. **02-OpenAI SDK Integration** - ਉੱਨਤ SDK ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ
3. **03-Model Discovery & Benchmarking** - ਮਾਡਲ ਤੁਲਨਾ ਟੂਲ
4. **04-Chainlit RAG Application** - ਰੀਟਰੀਵਲ-ਆਗਮੈਂਟਡ ਜਨਰੇਸ਼ਨ
5. **05-Multi-Agent Orchestration** - ਬੁਨਿਆਦੀ ਏਜੰਟ ਤਾਲਮੇਲ
6. **06-Models-as-Tools Router** - ਬੁੱਧੀਮਾਨ ਮਾਡਲ ਰੂਟਿੰਗ
7. **07-Direct API Client** - ਹੇਠਲੇ-ਪੱਧਰ ਦਾ API ਏਕੀਕਰਨ
8. **08-Windows 11 Chat App** - ਮੂਲ Electron ਡੈਸਕਟਾਪ ਐਪਲੀਕੇਸ਼ਨ
9. **09-Advanced Multi-Agent System** - ਗੁੰਝਲਦਾਰ ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ
10. **10-Foundry Tools Framework** - LangChain/Semantic Kernel ਏਕੀਕਰਨ

### ਵਰਕਸ਼ਾਪ ਨਮੂਨਾ ਐਪਲੀਕੇਸ਼ਨਾਂ

ਵਰਕਸ਼ਾਪ ਵਿੱਚ ਵਿਹਾਰਕ ਲਾਗੂਕਰਨਾਂ ਵਾਲੇ 6 ਕ੍ਰਮਵਾਰ ਸੈਸ਼ਨ ਸ਼ਾਮਲ ਹਨ:

1. **ਸੈਸ਼ਨ 01** - Foundry Local ਏਕੀਕਰਨ ਨਾਲ ਚੈਟ ਦੀ ਸ਼ੁਰੂਆਤ
2. **ਸੈਸ਼ਨ 02** - RAGAS ਨਾਲ RAG ਪਾਈਪਲਾਈਨ ਅਤੇ ਮੁਲਾਂਕਣ
3. **ਸੈਸ਼ਨ 03** - ਓਪਨ-ਸੋਰਸ ਮਾਡਲਾਂ ਦੀ ਬੈਂਚਮਾਰਕਿੰਗ
4. **ਸੈਸ਼ਨ 04** - ਮਾਡਲਾਂ ਦੀ ਤੁਲਨਾ ਅਤੇ ਚੋਣ
5. **ਸੈਸ਼ਨ 05** - ਬਹੁ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਸਿਸਟਮ
6. **ਸੈਸ਼ਨ 06** - ਮਾਡਲ ਰੂਟਿੰਗ ਅਤੇ ਪਾਈਪਲਾਈਨ ਪ੍ਰਬੰਧਨ

ਹਰ ਨਮੂਨਾ Foundry Local ਨਾਲ ਐਜ AI ਵਿਕਾਸ ਦੇ ਵੱਖ-ਵੱਖ ਪੱਖਾਂ ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ।

### ਕਾਰਗੁਜ਼ਾਰੀ ਸੰਬੰਧੀ ਵਿਚਾਰ

- SLM ਨੂੰ ਐਜ ਡਿਪਲੌਇਮੈਂਟ ਲਈ ਅਨੁਕੂਲਿਤ ਕੀਤਾ ਗਿਆ ਹੈ (2-16GB RAM)
- ਸਥਾਨਕ ਇਨਫ਼ਰੈਂਸ ਨਾਲ 50-500ms ਵਿੱਚ ਜਵਾਬ ਮਿਲਦੇ ਹਨ
- ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਤਕਨੀਕਾਂ 85% ਕਾਰਗੁਜ਼ਾਰੀ ਬਰਕਰਾਰ ਰੱਖਦਿਆਂ ਆਕਾਰ ਵਿੱਚ 75% ਕਮੀ ਲਿਆਉਂਦੀਆਂ ਹਨ
- ਸਥਾਨਕ ਮਾਡਲਾਂ ਨਾਲ ਰੀਅਲ-ਟਾਈਮ ਗੱਲਬਾਤ ਦੀ ਸਮਰੱਥਾ

### ਸੁਰੱਖਿਆ ਅਤੇ ਗੋਪਨੀਯਤਾ

- ਸਾਰੀ ਪ੍ਰੋਸੈਸਿੰਗ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਹੁੰਦੀ ਹੈ - ਕੋਈ ਡਾਟਾ ਕਲਾਊਡ 'ਤੇ ਨਹੀਂ ਭੇਜਿਆ ਜਾਂਦਾ
- ਗੋਪਨੀਯਤਾ-ਸੰਵੇਦਨਸ਼ੀਲ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ ਢੁੱਕਵਾਂ (ਸਿਹਤ ਸੰਭਾਲ, ਵਿੱਤ)
- ਡਾਟਾ ਸਰਵਭੌਮਤਾ ਦੀਆਂ ਲੋੜਾਂ ਪੂਰੀਆਂ ਕਰਦਾ ਹੈ
- Foundry Local ਪੂਰੀ ਤਰ੍ਹਾਂ ਸਥਾਨਕ ਹਾਰਡਵੇਅਰ 'ਤੇ ਚੱਲਦਾ ਹੈ

## ਮਦਦ ਪ੍ਰਾਪਤ ਕਰੋ

### ਦਸਤਾਵੇਜ਼

- **ਮੁੱਖ README**: [README.md](README.md) - ਰਿਪੋਜ਼ਟਰੀ ਬਾਰੇ ਜਾਣਕਾਰੀ ਅਤੇ ਸਿੱਖਣ ਦੇ ਰਸਤੇ
- **ਅਧਿਐਨ ਗਾਈਡ**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - ਸਿੱਖਣ ਦੇ ਸਰੋਤ ਅਤੇ ਸਮਾਂ-ਰੇਖਾ
- **ਸਹਾਇਤਾ**: [SUPPORT.md](SUPPORT.md) - ਮਦਦ ਪ੍ਰਾਪਤ ਕਰਨ ਦਾ ਤਰੀਕਾ
- **ਸੁਰੱਖਿਆ**: [SECURITY.md](SECURITY.md) - ਸੁਰੱਖਿਆ ਸਮੱਸਿਆਵਾਂ ਦੀ ਰਿਪੋਰਟ ਕਰਨਾ

### ਕਮਿਊਨਿਟੀ ਸਹਾਇਤਾ

- **GitHub Issues**: [ਬੱਗਾਂ ਦੀ ਰਿਪੋਰਟ ਕਰੋ ਜਾਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਬੇਨਤੀ ਕਰੋ](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [ਸਵਾਲ ਪੁੱਛੋ ਅਤੇ ਵਿਚਾਰ ਸਾਂਝੇ ਕਰੋ](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Local ਨਾਲ ਤਕਨੀਕੀ ਸਮੱਸਿਆਵਾਂ](https://github.com/microsoft/Foundry-Local/issues)

### ਸੰਪਰਕ

- **ਦੇਖਭਾਲਕਰਤਾ**: ਵੇਖੋ [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **ਸੁਰੱਖਿਆ ਸਮੱਸਿਆਵਾਂ**: ਵਿੱਚ ਜ਼ਿੰਮੇਵਾਰ ਖੁਲਾਸੇ ਦੀ ਪ੍ਰਕਿਰਿਆ ਦੀ ਪਾਲਣਾ ਕਰੋ [SECURITY.md](SECURITY.md)
- **Microsoft Support**: ਐਂਟਰਪ੍ਰਾਈਜ਼ ਸਹਾਇਤਾ ਲਈ, Microsoft ਗਾਹਕ ਸੇਵਾ ਨਾਲ ਸੰਪਰਕ ਕਰੋ

### ਵਾਧੂ ਸਰੋਤ

- **Microsoft Learn**: [AI ਅਤੇ ਮਸ਼ੀਨ ਲਰਨਿੰਗ ਦੇ ਸਿੱਖਣ ਵਾਲੇ ਰਸਤੇ](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local ਦਸਤਾਵੇਜ਼**: [ਅਧਿਕਾਰਤ ਦਸਤਾਵੇਜ਼](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **ਕਮਿਊਨਿਟੀ ਨਮੂਨੇ**: ਵੇਖੋ [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) ਕਮਿਊਨਿਟੀ ਦੇ ਯੋਗਦਾਨਾਂ ਲਈ

---

**ਇਹ ਐਜ AI ਵਿਕਾਸ ਸਿਖਾਉਣ 'ਤੇ ਕੇਂਦ੍ਰਿਤ ਇੱਕ ਵਿਦਿਅਕ ਰਿਪੋਜ਼ਟਰੀ ਹੈ। ਯੋਗਦਾਨ ਦਾ ਮੁੱਖ ਤਰੀਕਾ ਵਿਦਿਅਕ ਸਮੱਗਰੀ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣਾ ਅਤੇ ਜੋੜਨਾ ਹੈ/ਐਜ AI ਸੰਕਲਪਾਂ ਦਾ ਪ੍ਰਦਰਸ਼ਨ ਕਰਨ ਵਾਲੀਆਂ ਨਮੂਨਾ ਐਪਲੀਕੇਸ਼ਨਾਂ ਨੂੰ ਹੋਰ ਬਿਹਤਰ ਬਣਾਉਣਾ.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->