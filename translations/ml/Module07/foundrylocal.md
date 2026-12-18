# Windows-ലും Mac-ലും Foundry Local

Windows-ലും Mac-ലും Microsoft Foundry Local ഇൻസ്റ്റാൾ ചെയ്യാനും പ്രവർത്തിപ്പിക്കാനും സംയോജിപ്പിക്കാനും ഈ ഗൈഡ് നിങ്ങളെ സഹായിക്കുന്നു. എല്ലാ ഘട്ടങ്ങളും കമാൻഡുകളും Microsoft Learn ഡോക്യുമെന്റേഷനുമായി പരിശോധിച്ച് സ്ഥിരീകരിച്ചിട്ടുണ്ട്.

- ആരംഭിക്കുക: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- ആർക്കിടെക്ചർ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI റഫറൻസ്: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK-കൾ സംയോജിപ്പിക്കുക: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF മോഡലുകൾ കംപൈൽ ചെയ്യുക (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: പ്രാദേശികമോ ക്ലൗഡിലോ: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) ഇൻസ്റ്റാൾ ചെയ്യുക / Windows-ൽ അപ്‌ഗ്രേഡ് ചെയ്യുക

- ഇൻസ്റ്റാൾ ചെയ്യുക:
```cmd
winget install Microsoft.FoundryLocal
```
- അപ്‌ഗ്രേഡ് ചെയ്യുക:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- പതിപ്പ് പരിശോധിക്കുക:
```cmd
foundry --version
```
     
**ഇൻസ്റ്റാൾ ചെയ്യുക / Mac**

**macOS**: 
ഒരു ടെർമിനൽ തുറന്ന് താഴെപ്പറയുന്ന കമാൻഡ് പ്രവർത്തിപ്പിക്കുക:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI അടിസ്ഥാനകാര്യങ്ങൾ (മൂന്ന് വിഭാഗങ്ങൾ)

- മോഡൽ:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- സേവനം:
```cmd
foundry server --help
foundry server status
foundry status
```
- കാഷെ:
```cmd
foundry cache --help
foundry cache list
```

കുറിപ്പുകൾ:
- സേവനം OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന REST API ലഭ്യമാക്കുന്നു. എൻഡ്‌പോയിന്റ് പോർട്ട് ചലനാത്മകമായി അനുവദിക്കുന്നതാണ്; അത് കണ്ടെത്താൻ `foundry server status` ഉപയോഗിക്കുക.
- സൗകര്യത്തിനായി SDK-കൾ ഉപയോഗിക്കുക; പിന്തുണയുള്ളിടത്ത് അവ എൻഡ്‌പോയിന്റ് സ്വയമേവ കണ്ടെത്തും.
- Windows Foundry Local v2.5.0-ൽ, small-chat എന്ന അപരനാമം `qwen3-0.6b` ഇതിലേക്ക് പരിഹരിക്കപ്പെടുന്നു `qwen3-0.6b-generic-cpu:4`. CLI-യിൽ അപരനാമവും OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന അഭ്യർത്ഥനകളിൽ പരിഹരിച്ച വേരിയന്റ് ID-യും ഉപയോഗിക്കുക. കാറ്റലോഗ് എൻട്രികളും ഉപയോഗിക്കാവുന്ന വേരിയന്റുകളും ഉപകരണം, ഹാർഡ്‌വെയർ, കാറ്റലോഗിന്റെ ലഭ്യത എന്നിവയെ ആശ്രയിച്ചിരിക്കുന്നു; ലക്ഷ്യ മെഷീനിൽ `foundry model list` പരിശോധിക്കുക.
- കാണുക [Foundry Local v2.5.0 റിലീസ് കുറിപ്പുകൾ](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK ക്വിക്ക്‌സ്റ്റാർട്ടുകൾ](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)കൂടാതെ [നിലവിലെ SDK റഫറൻസ്](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) പ്രാദേശിക എൻഡ്‌പോയിന്റ് കണ്ടെത്തുക (ചലനാത്മക പോർട്ട്)

സേവനം ആരംഭിക്കുമ്പോഴെല്ലാം Foundry Local ഒരു ചലനാത്മക പോർട്ട് അനുവദിക്കുന്നു:
```cmd
foundry server status
```
റിപ്പോർട്ട് ചെയ്ത `http://localhost:<PORT>` നിങ്ങളുടെ `base_url` ആയി, OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന പാതകൾക്കൊപ്പം (ഉദാഹരണത്തിന്, `/v1/chat/completions`).

## 4) OpenAI Python SDK ഉപയോഗിച്ചുള്ള ദ്രുത പരിശോധന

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
റഫറൻസുകൾ:
- SDK സംയോജനം: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) നിങ്ങളുടെ സ്വന്തം മോഡൽ കൊണ്ടുവരിക (Olive ഉപയോഗിച്ച് കംപൈൽ ചെയ്യുക)

കാറ്റലോഗിൽ ഇല്ലാത്ത ഒരു മോഡൽ ആവശ്യമുണ്ടെങ്കിൽ, Foundry Local-നായി Olive ഉപയോഗിച്ച് അത് ONNX-ലേക്ക് കംപൈൽ ചെയ്യുക.

ഉയർന്ന തലത്തിലുള്ള പ്രവാഹം (ഘട്ടങ്ങൾക്കായി ഡോക്യുമെന്റേഷൻ കാണുക):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
ഡോക്യുമെന്റേഷൻ:
- BYOM കംപൈൽ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) പ്രശ്‌നപരിഹാരം

- സേവന നിലയും ലോഗുകളും പരിശോധിക്കുക:
```cmd
foundry server status
foundry status
```
- കാഷെ മായ്ക്കുകയോ മാറ്റുകയോ ചെയ്യുക:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- ഏറ്റവും പുതിയ പ്രിവ്യൂ പതിപ്പിലേക്ക് അപ്‌ഡേറ്റ് ചെയ്യുക:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) ബന്ധപ്പെട്ട Windows ഡെവലപ്പർ അനുഭവം

- Foundry Local, Windows ML എന്നിവ ഉൾപ്പെടെയുള്ള Windows-ലെ പ്രാദേശിക AI-യും ക്ലൗഡ് AI-യും സംബന്ധിച്ച തിരഞ്ഞെടുപ്പുകൾ:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Local ഉള്ള VS Code AI Toolkit (ഉപയോഗിച്ച് `foundry server status` ചാറ്റ് എൻഡ്‌പോയിന്റ് URL നേടുക):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[അടുത്ത Windows ഡെവലപ്പർ](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->