# নমুনা ০৪: Chainlit দিয়ে প্রোডাকশন চ্যাট অ্যাপ্লিকেশন

Microsoft Foundry Local ব্যবহার করে প্রোডাকশন-প্রস্তুত চ্যাট অ্যাপ্লিকেশন তৈরির একাধিক পদ্ধতি দেখানো একটি পূর্ণাঙ্গ নমুনা। এতে রয়েছে আধুনিক ওয়েব ইন্টারফেস, স্ট্রিমিং প্রতিক্রিয়া এবং অত্যাধুনিক ব্রাউজার প্রযুক্তি।

## যা যা অন্তর্ভুক্ত

- **🚀 Chainlit চ্যাট অ্যাপ** (`app.py`): স্ট্রিমিং-সহ প্রোডাকশন-প্রস্তুত চ্যাট অ্যাপ্লিকেশন
- **🌐 WebGPU ডেমো** (`webgpu-demo/`): হার্ডওয়্যার অ্যাক্সিলারেশনসহ ব্রাউজারভিত্তিক AI ইনফারেন্স
- **🎨 Open WebUI ইন্টিগ্রেশন** (`open-webui-guide.md`): ChatGPT-এর মতো পেশাদার ইন্টারফেস
- **📚 শিক্ষামূলক নোটবুক** (`chainlit_app.ipynb`): ইন্টারেক্টিভ শেখার উপকরণ

## দ্রুত শুরু

### ১. Chainlit চ্যাট অ্যাপ্লিকেশন

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

খুলবে এখানে: `http://localhost:8080`

### ২. WebGPU ব্রাউজার ডেমো

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

খুলবে এখানে: `http://localhost:5173`

### ৩. Open WebUI সেটআপ

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

খুলবে এখানে: `http://localhost:3000`

## আর্কিটেকচার প্যাটার্ন

### স্থানীয় বনাম ক্লাউড সিদ্ধান্ত-নির্দেশিকা

| পরিস্থিতি | সুপারিশ | কারণ |
|----------|----------------|--------|
| **গোপনীয়তাসংবেদনশীল ডেটা** | 🏠 স্থানীয় (Foundry) | ডেটা কখনো ডিভাইসের বাইরে যায় না |
| **জটিল যুক্তি প্রয়োগ** | ☁️ ক্লাউড (Azure OpenAI) | বৃহত্তর মডেল ব্যবহারের সুযোগ |
| **রিয়েল-টাইম চ্যাট** | 🏠 স্থানীয় (Foundry) | কম লেটেন্সি, দ্রুততর প্রতিক্রিয়া |
| **নথি বিশ্লেষণ** | 🔄 হাইব্রিড | তথ্য আহরণের জন্য স্থানীয়, বিশ্লেষণের জন্য ক্লাউড |
| **কোড তৈরি** | 🏠 স্থানীয় (Foundry) | গোপনীয়তা + বিশেষায়িত মডেল |
| **গবেষণার কাজ** | ☁️ ক্লাউড (Azure OpenAI) | বিস্তৃত জ্ঞানভান্ডার প্রয়োজন |

### প্রযুক্তির তুলনা

| প্রযুক্তি | ব্যবহারের ক্ষেত্র | সুবিধা | অসুবিধা |
|------------|----------|------|------|
| **Chainlit** | Python ডেভেলপার, দ্রুত প্রোটোটাইপ তৈরি | সহজ সেটআপ, স্ট্রিমিং সমর্থন | শুধু Python |
| **WebGPU** | সর্বোচ্চ গোপনীয়তা, অফলাইন পরিস্থিতি | ব্রাউজারে নেটিভভাবে চলে, সার্ভারের প্রয়োজন নেই | মডেলের আকার সীমিত |
| **Open WebUI** | প্রোডাকশন ডিপ্লয়মেন্ট, দল | পেশাদার UI, ব্যবহারকারী ব্যবস্থাপনা | Docker প্রয়োজন |

## পূর্বশর্ত

