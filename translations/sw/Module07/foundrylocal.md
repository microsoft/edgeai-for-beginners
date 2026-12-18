# Foundry Local kwenye Windows na Mac

Mwongozo huu unakusaidia kusakinisha, kuendesha na kuunganisha Microsoft Foundry Local kwenye Windows na Mac. Hatua na amri zote zimethibitishwa kwa kutumia hati za Microsoft Learn.

- Anza: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Usanifu: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Rejeleo la CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Unganisha SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Kompili modeli za HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: Ya Ndani dhidi ya Wingu: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Sakinisha / Boresha kwenye Windows

- Sakinisha:
```cmd
winget install Microsoft.FoundryLocal
```
- Boresha:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Angalia toleo:
```cmd
foundry --version
```
     
**Sakinisha / Mac**

**MacOS**: 
Fungua terminali na utekeleze amri ifuatayo:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Misingi ya CLI (Makundi Matatu)

- Modeli:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
Huduma:
```cmd
foundry server --help
foundry server status
foundry status
```
Akiba:
```cmd
foundry cache --help
foundry cache list
```

Vidokezo:
- Huduma hutoa REST API inayooana na OpenAI. Nambari ya port ya endpoint hutengwa kiotomatiki; tumia `foundry server status` ili kuigundua.
- Tumia SDK kwa urahisi; pale zinapoungwa mkono, hugundua endpoint kiotomatiki.
- Kwa Foundry Local v2.5.0 kwenye Windows, jina la utani small-chat `qwen3-0.6b` hutafsiriwa kuwa `qwen3-0.6b-generic-cpu:4`. Tumia jina la utani pamoja na CLI, na kitambulisho cha toleo kilichotatuliwa kwenye maombi yanayooana na OpenAI. Maingizo ya katalogi na matoleo yanayoweza kutumika hutegemea kifaa, maunzi na upatikanaji wa katalogi; angalia `foundry model list` kwenye mashine lengwa.
- Angalia [maelezo ya toleo la Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [mwongozo wa haraka wa SDK wa v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), na [rejeleo la sasa la SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Gundua Endpoint ya Ndani (Port Inayobadilika)

Foundry Local hutenga port inayobadilika kila huduma inapoanzishwa:
```cmd
foundry server status
```
Tumia `http://localhost:<PORT>` kama `base_url` yako pamoja na njia zinazooana na OpenAI (kwa mfano, `/v1/chat/completions`).

## 4) Jaribio la Haraka kupitia OpenAI Python SDK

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
Marejeleo:
- Muunganisho wa SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Leta Modeli Yako Mwenyewe (Kompili ukitumia Olive)

Ikiwa unahitaji modeli ambayo haipo kwenye katalogi, ikompili kuwa ONNX kwa ajili ya Foundry Local ukitumia Olive.

Mtiririko wa jumla (angalia nyaraka kwa hatua):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Nyaraka:
- Kompilesheni ya BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Utatuzi wa Matatizo

- Angalia hali ya huduma na kumbukumbu za shughuli:
```cmd
foundry server status
foundry status
```
- Futa au hamisha akiba:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Sasisha hadi toleo la hivi karibuni la preview:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Uzoefu Husika wa Wasanidi wa Windows

- Chaguo za AI ya ndani dhidi ya ya wingu kwenye Windows, zikiwemo Foundry Local na Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit yenye Foundry Local (tumia `foundry server status` ili kupata URL ya endpoint ya chat):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Wasanidi wa Windows Wanaofuata](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->