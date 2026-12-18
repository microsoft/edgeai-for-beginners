# സാമ്പിൾ 02: OpenAI SDK ഇന്റഗ്രേഷൻ

OpenAI Python SDK-യുമായി ആധുനിക ഇന്റഗ്രേഷൻ പ്രദർശിപ്പിക്കുന്നു, Microsoft Foundry Local-നും Azure OpenAI-നും സ്ട്രീമിംഗ് പ്രതികരണങ്ങളോടും ശരിയായ പിശക് കൈകാര്യം ചെയ്യലോടും പിന്തുണ നൽകുന്നു.

## അവലോകനം

ഈ സാമ്പിൾ കാണിക്കുന്നു:
- Foundry Local-നും Azure OpenAI-നും ഇടയിൽ സുതാര്യമായ സ്വിച്ച് ചെയ്യൽ
- മെച്ചപ്പെട്ട ഉപയോക്തൃ അനുഭവത്തിനായി സ്ട്രീമിംഗ് ചാറ്റ് പൂർത്തീകരണങ്ങൾ
- FoundryLocalManager SDK-യുടെ ശരിയായ ഉപയോഗം
- ശക്തമായ പിശക് കൈകാര്യം ചെയ്യലും ഫാൾബാക്ക് മെക്കാനിസങ്ങളുമാണ്
- പ്രൊഡക്ഷൻ-സജ്ജമായ കോഡ് മാതൃകകൾ

Azure ക്ലൗഡ് പാത്ത് GA Microsoft Foundry Models v1 API ഉപയോഗിക്കുന്നു. സജ്ജീകരിക്കുക
പാത്തില്ലാത്ത റിസോഴ്‌സ് എൻഡ്‌പോയിന്റായി; സാമ്പിൾ ചേർക്കുന്നു `/openai/v1/` കൂടാതെ ഇത് ആവശ്യപ്പെടുന്നില്ല
ഒരു `api-version` ക്രമീകരണം.

## മുൻകൂട്ടി ആവശ്യങ്ങൾ

- **Foundry Local**: ഇൻസ്റ്റാൾ ചെയ്തു (SDK തിരഞ്ഞെടുത്ത മോഡൽ ലോഡ് ചെയ്യുകയും ഐച്ഛിക HTTP സേവനം ആരംഭിക്കുകയും ചെയ്യാം)
- **Python**: പങ്കിട്ട Module08 ആവശ്യകതകളും OpenAI SDK-യും സഹിതം 3.11–3.13
- **Azure OpenAI**: സാധുവായ എൻഡ്‌പോയിന്റും API കീയും (ക്ലൗഡ് ഇൻഫറൻസിനായി)

## ഇൻസ്റ്റലേഷൻ

1. **Python പരിസ്ഥിതി സജ്ജീകരിക്കുക:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **ആശ്രിതങ്ങൾ ഇൻസ്റ്റാൾ ചെയ്യുക:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **ഒരു ലോക്കൽ മോഡൽ തിരഞ്ഞെടുക്കുക (ഐച്ഛികം):** സജ്ജമാക്കുക `MODEL` ഒരു കാറ്റലോഗ് അപരനാമമായി; സ്ഥിരസ്ഥിതി `qwen3-0.6b`.

മോഡൽ ദൃശ്യമാകുന്ന ടെക്സ്റ്റൊന്നും നൽകാതിരിക്കുകയോ അതിന്റെ
ഔട്ട്പുട്ട് പരിധിയിലെത്തുകയോ ചെയ്യുമ്പോൾ സ്ട്രീമിംഗ് ഉദാഹരണം മുന്നറിയിപ്പ് നൽകുന്നു. HTTP വിജയ പ്രതികരണം എല്ലായ്പ്പോഴും ഉത്തരം പൂർണ്ണമാണെന്ന് അർത്ഥമാക്കുന്നില്ല.
സ്ഥിരസ്ഥിതിയായ Foundry Local Qwen3 മോഡലിൽ, ക്വിക്ക്സ്റ്റാർട്ട് രേഖപ്പെടുത്തിയിരിക്കുന്ന
`/no_think` സ്വിച്ച് ചേർക്കുകയും, ചെറിയ ഡെമോയിൽ ദൃശ്യമാകുന്ന ടെക്സ്റ്റിന് മതിയായ ഇടമുണ്ടാകാൻ കുറഞ്ഞത് 512 ഔട്ട്പുട്ട് ടോക്കണുകൾ ഉപയോഗിക്കുകയും ചെയ്യുന്നു
മറ്റ് പ്രൊവൈഡറുകളും മോഡൽ അപരനാമങ്ങളും അവയുടെ നിലവിലുള്ള ക്രമീകരണങ്ങൾ നിലനിർത്തുന്നു.

## ഉപയോഗ സാഹചര്യങ്ങൾ

### Foundry Local (ഡീഫോൾട്ട്)

**ഓപ്ഷൻ 1: FoundryLocalManager ഉപയോഗിച്ച് (ശുപാർശ ചെയ്യുന്നു)**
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

## കോഡ് ആർക്കിടെക്ചർ

### ക്ലയന്റ് ഫാക്ടറി മാതൃക

സാമ്പിൾ അനുയോജ്യമായ ക്ലയന്റുകൾ സൃഷ്ടിക്കാൻ ഫാക്ടറി മാതൃക ഉപയോഗിക്കുന്നു:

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

