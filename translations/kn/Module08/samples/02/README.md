# ಮಾದರಿ 02: OpenAI SDK ಏಕೀಕರಣ

OpenAI Python SDK ನೊಂದಿಗೆ ಉನ್ನತ ಮಟ್ಟದ ಏಕೀಕರಣವನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತದೆ, Microsoft Foundry Local ಮತ್ತು Azure OpenAI ಎರಡನ್ನೂ ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರತಿಕ್ರಿಯೆಗಳೊಂದಿಗೆ ಮತ್ತು ಸರಿಯಾದ ದೋಷ ನಿರ್ವಹಣೆಯೊಂದಿಗೆ ಬೆಂಬಲಿಸುತ್ತದೆ.

## ಅವಲೋಕನ

ಈ ಮಾದರಿ ತೋರಿಸುತ್ತದೆ:
- Foundry Local ಮತ್ತು Azure OpenAI ನಡುವೆ ನಿರಂತರ ಸ್ವಿಚಿಂಗ್
- ಉತ್ತಮ ಬಳಕೆದಾರ ಅನುಭವಕ್ಕಾಗಿ ಸ್ಟ್ರೀಮಿಂಗ್ ಚಾಟ್ ಪೂರ್ಣತೆಗಳು
- FoundryLocalManager SDK ಯ ಸರಿಯಾದ ಬಳಕೆ
- ಬಲವಾದ ದೋಷ ನಿರ್ವಹಣೆ ಮತ್ತು ಬ್ಯಾಕ್ಅಪ್ ಯಂತ್ರಗಳು
- ಉತ್ಪಾದನೆಗೆ ಸಿದ್ಧವಾದ ಕೋಡ್ ಮಾದರಿಗಳು

Azure ಕ್ಲೌಡ್ ಮಾರ್ಗವು GA Microsoft Foundry Models v1 API ಅನ್ನು ಬಳಸುತ್ತದೆ. ಇದನ್ನು ಹೊಂದಿಸಿ
ಪಥವಿಲ್ಲದ ಸಂಪನ್ಮೂಲ ಎಂಡ್‌ಪಾಯಿಂಟ್; ಮಾದರಿ ಇದಕ್ಕೆ ಸೇರಿಸುತ್ತದೆ `/openai/v1/` ಮತ್ತು ಅಗತ್ಯವಿಲ್ಲ
ಒಂದು `api-version` ಸೆಟ್ಟಿಂಗ್.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- **Foundry Local**: ಸ್ಥಾಪಿಸಲಾಗಿದೆ (SDK ಆಯ್ಕೆಮಾಡಿದ ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡುತ್ತದೆ ಮತ್ತು ಐಚ್ಛಿಕ HTTP ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸಬಹುದು)
- **Python**: ಹಂಚಿಕೊಂಡ Module08 ಅವಶ್ಯಕತೆಗಳು ಮತ್ತು OpenAI SDK ಜೊತೆಗೆ 3.11–3.13
- **Azure OpenAI**: ಮಾನ್ಯ endpoint ಮತ್ತು API key (ಕ್ಲೌಡ್ inference ಗಾಗಿ)

## ಸ್ಥಾಪನೆ

1. **Python ಪರಿಸರವನ್ನು ಹೊಂದಿಸಿ:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **ಸ್ಥಳೀಯ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ (ಐಚ್ಛಿಕ):** ಹೊಂದಿಸಿ `MODEL` ಕ್ಯಾಟಲಾಗ್ ಅಲಿಯಾಸ್‌ಗೆ; ಡೀಫಾಲ್ಟ್ ಮೌಲ್ಯವು `qwen3-0.6b`.

