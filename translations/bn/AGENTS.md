# AGENTS.md

> **EdgeAI for Beginners-এ অবদানকারীদের জন্য ডেভেলপার নির্দেশিকা**
> 
> এই নথিতে এই রিপোজিটরিতে কাজ করা ডেভেলপার, AI এজেন্ট এবং অবদানকারীদের জন্য বিস্তারিত তথ্য রয়েছে। এতে সেটআপ, ডেভেলপমেন্ট ওয়ার্কফ্লো, পরীক্ষা এবং সর্বোত্তম অনুশীলন অন্তর্ভুক্ত রয়েছে।
> 
> **সর্বশেষ হালনাগাদ**: ১২ ডিসেম্বর, ২০২৬ | **নথির সংস্করণ**: 3.1

## সূচিপত্র

- [প্রকল্পের সারসংক্ষেপ](#project-overview)
- [রিপোজিটরির কাঠামো](#repository-structure)
- [পূর্বশর্ত](#prerequisites)
- [সেটআপ কমান্ড](#setup-commands)
- [ডেভেলপমেন্ট ওয়ার্কফ্লো](#development-workflow)
- [পরীক্ষার নির্দেশনা](#testing-instructions)
- [কোড স্টাইল নির্দেশিকা](#code-style-guidelines)
- [পুল রিকোয়েস্ট নির্দেশিকা](#pull-request-guidelines)
- [অনুবাদ ব্যবস্থা](#translation-system)
- [Foundry Local ইন্টিগ্রেশন](#foundry-local-integration)
- [বিল্ড ও ডেপ্লয়মেন্ট](#build-and-deployment)
- [সাধারণ সমস্যা ও সমাধান](#common-issues-and-troubleshooting)
- [অতিরিক্ত রিসোর্স](#additional-resources)
- [প্রকল্প-নির্দিষ্ট নোট](#project-specific-notes)
- [সাহায্য নিন](#getting-help)

## প্রকল্পের সারসংক্ষেপ

EdgeAI for Beginners হলো একটি বিস্তৃত শিক্ষামূলক রিপোজিটরি, যেখানে Small Language Models ব্যবহার করে Edge AI ডেভেলপমেন্ট শেখানো হয় (SLM). এই কোর্সে EdgeAI-এর মৌলিক বিষয়, মডেল ডেপ্লয়মেন্ট, অপ্টিমাইজেশন কৌশল এবং Microsoft Foundry Local ও বিভিন্ন AI ফ্রেমওয়ার্ক ব্যবহার করে প্রোডাকশন-প্রস্তুত বাস্তবায়ন অন্তর্ভুক্ত রয়েছে।

**মূল প্রযুক্তি:**
- সাধারণ নমুনার জন্য Python 3.8+; Foundry Local SDK নমুনার জন্য Python 3.11+
- .NET C# (AI/ML নমুনা)
- JavaScript/Node.js ও Electron (ডেস্কটপ অ্যাপ্লিকেশনের জন্য)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI ফ্রেমওয়ার্ক: LangChain, Semantic Kernel, Chainlit
- মডেল অপ্টিমাইজেশন: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**রিপোজিটরির ধরন:** ৮টি মডিউল ও ১০টি বিস্তৃত নমুনা অ্যাপ্লিকেশনসহ শিক্ষামূলক কনটেন্ট রিপোজিটরি

**আর্কিটেকচার:** এজ AI ডেপ্লয়মেন্টের ধরন দেখানো ব্যবহারিক নমুনাসহ বহু-মডিউলের শেখার পথ

## রিপোজিটরির কাঠামো

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## পূর্বশর্ত

### প্রয়োজনীয় টুল

- **Python 3.11+** - Foundry Local SDK 2.5.0 নমুনার জন্য; অন্য উদাহরণগুলোর নিজস্ব প্রয়োজনীয়তা থাকতে পারে
- **Node.js 16+** - Electron নমুনা অ্যাপ্লিকেশনের জন্য
- **Git** - সংস্করণ নিয়ন্ত্রণের জন্য
- **Microsoft Foundry Local** - স্থানীয়ভাবে AI মডেল চালানোর জন্য

### প্রস্তাবিত টুল

- **Visual Studio Code** - Python, Jupyter এবং Pylance এক্সটেনশনসহ
- **Windows Terminal** - কমান্ড-লাইন ব্যবহারের উন্নত অভিজ্ঞতার জন্য (Windows ব্যবহারকারীদের জন্য)
- **Docker** - কনটেইনারভিত্তিক ডেভেলপমেন্টের জন্য (ঐচ্ছিক)

### সিস্টেমের প্রয়োজনীয়তা

- **RAM**: সর্বনিম্ন ৮GB; একাধিক মডেলের পরিস্থিতিতে ১৬GB বা তার বেশি সুপারিশ করা হয়
- **স্টোরেজ**: মডেল ও নির্ভরতার জন্য ১০GB বা তার বেশি খালি জায়গা
- **OS**: Windows 10/11, macOS 11+ অথবা Linux (Ubuntu 20.04+)
- **হার্ডওয়্যার**: AVX2 সমর্থনযুক্ত CPU; GPU (CUDA, Qualcomm NPU) ঐচ্ছিক, তবে সুপারিশ করা হয়

### প্রয়োজনীয় জ্ঞান

- Python প্রোগ্রামিং সম্পর্কে প্রাথমিক ধারণা
- কমান্ড-লাইন ইন্টারফেসের সঙ্গে পরিচিতি
- AI/ML ধারণা সম্পর্কে বোঝাপড়া (নমুনা ডেভেলপমেন্টের জন্য)
- Git ওয়ার্কফ্লো এবং পুল রিকোয়েস্ট প্রক্রিয়া

## সেটআপ কমান্ড

### রিপোজিটরি সেটআপ

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python নমুনা সেটআপ (Module08 ও Workshop নমুনা)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Node.js নমুনা সেটআপ (নমুনা 08 - Windows Chat অ্যাপ)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Foundry Local সেটআপ

নমুনাগুলো চালাতে Foundry Local প্রয়োজন। অফিসিয়াল রিপোজিটরি থেকে ডাউনলোড ও ইনস্টল করুন:

**ইনস্টলেশন:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **ম্যানুয়াল**: ডাউনলোড করুন [রিলিজ পৃষ্ঠা থেকে](https://github.com/microsoft/Foundry-Local/releases)

**দ্রুত শুরু:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**দ্রষ্টব্য**: Foundry Local আপনার হার্ডওয়্যারের জন্য স্বয়ংক্রিয়ভাবে সেরা মডেল ভ্যারিয়েন্ট নির্বাচন করে (CUDA GPU, Qualcomm NPU অথবা CPU).

### সাধারণ উপলভ্যতার (GA) অবস্থা ও API নির্দেশনা

- Microsoft Foundry Local-কে সাধারণভাবে উপলভ্য ঘোষণা করেছে, তবে ধরে নেবেন না যে প্রতিটি SDK বা টুলের জীবনচক্র একই। 2026-12-13 অনুযায়ী, সর্বশেষ Python প্যাকেজটি `foundry-local-sdk` 2.5.0, PyPI-তে Alpha হিসেবে শ্রেণিবদ্ধ; আগের 1.2.4 প্যাকেজটিও Alpha হিসেবে শ্রেণিবদ্ধ। এই নমুনাগুলোর জন্য নির্দিষ্ট 2.5.0 প্যাকেজটি ব্যবহার করুন, তবে অফিসিয়াল প্যাকেজ মেটাডেটায় GA রিলিজ চিহ্নিত না হওয়া পর্যন্ত এর Python API-কে Alpha হিসেবে বর্ণনা করুন।
- Foundry Local CLI Microsoft Learn-এ Preview হিসেবে চিহ্নিত। সর্বশেষ CLI রিলিজটি `cli-preview-0.14.0`; CLI নির্দেশনাকে GA নয়, Preview হিসেবে বর্ণনা করুন।
- কোর্সের Azure ক্লাউড উদাহরণগুলো সাধারণভাবে উপলভ্য Microsoft Foundry Models v1 OpenAI-সামঞ্জস্যপূর্ণ API ব্যবহার করে। বেস URL সেট করুন `<resource-endpoint>/openai/v1/`; তারিখ-নির্দিষ্ট `api-version` প্যারামিটার যোগ করবেন না। কোর্সে বর্তমানে `azure-ai-projects`ব্যবহার করা হয় না, তাই অব্যবহৃত নির্ভরতা হিসেবে এটি যোগ করবেন না।
- কোর্সের পরিবেশে Python OpenAI ক্লায়েন্টের সর্বনিম্ন সংস্করণ হলো `3.68.0`. requirements ফাইল এবং নোটবুকের ইনস্টল সেলগুলোতে এই সর্বনিম্ন সংস্করণ একই রাখুন।

অফিসিয়াল অবস্থার রেফারেন্স:

- [Foundry Local GA ঘোষণা](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI-তে Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI রেফারেন্স](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API জীবনচক্র](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI-তে OpenAI Python SDK](https://pypi.org/project/openai/)

## ডেভেলপমেন্ট ওয়ার্কফ্লো

### কনটেন্ট ডেভেলপমেন্ট

এই রিপোজিটরিতে মূলত রয়েছে **Markdown শিক্ষামূলক কনটেন্ট**. পরিবর্তন করার সময়:

1. সম্পাদনা করুন `.md` উপযুক্ত মডিউল ডিরেক্টরির ফাইলগুলো
2. বর্তমান ফরম্যাটিং রীতি অনুসরণ করুন
3. নিশ্চিত করুন যে কোড উদাহরণগুলো সঠিক এবং পরীক্ষা করা হয়েছে
4. প্রয়োজন হলে সংশ্লিষ্ট অনূদিত কনটেন্ট হালনাগাদ করুন (অথবা অটোমেশনকে তা করতে দিন)

### নমুনা অ্যাপ্লিকেশন ডেভেলপমেন্ট

Module08-এর Python নমুনার ক্ষেত্রে (নমুনা 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Workshop-এর Python নমুনার ক্ষেত্রে:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Electron নমুনার ক্ষেত্রে (নমুনা 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### নমুনা অ্যাপ্লিকেশন পরীক্ষা

Python নমুনাগুলোর স্বয়ংক্রিয় পরীক্ষা নেই, তবে চালিয়ে যাচাই করা যায়:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron নমুনায় পরীক্ষার অবকাঠামো রয়েছে:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## পরীক্ষার নির্দেশনা

### কনটেন্ট যাচাই

রিপোজিটরিতে স্বয়ংক্রিয় অনুবাদ ওয়ার্কফ্লো ব্যবহৃত হয়। অনুবাদের জন্য ম্যানুয়াল পরীক্ষা প্রয়োজন নেই।

**কনটেন্ট পরিবর্তনের ক্ষেত্রে ম্যানুয়াল যাচাই:**
1. প্রিভিউ করে Markdown রেন্ডারিং পর্যালোচনা করুন `.md` ফাইলগুলো
2. যাচাই করুন যে সব লিংক বৈধ গন্তব্যে নির্দেশ করছে
3. ডকুমেন্টেশনে থাকা কোড স্নিপেট পরীক্ষা করুন
4. ছবিগুলো ঠিকমতো লোড হচ্ছে কি না দেখুন

### নমুনা অ্যাপ্লিকেশন পরীক্ষা

**Module08/নমুনাগুলো/08 (Electron অ্যাপ) ব্যাপক পরীক্ষাব্যবস্থা রয়েছে:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Python নমুনাগুলো ম্যানুয়ালি পরীক্ষা করা উচিত:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## কোড স্টাইল নির্দেশিকা

### Markdown কনটেন্ট

- শিরোনামের স্তরবিন্যাস ধারাবাহিকভাবে ব্যবহার করুন (# শিরোনামের জন্য ## প্রধান বিভাগের জন্য ### উপবিভাগের জন্য)
- ভাষার নির্দেশকসহ কোড ব্লক অন্তর্ভুক্ত করুন: ```python, ```bash, ```javascript
- টেবিল, তালিকা ও জোর দেওয়ার ক্ষেত্রে প্রচলিত ফরম্যাটিং অনুসরণ করুন
- লাইনগুলো পাঠযোগ্য রাখুন (লক্ষ্য রাখুন ~৮০-১০০ অক্ষর, তবে এটি কঠোর নিয়ম নয়)
- অভ্যন্তরীণ রেফারেন্সের জন্য আপেক্ষিক লিংক ব্যবহার করুন

### Python কোড স্টাইল

- PEP 8 রীতি অনুসরণ করুন
- যেখানে উপযুক্ত সেখানে টাইপ হিন্ট ব্যবহার করুন
- ফাংশন ও ক্লাসের জন্য ডকস্ট্রিং লিখুন
- অর্থবহ ভেরিয়েবল নাম ব্যবহার করুন
- ফাংশনগুলোকে নির্দিষ্ট কাজের মধ্যে সীমাবদ্ধ ও সংক্ষিপ্ত রাখুন

### JavaScript/Node.js কোড স্টাইল

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**মূল রীতিনীতি:**
- নমুনা 08-এ ESLint কনফিগারেশন দেওয়া আছে
- কোড ফরম্যাটিংয়ের জন্য Prettier
- আধুনিক ES6+ সিনট্যাক্স ব্যবহার করুন
- কোডবেসের বিদ্যমান রীতি অনুসরণ করুন

## পুল রিকোয়েস্ট নির্দেশিকা

### অবদান রাখার ওয়ার্কফ্লো

1. **রিপোজিটরির ফর্ক তৈরি করুন** এবং এর থেকে একটি নতুন ব্রাঞ্চ তৈরি করুন `main`
2. **আপনার পরিবর্তনগুলো করুন** কোড স্টাইল নির্দেশিকা অনুসরণ করে
3. **ভালোভাবে পরীক্ষা করুন** উপরের পরীক্ষার নির্দেশনা ব্যবহার করে
4. **স্পষ্ট বার্তাসহ কমিট করুন** Conventional Commits ফরম্যাট অনুসরণ করে
5. **আপনার ফর্কে পুশ করুন** এবং একটি পুল রিকোয়েস্ট তৈরি করুন
6. **মতামতের জবাব দিন** পর্যালোচনার সময় রক্ষণাবেক্ষণকারীদের কাছ থেকে পাওয়া

### ব্রাঞ্চের নামকরণের রীতি

- `feature/<module>-<description>` - নতুন বৈশিষ্ট্য বা কনটেন্টের জন্য
- `fix/<module>-<description>` - বাগ সংশোধনের জন্য
- `docs/<description>` - ডকুমেন্টেশন উন্নতির জন্য
- `refactor/<description>` - কোড রিফ্যাক্টরিংয়ের জন্য

### কমিট বার্তার ফরম্যাট

অনুসরণ করুন [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**উদাহরণ:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### শিরোনামের ফরম্যাট
```
[ModuleXX] Brief description of change
```
অথবা
```
[Module08/samples/XX] Description for sample changes
```

### আচরণবিধি

সব অবদানকারীকে অবশ্যই অনুসরণ করতে হবে [Microsoft Open Source আচরণবিধি](https://opensource.microsoft.com/codeofconduct/). অবদান রাখার আগে পড়ে নিন [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) .

### জমা দেওয়ার আগে

**কনটেন্ট পরিবর্তনের ক্ষেত্রে:**
- পরিবর্তিত সব Markdown ফাইলের প্রিভিউ দেখুন
- লিংক ও ছবি কাজ করছে কি না যাচাই করুন
- বানান ও ব্যাকরণের ভুল পরীক্ষা করুন

**নমুনা কোড পরিবর্তনের ক্ষেত্রে (Module08/নমুনাগুলো/08):**
```bash
npm run lint
npm test
```

**Python নমুনা পরিবর্তনের ক্ষেত্রে:**
- নমুনাটি সফলভাবে চলছে কি না পরীক্ষা করুন
- ত্রুটি সামলানোর ব্যবস্থা কাজ করছে কি না যাচাই করুন
- Foundry Local-এর সঙ্গে সামঞ্জস্য পরীক্ষা করুন

### পর্যালোচনা প্রক্রিয়া

- শিক্ষামূলক কনটেন্টের যথার্থতা ও স্পষ্টতা পর্যালোচনা করা হয়
- কোড নমুনার কার্যকারিতা পরীক্ষা করা হয়
- GitHub Actions-এর মাধ্যমে অনুবাদ হালনাগাদ স্বয়ংক্রিয়ভাবে পরিচালিত হয়

## অনুবাদ ব্যবস্থা

**গুরুত্বপূর্ণ:** এই রিপোজিটরিতে GitHub Actions-এর মাধ্যমে স্বয়ংক্রিয় অনুবাদ করা হয়।

- অনুবাদগুলো রয়েছে `/translations/` ডিরেক্টরিতে (৫০টিরও বেশি ভাষায়)
- ওয়ার্কফ্লোর মাধ্যমে স্বয়ংক্রিয়ভাবে `co-op-translator.yml` ওয়ার্কফ্লো
- **অনুবাদ ফাইল ম্যানুয়ালি সম্পাদনা করবেন না** - সেগুলো প্রতিস্থাপিত হয়ে যাবে
- শুধু রুট ও মডিউল ডিরেক্টরির ইংরেজি সোর্স ফাইল সম্পাদনা করুন
- পুশ করার পর অনুবাদগুলো স্বয়ংক্রিয়ভাবে তৈরি হয় `main` ব্রাঞ্চে

## Foundry Local ইন্টিগ্রেশন

Module08-এর অধিকাংশ নমুনা চালাতে Microsoft Foundry Local চালু থাকতে হবে।

### ইনস্টলেশন ও সেটআপ

**Foundry Local ইনস্টল করুন:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Python SDK ইনস্টল করুন:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Foundry Local চালু করা
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK ব্যবহার (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Foundry Local যাচাই
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### নমুনার জন্য পরিবেশ ভেরিয়েবল

অধিকাংশ নমুনায় এই পরিবেশ ভেরিয়েবলগুলো ব্যবহৃত হয়:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**দ্রষ্টব্য**: Foundry Local SDK 2.5.0 ডিফল্টভাবে একই প্রক্রিয়ার মধ্যে ইনফারেন্স চালায়। OpenAI-সামঞ্জস্যপূর্ণ HTTP ব্যবহার করা নমুনাগুলোতে ঐচ্ছিক ওয়েব সার্ভিসটি স্পষ্টভাবে চালু করে তার দেখানো URL ব্যবহার করতে হবে। ক্যাটালগের উপনাম এবং উপলভ্য ভ্যারিয়েন্ট হার্ডওয়্যারের ওপর নির্ভর করে এবং সময়ের সঙ্গে পরিবর্তিত হতে পারে। Python প্যাকেজটি Alpha হিসেবে শ্রেণিবদ্ধ; CLI-টি Preview।

## বিল্ড ও ডেপ্লয়মেন্ট

### কনটেন্ট ডেপ্লয়মেন্ট

এই রিপোজিটরিতে মূলত ডকুমেন্টেশন রয়েছে—কনটেন্টের জন্য কোনো বিল্ড প্রক্রিয়া প্রয়োজন নেই।

### নমুনা অ্যাপ্লিকেশন বিল্ড

**Electron অ্যাপ্লিকেশন (Module08/নমুনাগুলো/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Python নমুনা:**
কোনো বিল্ড প্রক্রিয়া নেই—Python ইন্টারপ্রেটার দিয়ে সরাসরি নমুনা চালানো হয়।

## সাধারণ সমস্যা ও সমাধান

> **পরামর্শ**: দেখুন [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) জানা সমস্যা ও সমাধানের জন্য।

### গুরুতর সমস্যা (কাজে বাধা সৃষ্টিকারী)

#### Foundry Local চলছে না
**সমস্যা:** সংযোগ ত্রুটির কারণে নমুনাগুলো ব্যর্থ হয়

**সমাধান:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### সাধারণ সমস্যা (মাঝারি)

#### Python ভার্চুয়াল এনভায়রনমেন্টের সমস্যা
**সমস্যা:** মডিউল ইমপোর্ট ত্রুটি

**সমাধান:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron বিল্ডের সমস্যা
**সমস্যা:** npm install বা বিল্ড ব্যর্থ হয়

**সমাধান:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### ওয়ার্কফ্লোর সমস্যা (সামান্য)

#### অনুবাদ ওয়ার্কফ্লোতে দ্বন্দ্ব
**সমস্যা:** অনুবাদ পুল রিকোয়েস্টের সঙ্গে আপনার পরিবর্তনের দ্বন্দ্ব

**সমাধান:**
- শুধু ইংরেজি সোর্স ফাইল সম্পাদনা করুন
- অনুবাদ সামলানোর কাজ স্বয়ংক্রিয় অনুবাদ ওয়ার্কফ্লোকে করতে দিন
- দ্বন্দ্ব হলে, অনুবাদ মার্জ হওয়ার পর `main` আপনার ব্রাঞ্চে মার্জ করুন

#### মডেল ডাউনলোড ব্যর্থতা
**সমস্যা:** Foundry Local মডেল ডাউনলোড করতে ব্যর্থ হয়

**সমাধান:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## অতিরিক্ত রিসোর্স

### শেখার পথ
- **নবীনদের পথ:** মডিউল 01-02 (৭-৯ ঘণ্টা)
- **মধ্যবর্তী পথ:** মডিউল 03-04 (৯-১১ ঘণ্টা)
- **উন্নতদের পথ:** মডিউল 05-07 (১২-১৫ ঘণ্টা)
- **বিশেষজ্ঞদের পথ:** মডিউল 08 (৮-১০ ঘণ্টা)
- **হাতে-কলমে কর্মশালা:** কর্মশালার উপকরণ (৬-৮ ঘণ্টা)

### মডিউলের মূল বিষয়বস্তু
- **Module01:** EdgeAI-এর মৌলিক বিষয় ও বাস্তব জগতের কেস স্টাডি
- **Module02:** Small Language Model (SLM) পরিবার ও আর্কিটেকচার
- **Module03:** স্থানীয় ও ক্লাউড ডেপ্লয়মেন্ট কৌশল
- **Module04:** একাধিক ফ্রেমওয়ার্ক দিয়ে মডেল অপ্টিমাইজেশন (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - প্রোডাকশন কার্যক্রম
- **Module06:** AI এজেন্ট এবং ফাংশন কলিং
- **Module07:** প্ল্যাটফর্ম-নির্দিষ্ট বাস্তবায়ন
- **Module08:** ১০টি পূর্ণাঙ্গ নমুনাসহ Foundry Local টুলকিট

### বাহ্যিক নির্ভরতা
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - OpenAI-সামঞ্জস্যপূর্ণ API-সহ স্থানীয় AI মডেল রানটাইম
  - [ডকুমেন্টেশন](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - অপ্টিমাইজেশন ফ্রেমওয়ার্ক
- [Microsoft Olive](https://microsoft.github.io/Olive/) - মডেল অপ্টিমাইজেশন টুলকিট
- [OpenVINO](https://docs.openvino.ai/) - Intel-এর অপ্টিমাইজেশন টুলকিট

## প্রকল্প-নির্দিষ্ট নোট

### Module08-এর নমুনা অ্যাপ্লিকেশন

রিপোজিটরিতে ১০টি পূর্ণাঙ্গ নমুনা অ্যাপ্লিকেশন রয়েছে:

1. **01-REST Chat Quickstart** - OpenAI SDK-এর প্রাথমিক সমন্বয়
2. **02-OpenAI SDK Integration** - SDK-এর উন্নত বৈশিষ্ট্য
3. **03-Model Discovery & Benchmarking** - মডেল তুলনার টুল
4. **04-Chainlit RAG Application** - পুনরুদ্ধার-সহায়ক জেনারেশন
5. **05-Multi-Agent Orchestration** - এজেন্টগুলোর মধ্যে প্রাথমিক সমন্বয়
6. **06-Models-as-Tools Router** - বুদ্ধিমান মডেল রাউটিং
7. **07-Direct API Client** - নিম্ন-স্তরের API সমন্বয়
8. **08-Windows 11 Chat App** - নেটিভ Electron ডেস্কটপ অ্যাপ্লিকেশন
9. **09-Advanced Multi-Agent System** - জটিল এজেন্ট সমন্বয়
10. **10-Foundry Tools Framework** - LangChain/Semantic Kernel সমন্বয়

### কর্মশালার নমুনা অ্যাপ্লিকেশন

কর্মশালায় ব্যবহারিক বাস্তবায়নসহ ৬টি ধাপে ধাপে সাজানো সেশন রয়েছে:

1. **সেশন 01** - Foundry Local সমন্বয়ে চ্যাটের প্রাথমিক সেটআপ
2. **সেশন 02** - RAGAS দিয়ে RAG পাইপলাইন ও মূল্যায়ন
3. **সেশন 03** - ওপেন-সোর্স মডেলের বেঞ্চমার্কিং
4. **সেশন 04** - মডেলের তুলনা ও নির্বাচন
5. **সেশন 05** - বহু-এজেন্ট সমন্বয় ব্যবস্থা
6. **সেশন 06** - মডেল রাউটিং ও পাইপলাইন ব্যবস্থাপনা

প্রতিটি নমুনায় Foundry Local দিয়ে এজ AI উন্নয়নের বিভিন্ন দিক দেখানো হয়েছে।

### পারফরম্যান্স বিবেচনা

- SLM-গুলো এজ ডিপ্লয়মেন্টের জন্য অপ্টিমাইজ করা (2-16GB RAM)
- স্থানীয় ইনফারেন্সে 50-500ms-এ সাড়া পাওয়া যায়
- কোয়ান্টাইজেশন কৌশলে আকার 75% কমে, অথচ পারফরম্যান্সের 85% বজায় থাকে
- স্থানীয় মডেলের মাধ্যমে রিয়েল-টাইম কথোপকথনের সক্ষমতা

### নিরাপত্তা ও গোপনীয়তা

- সমস্ত প্রক্রিয়াকরণ স্থানীয়ভাবেই হয় - ক্লাউডে কোনো ডেটা পাঠানো হয় না
- গোপনীয়তা-সংবেদনশীল অ্যাপ্লিকেশনের জন্য উপযুক্ত (স্বাস্থ্যসেবা, অর্থায়ন)
- ডেটা সার্বভৌমত্বের প্রয়োজনীয়তা পূরণ করে
- Foundry Local সম্পূর্ণভাবে স্থানীয় হার্ডওয়্যারে চলে

## সহায়তা নিন

### ডকুমেন্টেশন

- **মূল README**: [README.md](README.md) - রিপোজিটরির সারসংক্ষেপ ও শেখার পথ
- **অধ্যয়ন নির্দেশিকা**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - শেখার উপকরণ ও সময়রেখা
- **সহায়তা**: [SUPPORT.md](SUPPORT.md) - কীভাবে সহায়তা পাবেন
- **নিরাপত্তা**: [SECURITY.md](SECURITY.md) - নিরাপত্তা-সংক্রান্ত সমস্যা জানানোর পদ্ধতি

### কমিউনিটি সহায়তা

- **GitHub Issues**: [বাগ জানান বা ফিচারের অনুরোধ করুন](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [প্রশ্ন করুন এবং ধারণা শেয়ার করুন](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Local-সংক্রান্ত প্রযুক্তিগত সমস্যা](https://github.com/microsoft/Foundry-Local/issues)

### যোগাযোগ

- **রক্ষণাবেক্ষণকারীরা**: দেখুন [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **নিরাপত্তা সমস্যা**: এখানে দায়িত্বশীল প্রকাশের নির্দেশনা অনুসরণ করুন [SECURITY.md](SECURITY.md)
- **Microsoft Support**: এন্টারপ্রাইজ সহায়তার জন্য Microsoft-এর গ্রাহকসেবার সঙ্গে যোগাযোগ করুন

### অতিরিক্ত সংস্থান

- **Microsoft Learn**: [AI এবং মেশিন লার্নিং শেখার পথ](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local ডকুমেন্টেশন**: [সরকারি ডকস](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **কমিউনিটির নমুনা**: দেখুন [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) কমিউনিটির অবদান দেখতে

---

**এটি একটি শিক্ষামূলক রিপোজিটরি, যার লক্ষ্য এজ AI উন্নয়ন শেখানো। অবদানের প্রধান ধরন হলো শিক্ষামূলক বিষয়বস্তু উন্নত করা এবং যোগ করা, পাশাপাশি/এজ AI ধারণা প্রদর্শনকারী নমুনা অ্যাপ্লিকেশনগুলোকে উন্নত করা.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->