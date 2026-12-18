# Pavyzdys 02: „OpenAI“ SDK integravimas

Šiame pavyzdyje demonstruojama pažangi integracija su „OpenAI“ Python SDK, palaikanti ir „Microsoft Foundry Local“, ir „Azure OpenAI“, srautinius atsakymus bei tinkamą klaidų apdorojimą.

## Apžvalga

Šiame pavyzdyje pristatoma:
- Sklandus perjungimas tarp „Foundry Local“ ir „Azure OpenAI“
- Srautiniai pokalbių užbaigimai, užtikrinantys geresnę naudotojo patirtį
- Tinkamas „FoundryLocalManager“ SDK naudojimas
- Patikimas klaidų apdorojimas ir atsarginiai mechanizmai
- Gamybai paruošti kodo šablonai

„Azure“ debesijos kelias naudoja GA „Microsoft Foundry Models v1“ API. Nustatykite
išteklių galinį punktą be kelio; pavyzdyje pridedama `/openai/v1/` ir nereikia
nustatymo `api-version` parametro.

## Būtinosios sąlygos

- **„Foundry Local“**: Įdiegta (SDK įkelia pasirinktą modelį ir gali paleisti pasirenkamą HTTP paslaugą)
- **Python**: 3.11–3.13 su bendraisiais „Module08“ reikalavimais ir „OpenAI“ SDK
- **„Azure OpenAI“**: Tinkamas galinis punktas ir API raktas (išvadoms debesijoje)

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

3. **Pasirinkite vietinį modelį (pasirinktinai):** nustatykite `MODEL` į katalogo pseudonimą; numatytoji reikšmė yra `qwen3-0.6b`.

Srautinio perdavimo pavyzdyje pateikiamas įspėjimas, jei modelis negrąžina matomo teksto arba pasiekia
išvesties ribą. Sėkmingas HTTP atsakymas ne visada reiškia, kad atsakymas užbaigtas.
Naudojant numatytąjį „Foundry Local Qwen3“ modelį, greitosios pradžios pavyzdyje pridedamas dokumentuotas
`/no_think` jungiklis ir naudojama bent 512 išvesties žetonų, kad trumpame demonstraciniame pavyzdyje pakaktų vietos
matomam tekstui. Kitų teikėjų ir modelių pseudonimų esami nustatymai nekeičiami.

## Naudojimo scenarijai

### „Foundry Local“ (Numatytoji parinktis)

**1 parinktis: naudojant „FoundryLocalManager“ (Rekomenduojama)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### „Azure OpenAI“

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Kodo architektūra

### Klientų gamyklos šablonas

Pavyzdyje naudojamas gamyklos šablonas tinkamiems klientams sukurti:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Srautiniai atsakymai

Pavyzdyje demonstruojamas srautinis perdavimas, kad atsakymai būtų generuojami realiuoju laiku:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Aplinkos kintamieji

### „Foundry Local“ konfigūracija

| Kintamasis | Aprašas | Numatytoji reikšmė | Būtinas |
|----------|-------------|---------|----------|
| `MODEL` | „Foundry Local“ pseudonimas arba „Azure“ diegimo pavadinimas | `qwen3-0.6b` | Ne |

### „Azure OpenAI“ konfigūracija

| Kintamasis | Aprašas | Numatytoji reikšmė | Būtinas |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | „Azure OpenAI“ ištekliaus galinis punktas | - | Taip |
| `AZURE_OPENAI_API_KEY` | „Azure OpenAI“ API raktas | - | Taip |
| `MODEL` | „Azure“ diegimo pavadinimas | `your-deployment-name` | Taip |

## Išplėstinės funkcijos

### Automatinis paslaugos aptikimas

Pavyzdyje automatiškai aptinkama tinkama paslauga pagal aplinkos kintamuosius:

1. **„Azure“ režimas**: Jei nustatyti `AZURE_OPENAI_ENDPOINT` ir `AZURE_OPENAI_API_KEY` parametrai
2. **„Foundry Local“**: Naudojama pagal numatytuosius nustatymus, jei „Azure“ kredencialai nesukonfigūruoti

### Klaidų apdorojimas

- Aiškūs klaidų pranešimai, padedantys šalinti triktis
- Aiškūs klaidų pranešimai, padedantys šalinti triktis
- Tinkamas su tinklo problemomis susijusių išimčių apdorojimas
- Privalomų aplinkos kintamųjų tikrinimas

## Našumo aspektai

### Vietinio ir debesijos sprendimų kompromisai

**„Foundry Local“ pranašumai:**
- ✅ Nėra API išlaidų
- ✅ Duomenų privatumas (jokie duomenys neišeina iš įrenginio)
- ✅ Maža palaikomų modelių delsa
- ✅ Veikia neprisijungus prie interneto

**„Azure OpenAI“ pranašumai:**
- ✅ Prieiga prie naujausių didelių modelių
- ✅ Didesnis pralaidumas
- ✅ Nereikia vietinių skaičiavimo išteklių
- ✅ Įmonės lygio SLA

## Trikčių šalinimas

### Dažnos problemos

1. **SDK importavimo klaida:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **„Azure“ autentifikavimo klaidos:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Modelis nepasiekiamas:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Sveikatos patikros

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Tolesni veiksmai

- **Pavyzdys 03**: Modelių aptikimas ir lyginamoji analizė
- **Pavyzdys 04**: „Chainlit“ RAG programos kūrimas
- **Pavyzdys 05**: Kelių agentų orkestravimas
- **Pavyzdys 06**: Maršrutizavimas naudojant modelius kaip įrankius

## Nuorodos

- [„Azure OpenAI“ dokumentacija](https://learn.microsoft.com/azure/ai-services/openai/)
- [„Microsoft Foundry Models v1“ API gyvavimo ciklas](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [„Foundry Local“ SDK nuorodinis vadovas](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [„OpenAI“ Python SDK dokumentacija](https://github.com/openai/openai-python)
- [Srautinių užbaigimų vadovas](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->