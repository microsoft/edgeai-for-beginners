# မော်ဂျူး 08: Microsoft Foundry Local ကို လက်တွေ့အသုံးပြုခြင်း - Developer Toolkit အပြည့်အစုံ

## ခြုံငုံသုံးသပ်ချက်

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) သည် Edge AI ဖွံ့ဖြိုးတိုးတက်မှု၏ မျိုးဆက်သစ်ကို ကိုယ်စားပြုပြီး Azure AI Foundry နှင့် ချောမွေ့စွာ ပေါင်းစည်းထားမှုကို ထိန်းသိမ်းရင်း AI အက်ပ်လီကေးရှင်းများကို စက်တွင်းတွင် တည်ဆောက်၊ ဖြန့်ချိ၊ အတိုင်းအတာချဲ့ထွင်နိုင်ရန် developer များအား အစွမ်းထက်သော ကိရိယာများ ပံ့ပိုးပေးသည်။ ဤမော်ဂျူးတွင် တပ်ဆင်ခြင်းမှ အဆင့်မြင့် agent ဖွံ့ဖြိုးတိုးတက်မှုအထိ Foundry Local အကြောင်း အပြည့်အစုံ ပါဝင်သည်။

**အဓိကနည်းပညာများ:**
- Microsoft Foundry Local CLI နှင့် SDK
- Azure AI Foundry ပေါင်းစည်းမှု
- စက်ပေါ်တွင် model inference လုပ်ဆောင်ခြင်း
- စက်တွင်း model caching နှင့် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း
- Agent အခြေပြု ဖွဲ့စည်းပုံများ

## သင်ယူမှုရည်မှန်းချက်များ

ဤမော်ဂျူးကို ပြီးမြောက်ပြီးနောက် သင်သည်-

- **Foundry Local ကို ကျွမ်းကျင်စွာ အသုံးပြုနိုင်ခြင်း**: Windows 11 ဖွံ့ဖြိုးရေးအတွက် တပ်ဆင်ခြင်း၊ ပြင်ဆင်သတ်မှတ်ခြင်းနှင့် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း
- **မတူညီသော Model များကို ဖြန့်ချိခြင်း**: CLI command များဖြင့် phi, qwen, deepseek နှင့် GPT model များကို စက်တွင်းတွင် လုပ်ဆောင်ခြင်း
- **ထုတ်လုပ်မှုအဆင့်ဖြေရှင်းချက်များ တည်ဆောက်ခြင်း**: အဆင့်မြင့် prompt engineering နှင့် data ပေါင်းစည်းမှုကို အသုံးပြု၍ AI အက်ပ်လီကေးရှင်းများ ဖန်တီးခြင်း
- **Open-source ဂေဟစနစ်ကို အသုံးချခြင်း**: Hugging Face model များနှင့် အသိုင်းအဝိုင်း၏ ပံ့ပိုးမှုများကို ပေါင်းစည်းခြင်း
- **AI Agent များ ဖွံ့ဖြိုးတိုးတက်စေခြင်း**: Grounding နှင့် orchestration စွမ်းရည်များပါသော ဉာဏ်ရည်မြင့် agent များ တည်ဆောက်ခြင်း
- **လုပ်ငန်းသုံးပုံစံများ အကောင်အထည်ဖော်ခြင်း**: ထုတ်လုပ်မှုတွင် ဖြန့်ချိရန် မော်ဂျူလာပုံစံနှင့် အတိုင်းအတာချဲ့နိုင်သော AI ဖြေရှင်းချက်များ ဖန်တီးခြင်း

## သင်ခန်းစာအစီအစဉ်

### [၁: Foundry Local စတင်အသုံးပြုခြင်း](./01.FoundryLocalSetup.md)
**အဓိကထားလေ့လာမည့်အရာ**: တပ်ဆင်ခြင်း၊ CLI ပြင်ဆင်သတ်မှတ်ခြင်း၊ model ဖြန့်ချိခြင်းနှင့် hardware အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း