### സ്ട്രീമിംഗ് പ്രതികരണങ്ങൾ

സാമ്പിൾ റിയൽ-ടൈം പ്രതികരണ സൃഷ്ടിക്കായി സ്ട്രീമിംഗ് പ്രദർശിപ്പിക്കുന്നു:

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

## പരിസ്ഥിതി വേരിയബിളുകൾ

### Foundry Local കോൺഫിഗറേഷൻ

| വേരിയബിൾ | വിവരണം | ഡിഫോൾട്ട് | നിർബന്ധം |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local അപരനാമം അല്ലെങ്കിൽ Azure ഡിപ്ലോയ്മെന്റ് പേര് | `qwen3-0.6b` | ഇല്ല |

### Azure OpenAI കോൺഫിഗറേഷൻ

| വേരിയബിൾ | വിവരണം | സ്ഥിരസ്ഥിതി | ആവശ്യമാണ് |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI റിസോഴ്‌സ് എൻഡ്‌പോയിന്റ് | - | അതെ |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API കീ | - | അതെ |
| `MODEL` | Azure ഡിപ്ലോയ്‌മെന്റ് പേര് | `your-deployment-name` | അതെ |

## ആധുനിക സവിശേഷതകൾ

### ഓട്ടോമാറ്റിക് സർവീസ് കണ്ടെത്തൽ

പരിസ്ഥിതി വേരിയബിളുകളുടെ അടിസ്ഥാനത്തിൽ അനുയോജ്യമായ സർവീസ് സ്വയം കണ്ടെത്തുന്നു:

1. **Azure Mode**: എങ്കിൽ `AZURE_OPENAI_ENDPOINT` യും `AZURE_OPENAI_API_KEY` സജ്ജീകരിച്ചിരിക്കുന്നു
2. **Foundry Local**: Azure ക്രെഡൻഷ്യലുകൾ കോൺഫിഗർ ചെയ്തിട്ടില്ലാത്തപ്പോൾ സ്ഥിരസ്ഥിതിയായി ഉപയോഗിക്കുന്നു

### പിശക് കൈകാര്യം ചെയ്യൽ

- പ്രശ്നപരിഹാരത്തിനായി വ്യക്തമായ പിശക് സന്ദേശങ്ങൾ
- പ്രശ്നപരിഹാരത്തിനായി വ്യക്തമായ പിശക് സന്ദേശങ്ങൾ
- നെറ്റ്‌വർക്ക് പ്രശ്നങ്ങൾക്കായുള്ള ശരിയായ അപവാദ കൈകാര്യം ചെയ്യൽ
- ആവശ്യമായ പരിസ്ഥിതി വേരിയബിളുകളുടെ സാധുതാ പരിശോധന

## പ്രകടന പരിഗണനകൾ

### ലോകൽ vs ക്ലൗഡ് ട്രേഡ്-ഓഫുകൾ

**Foundry Local ന്റെ ഗുണങ്ങൾ:**
- ✅ API ചെലവുകൾ ഇല്ല
- ✅ ഡാറ്റ സ്വകാര്യത (ഡാറ്റ ഉപകരണത്തിൽ നിന്ന് പുറത്തേക്ക് പോവില്ല)
- ✅ പിന്തുണയുള്ള മോഡലുകൾക്ക് കുറഞ്ഞ ലാറ്റൻസി
- ✅ ഓഫ്‌ലൈൻ പ്രവർത്തനം

**Azure OpenAI ന്റെ ഗുണങ്ങൾ:**
- ✅ ഏറ്റവും പുതിയ വലിയ മോഡലുകളിലേക്ക് ആക്‌സസ്
- ✅ ഉയർന്ന ത്രൂപുട്ട്
- ✅ ലോക്കൽ കംപ്യൂട്ട് ആവശ്യകതകളില്ല
- ✅ എന്റർപ്രൈസ്-ഗ്രേഡ് SLA

## പ്രശ്നപരിഹാരം

### സാധാരണ പ്രശ്നങ്ങൾ

1. **SDK ഇറക്കുമതി പിശക്:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure പ്രാമാണീകരണ പിശകുകൾ:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **മോഡൽ ലഭ്യമല്ല:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### ഹെൽത്ത് ചെക്കുകൾ

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## അടുത്ത ഘട്ടങ്ങൾ

- **സാമ്പിൾ 03**: മോഡൽ കണ്ടെത്തലും ബെഞ്ച്മാർക്കിംഗും
- **സാമ്പിൾ 04**: Chainlit RAG അപ്ലിക്കേഷൻ നിർമ്മാണം
- **സാമ്പിൾ 05**: മൾട്ടി-ഏജന്റ് ഓർക്കസ്ട്രേഷൻ
- **സാമ്പിൾ 06**: മോഡലുകൾ-ആസ്-ടൂൾസ് റൂട്ടിംഗ്

## റഫറൻസുകൾ

- [Azure OpenAI ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API ജീവിതചക്രം](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK റഫറൻസ്](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK ഡോക്യുമെന്റേഷൻ](https://github.com/openai/openai-python)
- [സ്ട്രീമിംഗ് കംപ്ലീഷനുകൾക്കുള്ള ഗൈഡ്](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->