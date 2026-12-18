# API ਨਮੂਨੇ ਵਜੋਂ Foundry Local

ਇਹ ਨਮੂਨਾ ਕੈਟਾਲਾਗ ਮਾਡਲ ਲੋਡ ਕਰਨ ਅਤੇ ਇਸਦੀ ਵਿਕਲਪਿਕ HTTP ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਨ ਲਈ Foundry Local v2 Python SDK ਵਰਤਦਾ ਹੈ, ਫਿਰ ਸਿੱਧੇ HTTP ਏਕੀਕਰਨ ਦੇ ਤਰੀਕੇ ਦਿਖਾਉਂਦਾ ਹੈ।

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

Microsoft ਦੇ ਅਧਿਕਾਰਤ Foundry Local ਤਰੀਕਿਆਂ ਦੇ ਆਧਾਰ 'ਤੇ, ਇਹ ਨਮੂਨਾ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ:
- FoundryLocalManager ਨਾਲ ਸਿੱਧਾ REST API ਏਕੀਕਰਨ
- ਕਸਟਮ HTTP ਕਲਾਇੰਟ ਲਾਗੂਕਰਨ
- ਮਾਡਲ ਪ੍ਰਬੰਧਨ ਅਤੇ ਸਿਹਤ ਨਿਗਰਾਨੀ
- ਸਟ੍ਰੀਮਿੰਗ ਅਤੇ ਗੈਰ-ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬਾਂ ਦਾ ਪ੍ਰਬੰਧਨ
- ਉਤਪਾਦਨ ਲਈ ਤਿਆਰ ਤਰੁੱਟੀ ਪ੍ਰਬੰਧਨ ਅਤੇ ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਤਰਕ

## ਪੂਰਵ-ਲੋੜਾਂ

1. **Foundry Local ਦੀ ਸਥਾਪਨਾ**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python ਨਿਰਭਰਤਾਵਾਂ**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   ਸਾਂਝੀਆਂ Module08 ਲੋੜਾਂ ਨਾਲ Python 3.11–3.13 ਵਰਤੋ।

## ਆਰਕੀਟੈਕਚਰ

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

### 1. **ਸਿੱਧਾ HTTP ਏਕੀਕਰਨ**
- SDK ਨਿਰਭਰਤਾਵਾਂ ਤੋਂ ਬਿਨਾਂ ਸਿੱਧੀਆਂ REST API ਕਾਲਾਂ
- ਕਸਟਮ ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਹੈਡਰ
- ਬੇਨਤੀ ਦੇ ਪ੍ਰਬੰਧਨ 'ਤੇ ਪੂਰਾ ਨਿਯੰਤਰਣ/ਜਵਾਬ

### 2. **ਮਾਡਲ ਪ੍ਰਬੰਧਨ**
- ਗਤੀਸ਼ੀਲ ਮਾਡਲ ਲੋਡ ਕਰਨਾ ਅਤੇ ਅਨਲੋਡ ਕਰਨਾ
- ਸਿਹਤ ਨਿਗਰਾਨੀ ਅਤੇ ਸਥਿਤੀ ਜਾਂਚਾਂ
- ਕਾਰਗੁਜ਼ਾਰੀ ਮੈਟ੍ਰਿਕਸ ਇਕੱਠੇ ਕਰਨਾ

### 3. **ਉਤਪਾਦਨ ਦੇ ਤਰੀਕੇ**
- ਘਾਤੀ ਬੈਕਆਫ਼ ਨਾਲ ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਪ੍ਰਣਾਲੀਆਂ
- ਨੁਕਸ ਸਹਿਣਸ਼ੀਲਤਾ ਲਈ ਸਰਕਿਟ ਬ੍ਰੇਕਰ
- ਵਿਆਪਕ ਲੌਗਿੰਗ ਅਤੇ ਨਿਗਰਾਨੀ

### 4. **ਲਚਕੀਲਾ ਜਵਾਬ ਪ੍ਰਬੰਧਨ**
- ਰੀਅਲ-ਟਾਈਮ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬ
- ਉੱਚ ਥਰੂਪੁੱਟ ਵਾਲੇ ਹਾਲਾਤਾਂ ਲਈ ਬੈਚ ਪ੍ਰੋਸੈਸਿੰਗ
- ਕਸਟਮ ਜਵਾਬ ਪਾਰਸਿੰਗ ਅਤੇ ਪ੍ਰਮਾਣਿਕਤਾ

