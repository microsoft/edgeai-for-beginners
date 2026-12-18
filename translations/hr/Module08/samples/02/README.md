# Primjer 02: Integracija s OpenAI SDK-om

Prikazuje naprednu integraciju s OpenAI Python SDK-om, uz podršku za Microsoft Foundry Local i Azure OpenAI, strujanje odgovora i pravilno rukovanje pogreškama.

## Pregled

Ovaj primjer prikazuje:
- Jednostavno prebacivanje između Foundry Local i Azure OpenAI
- Strujanje dovršetaka razgovora za bolje korisničko iskustvo
- Pravilnu upotrebu SDK-a FoundryLocalManager
- Robusno rukovanje pogreškama i mehanizme za zamjenski način rada
- Obrasce koda spremne za produkciju

Putanja za Azure oblak koristi GA API Microsoft Foundry Models v1. Postavite
krajnju točku resursa bez putanje; primjer dodaje `/openai/v1/` i ne
zahtijeva `api-version` postavku.

## Preduvjeti

- **Foundry Local**: Instaliran (SDK učitava odabrani model i može pokrenuti neobaveznu HTTP uslugu)
- **Python**: 3.11–3.13 sa zajedničkim zahtjevima za Module08 i OpenAI SDK-om
- **Azure OpenAI**: Valjana krajnja točka i API ključ (za zaključivanje u oblaku)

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

3. **Odaberite lokalni model (neobavezno):** postavite `MODEL` na pseudonim iz kataloga; zadana je vrijednost `qwen3-0.6b`.

Primjer strujanja prikazuje upozorenje kada model ne vrati vidljiv tekst ili dosegne svoje
ograničenje izlaza. Uspješan HTTP odgovor ne znači uvijek da je odgovor potpun.
Uz zadani model Foundry Local Qwen3, brzi početak dodaje dokumentirani
`/no_think` prekidač i koristi najmanje 512 izlaznih tokena kako bi kratka demonstracija imala dovoljno prostora
za vidljiv tekst. Ostali pružatelji usluga i pseudonimi modela zadržavaju postojeće postavke.

## Scenariji upotrebe

### Foundry Local (Zadano)

**1. mogućnost: upotreba FoundryLocalManager (Preporučeno)**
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

## Arhitektura koda

### Obrazac tvorničke funkcije

Primjer koristi obrazac tvorničke funkcije za izradu odgovarajućih klijenata:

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

### Odgovori u strujanju

Primjer prikazuje strujanje za generiranje odgovora u stvarnom vremenu:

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

## Varijable okruženja

### Konfiguracija Foundry Local

| Varijabla | Opis | Zadana vrijednost | Obavezno |
|----------|-------------|---------|----------|
| `MODEL` | Pseudonim za Foundry Local ili naziv implementacije za Azure | `qwen3-0.6b` | Ne |

### Konfiguracija Azure OpenAI

| Varijabla | Opis | Zadana vrijednost | Obavezno |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Krajnja točka resursa Azure OpenAI | - | Da |
| `AZURE_OPENAI_API_KEY` | API ključ za Azure OpenAI | - | Da |
| `MODEL` | Naziv implementacije za Azure | `your-deployment-name` | Da |

## Napredne značajke

### Automatsko otkrivanje usluge

Primjer automatski otkriva odgovarajuću uslugu na temelju varijabli okruženja:

1. **Način rada Azure**: Ako su `AZURE_OPENAI_ENDPOINT` i `AZURE_OPENAI_API_KEY` postavljeni
2. **Foundry Local**: Koristi se po zadanim postavkama ako vjerodajnice za Azure nisu konfigurirane

### Rukovanje pogreškama

- Jasne poruke o pogreškama radi lakšeg otklanjanja poteškoća
- Jasne poruke o pogreškama radi lakšeg otklanjanja poteškoća
- Pravilno rukovanje iznimkama pri mrežnim problemima
- Provjera obaveznih varijabli okruženja

## Razmatranja performansi

### Kompromisi između lokalnog rada i rada u oblaku

**Prednosti Foundry Local:**
- ✅ Nema troškova API-ja
- ✅ Privatnost podataka (nikakvi podaci ne napuštaju uređaj)
- ✅ Malo kašnjenje za podržane modele
- ✅ Radi izvan mreže

**Prednosti Azure OpenAI:**
- ✅ Pristup najnovijim velikim modelima
- ✅ Veći protok
- ✅ Nisu potrebni lokalni računalni resursi
- ✅ SLA na razini poduzeća

## Otklanjanje poteškoća

### Uobičajeni problemi

1. **Pogreška pri uvozu SDK-a:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Pogreške pri autentifikaciji za Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Model nije dostupan:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Provjere ispravnosti

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Sljedeći koraci

- **Primjer 03**: Otkrivanje modela i usporedno testiranje
- **Primjer 04**: Izrada RAG aplikacije u Chainlitu
- **Primjer 05**: Orkestracija više agenata
- **Primjer 06**: Usmjeravanje modela kao alata

## Reference

- [Dokumentacija za Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Životni ciklus API-ja Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Referenca za Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dokumentacija za OpenAI Python SDK](https://github.com/openai/openai-python)
- [Vodič za dovršetke u strujanju](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->