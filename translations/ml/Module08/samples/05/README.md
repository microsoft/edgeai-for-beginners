# സെഷൻ 5 സാമ്പിൾ: മൾട്ടി-ഏജന്റ് ഓർക്കസ്ട്രേഷൻ

ഈ സാമ്പിൾ ഫൗണ്ടറി ലോക്കലിന്റെ OpenAI-സമാനമായ എന്റ്പോയിന്റ് ഉപയോഗിച്ച് കോഓർഡിനേറ്റർ + സ്പെഷ്യലിസ്റ്റുകൾ പാറ്റേൺ കാണിക്കുന്നു.

## റൺ (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK ഡൗൺലോഡ് ചെയ്ത് ലോഡ് ചെയ്യുന്ന സ്ഥിരസ്ഥിതി `qwen3-0.6b` മോഡൽ, തുടർന്ന് അതിന്റെ ഐച്ഛിക HTTP സേവനം ആരംഭിക്കുന്നു.

## പ്രശ്നപരിഹാരം
- VS കോഡ് `coordinator.py`യിൽ `import specialists` അന്യമായതായി കാണിച്ചാൽ, നിങ്ങൾ മോഡ്യൂളായി റൺ ചെയ്യുന്നതും ഇന്റർപ്രിറ്റർ `Module08/.venv` കാണിക്കുന്നതും ഉറപ്പാക്കുക:
	- റൺ ചെയ്യുക: `python -m samples.05.agents.coordinator`
	- ഇന്റർപ്രിറ്റർ തിരഞ്ഞെടുക്കുക: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## റഫറൻസുകൾ
- ഫൗണ്ടറി ലോക്കൽ (കഴിവ് നേടുക): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- അസ്യൂർ AI ഏജന്റുകൾ അവലോകനം: https://learn.microsoft.com/azure/ai-services/agents/overview
- ഫംഗ്ഷൻ കോളിംഗ് സാമ്പിൾ (ഫൗണ്ടറി ലോക്കൽ): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->