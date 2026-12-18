# Session 1: Foundry Local ကို စတင်အသုံးပြုခြင်း

## အကျဉ်းချုပ်

Microsoft Foundry Local ကို အသုံးပြု၍ သင်၏ ပထမဆုံး AI မော်ဒယ်များကို ထည့်သွင်းခြင်း၊ ပြင်ဆင်သတ်မှတ်ခြင်းနှင့် လုပ်ဆောင်ခြင်းတို့ကို လေ့လာပါ။ ဤလက်တွေ့သင်ခန်းစာတွင် Phi-4၊ Qwen နှင့် DeepSeek ကဲ့သို့သော မော်ဒယ်များဖြင့် ပထမဆုံး ချတ်အက်ပ်ကို တည်ဆောက်သည်အထိ၊ ထည့်သွင်းခြင်းမှစ၍ စက်တွင်း inference ကို အဆင့်ဆင့် မိတ်ဆက်ပေးပါသည်။

**ထုတ်ကုန်ဖြန့်ချိမှု အခြေအနေ:** Foundry Local သည် GA ထုတ်ကုန်ဖြစ်သော်လည်း လက်ရှိ Python SDK
ပက်ကေ့ချ်ကို PyPI တွင် Alpha အဖြစ် အမျိုးအစားသတ်မှတ်ထားပြီး CLI မှာ Preview အဆင့်ဖြစ်သည်။ ဤအလုပ်ရုံဆွေးနွေးပွဲ
တွင် နမူနာများအတွက် လက်ရှိ SDK ပက်ကေ့ချ်ကို အသုံးပြုထားသည်။ ထိုအင်တာဖေ့စ်များကို ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် အသုံးမပြုမီ [ပက်ကေ့ချ်အခြေအနေ](https://pypi.org/project/foundry-local-sdk/)
နှင့် [CLI ၏ အသက်တာစက်ဝန်း](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
ကို စစ်ဆေးပါ။

## သင်ယူမှု ရည်မှန်းချက်များ

ဤအစီအစဉ်ပြီးဆုံးသည့်အခါ သင်သည်-

- **ထည့်သွင်းခြင်းနှင့် ပြင်ဆင်သတ်မှတ်ခြင်း**: မှန်ကန်စွာ ထည့်သွင်းထားကြောင်း အတည်ပြုခြင်းနှင့်အတူ Foundry Local ကို စနစ်ထည့်သွင်းပါ
- **CLI လုပ်ဆောင်ချက်များကို ကျွမ်းကျင်စွာ အသုံးပြုခြင်း**: မော်ဒယ်များကို စီမံခန့်ခွဲခြင်းနှင့် ဖြန့်ချိခြင်းအတွက် Foundry Local CLI ကို အသုံးပြုပါ
- **ပထမဆုံး မော်ဒယ်ကို လုပ်ဆောင်ခြင်း**: စက်တွင်း AI မော်ဒယ်တစ်ခုကို အောင်မြင်စွာ ဖြန့်ချိပြီး အပြန်အလှန် အသုံးပြုပါ
- **ချတ်အက်ပ်တစ်ခု တည်ဆောက်ခြင်း**: Foundry Local Python SDK ကို အသုံးပြု၍ အခြေခံချတ်အက်ပ်တစ်ခု ဖန်တီးပါ
- **စက်တွင်း AI ကို နားလည်ခြင်း**: စက်တွင်း inference နှင့် မော်ဒယ်စီမံခန့်ခွဲမှု၏ အခြေခံများကို နားလည်ပါ

## ကြိုတင်လိုအပ်ချက်များ

### စနစ်လိုအပ်ချက်များ

- **Windows**: Windows 11 (22H2 သို့မဟုတ် နောက်ပိုင်း) သို့မဟုတ် **macOS**: macOS 11+ (အကန့်အသတ်ဖြင့် ပံ့ပိုးထားသည်)
- **RAM**: အနည်းဆုံး 8GB၊ 16GB+ အကြံပြုသည်
- **သိုလှောင်မှု**: မော်ဒယ်များအတွက် နေရာလွတ် 10GB+
- **Python**: 3.11 သို့မဟုတ် နောက်ပိုင်း ထည့်သွင်းထားရမည်
- **စီမံခန့်ခွဲသူ ဝင်ရောက်ခွင့်**: ထည့်သွင်းရန် စီမံခန့်ခွဲသူ အခွင့်အရေးများ လိုအပ်သည်

### ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်

- Python extension ပါသော Visual Studio Code (အကြံပြုသည်)
- ကွန်မန်းလိုင်း အသုံးပြုခွင့် (Windows တွင် PowerShell၊ macOS တွင် Terminal)
- repository များကို clone လုပ်ရန် Git (ရွေးချယ်နိုင်သည်)

## အလုပ်ရုံဆွေးနွေးပွဲ အစီအစဉ် (မိနစ် 30)

### အဆင့် 1: Foundry Local ကို ထည့်သွင်းခြင်း (5 မိနစ်)

#### Windows တွင် ထည့်သွင်းခြင်း

Windows ပက်ကေ့ချ်မန်နေဂျာကို အသုံးပြု၍ Foundry Local ကို ထည့်သွင်းပါ-

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

အခြားနည်းလမ်း- တိုက်ရိုက်ဒေါင်းလုဒ်လုပ်ရန် [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS တွင် ထည့်သွင်းခြင်း (အကန့်အသတ်ဖြင့် ပံ့ပိုးထားသည်)

> [!NOTE]
> macOS ပံ့ပိုးမှုသည် လက်ရှိတွင် preview အဆင့်ဖြစ်သည်။ နောက်ဆုံးရနိုင်မှုကို တရားဝင်စာရွက်စာတမ်းတွင် စစ်ဆေးပါ။

ရရှိနိုင်ပါက Homebrew ကို အသုံးပြု၍ ထည့်သွင်းပါ-

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS အသုံးပြုသူများအတွက် အခြားနည်းလမ်း:**
- Windows 11 VM ကို အသုံးပြုပါ (Parallels/UTM) နှင့် Windows အဆင့်များကို လိုက်နာပါ
- ရရှိပါက container မှတစ်ဆင့် လုပ်ဆောင်ပြီး ပြင်ဆင်သတ်မှတ်ပါ `FOUNDRY_LOCAL_ENDPOINT`

### အဆင့် 2: ထည့်သွင်းမှုကို အတည်ပြုခြင်း (3 မိနစ်)

ထည့်သွင်းပြီးနောက် သင့် terminal ကို ပြန်စတင်ကာ Foundry Local အလုပ်လုပ်နေကြောင်း အတည်ပြုပါ-

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

မျှော်မှန်းထားသည့် output တွင် ဗားရှင်းအချက်အလက်နှင့် ရရှိနိုင်သော ကွန်မန်းများကို ပြသရမည်။

### အဆင့် 3: Python ပတ်ဝန်းကျင်ကို စနစ်ထည့်သွင်းခြင်း (5 မိနစ်)

ဤအလုပ်ရုံဆွေးနွေးပွဲအတွက် သီးသန့် Python ပတ်ဝန်းကျင်တစ်ခု ဖန်တီးပါ-

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### အဆင့် 4: ပထမဆုံး မော်ဒယ်ကို လုပ်ဆောင်ခြင်း (7 မိနစ်)

ယခု ပထမဆုံး AI မော်ဒယ်ကို စက်တွင်းတွင် လုပ်ဆောင်ကြည့်ကြပါစို့!

#### Phi-4 Mini ဖြင့် စတင်ပါ (ပထမဆုံး အသုံးပြုရန် အကြံပြုထားသော မော်ဒယ်)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> ဤကွန်မန်းသည် မော်ဒယ်ကို ဒေါင်းလုဒ်လုပ်ပြီး (ပထမအကြိမ်) Foundry Local ဝန်ဆောင်မှုကို အလိုအလျောက် စတင်ပေးမည်။

#### လက်ရှိ လုပ်ဆောင်နေသည်များကို စစ်ဆေးပါ

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### အခြားမော်ဒယ်များကို စမ်းကြည့်ပါ

phi-4-mini အလုပ်လုပ်ပြီဆိုလျှင် အခြားမော်ဒယ်များကို စမ်းသပ်ကြည့်ပါ-

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### အဆင့် 5: ပထမဆုံး ချတ်အက်ပ်ကို တည်ဆောက်ခြင်း (10 မိနစ်)

ယခု စတင်ခဲ့သော မော်ဒယ်များကို အသုံးပြုသည့် Python အက်ပ်တစ်ခုကို ဖန်တီးကြည့်ကြပါစို့။

#### ချတ်စခရစ်ပ်ကို ဖန်တီးပါ

အမည်ပေးထားသော ဖိုင်အသစ်တစ်ခု ဖန်တီးပါ `my_first_chat.py` (သို့မဟုတ် ပေးထားသော နမူနာကို အသုံးပြုပါ):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **ဆက်စပ်နမူနာများ**: ပိုမိုအဆင့်မြင့်သော အသုံးပြုမှုအတွက် အောက်ပါတို့ကို ကြည့်ပါ-
>
> - **Python နမူနာ**: `Workshop/samples/session01/chat_bootstrap.py` - streaming တုံ့ပြန်မှုများနှင့် အမှားကိုင်တွယ်မှု ပါဝင်သည်
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - အသေးစိတ်ရှင်းလင်းချက်များပါဝင်သော အပြန်အလှန်အသုံးပြုနိုင်သည့် ဗားရှင်း

#### သင့်ချတ်အက်ပ်ကို စမ်းသပ်ပါ

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

အခြားနည်းလမ်း- ပေးထားသော နမူနာများကို တိုက်ရိုက်အသုံးပြုပါ

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

သို့မဟုတ် အပြန်အလှန်အသုံးပြုနိုင်သည့် notebook ကို လေ့လာပါ
အလုပ်ရုံဆွေးနွေးပွဲ၏/notebooks/session01_chat_bootstrap.ipynb ကို VS Code တွင် ဖွင့်ပါ

ဤနမူနာ စကားပြောဆိုမှုများကို စမ်းကြည့်ပါ-

- "Microsoft Foundry Local ဆိုတာဘာလဲ။"
- "AI မော်ဒယ်များကို စက်တွင်းတွင် လုပ်ဆောင်ခြင်း၏ အကျိုးကျေးဇူး 3 ခုကို ဖော်ပြပါ"
- "edge AI ကို နားလည်အောင် ကူညီပေးပါ"

## သင်ပြီးမြောက်ခဲ့သည့်အရာများ

ဂုဏ်ယူပါတယ်! သင်သည် အောင်မြင်စွာ-

1. ✅ **Foundry Local ကို ထည့်သွင်းခဲ့ပြီး** အလုပ်လုပ်နေကြောင်း အတည်ပြုခဲ့သည်
2. ✅ **ပထမဆုံး AI မော်ဒယ်ကို စတင်ခဲ့ပြီး** (qwen3-0.6b) စက်တွင်းတွင်
3. ✅ **မတူညီသော မော်ဒယ်များကို စမ်းသပ်ခဲ့ပြီး** ကွန်မန်းလိုင်းမှတစ်ဆင့်
4. ✅ **ချတ်အက်ပ်တစ်ခု တည်ဆောက်ခဲ့ပြီး** သင့်စက်တွင်း AI နှင့် ချိတ်ဆက်ထားသည်
5. ✅ **စက်တွင်း AI inference ကို တွေ့ကြုံခဲ့ပြီး** cloud ကို မှီခိုစရာမလိုဘဲ

## ဖြစ်ပျက်ခဲ့သည်များကို နားလည်ခြင်း

### စက်တွင်း AI Inference

- သင့် AI မော်ဒယ်များသည် သင့်ကွန်ပျူတာပေါ်တွင်သာ လုပ်ဆောင်သည်
- ဒေတာကို cloud သို့ ပေးပို့ခြင်းမရှိပါ
- တုံ့ပြန်မှုများကို သင့် CPU/GPU
- ကို အသုံးပြု၍ စက်တွင်းတွင် ထုတ်ပေးသည်။ ကိုယ်ရေးကိုယ်တာနှင့် လုံခြုံရေးကို ထိန်းသိမ်းထားနိုင်သည်

### မော်ဒယ်စီမံခန့်ခွဲမှု

- `foundry run` သည် မော်ဒယ်များကို ဒေါင်းလုဒ်လုပ်ပြီး စတင်ပေးသည်
- **Foundry Local SDK 2.5.0** သည် manager၊ ရွေးချယ်နိုင်သော web service နှင့် catalog မော်ဒယ်ကို စတင်ပြင်ဆင်ပေးသည်
- မော်ဒယ်များကို နောင်အသုံးပြုရန် စက်တွင်းတွင် သိမ်းဆည်းထားသည်
- မော်ဒယ်များစွာကို ဒေါင်းလုဒ်လုပ်ထားနိုင်သော်လည်း ပုံမှန်အားဖြင့် တစ်ကြိမ်လျှင် တစ်ခုသာ လုပ်ဆောင်သည်
- ဝန်ဆောင်မှုသည် မော်ဒယ်၏ အသက်တာစက်ဝန်းကို အလိုအလျောက် စီမံခန့်ခွဲပေးသည်

### SDK နှင့် CLI အသုံးပြုနည်းများ

- **CLI နည်းလမ်း**: ဖြင့် မော်ဒယ်ကို ကိုယ်တိုင်စီမံခန့်ခွဲခြင်း `foundry run <model>`
- **SDK နည်းလမ်း**: ကို စတင်ပြင်ဆင်ပါ `FoundryLocalManager` နှင့်အတူ `Configuration`, ထို့နောက် ဒေါင်းလုဒ်လုပ်ပါ/catalog မော်ဒယ်တစ်ခုကို တင်ပါ
- **အကြံပြုချက်**: အက်ပ်များအတွက် SDK ကို၊ စမ်းသပ်ခြင်းနှင့် လေ့လာခြင်းအတွက် CLI ကို အသုံးပြုပါ

## အသုံးများသော ကွန်မန်းများ ကိုးကားချက်

### မရှိမဖြစ် CLI ကွန်မန်းများ

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### မော်ဒယ် အကြံပြုချက်များ

- **qwen3-0.6b**: CPU ဖြင့် လုပ်ဆောင်နိုင်သော အရွယ်အစားသေး မော်ဒယ်
- **phi-4-mini**: ပိုကြီးပြီး အထွေထွေအသုံးပြုနိုင်သော မော်ဒယ်
- **qwen2.5-0.5b**: အမြန်ဆုံး inference၊ မှတ်ဉာဏ်အသုံးပြုမှု အနည်းဆုံး
- **gpt-oss-20b**: အရည်အသွေးပိုမြင့်သော တုံ့ပြန်မှုများ၊ အရင်းအမြစ်ပိုလိုအပ်သည်
- **qwen2.5-coder-0.5b**: ပရိုဂရမ်ရေးသားခြင်းနှင့် ကုဒ်လုပ်ငန်းများအတွက် အကောင်းဆုံးပြင်ဆင်ထားသည်

## ပြဿနာဖြေရှင်းခြင်း

### "Foundry ကွန်မန်းကို ရှာမတွေ့ပါ"

**ဖြေရှင်းနည်း:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "မော်ဒယ်ကို တင်၍မရပါ"

**ဖြေရှင်းနည်း:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "localhost တွင် ချိတ်ဆက်မှုကို ငြင်းပယ်ခဲ့သည်"

**ဖြေရှင်းနည်း:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## နောက်တစ်ဆင့်များ

### ချက်ချင်း ဆက်လုပ်ရန်

1. **စမ်းသပ်ကြည့်ပါ** မတူညီသော မော်ဒယ်များနှင့် prompt များကို
2. **ပြင်ဆင်ပါ** မတူညီသော မော်ဒယ်များကို စမ်းရန် သင့်ချတ်အက်ပ်ကို
3. **ဖန်တီးပါ** သင့်ကိုယ်ပိုင် prompt များကို ဖန်တီးပြီး တုံ့ပြန်မှုများကို စမ်းသပ်ပါ
4. **လေ့လာပါ** Session 2: RAG အက်ပ်များ တည်ဆောက်ခြင်း

### အဆင့်မြင့် သင်ယူမှုလမ်းကြောင်း

1. **Session 2**: RAG ဖြင့် AI ဖြေရှင်းချက်များ တည်ဆောက်ပါ (Retrieval-Augmented Generation)
2. **Session 3**: open-source မော်ဒယ် အမျိုးမျိုးကို နှိုင်းယှဉ်ပါ
3. **Session 4**: နောက်ဆုံးပေါ် မော်ဒယ်များနှင့် လုပ်ဆောင်ပါ
4. **Session 5**: အေးဂျင့်များစွာပါ AI စနစ်များ တည်ဆောက်ပါ

## ပတ်ဝန်းကျင် ကိန်းရှင်များ (ရွေးချယ်နိုင်သည်)

ပိုမိုအဆင့်မြင့်စွာ အသုံးပြုရန် အောက်ပါ ပတ်ဝန်းကျင်ကိန်းရှင်များကို သတ်မှတ်နိုင်သည်-

| ကိန်းရှင် | ရည်ရွယ်ချက် | ဥပမာ |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | အသုံးပြုရန် မူလမော်ဒယ် | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | endpoint URL ကို အစားထိုးသတ်မှတ်ရန် | `http://localhost:<port>/v1` |

ဖန်တီးပါ `.env` သင့်ပရောဂျက် လမ်းညွှန်ထဲရှိ ဖိုင်တစ်ခု-
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

အစားထိုးပါ `<port>` ပြထားသော port ဖြင့် `foundry server status`.

## အပိုဆောင်း အရင်းအမြစ်များ

### စာရွက်စာတမ်းများ

- [Foundry Local Python SDK ကိုးကားချက်](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local ထည့်သွင်းမှု လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [မော်ဒယ် Catalog](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### နမူနာကုဒ်

- **Session01 Python နမူနာ**: `Workshop/samples/session01/chat_bootstrap.py` streaming ပါဝင်သော ချတ်အက်ပ် အပြည့်အစုံ
- **Session01 Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` အပြန်အလှန်အသုံးပြုနိုင်သော သင်ခန်းစာ
- [Module08 နမူနာ 01](../Module08/samples/01/README.md) REST Chat အမြန်စတင်လမ်းညွှန်
- [Module08 နမူနာ 02](../Module08/samples/02/README.md) OpenAI SDK ပေါင်းစည်းအသုံးပြုမှု
- [Module08 နမူနာ 03](../Module08/samples/03/README.md) မော်ဒယ်ရှာဖွေခြင်းနှင့် စွမ်းဆောင်ရည်တိုင်းတာခြင်း

### အသိုင်းအဝိုင်း

- [Foundry Local GitHub ဆွေးနွေးမှုများ](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI အသိုင်းအဝိုင်း](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**အစီအစဉ် ကြာချိန်**: လက်တွေ့လုပ်ဆောင်ချိန် 30 မိနစ် + အမေးအဖြေ 15 မိနစ်
**အခက်အခဲအဆင့်**: အစပြုသူ
**ကြိုတင်လိုအပ်ချက်များ**: Windows 11/macOS 11+၊ Python 3.11+၊ စီမံခန့်ခွဲသူ ဝင်ရောက်ခွင့်

## အလုပ်ရုံဆွေးနွေးပွဲ နမူနာအခြေအနေ

### လက်တွေ့လုပ်ငန်းအခြေအနေ

**အခြေအနေ**: အရေးကြီးသော ဝန်ထမ်းတုံ့ပြန်ချက်များကို ပြင်ပဝန်ဆောင်မှုများသို့ ဒေတာမပို့ဘဲ စီမံဆောင်ရွက်ရန် စက်ပေါ်ရှိ AI inference ကို အကဲဖြတ်လိုသော လုပ်ငန်း IT အဖွဲ့တစ်ဖွဲ့။

**သင့်ရည်မှန်းချက်**: ဒေတာ၏ လျှို့ဝှက်မှုကို အပြည့်အဝ ထိန်းသိမ်းထားစဉ် စက်တွင်း AI မော်ဒယ်များသည် တစ်စက္ကန့်အောက် တုံ့ပြန်ချိန်ဖြင့် အရည်အသွေးကောင်းသော တုံ့ပြန်မှုများ ပေးနိုင်ကြောင်း ပြသပါ။

### စမ်းသပ်ရန် Prompt များ

သင့်စနစ်ထည့်သွင်းမှု မှန်ကန်ကြောင်း အတည်ပြုရန် ဤ prompt များကို အသုံးပြုပါ-

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### အောင်မြင်မှု စံနှုန်းများ

- ✅ prompt အားလုံးကို 2 စက္ကန့်အတွင်း တုံ့ပြန်သည်
- ✅ ဒေတာများသည် သင့်စက်တွင်းမှ ထွက်မသွားပါ
- ✅ တုံ့ပြန်မှုများသည် သက်ဆိုင်မှုရှိပြီး အထောက်အကူဖြစ်သည်
- ✅ သင့်ချတ်အက်ပ်သည် ချောမွေ့စွာ အလုပ်လုပ်သည်

ဤအတည်ပြုစစ်ဆေးမှုက သင့် Foundry Local စနစ်ထည့်သွင်းမှုသည် Session 2-6 ရှိ အဆင့်မြင့်အလုပ်ရုံဆွေးနွေးပွဲများအတွက် အသင့်ဖြစ်ကြောင်း သေချာစေသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->