# Sample 02: OpenAI SDK Integration

Demonstrates advanced integration with the OpenAI Python SDK, supporting both Microsoft Foundry Local and Azure OpenAI with streaming responses and proper error handling.

## Overview

This sample showcases:
- Seamless switching between Foundry Local and Azure OpenAI
- Streaming chat completions for a better user experience
- Proper use of the FoundryLocalManager SDK
- Robust error handling and fallback mechanisms
- Production-ready code patterns

The Azure cloud path uses the GA Microsoft Foundry Models v1 API. Set the
resource endpoint without a path; the sample appends `/openai/v1/` and doesn't
require an `api-version` setting.

## Prerequisites

- **Foundry Local**: Installed (the SDK loads the selected model and can start the optional HTTP service)
- **Python**: 3.11–3.13 with the shared Module08 requirements and OpenAI SDK
- **Azure OpenAI**: Valid endpoint and API key (for cloud inference)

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

3. **Choose a local model (optional):** set `MODEL` to a catalog alias; the default is `qwen3-0.6b`.

The streaming example warns when the model returns no visible text or reaches its
output limit. An HTTP success response does not always mean the answer is complete.
With the default Foundry Local Qwen3 model, the quickstart adds the documented
`/no_think` switch and uses at least 512 output tokens so the short demo has room
for visible text. Other providers and model aliases keep their existing settings.

## Usage Scenarios

### Foundry Local (Default)

**Option 1: Using FoundryLocalManager (Recommended)**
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

The sample uses a factory pattern to create appropriate clients:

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

The sample demonstrates streaming for real-time response generation:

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

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local alias or Azure deployment name | `qwen3-0.6b` | No |

### Azure OpenAI Configuration

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI resource endpoint | - | Yes |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | - | Yes |
| `MODEL` | Azure deployment name | `your-deployment-name` | Yes |

## Advanced Features

### Automatic Service Discovery

The sample automatically detects the appropriate service based on environment variables:

1. **Azure Mode**: If `AZURE_OPENAI_ENDPOINT` and `AZURE_OPENAI_API_KEY` are set
2. **Foundry Local**: Used by default when Azure credentials are not configured

### Error Handling

- Clear error messages for troubleshooting
- Clear error messages for troubleshooting
- Proper exception handling for network issues
- Validation of required environment variables

## Performance Considerations

### Local vs Cloud Trade-offs

**Foundry Local Advantages:**
- ✅ No API costs
- ✅ Data privacy (no data leaves the device)
- ✅ Low latency for supported models
- ✅ Works offline

**Azure OpenAI Advantages:**
- ✅ Access to the latest large models
- ✅ Higher throughput
- ✅ No local compute requirements
- ✅ Enterprise-grade SLA

## Troubleshooting

### Common Issues

1. **SDK import error:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure authentication errors:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Model not available:**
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
- **Sample 04**: Building a Chainlit RAG application
- **Sample 05**: Multi-agent orchestration
- **Sample 06**: Models-as-tools routing

## References

- [Azure OpenAI Documentation](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API lifecycle](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK Reference](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK Documentation](https://github.com/openai/openai-python)
- [Streaming Completions Guide](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->