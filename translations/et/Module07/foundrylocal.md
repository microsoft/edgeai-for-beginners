# Foundry Local Windowsis ja Macis

See juhend aitab Microsoft Foundry Locali Windowsis ja Macis installida, käivitada ning integreerida. Kõik toimingud ja käsud on kontrollitud Microsoft Learn dokumentatsiooni alusel.

- Alustamine: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arhitektuur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI viitedokumentatsioon: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK-de integreerimine: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF-mudelite kompileerimine (Too oma mudel (BYOM)): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: kohalik vs pilv: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Installimine / Uuendamine Windowsis

- Installimine:
```cmd
winget install Microsoft.FoundryLocal
```
- Uuendamine:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Versioonikontroll:
```cmd
foundry --version
```
     
**Installimine / Mac**

**macOS**: 
Ava terminal ja käivita järgmine käsk:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI põhialused (Kolm kategooriat)

- Mudel:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Teenus:
```cmd
foundry server --help
foundry server status
foundry status
```
- Vahemälu:
```cmd
foundry cache --help
foundry cache list
```

Märkused:
- Teenus pakub OpenAI-ga ühilduvat REST API-t. Lõpp-punkti port määratakse dünaamiliselt; selle tuvastamiseks kasuta `foundry server status` selle tuvastamiseks.
- Kasuta mugavuse huvides SDK-sid; need tuvastavad lõpp-punkti automaatselt, kui see on toetatud.
- Windowsi Foundry Locali v2.5.0 puhul small-chat-alias `qwen3-0.6b` vastendub väärtusele `qwen3-0.6b-generic-cpu:4`. Kasuta CLI-ga aliast ja OpenAI-ga ühilduvates päringutes lahendatud variandi ID-d. Kataloogi kirjed ja kasutatavad variandid sõltuvad seadmest, riistvarast ning kataloogi kättesaadavusest; kontrolli `foundry model list` sihtarvutis.
- Vaata [Foundry Locali v2.5.0 väljalaskemärkmeid](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK kiirjuhendeid](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), ja [kehtivat SDK viitedokumentatsiooni](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Kohaliku lõpp-punkti leidmine (Dünaamiline port)

Foundry Local määrab iga kord teenuse käivitamisel dünaamilise pordi:
```cmd
foundry server status
```
Kasuta teatatud `http://localhost:<PORT>` oma `base_url` koos OpenAI-ga ühilduvate teedega (näiteks `/v1/chat/completions`).

## 4) Kiirtest OpenAI Python SDK abil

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
Viited:
- SDK integreerimine: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Too oma mudel (Kompileerimine Olive'iga)

Kui vajad mudelit, mida kataloogis pole, kompileeri see Olive'i abil Foundry Locali jaoks ONNX-vormingusse.

Üldine töövoog (toimingute juhised leiad dokumentatsioonist):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentatsioon:
- BYOM-i kompileerimine: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Tõrkeotsing

- Kontrolli teenuse olekut ja logisid:
```cmd
foundry server status
foundry status
```
- Tühjenda või teisalda vahemälu:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Värskenda uusimale eelvaateversioonile:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Seotud Windowsi arendajakogemus

- Windowsi kohaliku ja pilvepõhise tehisintellekti valikud, sealhulgas Foundry Local ja Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code'i AI Toolkit koos Foundry Localiga (kasuta `foundry server status` vestluse lõpp-punkti URL-i saamiseks):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Järgmine Windowsi arendaja](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->