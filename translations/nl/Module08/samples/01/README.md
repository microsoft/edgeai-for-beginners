# Voorbeeld 01: Snel chatten met de OpenAI SDK

Een eenvoudig chatvoorbeeld dat laat zien hoe je de OpenAI SDK met Microsoft Foundry Local gebruikt voor lokale AI-inferentie.

## Overzicht

Dit voorbeeld laat zien hoe je:
- De OpenAI Python SDK met Foundry Local gebruikt
- Zowel Azure OpenAI- als lokale Foundry-configuraties afhandelt
- Correcte foutafhandeling en terugvalstrategieën implementeert
- FoundryLocalManager gebruikt voor servicebeheer

## Vereisten

- **Foundry Local**: Geïnstalleerd en beschikbaar via PATH
- **Python**: 3.11–3.13 (gedeelde vereisten van Module08)
- **Model**: Een modelalias die beschikbaar is in Foundry Local (standaard: `qwen3-0.6b`)

## Installatie

1. **De Python-omgeving instellen:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Afhankelijkheden installeren:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Een model kiezen (optioneel):** instellen `MODEL` op een catalogusalias van Foundry Local. De SDK downloadt en laadt het model.

## Gebruik

### Foundry Local (Standaard)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Het cloudpad gebruikt de algemeen beschikbare Microsoft Foundry Models v1-API op
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; een instelling voor een gedateerde API-versie is niet nodig.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Codefuncties

### Integratie met FoundryLocalManager

Het voorbeeld gebruikt de officiële Foundry Local SDK voor correct servicebeheer:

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

### Foutafhandeling

Het voorbeeld meldt fouten bij het laden van modellen en aanvragen. Azure OpenAI blijft beschikbaar wanneer het eindpunt en de sleutel zijn geconfigureerd.

## Omgevingsvariabelen

| Variabele | Beschrijving | Standaard | Vereist |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local-alias of Azure-implementatienaam | `qwen3-0.6b` | Nee |
| `AZURE_OPENAI_ENDPOINT` | Eindpunt van Azure OpenAI-resource, zonder `/openai/v1/` | - | Voor Azure |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API-sleutel | - | Voor Azure |

## Probleemoplossing

### Veelvoorkomende problemen

1. **SDK-importfout:** Installeer de vastgepinde Module08-vereisten.

2. **Verbinding geweigerd:**
   - Controleer of de geselecteerde catalogusalias beschikbaar is en de lokale runtime is geïnstalleerd.

3. **Model niet gevonden:**
   - Beschikbare modellen weergeven: `foundry model ls`
   - Controleer de alias met `manager.catalog.list_models()` en probeer de download opnieuw.

### Verificatie

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Verwijzingen

- [Foundry Local-documentatie](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local op GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-compatibele API-referentie](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->