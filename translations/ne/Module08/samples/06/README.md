# सत्र ६ नमुना: उपकरणका रूपमा मोडेलहरू

यो नमुनाले प्रयोगकर्ताको प्रम्प्टका आधारमा मोडेल छनोट गर्ने र Foundry Local को OpenAI-सँग मिल्दो एन्डपोइन्टमा कल गर्ने एउटा न्यूनतम राउटर र उपकरण रजिस्ट्री कार्यान्वयन गर्छ।

## फाइलहरू
- `router.py`: सरल रजिस्ट्री र अनुमानमा आधारित राउटिङ; एन्डपोइन्ट खोज र स्वास्थ्य जाँच।

## चलाउनुहोस् (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## टिप्पणीहरू
- राउटरले कन्फिगर गरिएका क्याटलगका प्रत्येक मोडेल लोड गर्छ, यसको भेरियन्ट ID निर्धारण गर्छ, वैकल्पिक SDK वेब सेवा सुरु गर्छ, र ती ID प्रयोग गरेर अनुरोधहरू राउट गर्छ।
- वातावरणीय चलहरूमार्फत कन्फिगर गर्नुहोस्:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## सन्दर्भहरू
- Foundry Local (सिक्नुहोस्): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- अनुमान SDK हरूसँग एकीकृत गर्नुहोस्: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->