## ਵਰਤੋਂ ਦੀਆਂ ਉਦਾਹਰਨਾਂ

### ਮੁੱਢਲਾ API ਏਕੀਕਰਨ
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### ਸਟ੍ਰੀਮਿੰਗ ਏਕੀਕਰਨ
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### ਸਿਹਤ ਨਿਗਰਾਨੀ
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## ਫ਼ਾਈਲ ਬਣਤਰ

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Microsoft Foundry Local ਏਕੀਕਰਨ

ਇਹ ਨਮੂਨਾ Foundry Local v2.5.0 Python SDK ਦੇ ਤਰੀਕੇ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ:

1. **SDK ਏਕੀਕਰਨ**: ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ `Configuration` ਅਤੇ ਵਰਤਦਾ ਹੈ `FoundryLocalManager` ਸਿੰਗਲਟਨ
2. **REST ਐਂਡਪੌਇੰਟ**: ਸਿੱਧੀਆਂ ਕਾਲਾਂ `/v1/chat/completions` ਅਤੇ ਹੋਰ ਐਂਡਪੌਇੰਟਾਂ ਲਈ
3. **ਪ੍ਰਮਾਣੀਕਰਨ**: ਸਥਾਨਕ ਸੇਵਾ ਦੀ API ਕੁੰਜੀ ਦਾ ਮੁੱਲ ਵਰਤਦਾ ਹੈ `none`
4. **ਮਾਡਲ ਪ੍ਰਬੰਧਨ**: ਮਾਡਲ ਹੈਂਡਲਾਂ ਰਾਹੀਂ ਕੈਟਾਲਾਗ ਖੋਜ, ਡਾਊਨਲੋਡ, ਲੋਡ ਅਤੇ ਅਨਲੋਡ ਕਰਨਾ
5. **ਤਰੁੱਟੀ ਪ੍ਰਬੰਧਨ**: Microsoft ਵੱਲੋਂ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੇ ਤਰੁੱਟੀ ਕੋਡ ਅਤੇ ਜਵਾਬ

## ਸ਼ੁਰੂਆਤ ਕਰਨਾ

1. **ਨਿਰਭਰਤਾਵਾਂ ਸਥਾਪਤ ਕਰੋ**
   ```bash
   pip install -r requirements.txt
   ```

2. **ਮੁੱਢਲੀ ਉਦਾਹਰਨ ਚਲਾਓ**
   ```bash
   python examples/basic_usage.py
   ```

3. **ਸਟ੍ਰੀਮਿੰਗ ਅਜ਼ਮਾਓ**
   ```bash
   python examples/streaming.py
   ```

4. **ਉਤਪਾਦਨ ਸੈੱਟਅੱਪ**
   ```bash
   python examples/production.py
   ```

## ਸੰਰਚਨਾ