ಮಾದರಿಯು ಯಾವುದೇ ಗೋಚರ ಪಠ್ಯವನ್ನು ಹಿಂತಿರುಗಿಸದಿದ್ದಾಗ ಅಥವಾ ಅದರ
ಔಟ್‌ಪುಟ್ ಮಿತಿಯನ್ನು ತಲುಪಿದಾಗ ಸ್ಟ್ರೀಮಿಂಗ್ ಉದಾಹರಣೆಯು ಎಚ್ಚರಿಸುತ್ತದೆ. HTTP ಯಶಸ್ಸಿನ ಪ್ರತಿಕ್ರಿಯೆ ಎಂದರೆ ಉತ್ತರ ಯಾವಾಗಲೂ ಪೂರ್ಣವಾಗಿದೆ ಎಂದರ್ಥವಲ್ಲ.
ಡೀಫಾಲ್ಟ್ Foundry Local Qwen3 ಮಾದರಿಯೊಂದಿಗೆ, ಕ್ವಿಕ್‌ಸ್ಟಾರ್ಟ್ ದಾಖಲಿತ
`/no_think` ಸ್ವಿಚ್ ಅನ್ನು ಸೇರಿಸುತ್ತದೆ ಮತ್ತು ಕಿರು ಡೆಮೊದಲ್ಲಿ ಗೋಚರ ಪಠ್ಯಕ್ಕೆ ಸಾಕಷ್ಟು ಅವಕಾಶವಿರಲು ಕನಿಷ್ಠ 512 ಔಟ್‌ಪುಟ್ ಟೋಕನ್‌ಗಳನ್ನು ಬಳಸುತ್ತದೆ
ಇತರ ಪ್ರೊವೈಡರ್‌ಗಳು ಮತ್ತು ಮಾದರಿ ಅಲಿಯಾಸ್‌ಗಳು ತಮ್ಮ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಹಾಗೆಯೇ ಉಳಿಸಿಕೊಳ್ಳುತ್ತವೆ.

## ಬಳಕೆ ದೃಶ್ಯಗಳು

### Foundry Local (ಡೀಫಾಲ್ಟ್)

**ಆಯ್ಕೆ 1: FoundryLocalManager ಬಳಕೆ (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)**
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

## ಕೋಡ್ ವಾಸ್ತುಶಿಲ್ಪ

### ಕ್ಲೈಂಟ್ ಫ್ಯಾಕ್ಟರಿ ಮಾದರಿ

ಮಾದರಿ ಸೂಕ್ತ ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ರಚಿಸಲು ಫ್ಯಾಕ್ಟರಿ ಮಾದರಿಯನ್ನು ಬಳಸುತ್ತದೆ:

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

### ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರತಿಕ್ರಿಯೆಗಳು

ಮಾದರಿ ನೈಜ-ಸಮಯ ಪ್ರತಿಕ್ರಿಯೆ ಉತ್ಪಾದನೆಗಾಗಿ ಸ್ಟ್ರೀಮಿಂಗ್ ಅನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತದೆ:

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

## ಪರಿಸರ ಚರಗಳು

### Foundry Local ಸಂರಚನೆ

| ಚರ | ವಿವರಣೆ | ಪೂರ್ವನಿಯೋಜಿತ | ಅಗತ್ಯವಿದೆಯೇ |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local ಅಲಿಯಾಸ್ ಅಥವಾ Azure ನಿಯೋಜನೆಯ ಹೆಸರು | `qwen3-0.6b` | ಇಲ್ಲ |

### Azure OpenAI ಸಂರಚನೆ

| ವೇರಿಯಬಲ್ | ವಿವರಣೆ | ಡೀಫಾಲ್ಟ್ | ಅಗತ್ಯ |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI ಸಂಪನ್ಮೂಲ ಎಂಡ್‌ಪಾಯಿಂಟ್ | - | ಹೌದು |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API ಕೀಲಿ | - | ಹೌದು |
| `MODEL` | Azure ನಿಯೋಜನೆಯ ಹೆಸರು | `your-deployment-name` | ಹೌದು |

## ಉನ್ನತ ವೈಶಿಷ್ಟ್ಯಗಳು

### ಸ್ವಯಂಚಾಲಿತ ಸೇವಾ ಪತ್ತೆ

ಮಾದರಿ ಪರಿಸರ ಚರಗಳ ಆಧಾರದ ಮೇಲೆ ಸೂಕ್ತ ಸೇವೆಯನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪತ್ತೆಹಚ್ಚುತ್ತದೆ:

