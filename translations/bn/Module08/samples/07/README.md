# API নমুনা হিসেবে Foundry Local

এই নমুনায় Foundry Local v2 Python SDK ব্যবহার করে ক্যাটালগ মডেল লোড করা হয় এবং এর ঐচ্ছিক HTTP পরিষেবা চালু করা হয়; এরপর সরাসরি HTTP ইন্টিগ্রেশনের পদ্ধতিগুলো দেখানো হয়।

## সংক্ষিপ্ত বিবরণ

Microsoft-এর আনুষ্ঠানিক Foundry Local পদ্ধতির ভিত্তিতে, এই নমুনায় রয়েছে:
- FoundryLocalManager-এর সঙ্গে সরাসরি REST API ইন্টিগ্রেশন
- কাস্টম HTTP ক্লায়েন্ট বাস্তবায়ন
- মডেল পরিচালনা ও স্বাস্থ্য পর্যবেক্ষণ
- স্ট্রিমিং এবং নন-স্ট্রিমিং প্রতিক্রিয়া পরিচালনা
- প্রোডাকশন-প্রস্তুত ত্রুটি পরিচালনা ও পুনঃচেষ্টা লজিক

## পূর্বশর্ত

1. **Foundry Local ইনস্টলেশন**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python নির্ভরতা**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   শেয়ার করা Module08 requirements-সহ Python 3.11–3.13 ব্যবহার করুন।

## আর্কিটেকচার

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## মূল বৈশিষ্ট্য

### 1. **সরাসরি HTTP ইন্টিগ্রেশন**
- SDK নির্ভরতা ছাড়া বিশুদ্ধ REST API কল
- কাস্টম প্রমাণীকরণ ও হেডার
- অনুরোধের/প্রতিক্রিয়া পরিচালনার ওপর পূর্ণ নিয়ন্ত্রণ

### 2. **মডেল পরিচালনা**
- গতিশীলভাবে মডেল লোড ও আনলোড
- স্বাস্থ্য পর্যবেক্ষণ ও স্থিতি পরীক্ষা
- পারফরম্যান্স মেট্রিক সংগ্রহ

### 3. **প্রোডাকশন পদ্ধতি**
- এক্সপোনেনশিয়াল ব্যাকঅফসহ পুনঃচেষ্টা ব্যবস্থা
- ত্রুটি-সহনশীলতার জন্য সার্কিট ব্রেকার
- বিস্তৃত লগিং ও পর্যবেক্ষণ

### 4. **নমনীয় প্রতিক্রিয়া পরিচালনা**
- রিয়েল-টাইম অ্যাপ্লিকেশনের জন্য স্ট্রিমিং প্রতিক্রিয়া
- উচ্চ-থ্রুপুট পরিস্থিতির জন্য ব্যাচ প্রসেসিং
- কাস্টম প্রতিক্রিয়া পার্সিং ও যাচাইকরণ

## ব্যবহারের উদাহরণ

### মৌলিক API ইন্টিগ্রেশন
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

### স্ট্রিমিং ইন্টিগ্রেশন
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

### স্বাস্থ্য পর্যবেক্ষণ
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## ফাইলের কাঠামো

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

## Microsoft Foundry Local ইন্টিগ্রেশন

এই নমুনাটি Foundry Local v2.5.0 Python SDK-এর পদ্ধতি অনুসরণ করে:

1. **SDK ইন্টিগ্রেশন**: ইনিশিয়ালাইজ করে `Configuration` এবং ব্যবহার করে `FoundryLocalManager` সিঙ্গলটন
2. **REST এন্ডপয়েন্ট**: সরাসরি কল করে `/v1/chat/completions` এবং অন্যান্য এন্ডপয়েন্টে
3. **প্রমাণীকরণ**: স্থানীয় পরিষেবার API key-এর মান ব্যবহার করে `none`
4. **মডেল পরিচালনা**: মডেল হ্যান্ডেলের মাধ্যমে ক্যাটালগ খোঁজা, ডাউনলোড, লোড ও আনলোড করা
5. **ত্রুটি পরিচালনা**: Microsoft-এর সুপারিশকৃত ত্রুটি কোড ও প্রতিক্রিয়া

