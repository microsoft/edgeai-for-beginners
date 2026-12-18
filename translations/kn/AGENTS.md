# AGENTS.md

> **ಆರಂಭಿಕರಿಗಾಗಿ EdgeAIಗೆ ಕೊಡುಗೆ ನೀಡುವ ಡೆವಲಪರ್ ಮಾರ್ಗದರ್ಶಿ**
> 
> ಈ ರೆಪೊಸಿಟರಿಯೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವ ಡೆವಲಪರ್‌ಗಳು, AI ಏಜೆಂಟ್‌ಗಳು ಮತ್ತು ಕೊಡುಗೆದಾರರಿಗಾಗಿ ಈ ದಸ್ತಾವೇಜು ಸಮಗ್ರ ಮಾಹಿತಿಯನ್ನು ಒದಗಿಸುತ್ತದೆ. ಇದು ಸೆಟಪ್, ಅಭಿವೃದ್ಧಿ ಕಾರ್ಯಪ್ರವಾಹಗಳು, ಪರೀಕ್ಷೆ ಮತ್ತು ಉತ್ತಮ ಅಭ್ಯಾಸಗಳನ್ನು ಒಳಗೊಂಡಿದೆ.
> 
> **ಕೊನೆಯದಾಗಿ ನವೀಕರಿಸಿದ್ದು**: ಡಿಸೆಂಬರ್ 12, 2026 | **ದಸ್ತಾವೇಜಿನ ಆವೃತ್ತಿ**: 3.1

## ವಿಷಯಸೂಚಿ

