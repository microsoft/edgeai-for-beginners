# সেশন 1: Foundry Local দিয়ে শুরু করা

## সারসংক্ষেপ

Microsoft Foundry Local ব্যবহার করে আপনার প্রথম AI মডেল ইনস্টল, কনফিগার এবং চালানো শিখুন। এই হাতে-কলমে সেশনে স্থানীয় ইনফারেন্সের ধাপে ধাপে পরিচিতি দেওয়া হয়েছে—ইনস্টলেশন থেকে শুরু করে Phi-4, Qwen এবং DeepSeek-এর মতো মডেল ব্যবহার করে প্রথম চ্যাট অ্যাপ্লিকেশন তৈরি করা পর্যন্ত।

**রিলিজের অবস্থা:** Foundry Local একটি GA পণ্য, তবে বর্তমান Python SDK
প্যাকেজটি PyPI-তে Alpha হিসেবে শ্রেণিবদ্ধ এবং CLI হলো Preview। এই কর্মশালায় নমুনাগুলোর জন্য বর্তমান SDK প্যাকেজ
ব্যবহার করা হয়েছে; উৎপাদন পরিবেশে এসব ইন্টারফেস ব্যবহারের আগে [প্যাকেজের অবস্থা](https://pypi.org/project/foundry-local-sdk/)
এবং [CLI-এর জীবনচক্র](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
যাচাই করে নিন।

## শিক্ষার লক্ষ্য

এই সেশন শেষে আপনি পারবেন:

- **ইনস্টল ও কনফিগার**: যথাযথ ইনস্টলেশন যাচাইসহ Foundry Local সেট আপ করতে
- **CLI পরিচালনায় দক্ষতা অর্জন**: মডেল পরিচালনা ও ডিপ্লয়মেন্টের জন্য Foundry Local CLI ব্যবহার করতে
- **আপনার প্রথম মডেল চালানো**: একটি স্থানীয় AI মডেল সফলভাবে ডিপ্লয় ও ব্যবহার করতে
- **একটি চ্যাট অ্যাপ তৈরি**: Foundry Local Python SDK ব্যবহার করে একটি সাধারণ চ্যাট অ্যাপ্লিকেশন তৈরি করতে
- **স্থানীয় AI সম্পর্কে জানা**: স্থানীয় ইনফারেন্স ও মডেল পরিচালনার মৌলিক বিষয় বুঝতে

## পূর্বশর্ত

### সিস্টেমের প্রয়োজনীয়তা

- **Windows**: Windows 11 (22H2 বা পরবর্তী সংস্করণ) অথবা **macOS**: macOS 11+ (সীমিত সমর্থন)
- **RAM**: সর্বনিম্ন 8GB, 16GB+ প্রস্তাবিত
- **স্টোরেজ**: মডেলের জন্য 10GB+ খালি জায়গা
- **Python**: 3.11 বা পরবর্তী সংস্করণ ইনস্টল করা
- **অ্যাডমিন অ্যাক্সেস**: ইনস্টলেশনের জন্য প্রশাসকের অধিকার

### ডেভেলপমেন্ট পরিবেশ

- Python এক্সটেনশনসহ Visual Studio Code (প্রস্তাবিত)
- কমান্ড লাইনে অ্যাক্সেস (Windows-এ PowerShell, macOS-এ Terminal)
- রিপোজিটরি ক্লোন করার জন্য Git (ঐচ্ছিক)

## কর্মশালার ধাপ (30 মিনিট)

### ধাপ 1: Foundry Local ইনস্টল করুন (5 মিনিট)

#### Windows-এ ইনস্টলেশন

Windows প্যাকেজ ম্যানেজার ব্যবহার করে Foundry Local ইনস্টল করুন:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

বিকল্প: সরাসরি ডাউনলোড করুন [Microsoft Learn থেকে](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS-এ ইনস্টলেশন (সীমিত সমর্থন)

> [!NOTE]
> macOS সমর্থন বর্তমানে প্রিভিউ পর্যায়ে রয়েছে। সর্বশেষ উপলভ্যতার জন্য অফিসিয়াল ডকুমেন্টেশন দেখুন।

উপলভ্য হলে, Homebrew ব্যবহার করে ইনস্টল করুন:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS ব্যবহারকারীদের জন্য বিকল্প:**
- Windows 11 VM ব্যবহার করুন (Parallels/UTM) এবং Windows-এর ধাপগুলো অনুসরণ করুন
- উপলভ্য হলে কনটেইনারের মাধ্যমে চালিয়ে কনফিগার করুন `FOUNDRY_LOCAL_ENDPOINT`

### ধাপ 2: ইনস্টলেশন যাচাই করুন (3 মিনিট)

ইনস্টলেশনের পর আপনার টার্মিনাল পুনরায় চালু করুন এবং Foundry Local কাজ করছে কি না যাচাই করুন:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

প্রত্যাশিত আউটপুটে সংস্করণের তথ্য এবং উপলভ্য কমান্ড দেখানো উচিত।

### ধাপ 3: Python পরিবেশ সেট আপ করুন (5 মিনিট)

এই কর্মশালার জন্য একটি নির্দিষ্ট Python পরিবেশ তৈরি করুন:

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

### ধাপ 4: আপনার প্রথম মডেল চালান (7 মিনিট)

এবার আমাদের প্রথম AI মডেলটি স্থানীয়ভাবে চালাই!

#### Phi-4 Mini দিয়ে শুরু করুন (প্রথম মডেল হিসেবে প্রস্তাবিত)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> এই কমান্ডটি মডেলটি ডাউনলোড করবে (প্রথমবার চালানোর সময়) এবং স্বয়ংক্রিয়ভাবে Foundry Local পরিষেবা চালু করবে।

#### কী চলছে তা দেখুন

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### বিভিন্ন মডেল চেষ্টা করুন

phi-4-mini কাজ করছে নিশ্চিত হলে, অন্য মডেলগুলোও পরীক্ষা করে দেখুন:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### ধাপ 5: আপনার প্রথম চ্যাট অ্যাপ্লিকেশন তৈরি করুন (10 মিনিট)

এবার এমন একটি Python অ্যাপ্লিকেশন তৈরি করি, যা এইমাত্র চালু করা মডেলগুলো ব্যবহার করবে।

#### চ্যাট স্ক্রিপ্ট তৈরি করুন

নতুন একটি ফাইল তৈরি করুন, যার নাম `my_first_chat.py` (অথবা দেওয়া নমুনাটি ব্যবহার করুন):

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
> **সম্পর্কিত উদাহরণ**: আরও উন্নত ব্যবহারের জন্য দেখুন:
>
> - **Python নমুনা**: `Workshop/samples/session01/chat_bootstrap.py` - এতে স্ট্রিমিং প্রতিক্রিয়া ও ত্রুটি সামলানোর ব্যবস্থা রয়েছে
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - বিস্তারিত ব্যাখ্যাসহ ইন্টারেক্টিভ সংস্করণ

#### আপনার চ্যাট অ্যাপ্লিকেশন পরীক্ষা করুন

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

বিকল্প: দেওয়া নমুনাগুলো সরাসরি ব্যবহার করুন

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

অথবা ইন্টারেক্টিভ নোটবুকটি দেখুন
ওয়ার্কশপ খুলুন/নোটবুক/session01_chat_bootstrap.ipynb VS Code-এ

এই উদাহরণ কথোপকথনগুলো চেষ্টা করুন:

- "Microsoft Foundry Local কী?"
- "স্থানীয়ভাবে AI মডেল চালানোর 3টি সুবিধা বলুন"
- "এজ AI বুঝতে আমাকে সাহায্য করুন"

## আপনি যা সম্পন্ন করেছেন

অভিনন্দন! আপনি সফলভাবে:

1. ✅ **Foundry Local ইনস্টল করেছেন** এবং এটি কাজ করছে বলে যাচাই করেছেন
2. ✅ **আপনার প্রথম AI মডেল চালু করেছেন** (qwen3-0.6b) স্থানীয়ভাবে
3. ✅ **বিভিন্ন মডেল পরীক্ষা করেছেন** কমান্ড লাইনের মাধ্যমে
4. ✅ **একটি চ্যাট অ্যাপ্লিকেশন তৈরি করেছেন** যা আপনার স্থানীয় AI-এর সঙ্গে সংযোগ স্থাপন করে
5. ✅ **স্থানীয় AI ইনফারেন্স ব্যবহার করেছেন** ক্লাউডের ওপর নির্ভরতা ছাড়াই

## কী ঘটেছে তা বোঝা

### স্থানীয় AI ইনফারেন্স

- আপনার AI মডেলগুলো সম্পূর্ণরূপে আপনার কম্পিউটারে চলে
- কোনো ডেটা ক্লাউডে পাঠানো হয় না
- আপনার CPU ব্যবহার করে স্থানীয়ভাবেই প্রতিক্রিয়া তৈরি হয়/GPU
- গোপনীয়তা ও নিরাপত্তা বজায় থাকে

### মডেল পরিচালনা

- `foundry run` মডেল ডাউনলোড করে চালু করে
- **Foundry Local SDK 2.5.0** ম্যানেজার, ঐচ্ছিক ওয়েব পরিষেবা এবং ক্যাটালগ মডেল চালু করে
- ভবিষ্যতে ব্যবহারের জন্য মডেলগুলো স্থানীয়ভাবে ক্যাশ করা হয়
- একাধিক মডেল ডাউনলোড করা যায়, তবে সাধারণত একবারে একটি মডেল চলে
- পরিষেবাটি স্বয়ংক্রিয়ভাবে মডেলের জীবনচক্র পরিচালনা করে

### SDK ও CLI পদ্ধতি

- **CLI পদ্ধতি**: এর মাধ্যমে মডেল ম্যানুয়ালি পরিচালনা `foundry run <model>`
- **SDK পদ্ধতি**: চালু করুন `FoundryLocalManager` দিয়ে `Configuration`, তারপর ডাউনলোড করুন/একটি ক্যাটালগ মডেল লোড করুন
- **সুপারিশ**: অ্যাপ্লিকেশনের জন্য SDK এবং পরীক্ষা-নিরীক্ষার জন্য CLI ব্যবহার করুন

## সাধারণ কমান্ডের নির্দেশিকা

### প্রয়োজনীয় CLI কমান্ড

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

### মডেল সংক্রান্ত সুপারিশ

- **qwen3-0.6b**: CPU-তে চলতে সক্ষম ছোট প্রাথমিক মডেল
- **phi-4-mini**: বড় আকারের সাধারণ-উদ্দেশ্য মডেল
- **qwen2.5-0.5b**: সবচেয়ে দ্রুত ইনফারেন্স, ন্যূনতম মেমোরি ব্যবহার
- **gpt-oss-20b**: উন্নত মানের প্রতিক্রিয়া, বেশি রিসোর্স প্রয়োজন
- **qwen2.5-coder-0.5b**: প্রোগ্রামিং ও কোড-সংক্রান্ত কাজের জন্য অপ্টিমাইজ করা

## সমস্যা সমাধান

### "Foundry কমান্ড পাওয়া যাচ্ছে না"

**সমাধান:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "মডেল লোড করা যায়নি"

**সমাধান:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "localhost-এ সংযোগ প্রত্যাখ্যাত হয়েছে"

**সমাধান:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## পরবর্তী পদক্ষেপ

### এখনই করণীয়

1. **পরীক্ষা করুন** বিভিন্ন মডেল ও প্রম্পট
2. **পরিবর্তন করুন** বিভিন্ন মডেল চেষ্টা করার জন্য আপনার চ্যাট অ্যাপ্লিকেশনটি
3. **তৈরি করুন** নিজস্ব প্রম্পট এবং প্রতিক্রিয়া পরীক্ষা করুন
4. **দেখুন** সেশন 2: RAG অ্যাপ্লিকেশন তৈরি

### উন্নত শেখার পথ

1. **সেশন 2**: RAG দিয়ে AI সমাধান তৈরি করুন (Retrieval-Augmented Generation)
2. **সেশন 3**: বিভিন্ন ওপেন-সোর্স মডেলের তুলনা করুন
3. **সেশন 4**: অত্যাধুনিক মডেল নিয়ে কাজ করুন
4. **সেশন 5**: মাল্টি-এজেন্ট AI সিস্টেম তৈরি করুন

## এনভায়রনমেন্ট ভেরিয়েবল (ঐচ্ছিক)

আরও উন্নত ব্যবহারের জন্য, আপনি এই এনভায়রনমেন্ট ভেরিয়েবলগুলো সেট করতে পারেন:

| ভেরিয়েবল | উদ্দেশ্য | উদাহরণ |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | ব্যবহারের জন্য ডিফল্ট মডেল | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | এন্ডপয়েন্ট URL ওভাররাইড করুন | `http://localhost:<port>/v1` |

একটি `.env` ফাইল আপনার প্রজেক্ট ডিরেক্টরিতে তৈরি করুন:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

প্রতিস্থাপন করুন `<port>` দিয়ে, যা দেখানো পোর্টের সঙ্গে `foundry server status`.

## অতিরিক্ত রিসোর্স

### ডকুমেন্টেশন

- [Foundry Local Python SDK রেফারেন্স](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local ইনস্টলেশন নির্দেশিকা](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [মডেল ক্যাটালগ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### নমুনা কোড

- **Session01 Python নমুনা**: `Workshop/samples/session01/chat_bootstrap.py` - স্ট্রিমিংসহ সম্পূর্ণ চ্যাট অ্যাপ
- **Session01 Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - ইন্টারেক্টিভ টিউটোরিয়াল
- [Module08 Sample 01](../Module08/samples/01/README.md) - REST Chat দ্রুত শুরু
- [Module08 Sample 02](../Module08/samples/02/README.md) - OpenAI SDK ইন্টিগ্রেশন
- [Module08 Sample 03](../Module08/samples/03/README.md) - মডেল শনাক্তকরণ ও বেঞ্চমার্কিং

### কমিউনিটি

- [Foundry Local GitHub আলোচনা](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI কমিউনিটি](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**সেশনের সময়কাল**: 30 মিনিট হাতে-কলমে + 15 মিনিট প্রশ্নোত্তর
**কঠিনতার মাত্রা**: শিক্ষানবিশ
**পূর্বশর্ত**: Windows 11/macOS 11+, Python 3.11+, অ্যাডমিন অ্যাক্সেস

## কর্মশালার উদাহরণ পরিস্থিতি

### বাস্তব পরিস্থিতি

**পরিস্থিতি**: একটি প্রতিষ্ঠানের IT দলকে সংবেদনশীল কর্মী-প্রতিক্রিয়া প্রক্রিয়াকরণের জন্য অন-ডিভাইস AI ইনফারেন্স মূল্যায়ন করতে হবে, যাতে কোনো ডেটা বাহ্যিক পরিষেবায় পাঠাতে না হয়।

**আপনার লক্ষ্য**: প্রমাণ করুন যে স্থানীয় AI মডেলগুলো সম্পূর্ণ ডেটা গোপনীয়তা বজায় রেখে এক সেকেন্ডেরও কম সময়ে মানসম্মত প্রতিক্রিয়া দিতে পারে।

### পরীক্ষামূলক প্রম্পট

আপনার সেটআপ যাচাই করতে এই প্রম্পটগুলো ব্যবহার করুন:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### সাফল্যের মানদণ্ড

- ✅ সব প্রম্পটের উত্তর 2 সেকেন্ডের মধ্যে পাওয়া যায়
- ✅ কোনো ডেটা আপনার স্থানীয় কম্পিউটার ছেড়ে যায় না
- ✅ প্রতিক্রিয়াগুলো প্রাসঙ্গিক ও সহায়ক
- ✅ আপনার চ্যাট অ্যাপ্লিকেশন নির্বিঘ্নে কাজ করে

এই যাচাই নিশ্চিত করে যে সেশন 2-6-এর উন্নত কর্মশালাগুলোর জন্য আপনার Foundry Local সেটআপ প্রস্তুত।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->