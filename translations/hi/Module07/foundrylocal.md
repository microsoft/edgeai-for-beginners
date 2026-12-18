# Windows और Mac पर Foundry Local

यह मार्गदर्शिका आपको Windows और Mac पर Microsoft Foundry Local इंस्टॉल करने, चलाने और एकीकृत करने में मदद करती है। सभी चरणों और कमांडों को Microsoft Learn के दस्तावेज़ों के अनुसार सत्यापित किया गया है।

- शुरू करें: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- आर्किटेक्चर: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI संदर्भ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK एकीकृत करें: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF मॉडल संकलित करें (अपना मॉडल लाएँ (BYOM)): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: स्थानीय बनाम क्लाउड: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) इंस्टॉल करें / Windows पर अपग्रेड करें

- इंस्टॉल करें:
```cmd
winget install Microsoft.FoundryLocal
```
- अपग्रेड करें:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- संस्करण जाँच:
```cmd
foundry --version
```
     
**इंस्टॉल करें / Mac**

**MacOS**: 
टर्मिनल खोलें और निम्न कमांड चलाएँ:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI की मूल बातें (तीन श्रेणियाँ)

- मॉडल:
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
- कैश:
```cmd
foundry cache --help
foundry cache list
```

टिप्पणियाँ:
- सेवा OpenAI-संगत REST API उपलब्ध कराती है। एंडपॉइंट पोर्ट गतिशील रूप से आवंटित होता है; इसे खोजने के लिए `foundry server status` का उपयोग करें।
- सुविधा के लिए SDK का उपयोग करें; जहाँ समर्थित हो, वे एंडपॉइंट की स्वतः खोज करते हैं।
- Windows पर Foundry Local v2.5.0 के लिए, small-chat उपनाम `qwen3-0.6b` का समाधान होता है `qwen3-0.6b-generic-cpu:4`। CLI के साथ उपनाम और OpenAI-संगत अनुरोधों में हल किए गए variant ID का उपयोग करें। कैटलॉग की प्रविष्टियाँ और उपयोग किए जा सकने वाले variants डिवाइस, हार्डवेयर और कैटलॉग की उपलब्धता पर निर्भर करते हैं; लक्षित मशीन पर `foundry model list` देखें।
- देखें [Foundry Local v2.5.0 के रिलीज़ नोट्स](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK की त्वरित शुरुआत मार्गदर्शिकाएँ](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)और [वर्तमान SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) स्थानीय एंडपॉइंट का पता लगाएँ (गतिशील पोर्ट)

सेवा हर बार शुरू होने पर Foundry Local एक गतिशील पोर्ट आवंटित करता है:
```cmd
foundry server status
```
रिपोर्ट किए गए `http://localhost:<PORT>` को अपने `base_url` के रूप में OpenAI-संगत पथों के साथ इस्तेमाल करें (उदाहरण के लिए, `/v1/chat/completions`).

## 4) OpenAI Python SDK के ज़रिए त्वरित परीक्षण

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
- SDK एकीकरण: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) अपना मॉडल लाएँ (Olive के साथ संकलित करें)

यदि आपको ऐसा मॉडल चाहिए जो कैटलॉग में नहीं है, तो Olive का उपयोग करके उसे Foundry Local के लिए ONNX में संकलित करें।

उच्च-स्तरीय प्रक्रिया (चरणों के लिए दस्तावेज़ देखें):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
दस्तावेज़:
- BYOM संकलन: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) समस्या निवारण

- सेवा की स्थिति और लॉग जाँचें:
```cmd
foundry server status
foundry status
```
- कैश साफ़ करें या उसे स्थानांतरित करें:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- नवीनतम प्रीव्यू पर अपडेट करें:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Windows Developer Experience से संबंधित

- Windows पर स्थानीय बनाम क्लाउड AI के विकल्प, जिनमें Foundry Local और Windows ML शामिल हैं:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Local के साथ VS Code AI Toolkit (इसका उपयोग करें `foundry server status` चैट एंडपॉइंट URL पाने के लिए):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[अगला Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->