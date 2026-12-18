# Foundry Local sistemoje Windows ir Mac

Šis vadovas padės įdiegti ir paleisti Microsoft Foundry Local sistemoje Windows ir Mac bei integruoti ją su kitais įrankiais. Visi veiksmai ir komandos patikrinti pagal Microsoft Learn dokumentaciją.

- Pradžia: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architektūra: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI žinynas: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK integravimas: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF modelių kompiliavimas (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: vietinis ar debesijos: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Diegimas / Atnaujinimas sistemoje Windows

- Diegimas:
```cmd
winget install Microsoft.FoundryLocal
```
- Atnaujinimas:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Versijos tikrinimas:
```cmd
foundry --version
```
     
**Diegimas / Mac**

**macOS**: 
Atidarykite terminalą ir vykdykite šią komandą:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI pagrindai (Trys kategorijos)

- Modelis:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Paslauga:
```cmd
foundry server --help
foundry server status
foundry status
```
- Talpykla:
```cmd
foundry cache --help
foundry cache list
```

Pastabos:
- Paslauga teikia su OpenAI suderinamą REST API. Prievadas galiniam taškui priskiriamas dinamiškai; naudokite `foundry server status` kad jį sužinotumėte.
- Patogumo dėlei naudokite SDK – ten, kur palaikoma, jie automatiškai aptinka galinį tašką.
- Sistemoje Windows naudojant Foundry Local v2.5.0, mažųjų pokalbių slapyvardis `qwen3-0.6b` atitinka `qwen3-0.6b-generic-cpu:4`. Naudokite šį slapyvardį su CLI, o išspręstą varianto ID – su OpenAI suderinamose užklausose. Katalogo įrašai ir galimi variantai priklauso nuo įrenginio, aparatinės įrangos ir katalogo prieinamumo; patikrinkite `foundry model list` tiksliniame kompiuteryje.
- Žr. [Foundry Local v2.5.0 leidimo pastabas](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK trumpuosius pradžios vadovus](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), taip pat [dabartinę SDK nuorodų dokumentaciją](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Vietinio galinio taško aptikimas (Dinaminis prievadas)

Kiekvieną kartą paleidus paslaugą Foundry Local priskiria dinaminį prievadą:
```cmd
foundry server status
```
Naudokite nurodytą `http://localhost:<PORT>` kaip savo `base_url` su OpenAI suderinamiems keliams (pavyzdžiui, `/v1/chat/completions`).

## 4) Greitas bandymas naudojant OpenAI Python SDK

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
Nuorodos:
- SDK integravimas: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Naudokite savo modelį (Kompiliavimas naudojant Olive)

Jei kataloge nėra jums reikalingo modelio, sukompiliuokite jį į ONNX formatą, skirtą Foundry Local, naudodami Olive.

Aukšto lygio eiga (veiksmus žr. dokumentacijoje):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentacija:
- BYOM kompiliavimas: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Trikčių šalinimas

- Patikrinkite paslaugos būseną ir žurnalus:
```cmd
foundry server status
foundry status
```
- Išvalykite arba perkelkite talpyklą:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Atnaujinkite į naujausią peržiūros versiją:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Susijusi Windows kūrėjų patirtis

- Vietinio ir debesijos AI parinktys sistemoje Windows, įskaitant Foundry Local ir Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit su Foundry Local (naudokite `foundry server status` norėdami gauti pokalbių galinio taško URL):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Kitas Windows kūrėjų](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->