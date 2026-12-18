# सत्र 6 का नमूना: उपकरणों के रूप में मॉडल

यह नमूना एक न्यूनतम राउटर + टूल रजिस्ट्री लागू करता है, जो उपयोगकर्ता के प्रॉम्प्ट के आधार पर मॉडल चुनता है और Foundry Local के OpenAI-संगत एंडपॉइंट को कॉल करता है।

## फ़ाइलें
- `router.py`: सरल रजिस्ट्री और अनुमान-आधारित रूटिंग; एंडपॉइंट की खोज + स्वास्थ्य जाँच।

## चलाएँ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## टिप्पणियाँ
- राउटर कॉन्फ़िगर किए गए प्रत्येक कैटलॉग मॉडल को लोड करता है, उसका वैरिएंट ID निर्धारित करता है, वैकल्पिक SDK वेब सेवा शुरू करता है और उन IDs का उपयोग करके अनुरोधों को रूट करता है।
- पर्यावरण वेरिएबल के ज़रिए कॉन्फ़िगर करें:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## संदर्भ
- Foundry Local (जानें): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- इन्फ़रेंस SDK के साथ एकीकृत करें: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->