# সেশন ৫ নমুনা: মাল্টি-এজেন্ট অর্কেস্ট্রেশন

এই নমুনায় Foundry Local-এর OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্ট ব্যবহার করে সমন্বয়কারী + বিশেষজ্ঞদের প্যাটার্ন দেখানো হয়েছে।

## চালান (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK ডিফল্ট `qwen3-0.6b` মডেলটি ডাউনলোড ও লোড করে, তারপর এর ঐচ্ছিক HTTP পরিষেবা চালু করে।

## সমস্যা সমাধান
- VS Code যদি `import specialists` অমীমাংসিত `coordinator.py`-এ দেখায়, তাহলে মডিউল হিসেবে চালান এবং ইন্টারপ্রেটারটি যে পথে নির্দেশ করছে তা নিশ্চিত করুন `Module08/.venv`:
	- চালান: `python -m samples.05.agents.coordinator`
	- ইন্টারপ্রেটার নির্বাচন করুন: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## তথ্যসূত্র
- Foundry Local (জানুন): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents-এর সারসংক্ষেপ: https://learn.microsoft.com/azure/ai-services/agents/overview
- ফাংশন কলিং নমুনা (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->