# Näidis 02: OpenAI SDK integratsioon

Näitab täiustatud integratsiooni OpenAI Python SDK-ga, toetades nii Microsoft Foundry Localit kui ka Azure OpenAI-d, voogedastatavaid vastuseid ja korrektset veakäsitlust.

## Ülevaade

See näidis tutvustab järgmist:
- Sujuv Foundry Locali ja Azure OpenAI vahel vahetamine
- Vestluse lõpuleviimiste voogedastus parema kasutuskogemuse tagamiseks
- FoundryLocalManageri SDK korrektne kasutamine
- Töökindel veakäsitlus ja varumehhanismid
- Tootmiskasutuseks valmis koodimustrid

Azure'i pilveteekond kasutab GA Microsoft Foundry Models v1 API-t. Määra
ressursi lõpp-punkt ilma teeta; näidis lisab `/openai/v1/` ega
nõua `api-version` sätet.

## Eeltingimused

- **Foundry Local**: Installitud (SDK laadib valitud mudeli ja saab käivitada valikulise HTTP-teenuse)
- **Python**: 3.11–3.13 koos ühiste Module08 nõuete ja OpenAI SDK-ga
- **Azure OpenAI**: Kehtiv lõpp-punkt ja API-võti (pilves järelduste tegemiseks)

## Paigaldamine

1. **Pythoni keskkonna seadistamine:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Sõltuvuste installimine:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Kohaliku mudeli valimine (valikuline):** määra `MODEL` kataloogi aliaseks; vaikeväärtus on `qwen3-0.6b`.

Voogedastuse näide annab hoiatuse, kui mudel ei tagasta nähtavat teksti või jõuab oma
väljundipiirini. HTTP-eduteade ei tähenda alati, et vastus on täielik.
Vaikimisi Foundry Locali Qwen3 mudeli korral lisab kiirkäivitus dokumenteeritud
`/no_think` lüliti ja kasutab vähemalt 512 väljundtokenit, et lühikeses demos oleks piisavalt ruumi
nähtava teksti jaoks. Teiste pakkujate ja mudelialiaste senised sätted jäävad samaks.

## Kasutusstsenaariumid

### Foundry Local (Vaikimisi)

**Valik 1: FoundryLocalManageri kasutamine (Soovitatav)**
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

## Koodi arhitektuur

### Klienditehase muster

Näidis kasutab tehase mustrit sobivate klientide loomiseks:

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

### Voogedastatavad vastused

Näidis tutvustab voogedastust vastuste reaalajas genereerimiseks:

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

## Keskkonnamuutujad

### Foundry Locali konfiguratsioon

| Muutuja | Kirjeldus | Vaikimisi | Nõutav |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Locali alias või Azure'i juurutuse nimi | `qwen3-0.6b` | Ei |

### Azure OpenAI konfiguratsioon

| Muutuja | Kirjeldus | Vaikimisi | Nõutav |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI ressursi lõpp-punkt | - | Jah |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API-võti | - | Jah |
| `MODEL` | Azure'i juurutuse nimi | `your-deployment-name` | Jah |

## Täiustatud funktsioonid

### Teenuse automaattuvastus

Näidis tuvastab keskkonnamuutujate põhjal automaatselt sobiva teenuse:

1. **Azure'i režiim**: Kui `AZURE_OPENAI_ENDPOINT` ja `AZURE_OPENAI_API_KEY` on määratud
2. **Foundry Local**: Kasutatakse vaikimisi, kui Azure'i identimisteavet pole konfigureeritud

### Veakäsitlus

- Selged veateated probleemide tuvastamise hõlbustamiseks
- Selged veateated probleemide tuvastamise hõlbustamiseks
- Võrguprobleemide korral korrektne erandite käsitlemine
- Nõutavate keskkonnamuutujate valideerimine

## Jõudlusega seotud kaalutlused

### Kohaliku ja pilvelahenduse kompromissid

**Foundry Locali eelised:**
- ✅ API-kulusid pole
- ✅ Andmete privaatsus (andmed ei lahku seadmest)
- ✅ Toetatud mudelite puhul väike latentsus
- ✅ Töötab võrguühenduseta

**Azure OpenAI eelised:**
- ✅ Juurdepääs uusimatele suurtele mudelitele
- ✅ Suurem läbilaskevõime
- ✅ Kohaliku arvutusvõimsuse vajadus puudub
- ✅ Ettevõttetaseme SLA

## Tõrkeotsing

### Levinud probleemid

1. **SDK importimise viga:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure'i autentimisvead:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Mudel pole saadaval:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Tervisekontrollid

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Järgmised sammud

- **Näidis 03**: Mudelite tuvastamine ja võrdlustestimine
- **Näidis 04**: Chainliti RAG-rakenduse loomine
- **Näidis 05**: Mitme agendi orkestreerimine
- **Näidis 06**: Mudelid kui tööriistad – marsruutimine

## Viited

- [Azure OpenAI dokumentatsioon](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API elutsükkel](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Locali SDK viitedokumentatsioon](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Pythoni SDK dokumentatsioon](https://github.com/openai/openai-python)
- [Voogedastatavate lõpuleviimiste juhend](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->