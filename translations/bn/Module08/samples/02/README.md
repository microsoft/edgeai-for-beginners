# নমুনা ০২: OpenAI SDK ইন্টিগ্রেশন

OpenAI Python SDK-এর সঙ্গে উন্নত ইন্টিগ্রেশন দেখানো হয়েছে, যেখানে স্ট্রিমিং প্রতিক্রিয়া এবং যথাযথ ত্রুটি ব্যবস্থাপনাসহ Microsoft Foundry Local ও Azure OpenAI—উভয়ই সমর্থিত।

## সংক্ষিপ্ত বিবরণ

এই নমুনায় দেখানো হয়েছে:
- Foundry Local এবং Azure OpenAI-এর মধ্যে নির্বিঘ্নে পরিবর্তন
- ব্যবহারকারীর অভিজ্ঞতা উন্নত করতে স্ট্রিমিং চ্যাট কমপ্লিশন
- FoundryLocalManager SDK-এর যথাযথ ব্যবহার
- শক্তিশালী ত্রুটি ব্যবস্থাপনা ও বিকল্প ব্যবস্থা
- প্রোডাকশনের জন্য প্রস্তুত কোডের ধরন

Azure ক্লাউড পাথে GA Microsoft Foundry Models v1 API ব্যবহার করা হয়। সেট করুন
পাথ ছাড়া রিসোর্স এন্ডপয়েন্ট; নমুনাটি এর সঙ্গে যোগ করে `/openai/v1/` এবং এর প্রয়োজন হয় না
একটি `api-version` সেটিং।

## পূর্বশর্ত

- **Foundry Local**: ইনস্টল করা (SDK নির্বাচিত মডেল লোড করে এবং ঐচ্ছিক HTTP পরিষেবা চালু করতে পারে)
- **Python**: শেয়ার করা Module08 requirements এবং OpenAI SDK-সহ 3.11–3.13
- **Azure OpenAI**: বৈধ এন্ডপয়েন্ট ও API কী (ক্লাউড ইনফারেন্সের জন্য)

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

3. **একটি স্থানীয় মডেল বেছে নিন (ঐচ্ছিক):** সেট করুন `MODEL` ক্যাটালগ অ্যালিয়াসে; ডিফল্ট হলো `qwen3-0.6b`.

মডেলটি দৃশ্যমান কোনো লেখা না দিলে বা তার
আউটপুট সীমায় পৌঁছালে স্ট্রিমিং উদাহরণটি সতর্ক করে। HTTP সফলতার প্রতিক্রিয়া সব সময় বোঝায় না যে উত্তর সম্পূর্ণ হয়েছে।
ডিফল্ট Foundry Local Qwen3 মডেলের ক্ষেত্রে, দ্রুত শুরু করার নির্দেশিকায় নথিভুক্ত
`/no_think` সুইচ যোগ করা হয় এবং কমপক্ষে 512টি আউটপুট টোকেন ব্যবহার করা হয়, যাতে ছোট ডেমোতে দৃশ্যমান লেখা
পাওয়ার যথেষ্ট সুযোগ থাকে। অন্যান্য প্রোভাইডার ও মডেল অ্যালিয়াসে তাদের বিদ্যমান সেটিংস বজায় থাকে।

## ব্যবহারের পরিস্থিতি

### Foundry Local (ডিফল্ট)

**বিকল্প ১: FoundryLocalManager ব্যবহার (প্রস্তাবিত)**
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

## কোডের স্থাপত্য

### ক্লায়েন্ট ফ্যাক্টরি প্যাটার্ন

নমুনাটিতে উপযুক্ত ক্লায়েন্ট তৈরি করতে ফ্যাক্টরি প্যাটার্ন ব্যবহার করা হয়েছে:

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

### স্ট্রিমিং প্রতিক্রিয়া

নমুনাটিতে রিয়েল-টাইমে প্রতিক্রিয়া তৈরির জন্য স্ট্রিমিং দেখানো হয়েছে:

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

## পরিবেশ ভেরিয়েবল

### Foundry Local কনফিগারেশন

| ভেরিয়েবল | বিবরণ | ডিফল্ট | আবশ্যক |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local অ্যালিয়াস অথবা Azure ডেপ্লয়মেন্টের নাম | `qwen3-0.6b` | না |

### Azure OpenAI কনফিগারেশন

| ভেরিয়েবল | বিবরণ | ডিফল্ট | আবশ্যক |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI রিসোর্স এন্ডপয়েন্ট | - | হ্যাঁ |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API কী | - | হ্যাঁ |
| `MODEL` | Azure ডেপ্লয়মেন্টের নাম | `your-deployment-name` | হ্যাঁ |

## উন্নত বৈশিষ্ট্য

### স্বয়ংক্রিয় পরিষেবা শনাক্তকরণ

নমুনাটি পরিবেশ ভেরিয়েবলের ভিত্তিতে উপযুক্ত পরিষেবা স্বয়ংক্রিয়ভাবে শনাক্ত করে:

1. **Azure মোড**: যদি `AZURE_OPENAI_ENDPOINT` এবং `AZURE_OPENAI_API_KEY` সেট করা থাকে
2. **Foundry Local**: Azure শংসাপত্র কনফিগার করা না থাকলে ডিফল্টভাবে এটি ব্যবহৃত হয়

### ত্রুটি ব্যবস্থাপনা

- সমস্যা সমাধানের জন্য স্পষ্ট ত্রুটি বার্তা
- সমস্যা সমাধানের জন্য স্পষ্ট ত্রুটি বার্তা
- নেটওয়ার্ক সমস্যার জন্য যথাযথ ব্যতিক্রম ব্যবস্থাপনা
- আবশ্যক পরিবেশ ভেরিয়েবলের যাচাইকরণ

## কর্মক্ষমতা বিবেচনা

### স্থানীয় বনাম ক্লাউড: সুবিধা-অসুবিধা

**Foundry Local-এর সুবিধা:**
- ✅ কোনো API খরচ নেই
- ✅ ডেটার গোপনীয়তা (কোনো ডেটা ডিভাইসের বাইরে যায় না)
- ✅ সমর্থিত মডেলগুলোর জন্য কম লেটেন্সি
- ✅ অফলাইনে কাজ করে

**Azure OpenAI-এর সুবিধা:**
- ✅ সর্বশেষ বৃহৎ মডেলগুলোতে অ্যাক্সেস
- ✅ বেশি থ্রুপুট
- ✅ স্থানীয় কম্পিউটিং সংস্থানের প্রয়োজন নেই
- ✅ এন্টারপ্রাইজ-মানের SLA

## সমস্যা সমাধান

### সাধারণ সমস্যা

1. **SDK ইমপোর্ট ত্রুটি:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure প্রমাণীকরণ ত্রুটি:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **মডেল উপলভ্য নয়:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### হেলথ চেক

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## পরবর্তী ধাপ

- **নমুনা ০৩**: মডেল শনাক্তকরণ ও বেঞ্চমার্কিং
- **নমুনা ০৪**: একটি Chainlit RAG অ্যাপ্লিকেশন তৈরি
- **নমুনা ০৫**: মাল্টি-এজেন্ট অর্কেস্ট্রেশন
- **নমুনা ০৬**: টুল হিসেবে মডেল ব্যবহার করে রাউটিং

## তথ্যসূত্র

- [Azure OpenAI ডকুমেন্টেশন](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API-এর জীবনচক্র](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK রেফারেন্স](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK ডকুমেন্টেশন](https://github.com/openai/openai-python)
- [স্ট্রিমিং কমপ্লিশন নির্দেশিকা](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->