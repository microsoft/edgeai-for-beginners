# Halimbawa ng Session 6: Mga Modelo bilang Mga Tool

Ipinapatupad ng halimbawang ito ang isang minimal na router + registry ng tool na pumipili ng modelo batay sa prompt ng user at tumatawag sa endpoint ng Foundry Local na tugma sa OpenAI.

## Mga File
- `router.py`: simpleng registry at heuristic na pagruruta; pagtuklas ng endpoint + pagsusuri ng kalusugan.

## Patakbuhin (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Mga Tala
- Nilo-load ng router ang bawat naka-configure na modelo sa catalog, nilulutas ang variant ID nito, sinisimulan ang opsyonal na web service ng SDK, at niruruta ang mga kahilingan gamit ang mga ID na iyon.
- I-configure gamit ang mga environment variable:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Mga Sanggunian
- Foundry Local (Matuto): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Isama sa mga inference SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->