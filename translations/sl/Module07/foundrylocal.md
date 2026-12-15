# Foundry Local v sistemih Windows in Mac

Ta vodnik vam pomaga namestiti in zagnati Microsoft Foundry Local v sistemih Windows in Mac ter ga integrirati. Vsi koraki in ukazi so preverjeni glede na dokumentacijo Microsoft Learn.

- Začnite: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arhitektura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referenca CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integracija SDK-jev: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Kompilacija modelov HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: lokalno ali v oblaku: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Namestitev / Nadgradnja v sistemu Windows

- Namestitev:
```cmd
winget install Microsoft.FoundryLocal
```
- Nadgradnja:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Preverjanje različice:
```cmd
foundry --version
```
     
**Namestitev / Mac**

**macOS**: 
Odprite terminal in zaženite ta ukaz:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Osnove CLI (Tri kategorije)

- Model:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Storitev:
```cmd
foundry server --help
foundry server status
foundry status
```
- Predpomnilnik:
```cmd
foundry cache --help
foundry cache list
```

Opombe:
- Storitev ponuja REST API, združljiv z OpenAI. Vrata končne točke se dodelijo dinamično; za njeno iskanje uporabite `foundry server status` za njeno odkrivanje.
- Za večje udobje uporabite SDK-je; kjer je to podprto, samodejno poiščejo končno točko.
- V Foundry Local v2.5.0 za Windows se vzdevek small-chat `qwen3-0.6b` razreši v `qwen3-0.6b-generic-cpu:4`. Vzdevek uporabite s CLI-jem, razrešeni ID različice pa v zahtevah, združljivih z OpenAI. Kataloški vnosi in razpoložljive različice so odvisni od naprave, strojne opreme in razpoložljivosti kataloga; preverite `foundry model list` na ciljnem računalniku.
- Glejte [opombe ob izdaji Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [hitre začetne vodnike za SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), in [aktualno referenco za SDK.](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Iskanje lokalne končne točke (Dinamična vrata)

Foundry Local ob vsakem zagonu storitve dodeli dinamična vrata:
```cmd
foundry server status
```
Uporabite sporočeno vrednost `http://localhost:<PORT>` kot svoj `base_url` s potmi, združljivimi z OpenAI (na primer, `/v1/chat/completions`).

## 4) Hiter preizkus s SDK-jem OpenAI za Python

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
Reference:
- Integracija SDK-jev: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Uporabite svoj model (Kompilacija z Olive)

Če potrebujete model, ki ga ni v katalogu, ga s programom Olive prevedite v ONNX za Foundry Local.

Potek na visoki ravni (za navodila glejte dokumentacijo):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentacija:
- Kompilacija BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Odpravljanje težav

- Preverite stanje storitve in dnevnike:
```cmd
foundry server status
foundry status
```
- Počistite ali premaknite predpomnilnik:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Posodobite na najnovejšo predogledno različico:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Povezana orodja za razvijalce v sistemu Windows

- Možnosti uporabe lokalne AI ali AI v oblaku v sistemu Windows, vključno s Foundry Local in Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Komplet orodij VS Code AI Toolkit s Foundry Local (uporabite `foundry server status` za pridobitev URL-ja končne točke za klepet):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Naslednje: Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->