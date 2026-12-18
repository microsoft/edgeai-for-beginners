# Sample 02: OpenAI SDK Integration

E show how to do advanced integration wit OpenAI Python SDK, wey fit work wit Microsoft Foundry Local and Azure OpenAI, plus streaming response and correct way to handle error.

## Overview

Dis sample dey show:
- How to switch well between Foundry Local and Azure OpenAI
- Streaming chat completions wey go make user experience beta
- Correct use of FoundryLocalManager SDK
- Strong error handling and fallback system
- Code wey fit work for production

Di Azure cloud path dey use di GA Microsoft Foundry Models v1 API. Set di
resource endpoint wey no get path; di sample dey add `/openai/v1/` and e no
need one `api-version` setting.

## Prerequisites

- **Foundry Local**: Don install (SDK go load the model wey dem select and fit start the optional HTTP service)
- **Python**: 3.11–3.13 wit the shared Module08 requirements and OpenAI SDK
- **Azure OpenAI**: Endpoint and API key wey dey valid (for cloud inference)

## Installation

1. **Set up Python environment:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Choose one local model (if you like):** put `MODEL` as one catalog alias; the default na `qwen3-0.6b`.

Di streaming example dey warn wen di model no return any text wey person fit see or e reach im
output limit. HTTP success response no always mean say di answer don complete.
Wit di default Foundry Local Qwen3 model, di quickstart add di switch wey dem document
`/no_think` switch and e dey use at least 512 output tokens so di short demo get space
for text wey person fit see. Other providers and model aliases keep di settings wey dem already get.

## Usage Scenarios

### Foundry Local (Default)

**Option 1: Use FoundryLocalManager (Recommended)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Code Architecture

### Client Factory Pattern

Dis sample dey use factory pattern to create correct clients:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Streaming Responses

Dis sample dey show how to stream for real-time response generation:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Environment Variables

### Foundry Local Configuration

| Variable | Wetin e mean | Default | E required? |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local alias or Azure deployment name | `qwen3-0.6b` | No |

### Azure OpenAI Configuration

| Variable | Wetin e mean | Default | E must dey |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI resource endpoint | - | Yes |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | - | Yes |
| `MODEL` | Azure deployment name | `your-deployment-name` | Yes |

## Advanced Features

### Automatic Service Discovery

Dis sample dey automatically detect correct service based on environment variables:

1. **Azure Mode**: If `AZURE_OPENAI_ENDPOINT` and `AZURE_OPENAI_API_KEY` don set
2. **Foundry Local**: Dem dey use am by default when dem never configure Azure credentials

### Error Handling

- Error messages wey clear and go help find wetin cause problem
- Error messages wey clear and go help find wetin cause problem
- Proper way to handle exceptions for network wahala
- Check say all required environment variables don set

## Performance Considerations

### Local vs Cloud Trade-offs

**Foundry Local Advantages:**
- ✅ No API cost
- ✅ Data privacy (data no dey comot from device)
- ✅ Low latency for models wey e support
- ✅ E dey work offline

**Azure OpenAI Advantages:**
- ✅ Access to latest big models
- ✅ Higher throughput
- ✅ No need local compute
- ✅ Enterprise-grade SLA

## Troubleshooting

### Common Issues

1. **SDK import wahala:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure authentication wahala:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Model no dey available:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Health Checks

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Next Steps

- **Sample 03**: Model discovery and benchmarking
- **Sample 04**: How to build Chainlit RAG application
- **Sample 05**: Multi-agent orchestration
- **Sample 06**: Models-as-tools routing

## References

- [Azure OpenAI Dokumenteshọn](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API life cycle](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK Referens](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK Dokumenteshọn](https://github.com/openai/openai-python)
- [Streaming Completions Gaid](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->