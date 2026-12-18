# Ukázka 01: Rychlý chat přes OpenAI SDK

Jednoduchý příklad chatu ukazuje, jak používat OpenAI SDK s Microsoft Foundry Local pro místní odvozování pomocí AI.

## Přehled

Tato ukázka ukazuje, jak:
- používat OpenAI Python SDK s Foundry Local
- zpracovat konfigurace Azure OpenAI i místního Foundry
- implementovat správné zpracování chyb a záložní strategie
- používat FoundryLocalManager ke správě služby

## Předpoklady

- **Foundry Local**: Je nainstalováno a dostupné v PATH
- **Python**: 3.11–3.13 (sdílené požadavky Module08)
- **Model**: Alias modelu dostupný ve Foundry Local (výchozí: `qwen3-0.6b`)

## Instalace

1. **Nastavte prostředí Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Nainstalujte závislosti:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Vyberte model (volitelné):** nastavte `MODEL` na alias katalogu Foundry Local. SDK jej stáhne a načte.

## Použití

### Foundry Local (Výchozí)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Cloudová cesta používá obecně dostupné API Microsoft Foundry Models v1 na adrese
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; nastavení verze API s konkrétním datem není potřeba.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Funkce kódu

### Integrace s FoundryLocalManager

Ukázka používá oficiální SDK Foundry Local pro správnou správu služby:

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

### Zpracování chyb

Ukázka hlásí chyby při načítání modelu a při požadavcích. Azure OpenAI zůstává dostupné, pokud jsou nakonfigurované jeho koncový bod a klíč.

## Proměnné prostředí

| Proměnná | Popis | Výchozí | Povinné |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local nebo název nasazení Azure | `qwen3-0.6b` | Ne |
| `AZURE_OPENAI_ENDPOINT` | Koncový bod prostředku Azure OpenAI, bez `/openai/v1/` | - | Pro Azure |
| `AZURE_OPENAI_API_KEY` | Klíč rozhraní API Azure OpenAI | - | Pro Azure |

## Řešení potíží

### Běžné problémy

1. **Chyba při importu SDK:** Nainstalujte připnuté požadavky Module08.

2. **Připojení odmítnuto:**
   - Ověřte, že je vybraný alias katalogu dostupný a místní běhové prostředí je nainstalované.

3. **Model nebyl nalezen:**
   - Zobrazte dostupné modely: `foundry model ls`
   - Ověřte alias pomocí `manager.catalog.list_models()` a zkuste stahování znovu.

### Ověření

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Odkazy

- [Dokumentace k Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Referenční příručka k rozhraní API kompatibilnímu s OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->