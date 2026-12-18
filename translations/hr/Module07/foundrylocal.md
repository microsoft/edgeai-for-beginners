# Foundry Local u sustavu Windows i na Macu

Ovaj vam vodič pomaže instalirati i pokrenuti Microsoft Foundry Local te ga integrirati u sustavu Windows i na Macu. Svi su koraci i naredbe provjereni prema dokumentaciji Microsoft Learn.

- Početak rada: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arhitektura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referenca za CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integracija SDK-ova: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Kompilacija HF modela (Donesite vlastiti model): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: lokalno ili u oblaku: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Instalacija / Nadogradnja u sustavu Windows

- Instalacija:
```cmd
winget install Microsoft.FoundryLocal
```
Nadogradnja:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
Provjera verzije:
```cmd
foundry --version
```
     
**Instalacija / Mac**

**macOS**: 
Otvorite terminal i pokrenite sljedeću naredbu:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Osnove CLI-ja (Tri kategorije)

- Model:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
Usluga:
```cmd
foundry server --help
foundry server status
foundry status
```
Predmemorija:
```cmd
foundry cache --help
foundry cache list
```

Napomene:
- Usluga izlaže REST API kompatibilan s OpenAI-jem. Port krajnje točke dodjeljuje se dinamički; upotrijebite `foundry server status` da biste ga otkrili.
- Radi praktičnosti koristite SDK-ove; oni automatski otkrivaju krajnju točku, ako je ta mogućnost podržana.
- Za Foundry Local v2.5.0 u sustavu Windows, alias small-chat `qwen3-0.6b` razrješava se u `qwen3-0.6b-generic-cpu:4`. Upotrijebite alias s CLI-jem, a razrijeđeni ID varijante u zahtjevima kompatibilnima s OpenAI-jem. Unosi kataloga i dostupne varijante ovise o uređaju, hardveru i dostupnosti kataloga; provjerite `foundry model list` na ciljnom računalu.
- Pogledajte [napomene o izdanju Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [brze vodiče za SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), kao i [aktualnu referencu za SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Otkrivanje lokalne krajnje točke (Dinamički port)

Foundry Local dodjeljuje dinamički port svaki put kada se usluga pokrene:
```cmd
foundry server status
```
Upotrijebite prijavljeni `http://localhost:<PORT>` kao svoj `base_url` s putanjama kompatibilnima s OpenAI-jem (na primjer, `/v1/chat/completions`).

## 4) Brzi test putem OpenAI Python SDK-a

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
- Integracija SDK-a: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Donesite vlastiti model (Kompilacija s Oliveom)

Ako vam je potreban model koji nije u katalogu, kompilirajte ga u ONNX za Foundry Local pomoću alata Olive.

Tijek rada na visokoj razini (u dokumentaciji potražite korake):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentacija:
- Kompilacija BYOM-a: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Otklanjanje poteškoća

- Provjerite status usluge i zapisnike:
```cmd
foundry server status
foundry status
```
Izbrišite ili premjestite predmemoriju:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
Ažurirajte na najnoviju pretpreglednu verziju:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Povezane teme za Windows Developer Experience

- Mogućnosti lokalne umjetne inteligencije i umjetne inteligencije u oblaku u sustavu Windows, uključujući Foundry Local i Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit s Foundry Local (upotrijebite `foundry server status` da biste dohvatili URL krajnje točke za chat):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Sljedeći Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->