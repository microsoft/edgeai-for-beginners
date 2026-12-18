# Halimbawa 02: Integrasyon ng OpenAI SDK

Ipinapakita ang advanced na integrasyon sa OpenAI Python SDK, na sumusuporta sa Microsoft Foundry Local at Azure OpenAI, kasama ang mga streaming response at wastong paghawak ng error.

## Pangkalahatang-ideya

Ipinapakita ng halimbawang ito ang:
- Walang-hirap na pagpapalit sa pagitan ng Foundry Local at Azure OpenAI
- Mga streaming chat completion para sa mas magandang karanasan ng user
- Wastong paggamit sa FoundryLocalManager SDK
- Matatag na paghawak ng error at mga mekanismo ng fallback
- Mga pattern ng code na handa para sa production

Ginagamit ng Azure cloud path ang GA Microsoft Foundry Models v1 API. Itakda ang
resource endpoint nang walang path; idinadagdag ng sample ang `/openai/v1/` at hindi nangangailangan ng
isang `api-version` setting.

## Mga Kinakailangan

- **Foundry Local**: Naka-install (ilo-load ng SDK ang napiling modelo at maaari nitong simulan ang opsyonal na HTTP service)
- **Python**: 3.11–3.13 kasama ang mga kinakailangan ng Module08 at OpenAI SDK
- **Azure OpenAI**: Wastong endpoint at API key (para sa cloud inference)

## Pag-install

1. **I-set up ang Python environment:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **I-install ang mga dependency:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Pumili ng lokal na modelo (opsyonal):** itakda ang `MODEL` sa isang alias sa catalog; ang default ay `qwen3-0.6b`.

Nagpapakita ng babala ang streaming example kapag walang nakikitang text na ibinalik ang modelo o naabot nito ang limitasyon sa
output. Hindi palaging nangangahulugan ang matagumpay na HTTP response na kumpleto na ang sagot.
Gamit ang default na Foundry Local Qwen3 model, idinadagdag ng quickstart ang dokumentadong
`/no_think` switch at gumagamit ng hindi bababa sa 512 output token upang magkaroon ng sapat na puwang ang maikling demo
para sa nakikitang text. Pinananatili ng ibang provider at alias ng modelo ang dati nilang mga setting.

## Mga Sitwasyon ng Paggamit

### Foundry Local (Default)

**Opsyon 1: Paggamit ng FoundryLocalManager (Inirerekomenda)**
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

## Arkitektura ng Code

### Pattern ng Client Factory

Gumagamit ang sample ng pattern ng factory upang lumikha ng mga naaangkop na client:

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

### Mga Streaming Response

Ipinapakita ng sample ang streaming para sa pagbuo ng mga tugon nang real time:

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

## Mga Variable ng Environment

### Configuration ng Foundry Local

| Variable | Paglalarawan | Default | Kinakailangan |
|----------|-------------|---------|----------|
| `MODEL` | Alias ng Foundry Local o pangalan ng Azure deployment | `qwen3-0.6b` | Hindi |

### Configuration ng Azure OpenAI

| Variable | Paglalarawan | Default | Kinakailangan |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Resource endpoint ng Azure OpenAI | - | Oo |
| `AZURE_OPENAI_API_KEY` | API key ng Azure OpenAI | - | Oo |
| `MODEL` | Pangalan ng Azure deployment | `your-deployment-name` | Oo |

## Mga Advanced na Feature

### Awtomatikong Pagtuklas ng Serbisyo

Awtomatikong tinutukoy ng sample ang naaangkop na serbisyo batay sa mga variable ng environment:

1. **Azure Mode**: Kung `AZURE_OPENAI_ENDPOINT` at `AZURE_OPENAI_API_KEY` ay nakatakda
2. **Foundry Local**: Ginagamit bilang default kapag hindi naka-configure ang mga kredensyal ng Azure

### Paghawak ng Error

- Malinaw na mga mensahe ng error para sa pag-troubleshoot
- Malinaw na mga mensahe ng error para sa pag-troubleshoot
- Wastong paghawak ng exception para sa mga isyu sa network
- Pagpapatunay sa mga kinakailangang variable ng environment

## Mga Pagsasaalang-alang sa Performance

### Mga Pagsasaalang-alang sa Pagpili sa Lokal o Cloud

**Mga Bentahe ng Foundry Local:**
- ✅ Walang gastos sa API
- ✅ Pagkapribado ng data (walang data na lumalabas sa device)
- ✅ Mababang latency para sa mga sinusuportahang modelo
- ✅ Gumagana offline

**Mga Bentahe ng Azure OpenAI:**
- ✅ Access sa pinakabagong malalaking modelo
- ✅ Mas mataas na throughput
- ✅ Hindi kailangan ng lokal na compute
- ✅ SLA na pang-enterprise

## Pag-troubleshoot

### Mga Karaniwang Isyu

1. **Error sa pag-import ng SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Mga error sa pagpapatotoo ng Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Hindi available ang modelo:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Mga Pagsusuri sa Kalusugan

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Mga Susunod na Hakbang

- **Halimbawa 03**: Pagtuklas at pag-benchmark ng modelo
- **Halimbawa 04**: Pagbuo ng RAG application gamit ang Chainlit
- **Halimbawa 05**: Orkestrasyon ng maraming agent
- **Halimbawa 06**: Pag-route ng mga modelo bilang mga tool

## Mga Sanggunian

- [Dokumentasyon ng Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Lifecycle ng Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Sanggunian ng Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dokumentasyon ng OpenAI Python SDK](https://github.com/openai/openai-python)
- [Gabay sa Streaming Completion](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->