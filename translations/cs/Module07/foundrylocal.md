# Foundry Local ve Windows a na Macu

Tato příručka vám pomůže nainstalovat a spustit Microsoft Foundry Local a integrovat ho ve Windows a na Macu. Všechny kroky a příkazy jsou ověřeny podle dokumentace Microsoft Learn.

- Začínáme: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architektura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Reference CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrace sad SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Kompilace modelů HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: místní vs. cloudové: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Instalace / Aktualizace ve Windows

- Instalace:
```cmd
winget install Microsoft.FoundryLocal
```
- Aktualizace:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Kontrola verze:
```cmd
foundry --version
```
     
**Instalace / Mac**

**macOS**: 
Otevřete terminál a spusťte následující příkaz:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Základy CLI (Tři kategorie)

- Model:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Služba:
```cmd
foundry server --help
foundry server status
foundry status
```
- Mezipaměť:
```cmd
foundry cache --help
foundry cache list
```

Poznámky:
- Služba zpřístupňuje REST API kompatibilní s OpenAI. Port koncového bodu se přiděluje dynamicky; použijte `foundry server status` pro jeho zjištění.
- Pro větší pohodlí používejte sady SDK; tam, kde je to podporováno, automaticky zjistí koncový bod.
- Ve Windows ve Foundry Local v2.5.0 se alias small-chat `qwen3-0.6b` překládá na `qwen3-0.6b-generic-cpu:4`. Alias použijte s CLI a přeložené ID varianty v požadavcích kompatibilních s OpenAI. Položky katalogu a dostupné varianty závisejí na zařízení, hardwaru a dostupnosti katalogu; zkontrolujte `foundry model list` na cílovém počítači.
- Viz [poznámky k vydání Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [rychlé úvody k sadám SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), a [aktuální referenční příručku k sadám SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Zjištění místního koncového bodu (Dynamický port)

Foundry Local při každém spuštění služby přiřadí dynamický port:
```cmd
foundry server status
```
Použijte uvedený `http://localhost:<PORT>` jako svou `base_url` s cestami kompatibilními s OpenAI (například `/v1/chat/completions`).

## 4) Rychlý test pomocí sady OpenAI Python SDK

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
Odkazy:
- Integrace sad SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Použití vlastního modelu (Kompilace pomocí Olive)

Pokud potřebujete model, který není v katalogu, zkompilujte ho pomocí Olive do formátu ONNX pro Foundry Local.

Základní postup (postup najdete v dokumentaci):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentace:
- Kompilace BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Řešení potíží

- Zkontrolujte stav služby a protokoly:
```cmd
foundry server status
foundry status
```
- Vymažte nebo přesuňte mezipaměť:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Aktualizujte na nejnovější preview:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Související témata prostředí Windows Developer

- Možnosti místní a cloudové AI ve Windows, včetně Foundry Local a Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Sada nástrojů AI Toolkit pro VS Code s Foundry Local (použijte `foundry server status` k získání adresy URL koncového bodu chatu):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Další informace pro vývojáře Windows](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->