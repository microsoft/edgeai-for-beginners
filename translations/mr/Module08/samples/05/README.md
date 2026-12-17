# सत्र 5 नमुना: बहु-एजंट ऑर्केस्ट्रेशन

हा नमुना Foundry Local च्या OpenAI-सुसंगत एंडपॉइंटचा वापर करून समन्वयक + विशेषज्ञ पद्धत दाखवतो.

## चालवा (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK डीफॉल्ट `qwen3-0.6b` मॉडेल डाउनलोड करून लोड करते, त्यानंतर त्याची पर्यायी HTTP सेवा सुरू करते.

## समस्या निवारण
- VS Code ने `import specialists` मध्ये निराकरण न झालेले `coordinator.py`, तुम्ही मॉड्यूल म्हणून चालवत आहात आणि इंटरप्रिटर निर्देश करत आहे याची खात्री करा `Module08/.venv`:
	- चालवा: `python -m samples.05.agents.coordinator`
	- इंटरप्रिटर निवडा: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## संदर्भ
- Foundry Local (अधिक जाणून घ्या): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents चे विहंगावलोकन: https://learn.microsoft.com/azure/ai-services/agents/overview
- फंक्शन कॉलिंगचा नमुना (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->