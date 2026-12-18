# Windows మరియు Macలో Foundry Local

Windows మరియు Macలో Microsoft Foundry Localను ఇన్‌స్టాల్ చేయడం, అమలు చేయడం, సమగ్రపరచడం కోసం ఈ మార్గదర్శిని మీకు సహాయపడుతుంది. అన్ని దశలు, ఆదేశాలు Microsoft Learn డాక్యుమెంట్లతో ధృవీకరించబడ్డాయి.

- ప్రారంభించండి: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- ఆర్కిటెక్చర్: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI సూచన: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDKలను సమగ్రపరచండి: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF మోడళ్లను కంపైల్ చేయండి (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: స్థానికం vs క్లౌడ్: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) ఇన్‌స్టాల్ చేయండి / Windowsలో అప్‌గ్రేడ్ చేయండి

- ఇన్‌స్టాల్ చేయండి:
```cmd
winget install Microsoft.FoundryLocal
```
- అప్‌గ్రేడ్ చేయండి:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- సంస్కరణ తనిఖీ:
```cmd
foundry --version
```
     
**ఇన్‌స్టాల్ చేయండి / Mac**

**macOS**: 
టెర్మినల్‌ను తెరిచి, కింది ఆదేశాన్ని అమలు చేయండి:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI ప్రాథమికాలు (మూడు వర్గాలు)

- మోడల్:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- సేవ:
```cmd
foundry server --help
foundry server status
foundry status
```
- కాష్:
```cmd
foundry cache --help
foundry cache list
```

గమనికలు:
- ఈ సేవ OpenAI-compatible REST APIని అందిస్తుంది. ఎండ్‌పాయింట్ పోర్ట్ డైనమిక్‌గా కేటాయించబడుతుంది; దాన్ని కనుగొనడానికి `foundry server status` ఉపయోగించండి.
- సౌలభ్యం కోసం SDKలను ఉపయోగించండి; మద్దతు ఉన్న చోట అవి ఎండ్‌పాయింట్‌ను స్వయంచాలకంగా కనుగొంటాయి.
- Windows Foundry Local v2.5.0లో, small-chat అనే అలియాస్ `qwen3-0.6b` కు పరిష్కరించబడుతుంది `qwen3-0.6b-generic-cpu:4`. CLIతో అలియాస్‌ను, OpenAI-compatible అభ్యర్థనల్లో పరిష్కరించిన variant IDని ఉపయోగించండి. కేటలాగ్ ఎంట్రీలు, ఉపయోగించగల వేరియంట్‌లు పరికరం, హార్డ్‌వేర్, కేటలాగ్ లభ్యతపై ఆధారపడి ఉంటాయి; లక్ష్య మెషీన్‌లో `foundry model list` తనిఖీ చేయండి.
- చూడండి [Foundry Local v2.5.0 విడుదల గమనికలు](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK త్వరిత ప్రారంభ మార్గదర్శకాలు](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), అలాగే [ప్రస్తుత SDK సూచన.](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) స్థానిక ఎండ్‌పాయింట్‌ను కనుగొనండి (డైనమిక్ పోర్ట్)

సేవ ప్రారంభమైన ప్రతిసారీ Foundry Local ఒక డైనమిక్ పోర్ట్‌ను కేటాయిస్తుంది:
```cmd
foundry server status
```
నివేదించబడిన `http://localhost:<PORT>` మీ `base_url` OpenAI-compatible మార్గాలతో (ఉదాహరణకు, `/v1/chat/completions`).

## 4) OpenAI Python SDK ద్వారా త్వరిత పరీక్ష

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
సూచనలు:
- SDK సమీకరణ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) మీ స్వంత మోడల్‌ను తీసుకురండి (Oliveతో కంపైల్ చేయండి)

కేటలాగ్‌లో లేని మోడల్ మీకు అవసరమైతే, Oliveను ఉపయోగించి Foundry Local కోసం దాన్ని ONNXకు కంపైల్ చేయండి.

ఉన్నత-స్థాయి ప్రక్రియ (దశల కోసం డాక్యుమెంట్లను చూడండి):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
డాక్యుమెంట్లు:
- BYOM కంపైల్: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) సమస్య పరిష్కారం

- సేవ స్థితి, లాగ్‌లను తనిఖీ చేయండి:
```cmd
foundry server status
foundry status
```
- కాష్‌ను క్లియర్ చేయండి లేదా తరలించండి:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- తాజా ప్రివ్యూకు అప్‌డేట్ చేయండి:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) సంబంధిత Windows డెవలపర్ అనుభవం

- Foundry Local, Windows MLతో సహా Windows స్థానిక AI, క్లౌడ్ AI ఎంపికలు:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Localతో VS Code AI Toolkit (ఉపయోగించండి `foundry server status` చాట్ ఎండ్‌పాయింట్ URL పొందడానికి):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[తదుపరి Windows డెవలపర్](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->