ਕਸਟਮਾਈਜ਼ੇਸ਼ਨ ਲਈ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ:
- `FOUNDRY_MODEL`: ਵਰਤਣ ਲਈ ਮੂਲ ਮਾਡਲ (ਮੂਲ: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: ਬੇਨਤੀ ਦਾ ਸਮਾਂ-ਸੀਮਾ, ਸਕਿੰਟਾਂ ਵਿੱਚ (ਮੂਲ: 30)
- `FOUNDRY_RETRIES`: ਮੁੜ-ਕੋਸ਼ਿਸ਼ਾਂ ਦੀ ਗਿਣਤੀ (ਮੂਲ: 3)
- `FOUNDRY_LOG_LEVEL`: ਲੌਗਿੰਗ ਪੱਧਰ (ਮੂਲ: "INFO")

## ਸਭ ਤੋਂ ਵਧੀਆ ਅਮਲ

1. **ਕਨੈਕਸ਼ਨ ਪ੍ਰਬੰਧਨ**: ਬਿਹਤਰ ਕਾਰਗੁਜ਼ਾਰੀ ਲਈ HTTP ਕਨੈਕਸ਼ਨਾਂ ਨੂੰ ਮੁੜ ਵਰਤੋ
2. **ਤਰੁੱਟੀ ਪ੍ਰਬੰਧਨ**: ਘਾਤੀ ਬੈਕਆਫ਼ ਨਾਲ ਢੁੱਕਵਾਂ ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਤਰਕ ਲਾਗੂ ਕਰੋ
3. **ਸਰੋਤ ਨਿਗਰਾਨੀ**: ਮਾਡਲ ਦੀ ਮੈਮੋਰੀ ਵਰਤੋਂ ਅਤੇ ਕਾਰਗੁਜ਼ਾਰੀ ਨੂੰ ਟ੍ਰੈਕ ਕਰੋ
4. **ਸੁਰੱਖਿਆ**: ਸਥਾਨਕ ਸੇਵਾਵਾਂ ਲਈ ਵੀ ਢੁੱਕਵਾਂ ਪ੍ਰਮਾਣੀਕਰਨ ਵਰਤੋ
5. **ਜਾਂਚ**: ਯੂਨਿਟ ਅਤੇ ਏਕੀਕਰਨ ਦੋਵੇਂ ਤਰ੍ਹਾਂ ਦੀਆਂ ਜਾਂਚਾਂ ਸ਼ਾਮਲ ਕਰੋ

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

### ਆਮ ਸਮੱਸਿਆਵਾਂ

**ਸੇਵਾ ਜਵਾਬ ਨਹੀਂ ਦੇ ਰਹੀ**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**ਮਾਡਲ ਲੋਡ ਕਰਨ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**ਕਨੈਕਸ਼ਨ ਤਰੁੱਟੀਆਂ**
- ਜਾਂਚੋ ਕਿ ਚੁਣਿਆ ਮਾਡਲ ਅਲਿਆਸ SDK ਕੈਟਾਲਾਗ ਵਿੱਚ ਮੌਜੂਦ ਹੈ
- ਫਾਇਰਵਾਲ ਸੈਟਿੰਗਾਂ ਦੀ ਜਾਂਚ ਕਰੋ
- ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਪ੍ਰਮਾਣੀਕਰਨ ਹੈਡਰ ਢੁੱਕਵੇਂ ਹਨ

## ਕਾਰਗੁਜ਼ਾਰੀ ਅਨੁਕੂਲਨ

1. **ਕਨੈਕਸ਼ਨ ਪੂਲਿੰਗ**: ਕਈ ਬੇਨਤੀਆਂ ਲਈ ਸੈਸ਼ਨ ਆਬਜੈਕਟ ਵਰਤੋ
2. **ਅਸਿੰਕ ਓਪਰੇਸ਼ਨ**: ਇਕੱਠੀਆਂ ਬੇਨਤੀਆਂ ਲਈ asyncio ਦੀ ਵਰਤੋਂ ਕਰੋ
3. **ਕੈਸ਼ਿੰਗ**: ਜਿੱਥੇ ਢੁੱਕਵਾਂ ਹੋਵੇ, ਮਾਡਲ ਦੇ ਜਵਾਬ ਕੈਸ਼ ਕਰੋ
4. **ਨਿਗਰਾਨੀ**: ਜਵਾਬ ਦੇ ਸਮੇਂ ਟ੍ਰੈਕ ਕਰੋ ਅਤੇ ਸਮਾਂ-ਸੀਮਾਵਾਂ ਅਨੁਕੂਲਿਤ ਕਰੋ

## ਸਿੱਖਣ ਦੇ ਨਤੀਜੇ

ਇਹ ਨਮੂਨਾ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਇਹ ਸਮਝੋਗੇ:
- Foundry Local ਨਾਲ ਸਿੱਧਾ REST API ਏਕੀਕਰਨ
- ਕਸਟਮ HTTP ਕਲਾਇੰਟ ਲਾਗੂਕਰਨ ਦੇ ਤਰੀਕੇ
- ਉਤਪਾਦਨ ਲਈ ਤਿਆਰ ਤਰੁੱਟੀ ਪ੍ਰਬੰਧਨ ਅਤੇ ਨਿਗਰਾਨੀ
- Microsoft Foundry Local ਸੇਵਾ ਆਰਕੀਟੈਕਚਰ
- ਸਥਾਨਕ AI ਸੇਵਾਵਾਂ ਲਈ ਕਾਰਗੁਜ਼ਾਰੀ ਅਨੁਕੂਲਨ ਤਕਨੀਕਾਂ

## ਅਗਲੇ ਕਦਮ

- ਨਮੂਨਾ 08 ਵੇਖੋ: Windows 11 ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ
- ਨਮੂਨਾ 09 ਅਜ਼ਮਾਓ: ਮਲਟੀ-ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ
- ਨਮੂਨਾ 10 ਸਿੱਖੋ: ਟੂਲਜ਼ ਏਕੀਕਰਨ ਵਜੋਂ Foundry Local

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->