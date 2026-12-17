# সেশন ৬ নমুনা: টুল হিসেবে মডেল

এই নমুনায় একটি ন্যূনতম রাউটার + টুল রেজিস্ট্রি তৈরি করা হয়েছে, যা ব্যবহারকারীর প্রম্পটের ভিত্তিতে একটি মডেল নির্বাচন করে এবং Foundry Local-এর OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্টে কল করে।

## ফাইলসমূহ
- `router.py`: সাধারণ রেজিস্ট্রি এবং হিউরিস্টিক রাউটিং; এন্ডপয়েন্ট শনাক্তকরণ + স্বাস্থ্য পরীক্ষা।

## চালান (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## নোট
- রাউটারটি কনফিগার করা ক্যাটালগের প্রতিটি মডেল লোড করে, তার ভ্যারিয়েন্ট ID শনাক্ত করে, ঐচ্ছিক SDK ওয়েব পরিষেবা চালু করে এবং ওই ID ব্যবহার করে অনুরোধ রাউট করে।
- পরিবেশ ভেরিয়েবলের মাধ্যমে কনফিগার করুন:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## তথ্যসূত্র
- Foundry Local (জানুন): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- ইনফারেন্স SDK-গুলোর সঙ্গে সমন্বয় করুন: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->