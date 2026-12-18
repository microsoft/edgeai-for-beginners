# Session 5 နမူနာ: Multi-Agent Orchestration

ဤနမူနာသည် Foundry Local ၏ OpenAI-compatible endpoint ကို အသုံးပြုသည့် coordinator + specialists ပုံစံကို ပြသထားသည်။

## လုပ်ဆောင်ရန် (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK သည် မူလသတ်မှတ်ထားသော `qwen3-0.6b` မော်ဒယ်ကို ဒေါင်းလုဒ်လုပ်ပြီး တင်ပေးကာ၊ ရွေးချယ်နိုင်သော ၎င်း၏ HTTP ဝန်ဆောင်မှုကို စတင်သည်။

## ပြဿနာဖြေရှင်းခြင်း
- VS Code က `import specialists` တွင် ဖြေရှင်းမရဟု ဖော်ပြပါက `coordinator.py`၊ module အဖြစ် run လုပ်ပြီး interpreter သည် `Module08/.venv`:
	- လုပ်ဆောင်ရန်: `python -m samples.05.agents.coordinator`
	- Interpreter ကို ရွေးချယ်ရန်: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## ကိုးကားချက်များ
- Foundry Local (လေ့လာရန်): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents အကြောင်းအကျဉ်း: https://learn.microsoft.com/azure/ai-services/agents/overview
- Function calling နမူနာ (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->