- **Foundry Local**: ইনস্টল করা এবং চালু আছে ([ডাউনলোড](https://aka.ms/foundry-local-installer))
- **Python**: ভার্চুয়াল এনভায়রনমেন্টসহ 3.11 থেকে 3.13
- **Chainlit**: 2.12.0, এখান থেকে ইনস্টল করা `Module08/requirements.txt`
- **মডেল**: একটি সামঞ্জস্যপূর্ণ স্থানীয় মডেল, যেমন `qwen3-0.6b`
- **ব্রাউজার**: Chrome/ডেমোর জন্য WebGPU সমর্থনসহ Edge
- **Docker**: Open WebUI-এর জন্য (ঐচ্ছিক)

## ইনস্টলেশন ও সেটআপ

### ১. Python এনভায়রনমেন্ট সেটআপ

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### ২. Foundry Local সেটআপ

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## নমুনা অ্যাপ্লিকেশন

### Chainlit চ্যাট অ্যাপ্লিকেশন

**বৈশিষ্ট্য:**
- 🚀 **রিয়েল-টাইম স্ট্রিমিং**: টোকেন তৈরি হওয়ার সঙ্গে সঙ্গে দেখা যায়
- 🛡️ **ত্রুটি সামলানোর দৃঢ় ব্যবস্থা**: মসৃণভাবে কার্যক্ষমতা হ্রাস ও পুনরুদ্ধার
- 🎨 **আধুনিক UI**: ব্যবহারের জন্য প্রস্তুত পেশাদার চ্যাট ইন্টারফেস
- 🔧 **নমনীয় কনফিগারেশন**: এনভায়রনমেন্ট ভেরিয়েবল এবং স্বয়ংক্রিয় শনাক্তকরণ
- 📱 **রেসপন্সিভ ডিজাইন**: ডেস্কটপ ও মোবাইল ডিভাইসে কাজ করে

**দ্রুত শুরু:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### WebGPU ব্রাউজার ডেমো

**বৈশিষ্ট্য:**
- 🌐 **ব্রাউজারে নেটিভ AI**: সার্ভারের প্রয়োজন নেই, সম্পূর্ণ ব্রাউজারেই চলে
- ⚡ **WebGPU অ্যাক্সিলারেশন**: উপলভ্য থাকলে হার্ডওয়্যার অ্যাক্সিলারেশন
- 🔒 **সর্বোচ্চ গোপনীয়তা**: কোনো ডেটাই কখনো আপনার ডিভাইসের বাইরে যায় না
- 🎯 **ইনস্টলেশনের প্রয়োজন নেই**: যেকোনো সামঞ্জস্যপূর্ণ ব্রাউজারে কাজ করে
- 🔄 **বিকল্প ব্যবস্থায় মসৃণভাবে চলা**: WebGPU উপলভ্য না থাকলে CPU ব্যবহার করে

**চালানো:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI ইন্টিগ্রেশন

**বৈশিষ্ট্য:**
- 🎨 **ChatGPT-এর মতো ইন্টারফেস**: পেশাদার, পরিচিত UI
- 👥 **একাধিক ব্যবহারকারীর সমর্থন**: ব্যবহারকারী অ্যাকাউন্ট এবং কথোপকথনের ইতিহাস
- 📁 **ফাইল প্রক্রিয়াকরণ**: নথি আপলোড ও বিশ্লেষণ
- 🔄 **মডেল পরিবর্তন**: বিভিন্ন মডেলের মধ্যে সহজে পরিবর্তন
- 🐳 **Docker ডিপ্লয়মেন্ট**: প্রোডাকশনের জন্য প্রস্তুত কনটেইনারভিত্তিক সেটআপ

**দ্রুত সেটআপ:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## কনফিগারেশন নির্দেশিকা

### এনভায়রনমেন্ট ভেরিয়েবল

| ভেরিয়েবল | বিবরণ | ডিফল্ট | উদাহরণ |
|----------|-------------|---------|----------|
| `MODEL` | ব্যবহারের জন্য মডেল অ্যালিয়াস | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local এন্ডপয়েন্ট | স্বয়ংক্রিয়ভাবে শনাক্ত | `http://localhost:<port>` |
| `API_KEY` | API কী (স্থানীয় ব্যবহারের জন্য ঐচ্ছিক) | `""` | `your-api-key` |

## সমস্যা সমাধান

### সাধারণ সমস্যা

**Chainlit অ্যাপ্লিকেশন:**

1. **সার্ভিস উপলভ্য নয়:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **পোর্টে দ্বন্দ্ব:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python এনভায়রনমেন্টের সমস্যা:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU ডেমো:**

1. **WebGPU সমর্থিত নয়:**
   - Chrome-এ আপডেট করুন/Edge 113 বা তার পরের সংস্করণ
   - WebGPU সক্রিয় করুন: `chrome://flags/#enable-unsafe-webgpu`
   - GPU-এর অবস্থা দেখুন: `chrome://gpu`
   - ডেমো স্বয়ংক্রিয়ভাবে CPU-তে চলে যাবে

2. **মডেল লোড করার ত্রুটি:**
   - মডেল ডাউনলোডের জন্য ইন্টারনেট সংযোগ নিশ্চিত করুন
   - CORS ত্রুটির জন্য ব্রাউজার কনসোল দেখুন
   - HTTP-এর মাধ্যমে সার্ভ করা হচ্ছে কি না যাচাই করুন (file: নয়//)

**Open WebUI:**

1. **সংযোগ প্রত্যাখ্যাত:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **মডেল দেখা যাচ্ছে না:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### যাচাইকরণ তালিকা

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## উন্নত ব্যবহার

### কর্মক্ষমতা অপ্টিমাইজেশন

**Chainlit:**
- ব্যবহারকারীর কাছে দ্রুততার অনুভূতি বাড়াতে স্ট্রিমিং ব্যবহার করুন
- একসঙ্গে অনেক সংযোগের জন্য কানেকশন পুলিং বাস্তবায়ন করুন
- পুনরাবৃত্ত প্রশ্নের জন্য মডেলের প্রতিক্রিয়া ক্যাশ করুন
- দীর্ঘ কথোপকথনের ইতিহাসসহ মেমরির ব্যবহার পর্যবেক্ষণ করুন

**WebGPU:**
- সর্বোচ্চ গোপনীয়তা ও গতির জন্য WebGPU ব্যবহার করুন
- ছোট মডেলের জন্য মডেল কোয়ান্টাইজেশন বাস্তবায়ন করুন
- ব্যাকগ্রাউন্ড প্রক্রিয়াকরণের জন্য Web Workers ব্যবহার করুন
- ব্রাউজার স্টোরেজে কম্পাইল করা মডেল ক্যাশ করুন

**Open WebUI:**
- কথোপকথনের ইতিহাস সংরক্ষণে স্থায়ী ভলিউম ব্যবহার করুন
- Docker কনটেইনারের জন্য রিসোর্স সীমা কনফিগার করুন
- ব্যবহারকারীর ডেটার জন্য ব্যাকআপ কৌশল বাস্তবায়ন করুন
- SSL টার্মিনেশনের জন্য রিভার্স প্রক্সি সেটআপ করুন

### ইন্টিগ্রেশন প্যাটার্ন

**হাইব্রিড স্থানীয়/ক্লাউড:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**মাল্টি-মোডাল পাইপলাইন:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## প্রোডাকশন ডিপ্লয়মেন্ট

### নিরাপত্তা-সংক্রান্ত বিবেচনা

- **API কী**: এনভায়রনমেন্ট ভেরিয়েবল ব্যবহার করুন, কখনোই কোডে সরাসরি লিখবেন না
- **নেটওয়ার্ক**: প্রোডাকশনে HTTPS ব্যবহার করুন; দলের প্রবেশাধিকারের জন্য VPN বিবেচনা করুন
- **প্রবেশাধিকার নিয়ন্ত্রণ**: Open WebUI-এর জন্য প্রমাণীকরণ ব্যবস্থা বাস্তবায়ন করুন
- **ডেটার গোপনীয়তা**: কোন ডেটা স্থানীয় থাকে আর কোনটি ক্লাউডে যায় তা নিরীক্ষা করুন
- **আপডেট**: Foundry Local এবং কনটেইনারগুলো আপডেট রাখুন

### পর্যবেক্ষণ ও রক্ষণাবেক্ষণ

- **স্বাস্থ্য পরীক্ষা**: এন্ডপয়েন্ট পর্যবেক্ষণ বাস্তবায়ন করুন
- **লগিং**: সব কম্পোনেন্টের লগ কেন্দ্রীভূত করুন
- **মেট্রিক**: প্রতিক্রিয়ার সময়, ত্রুটির হার ও রিসোর্স ব্যবহার পর্যবেক্ষণ করুন
- **ব্যাকআপ**: কথোপকথনের ডেটা ও কনফিগারেশনের নিয়মিত ব্যাকআপ

## তথ্যসূত্র ও রিসোর্স

### ডকুমেন্টেশন
- [Chainlit ডকুমেন্টেশন](https://docs.chainlit.io/) - ফ্রেমওয়ার্কের পূর্ণাঙ্গ নির্দেশিকা
- [Foundry Local ডকুমেন্টেশন](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Microsoft-এর অফিসিয়াল ডকুমেন্টেশন
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU ইন্টিগ্রেশন
- [Open WebUI ডকুমেন্টেশন](https://docs.openwebui.com/) - উন্নত কনফিগারেশন

### নমুনা ফাইল
- [`app.py`](../../../../../Module08/samples/04/app.py) - প্রোডাকশন Chainlit অ্যাপ্লিকেশন
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - শিক্ষামূলক নোটবুক
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - ব্রাউজারভিত্তিক AI ইনফারেন্স
- [`open-webui-guide.md`](./open-webui-guide.md) - Open WebUI-এর সম্পূর্ণ সেটআপ

### সম্পর্কিত নমুনা
- [সেশন ৪-এর ডকুমেন্টেশন](../../04.CuttingEdgeModels.md) - সেশনের সম্পূর্ণ নির্দেশিকা
- [Foundry Local নমুনা](https://github.com/microsoft/foundry-local/tree/main/samples) - অফিসিয়াল নমুনা

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->