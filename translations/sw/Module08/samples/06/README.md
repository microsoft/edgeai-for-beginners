# Mfano wa Kipindi cha 6: Miundo kama Zana

Mfano huu unatekeleza kipanga njia na sajili ya zana za msingi zinazochagua modeli kulingana na kidokezo cha mtumiaji na kuita endpoint ya Foundry Local inayooana na OpenAI.

## Faili
- `router.py`: sajili rahisi na uelekezaji wa kutumia heuristiki; ugunduzi wa endpoint na ukaguzi wa afya.

## Endesha (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Maelezo
- Kipanga njia hupakia kila modeli ya katalogi iliyosanidiwa, hutatua kitambulisho cha toleo lake, huanzisha huduma ya wavuti ya SDK ya hiari, na kuelekeza maombi kwa kutumia vitambulisho hivyo.
- Sanidi kupitia vigeu vya mazingira:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Marejeleo
- Foundry Local (Jifunze): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Unganisha na SDK za inference: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->