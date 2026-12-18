# ਨਮੂਨਾ 02: OpenAI SDK ਏਕੀਕਰਨ

OpenAI Python SDK ਨਾਲ ਉੱਨਤ ਏਕੀਕਰਨ ਦਿਖਾਉਂਦਾ ਹੈ। ਇਹ ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬਾਂ ਅਤੇ ਸਹੀ ਗਲਤੀ ਸੰਭਾਲ ਦੇ ਨਾਲ Microsoft Foundry Local ਅਤੇ Azure OpenAI ਦੋਵਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਹ ਨਮੂਨਾ ਦਿਖਾਉਂਦਾ ਹੈ:
- Foundry Local ਅਤੇ Azure OpenAI ਵਿਚਕਾਰ ਬਿਨਾਂ ਰੁਕਾਵਟ ਬਦਲਾਅ
- ਵਧੀਆ ਯੂਜ਼ਰ ਅਨੁਭਵ ਲਈ ਸਟ੍ਰੀਮਿੰਗ ਚੈਟ ਪੂਰਨਤਾਵਾਂ
- FoundryLocalManager SDK ਦੀ ਸਹੀ ਵਰਤੋਂ
- ਮਜ਼ਬੂਤ ਗਲਤੀ ਸੰਭਾਲ ਅਤੇ ਵਿਕਲਪੀ ਪ੍ਰਬੰਧ
- ਉਤਪਾਦਨ ਲਈ ਤਿਆਰ ਕੋਡ ਪੈਟਰਨ

Azure ਕਲਾਊਡ ਪਾਥ GA Microsoft Foundry Models v1 API ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ।
ਸਰੋਤ ਐਂਡਪੌਇੰਟ ਨੂੰ ਬਿਨਾਂ ਕਿਸੇ ਪਾਥ ਦੇ ਸੈੱਟ ਕਰੋ; ਨਮੂਨਾ ਇਸਨੂੰ ਜੋੜਦਾ ਹੈ `/openai/v1/` ਅਤੇ ਇਹ
ਇੱਕ `api-version` ਸੈਟਿੰਗ ਦੀ ਲੋੜ ਨਹੀਂ ਰੱਖਦਾ।

## ਪੂਰਵ-ਲੋੜਾਂ

- **Foundry Local**: ਸਥਾਪਤ (SDK ਚੁਣਿਆ ਹੋਇਆ ਮਾਡਲ ਲੋਡ ਕਰਦੀ ਹੈ ਅਤੇ ਵਿਕਲਪੀ HTTP ਸੇਵਾ ਸ਼ੁਰੂ ਕਰ ਸਕਦੀ ਹੈ)
- **Python**: ਸਾਂਝੀਆਂ Module08 ਲੋੜਾਂ ਅਤੇ OpenAI SDK ਸਮੇਤ 3.11–3.13
- **Azure OpenAI**: ਵੈਧ ਐਂਡਪੌਇੰਟ ਅਤੇ API ਕੁੰਜੀ (ਕਲਾਊਡ ਇਨਫ਼ਰੈਂਸ ਲਈ)

## ਸਥਾਪਨਾ

1. **Python ਵਾਤਾਵਰਣ ਸੈੱਟ ਅੱਪ ਕਰੋ:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **ਨਿਰਭਰਤਾਵਾਂ ਸਥਾਪਤ ਕਰੋ:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **ਇੱਕ ਸਥਾਨਕ ਮਾਡਲ ਚੁਣੋ (ਵਿਕਲਪੀ):** ਸੈੱਟ ਕਰੋ `MODEL` ਕੈਟਾਲੌਗ ਉਪਨਾਮ ਲਈ; ਮੂਲ ਮੁੱਲ `qwen3-0.6b`.

