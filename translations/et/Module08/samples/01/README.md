# Näidis 01: kiire vestlus OpenAI SDK kaudu

Lihtne vestlusnäide, mis demonstreerib, kuidas kasutada OpenAI SDK-d koos Microsoft Foundry Localiga kohalikuks tehisintellekti järeldamiseks.

## Ülevaade

See näide näitab, kuidas:
- kasutada Foundry Localiga OpenAI Pythoni SDK-d
- toime tulla nii Azure OpenAI kui ka kohaliku Foundry konfiguratsioonidega
- rakendada korrektset veakäsitlust ja varustrateegiaid
- kasutada teenuse haldamiseks FoundryLocalManageri

## Eeltingimused

- **Foundry Local**: Installitud ja saadaval PATH-is
- **Python**: 3.11–3.13 (jagatud Module08 nõuded)
- **Mudel**: Foundry Localis saadaolev mudelialias (vaikimisi: `qwen3-0.6b`)

## Paigaldamine

1. **Seadistage Pythoni keskkond:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Installige sõltuvused:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Valige mudel (valikuline):** määrake `MODEL` Foundry Locali kataloogi aliaseks. SDK laadib selle alla ja laadib mällu.

## Kasutamine

### Foundry Local (Vaikimisi)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Pilvepõhine lahendus kasutab üldiselt kättesaadavat Microsoft Foundry Models v1 API-t aadressil
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; kuupäevaga API versiooni määrangut pole vaja.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Koodi funktsioonid

### FoundryLocalManageri integreerimine

Näide kasutab teenuse nõuetekohaseks haldamiseks ametlikku Foundry Locali SDK-d:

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

### Veakäsitlus

Näide annab teada mudeli laadimise ja päringutega seotud vigadest. Azure OpenAI jääb kasutatavaks, kui selle lõpp-punkt ja võti on konfigureeritud.

## Keskkonnamuutujad

| Muutuja | Kirjeldus | Vaikeväärtus | Nõutav |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Locali alias või Azure'i juurutuse nimi | `qwen3-0.6b` | Ei |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI ressursi lõpp-punkt ilma `/openai/v1/` | - | Azure'i puhul |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API võti | - | Azure'i puhul |

## Tõrkeotsing

### Levinud probleemid

1. **SDK importimise viga:** installige fikseeritud Module08 nõuded.

2. **Ühendusest keelduti:**
   - Veenduge, et valitud kataloogialias on saadaval ja kohalik käituskeskkond on installitud.

3. **Mudelit ei leitud:**
   - Loetlege saadaolevad mudelid: `foundry model ls`
   - Kontrollige aliast käsuga `manager.catalog.list_models()` ja proovige allalaadimist uuesti.

### Kontrollimine

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Viited

- [Foundry Locali dokumentatsioon](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Pythoni SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHubis](https://github.com/microsoft/Foundry-Local)
- [OpenAI-ga ühilduva API viited](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->