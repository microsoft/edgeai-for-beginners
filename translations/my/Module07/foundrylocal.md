# Windows နှင့် Mac ပေါ်ရှိ Foundry Local

ဤလမ်းညွှန်တွင် Microsoft Foundry Local ကို Windows နှင့် Mac ပေါ်တွင် ထည့်သွင်းခြင်း၊ အသုံးပြုခြင်းနှင့် ပေါင်းစပ်အသုံးပြုခြင်းတို့ကို လမ်းညွှန်ထားသည်။ အဆင့်များနှင့် command အားလုံးကို Microsoft Learn စာရွက်စာတမ်းများနှင့် တိုက်ဆိုင်စစ်ဆေးထားသည်။

- စတင်အသုံးပြုရန်- https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- ဖွဲ့စည်းပုံ- https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI ကိုးကားလမ်းညွှန်- https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK များ ပေါင်းစပ်အသုံးပြုရန်- https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF မော်ဒယ်များကို Compile လုပ်ရန် (ကိုယ်ပိုင်မော်ဒယ် ယူဆောင်လာခြင်း (BYOM)): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI- စက်တွင်းနှင့် Cloud- https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) ထည့်သွင်းခြင်း / Windows တွင် အဆင့်မြှင့်တင်ခြင်း

- ထည့်သွင်းရန်-
```cmd
winget install Microsoft.FoundryLocal
```
- အဆင့်မြှင့်ရန်-
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- ဗားရှင်းစစ်ဆေးရန်-
```cmd
foundry --version
```
     
**ထည့်သွင်းခြင်း / Mac**

**MacOS**: 
Terminal ကိုဖွင့်ပြီး အောက်ပါ command ကို run ပါ-
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI အခြေခံများ (အမျိုးအစား သုံးမျိုး)

- မော်ဒယ်-
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- ဝန်ဆောင်မှု-
```cmd
foundry server --help
foundry server status
foundry status
```
- Cache-
```cmd
foundry cache --help
foundry cache list
```

မှတ်ချက်များ-
- ဝန်ဆောင်မှုသည် OpenAI နှင့် ကိုက်ညီသော REST API ကို ပေးသည်။ Endpoint port ကို အလိုအလျောက် သတ်မှတ်ပေးသောကြောင့် ၎င်းကို ရှာဖွေရန် `foundry server status` အသုံးပြုပါ။
- ပိုမိုလွယ်ကူစေရန် SDK များကို အသုံးပြုပါ။ ပံ့ပိုးထားသောနေရာများတွင် ၎င်းတို့က endpoint ကို အလိုအလျောက် ရှာဖွေပေးသည်။
- Windows Foundry Local v2.5.0 တွင် small-chat alias `qwen3-0.6b` သည် `qwen3-0.6b-generic-cpu:4`သို့ ဖြေရှင်းသတ်မှတ်သည်။ CLI တွင် alias ကို အသုံးပြုပြီး OpenAI နှင့် ကိုက်ညီသော request များတွင် ဖြေရှင်းသတ်မှတ်ပြီးသား variant ID ကို အသုံးပြုပါ။ Catalog entry များနှင့် အသုံးပြုနိုင်သော variant များသည် စက်၊ ဟာ့ဒ်ဝဲနှင့် catalog ရရှိနိုင်မှုအပေါ် မူတည်သည်။ ပစ်မှတ်စက်တွင် `foundry model list` ကို စစ်ဆေးပါ။
- ကို ကြည့်ပါ- [Foundry Local v2.5.0 ထုတ်ဝေမှုမှတ်တမ်း](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK အမြန်စတင်လမ်းညွှန်များ](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)နှင့် [လက်ရှိ SDK ကိုးကားလမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) စက်တွင်း Endpoint ကို ရှာဖွေခြင်း (ပြောင်းလဲနေသော Port)

ဝန်ဆောင်မှု စတင်ချိန်တိုင်း Foundry Local သည် ပြောင်းလဲနေသော port တစ်ခုကို သတ်မှတ်ပေးသည်-
```cmd
foundry server status
```
ဖော်ပြထားသော `http://localhost:<PORT>` ကို သင်၏ `base_url` အဖြစ် သတ်မှတ်ပြီး OpenAI နှင့် ကိုက်ညီသော path များနှင့်အတူ အသုံးပြုပါ (ဥပမာ- `/v1/chat/completions`).

## 4) OpenAI Python SDK ဖြင့် အမြန်စမ်းသပ်ခြင်း

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
ကိုးကားချက်များ-
- SDK ပေါင်းစပ်အသုံးပြုခြင်း- https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) ကိုယ်ပိုင်မော်ဒယ် ယူဆောင်လာခြင်း (Olive ဖြင့် Compile လုပ်ခြင်း)

Catalog တွင် မရှိသော မော်ဒယ်တစ်ခုကို လိုအပ်ပါက Olive ကို အသုံးပြုပြီး Foundry Local အတွက် ONNX သို့ compile လုပ်ပါ။

အကျဉ်းချုပ် လုပ်ငန်းစဉ် (အဆင့်များအတွက် စာရွက်စာတမ်းများကို ကြည့်ပါ):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
စာရွက်စာတမ်းများ-
- BYOM compile လုပ်ခြင်း- https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) ပြဿနာဖြေရှင်းခြင်း

- ဝန်ဆောင်မှုအခြေအနေနှင့် မှတ်တမ်းများကို စစ်ဆေးပါ-
```cmd
foundry server status
foundry status
```
- Cache ကို ရှင်းလင်းပါ သို့မဟုတ် ရွှေ့ပါ-
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- နောက်ဆုံး preview ဗားရှင်းသို့ အပ်ဒိတ်လုပ်ပါ-
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Windows Developer Experience နှင့် သက်ဆိုင်သောအကြောင်းအရာများ

- Foundry Local နှင့် Windows ML အပါအဝင် Windows စက်တွင်းနှင့် cloud AI ရွေးချယ်စရာများ-
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Local ပါဝင်သော VS Code AI Toolkit (Chat endpoint URL ကို ရယူရန် `foundry server status` ကို အသုံးပြုပါ):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[နောက်ထပ် Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->