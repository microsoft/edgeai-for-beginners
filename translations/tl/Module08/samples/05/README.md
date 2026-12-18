# Halimbawa ng Sesyon 5: Orkestrasyon ng Maraming Ahente

Ipinapakita ng halimbawang ito ang padron ng tagapag-ugnay at mga espesyalista gamit ang endpoint na tugma sa OpenAI ng Foundry Local.

## Patakbuhin (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

Dina-download at nilo-load ng SDK ang default na `qwen3-0.6b` modelo, pagkatapos ay sinisimulan nito ang opsyonal na serbisyo nitong HTTP.

## Pag-troubleshoot
- Kung minamarkahan ng VS Code ang `import specialists` hindi nalutas sa `coordinator.py`, tiyaking pinapatakbo mo ito bilang module at nakaturo ang interpreter sa `Module08/.venv`:
	- Patakbuhin: `python -m samples.05.agents.coordinator`
	- Pumili ng interpreter: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Mga sanggunian
- Foundry Local (Matuto): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Pangkalahatang-ideya ng Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Halimbawa ng pagtawag sa function (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->