# Windows ಮತ್ತು Mac ನಲ್ಲಿ Foundry Local

ಈ ಮಾರ್ಗದರ್ಶಿ Windows ಮತ್ತು Mac ನಲ್ಲಿ Microsoft Foundry Local ಅನ್ನು ಸ್ಥಾಪಿಸಲು, ಚಲಾಯಿಸಲು ಮತ್ತು ಸಂಯೋಜಿಸಲು ನಿಮಗೆ ಸಹಾಯ ಮಾಡುತ್ತದೆ. ಎಲ್ಲಾ ಹಂತಗಳು ಮತ್ತು ಆಜ್ಞೆಗಳನ್ನು Microsoft Learn ದಸ್ತಾವೇಜುಗಳೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಗಿದೆ.

- ಪ್ರಾರಂಭಿಸಿ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- ಆರ್ಕಿಟೆಕ್ಚರ್: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI ಉಲ್ಲೇಖ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDKಗಳನ್ನು ಸಂಯೋಜಿಸಿ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF ಮಾದರಿಗಳನ್ನು ಕಂಪೈಲ್ ಮಾಡಿ (ನಿಮ್ಮದೇ ಮಾದರಿಯನ್ನು ತರುವುದು (BYOM)): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: ಸ್ಥಳೀಯ vs ಕ್ಲೌಡ್: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) ಸ್ಥಾಪನೆ / Windows ನಲ್ಲಿ ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿ

- ಸ್ಥಾಪನೆ:
```cmd
winget install Microsoft.FoundryLocal
```
- ಅಪ್‌ಗ್ರೇಡ್:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- ಆವೃತ್ತಿ ಪರಿಶೀಲನೆ:
```cmd
foundry --version
```
     
**ಸ್ಥಾಪನೆ / Mac**

**MacOS**: 
ಟರ್ಮಿನಲ್ ತೆರೆಯಿರಿ ಮತ್ತು ಕೆಳಗಿನ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿ:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI ಮೂಲಭೂತಗಳು (ಮೂರು ವರ್ಗಗಳು)

- ಮಾದರಿ:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- ಸೇವೆ:
```cmd
foundry server --help
foundry server status
foundry status
```
- ಕ್ಯಾಶ್:
```cmd
foundry cache --help
foundry cache list
```

ಟಿಪ್ಪಣಿಗಳು:
- ಸೇವೆಯು OpenAI-ಹೊಂದಾಣಿಕೆಯ REST API ಅನ್ನು ಒದಗಿಸುತ್ತದೆ. ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪೋರ್ಟ್ ಕ್ರಿಯಾತ್ಮಕವಾಗಿ ನಿಯೋಜಿಸಲಾಗುತ್ತದೆ; ಅದನ್ನು ಕಂಡುಹಿಡಿಯಲು ಬಳಸಿ `foundry server status` ಅದನ್ನು ಕಂಡುಹಿಡಿಯಲು.
- ಅನುಕೂಲಕ್ಕಾಗಿ SDKಗಳನ್ನು ಬಳಸಿ; ಬೆಂಬಲಿತವಾಗಿರುವಲ್ಲಿ ಅವು ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪತ್ತೆಹಚ್ಚುತ್ತವೆ.
- Windows Foundry Local v2.5.0 ಗಾಗಿ, small-chat ಅಲಿಯಾಸ್ `qwen3-0.6b` ಇದಕ್ಕೆ ಪರಿಹರಿಸಲ್ಪಡುತ್ತದೆ `qwen3-0.6b-generic-cpu:4`. CLI ಜೊತೆಗೆ ಅಲಿಯಾಸ್ ಅನ್ನು ಮತ್ತು OpenAI-ಹೊಂದಾಣಿಕೆಯ ವಿನಂತಿಗಳಲ್ಲಿ ಪರಿಹರಿಸಲಾದ ರೂಪಾಂತರ ID ಅನ್ನು ಬಳಸಿ. ಕ್ಯಾಟಲಾಗ್ ನಮೂದುಗಳು ಮತ್ತು ಬಳಸಬಹುದಾದ ರೂಪಾಂತರಗಳು ಸಾಧನ, ಹಾರ್ಡ್‌ವೇರ್ ಮತ್ತು ಕ್ಯಾಟಲಾಗ್ ಲಭ್ಯತೆಯ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿರುತ್ತವೆ; ಗುರಿ ಯಂತ್ರದಲ್ಲಿ `foundry model list` ಪರಿಶೀಲಿಸಿ.
- ಇದನ್ನು ನೋಡಿ [Foundry Local v2.5.0 ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK ತ್ವರಿತ ಪ್ರಾರಂಭ ಮಾರ್ಗದರ್ಶಿಗಳು](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), ಮತ್ತು [ಪ್ರಸ್ತುತ SDK ಉಲ್ಲೇಖ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) ಸ್ಥಳೀಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪತ್ತೆಹಚ್ಚಿ (ಕ್ರಿಯಾತ್ಮಕ ಪೋರ್ಟ್)

