# Foundry Local for Windows & Mac

Dis guide go help you install, run, and integrate Microsoft Foundry Local for Windows and Mac. Dem don check all steps and commands against Microsoft Learn docs.

- Start Here: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architecture: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI Reference: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrate SDKs: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Compile HF Models (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: Local vs Cloud: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Install / Upgrade for Windows

- Install:
```cmd
winget install Microsoft.FoundryLocal
```
- Upgrade:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Check version:
```cmd
foundry --version
```
     
**Install / Mac**

**MacOS**: 
Open terminal and run dis command:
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
- The service dey provide OpenAI-compatible REST API. E dey assign endpoint port dynamically; use `foundry server status` to find am.
- Use the SDKs for convenience; dem dey handle endpoint discovery automatically where dem support am.
- For Windows Foundry Local v2.5.0, the small-chat alias `qwen3-0.6b` dey resolve to `qwen3-0.6b-generic-cpu:4`. Use the alias with the CLI and the resolved variant ID for OpenAI-compatible requests. Catalog entries and variants wey you fit use depend on the device, hardware, and wetin dey available for catalog; check `foundry model list` for the target machine.
- See [Foundry Local v2.5.0 release notes](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK quickstarts](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), and [current SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Find the Local Endpoint (Dynamic Port)

Foundry Local dey assign dynamic port every time the service start:
```cmd
foundry server status
```
Use the reported `http://localhost:<PORT>` as your `base_url` with OpenAI-compatible paths (for example, `/v1/chat/completions`).

## 4) Quick Test with OpenAI Python SDK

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

If you need model wey no dey the catalog, compile am to ONNX for Foundry Local using Olive.

High-level flow (check docs for steps):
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
- Clear cache or move am:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Update to the latest preview:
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
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->