ਸਟ੍ਰੀਮਿੰਗ ਉਦਾਹਰਨ ਚੇਤਾਵਨੀ ਦਿੰਦੀ ਹੈ ਜਦੋਂ ਮਾਡਲ ਕੋਈ ਦਿਖਣਯੋਗ ਟੈਕਸਟ ਵਾਪਸ ਨਹੀਂ ਕਰਦਾ ਜਾਂ ਆਪਣੀ
ਆਉਟਪੁੱਟ ਸੀਮਾ ਤੱਕ ਪਹੁੰਚਦਾ ਹੈ। HTTP ਦੀ ਸਫਲ ਜਵਾਬੀ ਪ੍ਰਤੀਕਿਰਿਆ ਦਾ ਮਤਲਬ ਹਮੇਸ਼ਾ ਇਹ ਨਹੀਂ ਹੁੰਦਾ ਕਿ ਜਵਾਬ ਪੂਰਾ ਹੈ।
ਮੂਲ Foundry Local Qwen3 ਮਾਡਲ ਨਾਲ, ਕੁਇੱਕਸਟਾਰਟ ਦਸਤਾਵੇਜ਼ੀ
`/no_think` ਸਵਿੱਚ ਜੋੜਦਾ ਹੈ ਅਤੇ ਘੱਟੋ-ਘੱਟ 512 ਆਉਟਪੁੱਟ ਟੋਕਨ ਵਰਤਦਾ ਹੈ, ਤਾਂ ਜੋ ਛੋਟੇ ਡੈਮੋ ਵਿੱਚ ਦਿਖਣਯੋਗ ਟੈਕਸਟ ਲਈ ਕਾਫ਼ੀ ਥਾਂ ਹੋਵੇ
ਹੋਰ ਪ੍ਰਦਾਤਾ ਅਤੇ ਮਾਡਲ ਉਪਨਾਮ ਆਪਣੀਆਂ ਮੌਜੂਦਾ ਸੈਟਿੰਗਾਂ ਹੀ ਵਰਤਦੇ ਹਨ।

## ਵਰਤੋਂ ਦੇ ਦ੍ਰਿਸ਼

### Foundry Local (ਮੂਲ)

**ਵਿਕਲਪ 1: FoundryLocalManager ਦੀ ਵਰਤੋਂ (ਸਿਫ਼ਾਰਸ਼ੀ)**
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

## ਕੋਡ ਆਰਕੀਟੈਕਚਰ

### ਕਲਾਇੰਟ ਫੈਕਟਰੀ ਪੈਟਰਨ

ਨਮੂਨਾ ਢੁਕਵੇਂ ਕਲਾਇੰਟ ਬਣਾਉਣ ਲਈ ਫੈਕਟਰੀ ਪੈਟਰਨ ਵਰਤਦਾ ਹੈ:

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

### ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬ

ਨਮੂਨਾ ਰੀਅਲ-ਟਾਈਮ ਜਵਾਬ ਬਣਾਉਣ ਲਈ ਸਟ੍ਰੀਮਿੰਗ ਦਿਖਾਉਂਦਾ ਹੈ:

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

## ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

### Foundry Local ਸੰਰਚਨਾ

| ਵੇਰੀਏਬਲ | ਵੇਰਵਾ | ਮੂਲ | ਲੋੜੀਂਦਾ |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local ਉਪਨਾਮ ਜਾਂ Azure ਡਿਪਲੌਇਮੈਂਟ ਨਾਮ | `qwen3-0.6b` | ਨਹੀਂ |

### Azure OpenAI ਸੰਰਚਨਾ

| ਵੇਰੀਏਬਲ | ਵੇਰਵਾ | ਮੂਲ | ਲੋੜੀਂਦਾ |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI ਸਰੋਤ ਐਂਡਪੌਇੰਟ | - | ਹਾਂ |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API ਕੁੰਜੀ | - | ਹਾਂ |
| `MODEL` | Azure ਡਿਪਲੌਇਮੈਂਟ ਨਾਮ | `your-deployment-name` | ਹਾਂ |

## ਉੱਨਤ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

### ਸਵੈਚਲਿਤ ਸੇਵਾ ਖੋਜ

ਨਮੂਨਾ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਢੁਕਵੀਂ ਸੇਵਾ ਨੂੰ ਆਪਣੇ ਆਪ ਪਛਾਣਦਾ ਹੈ:

