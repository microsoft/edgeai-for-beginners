# Windows र Mac मा Foundry Local

यो मार्गदर्शिकाले Windows र Mac मा Microsoft Foundry Local स्थापना गर्न, चलाउन र एकीकृत गर्न मद्दत गर्छ। सबै चरण र आदेशहरू Microsoft Learn का कागजातहरूसँग जाँचिएका छन्।

- सुरु गर्नुहोस्: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- वास्तुकला: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI सन्दर्भ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK हरू एकीकृत गर्नुहोस्: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF मोडेलहरू कम्पाइल गर्नुहोस् (आफ्नो मोडेल ल्याउनुहोस्): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: स्थानीय बनाम क्लाउड: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) स्थापना / Windows मा अपग्रेड

- स्थापना:
```cmd
winget install Microsoft.FoundryLocal
```
- अपग्रेड:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- संस्करण जाँच:
```cmd
foundry --version
```
     
**स्थापना / Mac**

**macOS**: 
टर्मिनल खोल्नुहोस् र निम्न आदेश चलाउनुहोस्:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI का आधारभूत कुरा (तीन श्रेणीहरू)

- मोडेल:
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
- क्यास:
```cmd
foundry cache --help
foundry cache list
```

टिप्पणीहरू:
- सेवाले OpenAI-सँग मिल्दो REST API उपलब्ध गराउँछ। एन्डपोइन्टको पोर्ट गतिशील रूपमा तोकिन्छ; पत्ता लगाउन `foundry server status` यसको
- प्रयोग गर्नुहोस्। SDK हरूले सुविधा दिन्छन्; जहाँ समर्थित छ, तिनले एन्डपोइन्ट स्वतः पत्ता लगाउँछन्।
- Windows Foundry Local v2.5.0 मा, small-chat उपनाम `qwen3-0.6b` मा समाधान हुन्छ `qwen3-0.6b-generic-cpu:4`. CLI सँग उपनाम र OpenAI-सँग मिल्दो अनुरोधहरूमा समाधान भएको variant ID प्रयोग गर्नुहोस्। क्याटलगका प्रविष्टि र प्रयोग गर्न मिल्ने variant हरू उपकरण, हार्डवेयर र क्याटलगको उपलब्धतामा निर्भर हुन्छन्; लक्ष्य मेसिनमा `foundry model list` जाँच गर्नुहोस्।
- हेर्नुहोस् [Foundry Local v2.5.0 को रिलिज नोट](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK का द्रुत सुरुवाती मार्गदर्शिकाहरू](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)र [हालको SDK सन्दर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) स्थानीय एन्डपोइन्ट पत्ता लगाउनुहोस् (गतिशील पोर्ट)

सेवा सुरु हुने प्रत्येक पटक Foundry Local ले गतिशील पोर्ट तोक्छ:
```cmd
foundry server status
```
रिपोर्ट गरिएको `http://localhost:<PORT>` लाई आफ्नो `base_url` OpenAI-सँग मिल्दो पथहरूसँग (उदाहरणका लागि, `/v1/chat/completions`).

## 4) OpenAI Python SDK मार्फत द्रुत परीक्षण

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
सन्दर्भहरू:
- SDK एकीकरण: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) आफ्नो मोडेल ल्याउनुहोस् (Olive मार्फत कम्पाइल गर्नुहोस्)

यदि तपाईंलाई क्याटलगमा नभएको मोडेल चाहिन्छ भने, Olive प्रयोग गरेर त्यसलाई Foundry Local का लागि ONNX मा कम्पाइल गर्नुहोस्।

उच्च-स्तरीय कार्यप्रवाह (चरणहरूका लागि कागजात हेर्नुहोस्):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
कागजातहरू:
- BYOM कम्पाइल: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) समस्या निवारण

- सेवाको स्थिति र लगहरू जाँच गर्नुहोस्:
```cmd
foundry server status
foundry status
```
- क्यास खाली गर्नुहोस् वा सार्नुहोस्:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- पछिल्लो पूर्वावलोकन संस्करणमा अद्यावधिक गर्नुहोस्:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) सम्बन्धित Windows Developer Experience

- Foundry Local र Windows ML लगायत Windows मा स्थानीय र क्लाउड AI का विकल्पहरू:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Local सहितको VS Code AI Toolkit (प्रयोग गर्नुहोस् `foundry server status` च्याट एन्डपोइन्ट URL प्राप्त गर्न):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[अर्को Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->