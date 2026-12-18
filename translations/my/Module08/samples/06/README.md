# Session 6 နမူနာ: ကိရိယာများအဖြစ် မော်ဒယ်များ

ဤနမူနာတွင် အသုံးပြုသူ၏ prompt ကိုအခြေခံ၍ မော်ဒယ်တစ်ခုကို ရွေးချယ်ပြီး Foundry Local ၏ OpenAI နှင့် ကိုက်ညီသော endpoint ကို ခေါ်ဆိုသည့် အနည်းဆုံး router + tool registry ကို အကောင်အထည်ဖော်ထားသည်။

## ဖိုင်များ
- `router.py`: ရိုးရှင်းသော registry နှင့် heuristic routing၊ endpoint ရှာဖွေခြင်း + ကျန်းမာရေးစစ်ဆေးခြင်း။

## လုပ်ဆောင်ရန် (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## မှတ်စုများ
- router သည် သတ်မှတ်ထားသော catalog မော်ဒယ်တစ်ခုစီကို တင်၍ ၎င်း၏ variant ID ကို ရှာဖွေသတ်မှတ်ကာ ရွေးချယ်နိုင်သော SDK web service ကို စတင်ပြီး ထို ID များကို အသုံးပြု၍ တောင်းဆိုမှုများကို လမ်းကြောင်းပို့သည်။
- ပတ်ဝန်းကျင် variable များမှတစ်ဆင့် ပြင်ဆင်သတ်မှတ်ရန်:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## ကိုးကားချက်များ
- Foundry Local (လေ့လာရန်): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- inference SDK များနှင့် ပေါင်းစည်းရန်: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->