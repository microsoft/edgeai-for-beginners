# Foundry Local vo Windows a na Macu

Táto príručka vám pomôže nainštalovať, spustiť a integrovať Microsoft Foundry Local vo Windows a na Macu. Všetky kroky a príkazy sú overené podľa dokumentácie Microsoft Learn.

- Začíname: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architektúra: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referencia CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrácia súprav SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Kompilácia modelov HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: lokálne alebo cloudové: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Inštalácia / Inovácia vo Windows

- Inštalácia:
```cmd
winget install Microsoft.FoundryLocal
```
- Inovácia:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Kontrola verzie:
```cmd
foundry --version
```
     
**Inštalácia / Mac**

**macOS**: 
Otvorte terminál a spustite nasledujúci príkaz:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Základy CLI (Tri kategórie)

- Model:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
Služba:
```cmd
foundry server --help
foundry server status
foundry status
```
Vyrovnávacia pamäť:
```cmd
foundry cache --help
foundry cache list
```

Poznámky:
- Služba poskytuje REST API kompatibilné s OpenAI. Port koncového bodu sa prideľuje dynamicky; použite príkaz `foundry server status` na jeho zistenie.
- Používajte SDK pre väčšie pohodlie; všade tam, kde je to podporované, automaticky vyhľadajú koncový bod.
- Vo Foundry Local v2.5.0 pre Windows sa alias `qwen3-0.6b` mapuje na `qwen3-0.6b-generic-cpu:4`. Alias použite v CLI a ID vyriešeného variantu v požiadavkách kompatibilných s OpenAI. Záznamy v katalógu a použiteľné varianty závisia od zariadenia, hardvéru a dostupnosti katalógu; skontrolujte `foundry model list` na cieľovom počítači.
- Pozrite si [poznámky k vydaniu Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [rýchle úvodné príručky k SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), ako aj [aktuálnu referenčnú dokumentáciu k SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Zistenie lokálneho koncového bodu (Dynamický port)

Foundry Local priradí pri každom spustení služby dynamický port:
```cmd
foundry server status
```
Nahlásený `http://localhost:<PORT>` ako váš `base_url` s cestami kompatibilnými s OpenAI (napríklad, `/v1/chat/completions`).

## 4) Rýchly test pomocou OpenAI Python SDK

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
Referencie:
- Integrácia SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Použite vlastný model (Kompilácia pomocou Olive)

Ak potrebujete model, ktorý nie je v katalógu, skompilujte ho do formátu ONNX pre Foundry Local pomocou Olive.

Základný postup ((postup nájdete v dokumentácii)):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentácia:
- Kompilácia BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Riešenie problémov

- Skontrolujte stav služby a denníky:
```cmd
foundry server status
foundry status
```
- Vymažte alebo premiestnite vyrovnávaciu pamäť:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Aktualizujte na najnovšiu predbežnú verziu:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Súvisiace prostredie pre vývojárov Windows

- Možnosti výberu medzi lokálnou a cloudovou AI vo Windows vrátane Foundry Local a Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Súprava nástrojov AI pre VS Code s Foundry Local (použite `foundry server status` na získanie URL adresy koncového bodu chatu):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Ďalšie informácie pre vývojárov Windows](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->