# Primer 01: Hiter klepet prek OpenAI SDK-ja

Preprost primer klepeta, ki prikazuje uporabo OpenAI SDK-ja z Microsoft Foundry Local za lokalno sklepanje z umetno inteligenco.

## Pregled

Ta primer prikazuje, kako:
- uporabljati OpenAI Python SDK s Foundry Local
- obravnavati konfiguraciji Azure OpenAI in Foundry Local
- uvesti ustrezno obravnavo napak in nadomestne strategije
- uporabljati FoundryLocalManager za upravljanje storitve

## Predpogoji

- **Foundry Local**: nameščen in na voljo v PATH
- **Python**: 3.11–3.13 (skupne zahteve Module08)
- **Model**: vzdevek modela, ki je na voljo v Foundry Local (privzeto: `qwen3-0.6b`)

## Namestitev

1. **Nastavite okolje Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Namestite odvisnosti:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Izberite model (izbirno):** nastavite `MODEL` na vzdevek iz kataloga Foundry Local. SDK ga prenese in naloži.

## Uporaba

### Foundry Local (Privzeto)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Pot v oblaku uporablja splošno dostopni API Microsoft Foundry Models v1 na
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; nastavitev datirane različice API-ja ni potrebna.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Značilnosti kode

### Integracija s FoundryLocalManager

Primer za ustrezno upravljanje storitve uporablja uradni SDK Foundry Local:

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

### Obravnava napak

Primer poroča o napakah pri nalaganju modela in zahtevah. Azure OpenAI je še vedno na voljo, če sta konfigurirana njegova končna točka in ključ.

## Spremenljivke okolja

| Spremenljivka | Opis | Privzeto | Obvezno |
|----------|-------------|---------|----------|
| `MODEL` | Vzdevek Foundry Local ali ime uvedbe Azure | `qwen3-0.6b` | Ne |
| `AZURE_OPENAI_ENDPOINT` | Končna točka vira Azure OpenAI, brez `/openai/v1/` | - | Za Azure |
| `AZURE_OPENAI_API_KEY` | Ključ API-ja Azure OpenAI | - | Za Azure |

## Odpravljanje težav

### Pogoste težave

1. **Napaka pri uvozu SDK-ja:** namestite zaklenjene zahteve Module08.

2. **Povezava zavrnjena:**
   - Preverite, ali je izbrani vzdevek kataloga na voljo in ali je lokalno izvajalno okolje nameščeno.

3. **Modela ni mogoče najti:**
   - Izpišite seznam razpoložljivih modelov: `foundry model ls`
   - Preverite vzdevek z `manager.catalog.list_models()` in poskusite prenos znova.

### Preverjanje

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Reference

- [Dokumentacija za Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local na GitHubu](https://github.com/microsoft/Foundry-Local)
- [Referenca za API, združljiv z OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->