# సెషన్ 5 నమూనా: బహుళ-ఏజెంట్ సమన్వయం

ఈ నమూనా Foundry Local యొక్క OpenAI-అనుకూల ఎండ్‌పాయింట్ ఉపయోగించి కోఆర్డినేటర్ + నిపుణుల నమూనాను చూపిస్తుంది.

## రన్ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK డిఫాల్ట్ `qwen3-0.6b` మోడల్‌ను డౌన్‌లోడ్ చేసి లోడ్ చేసి, ఆపై దాని ఐచ్ఛిక HTTP సేవను ప్రారంభిస్తుంది.

## సమస్య పరిష్కారం
- VS Code `coordinator.py` లో `import specialists` అనేది అనిర్వచితంగా చూపిస్తే, మీరు మాడ్యూల్‌గా నడపడం మరియు ఇంటర్‌ప్రెటర్ `Module08/.venv` ను సూచిస్తున్నదని నిర్ధారించుకోండి:
	- నడపండి: `python -m samples.05.agents.coordinator`
	- ఇంటర్‌ప్రెటర్ ఎంచుకోండి: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## సూచనలు
- Foundry Local (తెలుసుకోండి): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI ఏజెంట్లు అవలోకనం: https://learn.microsoft.com/azure/ai-services/agents/overview
- ఫంక్షన్ కాలింగ్ నమూనా (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->