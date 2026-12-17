# సెషన్ 6 నమూనా: టూల్స్‌గా మోడల్స్

ఈ నమూనా ఒక కనిష్ట రౌటర్ + టూల్ రిజిస్ట్రీని అమలు చేస్తుంది, ఇది యూజర్ ప్రాంప్ట్ ఆధారంగా ఒక మోడల్‌ను ఎంచుకుని Foundry Local యొక్క OpenAI-అనుకూల ఎండ్‌పాయింట్‌ను పిలుస్తుంది.

## ఫైళ్లు
- `router.py`: సాదా రిజిస్ట్రీ మరియు హ్యూరిస్టిక్ రౌటింగ్; ఎండ్‌పాయింట్ కనుగొనడం + ఆరోగ్య తనిఖీ.

## రన్ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## గమనికలు
- రూటర్ ప్రతి కాన్ఫిగర్ చేసిన కేటలాగ్ మోడల్‌ను లోడ్ చేసి, దాని వేరియంట్ IDని గుర్తించి, ఐచ్ఛిక SDK వెబ్ సేవను ప్రారంభించి, ఆ IDలను ఉపయోగించి అభ్యర్థనలను రూట్ చేస్తుంది.
- పర్యావరణ వేరియబుల్స్ ద్వారా కాన్ఫిగర్ చేయండి:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## సూచనలు
- Foundry Local (Learn): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- ఇన్ఫరెన్స్ SDKలతో ఇంటిగ్రేట్ చేయడం: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->