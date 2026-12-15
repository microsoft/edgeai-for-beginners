# Foundry Local Windowsen és Macen

Ez az útmutató bemutatja a Microsoft Foundry Local telepítését, futtatását és integrálását Windows és Mac rendszeren. Minden lépést és parancsot a Microsoft Learn dokumentációja alapján ellenőriztünk.

- Első lépések: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architektúra: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI-referencia: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK-k integrálása: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF-modellek fordítása (Saját modell használata (BYOM)): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: helyi vagy felhőalapú: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Telepítés / Frissítés Windows rendszeren

- Telepítés:
```cmd
winget install Microsoft.FoundryLocal
```
- Frissítés:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Verzióellenőrzés:
```cmd
foundry --version
```
     
**Telepítés / Macen**

**macOS**: 
Nyisson meg egy terminált, és futtassa a következő parancsot:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) A CLI alapjai (Három kategória)

- Modell:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Szolgáltatás:
```cmd
foundry server --help
foundry server status
foundry status
```
- Gyorsítótár:
```cmd
foundry cache --help
foundry cache list
```

Megjegyzések:
- A szolgáltatás OpenAI-kompatibilis REST API-t biztosít. A végpont portját dinamikusan osztja ki a rendszer; a port megkereséséhez használja a `foundry server status` parancsot.
- A kényelmes használat érdekében használja az SDK-kat; ahol ez támogatott, automatikusan megkeresik a végpontot.
- Windows rendszeren a Foundry Local v2.5.0 esetében a `qwen3-0.6b` alias erre oldódik fel: `qwen3-0.6b-generic-cpu:4`. Az aliast a CLI-vel, a feloldott változatazonosítót pedig az OpenAI-kompatibilis kérésekben használja. A katalógus bejegyzései és a használható változatok az eszköztől, a hardvertől és a katalógus elérhetőségétől függenek; ellenőrizze a `foundry model list` célgépen.
- Lásd a [Foundry Local v2.5.0 kiadási megjegyzéseit](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [a v2.5.0 SDK-hoz készült rövid útmutatókat](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)valamint a [jelenlegi SDK-referenciát](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) A helyi végpont megkeresése (Dinamikus port)

A Foundry Local minden indításkor dinamikus portot rendel a szolgáltatáshoz:
```cmd
foundry server status
```
A megjelenített `http://localhost:<PORT>` értéket használja `base_url` alap URL-ként, OpenAI-kompatibilis útvonalakkal (például: `/v1/chat/completions`).

## 4) Gyors teszt az OpenAI Python SDK-val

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
Hivatkozások:
- SDK-integráció: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Saját modell használata (Fordítás Olive-dal)

Ha olyan modellre van szüksége, amely nem szerepel a katalógusban, fordítsa ONNX formátumra az Olive segítségével, hogy használhassa a Foundry Localban.

Áttekintő folyamat (a lépésekért tekintse meg a dokumentációt):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentáció:
- BYOM-fordítás: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Hibaelhárítás

- Ellenőrizze a szolgáltatás állapotát és naplóit:
```cmd
foundry server status
foundry status
```
- Törölje vagy helyezze át a gyorsítótárat:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Frissítsen a legújabb előzetes verzióra:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Kapcsolódó Windows-fejlesztői élmény

- A Windows helyi és felhőalapú MI-lehetőségei, köztük a Foundry Local és a Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit a Foundry Locallal (használja a `foundry server status` parancsot a csevegési végpont URL-címének lekéréséhez):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Következő: Windows-fejlesztő](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->