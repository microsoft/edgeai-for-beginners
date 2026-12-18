# Windows ਅਤੇ Mac 'ਤੇ Foundry Local

ਇਹ ਗਾਈਡ Windows ਅਤੇ Mac 'ਤੇ Microsoft Foundry Local ਨੂੰ ਇੰਸਟਾਲ ਕਰਨ, ਚਲਾਉਣ ਅਤੇ ਏਕੀਕ੍ਰਿਤ ਕਰਨ ਵਿੱਚ ਤੁਹਾਡੀ ਮਦਦ ਕਰਦੀ ਹੈ। ਸਾਰੇ ਕਦਮਾਂ ਅਤੇ ਕਮਾਂਡਾਂ ਦੀ Microsoft Learn ਦਸਤਾਵੇਜ਼ਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਹੈ।

- ਸ਼ੁਰੂਆਤ ਕਰੋ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- ਆਰਕੀਟੈਕਚਰ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI ਹਵਾਲਾ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDKs ਨੂੰ ਏਕੀਕ੍ਰਿਤ ਕਰੋ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF Models ਕੰਪਾਇਲ ਕਰੋ (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: ਲੋਕਲ ਬਨਾਮ ਕਲਾਉਡ: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) ਇੰਸਟਾਲ ਕਰੋ / Windows 'ਤੇ ਅੱਪਗ੍ਰੇਡ ਕਰੋ

- ਇੰਸਟਾਲ ਕਰੋ:
```cmd
winget install Microsoft.FoundryLocal
```
- ਅੱਪਗ੍ਰੇਡ:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- ਵਰਜਨ ਦੀ ਜਾਂਚ:
```cmd
foundry --version
```
     
**ਇੰਸਟਾਲ ਕਰੋ / Mac**

**MacOS**: 
ਟਰਮੀਨਲ ਖੋਲ੍ਹੋ ਅਤੇ ਹੇਠ ਦਿੱਤੀ ਕਮਾਂਡ ਚਲਾਓ:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ (ਤਿੰਨ ਸ਼੍ਰੇਣੀਆਂ)

- ਮਾਡਲ:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- ਸੇਵਾ:
```cmd
foundry server --help
foundry server status
foundry status
```
- ਕੈਸ਼:
```cmd
foundry cache --help
foundry cache list
```

ਨੋਟਸ:
- ਸੇਵਾ OpenAI-ਅਨੁਕੂਲ REST API ਮੁਹੱਈਆ ਕਰਦੀ ਹੈ। ਐਂਡਪੌਇੰਟ ਪੋਰਟ ਗਤੀਸ਼ੀਲ ਤੌਰ 'ਤੇ ਨਿਰਧਾਰਤ ਹੁੰਦਾ ਹੈ; ਇਸਨੂੰ ਲੱਭਣ ਲਈ ਵਰਤੋ `foundry server status` ਇਸਨੂੰ ਲੱਭਣ ਲਈ।
- ਸਹੂਲਤ ਲਈ SDKs ਵਰਤੋ; ਜਿੱਥੇ ਸਹਾਇਤਾ ਉਪਲਬਧ ਹੋਵੇ, ਇਹ ਆਪਣੇ ਆਪ ਐਂਡਪੌਇੰਟ ਲੱਭ ਲੈਂਦੇ ਹਨ।
- Windows Foundry Local v2.5.0 ਲਈ, small-chat ਉਪਨਾਮ `qwen3-0.6b` ਇਸ ਵਿੱਚ ਬਦਲਦਾ ਹੈ `qwen3-0.6b-generic-cpu:4`. ਉਪਨਾਮ ਨੂੰ CLI ਨਾਲ ਅਤੇ ਹੱਲ ਹੋਏ variant ID ਨੂੰ OpenAI-ਅਨੁਕੂਲ ਬੇਨਤੀਆਂ ਵਿੱਚ ਵਰਤੋ। ਕੈਟਾਲਾਗ ਦੀਆਂ ਐਂਟਰੀਆਂ ਅਤੇ ਵਰਤਣਯੋਗ variants ਡਿਵਾਈਸ, ਹਾਰਡਵੇਅਰ ਅਤੇ ਕੈਟਾਲਾਗ ਦੀ ਉਪਲਬਧਤਾ 'ਤੇ ਨਿਰਭਰ ਕਰਦੇ ਹਨ; ਟਾਰਗੇਟ ਮਸ਼ੀਨ 'ਤੇ `foundry model list` ਇਸਦੀ ਜਾਂਚ ਕਰੋ।
- ਵੇਖੋ [Foundry Local v2.5.0 ਦੀਆਂ ਰਿਲੀਜ਼ ਨੋਟਸ](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK ਦੀਆਂ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤੀ ਗਾਈਡਾਂ](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), ਅਤੇ [ਮੌਜੂਦਾ SDK ਹਵਾਲਾ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) ਲੋਕਲ ਐਂਡਪੌਇੰਟ ਲੱਭੋ (ਗਤੀਸ਼ੀਲ ਪੋਰਟ)

