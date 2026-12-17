# నమూనా 02: OpenAI SDK ఇంటిగ్రేషన్

OpenAI Python SDKతో అధునాతన ఇంటిగ్రేషన్‌ను ప్రదర్శిస్తుంది, Microsoft Foundry Local మరియు Azure OpenAI రెండింటినీ స్ట్రీమింగ్ ప్రతిస్పందనలతో మరియు సరైన లోపాల నిర్వహణతో మద్దతు ఇస్తుంది.

## అవలోకనం

ఈ నమూనా చూపిస్తుంది:
- Foundry Local మరియు Azure OpenAI మధ్య సులభమైన మార్పిడి
- మెరుగైన వినియోగదారు అనుభవం కోసం స్ట్రీమింగ్ చాట్ పూర్తి
- FoundryLocalManager SDK యొక్క సరైన ఉపయోగం
- బలమైన లోపాల నిర్వహణ మరియు ఫాల్బ్యాక్ యంత్రాంగాలు
- ఉత్పత్తి-సిద్ధమైన కోడ్ నమూనాలు

Azure క్లౌడ్ పాత్ GA Microsoft Foundry Models v1 APIని ఉపయోగిస్తుంది. సెట్ చేయాల్సిన
పాత్ లేని రిసోర్స్ ఎండ్‌పాయింట్‌ను; నమూనా జతచేస్తుంది `/openai/v1/` మరియు అవసరం లేని
ఒక `api-version` సెట్టింగ్.

## ముందస్తు అవసరాలు

- **Foundry Local**: ఇన్‌స్టాల్ చేయబడింది (SDK ఎంచుకున్న మోడల్‌ను లోడ్ చేస్తుంది మరియు ఐచ్ఛిక HTTP సేవను ప్రారంభించగలదు)
- **Python**: షేర్డ్ Module08 అవసరాలు మరియు OpenAI SDKతో 3.11–3.13
- **Azure OpenAI**: చెల్లుబాటు అయ్యే ఎండ్‌పాయింట్ మరియు API కీ (క్లౌడ్ ఇన్‌ఫరెన్స్ కోసం)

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

3. **స్థానిక మోడల్‌ను ఎంచుకోండి (ఐచ్ఛికం):** సెట్ `MODEL` ను కాటలాగ్ అలియాస్‌గా; డిఫాల్ట్ విలువ `qwen3-0.6b`.

మోడల్ కనిపించే టెక్స్ట్‌ను ఇవ్వకపోయినా లేదా దాని
అవుట్‌పుట్ పరిమితిని చేరుకున్నా స్ట్రీమింగ్ ఉదాహరణ హెచ్చరిస్తుంది. HTTP విజయవంతమైన ప్రతిస్పందన వచ్చినంత మాత్రాన సమాధానం పూర్తయిందని ఎల్లప్పుడూ అర్థం కాదు.
డిఫాల్ట్ Foundry Local Qwen3 మోడల్‌తో, క్విక్‌స్టార్ట్ డాక్యుమెంట్ చేసిన
`/no_think` స్విచ్‌ను జోడించి, చిన్న డెమోలో కనిపించే టెక్స్ట్‌కు తగినంత స్థలం ఉండేలా కనీసం 512 అవుట్‌పుట్ టోకెన్‌లను ఉపయోగిస్తుంది
కనిపించే టెక్స్ట్ కోసం. ఇతర ప్రొవైడర్‌లు, మోడల్ అలియాస్‌లు తమ ప్రస్తుత సెట్టింగ్‌లనే కొనసాగిస్తాయి.

## ఉపయోగం సందర్భాలు

### Foundry Local (డిఫాల్ట్)

**ఎంపిక 1: FoundryLocalManager ఉపయోగించడం (సిఫార్సు చేయబడింది)**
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

## కోడ్ నిర్మాణం

### క్లయింట్ ఫ్యాక్టరీ నమూనా

నమూనా సరైన క్లయింట్లను సృష్టించడానికి ఫ్యాక్టరీ నమూనాను ఉపయోగిస్తుంది:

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

