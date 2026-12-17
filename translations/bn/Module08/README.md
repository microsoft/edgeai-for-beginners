# মডিউল ০৮: Microsoft Foundry Local হাতে-কলমে — সম্পূর্ণ ডেভেলপার টুলকিট

## সংক্ষিপ্ত পরিচিতি

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) এজ AI ডেভেলপমেন্টের পরবর্তী প্রজন্মের প্রতিনিধিত্ব করে। এটি ডেভেলপারদের Azure AI Foundry-এর সঙ্গে নির্বিঘ্ন সংযোগ বজায় রেখে স্থানীয়ভাবে AI অ্যাপ্লিকেশন তৈরি, ডেপ্লয় ও স্কেল করার শক্তিশালী সরঞ্জাম দেয়। এই মডিউলে Foundry Local-এর ইনস্টলেশন থেকে শুরু করে উন্নত এজেন্ট ডেভেলপমেন্ট পর্যন্ত বিস্তারিত আলোচনা করা হয়েছে।

**মূল প্রযুক্তি:**
- Microsoft Foundry Local CLI ও SDK
- Azure AI Foundry ইন্টিগ্রেশন
- ডিভাইসে মডেল ইনফারেন্স
- স্থানীয় মডেল ক্যাশিং ও অপ্টিমাইজেশন
- এজেন্ট-ভিত্তিক আর্কিটেকচার

## শেখার লক্ষ্য

এই মডিউল সম্পন্ন করার পর আপনি পারবেন:

- **Foundry Local-এ দক্ষতা অর্জন**: Windows 11 ডেভেলপমেন্টের জন্য ইনস্টল, কনফিগার ও অপ্টিমাইজ করতে
- **বিভিন্ন মডেল ডেপ্লয় করতে**: CLI কমান্ড ব্যবহার করে স্থানীয়ভাবে phi, qwen, deepseek ও GPT মডেল চালাতে
- **প্রোডাকশন সমাধান তৈরি করতে**: উন্নত প্রম্পট ইঞ্জিনিয়ারিং ও ডেটা ইন্টিগ্রেশনসহ AI অ্যাপ্লিকেশন তৈরি করতে
- **ওপেন-সোর্স ইকোসিস্টেম কাজে লাগাতে**: Hugging Face মডেল ও কমিউনিটির অবদান ইন্টিগ্রেট করতে
- **AI এজেন্ট তৈরি করতে**: গ্রাউন্ডিং ও অর্কেস্ট্রেশন সক্ষমতাসহ বুদ্ধিমান এজেন্ট তৈরি করতে
- **এন্টারপ্রাইজ প্যাটার্ন বাস্তবায়ন করতে**: প্রোডাকশনে ডেপ্লয় করার জন্য মডিউলার, স্কেলযোগ্য AI সমাধান তৈরি করতে

## সেশনের কাঠামো

### [১: Foundry Local দিয়ে শুরু করা](./01.FoundryLocalSetup.md)
**মূল বিষয়**: ইনস্টলেশন, CLI সেটআপ, মডেল ডেপ্লয়মেন্ট ও হার্ডওয়্যার অপ্টিমাইজেশন

**আলোচ্য বিষয়**: সম্পূর্ণ ইনস্টলেশন • CLI কমান্ড • মডেল ক্যাশিং • হার্ডওয়্যার অ্যাক্সিলারেশন • একাধিক মডেল ডেপ্লয়মেন্ট

**নমুনা**: [REST Chat Quickstart](./samples/01/README.md) • [OpenAI SDK ইন্টিগ্রেশন](./samples/02/README.md) • [মডেল খোঁজা ও বেঞ্চমার্কিং](./samples/03/README.md)

**সময়কাল**: ২-৩ ঘণ্টা | **স্তর**: শিক্ষানবিশ

---

### [২: Azure AI Foundry দিয়ে AI সমাধান তৈরি](./02.AzureAIFoundryIntegration.md)
**মূল বিষয়**: উন্নত প্রম্পট ইঞ্জিনিয়ারিং, ডেটা ইন্টিগ্রেশন ও ক্লাউড সংযোগ

**আলোচ্য বিষয়**: প্রম্পট ইঞ্জিনিয়ারিং • ডেটা ইন্টিগ্রেশন • Azure ওয়ার্কফ্লো • পারফরম্যান্স অপ্টিমাইজেশন • মনিটরিং

