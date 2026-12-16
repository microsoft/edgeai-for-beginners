# Voorbeeld 02: Integratie met de OpenAI SDK

Demonstreert geavanceerde integratie met de OpenAI Python SDK, met ondersteuning voor zowel Microsoft Foundry Local als Azure OpenAI, streamingreacties en correcte foutafhandeling.

## Overzicht

Dit voorbeeld laat het volgende zien:
- Naadloos schakelen tussen Foundry Local en Azure OpenAI
- Streaming van chatvoltooiingen voor een betere gebruikerservaring
- Correct gebruik van de FoundryLocalManager SDK
- Robuuste foutafhandeling en terugvalmechanismen
- Codepatronen die klaar zijn voor productie

Het Azure-cloudpad gebruikt de GA Microsoft Foundry Models v1 API. Stel het
resource-eindpunt zonder pad in; het voorbeeld voegt `/openai/v1/` en heeft geen
vereiste `api-version` instelling nodig.

## Vereisten

- **Foundry Local**: Geïnstalleerd (de SDK laadt het geselecteerde model en kan de optionele HTTP-service starten)
- **Python**: 3.11–3.13 met de gedeelde Module08-vereisten en OpenAI SDK
- **Azure OpenAI**: Geldig eindpunt en API-sleutel (voor inferentie in de cloud)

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

3. **Een lokaal model kiezen (optioneel):** stel in `MODEL` op een catalogusalias; de standaardwaarde is `qwen3-0.6b`.

Het streamingvoorbeeld geeft een waarschuwing als het model geen zichtbare tekst retourneert of de uitvoerlimiet bereikt.
Een geslaagde HTTP-respons betekent niet altijd dat het antwoord volledig is.
Met het standaard Foundry Local Qwen3-model voegt de quickstart de gedocumenteerde
`/no_think` schakeloptie toe en gebruikt deze minimaal 512 uitvoertokens, zodat de korte demo voldoende ruimte heeft
voor zichtbare tekst. Andere providers en modelaliassen behouden hun bestaande instellingen.

## Gebruiksscenario's

### Foundry Local (Standaard)

**Optie 1: FoundryLocalManager gebruiken (Aanbevolen)**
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

## Codearchitectuur

### Clientfactorypatroon

Het voorbeeld gebruikt een factorypatroon om geschikte clients te maken:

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

### Streamingreacties

Het voorbeeld demonstreert streaming voor het genereren van reacties in realtime:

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

## Omgevingsvariabelen

### Foundry Local-configuratie

| Variabele | Beschrijving | Standaardwaarde | Vereist |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local-alias of Azure-implementatienaam | `qwen3-0.6b` | Nee |

### Azure OpenAI-configuratie

| Variabele | Beschrijving | Standaardwaarde | Vereist |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Eindpunt van de Azure OpenAI-resource | - | Ja |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API-sleutel | - | Ja |
| `MODEL` | Azure-implementatienaam | `your-deployment-name` | Ja |

## Geavanceerde functies

### Automatische servicedetectie

Het voorbeeld detecteert automatisch de juiste service op basis van omgevingsvariabelen:

1. **Azure-modus**: Als `AZURE_OPENAI_ENDPOINT` en `AZURE_OPENAI_API_KEY` zijn ingesteld
2. **Foundry Local**: Wordt standaard gebruikt als Azure-referenties niet zijn geconfigureerd

### Foutafhandeling

- Duidelijke foutmeldingen voor probleemoplossing
- Duidelijke foutmeldingen voor probleemoplossing
- Correcte afhandeling van uitzonderingen bij netwerkproblemen
- Validatie van vereiste omgevingsvariabelen

## Prestatieoverwegingen

### Afwegingen tussen lokaal en in de cloud

**Voordelen van Foundry Local:**
- ✅ Geen API-kosten
- ✅ Gegevensprivacy (er verlaten geen gegevens het apparaat)
- ✅ Lage latentie voor ondersteunde modellen
- ✅ Werkt offline

**Voordelen van Azure OpenAI:**
- ✅ Toegang tot de nieuwste grote modellen
- ✅ Hogere doorvoersnelheid
- ✅ Geen lokale rekenkracht nodig
- ✅ SLA op ondernemingsniveau

## Probleemoplossing

### Veelvoorkomende problemen

1. **SDK-importfout:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure-authenticatiefouten:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Model niet beschikbaar:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Statuscontroles

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Volgende stappen

- **Voorbeeld 03**: Modeldetectie en benchmarking
- **Voorbeeld 04**: Een Chainlit RAG-toepassing bouwen
- **Voorbeeld 05**: Orkestratie van meerdere agents
- **Voorbeeld 06**: Routering van modellen als tools

## Referenties

- [Azure OpenAI-documentatie](https://learn.microsoft.com/azure/ai-services/openai/)
- [Levenscyclus van de Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK-referentie](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Documentatie van de OpenAI Python SDK](https://github.com/openai/openai-python)
- [Handleiding voor streamingvoltooiingen](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->