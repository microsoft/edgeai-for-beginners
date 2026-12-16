# Exemplul 01: Chat rapid prin SDK-ul OpenAI

Un exemplu simplu de chat care demonstrează cum se utilizează SDK-ul OpenAI cu Microsoft Foundry Local pentru inferență AI locală.

## Prezentare generală

Acest exemplu arată cum să:
- Folosiți SDK-ul Python OpenAI cu Foundry Local
- Gestionați atât configurațiile Azure OpenAI, cât și pe cele Foundry locale
- Implementați gestionarea adecvată a erorilor și strategii de rezervă
- Folosiți FoundryLocalManager pentru gestionarea serviciilor

## Cerințe preliminare

- **Foundry Local**: Instalat și disponibil în PATH
- **Python**: 3.11–3.13 (cerințele comune Module08)
- **Model**: Un alias de model disponibil în Foundry Local (implicit: `qwen3-0.6b`)

## Instalare

1. **Configurați mediul Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Instalați dependențele:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Alegeți un model (opțional):** setați `MODEL` la un alias din catalogul Foundry Local. SDK-ul îl descarcă și îl încarcă.

## Utilizare

### Foundry Local (Implicit)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Calea cloud folosește API-ul Microsoft Foundry Models v1, disponibil în general, la
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; nu este necesară o setare a versiunii API cu dată.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Funcționalitățile codului

### Integrarea FoundryLocalManager

Exemplul folosește SDK-ul oficial Foundry Local pentru o gestionare adecvată a serviciilor:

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

### Gestionarea erorilor

Exemplul raportează erorile de încărcare a modelului și ale solicitărilor. Azure OpenAI rămâne disponibil dacă sunt configurate endpointul și cheia aferente.

## Variabile de mediu

| Variabilă | Descriere | Valoare implicită | Obligatoriu |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local sau numele implementării Azure | `qwen3-0.6b` | Nu |
| `AZURE_OPENAI_ENDPOINT` | Endpointul resursei Azure OpenAI, fără `/openai/v1/` | - | Pentru Azure |
| `AZURE_OPENAI_API_KEY` | Cheia API Azure OpenAI | - | Pentru Azure |

## Depanare

### Probleme frecvente

1. **Eroare la importul SDK-ului:** instalați cerințele fixate Module08.

2. **Conexiune refuzată:**
   - Confirmați că aliasul selectat este disponibil în catalog și că mediul de execuție local este instalat.

3. **Model negăsit:**
   - Listați modelele disponibile: `foundry model ls`
   - Verificați aliasul cu `manager.catalog.list_models()` și reîncercați descărcarea.

### Verificare

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Referințe

- [Documentația Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [SDK-ul Python OpenAI](https://github.com/openai/openai-python)
- [GitHub Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Referința API compatibilă cu OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->