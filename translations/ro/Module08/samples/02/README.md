# Exemplul 02: Integrarea SDK-ului OpenAI

Demonstrează integrarea avansată cu SDK-ul OpenAI pentru Python, cu suport atât pentru Microsoft Foundry Local, cât și pentru Azure OpenAI, răspunsuri în flux și gestionarea adecvată a erorilor.

## Prezentare generală

Acest exemplu prezintă:
- Trecerea fără probleme între Foundry Local și Azure OpenAI
- Completări de chat în flux, pentru o experiență de utilizare mai bună
- Utilizarea corespunzătoare a SDK-ului FoundryLocalManager
- Gestionarea robustă a erorilor și mecanisme de rezervă
- Modele de cod pregătite pentru producție

Calea cloud Azure folosește API-ul GA Microsoft Foundry Models v1. Setați
punctul final al resursei fără o cale; exemplul adaugă `/openai/v1/` și nu necesită
o `api-version` setare.

## Cerințe preliminare

- **Foundry Local**: Instalat (SDK-ul încarcă modelul selectat și poate porni serviciul HTTP opțional)
- **Python**: 3.11–3.13, cu cerințele partajate Module08 și SDK-ul OpenAI
- **Azure OpenAI**: Punct final și cheie API valide (pentru inferență în cloud)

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

3. **Alegeți un model local (opțional):** setați `MODEL` la un alias din catalog; valoarea implicită este `qwen3-0.6b`.

Exemplul de streaming emite un avertisment când modelul nu returnează text vizibil sau atinge limita de
ieșire. Un răspuns HTTP de succes nu înseamnă întotdeauna că răspunsul este complet.
Cu modelul Foundry Local Qwen3 implicit, ghidul de pornire rapidă adaugă
`/no_think` comutatorul documentat și folosește cel puțin 512 tokeni de ieșire, pentru a lăsa loc
textului vizibil. Ceilalți furnizori și aliasuri de modele își păstrează setările existente.

## Scenarii de utilizare

### Foundry Local (Implicit)

**Opțiunea 1: Utilizarea FoundryLocalManager (Recomandat)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Arhitectura codului

### Modelul fabricii de clienți

Exemplul folosește un model de fabrică pentru a crea clienții corespunzători:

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

### Răspunsuri în flux

Exemplul demonstrează streamingul pentru generarea răspunsurilor în timp real:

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

## Variabile de mediu

### Configurarea Foundry Local

| Variabilă | Descriere | Implicit | Obligatoriu |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local sau numele implementării Azure | `qwen3-0.6b` | Nu |

### Configurarea Azure OpenAI

| Variabilă | Descriere | Implicit | Obligatoriu |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Punct final al resursei Azure OpenAI | - | Da |
| `AZURE_OPENAI_API_KEY` | Cheie API Azure OpenAI | - | Da |
| `MODEL` | Numele implementării Azure | `your-deployment-name` | Da |

## Funcționalități avansate

### Detectarea automată a serviciului

Exemplul detectează automat serviciul corespunzător pe baza variabilelor de mediu:

1. **Mod Azure**: Dacă `AZURE_OPENAI_ENDPOINT` și `AZURE_OPENAI_API_KEY` sunt setate
2. **Foundry Local**: Folosit implicit când nu sunt configurate acreditările Azure

### Gestionarea erorilor

- Mesaje de eroare clare pentru depanare
- Mesaje de eroare clare pentru depanare
- Gestionarea adecvată a excepțiilor pentru problemele de rețea
- Validarea variabilelor de mediu obligatorii

## Considerații privind performanța

### Compromisuri între local și cloud

**Avantajele Foundry Local:**
- ✅ Fără costuri API
- ✅ Confidențialitatea datelor (nu părăsesc dispozitivul datele)
- ✅ Latență redusă pentru modelele acceptate
- ✅ Funcționează offline

**Avantajele Azure OpenAI:**
- ✅ Acces la cele mai noi modele mari
- ✅ Debit mai mare
- ✅ Nu sunt necesare resurse de calcul locale
- ✅ SLA de nivel enterprise

## Depanare

### Probleme frecvente

1. **Eroare la importarea SDK-ului:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Erori de autentificare Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Model indisponibil:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Verificări de stare

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Pașii următori

- **Exemplul 03**: Descoperirea și compararea performanței modelelor
- **Exemplul 04**: Crearea unei aplicații RAG cu Chainlit
- **Exemplul 05**: Orchestrarea mai multor agenți
- **Exemplul 06**: Rutarea modelelor ca instrumente

## Referințe

- [Documentația Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Ciclul de viață al API-ului Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Referința SDK-ului Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Documentația SDK-ului OpenAI pentru Python](https://github.com/openai/openai-python)
- [Ghid pentru completări în flux](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->