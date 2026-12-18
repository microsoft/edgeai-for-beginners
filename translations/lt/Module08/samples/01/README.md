# Pavyzdys 01: Greitas pokalbis naudojant OpenAI SDK

Paprastas pokalbio pavyzdys, kuriame parodoma, kaip naudoti OpenAI SDK su Microsoft Foundry Local vietiniam DI vykdymui.

## Apžvalga

Šiame pavyzdyje parodoma, kaip:
- naudoti OpenAI Python SDK su Foundry Local
- tvarkyti tiek Azure OpenAI, tiek vietinės Foundry konfigūracijas
- tinkamai apdoroti klaidas ir įgyvendinti atsargines strategijas
- naudoti FoundryLocalManager paslaugai valdyti

## Būtinosios sąlygos

- **Foundry Local**: įdiegta ir pasiekiama per PATH
- **Python**: 3.11–3.13 (bendruose Module08 reikalavimuose)
- **Modelis**: Foundry Local pasiekiamas modelio pseudonimas (numatytasis: `qwen3-0.6b`)

## Diegimas

1. **Paruoškite Python aplinką:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Įdiekite priklausomybes:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Pasirinkite modelį (pasirinktinai):** nustatykite `MODEL` į Foundry Local katalogo pseudonimą. SDK jį atsisiunčia ir įkelia.

## Naudojimas

### Foundry Local (numatytoji parinktis) (Numatytoji)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Debesijos kelias naudoja visuotinai pasiekiamą Microsoft Foundry Models v1 API adresu
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; datos API versijos parametro nurodyti nereikia.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Kodo funkcijos

### FoundryLocalManager integravimas

Pavyzdyje naudojamas oficialus Foundry Local SDK, kad paslauga būtų tinkamai valdoma:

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

### Klaidų apdorojimas

Pavyzdyje pranešama apie modelio įkėlimo ir užklausų klaidas. Azure OpenAI galima naudoti, jei sukonfigūruoti jo galinis punktas ir raktas.

## Aplinkos kintamieji

| Kintamasis | Aprašas | Numatytoji reikšmė | Privalomas |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local pseudonimas arba Azure diegimo pavadinimas | `qwen3-0.6b` | Ne |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI ištekliaus galinis punktas, be `/openai/v1/` | - | Skirta Azure |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API raktas | - | Skirta Azure |

## Trikčių šalinimas

### Dažniausios problemos

1. **SDK importavimo klaida:** įdiekite nurodytas Module08 priklausomybes.

2. **Atsisakyta prisijungti:**
   - Patikrinkite, ar pasirinktas katalogo pseudonimas pasiekiamas ir ar įdiegta vietinė vykdymo aplinka.

3. **Modelis nerastas:**
   - Išvardykite pasiekiamus modelius: `foundry model ls`
   - Patikrinkite pseudonimą naudodami `manager.catalog.list_models()` ir bandykite atsisiųsti dar kartą.

### Patikra

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Nuorodos

- [Foundry Local dokumentacija](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [Su OpenAI suderinamos API nuoroda](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->