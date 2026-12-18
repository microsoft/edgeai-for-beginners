# နမူနာ 02: OpenAI SDK ပေါင်းစည်းအသုံးပြုခြင်း

OpenAI Python SDK နှင့် အဆင့်မြင့်ပေါင်းစည်းအသုံးပြုပုံကို ပြသထားပြီး၊ Microsoft Foundry Local နှင့် Azure OpenAI နှစ်မျိုးလုံးကို streaming တုံ့ပြန်မှုများနှင့် သင့်လျော်သော အမှားကိုင်တွယ်မှုတို့ဖြင့် ပံ့ပိုးပေးသည်။

## ခြုံငုံသုံးသပ်ချက်

ဤနမူနာတွင် အောက်ပါတို့ကို ပြသထားသည်-
- Foundry Local နှင့် Azure OpenAI အကြား ချောမွေ့စွာ ပြောင်းလဲအသုံးပြုနိုင်ခြင်း
- အသုံးပြုသူအတွေ့အကြုံ ပိုမိုကောင်းမွန်စေရန် streaming chat completion များ
- FoundryLocalManager SDK ကို သင့်လျော်စွာ အသုံးပြုခြင်း
- ခိုင်မာသော အမှားကိုင်တွယ်မှုနှင့် အစားထိုးလုပ်ဆောင်မှု ယန္တရားများ
- ထုတ်လုပ်ရေးပတ်ဝန်းကျင်တွင် အသုံးပြုရန် အသင့်ဖြစ်သော ကုဒ်ပုံစံများ

Azure cloud လမ်းကြောင်းသည် GA အဆင့်ရှိ Microsoft Foundry Models v1 API ကို အသုံးပြုသည်။ အောက်ပါတို့ကို သတ်မှတ်ပါ
path မပါသော resource endpoint ကို၊ နမူနာက ထပ်ဖြည့်ပေးသည် `/openai/v1/` နှင့် မ
လိုအပ်ပါ `api-version` ဆက်တင်။

## ကြိုတင်လိုအပ်ချက်များ

- **Foundry Local**: ထည့်သွင်းပြီးဖြစ်ရမည် (SDK သည် ရွေးချယ်ထားသော မော်ဒယ်ကို ဖွင့်ပြီး ရွေးချယ်နိုင်သော HTTP ဝန်ဆောင်မှုကို စတင်နိုင်ရန်)
- **Python**: မျှဝေထားသော Module08 လိုအပ်ချက်များနှင့် OpenAI SDK တို့ဖြင့် 3.11–3.13
- **Azure OpenAI**: မှန်ကန်သော endpoint နှင့် API key (cloud inference အတွက်)

## တပ်ဆင်ခြင်း

1. **Python ပတ်ဝန်းကျင်ကို ပြင်ဆင်ပါ:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **လိုအပ်သော dependency များကို ထည့်သွင်းပါ:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **ဒေသတွင်းမော်ဒယ်တစ်ခုကို ရွေးပါ (ရွေးချယ်နိုင်သည်):** သတ်မှတ်ပါ `MODEL` catalog alias တစ်ခုအဖြစ်၊ မူရင်းတန်ဖိုးမှာ `qwen3-0.6b`.

မော်ဒယ်က မြင်ရသောစာသား မပြန်ပေးသည့်အခါ သို့မဟုတ် ၎င်း၏
output ကန့်သတ်ချက်သို့ ရောက်သည့်အခါ streaming နမူနာက သတိပေးသည်။ HTTP အောင်မြင်မှုတုံ့ပြန်ချက်သည် အဖြေ ပြည့်စုံကြောင်း အမြဲမဆိုလိုပါ။
မူရင်း Foundry Local Qwen3 မော်ဒယ်ကို အသုံးပြုသည့်အခါ quickstart သည် မှတ်တမ်းတင်ထားသော
`/no_think` switch ကို ထည့်သွင်းပြီး အတိုချုံးသရုပ်ပြမှုတွင် မြင်ရသောစာသားအတွက် နေရာရှိစေရန် output token အနည်းဆုံး 512 ခုကို အသုံးပြုသည်
အခြား provider များနှင့် မော်ဒယ် alias များသည် ၎င်းတို့၏ ရှိပြီးသားဆက်တင်များကို ဆက်လက်အသုံးပြုသည်။

## အသုံးပြုမှုအခြေအနေများ

### Foundry Local (မူရင်း)

**ရွေးချယ်မှု 1: FoundryLocalManager ကို အသုံးပြုခြင်း (အကြံပြုထားသည်)**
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

## ကုဒ်ဖွဲ့စည်းပုံ

### Client Factory ပုံစံ

သင့်လျော်သော client များကို ဖန်တီးရန် နမူနာတွင် factory ပုံစံကို အသုံးပြုထားသည်-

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

