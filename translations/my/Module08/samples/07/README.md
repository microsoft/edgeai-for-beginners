# API အဖြစ် Foundry Local အသုံးပြုခြင်း နမူနာ

ဤနမူနာသည် catalog မော်ဒယ်များကို တင်ရန်နှင့် ရွေးချယ်အသုံးပြုနိုင်သော HTTP ဝန်ဆောင်မှုကို စတင်ရန် Foundry Local v2 Python SDK ကို အသုံးပြုပြီး၊ ထို့နောက် HTTP နှင့် တိုက်ရိုက်ပေါင်းစည်းသည့် ပုံစံများကို ပြသထားသည်။

## ခြုံငုံသုံးသပ်ချက်

Microsoft ၏ တရားဝင် Foundry Local ပုံစံများကို အခြေခံ၍ ဤနမူနာတွင် အောက်ပါတို့ ပါဝင်သည်။
- FoundryLocalManager ကို အသုံးပြု၍ REST API နှင့် တိုက်ရိုက်ပေါင်းစည်းခြင်း
- စိတ်ကြိုက် HTTP client အကောင်အထည်ဖော်မှု
- မော်ဒယ်စီမံခန့်ခွဲမှုနှင့် ကျန်းမာရေးစောင့်ကြည့်ခြင်း
- Streaming နှင့် streaming မဟုတ်သော တုံ့ပြန်မှုများကို ကိုင်တွယ်ခြင်း
- ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် အသင့်ဖြစ်သော အမှားကိုင်တွယ်မှုနှင့် ထပ်မံကြိုးစားမှု ယုတ္တိဗေဒ

## ကြိုတင်လိုအပ်ချက်များ

1. **Foundry Local ထည့်သွင်းခြင်း**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python မှီခိုမှုများ**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   မျှဝေသုံး Module08 requirements နှင့်အတူ Python 3.11–3.13 ကို အသုံးပြုပါ။

## ဗိသုကာပုံစံ

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## အဓိကလုပ်ဆောင်ချက်များ

### 1. **HTTP နှင့် တိုက်ရိုက်ပေါင်းစည်းခြင်း**
- SDK မှီခိုမှုမရှိသော REST API ခေါ်ဆိုမှုများ
- စိတ်ကြိုက် အထောက်အထားစစ်ဆေးမှုနှင့် ခေါင်းစီးများ
- တောင်းဆိုမှုများအပေါ် အပြည့်အဝ ထိန်းချုပ်နိုင်ခြင်း/တုံ့ပြန်မှုကိုင်တွယ်ခြင်း

### 2. **မော်ဒယ်စီမံခန့်ခွဲမှု**
- မော်ဒယ်များကို လိုအပ်သလို တင်ခြင်းနှင့် ဖယ်ရှားခြင်း
- ကျန်းမာရေးစောင့်ကြည့်ခြင်းနှင့် အခြေအနေစစ်ဆေးမှုများ
- စွမ်းဆောင်ရည်တိုင်းတာချက်များ စုဆောင်းခြင်း

### 3. **ထုတ်လုပ်မှုပုံစံများ**
- နောက်ဆုတ်ချိန်ကို တိုးမြှင့်သည့် ထပ်မံကြိုးစားမှု ယန္တရားများ
- အမှားခံနိုင်ရည်အတွက် circuit breaker
- ပြည့်စုံသော မှတ်တမ်းတင်ခြင်းနှင့် စောင့်ကြည့်ခြင်း

### 4. **ပြောင်းလွယ်ပြင်လွယ်ရှိသော တုံ့ပြန်မှုကိုင်တွယ်ခြင်း**
- အချိန်နှင့်တစ်ပြေးညီ အက်ပ်များအတွက် streaming တုံ့ပြန်မှုများ
- ပမာဏမြင့်မားသော အခြေအနေများအတွက် အစုလိုက်လုပ်ဆောင်ခြင်း
- စိတ်ကြိုက် တုံ့ပြန်မှုခွဲခြမ်းစိတ်ဖြာခြင်းနှင့် အတည်ပြုခြင်း

## အသုံးပြုပုံ နမူနာများ

### အခြေခံ API ပေါင်းစည်းမှု
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Streaming ပေါင်းစည်းမှု
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### ကျန်းမာရေးစောင့်ကြည့်ခြင်း
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## ဖိုင်ဖွဲ့စည်းပုံ

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Microsoft Foundry Local ပေါင်းစည်းမှု

ဤနမူနာသည် Foundry Local v2.5.0 Python SDK ပုံစံကို လိုက်နာထားသည်။

1. **SDK ပေါင်းစည်းမှု**: စတင်ပြင်ဆင်ပြီး `Configuration` ကို အသုံးပြုကာ `FoundryLocalManager` တစ်ခုတည်းသော instance
2. **REST Endpoints**: သို့ တိုက်ရိုက်ခေါ်ဆိုမှုများ `/v1/chat/completions` နှင့် အခြား endpoints များ
3. **အထောက်အထားစစ်ဆေးခြင်း**: ဒေသတွင်းဝန်ဆောင်မှု API key တန်ဖိုးကို အသုံးပြုသည် `none`
4. **မော်ဒယ်စီမံခန့်ခွဲမှု**: မော်ဒယ် handle များမှတစ်ဆင့် catalog တွင် ရှာဖွေခြင်း၊ ဒေါင်းလုဒ်လုပ်ခြင်း၊ တင်ခြင်းနှင့် ဖယ်ရှားခြင်း
5. **အမှားကိုင်တွယ်ခြင်း**: Microsoft က အကြံပြုထားသော အမှားကုဒ်များနှင့် တုံ့ပြန်မှုများ

