# സാമ്പിൾ 01: OpenAI SDK വഴി വേഗത്തിലുള്ള ചാറ്റ്

പ്രാദേശിക AI ഇൻഫറൻസിനായി Microsoft Foundry Local ഉപയോഗിച്ച് OpenAI SDK എങ്ങനെ ഉപയോഗിക്കാമെന്ന് കാണിക്കുന്ന ഒരു ലളിതമായ ചാറ്റ് ഉദാഹരണം.

## അവലോകനം

ഈ സാമ്പിൾ കാണിക്കുന്നു:
- Foundry Local ഉപയോഗിച്ച് OpenAI Python SDK എങ്ങനെ ഉപയോഗിക്കാമെന്ന്
- Azure OpenAIയും പ്രാദേശിക Foundry കോൺഫിഗറേഷനുകളും എങ്ങനെ കൈകാര്യം ചെയ്യാമെന്ന്
- ശരിയായ പിശക് കൈകാര്യം ചെയ്യലും ഫാൾബാക്ക് തന്ത്രങ്ങളും എങ്ങനെ നടപ്പിലാക്കാമെന്ന്
- സർവീസ് മാനേജ്മെന്റിനായി FoundryLocalManager എങ്ങനെ ഉപയോഗിക്കാമെന്ന്

## മുൻകൂട്ടി ആവശ്യങ്ങൾ

- **Foundry Local**: ഇൻസ്റ്റാൾ ചെയ്തതും PATH-ൽ ലഭ്യവുമാണ്
- **Python**: 3.11–3.13 (പങ്കിട്ട Module08 ആവശ്യകതകൾ)
- **മോഡൽ**: Foundry Local-ൽ ലഭ്യമായ ഒരു മോഡൽ അപരനാമം (default: `qwen3-0.6b`)

## ഇൻസ്റ്റലേഷൻ

1. **Python പരിസ്ഥിതി സജ്ജീകരിക്കുക:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **ആശ്രിതത്വങ്ങൾ ഇൻസ്റ്റാൾ ചെയ്യുക:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **ഒരു മോഡൽ തിരഞ്ഞെടുക്കുക (ഐച്ഛികം):** ഇങ്ങനെ സജ്ജമാക്കുക `MODEL` ഒരു Foundry Local കാറ്റലോഗ് അപരനാമത്തിലേക്ക്. SDK അത് ഡൗൺലോഡ് ചെയ്ത് ലോഡ് ചെയ്യുന്നു.

## ഉപയോഗം

### Foundry Local (ഡീഫോൾട്ട്)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

ക്ലൗഡ് പാത പൊതുവായി ലഭ്യമായ Microsoft Foundry Models v1 API-യിൽ
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; തീയതി ചേർത്ത API-version ക്രമീകരണം ആവശ്യമില്ല.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## കോഡ് സവിശേഷതകൾ

### FoundryLocalManager ഇന്റഗ്രേഷൻ

ശരിയായ സർവീസ് മാനേജ്മെന്റിനായി ഔദ്യോഗിക Foundry Local SDK ഉപയോഗിക്കുന്നു:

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

### പിശക് കൈകാര്യം ചെയ്യൽ

മാതൃക മോഡൽ ലോഡിംഗും അഭ്യർത്ഥനയുമായി ബന്ധപ്പെട്ട പിശകുകളും റിപ്പോർട്ട് ചെയ്യുന്നു. എൻഡ്‌പോയിന്റും കീയും ക്രമീകരിച്ചിരിക്കുമ്പോൾ Azure OpenAI ലഭ്യമായിരിക്കും.

## പരിസ്ഥിതി വ്യത്യാസങ്ങൾ

| വേരിയബിൾ | വിവരണം | സ്ഥിരസ്ഥിതി | ആവശ്യമാണ് |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local അപരനാമം അല്ലെങ്കിൽ Azure വിന്യാസത്തിന്റെ പേര് | `qwen3-0.6b` | ഇല്ല |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI റിസോഴ്‌സ് എൻഡ്‌പോയിന്റ്, ഇതില്ലാതെ `/openai/v1/` | - | Azure-നായി |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API കീ | - | Azure-നായി |

## പ്രശ്നപരിഹാരം

### സാധാരണ പ്രശ്നങ്ങൾ

1. **SDK ഇറക്കുമതി പിശക്:** പിൻ ചെയ്‌ത Module08 ആവശ്യകതകൾ ഇൻസ്റ്റാൾ ചെയ്യുക.

2. **കണക്ഷൻ നിരസിച്ചു:**
   - തിരഞ്ഞെടുത്ത കാറ്റലോഗ് അപരനാമം ലഭ്യമാണെന്നും ലോക്കൽ റൺടൈം ഇൻസ്റ്റാൾ ചെയ്തിട്ടുണ്ടെന്നും ഉറപ്പാക്കുക.

3. **മോഡൽ കണ്ടെത്തിയില്ല:**
   - ലഭ്യമായ മോഡലുകൾ പട്ടികപ്പെടുത്തുക: `foundry model ls`
   - ഈ അപരനാമം പരിശോധിക്കുക `manager.catalog.list_models()` തുടർന്ന് ഡൗൺലോഡ് വീണ്ടും ശ്രമിക്കുക.

### സ്ഥിരീകരണം

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## റഫറൻസുകൾ

- [Foundry Local ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-സഹജമായ API റഫറൻസ്](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->