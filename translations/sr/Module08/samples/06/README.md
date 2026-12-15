# Пример за сесију 6: модели као алати

Овај пример имплементира минимални рутер и регистар алата који бира модел на основу корисничког упита и позива Foundry Local крајњу тачку компатибилну са OpenAI-јем.

## Датотеке
- `router.py`: једноставан регистар и хеуристичко усмеравање; откривање крајње тачке и провера исправности.

## Покретање (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Напомене
- Рутер учитава сваки конфигурисани модел из каталога, одређује његов ID варијанте, покреће опциону веб-услугу SDK-ја и усмерава захтеве помоћу тих ID-јева.
- Конфигуришите помоћу променљивих окружења:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Референце
- Foundry Local (Сазнајте више): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Интегришите са SDK-јевима за инференцију: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->