Foundry Local ਹਰ ਵਾਰ ਸੇਵਾ ਸ਼ੁਰੂ ਹੋਣ 'ਤੇ ਇੱਕ ਗਤੀਸ਼ੀਲ ਪੋਰਟ ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ:
```cmd
foundry server status
```
ਦਿਖਾਏ ਗਏ `http://localhost:<PORT>` ਨੂੰ ਆਪਣੇ `base_url` ਵਜੋਂ OpenAI-ਅਨੁਕੂਲ ਪਾਥਾਂ ਨਾਲ ਵਰਤੋ (ਉਦਾਹਰਨ ਲਈ, `/v1/chat/completions`).

## 4) OpenAI Python SDK ਰਾਹੀਂ ਤੁਰੰਤ ਜਾਂਚ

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
ਹਵਾਲੇ:
- SDK ਏਕੀਕਰਨ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) ਆਪਣਾ ਮਾਡਲ ਲਿਆਓ (Olive ਨਾਲ ਕੰਪਾਇਲ ਕਰੋ)

ਜੇ ਤੁਹਾਨੂੰ ਕੈਟਾਲਾਗ ਵਿੱਚ ਨਾ ਹੋਣ ਵਾਲਾ ਮਾਡਲ ਚਾਹੀਦਾ ਹੈ, ਤਾਂ Olive ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇਸਨੂੰ Foundry Local ਲਈ ONNX ਵਿੱਚ ਕੰਪਾਇਲ ਕਰੋ।

ਉੱਚ-ਪੱਧਰੀ ਕਾਰਜ-ਪ੍ਰਵਾਹ (ਕਦਮਾਂ ਲਈ ਦਸਤਾਵੇਜ਼ ਵੇਖੋ):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
ਦਸਤਾਵੇਜ਼:
- BYOM ਕੰਪਾਇਲ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

- ਸੇਵਾ ਦੀ ਸਥਿਤੀ ਅਤੇ ਲੌਗ ਜਾਂਚੋ:
```cmd
foundry server status
foundry status
```
- ਕੈਸ਼ ਸਾਫ਼ ਕਰੋ ਜਾਂ ਇਸਨੂੰ ਕਿਸੇ ਹੋਰ ਥਾਂ ਲਿਜਾਓ:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- ਨਵੀਨਤਮ ਪ੍ਰੀਵਿਊ 'ਤੇ ਅੱਪਡੇਟ ਕਰੋ:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) ਸੰਬੰਧਿਤ Windows Developer Experience

- Windows 'ਤੇ ਲੋਕਲ ਬਨਾਮ ਕਲਾਉਡ AI ਦੇ ਵਿਕਲਪ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ Foundry Local ਅਤੇ Windows ML ਸ਼ਾਮਲ ਹਨ:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Local ਨਾਲ VS Code AI Toolkit (ਵਰਤੋ `foundry server status` ਚੈਟ ਐਂਡਪੌਇੰਟ URL ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[ਅਗਲਾ Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->