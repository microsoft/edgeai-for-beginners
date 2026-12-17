# സെഷൻ 6 സാമ്പിൾ: മോഡലുകൾ ടൂളുകളായി

ഈ സാമ്പിൾ ഒരു ലഘു റൂട്ടർ + ടൂൾ രജിസ്ട്രി നടപ്പിലാക്കുന്നു, ഇത് ഉപയോക്തൃ പ്രോംപ്റ്റിന്റെ അടിസ്ഥാനത്തിൽ ഒരു മോഡൽ തിരഞ്ഞെടുക്കുകയും Foundry Local-ന്റെ OpenAI-സമാനമായ എന്റ്പോയിന്റ് വിളിക്കുകയും ചെയ്യുന്നു.

## ഫയലുകൾ
- `router.py`: ലളിതമായ രജിസ്ട്രി மற்றும் ഹ്യൂറിസ്റ്റിക് റൂട്ടിംഗ്; എന്റ്പോയിന്റ് കണ്ടെത്തൽ + ഹെൽത്ത് ചെക്ക്.

## റൺ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## കുറിപ്പുകൾ
- റൂട്ടർ ക്രമീകരിച്ച ഓരോ കാറ്റലോഗ് മോഡലും ലോഡ് ചെയ്യുകയും അതിന്റെ variant ID കണ്ടെത്തുകയും ഐച്ഛിക SDK വെബ് സേവനം ആരംഭിക്കുകയും ആ ID-കൾ ഉപയോഗിച്ച് അഭ്യർത്ഥനകൾ റൂട്ട് ചെയ്യുകയും ചെയ്യുന്നു.
- പരിസ്ഥിതി വേരിയബിളുകൾ വഴി ക്രമീകരിക്കുക:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## റഫറൻസുകൾ
- Foundry Local (Learn): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- ഇൻഫറൻസ് SDK-കളുമായി ഇന്റഗ്രേറ്റ് ചെയ്യുക: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->