**নমুনা**: [Chainlit RAG অ্যাপ্লিকেশন](./samples/04/README.md)

**সময়কাল**: ২-৩ ঘণ্টা | **স্তর**: মধ্যবর্তী

---

### [৩: Foundry Local-এর ওপেন-সোর্স মডেল](./03.OpenSourceModels.md)
**মূল বিষয়**: Hugging Face ইন্টিগ্রেশন, BYOM কৌশল ও কমিউনিটি মডেল

**আলোচ্য বিষয়**: HuggingFace ইন্টিগ্রেশন • নিজের মডেল নিয়ে আসুন • Model Mondays-এর অন্তর্দৃষ্টি • কমিউনিটির অবদান • মডেল নির্বাচন

**নমুনা**: [মাল্টি-এজেন্ট অর্কেস্ট্রেশন](./samples/05/README.md)

**সময়কাল**: ২-৩ ঘণ্টা | **স্তর**: মধ্যবর্তী

---

### [৪: অত্যাধুনিক মডেল অন্বেষণ](./04.CuttingEdgeModels.md)
**মূল বিষয়**: LLM বনাম SLM, EdgeAI বাস্তবায়ন ও উন্নত ডেমো

**আলোচ্য বিষয়**: মডেলের তুলনা • এজ বনাম ক্লাউড ইনফারেন্স • Phi + ONNX Runtime • Chainlit RAG অ্যাপ • WebGPU অপ্টিমাইজেশন

**নমুনা**: [মডেল-অ্যাজ-টুলস রাউটার](./samples/06/README.md)

**সময়কাল**: ৩-৪ ঘণ্টা | **স্তর**: উন্নত

---

### [৫: দ্রুত AI-চালিত এজেন্ট তৈরি](./05.AIPoweredAgents.md)
**মূল বিষয়**: এজেন্ট আর্কিটেকচার, সিস্টেম প্রম্পট, গ্রাউন্ডিং ও অর্কেস্ট্রেশন

**আলোচ্য বিষয়**: এজেন্ট ডিজাইন প্যাটার্ন • সিস্টেম প্রম্পট ইঞ্জিনিয়ারিং • গ্রাউন্ডিং কৌশল • মাল্টি-এজেন্ট সিস্টেম • প্রোডাকশন ডেপ্লয়মেন্ট

**নমুনা**: [মাল্টি-এজেন্ট অর্কেস্ট্রেশন](./samples/05/README.md) • [উন্নত মাল্টি-এজেন্ট সিস্টেম](./samples/09/README.md)

**সময়কাল**: ৩-৪ ঘণ্টা | **স্তর**: উন্নত

---

### [৬: Foundry Local — মডেলকে টুল হিসেবে ব্যবহার](./06.ModelsAsTools.md)
**মূল বিষয়**: মডিউলার AI সমাধান, এন্টারপ্রাইজ পর্যায়ে স্কেলিং ও প্রোডাকশন প্যাটার্ন

**আলোচ্য বিষয়**: মডেলকে টুল হিসেবে ব্যবহার • ডিভাইসে ডেপ্লয়মেন্ট • SDK/API ইন্টিগ্রেশন • এন্টারপ্রাইজ আর্কিটেকচার • স্কেলিং কৌশল