1. **Azure Mode**: ಒಂದು ವೇಳೆ `AZURE_OPENAI_ENDPOINT` ಮತ್ತು `AZURE_OPENAI_API_KEY` ಹೊಂದಿಸಿದ್ದರೆ
2. **Foundry Local**: Azure credentials ಕಾನ್ಫಿಗರ್ ಮಾಡದಿದ್ದಾಗ ಡೀಫಾಲ್ಟ್ ಆಗಿ ಬಳಸಲಾಗುತ್ತದೆ

### ದೋಷ ನಿರ್ವಹಣೆ

- ಸಮಸ್ಯೆ ಪರಿಹಾರಕ್ಕಾಗಿ ಸ್ಪಷ್ಟ ದೋಷ ಸಂದೇಶಗಳು
- ಸಮಸ್ಯೆ ಪರಿಹಾರಕ್ಕಾಗಿ ಸ್ಪಷ್ಟ ದೋಷ ಸಂದೇಶಗಳು
- ನೆಟ್‌ವರ್ಕ್ ಸಮಸ್ಯೆಗಳಿಗೆ ಸೂಕ್ತ ಅಪವಾದ ನಿರ್ವಹಣೆ
- ಅಗತ್ಯ ಪರಿಸರ ಚರಗಳ ಮೌಲ್ಯೀಕರಣ

## ಕಾರ್ಯಕ್ಷಮತೆ ಪರಿಗಣನೆಗಳು

### ಸ್ಥಳೀಯ ಮತ್ತು ಮೇಘ ವ್ಯವಹಾರಗಳು

**Foundry Local ಲಾಭಗಳು:**
- ✅ ಯಾವುದೇ API ವೆಚ್ಚವಿಲ್ಲ
- ✅ ಡೇಟಾ ಗೌಪ್ಯತೆ (ಯಂತ್ರದಿಂದ ಡೇಟಾ ಹೊರಬರದು)
- ✅ ಬೆಂಬಲಿತ ಮಾದರಿಗಳಿಗೆ ಕಡಿಮೆ ವಿಳಂಬ
- ✅ ಆಫ್‌ಲೈನ್ ಕಾರ್ಯಾಚರಣೆ

**Azure OpenAI ಲಾಭಗಳು:**
- ✅ ಇತ್ತೀಚಿನ ದೊಡ್ಡ ಮಾದರಿಗಳಿಗೆ ಪ್ರವೇಶ
- ✅ ಹೆಚ್ಚಿನ ಥ್ರೂಪುಟ್
- ✅ ಸ್ಥಳೀಯ ಗಣನೆ ಅಗತ್ಯವಿಲ್ಲ
- ✅ ಎಂಟರ್‌ಪ್ರೈಸ್-ಗ್ರೇಡ್ SLA

## ಸಮಸ್ಯೆ ಪರಿಹಾರ

### ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು

1. **SDK ಆಮದು ದೋಷ:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure ದೃಢೀಕರಣ ದೋಷಗಳು:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **ಮಾದರಿ ಲಭ್ಯವಿಲ್ಲ:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಗಳು

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## ಮುಂದಿನ ಹಂತಗಳು

- **ಮಾದರಿ 03**: ಮಾದರಿ ಪತ್ತೆ ಮತ್ತು ಬೆಂಚ್ಮಾರ್ಕಿಂಗ್
- **ಮಾದರಿ 04**: ಚೈನ್‌ಲಿಟ್ RAG ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಾಣ
- **ಮಾದರಿ 05**: ಬಹು-ಏಜೆಂಟ್ ಸಂಯೋಜನೆ
- **ಮಾದರಿ 06**: ಮಾದರಿಗಳನ್ನು ಉಪಕರಣಗಳಾಗಿ ಮಾರ್ಗದರ್ಶನ

## ಉಲ್ಲೇಖಗಳು

- [Azure OpenAI ಡಾಕ್ಯುಮೆಂಟೇಶನ್](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API ಜೀವನಚಕ್ರ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK ಉಲ್ಲೇಖ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK ಡಾಕ್ಯುಮೆಂಟೇಶನ್](https://github.com/openai/openai-python)
- [ಸ್ಟ್ರೀಮಿಂಗ್ ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಗಳ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->