### Streaming တုံ့ပြန်မှုများ

အချိန်နှင့်တစ်ပြေးညီ တုံ့ပြန်မှုများ ဖန်တီးပုံကို ပြသရန် နမူနာတွင် streaming ကို အသုံးပြုထားသည်-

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

## ပတ်ဝန်းကျင် ကိန်းရှင်များ

### Foundry Local ဖွဲ့စည်းပုံ

| ကိန်းရှင် | ဖော်ပြချက် | မူရင်းတန်ဖိုး | လိုအပ်သည် |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local alias သို့မဟုတ် Azure deployment အမည် | `qwen3-0.6b` | မလိုအပ်ပါ |

### Azure OpenAI ဖွဲ့စည်းပုံ

| ကိန်းရှင် | ဖော်ပြချက် | မူရင်းတန်ဖိုး | လိုအပ်သည် |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI resource endpoint | - | လိုအပ်သည် |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | - | လိုအပ်သည် |
| `MODEL` | Azure deployment အမည် | `your-deployment-name` | လိုအပ်သည် |

## အဆင့်မြင့် လုပ်ဆောင်ချက်များ

### ဝန်ဆောင်မှုကို အလိုအလျောက် ရှာဖွေခြင်း

နမူနာသည် ပတ်ဝန်းကျင်ကိန်းရှင်များအပေါ် အခြေခံ၍ သင့်လျော်သော ဝန်ဆောင်မှုကို အလိုအလျောက် သိရှိသည်-

1. **Azure မုဒ်**: အကယ်၍ `AZURE_OPENAI_ENDPOINT` နှင့် `AZURE_OPENAI_API_KEY` သတ်မှတ်ထားပါက
2. **Foundry Local**: Azure အထောက်အထားအချက်အလက်များကို မပြင်ဆင်ထားသည့်အခါ မူရင်းအတိုင်း အသုံးပြုသည်

### အမှားကိုင်တွယ်မှု

- ပြဿနာဖြေရှင်းရန် ရှင်းလင်းသော အမှားစာများ
- ပြဿနာဖြေရှင်းရန် ရှင်းလင်းသော အမှားစာများ
- ကွန်ရက်ပြဿနာများအတွက် သင့်လျော်သော exception ကိုင်တွယ်မှု
- လိုအပ်သော ပတ်ဝန်းကျင်ကိန်းရှင်များကို စစ်ဆေးအတည်ပြုခြင်း

## စွမ်းဆောင်ရည်ဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ

### ဒေသတွင်းနှင့် cloud အသုံးပြုမှုအကြား အပေးအယူများ

**Foundry Local ၏ အားသာချက်များ:**
- ✅ API ကုန်ကျစရိတ် မရှိခြင်း
- ✅ ဒေတာလုံခြုံရေး (စက်ပစ္စည်းမှ ဒေတာ မထွက်သွားခြင်း)
- ✅ ပံ့ပိုးထားသော မော်ဒယ်များအတွက် latency နည်းခြင်း
- ✅ အင်တာနက်မရှိဘဲ အလုပ်လုပ်ခြင်း

**Azure OpenAI ၏ အားသာချက်များ:**
- ✅ နောက်ဆုံးပေါ် မော်ဒယ်ကြီးများကို အသုံးပြုနိုင်ခြင်း
- ✅ ပိုမိုမြင့်မားသော throughput
- ✅ ဒေသတွင်း ကွန်ပျူတာစွမ်းအား မလိုအပ်ခြင်း
- ✅ လုပ်ငန်းသုံးအဆင့် SLA

## ပြဿနာဖြေရှင်းခြင်း

### အဖြစ်များသော ပြဿနာများ

1. **SDK ကို import လုပ်ရာတွင် အမှား:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure အထောက်အထားစိစစ်မှု အမှားများ:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **မော်ဒယ်ကို မရရှိနိုင်ခြင်း:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### ကျန်းမာရေးစစ်ဆေးမှုများ

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## နောက်တစ်ဆင့်များ

- **နမူနာ 03**: မော်ဒယ်ရှာဖွေခြင်းနှင့် စွမ်းဆောင်ရည်တိုင်းတာခြင်း
- **နမူနာ 04**: Chainlit RAG အက်ပ်တစ်ခု တည်ဆောက်ခြင်း
- **နမူနာ 05**: အေးဂျင့်များစွာကို စီမံညှိနှိုင်းခြင်း
- **နမူနာ 06**: Models-as-tools လမ်းကြောင်းသတ်မှတ်ခြင်း

## ကိုးကားချက်များ

- [Azure OpenAI စာရွက်စာတမ်းများ](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API ၏ သက်တမ်းစက်ဝန်း](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK ကိုးကားချက်](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK စာရွက်စာတမ်းများ](https://github.com/openai/openai-python)
- [Streaming completion လမ်းညွှန်](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->