## শুরু করুন

1. **নির্ভরতা ইনস্টল করুন**
   ```bash
   pip install -r requirements.txt
   ```

2. **মৌলিক উদাহরণ চালান**
   ```bash
   python examples/basic_usage.py
   ```

3. **স্ট্রিমিং ব্যবহার করে দেখুন**
   ```bash
   python examples/streaming.py
   ```

4. **প্রোডাকশন সেটআপ**
   ```bash
   python examples/production.py
   ```

## কনফিগারেশন

নিজের প্রয়োজনমতো পরিবর্তনের জন্য পরিবেশ ভেরিয়েবল:
- `FOUNDRY_MODEL`: ব্যবহারের জন্য ডিফল্ট মডেল (ডিফল্ট: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: অনুরোধের সময়সীমা, সেকেন্ডে (ডিফল্ট: 30)
- `FOUNDRY_RETRIES`: পুনঃচেষ্টার সংখ্যা (ডিফল্ট: 3)
- `FOUNDRY_LOG_LEVEL`: লগিং স্তর (ডিফল্ট: "INFO")

## সর্বোত্তম অনুশীলন

1. **সংযোগ পরিচালনা**: আরও ভালো পারফরম্যান্সের জন্য HTTP সংযোগ পুনর্ব্যবহার করুন
2. **ত্রুটি পরিচালনা**: এক্সপোনেনশিয়াল ব্যাকঅফসহ যথাযথ পুনঃচেষ্টা লজিক বাস্তবায়ন করুন
3. **রিসোর্স পর্যবেক্ষণ**: মডেলের মেমরি ব্যবহার ও পারফরম্যান্স নজরে রাখুন
4. **নিরাপত্তা**: স্থানীয় পরিষেবার ক্ষেত্রেও যথাযথ প্রমাণীকরণ ব্যবহার করুন
5. **পরীক্ষা**: ইউনিট ও ইন্টিগ্রেশন—দুই ধরনের পরীক্ষাই অন্তর্ভুক্ত করুন

## সমস্যা সমাধান

### সাধারণ সমস্যা

**পরিষেবা সাড়া দিচ্ছে না**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**মডেল লোড করার সমস্যা**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**সংযোগ ত্রুটি**
- নিশ্চিত করুন যে নির্বাচিত মডেল অ্যালিয়াসটি SDK ক্যাটালগে আছে
- ফায়ারওয়াল সেটিংস পরীক্ষা করুন
- যথাযথ প্রমাণীকরণ হেডার নিশ্চিত করুন

## পারফরম্যান্স অপ্টিমাইজেশন

1. **সংযোগ পুলিং**: একাধিক অনুরোধের জন্য session object ব্যবহার করুন
2. **অ্যাসিঙ্ক অপারেশন**: একযোগে অনুরোধের জন্য asyncio কাজে লাগান
3. **ক্যাশিং**: প্রয়োজন অনুযায়ী মডেলের প্রতিক্রিয়া ক্যাশ করুন
4. **পর্যবেক্ষণ**: প্রতিক্রিয়ার সময় নজরে রাখুন এবং সময়সীমা সমন্বয় করুন

## শেখার ফলাফল

এই নমুনাটি সম্পন্ন করার পর আপনি বুঝতে পারবেন:
- Foundry Local-এর সঙ্গে সরাসরি REST API ইন্টিগ্রেশন
- কাস্টম HTTP ক্লায়েন্ট বাস্তবায়নের পদ্ধতি
- প্রোডাকশন-প্রস্তুত ত্রুটি পরিচালনা ও পর্যবেক্ষণ
- Microsoft Foundry Local পরিষেবা আর্কিটেকচার
- স্থানীয় AI পরিষেবার পারফরম্যান্স অপ্টিমাইজেশনের কৌশল

## পরবর্তী ধাপ

- নমুনা 08 দেখুন: Windows 11 চ্যাট অ্যাপ্লিকেশন
- নমুনা 09 ব্যবহার করে দেখুন: মাল্টি-এজেন্ট অর্কেস্ট্রেশন
- নমুনা 10 শিখুন: টুলস ইন্টিগ্রেশন হিসেবে Foundry Local

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->