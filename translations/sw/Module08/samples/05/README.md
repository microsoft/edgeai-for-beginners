# Mfano wa Kipindi cha 5: Uratibu wa Mawakala Wengi

Mfano huu unaonyesha muundo wa mratibu + wataalamu unaotumia endpoint ya Foundry Local inayooana na OpenAI.

## Endesha (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK hupakua na kupakia modeli chaguomsingi `qwen3-0.6b` kisha huanzisha huduma yake ya hiari ya HTTP.

## Utatuzi wa Matatizo
- Ikiwa VS Code itaashiria `import specialists` kuwa haijatatuliwa katika `coordinator.py`, hakikisha unaendesha kama moduli na kwamba interpreta inaelekeza kwenye `Module08/.venv`:
	- Endesha: `python -m samples.05.agents.coordinator`
	- Chagua interpreta: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Marejeleo
- Foundry Local (Jifunze): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Muhtasari wa Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Mfano wa kuita funkcioni (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->