# ಫೌಂಡ್ರಿ ಲೋಕಲ್ ಅನ್ನು API ಮಾದರಿಯಾಗಿ ಬಳಸುವುದು

ಈ ಮಾದರಿಯು ಕ್ಯಾಟಲಾಗ್ ಮಾದರಿಗಳನ್ನು ಲೋಡ್ ಮಾಡಲು ಮತ್ತು ಅದರ ಐಚ್ಛಿಕ HTTP ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸಲು Foundry Local v2 Python SDK ಅನ್ನು ಬಳಸುತ್ತದೆ, ನಂತರ ನೇರ HTTP ಏಕೀಕರಣದ ಮಾದರಿಗಳನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತದೆ.

## ಅವಲೋಕನ

Microsoft ನ ಅಧಿಕೃತ ಫೌಂಡ್ರಿ ಲೋಕಲ್ ಮಾದರಿಗಳ ಆಧಾರದ ಮೇಲೆ, ಈ ಮಾದರಿ ನೀಡುತ್ತದೆ:
- FoundryLocalManager ನೊಂದಿಗೆ ನೇರ REST API ಸಂಯೋಜನೆ
- ಕಸ್ಟಮ್ HTTP ಕ್ಲೈಂಟ್ ಅನುಷ್ಠಾನ
- ಮಾದರಿ ನಿರ್ವಹಣೆ ಮತ್ತು ಆರೋಗ್ಯ ಮೇಲ್ವಿಚಾರಣೆ
- ಸ್ಟ್ರೀಮಿಂಗ್ ಮತ್ತು ನಾನ್-ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರತಿಕ್ರಿಯೆ ನಿರ್ವಹಣೆ
- ಉತ್ಪಾದನಾ-ಸಿದ್ಧ ದೋಷ ನಿರ್ವಹಣೆ ಮತ್ತು ಮರುಪ್ರಯತ್ನ ಲಾಜಿಕ್

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

1. **Foundry Local ಸ್ಥಾಪನೆ**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python ಅವಲಂಬನೆಗಳು**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   ಹಂಚಿಕೊಂಡಿರುವ Module08 ಅವಶ್ಯಕತೆಗಳೊಂದಿಗೆ Python 3.11–3.13 ಅನ್ನು ಬಳಸಿ.

## ವಾಸ್ತುಶಿಲ್ಪ

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## ಪ್ರಮುಖ ವೈಶಿಷ್ಟ್ಯಗಳು

### 1. **ನೇರ HTTP ಸಂಯೋಜನೆ**
- SDK ಅವಲಂಬನೆಗಳಿಲ್ಲದೆ ಶುದ್ಧ REST API ಕರೆಗಳು
- ಕಸ್ಟಮ್ ಪ್ರಮಾಣೀಕರಣ ಮತ್ತು ಹೆಡರ್‌ಗಳು
- ವಿನಂತಿ/ಪ್ರತಿಕ್ರಿಯೆ ನಿರ್ವಹಣೆಯ ಮೇಲೆ ಸಂಪೂರ್ಣ ನಿಯಂತ್ರಣ

### 2. **ಮಾದರಿ ನಿರ್ವಹಣೆ**
- ಡೈನಾಮಿಕ್ ಮಾದರಿ ಲೋಡಿಂಗ್ ಮತ್ತು ಅನ್ಲೋಡಿಂಗ್
- ಆರೋಗ್ಯ ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ಸ್ಥಿತಿ ಪರಿಶೀಲನೆ
- ಕಾರ್ಯಕ್ಷಮತೆ ಮೆಟ್ರಿಕ್ಸ್ ಸಂಗ್ರಹಣೆ

### 3. **ಉತ್ಪಾದನಾ ಮಾದರಿಗಳು**
- ಘಾತಾಂಕ ಬ್ಯಾಕ್ಆಫ್‌ನೊಂದಿಗೆ ಮರುಪ್ರಯತ್ನ ಯಂತ್ರಗಳು
- ದೋಷ ಸಹಿಷ್ಣುತೆಗಾಗಿ ಸರ್ಕ್ಯೂಟ್ ಬ್ರೇಕರ್
- ಸಮಗ್ರ ಲಾಗಿಂಗ್ ಮತ್ತು ಮೇಲ್ವಿಚಾರಣೆ