- [ಪ್ರಾಜೆಕ್ಟ್ ಅವಲೋಕನ](#project-overview)
- [ರೆಪೊಸಿಟರಿ ರಚನೆ](#repository-structure)
- [ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು](#prerequisites)
- [ಸೆಟಪ್ ಆಜ್ಞೆಗಳು](#setup-commands)
- [ಅಭಿವೃದ್ಧಿ ಕಾರ್ಯಪ್ರವಾಹ](#development-workflow)
- [ಪರೀಕ್ಷಾ ಸೂಚನೆಗಳು](#testing-instructions)
- [ಕೋಡ್ ಶೈಲಿ ಮಾರ್ಗಸೂಚಿಗಳು](#code-style-guidelines)
- [ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ಮಾರ್ಗಸೂಚಿಗಳು](#pull-request-guidelines)
- [ಅನುವಾದ ವ್ಯವಸ್ಥೆ](#translation-system)
- [Foundry Local ಏಕೀಕರಣ](#foundry-local-integration)
- [ಬಿಲ್ಡ್ ಮತ್ತು ನಿಯೋಜನೆ](#build-and-deployment)
- [ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ದೋಷನಿವಾರಣೆ](#common-issues-and-troubleshooting)
- [ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು](#additional-resources)
- [ಪ್ರಾಜೆಕ್ಟ್-ನಿರ್ದಿಷ್ಟ ಟಿಪ್ಪಣಿಗಳು](#project-specific-notes)
- [ಸಹಾಯ ಪಡೆಯಿರಿ](#getting-help)

## ಪ್ರಾಜೆಕ್ಟ್ ಅವಲೋಕನ

EdgeAI for Beginners ಎಂಬುದು Small Language Models ಬಳಸಿ Edge AI ಅಭಿವೃದ್ಧಿಯನ್ನು ಕಲಿಸುವ ಸಮಗ್ರ ಶೈಕ್ಷಣಿಕ ರೆಪೊಸಿಟರಿಯಾಗಿದೆ (SLMಗಳು). ಈ ಕೋರ್ಸ್‌ನಲ್ಲಿ EdgeAI ಮೂಲಭೂತ ಅಂಶಗಳು, ಮಾದರಿ ನಿಯೋಜನೆ, ಆಪ್ಟಿಮೈಸೇಶನ್ ತಂತ್ರಗಳು ಮತ್ತು Microsoft Foundry Local ಹಾಗೂ ವಿವಿಧ AI ಫ್ರೇಮ್‌ವರ್ಕ್‌ಗಳನ್ನು ಬಳಸುವ ಉತ್ಪಾದನೆಗೆ ಸಿದ್ಧವಾದ ಅನುಷ್ಠಾನಗಳನ್ನು ಒಳಗೊಂಡಿದೆ.

**ಪ್ರಮುಖ ತಂತ್ರಜ್ಞಾನಗಳು:**
- ಸಾಮಾನ್ಯ ಮಾದರಿಗಳಿಗೆ Python 3.8+; Foundry Local SDK ಮಾದರಿಗಳಿಗೆ Python 3.11+
- .NET C# (AI/ML ಮಾದರಿಗಳು)
- JavaScript/Electron ಜೊತೆಗೆ Node.js (ಡೆಸ್ಕ್‌ಟಾಪ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗಾಗಿ)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI ಫ್ರೇಮ್‌ವರ್ಕ್‌ಗಳು: LangChain, Semantic Kernel, Chainlit
- ಮಾದರಿ ಆಪ್ಟಿಮೈಸೇಶನ್: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**ರೆಪೊಸಿಟರಿ ಪ್ರಕಾರ:** 8 ಮಾಡ್ಯೂಲ್‌ಗಳು ಮತ್ತು 10 ಸಮಗ್ರ ಮಾದರಿ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ಹೊಂದಿರುವ ಶೈಕ್ಷಣಿಕ ವಿಷಯದ ರೆಪೊಸಿಟರಿ

**ವಾಸ್ತುಶಿಲ್ಪ:** ಎಡ್ಜ್ AI ನಿಯೋಜನೆ ಮಾದರಿಗಳನ್ನು ತೋರಿಸುವ ಪ್ರಾಯೋಗಿಕ ಮಾದರಿಗಳೊಂದಿಗೆ ಬಹು-ಮಾಡ್ಯೂಲ್ ಕಲಿಕಾ ಪಥ

## ರೆಪೊಸಿಟರಿ ರಚನೆ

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

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

### ಅಗತ್ಯವಿರುವ ಪರಿಕರಗಳು

- **Python 3.11+** - Foundry Local SDK 2.5.0 ಮಾದರಿಗಳಿಗಾಗಿ; ಇತರ ಉದಾಹರಣೆಗಳಿಗೆ ತಮ್ಮದೇ ಆದ ಅವಶ್ಯಕತೆಗಳಿರಬಹುದು
- **Node.js 16+** - Electron ಮಾದರಿ ಅಪ್ಲಿಕೇಶನ್‌ಗಾಗಿ
- **Git** - ಆವೃತ್ತಿ ನಿಯಂತ್ರಣಕ್ಕಾಗಿ
- **Microsoft Foundry Local** - AI ಮಾದರಿಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಚಲಾಯಿಸಲು

### ಶಿಫಾರಸು ಮಾಡಲಾದ ಪರಿಕರಗಳು

- **Visual Studio Code** - Python, Jupyter ಮತ್ತು Pylance ವಿಸ್ತರಣೆಗಳೊಂದಿಗೆ
- **Windows Terminal** - ಉತ್ತಮ ಆಜ್ಞಾ ಸಾಲಿನ ಅನುಭವಕ್ಕಾಗಿ (Windows ಬಳಕೆದಾರರು)
- **Docker** - ಕಂಟೇನರ್ ಆಧಾರಿತ ಅಭಿವೃದ್ಧಿಗಾಗಿ (ಐಚ್ಛಿಕ)

### ಸಿಸ್ಟಮ್ ಅವಶ್ಯಕತೆಗಳು

- **RAM**: ಕನಿಷ್ಠ 8GB; ಬಹು-ಮಾದರಿ ಸನ್ನಿವೇಶಗಳಿಗೆ 16GB+ ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ
- **ಸಂಗ್ರಹಣೆ**: ಮಾದರಿಗಳು ಮತ್ತು ಅವಲಂಬನೆಗಳಿಗಾಗಿ 10GB+ ಖಾಲಿ ಸ್ಥಳ
- **OS**: Windows 10/11, macOS 11+ ಅಥವಾ Linux (Ubuntu 20.04+)
- **ಹಾರ್ಡ್‌ವೇರ್**: AVX2 ಬೆಂಬಲವಿರುವ CPU; GPU (CUDA, Qualcomm NPU) ಐಚ್ಛಿಕವಾದರೂ ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ

### ಪೂರ್ವಜ್ಞಾನ ಅವಶ್ಯಕತೆಗಳು

- Python ಪ್ರೋಗ್ರಾಮಿಂಗ್‌ನ ಮೂಲಭೂತ ತಿಳುವಳಿಕೆ
- ಆಜ್ಞಾ ಸಾಲಿನ ಇಂಟರ್‌ಫೇಸ್‌ಗಳ ಪರಿಚಯ
- AI/ML ಪರಿಕಲ್ಪನೆಗಳ ತಿಳುವಳಿಕೆ (ಮಾದರಿ ಅಭಿವೃದ್ಧಿಗಾಗಿ)
- Git ಕಾರ್ಯಪ್ರವಾಹಗಳು ಮತ್ತು ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ಪ್ರಕ್ರಿಯೆಗಳು

## ಸೆಟಪ್ ಆಜ್ಞೆಗಳು

### ರೆಪೊಸಿಟರಿ ಸೆಟಪ್

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python ಮಾದರಿ ಸೆಟಪ್ (Module08 ಮತ್ತು Workshop ಮಾದರಿಗಳು)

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

### Node.js ಮಾದರಿ ಸೆಟಪ್ (ಮಾದರಿ 08 - Windows ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್)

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

### Foundry Local ಸೆಟಪ್

ಮಾದರಿಗಳನ್ನು ಚಲಾಯಿಸಲು Foundry Local ಅಗತ್ಯವಿದೆ. ಅಧಿಕೃತ ರೆಪೊಸಿಟರಿಯಿಂದ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ ಸ್ಥಾಪಿಸಿ:

**ಸ್ಥಾಪನೆ:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **ಕೈಯಾರೆ**: ಇಲ್ಲಿಂದ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ [ಬಿಡುಗಡೆಗಳ ಪುಟ](https://github.com/microsoft/Foundry-Local/releases)

**ತ್ವರಿತ ಆರಂಭ:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**ಟಿಪ್ಪಣಿ**: ನಿಮ್ಮ ಹಾರ್ಡ್‌ವೇರ್‌ಗೆ ಸೂಕ್ತವಾದ ಮಾದರಿ ರೂಪಾಂತರವನ್ನು Foundry Local ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಆಯ್ಕೆಮಾಡುತ್ತದೆ (CUDA GPU, Qualcomm NPU ಅಥವಾ CPU).

### GA ಸ್ಥಿತಿ ಮತ್ತು API ಮಾರ್ಗದರ್ಶನ

- Microsoft Foundry Local ಸಾಮಾನ್ಯ ಲಭ್ಯತೆಯನ್ನು ತಲುಪಿದೆ ಎಂದು ಘೋಷಿಸಿದೆ; ಆದರೆ ಪ್ರತಿಯೊಂದು SDK ಅಥವಾ ಪರಿಕರಕ್ಕೂ ಅದೇ ಜೀವನಚಕ್ರವಿದೆ ಎಂದು ಭಾವಿಸಬೇಡಿ. 2026-12-13ರಂತೆ, ಇತ್ತೀಚಿನ Python ಪ್ಯಾಕೇಜ್ `foundry-local-sdk` 2.5.0 ಅನ್ನು PyPIಯಲ್ಲಿ Alpha ಎಂದು ವರ್ಗೀಕರಿಸಲಾಗಿದೆ; ಹಿಂದಿನ 1.2.4 ಪ್ಯಾಕೇಜ್ ಕೂಡ Alpha ಎಂದು ವರ್ಗೀಕರಿಸಲಾಗಿದೆ. ಈ ಮಾದರಿಗಳಿಗಾಗಿ ನಿಗದಿಪಡಿಸಿದ 2.5.0 ಪ್ಯಾಕೇಜ್ ಬಳಸಿ, ಆದರೆ ಅಧಿಕೃತ ಪ್ಯಾಕೇಜ್ ಮೆಟಾಡೇಟಾ GA ಬಿಡುಗಡೆಯನ್ನು ಗುರುತಿಸುವವರೆಗೆ ಅದರ Python APIಯನ್ನು Alpha ಎಂದು ವಿವರಿಸಿ.
- Microsoft Learnನಲ್ಲಿ Foundry Local CLI Preview ಹಂತದಲ್ಲಿದೆ. ಇತ್ತೀಚಿನ CLI ಬಿಡುಗಡೆಯು `cli-preview-0.14.0`; CLI ಸೂಚನೆಗಳನ್ನು Preview ಎಂದು ವಿವರಿಸಿ, GA ಎಂದು ಅಲ್ಲ.
- ಕೋರ್ಸ್‌ನ Azure ಕ್ಲೌಡ್ ಉದಾಹರಣೆಗಳು ಸಾಮಾನ್ಯ ಲಭ್ಯತೆಯಲ್ಲಿರುವ Microsoft Foundry Models v1 OpenAI-ಹೊಂದಾಣಿಕೆಯ APIಯನ್ನು ಬಳಸುತ್ತವೆ. ಬೇಸ್ URL ಅನ್ನು ಹೀಗೆ ಹೊಂದಿಸಿ `<resource-endpoint>/openai/v1/`; ದಿನಾಂಕವನ್ನು ಸೂಚಿಸುವ `api-version` ಪ್ಯಾರಾಮೀಟರ್ ಸೇರಿಸಬೇಡಿ. ಕೋರ್ಸ್ ಪ್ರಸ್ತುತ `azure-ai-projects`ಅನ್ನು ಬಳಸುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಬಳಸದ ಅವಲಂಬನೆಯಾಗಿ ಅದನ್ನು ಸೇರಿಸಬೇಡಿ.
- ಕೋರ್ಸ್ ಪರಿಸರಗಳಲ್ಲಿನ Python OpenAI ಕ್ಲೈಂಟ್‌ನ ಕನಿಷ್ಠ ಆವೃತ್ತಿ `3.68.0`ಆಗಿದೆ. requirements ಫೈಲ್‌ಗಳು ಮತ್ತು ನೋಟ್‌ಬುಕ್ ಸ್ಥಾಪನಾ ಸೆಲ್‌ಗಳಾದ್ಯಂತ ಆ ಕನಿಷ್ಠ ಆವೃತ್ತಿಯನ್ನು ಹೊಂದಾಣಿಕೆಯಲ್ಲಿ ಇರಿಸಿ.

ಅಧಿಕೃತ ಸ್ಥಿತಿ ಉಲ್ಲೇಖಗಳು:

- [Foundry Local GA ಘೋಷಣೆ](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPIಯಲ್ಲಿನ Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI ಉಲ್ಲೇಖ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API ಜೀವನಚಕ್ರ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPIಯಲ್ಲಿನ OpenAI Python SDK](https://pypi.org/project/openai/)

## ಅಭಿವೃದ್ಧಿ ಕಾರ್ಯಪ್ರವಾಹ

### ವಿಷಯ ಅಭಿವೃದ್ಧಿ

ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಮುಖ್ಯವಾಗಿ **Markdown ಶೈಕ್ಷಣಿಕ ವಿಷಯವಿದೆ**. ಬದಲಾವಣೆಗಳನ್ನು ಮಾಡುವಾಗ:

1. ಸೂಕ್ತ ಮಾಡ್ಯೂಲ್ ಡೈರೆಕ್ಟರಿಗಳಲ್ಲಿರುವ `.md` ಫೈಲ್‌ಗಳನ್ನು ಸಂಪಾದಿಸಿ
2. ಈಗಿರುವ ಫಾರ್ಮ್ಯಾಟಿಂಗ್ ಮಾದರಿಗಳನ್ನು ಅನುಸರಿಸಿ
3. ಕೋಡ್ ಉದಾಹರಣೆಗಳು ನಿಖರವಾಗಿವೆ ಮತ್ತು ಪರೀಕ್ಷಿಸಲ್ಪಟ್ಟಿವೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿ
4. ಅಗತ್ಯವಿದ್ದರೆ ಅನುಗುಣವಾದ ಅನುವಾದಿತ ವಿಷಯವನ್ನು ನವೀಕರಿಸಿ (ಅಥವಾ ಅದನ್ನು ಸ್ವಯಂಚಾಲಿತ ಪ್ರಕ್ರಿಯೆಗೆ ಬಿಡಿ)

### ಮಾದರಿ ಅಪ್ಲಿಕೇಶನ್ ಅಭಿವೃದ್ಧಿ

Module08 Python ಮಾದರಿಗಳಿಗಾಗಿ (ಮಾದರಿಗಳು 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop Python ಮಾದರಿಗಳಿಗಾಗಿ:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron ಮಾದರಿಗಾಗಿ (ಮಾದರಿ 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### ಮಾದರಿ ಅಪ್ಲಿಕೇಶನ್‌ಗಳ ಪರೀಕ್ಷೆ

Python ಮಾದರಿಗಳಿಗೆ ಸ್ವಯಂಚಾಲಿತ ಪರೀಕ್ಷೆಗಳಿಲ್ಲ; ಆದರೆ ಅವುಗಳನ್ನು ಚಲಾಯಿಸುವ ಮೂಲಕ ಮಾನ್ಯಗೊಳಿಸಬಹುದು:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron ಮಾದರಿಯಲ್ಲಿ ಪರೀಕ್ಷಾ ಮೂಲಸೌಕರ್ಯವಿದೆ:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## ಪರೀಕ್ಷಾ ಸೂಚನೆಗಳು

### ವಿಷಯ ಮಾನ್ಯೀಕರಣ

ರೆಪೊಸಿಟರಿಯು ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದ ಕಾರ್ಯಪ್ರವಾಹಗಳನ್ನು ಬಳಸುತ್ತದೆ. ಅನುವಾದಗಳಿಗೆ ಕೈಯಾರೆ ಪರೀಕ್ಷಿಸುವ ಅಗತ್ಯವಿಲ್ಲ.

**ವಿಷಯ ಬದಲಾವಣೆಗಳಿಗೆ ಕೈಯಾರೆ ಮಾನ್ಯೀಕರಣ:**
1. ಮುನ್ನೋಟದಲ್ಲಿ ವೀಕ್ಷಿಸುವ ಮೂಲಕ Markdown ರೆಂಡರಿಂಗ್ ಪರಿಶೀಲಿಸಿ `.md` ಫೈಲ್‌ಗಳನ್ನು
2. ಎಲ್ಲಾ ಲಿಂಕ್‌ಗಳು ಮಾನ್ಯ ಗುರಿಗಳಿಗೆ ಕೊಂಡೊಯ್ಯುತ್ತವೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿ
3. ದಸ್ತಾವೇಜಿನಲ್ಲಿ ಸೇರಿಸಿರುವ ಯಾವುದೇ ಕೋಡ್ ತುಣುಕುಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ
4. ಚಿತ್ರಗಳು ಸರಿಯಾಗಿ ಲೋಡ್ ಆಗುತ್ತವೆ ಎಂಬುದನ್ನು ಪರಿಶೀಲಿಸಿ

### ಮಾದರಿ ಅಪ್ಲಿಕೇಶನ್ ಪರೀಕ್ಷೆ

**Module08/ಮಾದರಿಗಳು/08 (Electron ಅಪ್ಲಿಕೇಶನ್) ಸಮಗ್ರ ಪರೀಕ್ಷೆಯನ್ನು ಹೊಂದಿದೆ:**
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

**Python ಮಾದರಿಗಳನ್ನು ಕೈಯಾರೆ ಪರೀಕ್ಷಿಸಬೇಕು:**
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

## ಕೋಡ್ ಶೈಲಿ ಮಾರ್ಗಸೂಚಿಗಳು

### Markdown ವಿಷಯ

- ಶೀರ್ಷಿಕೆಗಳ ಕ್ರಮಾನುಗತವನ್ನು ಸ್ಥಿರವಾಗಿ ಬಳಸಿ (# ಶೀರ್ಷಿಕೆಗಾಗಿ, ## ಮುಖ್ಯ ವಿಭಾಗಗಳಿಗಾಗಿ, ### ಉಪವಿಭಾಗಗಳಿಗಾಗಿ)
- ಭಾಷಾ ಸೂಚಕಗಳಿರುವ ಕೋಡ್ ಬ್ಲಾಕ್‌ಗಳನ್ನು ಸೇರಿಸಿ: ```python, ```bash, ```javascript
- ಕೋಷ್ಟಕಗಳು, ಪಟ್ಟಿಗಳು ಮತ್ತು ಒತ್ತಿಹೇಳುವಿಕೆಗಳಿಗೆ ಈಗಿರುವ ಫಾರ್ಮ್ಯಾಟಿಂಗ್ ಅನುಸರಿಸಿ
- ಸಾಲುಗಳನ್ನು ಓದಲು ಸುಲಭವಾಗಿರಿಸಿ (ಸುಮಾರು ~80-100 ಅಕ್ಷರಗಳ ಗುರಿ ಇರಲಿ, ಆದರೆ ಇದು ಕಟ್ಟುನಿಟ್ಟಿನ ನಿಯಮವಲ್ಲ)
- ಆಂತರಿಕ ಉಲ್ಲೇಖಗಳಿಗೆ ಸಂಬಂಧಿತ ಲಿಂಕ್‌ಗಳನ್ನು ಬಳಸಿ

### Python ಕೋಡ್ ಶೈಲಿ

- PEP 8 ನಿಯಮಾವಳಿಗಳನ್ನು ಅನುಸರಿಸಿ
- ಸೂಕ್ತವಾದಲ್ಲಿ ಟೈಪ್ ಹಿಂಟ್‌ಗಳನ್ನು ಬಳಸಿ
- ಫಂಕ್ಷನ್‌ಗಳು ಮತ್ತು ಕ್ಲಾಸ್‌ಗಳಿಗೆ ಡಾಕ್‌ಸ್ಟ್ರಿಂಗ್‌ಗಳನ್ನು ಸೇರಿಸಿ
- ಅರ್ಥಪೂರ್ಣ ವೇರಿಯಬಲ್ ಹೆಸರುಗಳನ್ನು ಬಳಸಿ
- ಫಂಕ್ಷನ್‌ಗಳನ್ನು ನಿರ್ದಿಷ್ಟ ಕಾರ್ಯಕ್ಕೆ ಸೀಮಿತವಾಗಿಸಿ ಸಂಕ್ಷಿಪ್ತವಾಗಿರಿಸಿ

### JavaScript/Node.js ಕೋಡ್ ಶೈಲಿ

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**ಪ್ರಮುಖ ನಿಯಮಾವಳಿಗಳು:**
- ಮಾದರಿ 08ರಲ್ಲಿ ESLint ಸಂರಚನೆ ಒದಗಿಸಲಾಗಿದೆ
- ಕೋಡ್ ಫಾರ್ಮ್ಯಾಟಿಂಗ್‌ಗಾಗಿ Prettier
- ಆಧುನಿಕ ES6+ ಸಿಂಟ್ಯಾಕ್ಸ್ ಬಳಸಿ
- ಕೋಡ್‌ಬೇಸ್‌ನಲ್ಲಿರುವ ಮಾದರಿಗಳನ್ನು ಅನುಸರಿಸಿ

## ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ಮಾರ್ಗಸೂಚಿಗಳು

### ಕೊಡುಗೆ ನೀಡುವ ಕಾರ್ಯಪ್ರವಾಹ

1. **ರೆಪೊಸಿಟರಿಯನ್ನು ಫೋರ್ಕ್ ಮಾಡಿ** ಇಂದ ಹೊಸ ಬ್ರಾಂಚ್ ರಚಿಸಿ `main`
2. **ನಿಮ್ಮ ಬದಲಾವಣೆಗಳನ್ನು ಮಾಡಿ** ಕೋಡ್ ಶೈಲಿ ಮಾರ್ಗಸೂಚಿಗಳನ್ನು ಅನುಸರಿಸಿ
3. **ಸಮಗ್ರವಾಗಿ ಪರೀಕ್ಷಿಸಿ** ಮೇಲಿನ ಪರೀಕ್ಷಾ ಸೂಚನೆಗಳನ್ನು ಬಳಸಿ
4. **ಸ್ಪಷ್ಟ ಸಂದೇಶಗಳೊಂದಿಗೆ ಕಮಿಟ್ ಮಾಡಿ** conventional commits ಸ್ವರೂಪವನ್ನು ಅನುಸರಿಸಿ
5. **ನಿಮ್ಮ ಫೋರ್ಕ್‌ಗೆ ಪುಷ್ ಮಾಡಿ** ಮತ್ತು ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ರಚಿಸಿ
6. **ಪ್ರತಿಕ್ರಿಯೆಗೆ ಉತ್ತರಿಸಿ** ಪರಿಶೀಲನೆಯ ಸಂದರ್ಭದಲ್ಲಿ ನಿರ್ವಾಹಕರಿಂದ ಬರುವ ಪ್ರತಿಕ್ರಿಯೆಗೆ

### ಬ್ರಾಂಚ್ ಹೆಸರಿಸುವ ನಿಯಮಾವಳಿ

- `feature/<module>-<description>` - ಹೊಸ ವೈಶಿಷ್ಟ್ಯಗಳು ಅಥವಾ ವಿಷಯಕ್ಕಾಗಿ
- `fix/<module>-<description>` - ದೋಷ ಪರಿಹಾರಗಳಿಗಾಗಿ
- `docs/<description>` - ದಸ್ತಾವೇಜು ಸುಧಾರಣೆಗಳಿಗಾಗಿ
- `refactor/<description>` - ಕೋಡ್ ಮರುರಚನೆಗಾಗಿ

### ಕಮಿಟ್ ಸಂದೇಶದ ಸ್ವರೂಪ

ಇದನ್ನು ಅನುಸರಿಸಿ [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**ಉದಾಹರಣೆಗಳು:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### ಶೀರ್ಷಿಕೆಯ ಸ್ವರೂಪ
```
[ModuleXX] Brief description of change
```
ಅಥವಾ
```
[Module08/samples/XX] Description for sample changes
```

### ನಡವಳಿಕೆ ಸಂಹಿತೆ

ಎಲ್ಲಾ ಕೊಡುಗೆದಾರರು ಇದನ್ನು ಪಾಲಿಸಬೇಕು [Microsoft Open Source ನಡವಳಿಕೆ ಸಂಹಿತೆ](https://opensource.microsoft.com/codeofconduct/). ಪರಿಶೀಲಿಸಿ [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ಕೊಡುಗೆ ನೀಡುವ ಮೊದಲು.

### ಸಲ್ಲಿಸುವ ಮೊದಲು

**ವಿಷಯ ಬದಲಾವಣೆಗಳಿಗಾಗಿ:**
- ಬದಲಾಯಿಸಿದ ಎಲ್ಲಾ Markdown ಫೈಲ್‌ಗಳ ಮುನ್ನೋಟ ವೀಕ್ಷಿಸಿ
- ಲಿಂಕ್‌ಗಳು ಮತ್ತು ಚಿತ್ರಗಳು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿ
- ಟೈಪೊಗಳು ಮತ್ತು ವ್ಯಾಕರಣ ದೋಷಗಳಿಗಾಗಿ ಪರಿಶೀಲಿಸಿ

**ಮಾದರಿ ಕೋಡ್ ಬದಲಾವಣೆಗಳಿಗಾಗಿ (Module08/ಮಾದರಿಗಳು/08):**
```bash
npm run lint
npm test
```

**Python ಮಾದರಿ ಬದಲಾವಣೆಗಳಿಗಾಗಿ:**
- ಮಾದರಿಯು ಯಶಸ್ವಿಯಾಗಿ ಚಲಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ಪರೀಕ್ಷಿಸಿ
- ದೋಷ ನಿರ್ವಹಣೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿ
- Foundry Local ಜೊತೆಗಿನ ಹೊಂದಾಣಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

### ಪರಿಶೀಲನಾ ಪ್ರಕ್ರಿಯೆ

- ಶೈಕ್ಷಣಿಕ ವಿಷಯದ ನಿಖರತೆ ಮತ್ತು ಸ್ಪಷ್ಟತೆಯನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ
- ಕೋಡ್ ಮಾದರಿಗಳ ಕಾರ್ಯನಿರ್ವಹಣೆಯನ್ನು ಪರೀಕ್ಷಿಸಲಾಗುತ್ತದೆ
- GitHub Actions ಮೂಲಕ ಅನುವಾದ ನವೀಕರಣಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ನಿರ್ವಹಿಸಲಾಗುತ್ತದೆ

## ಅನುವಾದ ವ್ಯವಸ್ಥೆ

**ಮುಖ್ಯ:** ಈ ರೆಪೊಸಿಟರಿಯು GitHub Actions ಮೂಲಕ ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದವನ್ನು ಬಳಸುತ್ತದೆ.

- ಅನುವಾದಗಳು ಈ `/translations/` ಡೈರೆಕ್ಟರಿಯಲ್ಲಿವೆ (50+ ಭಾಷೆಗಳು)
- ಈ ಕಾರ್ಯಪ್ರವಾಹದ ಮೂಲಕ `co-op-translator.yml` ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸಲಾಗಿದೆ
- **ಅನುವಾದ ಫೈಲ್‌ಗಳನ್ನು ಕೈಯಾರೆ ಸಂಪಾದಿಸಬೇಡಿ** - ಅವುಗಳ ಮೇಲೆ ಬದಲಾವಣೆಗಳನ್ನು ಮರುಬರೆಯಲಾಗುತ್ತದೆ
- ರೂಟ್ ಮತ್ತು ಮಾಡ್ಯೂಲ್ ಡೈರೆಕ್ಟರಿಗಳಲ್ಲಿನ ಇಂಗ್ಲಿಷ್ ಮೂಲ ಫೈಲ್‌ಗಳನ್ನು ಮಾತ್ರ ಸಂಪಾದಿಸಿ
- ಅನುವಾದಗಳನ್ನು ಪುಷ್ ಮಾಡಿದಾಗ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ರಚಿಸಲಾಗುತ್ತದೆ `main` ಬ್ರಾಂಚ್‌ಗೆ

## Foundry Local ಏಕೀಕರಣ

ಹೆಚ್ಚಿನ Module08 ಮಾದರಿಗಳಿಗೆ Microsoft Foundry Local ಚಾಲನೆಯಲ್ಲಿರಬೇಕು.

### ಸ್ಥಾಪನೆ ಮತ್ತು ಸೆಟಪ್

**Foundry Local ಸ್ಥಾಪಿಸಿ:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK ಸ್ಥಾಪಿಸಿ:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local ಪ್ರಾರಂಭಿಸಲಾಗುತ್ತಿದೆ
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK ಬಳಕೆ (Python)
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

### Foundry Local ಪರಿಶೀಲನೆ
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### ಮಾದರಿಗಳಿಗಾಗಿ ಪರಿಸರ ಚರಗಳು

ಹೆಚ್ಚಿನ ಮಾದರಿಗಳು ಈ ಪರಿಸರ ಚರಗಳನ್ನು ಬಳಸುತ್ತವೆ:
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

**ಟಿಪ್ಪಣಿ**: Foundry Local SDK 2.5.0 ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ಪ್ರಕ್ರಿಯೆಯೊಳಗೆ inference ನಡೆಸುತ್ತದೆ. OpenAI-ಹೊಂದಾಣಿಕೆಯ HTTP ಬಳಸುವ ಮಾದರಿಗಳು ಐಚ್ಛಿಕ ವೆಬ್ ಸೇವೆಯನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಪ್ರಾರಂಭಿಸಿ, ಅದು ವರದಿ ಮಾಡಿದ URL ಅನ್ನು ಬಳಸಬೇಕು. ಕ್ಯಾಟಲಾಗ್ ಅಲಿಯಾಸ್‌ಗಳು ಮತ್ತು ಲಭ್ಯವಿರುವ ರೂಪಾಂತರಗಳು ಹಾರ್ಡ್‌ವೇರ್‌ಗೆ ಅನುಗುಣವಾಗಿರುತ್ತವೆ ಮತ್ತು ಕಾಲಕ್ರಮೇಣ ಬದಲಾಗಬಹುದು. Python ಪ್ಯಾಕೇಜ್ Alpha ಎಂದು ವರ್ಗೀಕರಿಸಲಾಗಿದೆ; CLI Preview ಹಂತದಲ್ಲಿದೆ.

## ಬಿಲ್ಡ್ ಮತ್ತು ನಿಯೋಜನೆ

### ವಿಷಯ ನಿಯೋಜನೆ

ಈ ರೆಪೊಸಿಟರಿಯು ಮುಖ್ಯವಾಗಿ ದಸ್ತಾವೇಜುಗಳನ್ನು ಹೊಂದಿದೆ - ವಿಷಯಕ್ಕಾಗಿ ಯಾವುದೇ ಬಿಲ್ಡ್ ಪ್ರಕ್ರಿಯೆ ಅಗತ್ಯವಿಲ್ಲ.

### ಮಾದರಿ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಾಣ

**Electron ಅಪ್ಲಿಕೇಶನ್ (Module08/ಮಾದರಿಗಳು/08):**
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

**Python ಮಾದರಿಗಳು:**
ಬಿಲ್ಡ್ ಪ್ರಕ್ರಿಯೆ ಇಲ್ಲ - ಮಾದರಿಗಳನ್ನು Python ಇಂಟರ್‌ಪ್ರಿಟರ್‌ನಿಂದ ನೇರವಾಗಿ ಚಲಾಯಿಸಲಾಗುತ್ತದೆ.

## ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ದೋಷನಿವಾರಣೆ

> **ಸಲಹೆ**: ಪರಿಶೀಲಿಸಿ [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) ತಿಳಿದಿರುವ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ಪರಿಹಾರಗಳಿಗಾಗಿ.

### ಗಂಭೀರ ಸಮಸ್ಯೆಗಳು (ತಡೆಯುವಂತಹ)

#### Foundry Local ಚಾಲನೆಯಲ್ಲಿಲ್ಲ
**ಸಮಸ್ಯೆ:** ಸಂಪರ್ಕ ದೋಷಗಳಿಂದ ಮಾದರಿಗಳು ವಿಫಲವಾಗುತ್ತವೆ

**ಪರಿಹಾರ:**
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

### ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು (ಮಧ್ಯಮ)

#### Python ವರ್ಚುವಲ್ ಪರಿಸರದ ಸಮಸ್ಯೆಗಳು
**ಸಮಸ್ಯೆ:** ಮಾಡ್ಯೂಲ್ ಆಮದು ದೋಷಗಳು

**ಪರಿಹಾರ:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron ಬಿಲ್ಡ್ ಸಮಸ್ಯೆಗಳು
**ಸಮಸ್ಯೆ:** npm install ಅಥವಾ ಬಿಲ್ಡ್ ವಿಫಲತೆಗಳು

**ಪರಿಹಾರ:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### ಕಾರ್ಯಪ್ರವಾಹದ ಸಮಸ್ಯೆಗಳು (ಸಣ್ಣ)

#### ಅನುವಾದ ಕಾರ್ಯಪ್ರವಾಹದ ಸಂಘರ್ಷಗಳು
**ಸಮಸ್ಯೆ:** ಅನುವಾದ PR ನಿಮ್ಮ ಬದಲಾವಣೆಗಳೊಂದಿಗೆ ಸಂಘರ್ಷಿಸುತ್ತದೆ

**ಪರಿಹಾರ:**
- ಇಂಗ್ಲಿಷ್ ಮೂಲ ಫೈಲ್‌ಗಳನ್ನು ಮಾತ್ರ ಸಂಪಾದಿಸಿ
- ಅನುವಾದಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದ ಕಾರ್ಯಪ್ರವಾಹಕ್ಕೆ ಬಿಡಿ
- ಸಂಘರ್ಷಗಳು ಉಂಟಾದರೆ, ಅನುವಾದಗಳು ಮರ್ಜ್ ಆದ ನಂತರ `main` ಅನ್ನು ನಿಮ್ಮ ಬ್ರಾಂಚ್‌ಗೆ ಮರ್ಜ್ ಮಾಡಿ

#### ಮಾದರಿ ಡೌನ್‌ಲೋಡ್ ವಿಫಲತೆಗಳು
**ಸಮಸ್ಯೆ:** Foundry Local ಮಾದರಿಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಲು ವಿಫಲವಾಗುತ್ತದೆ

**ಪರಿಹಾರ:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

### ಕಲಿಕಾ ಪಥಗಳು
- **ಆರಂಭಿಕರ ಪಥ:** ಮಾಡ್ಯೂಲ್‌ಗಳು 01-02 (7-9 ಗಂಟೆಗಳು)
- **ಮಧ್ಯಂತರ ಪಥ:** ಮಾಡ್ಯೂಲ್‌ಗಳು 03-04 (9-11 ಗಂಟೆಗಳು)
- **ಮುಂದುವರಿದ ಪಥ:** ಮಾಡ್ಯೂಲ್‌ಗಳು 05-07 (12-15 ಗಂಟೆಗಳು)
- **ಪರಿಣತ ಪಥ:** ಮಾಡ್ಯೂಲ್ 08 (8-10 ಗಂಟೆಗಳು)
- **ಪ್ರಾಯೋಗಿಕ ಕಾರ್ಯಾಗಾರ:** ಕಾರ್ಯಾಗಾರದ ಸಾಮಗ್ರಿಗಳು (6-8 ಗಂಟೆಗಳು)

### ಪ್ರಮುಖ ಮಾಡ್ಯೂಲ್ ವಿಷಯ
- **Module01:** EdgeAI ಮೂಲಭೂತ ಅಂಶಗಳು ಮತ್ತು ನೈಜ-ಜಗತ್ತಿನ ಅಧ್ಯಯನ ಪ್ರಕರಣಗಳು
- **Module02:** ಸಣ್ಣ ಭಾಷಾ ಮಾದರಿ (SLM) ಕುಟುಂಬಗಳು ಮತ್ತು ವಾಸ್ತುಶಿಲ್ಪಗಳು
- **Module03:** ಸ್ಥಳೀಯ ಮತ್ತು ಕ್ಲೌಡ್ ನಿಯೋಜನಾ ತಂತ್ರಗಳು
- **Module04:** ಬಹು ಫ್ರೇಮ್‌ವರ್ಕ್‌ಗಳೊಂದಿಗೆ ಮಾದರಿ ಆಪ್ಟಿಮೈಜೇಶನ್ (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - ಉತ್ಪಾದನಾ ಕಾರ್ಯಾಚರಣೆಗಳು
- **Module06:** AI ಏಜೆಂಟ್‌ಗಳು ಮತ್ತು ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್
- **Module07:** ಪ್ಲಾಟ್‌ಫಾರ್ಮ್-ನಿರ್ದಿಷ್ಟ ಅಳವಡಿಕೆಗಳು
- **Module08:** 10 ಸಮಗ್ರ ಉದಾಹರಣೆಗಳೊಂದಿಗೆ Foundry Local ಟೂಲ್‌ಕಿಟ್

### ಬಾಹ್ಯ ಅವಲಂಬನೆಗಳು
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI-compatible API ಹೊಂದಿರುವ ಸ್ಥಳೀಯ AI ಮಾದರಿ ರನ್‌ಟೈಮ್
  - [ದಸ್ತಾವೇಜೀಕರಣ](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - ಆಪ್ಟಿಮೈಜೇಶನ್ ಫ್ರೇಮ್‌ವರ್ಕ್
- [Microsoft Olive](https://microsoft.github.io/Olive/) - ಮಾದರಿ ಆಪ್ಟಿಮೈಜೇಶನ್ ಟೂಲ್‌ಕಿಟ್
- [OpenVINO](https://docs.openvino.ai/) - Intel‌ನ ಆಪ್ಟಿಮೈಜೇಶನ್ ಟೂಲ್‌ಕಿಟ್

## ಪ್ರಾಜೆಕ್ಟ್‌ಗೆ ಸಂಬಂಧಿಸಿದ ಟಿಪ್ಪಣಿಗಳು

### Module08 ಮಾದರಿ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು

ರೆಪೊಸಿಟರಿಯಲ್ಲಿ 10 ಸಮಗ್ರ ಮಾದರಿ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿವೆ:

1. **01-REST Chat Quickstart** - ಮೂಲಭೂತ OpenAI SDK ಏಕೀಕರಣ
2. **02-OpenAI SDK Integration** - ಸುಧಾರಿತ SDK ವೈಶಿಷ್ಟ್ಯಗಳು
3. **03-Model Discovery & Benchmarking** - ಮಾದರಿ ಹೋಲಿಕೆ ಸಾಧನಗಳು
4. **04-Chainlit RAG Application** - ಮಾಹಿತಿ ಮರುಪಡೆಯುವಿಕೆ-ವರ್ಧಿತ ಉತ್ಪಾದನೆ
5. **05-Multi-Agent Orchestration** - ಮೂಲಭೂತ ಏಜೆಂಟ್ ಸಮನ್ವಯ
6. **06-Models-as-Tools Router** - ಬುದ್ಧಿವಂತ ಮಾದರಿ ಮಾರ್ಗನಿರ್ದೇಶನ
7. **07-Direct API Client** - ಕೆಳಮಟ್ಟದ API ಏಕೀಕರಣ
8. **08-Windows 11 Chat App** - ಸ್ಥಳೀಯ Electron ಡೆಸ್ಕ್‌ಟಾಪ್ ಅಪ್ಲಿಕೇಶನ್
9. **09-Advanced Multi-Agent System** - ಸಂಕೀರ್ಣ ಏಜೆಂಟ್ ಸಂಯೋಜನೆ
10. **10-Foundry Tools Framework** - LangChain/Semantic Kernel ಏಕೀಕರಣ

### ಕಾರ್ಯಾಗಾರದ ಮಾದರಿ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು

ಕಾರ್ಯಾಗಾರದಲ್ಲಿ ಪ್ರಾಯೋಗಿಕ ಅಳವಡಿಕೆಗಳಿರುವ 6 ಹಂತ ಹಂತದ ಅವಧಿಗಳಿವೆ:

1. **ಅಧಿವೇಶನ 01** - Foundry Local ಏಕೀಕರಣದೊಂದಿಗೆ ಚಾಟ್ ಪ್ರಾರಂಭಿಸುವಿಕೆ
2. **ಅಧಿವೇಶನ 02** - RAGAS ಬಳಸಿ RAG ಪೈಪ್‌ಲೈನ್ ಮತ್ತು ಮೌಲ್ಯಮಾಪನ
3. **ಅಧಿವೇಶನ 03** - ಮುಕ್ತ ಮೂಲ ಮಾದರಿಗಳ ಬೆಂಚ್‌ಮಾರ್ಕಿಂಗ್
4. **ಅಧಿವೇಶನ 04** - ಮಾದರಿಗಳ ಹೋಲಿಕೆ ಮತ್ತು ಆಯ್ಕೆ
5. **ಅಧಿವೇಶನ 05** - ಬಹು-ಏಜೆಂಟ್ ಸಂಯೋಜನಾ ವ್ಯವಸ್ಥೆಗಳು
6. **ಅಧಿವೇಶನ 06** - ಮಾದರಿ ಮಾರ್ಗನಿರ್ದೇಶನ ಮತ್ತು ಪೈಪ್‌ಲೈನ್ ನಿರ್ವಹಣೆ

ಪ್ರತಿಯೊಂದು ಮಾದರಿಯು Foundry Local ಬಳಸಿ ಎಡ್ಜ್ AI ಅಭಿವೃದ್ಧಿಯ ವಿಭಿನ್ನ ಅಂಶಗಳನ್ನು ತೋರಿಸುತ್ತದೆ.

### ಕಾರ್ಯಕ್ಷಮತೆಯ ಪರಿಗಣನೆಗಳು

- SLMಗಳು ಎಡ್ಜ್ ನಿಯೋಜನೆಗಾಗಿ ಆಪ್ಟಿಮೈಸ್ ಮಾಡಲ್ಪಟ್ಟಿವೆ (2-16GB RAM)
- ಸ್ಥಳೀಯ ಇನ್‌ಫರೆನ್ಸ್ 50-500ms ಪ್ರತಿಕ್ರಿಯೆ ಸಮಯ ಒದಗಿಸುತ್ತದೆ
- ಕ್ವಾಂಟೈಸೇಶನ್ ತಂತ್ರಗಳು 85% ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ಉಳಿಸಿಕೊಂಡು ಗಾತ್ರವನ್ನು 75% ಕಡಿಮೆ ಮಾಡುತ್ತವೆ
- ಸ್ಥಳೀಯ ಮಾದರಿಗಳೊಂದಿಗೆ ನೈಜ-ಸಮಯದ ಸಂಭಾಷಣಾ ಸಾಮರ್ಥ್ಯಗಳು

### ಭದ್ರತೆ ಮತ್ತು ಗೌಪ್ಯತೆ

- ಎಲ್ಲಾ ಸಂಸ್ಕರಣೆಯೂ ಸ್ಥಳೀಯವಾಗಿ ನಡೆಯುತ್ತದೆ - ಯಾವುದೇ ಡೇಟಾವನ್ನು ಕ್ಲೌಡ್‌ಗೆ ಕಳುಹಿಸುವುದಿಲ್ಲ
- ಗೌಪ್ಯತೆಗೆ ಸಂವೇದನಾಶೀಲ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗೆ ಸೂಕ್ತವಾಗಿದೆ (ಆರೋಗ್ಯ ಸೇವೆ, ಹಣಕಾಸು)
- ಡೇಟಾ ಸಾರ್ವಭೌಮತ್ವದ ಅವಶ್ಯಕತೆಗಳನ್ನು ಪೂರೈಸುತ್ತದೆ
- Foundry Local ಸಂಪೂರ್ಣವಾಗಿ ಸ್ಥಳೀಯ ಹಾರ್ಡ್‌ವೇರ್‌ನಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ

## ಸಹಾಯ ಪಡೆಯುವುದು

### ದಸ್ತಾವೇಜೀಕರಣ

- **ಮುಖ್ಯ README**: [README.md](README.md) - ರೆಪೊಸಿಟರಿಯ ಅವಲೋಕನ ಮತ್ತು ಕಲಿಕೆಯ ಮಾರ್ಗಗಳು
- **ಅಧ್ಯಯನ ಮಾರ್ಗದರ್ಶಿ**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - ಕಲಿಕಾ ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ವೇಳಾಪಟ್ಟಿ
- **ಬೆಂಬಲ**: [SUPPORT.md](SUPPORT.md) - ಸಹಾಯ ಪಡೆಯುವ ವಿಧಾನ
- **ಭದ್ರತೆ**: [SECURITY.md](SECURITY.md) - ಭದ್ರತಾ ಸಮಸ್ಯೆಗಳನ್ನು ವರದಿ ಮಾಡುವುದು

### ಸಮುದಾಯದ ಬೆಂಬಲ

- **GitHub Issues**: [ದೋಷಗಳನ್ನು ವರದಿ ಮಾಡಿ ಅಥವಾ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಕೋರಿ](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [ಪ್ರಶ್ನೆಗಳನ್ನು ಕೇಳಿ ಮತ್ತು ಆಲೋಚನೆಗಳನ್ನು ಹಂಚಿಕೊಳ್ಳಿ](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Local‌ನ ತಾಂತ್ರಿಕ ಸಮಸ್ಯೆಗಳು](https://github.com/microsoft/Foundry-Local/issues)

### ಸಂಪರ್ಕ

- **ನಿರ್ವಹಣಾಕಾರರು**: ನೋಡಿ [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **ಭದ್ರತಾ ಸಮಸ್ಯೆಗಳು**: ಇಲ್ಲಿರುವ ಜವಾಬ್ದಾರಿಯುತ ಬಹಿರಂಗಪಡಿಸುವಿಕೆಯ ವಿಧಾನವನ್ನು ಅನುಸರಿಸಿ [SECURITY.md](SECURITY.md)
- **Microsoft Support**: ಎಂಟರ್‌ಪ್ರೈಸ್ ಬೆಂಬಲಕ್ಕಾಗಿ, Microsoft ಗ್ರಾಹಕ ಸೇವೆಯನ್ನು ಸಂಪರ್ಕಿಸಿ

### ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- **Microsoft Learn**: [AI ಮತ್ತು ಯಂತ್ರ ಕಲಿಕೆಯ ಕಲಿಕಾ ಮಾರ್ಗಗಳು](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local ದಸ್ತಾವೇಜೀಕರಣ**: [ಅಧಿಕೃತ ದಸ್ತಾವೇಜುಗಳು](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **ಸಮುದಾಯದ ಮಾದರಿಗಳು**: ಪರಿಶೀಲಿಸಿ [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) ಸಮುದಾಯದ ಕೊಡುಗೆಗಳಿಗಾಗಿ

---

**ಇದು ಎಡ್ಜ್ AI ಅಭಿವೃದ್ಧಿಯನ್ನು ಕಲಿಸುವುದರ ಮೇಲೆ ಕೇಂದ್ರೀಕರಿಸಿದ ಶೈಕ್ಷಣಿಕ ರೆಪೊಸಿಟರಿಯಾಗಿದೆ. ಶೈಕ್ಷಣಿಕ ವಿಷಯವನ್ನು ಸುಧಾರಿಸುವುದು ಮತ್ತು ಸೇರಿಸುವುದೇ ಕೊಡುಗೆ ನೀಡುವ ಪ್ರಮುಖ ವಿಧಾನವಾಗಿದೆ/ಎಡ್ಜ್ AI ಪರಿಕಲ್ಪನೆಗಳನ್ನು ತೋರಿಸುವ ಮಾದರಿ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ವರ್ಧಿಸುವುದು.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->