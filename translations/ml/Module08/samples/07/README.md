# ഫൗണ്ട്രി ലോക്കൽ എഎപി സാമ്പിൾ

ഈ ഉദാഹരണം കാറ്റലോഗ് മോഡലുകൾ ലോഡ് ചെയ്യാനും അതിന്റെ ഐച്ഛിക HTTP സേവനം ആരംഭിക്കാനും Foundry Local v2 Python SDK ഉപയോഗിക്കുന്നു; തുടർന്ന് നേരിട്ടുള്ള HTTP സംയോജന രീതികൾ കാണിക്കുന്നു.

## അവലോകനം

Microsoft-ന്റെ ഔദ്യോഗിക Foundry Local മാതൃകകളുടെ അടിസ്ഥാനത്തിൽ, ഈ സാമ്പിൾ നൽകുന്നത്:
- FoundryLocalManager-ഉടൻ നേരിട്ട് REST API ഇന്റഗ്രേഷൻ
- ഇഷ്ടാനുസൃത HTTP ക്ലയന്റ് നടപ്പാക്കൽ
- മോഡൽ മാനേജ്മെന്റ്, ആരോഗ്യ നിരീക്ഷണം
- സ്ട്രീമിംഗ്, നോൺ-സ്ട്രീമിംഗ് പ്രതികരണ കൈകാര്യം
- പ്രൊഡക്ഷൻ-സജ്ജമായ പിശക് കൈകാര്യം ചെയ്യലും റിട്രൈ ലജിക്കും

## മുൻകൂട്ടി ആവശ്യങ്ങൾ

1. **Foundry Local ഇൻസ്റ്റാളേഷൻ**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python ആശ്രിതങ്ങൾ**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   പങ്കിട്ട Module08 ആവശ്യകതകൾക്കൊപ്പം Python 3.11–3.13 ഉപയോഗിക്കുക.

## ആർക്കിടെക്ചർ

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## പ്രധാന സവിശേഷതകൾ

### 1. **നേരിട്ട് HTTP ഇന്റഗ്രേഷൻ**
- SDK ആശ്രിതത്വമില്ലാത്ത ശുദ്ധ REST API കോൾസ്
- ഇഷ്ടാനുസൃത ഓതന്റിക്കേഷൻ, ഹെഡറുകൾ
- അഭ്യർത്ഥന/പ്രതികരണ കൈകാര്യം ചെയ്യലിൽ പൂർണ്ണ നിയന്ത്രണം

### 2. **മോഡൽ മാനേജ്മെന്റ്**
- ഡൈനാമിക് മോഡൽ ലോഡിംഗ്, അൺലോഡിംഗ്
- ആരോഗ്യ നിരീക്ഷണം, നില പരിശോധിക്കൽ
- പ്രകടന മെട്രിക്‌സ് ശേഖരണം

### 3. **പ്രൊഡക്ഷൻ മാതൃകകൾ**
- എക്സ്പൊണൻഷ്യൽ ബാക്ക്ഓഫ് ഉപയോഗിച്ചുള്ള റിട്രൈ മെക്കാനിസങ്ങൾ
- ഫാൾട്ട് ടോളറൻസിനുള്ള സർക്യൂട്ട് ബ്രേക്കർ
- സമഗ്രമായ ലോഗിംഗ്, നിരീക്ഷണം

### 4. **ഫ്ലെക്സിബിൾ പ്രതികരണ കൈകാര്യം**
- റിയൽ-ടൈം ആപ്ലിക്കേഷനുകൾക്കായി സ്ട്രീമിംഗ് പ്രതികരണങ്ങൾ
- ഉയർന്ന ത്രൂപുട്ട് സാഹചര്യങ്ങൾക്ക് ബാച്ച് പ്രോസസ്സിംഗ്
- ഇഷ്ടാനുസൃത പ്രതികരണ പാഴ്സിംഗ്, സാധുത പരിശോധന

## ഉപയോഗ ഉദാഹരണങ്ങൾ

### അടിസ്ഥാന API ഇന്റഗ്രേഷൻ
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

### സ്ട്രീമിംഗ് ഇന്റഗ്രേഷൻ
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

