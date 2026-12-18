# নমুনা ০১: OpenAI SDK দিয়ে দ্রুত চ্যাট

এই সহজ চ্যাট উদাহরণে স্থানীয় AI ইনফারেন্সের জন্য Microsoft Foundry Local-এর সঙ্গে OpenAI SDK কীভাবে ব্যবহার করতে হয় তা দেখানো হয়েছে।

## সংক্ষিপ্ত বিবরণ

এই নমুনায় দেখানো হয়েছে কীভাবে:
- Foundry Local-এর সঙ্গে OpenAI Python SDK ব্যবহার করতে হয়
- Azure OpenAI এবং স্থানীয় Foundry—উভয় কনফিগারেশন সামলাতে হয়
- যথাযথ ত্রুটি ব্যবস্থাপনা ও বিকল্প কৌশল প্রয়োগ করতে হয়
- পরিষেবা পরিচালনার জন্য FoundryLocalManager ব্যবহার করতে হয়

## পূর্বশর্ত

- **Foundry Local**: ইনস্টল করা এবং PATH-এ উপলভ্য
- **Python**: 3.11–3.13 (shared Module08-এর requirements)
- **মডেল**: Foundry Local-এ উপলভ্য একটি মডেল alias (ডিফল্ট: `qwen3-0.6b`)

## ইনস্টলেশন

1. **Python পরিবেশ সেট আপ করুন:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **নির্ভরতা ইনস্টল করুন:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **একটি মডেল বেছে নিন (ঐচ্ছিক):** সেট করুন `MODEL` Foundry Local ক্যাটালগের একটি alias-এ। SDK এটি ডাউনলোড ও লোড করে।

## ব্যবহার

### Foundry Local (ডিফল্ট)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

ক্লাউড পথটি সাধারণভাবে উপলভ্য Microsoft Foundry Models v1 API ব্যবহার করে, যা পাওয়া যায়
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; তারিখযুক্ত API-version সেটিংয়ের প্রয়োজন নেই।

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## কোডের বৈশিষ্ট্য

### FoundryLocalManager ইন্টিগ্রেশন

পরিষেবা যথাযথভাবে পরিচালনার জন্য নমুনাটি অফিসিয়াল Foundry Local SDK ব্যবহার করে:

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

### ত্রুটি ব্যবস্থাপনা

নমুনাটি মডেল লোড করা ও অনুরোধসংক্রান্ত ত্রুটির প্রতিবেদন দেয়। এন্ডপয়েন্ট ও কী কনফিগার করা থাকলে Azure OpenAI ব্যবহার করা যাবে।

## পরিবেশ ভেরিয়েবল

| ভেরিয়েবল | বিবরণ | ডিফল্ট | প্রয়োজনীয় |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local alias অথবা Azure deployment name | `qwen3-0.6b` | না |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI রিসোর্স এন্ডপয়েন্ট, বাদে `/openai/v1/` | - | Azure-এর জন্য |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | - | Azure-এর জন্য |

## সমস্যা সমাধান

### সাধারণ সমস্যা

1. **SDK ইমপোর্ট ত্রুটি:** নির্দিষ্ট Module08 requirements ইনস্টল করুন।

2. **সংযোগ প্রত্যাখ্যাত হয়েছে:**
   - নিশ্চিত করুন যে নির্বাচিত ক্যাটালগ alias-টি উপলভ্য এবং স্থানীয় runtime ইনস্টল করা আছে।

3. **মডেল পাওয়া যায়নি:**
   - উপলভ্য মডেলগুলোর তালিকা দেখুন: `foundry model ls`
   - এই কমান্ড দিয়ে alias যাচাই করুন `manager.catalog.list_models()` এবং ডাউনলোডটি আবার চেষ্টা করুন।

### যাচাইকরণ

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## তথ্যসূত্র

- [Foundry Local-এর ডকুমেন্টেশন](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI-সামঞ্জস্যপূর্ণ API রেফারেন্স](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->