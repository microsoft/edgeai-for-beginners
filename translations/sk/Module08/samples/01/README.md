# Ukážka 01: Rýchly chat cez OpenAI SDK

Jednoduchá ukážka chatu, ktorá demonštruje použitie OpenAI SDK s Microsoft Foundry Local na lokálne odvodzovanie pomocou AI.

## Prehľad

Táto ukážka demonštruje, ako:
- používať OpenAI Python SDK s Foundry Local
- pracovať s konfiguráciami Azure OpenAI aj lokálneho Foundry
- implementovať správne spracovanie chýb a záložné stratégie
- používať FoundryLocalManager na správu služby

## Predpoklady

- **Foundry Local**: Nainštalované a dostupné v PATH
- **Python**: 3.11–3.13 (zdieľané požiadavky Module08)
- **Model**: Alias modelu dostupný vo Foundry Local (predvolené: `qwen3-0.6b`)

## Inštalácia

1. **Nastavenie prostredia Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Inštalácia závislostí:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Výber modelu (voliteľné):** nastaviť `MODEL` na alias z katalógu Foundry Local. SDK model stiahne a načíta.

## Použitie

### Foundry Local (Predvolené)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Cloudová cesta používa všeobecne dostupné rozhranie API Microsoft Foundry Models v1 na adrese
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; nie je potrebné nastaviť verziu API s dátumom.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Funkcie kódu

### Integrácia FoundryLocalManager

Ukážka používa oficiálne SDK Foundry Local na správu služby:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Spracovanie chýb

Ukážka hlási chyby pri načítavaní modelu a odosielaní požiadaviek. Azure OpenAI zostáva dostupné, ak sú nakonfigurované jeho koncový bod a kľúč.

## Premenné prostredia

| Premenná | Popis | Predvolená hodnota | Povinné |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local alebo názov nasadenia Azure | `qwen3-0.6b` | Nie |
| `AZURE_OPENAI_ENDPOINT` | Koncový bod prostriedku Azure OpenAI bez `/openai/v1/` | - | Pre Azure |
| `AZURE_OPENAI_API_KEY` | Kľúč rozhrania API Azure OpenAI | - | Pre Azure |

## Riešenie problémov

### Bežné problémy

1. **Chyba pri importe SDK:** nainštalujte pripnuté požiadavky Module08.

2. **Pripojenie odmietnuté:**
   - Overte, či je vybraný alias katalógu dostupný a či je nainštalované lokálne prostredie na spúšťanie.

3. **Model sa nenašiel:**
   - Vypíšte dostupné modely: `foundry model ls`
   - Skontrolujte alias pomocou `manager.catalog.list_models()` a zopakujte sťahovanie.

### Overenie

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Referencie

- [Dokumentácia Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Referencia rozhrania API kompatibilného s OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->