### 4. **ಲವಚಿಕ ಪ್ರತಿಕ್ರಿಯೆ ನಿರ್ವಹಣೆ**
- ರಿಯಲ್-ಟೈಮ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗೆ ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರತಿಕ್ರಿಯೆಗಳು
- ಹೆಚ್ಚಿನ ಥ್ರೂಪುಟ್ ಸನ್ನಿವೇಶಗಳಿಗೆ ಬ್ಯಾಚ್ ಪ್ರೊಸೆಸಿಂಗ್
- ಕಸ್ಟಮ್ ಪ್ರತಿಕ್ರಿಯೆ ಪಾರ್ಸಿಂಗ್ ಮತ್ತು ಮಾನ್ಯತೆ

## ಬಳಕೆ ಉದಾಹರಣೆಗಳು

### ಮೂಲ API ಸಂಯೋಜನೆ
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

### ಸ್ಟ್ರೀಮಿಂಗ್ ಸಂಯೋಜನೆ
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

### ಆರೋಗ್ಯ ಮೇಲ್ವಿಚಾರಣೆ
```python
# ಸೇವೆಯ ಆರೋಗ್ಯವನ್ನು ಪರಿಶೀಲಿಸಿ
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## ಫೈಲ್ ರಚನೆ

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

## Microsoft ಫೌಂಡ್ರಿ ಲೋಕಲ್ ಸಂಯೋಜನೆ

ಈ ಉದಾಹರಣೆಯು Foundry Local v2.5.0 Python SDK ಮಾದರಿಯನ್ನು ಅನುಸರಿಸುತ್ತದೆ:

1. **SDK ಏಕೀಕರಣ**: ಪ್ರಾರಂಭಿಸುತ್ತದೆ `Configuration` ಮತ್ತು ಬಳಸುತ್ತದೆ `FoundryLocalManager` ಸಿಂಗಲ್‌ಟನ್
2. **REST ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು**: ಇವುಗಳಿಗೆ ನೇರ ಕರೆಗಳು `/v1/chat/completions` ಮತ್ತು ಇತರ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು
3. **ದೃಢೀಕರಣ**: ಸ್ಥಳೀಯ ಸೇವೆಯ API ಕೀ ಮೌಲ್ಯವನ್ನು ಬಳಸುತ್ತದೆ `none`
4. **ಮಾದರಿ ನಿರ್ವಹಣೆ**: ಮಾದರಿ ಹ್ಯಾಂಡಲ್‌ಗಳ ಮೂಲಕ ಕ್ಯಾಟಲಾಗ್ ಹುಡುಕಾಟ, ಡೌನ್‌ಲೋಡ್, ಲೋಡ್ ಮತ್ತು ಅನ್‌ಲೋಡ್
5. **ದೋಷ ನಿರ್ವಹಣೆ**: Microsoft ಶಿಫಾರಸು ಮಾಡಿದ ದೋಷ ಕೋಡ್‌ಗಳು ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆಗಳು

## ಪ್ರಾರಂಭಿಸುವುದು

1. **ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ**
   ```bash
   pip install -r requirements.txt
   ```

2. **ಮೂಲ ಉದಾಹರಣೆಯನ್ನು ಚಾಲನೆ ಮಾಡಿ**
   ```bash
   python examples/basic_usage.py
   ```

3. **ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರಯತ್ನಿಸಿ**
   ```bash
   python examples/streaming.py
   ```

4. **ಉತ್ಪಾದನಾ ಸೆಟಪ್**
   ```bash
   python examples/production.py
   ```

## ಸಂರಚನೆ

ಕಸ್ಟಮೈಜೇಶನ್‌ಗಾಗಿ ಪರಿಸರ ಚರಗಳು:
- `FOUNDRY_MODEL`: ಬಳಸಬೇಕಾದ ಡೀಫಾಲ್ಟ್ ಮಾದರಿ (default: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: ವಿನಂತಿಯ ಕಾಲಮಿತಿ (ಸೆಕೆಂಡುಗಳಲ್ಲಿ) (default: 30)
- `FOUNDRY_RETRIES`: ಮರುಪ್ರಯತ್ನಗಳ ಸಂಖ್ಯೆ (default: 3)
- `FOUNDRY_LOG_LEVEL`: ಲಾಗಿಂಗ್ ಮಟ್ಟ (default: "INFO")

## ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

1. **ಕನೆಕ್ಷನ್ ನಿರ್ವಹಣೆ**: ಉತ್ತಮ ಕಾರ್ಯಕ್ಷಮತೆಗಾಗಿ HTTP ಸಂಪರ್ಕಗಳನ್ನು ಮರುಬಳಕೆ ಮಾಡಿ
2. **ದೋಷ ನಿರ್ವಹಣೆ**: ಘಾತಾಂಕ ಬ್ಯಾಕ್ಆಫ್‌ನೊಂದಿಗೆ ಸರಿಯಾದ ಮರುಪ್ರಯತ್ನ ಲಾಜಿಕ್ ಅನುಷ್ಠಾನ ಮಾಡಿ
3. **ಸಂಪನ್ಮೂಲ ಮೇಲ್ವಿಚಾರಣೆ**: ಮಾದರಿ ಮೆಮೊರಿ ಬಳಕೆ ಮತ್ತು ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಿ
4. **ಭದ್ರತೆ**: ಸ್ಥಳೀಯ ಸೇವೆಗಳಿಗೂ ಸರಿಯಾದ ಪ್ರಮಾಣೀಕರಣ ಬಳಸಿ
5. **ಪರೀಕ್ಷಣೆ**: ಯೂನಿಟ್ ಮತ್ತು ಸಂಯೋಜನೆ ಪರೀಕ್ಷೆಗಳನ್ನು ಒಳಗೊಂಡಿರಲಿ

## ಸಮಸ್ಯೆ ಪರಿಹಾರ

### ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು

**ಸೇವೆಯು ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತಿಲ್ಲ**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**ಮಾದರಿ ಲೋಡಿಂಗ್ ಸಮಸ್ಯೆಗಳು**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**ಕನೆಕ್ಷನ್ ದೋಷಗಳು**
- ಆಯ್ಕೆಮಾಡಿದ ಮಾದರಿ ಅಲಿಯಾಸ್ SDK ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಇದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ
- ಫೈರ್‌ವಾಲ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ
- ಸರಿಯಾದ ದೃಢೀಕರಣ ಹೆಡರ್‌ಗಳಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ

## ಕಾರ್ಯಕ್ಷಮತೆ ಸುಧಾರಣೆ

1. **ಕನೆಕ್ಷನ್ ಪೂಲಿಂಗ್**: ಬಹು ವಿನಂತಿಗಳಿಗಾಗಿ ಸೆಷನ್ ಆಬ್ಜೆಕ್ಟ್‌ಗಳನ್ನು ಬಳಸಿ
2. **ಅಸಿಂಕ್ ಕಾರ್ಯಾಚರಣೆಗಳು**: ಸಮಕಾಲೀನ ವಿನಂತಿಗಳಿಗಾಗಿ asyncio ಉಪಯೋಗಿಸಿ
3. **ಕ್ಯಾಶಿಂಗ್**: ಸೂಕ್ತ ಸ್ಥಳಗಳಲ್ಲಿ ಮಾದರಿ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಕ್ಯಾಶ್ ಮಾಡಿ
4. **ಮೇಲ್ವಿಚಾರಣೆ**: ಪ್ರತಿಕ್ರಿಯೆ ಸಮಯಗಳನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಿ ಮತ್ತು ಟೈಮೌಟ್‌ಗಳನ್ನು ಹೊಂದಿಸಿ

## ಕಲಿಕೆಯ ಫಲಿತಾಂಶಗಳು

ಈ ಮಾದರಿಯನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನೀವು ತಿಳಿದುಕೊಳ್ಳುತ್ತೀರಿ:
- ಫೌಂಡ್ರಿ ಲೋಕಲ್ ನೊಂದಿಗೆ ನೇರ REST API ಸಂಯೋಜನೆ
- ಕಸ್ಟಮ್ HTTP ಕ್ಲೈಂಟ್ ಅನುಷ್ಠಾನ ಮಾದರಿಗಳು
- ಉತ್ಪಾದನಾ-ಸಿದ್ಧ ದೋಷ ನಿರ್ವಹಣೆ ಮತ್ತು ಮೇಲ್ವಿಚಾರಣೆ
- Microsoft ಫೌಂಡ್ರಿ ಲೋಕಲ್ ಸೇವೆ ವಾಸ್ತುಶಿಲ್ಪ
- ಸ್ಥಳೀಯ AI ಸೇವೆಗಳ ಕಾರ್ಯಕ್ಷಮತೆ ಸುಧಾರಣಾ ತಂತ್ರಗಳು

## ಮುಂದಿನ ಹಂತಗಳು

- ಮಾದರಿ 08: ವಿಂಡೋಸ್ 11 ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ವೇಷಿಸಿ
- ಮಾದರಿ 09: ಮಲ್ಟಿ-ಏಜೆಂಟ್ ಆರ್ಕೆಸ್ಟ್ರೇಶನ್ ಪ್ರಯತ್ನಿಸಿ
- ಮಾದರಿ 10: ಫೌಂಡ್ರಿ ಲೋಕಲ್ ಅನ್ನು ಟೂಲ್ಸ್ ಸಂಯೋಜನೆಯಾಗಿ ಕಲಿಯಿರಿ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->