1. **Azure ਮੋਡ**: ਜੇ `AZURE_OPENAI_ENDPOINT` ਅਤੇ `AZURE_OPENAI_API_KEY` ਸੈੱਟ ਕੀਤੇ ਹੋਣ
2. **Foundry Local**: Azure ਪ੍ਰਮਾਣ-ਪੱਤਰ ਸੰਰਚਿਤ ਨਾ ਹੋਣ 'ਤੇ ਮੂਲ ਰੂਪ ਵਿੱਚ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ

### ਗਲਤੀ ਸੰਭਾਲ

- ਸਮੱਸਿਆ ਨਿਵਾਰਣ ਲਈ ਸਪਸ਼ਟ ਗਲਤੀ ਸੁਨੇਹੇ
- ਸਮੱਸਿਆ ਨਿਵਾਰਣ ਲਈ ਸਪਸ਼ਟ ਗਲਤੀ ਸੁਨੇਹੇ
- ਨੈੱਟਵਰਕ ਸਮੱਸਿਆਵਾਂ ਲਈ ਸਹੀ ਅਪਵਾਦ ਸੰਭਾਲ
- ਲੋੜੀਂਦੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਦੀ ਜਾਂਚ

## ਕਾਰਗੁਜ਼ਾਰੀ ਸੰਬੰਧੀ ਵਿਚਾਰ

### ਸਥਾਨਕ ਅਤੇ ਕਲਾਊਡ ਦੇ ਫ਼ਾਇਦੇ-ਨੁਕਸਾਨ

**Foundry Local ਦੇ ਫ਼ਾਇਦੇ:**
- ✅ ਕੋਈ API ਲਾਗਤ ਨਹੀਂ
- ✅ ਡਾਟਾ ਗੋਪਨੀਯਤਾ (ਕੋਈ ਡਾਟਾ ਡਿਵਾਈਸ ਤੋਂ ਬਾਹਰ ਨਹੀਂ ਜਾਂਦਾ)
- ✅ ਸਮਰਥਿਤ ਮਾਡਲਾਂ ਲਈ ਘੱਟ ਲੇਟੈਂਸੀ
- ✅ ਔਫ਼ਲਾਈਨ ਕੰਮ ਕਰਦਾ ਹੈ

**Azure OpenAI ਦੇ ਫ਼ਾਇਦੇ:**
- ✅ ਨਵੀਨਤਮ ਵੱਡੇ ਮਾਡਲਾਂ ਤੱਕ ਪਹੁੰਚ
- ✅ ਵੱਧ ਥਰੂਪੁੱਟ
- ✅ ਸਥਾਨਕ ਕੰਪਿਊਟ ਦੀ ਲੋੜ ਨਹੀਂ
- ✅ ਐਂਟਰਪ੍ਰਾਈਜ਼-ਪੱਧਰੀ SLA

## ਸਮੱਸਿਆ ਨਿਵਾਰਣ

### ਆਮ ਸਮੱਸਿਆਵਾਂ

1. **SDK ਇੰਪੋਰਟ ਗਲਤੀ:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure ਪ੍ਰਮਾਣੀਕਰਨ ਗਲਤੀਆਂ:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **ਮਾਡਲ ਉਪਲਬਧ ਨਹੀਂ:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### ਹੈਲਥ ਜਾਂਚਾਂ

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## ਅਗਲੇ ਕਦਮ

- **ਨਮੂਨਾ 03**: ਮਾਡਲ ਖੋਜ ਅਤੇ ਬੈਂਚਮਾਰਕਿੰਗ
- **ਨਮੂਨਾ 04**: Chainlit RAG ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਉਣਾ
- **ਨਮੂਨਾ 05**: ਬਹੁ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ
- **ਨਮੂਨਾ 06**: ਮਾਡਲਾਂ ਨੂੰ ਟੂਲ ਵਜੋਂ ਵਰਤਣ ਦੀ ਰੂਟਿੰਗ

## ਹਵਾਲੇ

- [Azure OpenAI ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API ਜੀਵਨ-ਚੱਕਰ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK ਹਵਾਲਾ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK ਦਸਤਾਵੇਜ਼](https://github.com/openai/openai-python)
- [ਸਟ੍ਰੀਮਿੰਗ ਪੂਰਨਤਾਵਾਂ ਬਾਰੇ ਮਾਰਗਦਰਸ਼ਿਕ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->