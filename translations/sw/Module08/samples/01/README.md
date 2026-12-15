# Mfano 01: Gumzo la Haraka kupitia OpenAI SDK

Mfano rahisi wa gumzo unaoonyesha jinsi ya kutumia OpenAI SDK pamoja na Microsoft Foundry Local kwa ajili ya uendeshaji wa AI kwenye kifaa cha ndani.

## Muhtasari

Mfano huu unaonyesha jinsi ya:
- Kutumia OpenAI Python SDK pamoja na Foundry Local
- Kushughulikia usanidi wa Azure OpenAI na Foundry ya ndani
- Kutumia ushughulikiaji sahihi wa hitilafu na mikakati ya kutumia mbadala
- Kutumia FoundryLocalManager kwa ajili ya usimamizi wa huduma

## Mahitaji ya Awali

- **Foundry Local**: Imesakinishwa na inapatikana kwenye PATH
- **Python**: 3.11–3.13 (mahitaji ya pamoja ya Module08)
- **Modeli**: Lakabu ya modeli inayopatikana katika Foundry Local (chaguomsingi: `qwen3-0.6b`)

## Usakinishaji

1. **Sanidi mazingira ya Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Sakinisha vitegemezi:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Chagua modeli (si lazima):** weka `MODEL` kuwa lakabu ya katalogi ya Foundry Local. SDK huipakua na kuipakia.

## Matumizi

### Foundry Local (Chaguomsingi)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Njia ya wingu hutumia API ya Microsoft Foundry Models v1 inayopatikana kwa ujumla kwenye
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; mpangilio wa toleo la API lenye tarehe hauhitajiki.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Vipengele vya Msimbo

### Muunganisho wa FoundryLocalManager

Mfano huu hutumia SDK rasmi ya Foundry Local kwa usimamizi sahihi wa huduma:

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

### Ushughulikiaji wa Hitilafu

Mfano huu huripoti hitilafu za kupakia modeli na za maombi. Azure OpenAI bado inapatikana endpoint yake na ufunguo wake vikiwa vimesanidiwa.

## Vigeu vya Mazingira

| Kigeu | Maelezo | Chaguomsingi | Kinahitajika |
|----------|-------------|---------|----------|
| `MODEL` | Lakabu ya Foundry Local au jina la deployment ya Azure | `qwen3-0.6b` | Hapana |
| `AZURE_OPENAI_ENDPOINT` | Endpoint ya rasilimali ya Azure OpenAI, bila `/openai/v1/` | - | Kwa Azure |
| `AZURE_OPENAI_API_KEY` | Ufunguo wa API ya Azure OpenAI | - | Kwa Azure |

## Utatuzi wa Matatizo

### Matatizo ya Kawaida

1. **Hitilafu ya kuleta SDK:** sakinisha mahitaji ya Module08 yaliyowekwa matoleo mahususi.

2. **Muunganisho umekataliwa:**
   - Thibitisha kuwa lakabu ya katalogi iliyochaguliwa inapatikana na runtime ya ndani imesakinishwa.

3. **Modeli haijapatikana:**
   - Orodhesha modeli zinazopatikana: `foundry model ls`
   - Angalia lakabu kwa kutumia `manager.catalog.list_models()` kisha jaribu kupakua tena.

### Uthibitishaji

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Marejeleo

- [Nyaraka za Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub ya Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Marejeleo ya API inayooana na OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->