# Пример из сесије 5: оркестрација више агената

Овај пример приказује образац координатора и специјалиста који користи OpenAI-компатибилну крајњу тачку услуге Foundry Local.

## Покретање (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK преузима и учитава подразумевани `qwen3-0.6b` модел, а затим покреће своју опциону HTTP услугу.

## Решавање проблема
- Ако VS Code означи `import specialists` као неразрешено у `coordinator.py`, проверите да ли га покрећете као модул и да ли интерпретер показује на `Module08/.venv`:
	- Покрените: `python -m samples.05.agents.coordinator`
	- Изаберите интерпретер: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Изаберите интерпретер)

## Референце
- Foundry Local (Сазнајте више): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Преглед услуге Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Пример позивања функција (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->