## စတင်အသုံးပြုခြင်း

1. **မှီခိုမှုများ ထည့်သွင်းခြင်း**
   ```bash
   pip install -r requirements.txt
   ```

2. **အခြေခံနမူနာကို လုပ်ဆောင်ခြင်း**
   ```bash
   python examples/basic_usage.py
   ```

3. **Streaming ကို စမ်းသုံးခြင်း**
   ```bash
   python examples/streaming.py
   ```

4. **ထုတ်လုပ်မှုပတ်ဝန်းကျင် စနစ်ထည့်သွင်းခြင်း**
   ```bash
   python examples/production.py
   ```

## ပြင်ဆင်သတ်မှတ်မှု

စိတ်ကြိုက်ပြင်ဆင်ရန် ပတ်ဝန်းကျင် ကိန်းရှင်များ။
- `FOUNDRY_MODEL`: အသုံးပြုမည့် မူလမော်ဒယ် (မူလတန်ဖိုး: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: တောင်းဆိုမှု အချိန်ကုန်ဆုံးသတ်မှတ်ချက် (စက္ကန့်) (မူလတန်ဖိုး: 30)
- `FOUNDRY_RETRIES`: ထပ်မံကြိုးစားမည့် အကြိမ်ရေ (မူလတန်ဖိုး: 3)
- `FOUNDRY_LOG_LEVEL`: မှတ်တမ်းတင်မှု အဆင့် (မူလတန်ဖိုး: "INFO")

## အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများ

1. **ချိတ်ဆက်မှု စီမံခန့်ခွဲခြင်း**: စွမ်းဆောင်ရည် ပိုကောင်းစေရန် HTTP ချိတ်ဆက်မှုများကို ပြန်လည်အသုံးပြုပါ
2. **အမှားကိုင်တွယ်ခြင်း**: နောက်ဆုတ်ချိန်ကို တိုးမြှင့်သည့် သင့်လျော်သော ထပ်မံကြိုးစားမှု ယုတ္တိဗေဒကို အကောင်အထည်ဖော်ပါ
3. **ရင်းမြစ်စောင့်ကြည့်ခြင်း**: မော်ဒယ်၏ memory အသုံးပြုမှုနှင့် စွမ်းဆောင်ရည်ကို ခြေရာခံပါ
4. **လုံခြုံရေး**: ဒေသတွင်းဝန်ဆောင်မှုများအတွက်ပင် သင့်လျော်သော အထောက်အထားစစ်ဆေးမှုကို အသုံးပြုပါ
5. **စမ်းသပ်ခြင်း**: ယူနစ်စမ်းသပ်မှုများနှင့် ပေါင်းစည်းစမ်းသပ်မှုများ နှစ်မျိုးလုံး ပါဝင်စေပါ

## ပြဿနာဖြေရှင်းခြင်း

### အဖြစ်များသော ပြဿနာများ

**ဝန်ဆောင်မှုက တုံ့ပြန်ခြင်းမရှိခြင်း**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**မော်ဒယ်တင်ရာတွင် ပြဿနာများ**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**ချိတ်ဆက်မှု အမှားများ**
- ရွေးချယ်ထားသော မော်ဒယ် alias သည် SDK catalog တွင် ရှိမရှိ စစ်ဆေးပါ
- firewall ဆက်တင်များကို စစ်ဆေးပါ
- သင့်လျော်သော အထောက်အထားစစ်ဆေးမှု ခေါင်းစီးများ ရှိကြောင်း သေချာပါစေ

## စွမ်းဆောင်ရည် ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ခြင်း

1. **ချိတ်ဆက်မှုများကို စုစည်းအသုံးပြုခြင်း**: တောင်းဆိုမှုများစွာအတွက် session အရာဝတ္ထုများကို အသုံးပြုပါ
2. **အချိန်မတူတစ်ပြိုင်နက် လုပ်ဆောင်မှုများ**: တစ်ပြိုင်နက် တောင်းဆိုမှုများအတွက် asyncio ကို အသုံးချပါ
3. **ကက်ရှ်အသုံးပြုခြင်း**: သင့်လျော်သည့်နေရာတွင် မော်ဒယ်တုံ့ပြန်မှုများကို ကက်ရှ်သိမ်းပါ
4. **စောင့်ကြည့်ခြင်း**: တုံ့ပြန်ချိန်များကို ခြေရာခံပြီး အချိန်ကုန်ဆုံးသတ်မှတ်ချက်များကို ချိန်ညှိပါ

## သင်ယူရရှိမည့် ရလဒ်များ

ဤနမူနာကို ပြီးဆုံးပြီးနောက် အောက်ပါတို့ကို နားလည်လာပါမည်။
- Foundry Local နှင့် REST API ကို တိုက်ရိုက်ပေါင်းစည်းခြင်း
- စိတ်ကြိုက် HTTP client အကောင်အထည်ဖော်မှုပုံစံများ
- ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် အသင့်ဖြစ်သော အမှားကိုင်တွယ်မှုနှင့် စောင့်ကြည့်ခြင်း
- Microsoft Foundry Local ဝန်ဆောင်မှု ဗိသုကာပုံစံ
- ဒေသတွင်း AI ဝန်ဆောင်မှုများအတွက် စွမ်းဆောင်ရည် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်သည့် နည်းစနစ်များ

## နောက်တစ်ဆင့်များ

- နမူနာ 08 ကို လေ့လာပါ: Windows 11 Chat အက်ပ်
- နမူနာ 09 ကို စမ်းသုံးပါ: Multi-Agent Orchestration
- နမူနာ 10 ကို လေ့လာပါ: Foundry Local ကို Tools အဖြစ် ပေါင်းစည်းခြင်း

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->