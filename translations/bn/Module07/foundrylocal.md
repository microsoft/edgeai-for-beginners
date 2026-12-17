# Windows ও Mac-এ Foundry Local

এই নির্দেশিকায় Windows ও Mac-এ Microsoft Foundry Local ইনস্টল, চালানো এবং একীভূত করার পদ্ধতি দেখানো হয়েছে। সমস্ত ধাপ ও কমান্ড Microsoft Learn-এর নথির সঙ্গে যাচাই করা হয়েছে।

- শুরু করুন: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- আর্কিটেকচার: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI রেফারেন্স: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK একীভূত করুন: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF মডেল কম্পাইল করুন (নিজের মডেল আনুন (BYOM)): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: স্থানীয় নাকি ক্লাউড: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) ইনস্টল / Windows-এ আপগ্রেড

- ইনস্টল করুন:
```cmd
winget install Microsoft.FoundryLocal
```
- আপগ্রেড:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- সংস্করণ যাচাই:
```cmd
foundry --version
```
     
**ইনস্টল / Mac**

**macOS**: 
একটি টার্মিনাল খুলুন এবং নিম্নলিখিত কমান্ডটি চালান:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI-এর প্রাথমিক বিষয় (তিনটি বিভাগ)

- মডেল:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- পরিষেবা:
```cmd
foundry server --help
foundry server status
foundry status
```
- ক্যাশে:
```cmd
foundry cache --help
foundry cache list
```

নোট:
- পরিষেবাটি OpenAI-সামঞ্জস্যপূর্ণ REST API প্রদান করে। এন্ডপয়েন্টের পোর্ট গতিশীলভাবে নির্ধারিত হয়; এটি খুঁজে পেতে `foundry server status` ব্যবহার করুন।
- সহজে ব্যবহারের জন্য SDK ব্যবহার করুন; সমর্থিত ক্ষেত্রে এগুলো স্বয়ংক্রিয়ভাবে এন্ডপয়েন্ট শনাক্ত করে।
- Windows Foundry Local v2.5.0-এ small-chat অ্যালিয়াসটি `qwen3-0.6b` এতে রূপান্তরিত হয় `qwen3-0.6b-generic-cpu:4`. CLI-এর সঙ্গে অ্যালিয়াসটি ব্যবহার করুন এবং OpenAI-সামঞ্জস্যপূর্ণ অনুরোধে সমাধান হওয়া ভ্যারিয়েন্ট ID ব্যবহার করুন। ক্যাটালগের এন্ট্রি ও ব্যবহারযোগ্য ভ্যারিয়েন্ট ডিভাইস, হার্ডওয়্যার এবং ক্যাটালগের উপলভ্যতার ওপর নির্ভর করে; লক্ষ্য `foundry model list` কম্পিউটারে যাচাই করুন।
- দেখুন [Foundry Local v2.5.0-এর রিলিজ নোট](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK-এর দ্রুত শুরু নির্দেশিকা](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)এবং [SDK-এর বর্তমান রেফারেন্স।](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) স্থানীয় এন্ডপয়েন্ট শনাক্ত করুন (গতিশীল পোর্ট)

পরিষেবা প্রতিবার শুরু হলে Foundry Local একটি গতিশীল পোর্ট নির্ধারণ করে:
```cmd
foundry server status
```
প্রদর্শিত `http://localhost:<PORT>` আপনার `base_url` OpenAI-সামঞ্জস্যপূর্ণ পাথসহ ব্যবহার করুন (উদাহরণস্বরূপ, `/v1/chat/completions`).

## 4) OpenAI Python SDK দিয়ে দ্রুত পরীক্ষা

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
তথ্যসূত্র:
- SDK একীভূতকরণ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) নিজের মডেল আনুন (Olive দিয়ে কম্পাইল করুন)

ক্যাটালগে নেই এমন কোনো মডেল প্রয়োজন হলে, Olive ব্যবহার করে Foundry Local-এর জন্য সেটিকে ONNX-এ কম্পাইল করুন।

উচ্চ-স্তরের ধাপসমূহ (ধাপগুলোর জন্য নথি দেখুন):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
নথি:
- BYOM কম্পাইল: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) সমস্যা সমাধান

- পরিষেবার অবস্থা ও লগ পরীক্ষা করুন:
```cmd
foundry server status
foundry status
```
- ক্যাশে পরিষ্কার করুন বা অন্য স্থানে সরান:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- সর্বশেষ প্রিভিউতে আপডেট করুন:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Windows Developer Experience সম্পর্কিত

- Foundry Local ও Windows ML-সহ Windows-এ স্থানীয় ও ক্লাউড AI-এর বিকল্পগুলো:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Local-সহ VS Code AI Toolkit (ব্যবহার করুন `foundry server status` চ্যাট এন্ডপয়েন্ট URL পেতে):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[পরবর্তী Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->