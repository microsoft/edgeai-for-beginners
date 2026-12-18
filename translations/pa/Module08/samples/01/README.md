# ਨਮੂਨਾ 01: OpenAI SDK ਰਾਹੀਂ ਤੁਰੰਤ ਚੈਟ

ਇੱਕ ਸਧਾਰਨ ਚੈਟ ਉਦਾਹਰਨ, ਜੋ ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ ਸਥਾਨਕ AI ਅਨੁਮਾਨ ਲਈ Microsoft Foundry Local ਨਾਲ OpenAI SDK ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰਨੀ ਹੈ।

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਹ ਨਮੂਨਾ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਕਿਵੇਂ:
- Foundry Local ਨਾਲ OpenAI Python SDK ਦੀ ਵਰਤੋਂ ਕਰੋ
- Azure OpenAI ਅਤੇ ਸਥਾਨਕ Foundry, ਦੋਵਾਂ ਦੀਆਂ ਸੰਰਚਨਾਵਾਂ ਸੰਭਾਲੋ
- ਢੁਕਵੀਂ ਤਰੁੱਟੀ ਸੰਭਾਲ ਅਤੇ ਵਿਕਲਪਕ ਰਣਨੀਤੀਆਂ ਲਾਗੂ ਕਰੋ
- ਸੇਵਾ ਪ੍ਰਬੰਧਨ ਲਈ FoundryLocalManager ਦੀ ਵਰਤੋਂ ਕਰੋ

## ਪੂਰਵ-ਲੋੜਾਂ

- **Foundry Local**: ਸਥਾਪਿਤ ਹੋਵੇ ਅਤੇ PATH ਵਿੱਚ ਉਪਲਬਧ ਹੋਵੇ
- **Python**: 3.11–3.13 (ਸਾਂਝੀਆਂ Module08 ਲੋੜਾਂ)
- **ਮਾਡਲ**: Foundry Local ਵਿੱਚ ਉਪਲਬਧ ਮਾਡਲ ਉਪਨਾਮ (ਮੂਲ: `qwen3-0.6b`)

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

3. **ਇੱਕ ਮਾਡਲ ਚੁਣੋ (ਵਿਕਲਪਿਕ):** ਸੈੱਟ ਕਰੋ `MODEL` Foundry Local ਕੈਟਾਲਾਗ ਦੇ ਉਪਨਾਮ ਲਈ। SDK ਇਸਨੂੰ ਡਾਊਨਲੋਡ ਕਰਕੇ ਲੋਡ ਕਰਦਾ ਹੈ।

## ਵਰਤੋਂ

### Foundry Local (ਮੂਲ)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

ਕਲਾਉਡ ਵਾਲਾ ਰਸਤਾ ਆਮ ਤੌਰ 'ਤੇ ਉਪਲਬਧ Microsoft Foundry Models v1 API ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; ਮਿਤੀ ਵਾਲੀ API-ਵਰਜਨ ਸੈਟਿੰਗ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## ਕੋਡ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

### FoundryLocalManager ਏਕੀਕਰਨ

ਸੇਵਾ ਦੇ ਢੁਕਵੇਂ ਪ੍ਰਬੰਧਨ ਲਈ ਇਹ ਨਮੂਨਾ ਅਧਿਕਾਰਤ Foundry Local SDK ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ:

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

### ਤਰੁੱਟੀ ਸੰਭਾਲ

ਇਹ ਨਮੂਨਾ ਮਾਡਲ ਲੋਡ ਕਰਨ ਅਤੇ ਬੇਨਤੀ ਨਾਲ ਸੰਬੰਧਿਤ ਤਰੁੱਟੀਆਂ ਦੀ ਜਾਣਕਾਰੀ ਦਿੰਦਾ ਹੈ। ਜਦੋਂ ਇਸਦਾ ਐਂਡਪੋਇੰਟ ਅਤੇ ਕੁੰਜੀ ਸੰਰਚਿਤ ਹੋਣ, ਤਾਂ Azure OpenAI ਵੀ ਉਪਲਬਧ ਰਹਿੰਦਾ ਹੈ।

## ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

| ਵੇਰੀਏਬਲ | ਵੇਰਵਾ | ਮੂਲ | ਲੋੜੀਂਦਾ |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local ਉਪਨਾਮ ਜਾਂ Azure ਡਿਪਲੋਇਮੈਂਟ ਨਾਮ | `qwen3-0.6b` | ਨਹੀਂ |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI ਸਰੋਤ ਐਂਡਪੋਇੰਟ, ਇਸ ਤੋਂ ਬਿਨਾਂ `/openai/v1/` | - | Azure ਲਈ |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API ਕੁੰਜੀ | - | Azure ਲਈ |

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

### ਆਮ ਸਮੱਸਿਆਵਾਂ

1. **SDK ਇੰਪੋਰਟ ਤਰੁੱਟੀ:** ਪਿੰਨ ਕੀਤੀਆਂ Module08 ਲੋੜਾਂ ਸਥਾਪਤ ਕਰੋ।

2. **ਕਨੈਕਸ਼ਨ ਰੱਦ ਹੋ ਗਿਆ:**
   - ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਚੁਣਿਆ ਹੋਇਆ ਕੈਟਾਲਾਗ ਉਪਨਾਮ ਉਪਲਬਧ ਹੈ ਅਤੇ ਸਥਾਨਕ ਰਨਟਾਈਮ ਸਥਾਪਤ ਹੈ।

3. **ਮਾਡਲ ਨਹੀਂ ਲੱਭਿਆ:**
   - ਉਪਲਬਧ ਮਾਡਲਾਂ ਦੀ ਸੂਚੀ ਵੇਖੋ: `foundry model ls`
   - ਉਪਨਾਮ ਦੀ ਜਾਂਚ ਕਰੋ `manager.catalog.list_models()` ਅਤੇ ਡਾਊਨਲੋਡ ਦੁਬਾਰਾ ਅਜ਼ਮਾਓ।

### ਪੁਸ਼ਟੀਕਰਨ

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## ਹਵਾਲੇ

- [Foundry Local ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-ਅਨੁਕੂਲ API ਹਵਾਲਾ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->