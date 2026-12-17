# सत्र ६ नमुना: साधने म्हणून मॉडेल्स

हा नमुना एक किमान राउटर + टूल रजिस्ट्री लागू करतो, जी वापरकर्त्याच्या प्रॉम्प्टनुसार मॉडेल निवडते आणि Foundry Local च्या OpenAI-सुसंगत एंडपॉइंटला कॉल करते.

## फाइल्स
- `router.py`: साधी रजिस्ट्री आणि अनुमानाधारित राउटिंग; एंडपॉइंट शोध + आरोग्य तपासणी.

## चालवा (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## टिपा
- राउटर प्रत्येक कॉन्फिगर केलेले कॅटलॉग मॉडेल लोड करतो, त्याचा व्हेरिएंट ID शोधतो, पर्यायी SDK वेब सेवा सुरू करतो आणि त्या IDs वापरून विनंत्या रूट करतो.
- पर्यावरण चलांद्वारे कॉन्फिगर करा:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## संदर्भ
- Foundry Local (जाणून घ्या): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- इन्फरन्स SDKs सह एकत्रित करा: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->