**အဓိကအကြောင်းအရာများ**: တပ်ဆင်မှုအပြည့်အစုံ • CLI command များ • Model caching • Hardware အရှိန်မြှင့်ခြင်း • Model များစွာ ဖြန့်ချိခြင်း

**နမူနာ**: [REST Chat အမြန်စတင်လမ်းညွှန်](./samples/01/README.md) • [OpenAI SDK ပေါင်းစည်းမှု](./samples/02/README.md) • [Model ရှာဖွေခြင်းနှင့် စွမ်းဆောင်ရည်တိုင်းတာခြင်း](./samples/03/README.md)

**ကြာချိန်**: ၂-၃ နာရီ | **အဆင့်**: အစပြုသူ

---

### [၂: Azure AI Foundry ဖြင့် AI ဖြေရှင်းချက်များ တည်ဆောက်ခြင်း](./02.AzureAIFoundryIntegration.md)
**အဓိကထားလေ့လာမည့်အရာ**: အဆင့်မြင့် prompt engineering၊ data ပေါင်းစည်းမှုနှင့် cloud ချိတ်ဆက်မှု

**အဓိကအကြောင်းအရာများ**: Prompt engineering • Data ပေါင်းစည်းမှု • Azure လုပ်ငန်းစဉ်များ • စွမ်းဆောင်ရည်အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း • စောင့်ကြည့်ခြင်း

**နမူနာ**: [Chainlit RAG အက်ပ်လီကေးရှင်း](./samples/04/README.md)

**ကြာချိန်**: ၂-၃ နာရီ | **အဆင့်**: အလယ်အလတ်

---

### [၃: Open-source Models Foundry Local](./03.OpenSourceModels.md)
**အဓိကထားလေ့လာမည့်အရာ**: Hugging Face ပေါင်းစည်းမှု၊ BYOM နည်းဗျူဟာများနှင့် အသိုင်းအဝိုင်း model များ

**အဓိကအကြောင်းအရာများ**: HuggingFace ပေါင်းစည်းမှု • ကိုယ်ပိုင် model ယူဆောင်လာခြင်း • Model Mondays မှ အမြင်များ • အသိုင်းအဝိုင်း၏ ပံ့ပိုးမှုများ • Model ရွေးချယ်ခြင်း

**နမူနာ**: [Agent များစွာကို Orchestration ပြုလုပ်ခြင်း](./samples/05/README.md)

**ကြာချိန်**: ၂-၃ နာရီ | **အဆင့်**: အလယ်အလတ်

---

### [၄: ခေတ်မီဆန်းသစ်သော Model များကို လေ့လာခြင်း](./04.CuttingEdgeModels.md)
**အဓိကထားလေ့လာမည့်အရာ**: LLM နှင့် SLM နှိုင်းယှဉ်ခြင်း၊ EdgeAI အကောင်အထည်ဖော်ခြင်းနှင့် အဆင့်မြင့် demo များ

**အဓိကအကြောင်းအရာများ**: Model နှိုင်းယှဉ်ခြင်း • Edge နှင့် cloud inference • Phi + ONNX Runtime • Chainlit RAG အက်ပ် • WebGPU အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း

**နမူနာ**: [Models-as-Tools Router](./samples/06/README.md)

**ကြာချိန်**: ၃-၄ နာရီ | **အဆင့်**: အဆင့်မြင့်

---

### [၅: AI စွမ်းအားသုံး Agent များကို လျင်မြန်စွာ တည်ဆောက်ခြင်း](./05.AIPoweredAgents.md)
**အဓိကထားလေ့လာမည့်အရာ**: Agent ဖွဲ့စည်းပုံများ၊ system prompt များ၊ grounding နှင့် orchestration

**အဓိကအကြောင်းအရာများ**: Agent ဒီဇိုင်းပုံစံများ • System prompt engineering • Grounding နည်းစနစ်များ • Agent အများအပြားပါသော စနစ်များ • ထုတ်လုပ်မှုတွင် ဖြန့်ချိခြင်း

**နမူနာ**: [Agent များစွာကို Orchestration ပြုလုပ်ခြင်း](./samples/05/README.md) • [အဆင့်မြင့် Agent များစွာပါဝင်သော စနစ်](./samples/09/README.md)

