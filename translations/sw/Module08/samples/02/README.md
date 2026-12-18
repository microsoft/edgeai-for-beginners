# Sampuli 02: Ujumuishaji wa OpenAI SDK

Inaonyesha ujumuishaji wa hali ya juu na OpenAI Python SDK, ikisaidia Microsoft Foundry Local na Azure OpenAI pamoja na majibu ya utiririshaji na ushughulikiaji sahihi wa hitilafu.

## Muhtasari

Sampuli hii inaonyesha:
- Kubadilisha kwa urahisi kati ya Foundry Local na Azure OpenAI
- Kukamilisha mazungumzo kwa utiririshaji kwa matumizi bora ya mtumiaji
- Matumizi sahihi ya FoundryLocalManager SDK
- Ushughulikiaji thabiti wa hitilafu na mbinu za kurejea
- Miundo ya msimbo iliyo tayari kwa matumizi ya uzalishaji

Njia ya wingu ya Azure hutumia API ya GA Microsoft Foundry Models v1. Weka
endpoint ya rasilimali bila njia; sampuli huongeza `/openai/v1/` na haihitaji
mpangilio wa `api-version` mpangilio.

## Mahitaji ya Awali

- **Foundry Local**: Imesakinishwa (SDK hupakia modeli iliyochaguliwa na inaweza kuanzisha huduma ya hiari ya HTTP)
- **Python**: 3.11–3.13 pamoja na mahitaji ya pamoja ya Module08 na OpenAI SDK
- **Azure OpenAI**: Endpoint halali na ufunguo wa API (kwa uelekezaji wa hitimisho kwenye wingu)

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

3. **Chagua modeli ya ndani (hiari):** weka `MODEL` kwa jina la utani la katalogi; chaguo-msingi ni `qwen3-0.6b`.

Mfano wa utiririshaji hutoa onyo modeli isiporejesha maandishi yanayoonekana au ikifikia kikomo chake cha
matokeo. Jibu la HTTP la mafanikio halimaanishi kila wakati kuwa jibu limekamilika.
Kwa modeli chaguomsingi ya Foundry Local Qwen3, mwongozo wa kuanza haraka huongeza
`/no_think` swichi iliyoainishwa kwenye nyaraka na hutumia angalau tokeni 512 za matokeo ili onyesho fupi liwe na nafasi
ya maandishi yanayoonekana. Watoa huduma wengine na majina ya utani ya modeli huhifadhi mipangilio yao iliyopo.

## Matukio ya Matumizi

### Foundry Local (Chaguomsingi)

**Chaguo la 1: Kutumia FoundryLocalManager (Inapendekezwa)**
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

## Muundo wa Msimbo

### Muundo wa Kiwanda cha Mteja

Sampuli hutumia muundo wa kiwanda kuunda wateja wanaofaa:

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

### Majibu ya Utiririshaji

Sampuli inaonyesha utiririshaji kwa ajili ya uzalishaji wa majibu kwa wakati halisi:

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

## Vigezo vya Mazingira

### Usanidi wa Foundry Local

| Kigezo | Maelezo | Chaguomsingi | Kinahitajika |
|----------|-------------|---------|----------|
| `MODEL` | Jina la utani la Foundry Local au jina la deployment la Azure | `qwen3-0.6b` | Hapana |

### Usanidi wa Azure OpenAI

| Kigezo | Maelezo | Chaguomsingi | Kinahitajika |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Endpoint ya rasilimali ya Azure OpenAI | - | Ndiyo |
| `AZURE_OPENAI_API_KEY` | Ufunguo wa API wa Azure OpenAI | - | Ndiyo |
| `MODEL` | Jina la deployment la Azure | `your-deployment-name` | Ndiyo |

## Vipengele vya Hali ya Juu

### Ugunduzi wa Huduma Kiotomatiki

Sampuli hutambua kiotomatiki huduma inayofaa kulingana na vigezo vya mazingira:

1. **Hali ya Azure**: Ikiwa `AZURE_OPENAI_ENDPOINT` na `AZURE_OPENAI_API_KEY` zimewekwa
2. **Foundry Local**: Hutumika kwa chaguomsingi wakati vitambulisho vya Azure havijasanidiwa

### Ushughulikiaji wa Hitilafu

- Ujumbe wa hitilafu ulio wazi kwa utatuzi
- Ujumbe wa hitilafu ulio wazi kwa utatuzi
- Ushughulikiaji sahihi wa vighairi kwa matatizo ya mtandao
- Uthibitishaji wa vigezo vya mazingira vinavyohitajika

## Mambo ya Kuzingatia Kuhusu Utendaji

### Ulinganisho wa Ndani na Wingu

**Faida za Foundry Local:**
- ✅ Hakuna gharama za API
- ✅ Faragha ya data (hakuna data inayotoka kwenye kifaa)
- ✅ Muda mfupi wa kusubiri kwa modeli zinazotumika
- ✅ Hufanya kazi bila mtandao

**Faida za Azure OpenAI:**
- ✅ Ufikiaji wa modeli kubwa za hivi karibuni
- ✅ Uwezo mkubwa zaidi wa kushughulikia maombi
- ✅ Hakuna mahitaji ya kompyuta ya ndani
- ✅ SLA ya kiwango cha biashara

## Utatuzi wa Matatizo

### Matatizo ya Kawaida

1. **Hitilafu ya uingizaji wa SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Hitilafu za uthibitishaji wa Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Modeli haipatikani:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Ukaguzi wa Hali

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Hatua Zinazofuata

- **Sampuli 03**: Ugunduzi wa modeli na upimaji wa utendaji
- **Sampuli 04**: Kuunda programu ya RAG ya Chainlit
- **Sampuli 05**: Upangaji wa mawakala wengi
- **Sampuli 06**: Uelekezaji wa modeli kama zana

## Marejeleo

- [Hati za Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Mzunguko wa maisha wa API ya Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Marejeleo ya Foundry Local SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Hati za OpenAI Python SDK](https://github.com/openai/openai-python)
- [Mwongozo wa Kukamilisha kwa Utiririshaji](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->