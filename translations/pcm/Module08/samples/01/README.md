# Sample 01: Quick Chat wit OpenAI SDK

Dis na simple chat example wey dey show how pesin fit use OpenAI SDK wit Microsoft Foundry Local for local AI inference.

## Overview

Dis sample dey show how to:
- Use OpenAI Python SDK wit Foundry Local
- Manage both Azure OpenAI and local Foundry configurations
- Do correct error handling and fallback strategies
- Use FoundryLocalManager for service management

## Prerequisites

- **Foundry Local**: Dem don install am and e dey available for PATH
- **Python**: 3.11–3.13 (requirements wey dem share for Module08)
- **Model**: One model alias wey dey available for Foundry Local (default: `qwen3-0.6b`)

## Installation

1. **Prepare Python environment:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Choose one model (if you like):** set `MODEL` to one Foundry Local catalog alias. The SDK go download am and load am.

## Usage

### Foundry Local (Default)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Di cloud path dey use di Microsoft Foundry Models v1 API wey don dey generally available for
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; no need to set API-version wey get date.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Code Features

### FoundryLocalManager Integration

Dis sample dey use official Foundry Local SDK for correct service management:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Error Handling

Di sample dey report errors wey happen as dem dey load model and make request. Azure OpenAI still dey available if dem configure im endpoint and key.

## Environment Variables

| Variable | Description | Default | E must |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local alias or Azure deployment name | `qwen3-0.6b` | No |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI resource endpoint, wey no include `/openai/v1/` | - | Na for Azure |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | - | Na for Azure |

## Troubleshooting

### Common Issues

1. **SDK import error:** Install di pinned Module08 requirements.

2. **Dem refuse connection:**
   - Confirm say di selected catalog alias dey available and dem don install di local runtime.

3. **Dem no find di model:**
   - List di models wey dey available: `foundry model ls`
   - Check di alias with `manager.catalog.list_models()` and try download am again.

### Verification

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## References

- [Foundry Local Documentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-compatible API Reference](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->