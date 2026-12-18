# Vzorec 02: Integracija OpenAI SDK

Prikazuje napredno integracijo z OpenAI Python SDK, ki podpira Microsoft Foundry Local in Azure OpenAI, pretočne odgovore ter ustrezno obravnavo napak.

## Pregled

Ta vzorec prikazuje:
- Nemoteno preklapljanje med Foundry Local in Azure OpenAI
- Pretočno ustvarjanje odgovorov v klepetu za boljšo uporabniško izkušnjo
- Pravilno uporabo SDK-ja FoundryLocalManager
- Zanesljivo obravnavo napak in nadomestne mehanizme
- Vzorci kode, pripravljeni za produkcijsko uporabo

Pot v oblaku Azure uporablja splošno razpoložljivi API Microsoft Foundry Models v1. Nastavite
končno točko vira brez poti; vzorec doda `/openai/v1/` in ne
zahteva `api-version` nastavitve.

## Predpogoji

- **Foundry Local**: Nameščen (SDK naloži izbrani model in lahko zažene izbirno storitev HTTP)
- **Python**: različica 3.11–3.13 s skupnimi zahtevami za Module08 in OpenAI SDK
- **Azure OpenAI**: Veljavna končna točka in ključ API-ja (za sklepanje v oblaku)

## Namestitev

1. **Nastavitev okolja Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Namestitev odvisnosti:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Izbira lokalnega modela (izbirno):** nastavite `MODEL` na vzdevek iz kataloga; privzeto je `qwen3-0.6b`.

Primer pretakanja prikaže opozorilo, če model ne vrne vidnega besedila ali doseže omejitev
izhodnih žetonov. Uspešen odgovor HTTP ne pomeni vedno, da je odgovor dokončan.
Pri privzetem modelu Foundry Local Qwen3 hitri začetek doda dokumentirano
`/no_think` možnost preklopa in uporabi vsaj 512 izhodnih žetonov, da bo v kratkem prikazu dovolj prostora
za vidno besedilo. Drugi ponudniki in vzdevki modelov ohranijo obstoječe nastavitve.

## Scenariji uporabe

### Foundry Local (Privzeto)

**Možnost 1: Uporaba FoundryLocalManager (Priporočeno)**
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

## Arhitektura kode

### Vzorec tovarne odjemalcev

Vzorec uporablja tovarniški vzorec za ustvarjanje ustreznih odjemalcev:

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

### Pretočni odgovori

Vzorec prikazuje pretakanje za sprotno ustvarjanje odgovorov:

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

## Spremenljivke okolja

### Konfiguracija Foundry Local

| Spremenljivka | Opis | Privzeto | Obvezno |
|----------|-------------|---------|----------|
| `MODEL` | Vzdevek Foundry Local ali ime uvedbe Azure | `qwen3-0.6b` | Ne |

### Konfiguracija Azure OpenAI

| Spremenljivka | Opis | Privzeto | Obvezno |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Končna točka vira Azure OpenAI | - | Da |
| `AZURE_OPENAI_API_KEY` | Ključ API-ja Azure OpenAI | - | Da |
| `MODEL` | Ime uvedbe Azure | `your-deployment-name` | Da |

## Napredne funkcije

### Samodejno odkrivanje storitve

Vzorec samodejno zazna ustrezno storitev na podlagi spremenljivk okolja:

1. **Način Azure**: Če sta nastavljena `AZURE_OPENAI_ENDPOINT` in `AZURE_OPENAI_API_KEY` sta nastavljena
2. **Foundry Local**: Se privzeto uporabi, kadar poverilnice Azure niso konfigurirane

### Obravnava napak

- Jasna sporočila o napakah za odpravljanje težav
- Jasna sporočila o napakah za odpravljanje težav
- Ustrezna obravnava izjem pri težavah z omrežjem
- Preverjanje obveznih spremenljivk okolja

## Premisleki glede zmogljivosti

### Kompromisi med lokalno in oblačno uporabo

**Prednosti Foundry Local:**
- ✅ Brez stroškov API-ja
- ✅ Zasebnost podatkov (podatki ne zapustijo naprave)
- ✅ Majhna zakasnitev pri podprtih modelih
- ✅ Deluje brez povezave

**Prednosti Azure OpenAI:**
- ✅ Dostop do najnovejših velikih modelov
- ✅ Večja prepustnost
- ✅ Brez potrebe po lokalnih računalniških virih
- ✅ Pogodba o ravni storitve za podjetja

## Odpravljanje težav

### Pogoste težave

1. **Napaka pri uvozu SDK-ja:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Napake pri preverjanju pristnosti Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Model ni na voljo:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Preverjanja stanja

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Naslednji koraki

- **Vzorec 03**: Odkrivanje modelov in primerjalno testiranje
- **Vzorec 04**: Izdelava aplikacije RAG s Chainlit
- **Vzorec 05**: Orkestracija več agentov
- **Vzorec 06**: Usmerjanje modelov kot orodij

## Reference

- [Dokumentacija za Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Življenjski cikel API-ja Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Referenca SDK-ja Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dokumentacija OpenAI Python SDK](https://github.com/openai/openai-python)
- [Vodnik za pretočno ustvarjanje odgovorov](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->