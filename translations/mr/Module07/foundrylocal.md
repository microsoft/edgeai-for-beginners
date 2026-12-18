# Windows आणि Mac वर Foundry Local

ही मार्गदर्शिका Windows आणि Mac वर Microsoft Foundry Local इंस्टॉल करणे, चालवणे आणि समाकलित करणे यासाठी मदत करते. सर्व पायऱ्या आणि कमांड Microsoft Learn दस्तऐवजांनुसार तपासल्या आहेत.

- सुरुवात करा: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- आर्किटेक्चर: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI संदर्भ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK समाकलित करा: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF मॉडेल संकलित करा (तुमचे स्वतःचे मॉडेल आणा): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: स्थानिक विरुद्ध क्लाउड: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) इंस्टॉल करा / Windows वर अपग्रेड करा

- इंस्टॉल करा:
```cmd
winget install Microsoft.FoundryLocal
```
- अपग्रेड करा:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- आवृत्ती तपासा:
```cmd
foundry --version
```
     
**इंस्टॉल करा / Mac**

**macOS**: 
टर्मिनल उघडा आणि पुढील कमांड चालवा:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI ची मूलतत्त्वे (तीन श्रेणी)

- मॉडेल:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- सेवा:
```cmd
foundry server --help
foundry server status
foundry status
```
- कॅशे:
```cmd
foundry cache --help
foundry cache list
```

टीपा:
- ही सेवा OpenAI-सुसंगत REST API उपलब्ध करून देते. एंडपॉइंट पोर्ट गतिशीलरीत्या नियुक्त केला जातो; तो शोधण्यासाठी `foundry server status` वापरा.
- सोयीसाठी SDK वापरा; समर्थित ठिकाणी ते आपोआप एंडपॉइंट शोधतात.
- Windows Foundry Local v2.5.0 मध्ये, small-chat हा उपनाम `qwen3-0.6b` यावर निराकरण होतो `qwen3-0.6b-generic-cpu:4`. CLI सोबत उपनाम वापरा आणि OpenAI-सुसंगत विनंत्यांमध्ये निराकरण झालेला variant ID वापरा. कॅटलॉग नोंदी आणि वापरण्यायोग्य variants हे डिव्हाइस, हार्डवेअर आणि कॅटलॉग उपलब्धतेवर अवलंबून असतात; लक्ष्य मशीनवर `foundry model list` तपासा.
- पहा [Foundry Local v2.5.0 च्या प्रकाशन नोंदी](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK द्रुत प्रारंभ मार्गदर्शिका](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), आणि [सध्याचा SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) स्थानिक एंडपॉइंट शोधा (गतिशील पोर्ट)

सेवा सुरू होईल तेव्हा Foundry Local प्रत्येक वेळी गतिशील पोर्ट नियुक्त करते:
```cmd
foundry server status
```
नोंदवलेला `http://localhost:<PORT>` म्हणून वापरा `base_url` OpenAI-सुसंगत पथांसह (उदाहरणार्थ, `/v1/chat/completions`).

## 4) OpenAI Python SDK द्वारे जलद चाचणी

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
संदर्भ:
- SDK समाकलन: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) तुमचे स्वतःचे मॉडेल आणा (Olive वापरून संकलित करा)

कॅटलॉगमध्ये नसलेले मॉडेल हवे असल्यास, Foundry Local साठी Olive वापरून ते ONNX मध्ये संकलित करा.

उच्च-स्तरीय प्रक्रिया (पायऱ्यांसाठी दस्तऐवज पहा):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
दस्तऐवज:
- BYOM संकलन: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) समस्या निवारण

- सेवेची स्थिती आणि लॉग तपासा:
```cmd
foundry server status
foundry status
```
- कॅशे साफ करा किंवा हलवा:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- नवीनतम पूर्वावलोकन आवृत्तीवर अद्यतनित करा:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) संबंधित Windows Developer Experience

- Foundry Local आणि Windows ML सह Windows वरील स्थानिक विरुद्ध क्लाउड AI पर्याय:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Local सह VS Code AI Toolkit (वापरा `foundry server status` चॅट एंडपॉइंट URL मिळवण्यासाठी):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[पुढील Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->