### ആരോഗ്യ നിരീക്ഷണം
```python
# സേവനാരോഗ്യം പരിശോധിക്കുക
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## ഫയൽ ഘടന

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

## Microsoft Foundry Local ഇന്റഗ്രേഷൻ

ഈ ഉദാഹരണം Foundry Local v2.5.0 Python SDK മാതൃക പിന്തുടരുന്നു:

1. **SDK സംയോജനം**: ആരംഭിക്കുന്നു `Configuration` കൂടാതെ `FoundryLocalManager` എന്ന സിംഗിൾട്ടൺ ഉപയോഗിക്കുന്നു
2. **REST എൻഡ്‌പോയിന്റുകൾ**: നേരിട്ടുള്ള വിളികൾ `/v1/chat/completions` ലേക്കും മറ്റ് എൻഡ്‌പോയിന്റുകളിലേക്കും
3. **പ്രാമാണീകരണം**: പ്രാദേശിക സേവന API കീയുടെ മൂല്യം ഉപയോഗിക്കുന്നു `none`
4. **മോഡൽ മാനേജ്മെന്റ്**: മോഡൽ ഹാൻഡിലുകളിലൂടെ കാറ്റലോഗ് തിരയൽ, ഡൗൺലോഡ്, ലോഡ്, അൺലോഡ് എന്നിവ
5. **പിശക് കൈകാര്യം ചെയ്യൽ**: Microsoft ശുപാർശ ചെയ്യുന്ന പിശക് കോഡുകളും പ്രതികരണങ്ങളും

## ആരംഭിക്കൽ

1. **ആശ്രിതങ്ങൾ ഇൻസ്റ്റാൾ ചെയ്യുക**
   ```bash
   pip install -r requirements.txt
   ```

2. **അടിസ്ഥാന ഉദാഹരണം പ്രവർത്തിപ്പിക്കുക**
   ```bash
   python examples/basic_usage.py
   ```

3. **സ്ട്രീമിംഗ് പരീക്ഷിക്കുക**
   ```bash
   python examples/streaming.py
   ```

4. **പ്രൊഡക്ഷൻ സജ്ജീകരണം**
   ```bash
   python examples/production.py
   ```

## കോൺഫിഗറേഷൻ

ഇഷ്ടാനുസൃതീകരണത്തിനുള്ള പരിസ്ഥിതി വ്യത്യാസങ്ങൾ:
- `FOUNDRY_MODEL`: ഉപയോഗിക്കേണ്ട ഡിഫോൾട്ട് മോഡൽ (ഡിഫോൾട്ട്: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: അഭ്യർത്ഥനയുടെ സമയപരിധി, സെക്കൻഡുകളിൽ (ഡിഫോൾട്ട്: 30)
- `FOUNDRY_RETRIES`: വീണ്ടും ശ്രമിക്കേണ്ട തവണകളുടെ എണ്ണം (ഡിഫോൾട്ട്: 3)
- `FOUNDRY_LOG_LEVEL`: ലോഗിംഗ് നില (ഡിഫോൾട്ട്: "INFO")

## മികച്ച പ്രാക്ടീസുകൾ

1. **കണക്ഷൻ മാനേജ്മെന്റ്**: മികച്ച പ്രകടനത്തിനായി HTTP കണക്ഷനുകൾ പുനരുപയോഗിക്കുക
2. **പിശക് കൈകാര്യം**: എക്സ്പൊണൻഷ്യൽ ബാക്ക്ഓഫ് ഉപയോഗിച്ച് ശരിയായ റിട്രൈ ലജിക്ക് നടപ്പാക്കുക
3. **സ്രോതസ്സ് നിരീക്ഷണം**: മോഡൽ മെമ്മറി ഉപയോഗവും പ്രകടനവും ട്രാക്ക് ചെയ്യുക
4. **സുരക്ഷ**: ലോക്കൽ സേവനങ്ങൾക്കായി പോലും ശരിയായ ഓതന്റിക്കേഷൻ ഉപയോഗിക്കുക
5. **ടെസ്റ്റിംഗ്**: യൂണിറ്റ്, ഇന്റഗ്രേഷൻ ടെസ്റ്റുകൾ ഉൾപ്പെടുത്തുക

## പ്രശ്നപരിഹാരം

### സാധാരണ പ്രശ്നങ്ങൾ

**സേവനം പ്രതികരിക്കുന്നില്ല**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**മോഡൽ ലോഡിംഗ് പ്രശ്നങ്ങൾ**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**കണക്ഷൻ പിശകുകൾ**
- തിരഞ്ഞെടുത്ത മോഡൽ അല്യാസ് SDK കാറ്റലോഗിൽ നിലവിലുണ്ടെന്ന് പരിശോധിക്കുക
- ഫയർവാൾ ക്രമീകരണങ്ങൾ പരിശോധിക്കുക
- ശരിയായ പ്രാമാണീകരണ ഹെഡറുകൾ ഉറപ്പാക്കുക

## പ്രകടന മെച്ചപ്പെടുത്തൽ

1. **കണക്ഷൻ പൂലിംഗ്**: ഒന്നിലധികം അഭ്യർത്ഥനകൾക്കായി സെഷൻ ഒബ്ജക്റ്റുകൾ ഉപയോഗിക്കുക
2. **അസിങ്ക്രൺ ഓപ്പറേഷനുകൾ**: സമകാലിക അഭ്യർത്ഥനകൾക്കായി asyncio പ്രയോജനം ചെയ്യുക
3. **കാഷിംഗ്**: അനുയോജ്യമായിടത്ത് മോഡൽ പ്രതികരണങ്ങൾ കാഷ് ചെയ്യുക
4. **നിരീക്ഷണം**: പ്രതികരണ സമയങ്ങൾ ട്രാക്ക് ചെയ്ത് ടൈംഔട്ടുകൾ ക്രമീകരിക്കുക

## പഠന ഫലങ്ങൾ

ഈ സാമ്പിൾ പൂർത്തിയാക്കിയ ശേഷം നിങ്ങൾക്ക് മനസ്സിലാകും:
- Foundry Local-ഉടൻ നേരിട്ട് REST API ഇന്റഗ്രേഷൻ
- ഇഷ്ടാനുസൃത HTTP ക്ലയന്റ് നടപ്പാക്കൽ മാതൃകകൾ
- പ്രൊഡക്ഷൻ-സജ്ജമായ പിശക് കൈകാര്യം ചെയ്യലും നിരീക്ഷണവും
- Microsoft Foundry Local സേവന ആർക്കിടെക്ചർ
- ലോക്കൽ AI സേവനങ്ങൾക്ക് പ്രകടന മെച്ചപ്പെടുത്തൽ സാങ്കേതിക വിദ്യകൾ

## അടുത്ത ഘട്ടങ്ങൾ

- സാമ്പിൾ 08: Windows 11 ചാറ്റ് ആപ്ലിക്കേഷൻ പരിശോധിക്കുക
- സാമ്പിൾ 09: മൾട്ടി-ഏജന്റ് ഓർക്കസ്ട്രേഷൻ പരീക്ഷിക്കുക
- സാമ്പിൾ 10: Foundry Local ടൂൾസ് ഇന്റഗ്രേഷൻ പഠിക്കുക

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->