**ကြာချိန်**: ၃-၄ နာရီ | **အဆင့်**: အဆင့်မြင့်

---

### [၆: Foundry Local - Model များကို Tool အဖြစ် အသုံးပြုခြင်း](./06.ModelsAsTools.md)
**အဓိကထားလေ့လာမည့်အရာ**: မော်ဂျူလာ AI ဖြေရှင်းချက်များ၊ လုပ်ငန်းသုံးအတိုင်းအတာချဲ့ထွင်ခြင်းနှင့် ထုတ်လုပ်မှုသုံးပုံစံများ

**အဓိကအကြောင်းအရာများ**: Model များကို tool အဖြစ် အသုံးပြုခြင်း • စက်ပေါ်တွင် ဖြန့်ချိခြင်း • SDK/API ပေါင်းစည်းမှု • လုပ်ငန်းသုံး ဖွဲ့စည်းပုံများ • အတိုင်းအတာချဲ့ထွင်ရေး နည်းဗျူဟာများ

**နမူနာ**: [Models-as-Tools Router](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

**ကြာချိန်**: ၃-၄ နာရီ | **အဆင့်**: ကျွမ်းကျင်သူ

---

### [၇: API ကို တိုက်ရိုက်ပေါင်းစည်းသည့် ပုံစံများ](./samples/07/README.md)
**အဓိကထားလေ့လာမည့်အရာ**: ထိန်းချုပ်နိုင်မှု အများဆုံးရရှိရန် SDK မလိုအပ်ဘဲ REST API ကို တိုက်ရိုက်ပေါင်းစည်းခြင်း

**အဓိကအကြောင်းအရာများ**: HTTP client အကောင်အထည်ဖော်ခြင်း • စိတ်ကြိုက် authentication • Model ကျန်းမာရေး စောင့်ကြည့်ခြင်း • Streaming တုံ့ပြန်မှုများ • ထုတ်လုပ်မှုအဆင့် အမှားကိုင်တွယ်ခြင်း

**နမူနာ**: [API Client တိုက်ရိုက်အသုံးပြုခြင်း](./samples/07/README.md)

**ကြာချိန်**: ၂-၃ နာရီ | **အဆင့်**: အလယ်အလတ်

---

### [၈: Windows 11 Native Chat အက်ပ်လီကေးရှင်း](./samples/08/README.md)
**အဓိကထားလေ့လာမည့်အရာ**: Foundry Local ပေါင်းစည်းထားသော ခေတ်မီ native chat အက်ပ်လီကေးရှင်းများ တည်ဆောက်ခြင်း

**အဓိကအကြောင်းအရာများ**: Electron ဖွံ့ဖြိုးရေး • Fluent Design System • Windows Native ပေါင်းစည်းမှု • အချိန်နှင့်တစ်ပြေးညီ streaming • Chat interface ဒီဇိုင်း

**နမူနာ**: [Windows 11 Chat အက်ပ်လီကေးရှင်း](./samples/08/README.md)

**ကြာချိန်**: ၃-၄ နာရီ | **အဆင့်**: အဆင့်မြင့်

---

### [၉: အဆင့်မြင့် Agent များစွာ Orchestration ပြုလုပ်ခြင်း](./samples/09/README.md)
**အဓိကထားလေ့လာမည့်အရာ**: အဆင့်မြင့် agent ညှိနှိုင်းဆောင်ရွက်မှု၊ အထူးပြုလုပ်ငန်းများ ခွဲဝေပေးခြင်းနှင့် ပူးပေါင်းလုပ်ဆောင်သော AI လုပ်ငန်းစဉ်များ

**အဓိကအကြောင်းအရာများ**: ဉာဏ်ရည်မြင့် agent ညှိနှိုင်းဆောင်ရွက်မှု • Function calling ပုံစံများ • Agent အချင်းချင်း ဆက်သွယ်မှု • Workflow orchestration • အရည်အသွေးအာမခံရေး ယန္တရားများ

**နမူနာ**: [အဆင့်မြင့် Agent များစွာပါဝင်သော စနစ်](./samples/09/README.md)

**ကြာချိန်**: ၄-၅ နာရီ | **အဆင့်**: ကျွမ်းကျင်သူ

---

### [၁၀: Foundry Local ကို Tools Framework အဖြစ် အသုံးပြုခြင်း](./samples/10/README.md)
**အဓိကထားလေ့လာမည့်အရာ**: ရှိပြီးသား အက်ပ်လီကေးရှင်းများနှင့် framework များတွင် Foundry Local ကို ပေါင်းစည်းရန် tool ကို ဦးစားပေးသော ဖွဲ့စည်းပုံ

**အဓိကအကြောင်းအရာများ**: LangChain ပေါင်းစည်းမှု • Semantic Kernel function များ • REST API framework များ • CLI tool များ • Jupyter ပေါင်းစည်းမှု • ထုတ်လုပ်မှုတွင် ဖြန့်ချိရေးပုံစံများ

**နမူနာ**: [Foundry Tools Framework](./samples/10/README.md)

**ကြာချိန်**: ၄-၅ နာရီ | **အဆင့်**: ကျွမ်းကျင်သူ

## ကြိုတင်လိုအပ်ချက်များ

Foundry Local သည် ပုံမှန်အားဖြင့် ပြောင်းလဲနိုင်သော port တစ်ခုကို သတ်မှတ်ပေးသည်။ v2
SDK ကို အသုံးပြုသော Python နမူနာများသည် ရွေးချယ်နိုင်သည့် HTTP service ကို စတင်ပြီး ၎င်း၏ URL ကို `manager.urls`မှ ဖတ်ယူသည်။ ပြင်ပ
client များသည် `foundry server status`.

### တွင် ပြထားသော port ကို လိုအပ်နိုင်သည်။
- **စနစ်လိုအပ်ချက်များ**: လည်ပတ်မှုစနစ် (Windows 11)
- **မှတ်ဉာဏ်**: 16GB RAM (ပိုကြီးသော model များအတွက် 32GB ကို အကြံပြုသည်)
- **သိုလှောင်မှု**: Model caching အတွက် နေရာလွတ် 50GB
- **ဟာ့ဒ်ဝဲ**: NPU ပါဝင်သော စက်ကို အကြံပြုသည် (Copilot+ PC)၊ GPU ကို ရွေးချယ်နိုင်သည်
- **ကွန်ရက်**: Model များကို ပထမဆုံးအကြိမ် ဒေါင်းလုဒ်လုပ်ရန် မြန်နှုန်းမြင့် အင်တာနက်

### ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်
- AI Toolkit extension ပါသော Visual Studio Code
- Python 3.11–3.13 နှင့် pip (မျှဝေသုံး Module08 လိုအပ်ချက်များနှင့် ကိုက်ညီသည်)
- ဗားရှင်းထိန်းချုပ်မှုအတွက် Git
- PowerShell သို့မဟုတ် Command Prompt
- Azure CLI (Cloud ပေါင်းစည်းမှုအတွက် ရွေးချယ်နိုင်သည်)

### ကြိုတင်သိရှိထားရန် လိုအပ်သောအချက်များ
- AI အကြောင်း အခြေခံနားလည်မှု/ML သဘောတရားများ
- Command line ကို အသုံးပြုနိုင်မှု
- Python ပရိုဂရမ်ရေးသားခြင်း အခြေခံများ
- REST API သဘောတရားများ
- Prompting နှင့် model inference အကြောင်း အခြေခံဗဟုသုတ

## မော်ဂျူးအချိန်ဇယား

**အပိုင်းအားလုံး၏ ခန့်မှန်းစုစုပေါင်း**: အပိုင်းဆယ်ခု၏ ခန့်မှန်းချိန်အားလုံးကို ပေါင်းလျှင် ၂၈-၃၈ နာရီ ဖြစ်သည်။ အပိုင်းအချို့တွင် နမူနာတူများကို ပြန်လည်အသုံးပြုထားသောကြောင့် ဤပေါင်းလဒ်သည် မတူညီသော နမူနာတစ်ခုစီကို တစ်ကြိမ်ပြီးမြောက်ရန် လိုအပ်သောအချိန်ကို မဆိုလိုပါ။

| သင်ခန်းစာ | အဓိကအာရုံစိုက်ရာ | နမူနာများ | အချိန် | ရှုပ်ထွေးမှု |
|---------|------------|---------|------|------------|
|  1 | တပ်ဆင်ခြင်းနှင့် အခြေခံများ | 01, 02, 03 | ၂-၃ နာရီ | အစပြုသူ |
|  2 | AI ဖြေရှင်းချက်များ | 04 | ၂-၃ နာရီ | အလယ်အလတ် |
|  3 | Open Source | 05 | ၂-၃ နာရီ | အလယ်အလတ် |
|  4 | အဆင့်မြင့် Model များ | 06 | ၃-၄ နာရီ | အဆင့်မြင့် |
|  5 | AI Agent များ | 05, 09 | ၃-၄ နာရီ | အဆင့်မြင့် |
|  6 | လုပ်ငန်းသုံး Tool များ | 06, 10 | ၃-၄ နာရီ | ကျွမ်းကျင်သူ |
|  7 | API ကို တိုက်ရိုက်ပေါင်းစည်းခြင်း | 07 | ၂-၃ နာရီ | အလယ်အလတ် |
|  8 | Windows 11 Chat အက်ပ် | 08 | ၃-၄ နာရီ | အဆင့်မြင့် |
|  9 | အဆင့်မြင့် Agent များစွာ | 09 | ၄-၅ နာရီ | ကျွမ်းကျင်သူ |
| 10 | Tools Framework | 10 | ၄-၅ နာရီ | ကျွမ်းကျင်သူ |

## အဓိကအရင်းအမြစ်များ

**တရားဝင်စာရွက်စာတမ်းများ:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - မူရင်းကုဒ်နှင့် တရားဝင်နမူနာများ
- [Azure AI Foundry စာရွက်စာတမ်းများ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - တပ်ဆင်မှုနှင့် အသုံးပြုမှု လမ်းညွှန်အပြည့်အစုံ
- [Model Mondays အစီအစဉ်](https://aka.ms/model-mondays) - အပတ်စဉ် model မိတ်ဆက်ချက်များနှင့် သင်ခန်းစာများ

**အသိုင်းအဝိုင်းနှင့် ပံ့ပိုးကူညီမှု:**
- [Foundry Local ဆွေးနွေးမှုများ](https://github.com/microsoft/Foundry-Local/discussions) - အသိုင်းအဝိုင်း မေးဖြေကဏ္ဍနှင့် လုပ်ဆောင်ချက်တောင်းဆိုမှုများ
- [Microsoft AI Developer အသိုင်းအဝိုင်း](https://techcommunity.microsoft.com/category/artificialintelligence) - နောက်ဆုံးရသတင်းများနှင့် အကောင်းဆုံးကျင့်ထုံးများ

## သင်ယူမှုရလဒ်များ

ဤမော်ဂျူးကို ပြီးမြောက်သောအခါ အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်-

### နည်းပညာဆိုင်ရာ ကျွမ်းကျင်မှု
- **ဖြန့်ချိပြီး စီမံခန့်ခွဲခြင်း**: ဖွံ့ဖြိုးရေးနှင့် ထုတ်လုပ်မှုပတ်ဝန်းကျင်များတွင် Foundry Local ကို တပ်ဆင်ခြင်း
- **Model များ ပေါင်းစည်းခြင်း**: Microsoft၊ Hugging Face နှင့် အသိုင်းအဝိုင်းရင်းမြစ်များမှ မတူညီသော model မိသားစုများနှင့် ချောမွေ့စွာ လုပ်ဆောင်ခြင်း
- **အက်ပ်လီကေးရှင်းများ တည်ဆောက်ခြင်း**: အဆင့်မြင့်လုပ်ဆောင်ချက်များနှင့် အကောင်းဆုံးပြင်ဆင်မှုများပါသော ထုတ်လုပ်မှုအဆင့် AI အက်ပ်လီကေးရှင်းများ ဖန်တီးခြင်း
- **Agent များ ဖွံ့ဖြိုးတိုးတက်စေခြင်း**: Grounding၊ reasoning နှင့် tool ပေါင်းစည်းမှုပါဝင်သော အဆင့်မြင့် AI agent များ အကောင်အထည်ဖော်ခြင်း

### မဟာဗျူဟာဆိုင်ရာ နားလည်မှု
- **ဖွဲ့စည်းပုံဆိုင်ရာ ဆုံးဖြတ်ချက်များ**: စက်တွင်းဖြန့်ချိမှုနှင့် cloud ဖြန့်ချိမှုအကြား သင့်လျော်သော ရွေးချယ်မှုများ ပြုလုပ်ခြင်း
- **စွမ်းဆောင်ရည် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း**: ဟာ့ဒ်ဝဲဖွဲ့စည်းပုံအမျိုးမျိုးတွင် inference စွမ်းဆောင်ရည်ကို အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း
- **လုပ်ငန်းသုံး အတိုင်းအတာချဲ့ထွင်ခြင်း**: စက်တွင်း prototype များမှ လုပ်ငန်းသုံးဖြန့်ချိမှုအထိ အတိုင်းအတာချဲ့နိုင်သော အက်ပ်လီကေးရှင်းများ ဒီဇိုင်းရေးဆွဲခြင်း
- **ကိုယ်ရေးလုံခြုံမှုနှင့် လုံခြုံရေး**: စက်တွင်း inference ဖြင့် ကိုယ်ရေးလုံခြုံမှုကို ကာကွယ်သော AI ဖြေရှင်းချက်များ အကောင်အထည်ဖော်ခြင်း

### ဆန်းသစ်တီထွင်နိုင်စွမ်းများ
- **လျင်မြန်စွာ ပုံစံငယ်တည်ဆောက်ခြင်း**: နမူနာပုံစံ ၁၀ မျိုးလုံးကို အသုံးပြု၍ AI အက်ပ်လီကေးရှင်း အယူအဆများကို လျင်မြန်စွာ တည်ဆောက်စမ်းသပ်ခြင်း
- **အသိုင်းအဝိုင်းနှင့် ပေါင်းစည်းခြင်း**: Open-source model များကို အသုံးချပြီး ဂေဟစနစ်တွင် ပါဝင်ပံ့ပိုးခြင်း
- **အဆင့်မြင့်ပုံစံများ**: RAG၊ agent များနှင့် tool ပေါင်းစည်းမှုအပါအဝင် ခေတ်မီဆန်းသစ်သော AI ပုံစံများ အကောင်အထည်ဖော်ခြင်း
- **Framework များကို ကျွမ်းကျင်ခြင်း**: LangChain၊ Semantic Kernel၊ Chainlit နှင့် Electron တို့ကို ကျွမ်းကျင်အဆင့် ပေါင်းစည်းအသုံးပြုခြင်း
- **ထုတ်လုပ်မှုတွင် ဖြန့်ချိခြင်း**: စက်တွင်း prototype များမှ လုပ်ငန်းသုံးစနစ်များအထိ အတိုင်းအတာချဲ့နိုင်သော AI ဖြေရှင်းချက်များ ဖြန့်ချိခြင်း
- **အနာဂတ်အတွက် အဆင်သင့်ဖြစ်သော ဖွံ့ဖြိုးရေး**: ပေါ်ထွက်လာမည့် AI နည်းပညာများနှင့် ပုံစံများအတွက် အဆင်သင့်ဖြစ်သော အက်ပ်လီကေးရှင်းများ တည်ဆောက်ခြင်း

## စတင်အသုံးပြုခြင်း

1. **ပတ်ဝန်းကျင် ပြင်ဆင်သတ်မှတ်ခြင်း**: အကြံပြုထားသော ဟာ့ဒ်ဝဲပါသည့် Windows 11 ဖြစ်ကြောင်း သေချာပါစေ (ကြိုတင်လိုအပ်ချက်များကို ကြည့်ပါ)
2. **Foundry Local တပ်ဆင်ခြင်း**: တပ်ဆင်ခြင်းနှင့် ပြင်ဆင်သတ်မှတ်ခြင်းအပြည့်အစုံအတွက် သင်ခန်းစာ 1 ကို လိုက်နာပါ
3. **နမူနာ 01 ကို လုပ်ဆောင်ပါ**: ပြင်ဆင်သတ်မှတ်မှု မှန်ကန်ကြောင်း စစ်ဆေးရန် အခြေခံ REST API ပေါင်းစည်းမှုဖြင့် စတင်ပါ
4. **နမူနာများကို အစဉ်လိုက် လေ့လာပါ**: ပြည့်စုံစွာ ကျွမ်းကျင်ရန် နမူနာ 01-10 ကို ပြီးမြောက်ပါ

## အောင်မြင်မှုတိုင်းတာချက်များ

ပြည့်စုံသော နမူနာ ၁၀ ခုလုံးတွင် သင့်တိုးတက်မှုကို ခြေရာခံပါ-

### အခြေခံအဆင့် (နမူနာ 01-03)
- [ ] Foundry Local ကို အောင်မြင်စွာ တပ်ဆင်ပြီး ပြင်ဆင်သတ်မှတ်ပါ
- [ ] REST API ပေါင်းစည်းမှုကို ပြီးမြောက်ပါ (နမူနာ 01)
- [ ] OpenAI SDK နှင့် ကိုက်ညီမှုကို အကောင်အထည်ဖော်ပါ (နမူနာ 02)
- [ ] Model များကို ရှာဖွေပြီး စွမ်းဆောင်ရည်တိုင်းတာပါ (နမူနာ 03)

### အက်ပ်လီကေးရှင်းအဆင့် (နမူနာ 04-06)
- [ ] မတူညီသော model မိသားစု အနည်းဆုံး ၄ မျိုးကို ဖြန့်ချိပြီး လုပ်ဆောင်ပါ
- [ ] အလုပ်လုပ်နိုင်သော RAG chat အက်ပ်လီကေးရှင်းတစ်ခု တည်ဆောက်ပါ (နမူနာ 04)
- [ ] Agent များစွာကို orchestration ပြုလုပ်သည့် စနစ်တစ်ခု ဖန်တီးပါ (နမူနာ 05)
- [ ] ဉာဏ်ရည်မြင့် model routing ကို အကောင်အထည်ဖော်ပါ (နမူနာ 06)

### အဆင့်မြင့် ပေါင်းစည်းမှုအဆင့် (နမူနာ 07-10)
- [ ] ထုတ်လုပ်မှုအဆင့် API client တစ်ခု တည်ဆောက်ပါ (နမူနာ 07)
- [ ] Windows 11 native chat အက်ပ်လီကေးရှင်းတစ်ခု ဖန်တီးပါ (နမူနာ 08)
- [ ] အဆင့်မြင့် agent များစွာပါဝင်သော စနစ်ကို အကောင်အထည်ဖော်ပါ (နမူနာ 09)
- [ ] ပြည့်စုံသော tools framework တစ်ခု ဖန်တီးပါ (နမူနာ 10)

### ကျွမ်းကျင်မှုညွှန်းကိန်းများ
- [ ] နမူနာ ၁၀ ခုလုံးကို အမှားမရှိဘဲ အောင်မြင်စွာ လုပ်ဆောင်ပါ
- [ ] သီးခြားအသုံးပြုမှုအခြေအနေများအတွက် နမူနာ အနည်းဆုံး ၃ ခုကို စိတ်ကြိုက်ပြင်ဆင်ပါ
- [ ] နမူနာ ၂ ခု သို့မဟုတ် ထို့ထက်ပိုသော နမူနာများကို ထုတ်လုပ်မှုနှင့် ဆင်တူသည့် ပတ်ဝန်းကျင်တွင် ဖြန့်ချိပါ
- [ ] နမူနာကုဒ်တွင် တိုးတက်ကောင်းမွန်မှုများ သို့မဟုတ် တိုးချဲ့မှုများ ပံ့ပိုးပါ
- [ ] Foundry Local ပုံစံများကို ကိုယ်ပိုင်/ပရော်ဖက်ရှင်နယ် ပရောဂျက်များတွင် ပေါင်းစည်းပါ

## အမြန်စတင်လမ်းညွှန် - နမူနာ ၁၀ ခုလုံး

### ပတ်ဝန်းကျင် ပြင်ဆင်သတ်မှတ်ခြင်း (နမူနာအားလုံးအတွက် လိုအပ်သည်)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### အခြေခံအုတ်မြစ် နမူနာများ (01-06)

**နမူနာ 01: REST Chat အမြန်စတင်လမ်းညွှန်**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**နမူနာ 02: OpenAI SDK ပေါင်းစည်းမှု**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**နမူနာ 03: Model ရှာဖွေခြင်းနှင့် စွမ်းဆောင်ရည်တိုင်းတာခြင်း**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**နမူနာ 04: Chainlit RAG အက်ပ်လီကေးရှင်း**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**နမူနာ 05: Agent များစွာကို Orchestration ပြုလုပ်ခြင်း**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**နမူနာ 06: Models-as-Tools Router**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### အဆင့်မြင့် ပေါင်းစည်းမှု နမူနာများ (07-10)

**နမူနာ 07: API Client တိုက်ရိုက်အသုံးပြုခြင်း**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**နမူနာ 08: Windows 11 Chat အက်ပ်လီကေးရှင်း**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**နမူနာ 09: အဆင့်မြင့် Agent များစွာပါဝင်သော စနစ်**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**နမူနာ 10: Foundry Tools Framework**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### အဖြစ်များသော ပြဿနာများကို ဖြေရှင်းခြင်း

**Foundry Local ချိတ်ဆက်မှု အမှားများ**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**မော်ဒယ် တင်သွင်းခြင်းဆိုင်ရာ ပြဿနာများ**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**မှီခိုမှုဆိုင်ရာ ပြဿနာများ**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## အကျဉ်းချုပ်

ဤမော်ဂျူးသည် Microsoft ၏ လုပ်ငန်းသုံးအဆင့် ကိရိယာများကို ပွင့်လင်းရင်းမြစ် ဂေဟစနစ်၏ လွတ်လပ်ပြောင်းလွယ်မှုနှင့် ဆန်းသစ်တီထွင်မှုတို့ဖြင့် ပေါင်းစပ်ထားကာ ခေတ်မီဆန်းသစ်သော edge AI ဖွံ့ဖြိုးတိုးတက်မှုကို ကိုယ်စားပြုသည်။ ပြည့်စုံသော နမူနာ 10 ခုလုံးမှတစ်ဆင့် Foundry Local ကို ကျွမ်းကျင်ပိုင်နိုင်လာပါက AI အက်ပ်လီကေးရှင်း ဖွံ့ဖြိုးတိုးတက်မှု၏ ရှေ့တန်းတွင် ရပ်တည်နိုင်မည်ဖြစ်သည်။

**ပြည့်စုံသော သင်ယူမှုလမ်းကြောင်း:**
- **အခြေခံ** (နမူနာ 01-03)- API ပေါင်းစည်းမှုနှင့် မော်ဒယ်စီမံခန့်ခွဲမှု
- **အက်ပ်လီကေးရှင်းများ** (နမူနာ 04-06)- RAG၊ agent များနှင့် ဉာဏ်ရည်ထက်မြက်သော လမ်းကြောင်းသတ်မှတ်ခြင်း 
- **အဆင့်မြင့်** (နမူနာ 07-10)- ထုတ်လုပ်မှုဆိုင်ရာ framework များနှင့် လုပ်ငန်းသုံး ပေါင်းစည်းမှု

Azure OpenAI ပေါင်းစည်းအသုံးပြုမှုအတွက် (အစီအစဉ် ၂)၊ လိုအပ်သော ပတ်ဝန်းကျင်ပြောင်းလဲကိန်းများနှင့် API ဗားရှင်းဆက်တင်များအတွက် သက်ဆိုင်ရာ နမူနာ README ဖိုင်များကို ကြည့်ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->