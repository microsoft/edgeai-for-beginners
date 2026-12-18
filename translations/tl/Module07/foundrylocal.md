# Foundry Local sa Windows at Mac

Tinutulungan ka ng gabay na ito na i-install, patakbuhin, at isama ang Microsoft Foundry Local sa Windows at Mac. Napatunayan ang lahat ng hakbang at command batay sa dokumentasyon ng Microsoft Learn.

- Magsimula: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arkitektura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Sanggunian sa CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Isama ang mga SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Mag-compile ng mga HF Model (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: Lokal kumpara sa Cloud: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Pag-install / Mag-upgrade sa Windows

- I-install:
```cmd
winget install Microsoft.FoundryLocal
```
- Mag-upgrade:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Suriin ang bersyon:
```cmd
foundry --version
```
     
**I-install / Mac**

**MacOS**: 
Magbukas ng terminal at patakbuhin ang sumusunod na command:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Mga Pangunahing Kaalaman sa CLI (Tatlong Kategorya)

- Modelo:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Serbisyo:
```cmd
foundry server --help
foundry server status
foundry status
```
- Cache:
```cmd
foundry cache --help
foundry cache list
```

Mga Tala:
- Nagbibigay ang serbisyo ng REST API na tugma sa OpenAI. Dinamikong inilalaan ang port ng endpoint; gamitin ang `foundry server status` upang matuklasan ito.
- Gamitin ang mga SDK para sa kaginhawahan; awtomatiko nilang hinahanap ang endpoint kapag sinusuportahan ito.
- Para sa Foundry Local v2.5.0 sa Windows, ang alias na small-chat `qwen3-0.6b` ay tumutukoy sa `qwen3-0.6b-generic-cpu:4`. Gamitin ang alias sa CLI at ang natukoy na variant ID sa mga kahilingang tugma sa OpenAI. Nakadepende ang mga entry sa catalog at magagamit na variant sa device, hardware, at pagkakaroon ng catalog; tingnan ang `foundry model list` sa target na makina.
- Tingnan ang [mga tala sa release ng Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [mga mabilisang pagsisimula ng SDK para sa v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), at ang [kasalukuyang sanggunian sa SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Hanapin ang Lokal na Endpoint (Dinamikong Port)

Nagtatalaga ang Foundry Local ng dinamikong port sa tuwing magsisimula ang serbisyo:
```cmd
foundry server status
```
Gamitin ang iniulat na `http://localhost:<PORT>` bilang iyong `base_url` kasama ng mga path na tugma sa OpenAI (halimbawa, `/v1/chat/completions`).

## 4) Mabilisang Pagsubok gamit ang OpenAI Python SDK

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
Mga Sanggunian:
- Pagsasama ng SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Dalhin ang Sarili Mong Modelo (Mag-compile gamit ang Olive)

Kung kailangan mo ng modelong wala sa catalog, i-compile ito sa ONNX para sa Foundry Local gamit ang Olive.

Pangkalahatang daloy (tingnan ang dokumentasyon para sa mga hakbang):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentasyon:
- Pag-compile ng BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Pag-troubleshoot

- Suriin ang status at mga log ng serbisyo:
```cmd
foundry server status
foundry status
```
- I-clear o ilipat ang cache:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Mag-update sa pinakabagong preview:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Kaugnay na Windows Developer Experience

- Mga pagpipilian sa lokal o cloud AI sa Windows, kabilang ang Foundry Local at Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit kasama ang Foundry Local (gamitin `foundry server status` upang makuha ang URL ng chat endpoint):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Susunod: Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->