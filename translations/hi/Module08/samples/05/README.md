# सत्र 5 का नमूना: बहु-एजेंट ऑर्केस्ट्रेशन

यह नमूना Foundry Local के OpenAI-संगत एंडपॉइंट का उपयोग करके समन्वयक + विशेषज्ञ पैटर्न दिखाता है।

## चलाएँ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK डिफ़ॉल्ट `qwen3-0.6b` मॉडल को डाउनलोड और लोड करता है, फिर उसकी वैकल्पिक HTTP सेवा शुरू करता है।

## समस्या निवारण
- यदि VS Code `import specialists` को ... में अनसुलझा दिखाता है `coordinator.py`, तो सुनिश्चित करें कि आप इसे मॉड्यूल के रूप में चलाते हैं और इंटरप्रेटर ... पर इंगित करता है `Module08/.venv`:
	- चलाएँ: `python -m samples.05.agents.coordinator`
	- इंटरप्रेटर चुनें: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## संदर्भ
- Foundry Local (जानें): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents का अवलोकन: https://learn.microsoft.com/azure/ai-services/agents/overview
- फ़ंक्शन कॉलिंग का नमूना (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->