### స్ట్రీమింగ్ ప్రతిస్పందనలు

నమూనా రియల్-టైమ్ ప్రతిస్పందన ఉత్పత్తికి స్ట్రీమింగ్‌ను ప్రదర్శిస్తుంది:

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

## పరిసర వేరియబుల్స్

### Foundry Local కాన్ఫిగరేషన్

| వేరియబుల్ | వివరణ | డిఫాల్ట్ | తప్పనిసరి |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local అలియాస్ లేదా Azure డిప్లాయ్‌మెంట్ పేరు | `qwen3-0.6b` | లేదు |

### Azure OpenAI కాన్ఫిగరేషన్

| వేరియబుల్ | వివరణ | డిఫాల్ట్ | తప్పనిసరి |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI వనరు ఎండ్‌పాయింట్ | - | అవును |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API కీ | - | అవును |
| `MODEL` | Azure డిప్లాయ్‌మెంట్ పేరు | `your-deployment-name` | అవును |

## అధునాతన ఫీచర్లు

### ఆటోమేటిక్ సర్వీస్ డిస్కవరీ

పరిసర వేరియబుల్స్ ఆధారంగా సరైన సర్వీస్‌ను ఆటోమేటిక్‌గా గుర్తిస్తుంది:

1. **Azure Mode**: ఒకవేళ `AZURE_OPENAI_ENDPOINT` మరియు `AZURE_OPENAI_API_KEY` సెట్ చేయబడి ఉంటే
2. **Foundry Local**: Azure ఆధారాలు కాన్ఫిగర్ చేయనప్పుడు డిఫాల్ట్‌గా ఉపయోగించబడుతుంది

### లోపాల నిర్వహణ

- సమస్యలను గుర్తించి పరిష్కరించడానికి స్పష్టమైన దోష సందేశాలు
- సమస్యలను గుర్తించి పరిష్కరించడానికి స్పష్టమైన దోష సందేశాలు
- నెట్‌వర్క్ సమస్యల కోసం సరైన మినహాయింపు నిర్వహణ
- అవసరమైన పర్యావరణ వేరియబుల్స్ ధృవీకరణ

## పనితీరు పరిగణనలు

### స్థానిక vs క్లౌడ్ ట్రేడ్-ఆఫ్స్

**Foundry Local లాభాలు:**
- ✅ ఏ API ఖర్చులు లేవు
- ✅ డేటా గోప్యత (డేటా పరికరం నుండి బయటకు పోవదు)
- ✅ మద్దతు ఉన్న మోడల్స్ కోసం తక్కువ ఆలస్యం
- ✅ ఆఫ్‌లైన్‌లో పనిచేస్తుంది

**Azure OpenAI లాభాలు:**
- ✅ తాజా పెద్ద మోడల్స్‌కు ప్రాప్యత
- ✅ అధిక థ్రూపుట్
- ✅ స్థానిక కంప్యూట్ అవసరాలు లేవు
- ✅ ఎంటర్ప్రైజ్-గ్రేడ్ SLA

## సమస్య పరిష్కారం

### సాధారణ సమస్యలు

1. **SDK దిగుమతి లోపం:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure ప్రామాణీకరణ లోపాలు:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **మోడల్ అందుబాటులో లేదు:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### ఆరోగ్య తనిఖీలు

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## తదుపరి దశలు

- **నమూనా 03**: మోడల్ డిస్కవరీ మరియు బెంచ్‌మార్కింగ్
- **నమూనా 04**: చైన్‌లిట్ RAG అప్లికేషన్ నిర్మాణం
- **నమూనా 05**: బహుళ ఏజెంట్ ఆర్కెస్ట్రేషన్
- **నమూనా 06**: మోడల్స్-అస్-టూల్స్ రౌటింగ్

## సూచనలు

- [Azure OpenAI డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API జీవితచక్రం](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK సూచిక](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK డాక్యుమెంటేషన్](https://github.com/openai/openai-python)
- [స్ట్రీమింగ్ కంప్లీషన్‌ల మార్గదర్శిని](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->