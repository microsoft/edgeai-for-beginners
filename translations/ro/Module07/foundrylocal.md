# Foundry Local pe Windows și Mac

Acest ghid vă ajută să instalați, să rulați și să integrați Microsoft Foundry Local pe Windows și Mac. Toți pașii și comenzile sunt verificați în documentația Microsoft Learn.

- Noțiuni introductive: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arhitectură: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referință CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrarea SDK-urilor: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Compilarea modelelor HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: local vs. cloud: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Instalare / Actualizare pe Windows

- Instalare:
```cmd
winget install Microsoft.FoundryLocal
```
- Actualizare:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Verificarea versiunii:
```cmd
foundry --version
```
     
**Instalare / Mac**

**macOS**: 
Deschideți un terminal și rulați următoarea comandă:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Noțiuni de bază despre CLI (Trei categorii)

- Model:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Serviciu:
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

Note:
- Serviciul expune un API REST compatibil cu OpenAI. Portul endpointului este alocat dinamic; utilizați `foundry server status` pentru a-l afla.
- Utilizați SDK-urile pentru mai multă comoditate; acolo unde este acceptat, acestea detectează automat endpointul.
- Pentru Foundry Local v2.5.0 pe Windows, aliasul small-chat `qwen3-0.6b` se rezolvă la `qwen3-0.6b-generic-cpu:4`. Utilizați aliasul cu CLI-ul și ID-ul variantei rezolvate în solicitările compatibile cu OpenAI. Intrările din catalog și variantele utilizabile depind de dispozitiv, hardware și disponibilitatea catalogului; verificați `foundry model list` pe mașina țintă.
- Consultați [notele de lansare Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [ghidurile de pornire rapidă pentru SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), precum și [referința actuală pentru SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Descoperirea endpointului local (Port dinamic)

Foundry Local atribuie un port dinamic de fiecare dată când pornește serviciul:
```cmd
foundry server status
```
Utilizați valoarea raportată pentru `http://localhost:<PORT>` drept `base_url` cu căi compatibile cu OpenAI (de exemplu, `/v1/chat/completions`).

## 4) Test rapid prin SDK-ul Python OpenAI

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
Referințe:
- Integrarea SDK-ului: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Aduceți propriul model (Compilarea cu Olive)

Dacă aveți nevoie de un model care nu se află în catalog, compilați-l în format ONNX pentru Foundry Local folosind Olive.

Flux general (consultați documentația pentru pași):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Documentație:
- Compilare BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Depanare

- Verificați starea serviciului și jurnalele:
```cmd
foundry server status
foundry status
```
- Goliți sau mutați memoria cache:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Actualizați la cea mai recentă versiune preview:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Experiența dezvoltatorilor Windows asociată

- Opțiuni de AI locală și în cloud pe Windows, inclusiv Foundry Local și Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Setul de instrumente AI pentru VS Code cu Foundry Local (utilizați `foundry server status` pentru a obține URL-ul endpointului de chat):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Următorul articol pentru dezvoltatorii Windows](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->