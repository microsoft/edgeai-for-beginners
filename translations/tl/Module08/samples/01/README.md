# Halimbawa 01: Mabilisang Chat gamit ang OpenAI SDK

Isang simpleng halimbawa ng chat na nagpapakita kung paano gamitin ang OpenAI SDK kasama ng Microsoft Foundry Local para sa lokal na AI inference.

## Pangkalahatang-ideya

Ipinapakita ng halimbawang ito kung paano:
- Gamitin ang OpenAI Python SDK kasama ng Foundry Local
- Pamahalaan ang parehong configuration ng Azure OpenAI at lokal na Foundry
- Magpatupad ng wastong paghawak ng error at mga diskarte sa fallback
- Gamitin ang FoundryLocalManager para sa pamamahala ng serbisyo

## Mga Kinakailangan

- **Foundry Local**: Naka-install at available sa PATH
- **Python**: 3.11–3.13 (mga shared na requirement ng Module08)
- **Modelo**: Isang alias ng modelo na available sa Foundry Local (default: `qwen3-0.6b`)

## Pag-install

1. **I-set up ang kapaligiran ng Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **I-install ang mga dependency:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Pumili ng modelo (opsyonal):** itakda `MODEL` sa isang alias ng catalog ng Foundry Local. Dina-download at nilo-load ito ng SDK.

## Paggamit

### Foundry Local (Default)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Ginagamit ng cloud path ang API ng Microsoft Foundry Models v1 na karaniwang available sa
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; hindi kailangan ang nakatakdang bersyon ng API na may petsa.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Mga Tampok ng Code

### Integrasyon ng FoundryLocalManager

Ginagamit ng halimbawa ang opisyal na SDK ng Foundry Local para sa wastong pamamahala ng serbisyo:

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

### Paghawak ng Error

Nag-uulat ang halimbawa ng mga error sa pag-load ng modelo at sa kahilingan. Mananatiling available ang Azure OpenAI kapag na-configure ang endpoint at key nito.

## Mga Variable ng Kapaligiran

| Variable | Paglalarawan | Default | Kinakailangan |
|----------|-------------|---------|----------|
| `MODEL` | Alias ng Foundry Local o pangalan ng deployment sa Azure | `qwen3-0.6b` | Hindi |
| `AZURE_OPENAI_ENDPOINT` | Endpoint ng resource ng Azure OpenAI, nang walang `/openai/v1/` | - | Para sa Azure |
| `AZURE_OPENAI_API_KEY` | API key ng Azure OpenAI | - | Para sa Azure |

## Pag-troubleshoot

### Mga Karaniwang Isyu

1. **Error sa pag-import ng SDK:** i-install ang mga naka-pin na requirement ng Module08.

2. **Tinanggihan ang koneksyon:**
   - Tiyaking available ang napiling alias ng catalog at naka-install ang lokal na runtime.

3. **Hindi nahanap ang modelo:**
   - Ilista ang mga available na modelo: `foundry model ls`
   - Tingnan ang alias gamit ang `manager.catalog.list_models()` at subukang muli ang pag-download.

### Pag-verify

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Mga Sanggunian

- [Dokumentasyon ng Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub ng Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Sanggunian ng API na Compatible sa OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->