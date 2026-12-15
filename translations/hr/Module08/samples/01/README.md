# Primjer 01: Brzi razgovor putem OpenAI SDK-a

Jednostavan primjer razgovora koji pokazuje kako upotrebljavati OpenAI SDK s Microsoft Foundry Localom za lokalno izvođenje zaključivanja pomoću AI-ja.

## Pregled

Ovaj primjer pokazuje kako:
- upotrebljavati OpenAI Python SDK s Foundry Localom
- rukovati konfiguracijama za Azure OpenAI i lokalni Foundry
- implementirati pravilnu obradu pogrešaka i strategije zamjene
- upotrebljavati FoundryLocalManager za upravljanje uslugom

## Preduvjeti

- **Foundry Local**: instaliran i dostupan u PATH-u
- **Python**: 3.11–3.13 (dijeljeni preduvjeti za Module08)
- **Model**: pseudonim modela dostupan u Foundry Localu (zadano: `qwen3-0.6b`)

## Instalacija

1. **Postavite Python okruženje:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Instalirajte ovisnosti:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Odaberite model (neobavezno):** postavite `MODEL` na pseudonim kataloga Foundry Local. SDK ga preuzima i učitava.

## Upotreba

### Foundry Local (Zadano)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Put u oblaku upotrebljava općenito dostupan API Microsoft Foundry Models v1 na
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; postavka verzije API-ja s datumom nije potrebna.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Značajke koda

### Integracija FoundryLocalManagera

Primjer upotrebljava službeni SDK za Foundry Local radi pravilnog upravljanja uslugom:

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

### Rukovanje pogreškama

Primjer prikazuje pogreške pri učitavanju modela i pogreške zahtjeva. Azure OpenAI ostaje dostupan kada su konfigurirane njegova krajnja točka i ključ.

## Varijable okruženja

| Varijabla | Opis | Zadano | Obavezno |
|----------|-------------|---------|----------|
| `MODEL` | Pseudonim za Foundry Local ili naziv implementacije na Azureu | `qwen3-0.6b` | Ne |
| `AZURE_OPENAI_ENDPOINT` | Krajnja točka resursa Azure OpenAI, bez `/openai/v1/` | - | Za Azure |
| `AZURE_OPENAI_API_KEY` | API ključ za Azure OpenAI | - | Za Azure |

## Rješavanje problema

### Uobičajeni problemi

1. **Pogreška pri uvozu SDK-a:** instalirajte fiksirane preduvjete za Module08.

2. **Veza je odbijena:**
   - Provjerite je li odabrani pseudonim kataloga dostupan i je li instalirano lokalno okruženje za izvođenje.

3. **Model nije pronađen:**
   - Navedite dostupne modele: `foundry model ls`
   - Provjerite pseudonim pomoću `manager.catalog.list_models()` i ponovno pokušajte preuzimanje.

### Provjera

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Reference

- [Dokumentacija za Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local na GitHubu](https://github.com/microsoft/Foundry-Local)
- [Referenca za API kompatibilan s OpenAI-jem](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->