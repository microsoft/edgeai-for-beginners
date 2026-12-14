# Foundry Local on Windows & Mac

This guide helps you install, run, and integrate Microsoft Foundry Local on Windows and Mac. All steps and commands are validated against Microsoft Learn docs.

- Get Started: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architecture: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI Reference: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrate SDKs: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Compile HF Models (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: Local vs Cloud: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Install / Upgrade on Windows

- Install:
```cmd
winget install Microsoft.FoundryLocal
```
- Upgrade:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Version check:
```cmd
foundry --version
```
     
**Install / Mac**

**MacOS**: 
Open a terminal and run the following command:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI Basics (Three Categories)

- Model:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Service:
```cmd
foundry server --help
foundry server status
foundry status
```
- Cache:
```cmd
foundry cache --help
foundry cache list
```

Notes:
- The service exposes an OpenAI-compatible REST API. The endpoint port is dynamically allocated; use `foundry server status` to discover it.
- Use the SDKs for convenience; they handle endpoint discovery automatically where supported.
- For Windows Foundry Local v2.5.0, the small-chat alias `qwen3-0.6b` resolves to `qwen3-0.6b-generic-cpu:4`. Use the alias with the CLI and the resolved variant ID in OpenAI-compatible requests. Catalog entries and usable variants depend on the device, hardware, and catalog availability; check `foundry model list` on the target machine.
- See the [Foundry Local v2.5.0 release notes](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK quickstarts](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), and [current SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Discover the Local Endpoint (Dynamic Port)

Foundry Local assigns a dynamic port each time the service starts:
```cmd
foundry server status
```
Use the reported `http://localhost:<PORT>` as your `base_url` with OpenAI-compatible paths (for example, `/v1/chat/completions`).

## 4) Quick Test via OpenAI Python SDK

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
References:
- SDK Integration: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Bring Your Own Model (Compile with Olive)

If you need a model not in the catalog, compile it to ONNX for Foundry Local using Olive.

High-level flow (see docs for steps):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Docs:
- BYOM compile: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Troubleshooting

- Check service status and logs:
```cmd
foundry server status
foundry status
```
- Clear or move cache:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Update to latest preview:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Related Windows Developer Experience

- Windows local vs cloud AI choices, including Foundry Local and Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit with Foundry Local (use `foundry server status` to get the chat endpoint URL):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Next Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->