**নমুনা**: [মডেল-অ্যাজ-টুলস রাউটার](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

**সময়কাল**: ৩-৪ ঘণ্টা | **স্তর**: বিশেষজ্ঞ

---

### [৭: সরাসরি API ইন্টিগ্রেশন প্যাটার্ন](./samples/07/README.md)
**মূল বিষয়**: সর্বোচ্চ নিয়ন্ত্রণের জন্য SDK নির্ভরতা ছাড়া সরাসরি REST API ইন্টিগ্রেশন

**আলোচ্য বিষয়**: HTTP ক্লায়েন্ট বাস্তবায়ন • কাস্টম অথেনটিকেশন • মডেলের স্বাস্থ্য পর্যবেক্ষণ • স্ট্রিমিং প্রতিক্রিয়া • প্রোডাকশনে ত্রুটি ব্যবস্থাপনা

**নমুনা**: [সরাসরি API ক্লায়েন্ট](./samples/07/README.md)

**সময়কাল**: ২-৩ ঘণ্টা | **স্তর**: মধ্যবর্তী

---

### [৮: Windows 11-এর নেটিভ চ্যাট অ্যাপ্লিকেশন](./samples/08/README.md)
**মূল বিষয়**: Foundry Local ইন্টিগ্রেশনসহ আধুনিক নেটিভ চ্যাট অ্যাপ্লিকেশন তৈরি

**আলোচ্য বিষয়**: Electron ডেভেলপমেন্ট • Fluent Design System • নেটিভ Windows ইন্টিগ্রেশন • রিয়েল-টাইম স্ট্রিমিং • চ্যাট ইন্টারফেস ডিজাইন

**নমুনা**: [Windows 11 চ্যাট অ্যাপ্লিকেশন](./samples/08/README.md)

**সময়কাল**: ৩-৪ ঘণ্টা | **স্তর**: উন্নত

---

### [৯: উন্নত মাল্টি-এজেন্ট অর্কেস্ট্রেশন](./samples/09/README.md)
**মূল বিষয়**: জটিল এজেন্ট সমন্বয়, বিশেষায়িত কাজ বণ্টন ও সহযোগিতামূলক AI ওয়ার্কফ্লো

**আলোচ্য বিষয়**: বুদ্ধিমান এজেন্ট সমন্বয় • ফাংশন কলিং প্যাটার্ন • এজেন্টগুলোর মধ্যে যোগাযোগ • ওয়ার্কফ্লো অর্কেস্ট্রেশন • গুণমান নিশ্চিতকরণ পদ্ধতি

**নমুনা**: [উন্নত মাল্টি-এজেন্ট সিস্টেম](./samples/09/README.md)

**সময়কাল**: ৪-৫ ঘণ্টা | **স্তর**: বিশেষজ্ঞ

---

### [১০: Foundry Local-কে টুলস ফ্রেমওয়ার্ক হিসেবে ব্যবহার](./samples/10/README.md)
**মূল বিষয়**: বিদ্যমান অ্যাপ্লিকেশন ও ফ্রেমওয়ার্কে Foundry Local ইন্টিগ্রেট করার জন্য টুল-প্রথম আর্কিটেকচার

**আলোচ্য বিষয়**: LangChain ইন্টিগ্রেশন • Semantic Kernel ফাংশন • REST API ফ্রেমওয়ার্ক • CLI টুল • Jupyter ইন্টিগ্রেশন • প্রোডাকশন ডেপ্লয়মেন্ট প্যাটার্ন

**নমুনা**: [Foundry Tools Framework](./samples/10/README.md)

**সময়কাল**: ৪-৫ ঘণ্টা | **স্তর**: বিশেষজ্ঞ

## পূর্বশর্ত

Foundry Local ডিফল্টভাবে একটি ডায়নামিক পোর্ট নির্ধারণ করে। v2 ব্যবহার করা Python নমুনাগুলো
SDK-এর ঐচ্ছিক HTTP পরিষেবা চালু করে এবং সেখান থেকে URL পড়ে `manager.urls`থেকে; বাইরের
ক্লায়েন্টের পোর্টটি প্রয়োজন হতে পারে, যা `foundry server status`.

### সিস্টেমের প্রয়োজনীয়তা
- **অপারেটিং সিস্টেম**: Windows 11 (22H2 বা পরবর্তী সংস্করণ)
- **মেমরি**: 16GB RAM (বড় মডেলের জন্য 32GB সুপারিশ করা হয়)
- **স্টোরেজ**: মডেল ক্যাশিংয়ের জন্য 50GB খালি জায়গা
- **হার্ডওয়্যার**: NPU-সক্ষম ডিভাইস সুপারিশ করা হয় (Copilot+ PC), GPU ঐচ্ছিক
- **নেটওয়ার্ক**: প্রাথমিক মডেল ডাউনলোডের জন্য উচ্চগতির ইন্টারনেট

### ডেভেলপমেন্ট পরিবেশ
- AI Toolkit এক্সটেনশনসহ Visual Studio Code
- Python 3.11–3.13 এবং pip (শেয়ার করা Module08 requirements-এর সঙ্গে সামঞ্জস্যপূর্ণ)
- ভার্সন নিয়ন্ত্রণের জন্য Git
- PowerShell বা Command Prompt
- Azure CLI (ক্লাউড ইন্টিগ্রেশনের জন্য ঐচ্ছিক)

### জ্ঞানগত পূর্বশর্ত
- AI সম্পর্কে প্রাথমিক ধারণা/ML ধারণা
- কমান্ড লাইনে কাজের পরিচিতি
- Python প্রোগ্রামিংয়ের প্রাথমিক জ্ঞান
- REST API-এর ধারণা
- প্রম্পটিং ও মডেল ইনফারেন্স সম্পর্কে প্রাথমিক জ্ঞান

## মডিউলের সময়সূচি

**সব বিভাগের আনুমানিক মোট সময়**: দশটি বিভাগের আনুমানিক সময় যোগ করলে 28-38 ঘণ্টা। কয়েকটি বিভাগে একই নমুনা পুনর্ব্যবহার করা হয়েছে, তাই এই যোগফল প্রতিটি স্বতন্ত্র নমুনা একবার করে সম্পন্ন করার সময় নির্দেশ করে না।

| সেশন | মূল বিষয় | নমুনা | সময় | জটিলতা |
|---------|------------|---------|------|------------|
|  1 | সেটআপ ও মৌলিক বিষয় | 01, 02, 03 | ২-৩ ঘণ্টা | শিক্ষানবিশ |
|  2 | AI সমাধান | 04 | ২-৩ ঘণ্টা | মধ্যবর্তী |
|  3 | ওপেন সোর্স | 05 | ২-৩ ঘণ্টা | মধ্যবর্তী |
|  4 | উন্নত মডেল | 06 | ৩-৪ ঘণ্টা | উন্নত |
|  5 | AI এজেন্ট | 05, 09 | ৩-৪ ঘণ্টা | উন্নত |
|  6 | এন্টারপ্রাইজ টুল | 06, 10 | ৩-৪ ঘণ্টা | বিশেষজ্ঞ |
|  7 | সরাসরি API ইন্টিগ্রেশন | 07 | ২-৩ ঘণ্টা | মধ্যবর্তী |
|  8 | Windows 11 চ্যাট অ্যাপ | 08 | ৩-৪ ঘণ্টা | উন্নত |
|  9 | উন্নত মাল্টি-এজেন্ট | 09 | ৪-৫ ঘণ্টা | বিশেষজ্ঞ |
| 10 | টুলস ফ্রেমওয়ার্ক | 10 | ৪-৫ ঘণ্টা | বিশেষজ্ঞ |

## গুরুত্বপূর্ণ রিসোর্স

**অফিশিয়াল ডকুমেন্টেশন:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - সোর্স কোড ও অফিশিয়াল নমুনা
- [Azure AI Foundry ডকুমেন্টেশন](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - সম্পূর্ণ সেটআপ ও ব্যবহারবিধি
- [Model Mondays সিরিজ](https://aka.ms/model-mondays) - সাপ্তাহিক মডেল পরিচিতি ও টিউটোরিয়াল

**কমিউনিটি ও সহায়তা:**
- [Foundry Local আলোচনা](https://github.com/microsoft/Foundry-Local/discussions) - কমিউনিটির প্রশ্নোত্তর ও ফিচার অনুরোধ
- [Microsoft AI Developer Community](https://techcommunity.microsoft.com/category/artificialintelligence) - সাম্প্রতিক খবর ও সর্বোত্তম অনুশীলন

## শেখার ফলাফল

এই মডিউল সম্পন্ন করার পর আপনি সক্ষম হবেন:

### প্রযুক্তিগত দক্ষতা
- **ডেপ্লয় ও পরিচালনা**: ডেভেলপমেন্ট ও প্রোডাকশন পরিবেশে Foundry Local ইনস্টলেশন
- **মডেল ইন্টিগ্রেট**: Microsoft, Hugging Face ও কমিউনিটির বিভিন্ন উৎসের মডেল পরিবারের সঙ্গে নির্বিঘ্নে কাজ করা
- **অ্যাপ্লিকেশন তৈরি**: উন্নত বৈশিষ্ট্য ও অপ্টিমাইজেশনসহ প্রোডাকশন-প্রস্তুত AI অ্যাপ্লিকেশন তৈরি করা
- **এজেন্ট তৈরি**: গ্রাউন্ডিং, যুক্তি প্রয়োগ ও টুল ইন্টিগ্রেশনসহ উন্নত AI এজেন্ট বাস্তবায়ন করা

### কৌশলগত উপলব্ধি
- **আর্কিটেকচার-সংক্রান্ত সিদ্ধান্ত**: স্থানীয় ও ক্লাউড ডেপ্লয়মেন্টের মধ্যে অবগত সিদ্ধান্ত নেওয়া
- **পারফরম্যান্স অপ্টিমাইজেশন**: বিভিন্ন হার্ডওয়্যার কনফিগারেশনে ইনফারেন্স পারফরম্যান্স অপ্টিমাইজ করা
- **এন্টারপ্রাইজ পর্যায়ে স্কেলিং**: স্থানীয় প্রোটোটাইপ থেকে এন্টারপ্রাইজ ডেপ্লয়মেন্ট পর্যন্ত স্কেল করা যায় এমন অ্যাপ্লিকেশন ডিজাইন করা
- **গোপনীয়তা ও নিরাপত্তা**: স্থানীয় ইনফারেন্সের মাধ্যমে গোপনীয়তা-সুরক্ষাকারী AI সমাধান বাস্তবায়ন করা

### উদ্ভাবনী সক্ষমতা
- **দ্রুত প্রোটোটাইপ তৈরি**: সব 10টি নমুনা প্যাটার্নে দ্রুত AI অ্যাপ্লিকেশনের ধারণা তৈরি ও পরীক্ষা করা
- **কমিউনিটির সঙ্গে সংযোগ**: ওপেন-সোর্স মডেল কাজে লাগানো এবং ইকোসিস্টেমে অবদান রাখা
- **উন্নত প্যাটার্ন**: RAG, এজেন্ট ও টুল ইন্টিগ্রেশনসহ অত্যাধুনিক AI প্যাটার্ন বাস্তবায়ন করা
- **ফ্রেমওয়ার্কে দক্ষতা**: LangChain, Semantic Kernel, Chainlit ও Electron-এর সঙ্গে বিশেষজ্ঞ-পর্যায়ের ইন্টিগ্রেশন
- **প্রোডাকশনে ডেপ্লয়মেন্ট**: স্থানীয় প্রোটোটাইপ থেকে এন্টারপ্রাইজ সিস্টেম পর্যন্ত স্কেলযোগ্য AI সমাধান ডেপ্লয় করা
- **ভবিষ্যৎ-প্রস্তুত ডেভেলপমেন্ট**: উদীয়মান AI প্রযুক্তি ও প্যাটার্নের জন্য প্রস্তুত অ্যাপ্লিকেশন তৈরি করা

## শুরু করুন

1. **পরিবেশ সেটআপ**: প্রস্তাবিত হার্ডওয়্যারসহ Windows 11 নিশ্চিত করুন (পূর্বশর্ত দেখুন)
2. **Foundry Local ইনস্টল করুন**: সম্পূর্ণ ইনস্টলেশন ও কনফিগারেশনের জন্য সেশন 1 অনুসরণ করুন
3. **নমুনা 01 চালান**: সেটআপ যাচাই করতে REST API-এর প্রাথমিক ইন্টিগ্রেশন দিয়ে শুরু করুন
4. **নমুনাগুলো ধাপে ধাপে সম্পন্ন করুন**: সম্পূর্ণ দক্ষতা অর্জনের জন্য 01-10 নমুনা সম্পন্ন করুন

## সাফল্যের পরিমাপক

সব 10টি বিস্তারিত নমুনায় আপনার অগ্রগতি অনুসরণ করুন:

### ভিত্তি পর্যায় (নমুনা 01-03)
- [ ] Foundry Local সফলভাবে ইনস্টল ও কনফিগার করুন
- [ ] REST API ইন্টিগ্রেশন সম্পন্ন করুন (নমুনা 01)
- [ ] OpenAI SDK-এর সঙ্গে সামঞ্জস্য বাস্তবায়ন করুন (নমুনা 02)
- [ ] মডেল খোঁজা ও বেঞ্চমার্কিং সম্পন্ন করুন (নমুনা 03)

### অ্যাপ্লিকেশন পর্যায় (নমুনা 04-06)
- [ ] অন্তত 4টি ভিন্ন মডেল পরিবার ডেপ্লয় ও চালান
- [ ] কার্যকর RAG চ্যাট অ্যাপ্লিকেশন তৈরি করুন (নমুনা 04)
- [ ] মাল্টি-এজেন্ট অর্কেস্ট্রেশন সিস্টেম তৈরি করুন (নমুনা 05)
- [ ] বুদ্ধিমান মডেল রাউটিং বাস্তবায়ন করুন (নমুনা 06)

### উন্নত ইন্টিগ্রেশন পর্যায় (নমুনা 07-10)
- [ ] প্রোডাকশন-প্রস্তুত API ক্লায়েন্ট তৈরি করুন (নমুনা 07)
- [ ] Windows 11-এর নেটিভ চ্যাট অ্যাপ্লিকেশন তৈরি করুন (নমুনা 08)
- [ ] উন্নত মাল্টি-এজেন্ট সিস্টেম বাস্তবায়ন করুন (নমুনা 09)
- [ ] সম্পূর্ণ টুলস ফ্রেমওয়ার্ক তৈরি করুন (নমুনা 10)

### দক্ষতার নির্দেশক
- [ ] ত্রুটি ছাড়া সফলভাবে সব 10টি নমুনা চালান
- [ ] নির্দিষ্ট ব্যবহারের ক্ষেত্রে অন্তত 3টি নমুনা কাস্টমাইজ করুন
- [ ] প্রোডাকশন-সদৃশ পরিবেশে 2 বা তার বেশি নমুনা ডেপ্লয় করুন
- [ ] নমুনা কোডে উন্নতি বা সম্প্রসারণে অবদান রাখুন
- [ ] ব্যক্তিগত প্রকল্পে Foundry Local-এর প্যাটার্ন ইন্টিগ্রেট করুন/পেশাগত প্রকল্প

## দ্রুত শুরু করার নির্দেশিকা — সব 10টি নমুনা

### পরিবেশ সেটআপ (সব নমুনার জন্য আবশ্যক)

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

### মূল ভিত্তি-নমুনা (01-06)

**নমুনা 01: REST Chat Quickstart**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**নমুনা 02: OpenAI SDK ইন্টিগ্রেশন**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**নমুনা 03: মডেল খোঁজা ও বেঞ্চমার্কিং**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**নমুনা 04: Chainlit RAG অ্যাপ্লিকেশন**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**নমুনা 05: মাল্টি-এজেন্ট অর্কেস্ট্রেশন**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**নমুনা 06: মডেল-অ্যাজ-টুলস রাউটার**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### উন্নত ইন্টিগ্রেশন নমুনা (07-10)

**নমুনা 07: সরাসরি API ক্লায়েন্ট**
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

**নমুনা 08: Windows 11 চ্যাট অ্যাপ্লিকেশন**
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

**নমুনা 09: উন্নত মাল্টি-এজেন্ট সিস্টেম**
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

**নমুনা ১০: Foundry Tools Framework**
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

### সাধারণ সমস্যার সমাধান

**Foundry Local সংযোগজনিত ত্রুটি**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**মডেল লোড করার সমস্যা**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**নির্ভরতা-সংক্রান্ত সমস্যা**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## সারসংক্ষেপ

এই মডিউলটি এজ AI উন্নয়নের অত্যাধুনিক দিককে তুলে ধরে, যেখানে Microsoft-এর এন্টারপ্রাইজ-গ্রেড টুলগুলোর সঙ্গে ওপেন-সোর্স ইকোসিস্টেমের নমনীয়তা ও উদ্ভাবনকে একত্র করা হয়েছে। ১০টি বিস্তারিত নমুনার সবকটির মাধ্যমে Foundry Local-এ দক্ষতা অর্জন করলে, আপনি AI অ্যাপ্লিকেশন উন্নয়নের অগ্রভাগে অবস্থান করবেন।

**সম্পূর্ণ শেখার পথ:**
- **ভিত্তি** (নমুনা ০১-০৩): API ইন্টিগ্রেশন এবং মডেল ব্যবস্থাপনা
- **অ্যাপ্লিকেশন** (নমুনা ০৪-০৬): RAG, এজেন্ট এবং বুদ্ধিদীপ্ত রাউটিং 
- **উন্নত** (নমুনা ০৭-১০): প্রোডাকশন ফ্রেমওয়ার্ক এবং এন্টারপ্রাইজ ইন্টিগ্রেশন

Azure OpenAI ইন্টিগ্রেশনের জন্য (সেশন ২)— প্রয়োজনীয় পরিবেশ ভেরিয়েবল এবং API সংস্করণ সেটিংসের জন্য প্রতিটি নমুনার README ফাইল দেখুন।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->