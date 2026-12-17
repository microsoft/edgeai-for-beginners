# ಮಾದರಿ 01: OpenAI SDK ಮೂಲಕ ತ್ವರಿತ ಚಾಟ್

ಸ್ಥಳೀಯ AI ನಿರ್ಣಯಕ್ಕಾಗಿ Microsoft Foundry Local ಜೊತೆಗೆ OpenAI SDK ಅನ್ನು ಹೇಗೆ ಬಳಸುವುದು ಎಂಬುದನ್ನು ತೋರಿಸುವ ಸರಳ ಚಾಟ್ ಉದಾಹರಣೆ.

## ಅವಲೋಕನ

ಈ ಮಾದರಿ ಹೇಗೆ ಮಾಡುವುದು ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ:
- Foundry Local ಜೊತೆಗೆ OpenAI Python SDK ಬಳಸುವುದು
- Azure OpenAI ಮತ್ತು ಸ್ಥಳೀಯ Foundry ಸಂರಚನೆಗಳನ್ನು ಎರಡನ್ನೂ ನಿರ್ವಹಿಸುವುದು
- ಸರಿಯಾದ ದೋಷ ನಿರ್ವಹಣೆ ಮತ್ತು ಬ್ಯಾಕ್ಅಪ್ ತಂತ್ರಗಳನ್ನು ಜಾರಿಗೆ ತರುವುದು
- ಸೇವೆ ನಿರ್ವಹಣೆಗೆ FoundryLocalManager ಬಳಸುವುದು

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- **Foundry Local**: ಸ್ಥಾಪಿಸಲಾಗಿದೆ ಮತ್ತು PATH ನಲ್ಲಿ ಲಭ್ಯವಿದೆ
- **Python**: 3.11–3.13 (ಹಂಚಿಕೊಂಡ Module08 ಅವಶ್ಯಕತೆಗಳು)
- **ಮಾದರಿ**: Foundry Local ನಲ್ಲಿ ಲಭ್ಯವಿರುವ ಮಾದರಿಯ ಅಲಿಯಾಸ್ (ಡೀಫಾಲ್ಟ್: `qwen3-0.6b`)

## ಸ್ಥಾಪನೆ

1. **Python ಪರಿಸರವನ್ನು ಸಿದ್ಧಪಡಿಸಿ:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ (ಐಚ್ಛಿಕ):** ಹೊಂದಿಸಿ `MODEL` ಅನ್ನು Foundry Local ಕ್ಯಾಟಲಾಗ್ ಅಲಿಯಾಸ್‌ಗೆ. SDK ಅದನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ ಲೋಡ್ ಮಾಡುತ್ತದೆ.

## ಬಳಕೆ

### Foundry Local (ಡೀಫಾಲ್ಟ್)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

ಕ್ಲೌಡ್ ಮಾರ್ಗವು ಸಾಮಾನ್ಯವಾಗಿ ಲಭ್ಯವಿರುವ Microsoft Foundry Models v1 API ಅನ್ನು ಬಳಸುತ್ತದೆ ಇಲ್ಲಿ
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; ದಿನಾಂಕಸಹಿತ API-ಆವೃತ್ತಿ ಸೆಟ್ಟಿಂಗ್ ಅಗತ್ಯವಿಲ್ಲ.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## ಕೋಡ್ ವೈಶಿಷ್ಟ್ಯಗಳು

### FoundryLocalManager ಏಕೀಕರಣ

ಸರಿಯಾದ ಸೇವೆ ನಿರ್ವಹಣೆಗೆ ಅಧಿಕೃತ Foundry Local SDK ಅನ್ನು ಈ ಮಾದರಿ ಬಳಸುತ್ತದೆ:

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

### ದೋಷ ನಿರ್ವಹಣೆ

ಈ ಮಾದರಿಯು ಮಾದರಿ ಲೋಡ್ ಮಾಡುವಿಕೆ ಮತ್ತು ವಿನಂತಿ ದೋಷಗಳನ್ನು ವರದಿ ಮಾಡುತ್ತದೆ. ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಕೀ ಕಾನ್ಫಿಗರ್ ಮಾಡಿದಾಗ Azure OpenAI ಲಭ್ಯವಿರುತ್ತದೆ.

## ಪರಿಸರ ಚರಗಳು

| ಚರ | ವಿವರಣೆ | ಡೀಫಾಲ್ಟ್ | ಅಗತ್ಯವಿದೆ |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local ಅಲಿಯಾಸ್ ಅಥವಾ Azure ನಿಯೋಜನೆಯ ಹೆಸರು | `qwen3-0.6b` | ಇಲ್ಲ |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI ಸಂಪನ್ಮೂಲ ಎಂಡ್‌ಪಾಯಿಂಟ್, ಇಲ್ಲದೆ `/openai/v1/` | - | Azure ಗಾಗಿ |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API ಕೀಲಿ | - | Azure ಗಾಗಿ |

## ಸಮಸ್ಯೆ ಪರಿಹಾರ

### ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು

1. **SDK ಆಮದು ದೋಷ:** ನಿರ್ದಿಷ್ಟ ಆವೃತ್ತಿಗೆ ಪಿನ್ ಮಾಡಲಾದ Module08 ಅವಶ್ಯಕತೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ.

2. **ಸಂಪರ್ಕ ನಿರಾಕರಿಸಲಾಗಿದೆ:**
   - ಆಯ್ಕೆಮಾಡಿದ ಕ್ಯಾಟಲಾಗ್ ಅಲಿಯಾಸ್ ಲಭ್ಯವಿದೆಯೇ ಮತ್ತು ಸ್ಥಳೀಯ ರನ್‌ಟೈಮ್ ಸ್ಥಾಪಿತವಾಗಿದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.

3. **ಮಾದರಿ ಕಂಡುಬಂದಿಲ್ಲ:**
   - ಲಭ್ಯವಿರುವ ಮಾದರಿಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ: `foundry model ls`
   - ಇದರೊಂದಿಗೆ ಅಲಿಯಾಸ್ ಪರಿಶೀಲಿಸಿ `manager.catalog.list_models()` ಮತ್ತು ಡೌನ್‌ಲೋಡ್ ಅನ್ನು ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.

### ಪರಿಶೀಲನೆ

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## ಉಲ್ಲೇಖಗಳು

- [Foundry Local ಡಾಕ್ಯುಮೆಂಟೇಶನ್](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-ಸಮ್ಮತ API ಉಲ್ಲೇಖ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->