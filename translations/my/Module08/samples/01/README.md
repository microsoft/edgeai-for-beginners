# နမူနာ 01: OpenAI SDK ဖြင့် အမြန်ချက်တင်

ပြည်တွင်း AI အနုမာနတွက်ချက်မှုအတွက် Microsoft Foundry Local နှင့် OpenAI SDK ကို အသုံးပြုနည်းကို ပြသသည့် ရိုးရှင်းသော ချက်တင်နမူနာ။

## ခြုံငုံသုံးသပ်ချက်

ဤနမူနာတွင် အောက်ပါတို့ကို ပြသထားသည်-
- Foundry Local နှင့် OpenAI Python SDK ကို အသုံးပြုခြင်း
- Azure OpenAI နှင့် ပြည်တွင်း Foundry ဖွဲ့စည်းမှုများ နှစ်မျိုးစလုံးကို ကိုင်တွယ်ခြင်း
- သင့်လျော်သော အမှားကိုင်တွယ်မှုနှင့် အစားထိုးအသုံးပြုမှု ဗျူဟာများကို အကောင်အထည်ဖော်ခြင်း
- ဝန်ဆောင်မှုစီမံခန့်ခွဲမှုအတွက် FoundryLocalManager ကို အသုံးပြုခြင်း

## လိုအပ်ချက်များ

- **Foundry Local**: ထည့်သွင်းထားပြီး PATH တွင် အသုံးပြုနိုင်ရမည်
- **Python**: 3.11–3.13 (မျှဝေထားသော Module08 လိုအပ်ချက်များ)
- **မော်ဒယ်**: Foundry Local တွင် ရရှိနိုင်သော မော်ဒယ်အမည်ပွား (မူလတန်ဖိုး: `qwen3-0.6b`)

## တပ်ဆင်ခြင်း

1. **Python ပတ်ဝန်းကျင်ကို ပြင်ဆင်သတ်မှတ်ပါ:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **လိုအပ်သော ပက်ကေ့ဂျ်များကို ထည့်သွင်းပါ:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **မော်ဒယ်တစ်ခုကို ရွေးပါ (ရွေးချယ်နိုင်သည်):** သတ်မှတ်ပါ `MODEL` Foundry Local ကတ်တလောက်ရှိ အမည်ပွားတစ်ခုအဖြစ်။ SDK က ၎င်းကို ဒေါင်းလုဒ်လုပ်ပြီး တင်ပေးပါမည်။

## အသုံးပြုပုံ

### Foundry Local (မူလ)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

ကလောက်ဒ်မှတစ်ဆင့် အသုံးပြုသည့် လမ်းကြောင်းတွင် ယေဘုယျရရှိနိုင်သော Microsoft Foundry Models v1 API ကို အသုံးပြုထားသည်။
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; ရက်စွဲပါ API ဗားရှင်းဆက်တင်ကို သတ်မှတ်ရန် မလိုအပ်ပါ။

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## ကုဒ်၏ အင်္ဂါရပ်များ

### FoundryLocalManager နှင့် ပေါင်းစည်းအသုံးပြုခြင်း

သင့်လျော်သော ဝန်ဆောင်မှုစီမံခန့်ခွဲမှုအတွက် ဤနမူနာသည် တရားဝင် Foundry Local SDK ကို အသုံးပြုထားသည်-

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

### အမှားကိုင်တွယ်ခြင်း

ဤနမူနာသည် မော်ဒယ်တင်သည့်အခါနှင့် တောင်းဆိုချက်ပို့သည့်အခါ ဖြစ်ပေါ်သော အမှားများကို ဖော်ပြပေးသည်။ Azure OpenAI ကို ၎င်း၏ endpoint နှင့် key ကို သတ်မှတ်ထားပါက ဆက်လက်အသုံးပြုနိုင်သည်။

## ပတ်ဝန်းကျင် ကိန်းရှင်များ

| ကိန်းရှင် | ဖော်ပြချက် | မူလတန်ဖိုး | လိုအပ်သည် |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local အမည်ပွား သို့မဟုတ် Azure deployment အမည် | `qwen3-0.6b` | မဟုတ်ပါ |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI ရင်းမြစ် endpoint၊ မပါဘဲ `/openai/v1/` | - | Azure အတွက် |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | - | Azure အတွက် |

## ပြဿနာဖြေရှင်းခြင်း

### အဖြစ်များသော ပြဿနာများ

1. **SDK ကို တင်သွင်းရာတွင် အမှားဖြစ်ခြင်း:** သတ်မှတ်ထားသော Module08 လိုအပ်ချက်များကို ထည့်သွင်းပါ။

2. **ချိတ်ဆက်မှုကို ငြင်းပယ်ခံရခြင်း:**
   - ရွေးချယ်ထားသော ကတ်တလောက်အမည်ပွားကို အသုံးပြုနိုင်ကြောင်းနှင့် ပြည်တွင်း runtime ကို ထည့်သွင်းထားကြောင်း အတည်ပြုပါ။

3. **မော်ဒယ်ကို ရှာမတွေ့ခြင်း:**
   - ရရှိနိုင်သော မော်ဒယ်များကို စာရင်းပြုစုပါ- `foundry model ls`
   - အမည်ပွားကို စစ်ဆေးရန် `manager.catalog.list_models()` ပြီးနောက် ဒေါင်းလုဒ်ကို ထပ်မံကြိုးစားပါ။

### အတည်ပြုခြင်း

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## ကိုးကားချက်များ

- [Foundry Local စာရွက်စာတမ်းများ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI နှင့် ကိုက်ညီသော API ကိုးကားချက်](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->