ಸೇವೆ ಪ್ರಾರಂಭವಾಗುವ ಪ್ರತಿ ಬಾರಿ Foundry Local ಕ್ರಿಯಾತ್ಮಕ ಪೋರ್ಟ್ ಅನ್ನು ನಿಯೋಜಿಸುತ್ತದೆ:
```cmd
foundry server status
```
ವರದಿಯಾದುದನ್ನು ಬಳಸಿ `http://localhost:<PORT>` ನಿಮ್ಮ `base_url` OpenAI-ಹೊಂದಾಣಿಕೆಯ ಮಾರ್ಗಗಳೊಂದಿಗೆ (ಉದಾಹರಣೆಗೆ, `/v1/chat/completions`).

## 4) OpenAI Python SDK ಮೂಲಕ ತ್ವರಿತ ಪರೀಕ್ಷೆ

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
ಉಲ್ಲೇಖಗಳು:
- SDK ಸಂಯೋಜನೆ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) ನಿಮ್ಮದೇ ಮಾದರಿಯನ್ನು ತರುವುದು (Olive ಬಳಸಿ ಕಂಪೈಲ್ ಮಾಡಿ)

ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಇಲ್ಲದ ಮಾದರಿ ನಿಮಗೆ ಬೇಕಾದರೆ, Olive ಬಳಸಿ ಅದನ್ನು Foundry Local ಗಾಗಿ ONNXಗೆ ಕಂಪೈಲ್ ಮಾಡಿ.

ಉನ್ನತ ಮಟ್ಟದ ಕಾರ್ಯಪ್ರವಾಹ (ಹಂತಗಳಿಗಾಗಿ ದಸ್ತಾವೇಜುಗಳನ್ನು ನೋಡಿ):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
ದಸ್ತಾವೇಜುಗಳು:
- BYOM ಕಂಪೈಲ್: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) ದೋಷನಿವಾರಣೆ

- ಸೇವೆಯ ಸ್ಥಿತಿ ಮತ್ತು ಲಾಗ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ:
```cmd
foundry server status
foundry status
```
- ಕ್ಯಾಶ್ ಅನ್ನು ತೆರವುಗೊಳಿಸಿ ಅಥವಾ ಸ್ಥಳಾಂತರಿಸಿ:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- ಇತ್ತೀಚಿನ ಪ್ರಿವ್ಯೂಗೆ ಅಪ್‌ಡೇಟ್ ಮಾಡಿ:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) ಸಂಬಂಧಿತ Windows Developer Experience

- Foundry Local ಮತ್ತು Windows ML ಸೇರಿದಂತೆ, Windows ಸ್ಥಳೀಯ ಅಥವಾ ಕ್ಲೌಡ್ AI ಆಯ್ಕೆಗಳು:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Local ಜೊತೆಗೆ VS Code AI Toolkit (ಬಳಸಿ `foundry server status` ಚಾಟ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ URL ಪಡೆಯಲು):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[ಮುಂದಿನ Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->