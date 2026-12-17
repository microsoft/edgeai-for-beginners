# నమూనా 01: OpenAI SDK ద్వారా త్వరిత చాట్

స్థానిక AI ఇన్ఫరెన్స్ కోసం Microsoft Foundry Local తో OpenAI SDK ను ఎలా ఉపయోగించాలో చూపించే ఒక సాదా చాట్ ఉదాహరణ.

## అవలోకనం

ఈ నమూనా ఎలా చేయాలో చూపిస్తుంది:
- Foundry Local తో OpenAI Python SDK ఉపయోగించడం
- Azure OpenAI మరియు స్థానిక Foundry కాన్ఫిగరేషన్లను రెండింటినీ నిర్వహించడం
- సరైన లోప నిర్వహణ మరియు fallback వ్యూహాలను అమలు చేయడం
- సర్వీస్ నిర్వహణ కోసం FoundryLocalManager ఉపయోగించడం

## ముందస్తు అవసరాలు

- **Foundry Local**: ఇన్‌స్టాల్ చేయబడి, PATHలో అందుబాటులో ఉంది
- **Python**: 3.11–3.13 (భాగస్వామ్య Module08 అవసరాలు)
- **మోడల్**: Foundry Localలో అందుబాటులో ఉన్న మోడల్ అలియాస్ (default: `qwen3-0.6b`)

## ఇన్‌స్టాలేషన్

1. **Python వాతావరణాన్ని సెటప్ చేయండి:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **డిపెండెన్సీలను ఇన్‌స్టాల్ చేయండి:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **మోడల్‌ను ఎంచుకోండి (ఐచ్ఛికం):** సెట్ చేయండి `MODEL` ను Foundry Local కేటలాగ్ అలియాస్‌కు. SDK దాన్ని డౌన్‌లోడ్ చేసి లోడ్ చేస్తుంది.

## ఉపయోగం

### Foundry Local (డిఫాల్ట్)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

క్లౌడ్ మార్గం సాధారణంగా అందుబాటులో ఉన్న Microsoft Foundry Models v1 APIని
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; తేదీతో కూడిన API-వెర్షన్ సెట్టింగ్ అవసరం లేదు.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## కోడ్ లక్షణాలు

### FoundryLocalManager ఇంటిగ్రేషన్

సరైన సర్వీస్ నిర్వహణ కోసం అధికారిక Foundry Local SDK ఉపయోగిస్తుంది:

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

### లోప నిర్వహణ

నమూనా మోడల్ లోడింగ్ మరియు అభ్యర్థన లోపాలను నివేదిస్తుంది. దాని ఎండ్‌పాయింట్ మరియు కీ కాన్ఫిగర్ చేసినప్పుడు Azure OpenAI అందుబాటులో ఉంటుంది.

## వాతావరణ వేరియబుల్స్

| వేరియబుల్ | వివరణ | డిఫాల్ట్ | తప్పనిసరి |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local అలియాస్ లేదా Azure డిప్లాయ్‌మెంట్ పేరు | `qwen3-0.6b` | కాదు |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI వనరు ఎండ్‌పాయింట్, లేకుండా `/openai/v1/` | - | Azure కోసం |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API కీ | - | Azure కోసం |

## సమస్య పరిష్కారం

### సాధారణ సమస్యలు

1. **SDK దిగుమతి లోపం:** పిన్ చేసిన Module08 అవసరాలను ఇన్‌స్టాల్ చేయండి.

2. **కనెక్షన్ తిరస్కరించబడింది:**
   - ఎంచుకున్న కేటలాగ్ అలియాస్ అందుబాటులో ఉందో, స్థానిక రన్‌టైమ్ ఇన్‌స్టాల్ చేయబడిందో నిర్ధారించండి.

3. **మోడల్ కనుగొనబడలేదు:**
   - అందుబాటులో ఉన్న మోడళ్లను జాబితా చేయండి: `foundry model ls`
   - దీనితో అలియాస్‌ను తనిఖీ చేసి `manager.catalog.list_models()` డౌన్‌లోడ్‌ను మళ్లీ ప్రయత్నించండి.

### ధృవీకరణ

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## సూచనలు

- [Foundry Local డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-అనుకూల API సూచిక](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->