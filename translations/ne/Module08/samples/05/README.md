# सत्र ५ नमुना: बहु-एजेन्ट समन्वय

यो नमुनाले Foundry Local को OpenAI-सँग मिल्दो endpoint प्रयोग गरेर संयोजक र विशेषज्ञहरूको ढाँचा प्रदर्शन गर्छ।

## चलाउनुहोस् (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK ले पूर्वनिर्धारित `qwen3-0.6b` मोडेल डाउनलोड गरेर लोड गर्छ, त्यसपछि यसको वैकल्पिक HTTP सेवा सुरु गर्छ।

## समस्या निवारण
- यदि VS Code ले `import specialists` लाई समाधान नभएको भनेर चिन्ह लगाउँछ `coordinator.py`मा, मोड्युलका रूपमा चलाउनुहोस् र इन्टरप्रिटरले `Module08/.venv`:
	- चलाउनुहोस्: `python -m samples.05.agents.coordinator`
	- इन्टरप्रिटर चयन गर्नुहोस्: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## सन्दर्भहरू
- Foundry Local (जान्नुहोस्): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents को अवलोकन: https://learn.microsoft.com/azure/ai-services/agents/overview
- फङ्सन कलिङ नमुना (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->