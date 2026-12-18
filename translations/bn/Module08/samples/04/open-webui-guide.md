# Open WebUI + Foundry Local সংযোগ নির্দেশিকা

এই নির্দেশিকায় দেখানো হয়েছে কীভাবে Open WebUI-কে Microsoft Foundry Local-এর সঙ্গে সংযুক্ত করে আপনার স্থানীয় AI মডেলগুলো ব্যবহার করে ChatGPT-এর মতো পেশাদার ইন্টারফেস তৈরি করবেন।

## সংক্ষিপ্ত বিবরণ

Open WebUI একটি আধুনিক, ব্যবহারবান্ধব চ্যাট ইন্টারফেস, যা যেকোনো OpenAI-সামঞ্জস্যপূর্ণ API-এর সঙ্গে সংযুক্ত হতে পারে। এটিকে Foundry Local-এর সঙ্গে সংযুক্ত করলে পাবেন:

- **পেশাদার UI**: আধুনিক ডিজাইনের ChatGPT-এর মতো ইন্টারফেস
- **স্থানীয় গোপনীয়তা**: সমস্ত প্রক্রিয়াকরণ আপনার ডিভাইসেই হয়
- **মডেল পরিবর্তন**: বিভিন্ন স্থানীয় মডেলের মধ্যে সহজে পরিবর্তন
- **কথোপকথনের ইতিহাস**: সংরক্ষিত চ্যাটের ইতিহাস ও প্রসঙ্গ
- **ফাইল আপলোড**: নথি বিশ্লেষণ ও ফাইল প্রক্রিয়াকরণের সুবিধা
- **নিজস্ব পারসোনা**: সিস্টেম প্রম্পট ও ভূমিকা কাস্টমাইজেশন

## পূর্বশর্ত

### প্রয়োজনীয় সফটওয়্যার

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### একটি মডেল লোড করুন

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## দ্রুত সেটআপ (প্রস্তাবিত)

### ধাপ ১: Docker দিয়ে Open WebUI চালান

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**ধাপ ২: প্রাথমিক সেটআপ:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### ধাপ ২: প্রাথমিক সেটআপ

1. **ব্রাউজার খুলুন**: এখানে যান `http://localhost:3000`
2. **অ্যাকাউন্ট তৈরি করুন**: অ্যাডমিন ব্যবহারকারী সেট আপ করুন (প্রথম ব্যবহারকারী অ্যাডমিন হবেন)
3. **সংযোগ যাচাই করুন**: মডেলগুলো স্বয়ংক্রিয়ভাবে ড্রপডাউনে দেখা যাওয়ার কথা

### ধাপ ৩: সংযোগ পরীক্ষা করুন

1. ড্রপডাউন থেকে আপনার মডেলটি নির্বাচন করুন (যেমন, "qwen3-0.6b")
2. একটি পরীক্ষামূলক বার্তা লিখুন: "হ্যালো! আপনি কি নিজের পরিচয় দিতে পারেন?"
3. আপনার স্থানীয় মডেল থেকে স্ট্রিমিং প্রতিক্রিয়া দেখতে পাবেন

## উন্নত কনফিগারেশন

### পরিবেশ ভেরিয়েবল

| ভেরিয়েবল | উদ্দেশ্য | ডিফল্ট | উদাহরণ |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local এন্ডপয়েন্ট | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API কী (প্রয়োজন, তবে স্থানীয়ভাবে ব্যবহৃত হয় না) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | সেশন এনক্রিপশন কী | স্বয়ংক্রিয়ভাবে তৈরি | `your-secret-key` |
| `ENABLE_SIGNUP` | নতুন ব্যবহারকারী নিবন্ধনের অনুমতি দিন | `True` | `False` |

### ম্যানুয়াল কনফিগারেশন (বিকল্প)

পরিবেশ ভেরিয়েবল কাজ না করলে, ম্যানুয়ালি কনফিগার করুন:

1. **সেটিংস খুলুন**: Settings-এ ক্লিক করুন (গিয়ার আইকন)
2. **Connections-এ যান**: Settings → Connections → OpenAI
3. **API-এর বিবরণ নির্ধারণ করুন**:
   - API Base URL: `http://host.docker.internal:<port>/v1`
   - API Key: `foundry-local-key` (যেকোনো মান কাজ করবে)
4. **সংরক্ষণ ও পরীক্ষা করুন**: "Save"-এ ক্লিক করুন, তারপর একটি মডেল দিয়ে পরীক্ষা করুন

### স্থায়ী ডেটা সংরক্ষণ

কথোপকথন ও সেটিংস সংরক্ষণ করতে:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## সমস্যা সমাধান

### সংযোগ সমস্যা

**সমস্যা**: ""সংযোগ প্রত্যাখ্যাত" অথবা মডেল লোড হচ্ছে না

**সমাধান**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### মডেল দেখা যাচ্ছে না

**সমস্যা**: Open WebUI-এর ড্রপডাউনে কোনো মডেল দেখা যাচ্ছে না

**ডিবাগ করার ধাপ**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**সমাধান**: মডেলটি সঠিকভাবে লোড হয়েছে কিনা নিশ্চিত করুন:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker নেটওয়ার্ক সমস্যা

**সমস্যা**: `host.docker.internal` নাম শনাক্ত হচ্ছে না

**Windows-এর সমাধান**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**বিকল্প**: আপনার মেশিনের IP খুঁজে বের করুন:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### কর্মক্ষমতা সমস্যা

**ধীর প্রতিক্রিয়া**:
1. মডেলটি GPU অ্যাক্সিলারেশন ব্যবহার করছে কিনা দেখুন: `foundry model ls`
2. পর্যাপ্ত সিস্টেম রিসোর্স আছে কিনা যাচাই করুন (RAM/GPU মেমরি)
3. পরীক্ষার জন্য আরও ছোট মডেল ব্যবহার করার কথা বিবেচনা করুন

**মেমরি সমস্যা**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## ব্যবহার নির্দেশিকা

### সাধারণ চ্যাট

1. **মডেল নির্বাচন করুন**: ড্রপডাউন থেকে বেছে নিন (এখানে Foundry Local-এর মডেলগুলো দেখা যায়)
2. **বার্তা লিখুন**: নিচের টেক্সট ইনপুট ব্যবহার করুন
3. **পাঠান**: Enter চাপুন অথবা Send বোতামে ক্লিক করুন
4. **প্রতিক্রিয়া দেখুন**: রিয়েল টাইমে স্ট্রিমিং প্রতিক্রিয়া দেখুন

### উন্নত বৈশিষ্ট্য

**ফাইল আপলোড**:
1. পেপারক্লিপ আইকনে ক্লিক করুন
2. নথি আপলোড করুন (PDF, TXT ইত্যাদি)
3. বিষয়বস্তু সম্পর্কে প্রশ্ন করুন
4. মডেল নথিটি বিশ্লেষণ করে তার ভিত্তিতে উত্তর দেবে

**নিজস্ব সিস্টেম প্রম্পট**:
1. Settings → Personalization
2. নিজস্ব সিস্টেম প্রম্পট নির্ধারণ করুন
3. একটি সামঞ্জস্যপূর্ণ AI ব্যক্তিত্ব/আচরণ

**কথোপকথন পরিচালনা**:
- **নতুন চ্যাট**: নতুন কথোপকথন শুরু করতে "+"-এ ক্লিক করুন
- **চ্যাটের ইতিহাস**: সাইডবার থেকে আগের কথোপকথনগুলো দেখুন
- **রপ্তানি**: চ্যাটের ইতিহাস টেক্সট হিসেবে ডাউনলোড করুন/JSON

**মডেলের তুলনা**:
1. একই Open WebUI-তে একাধিক ব্রাউজার ট্যাব খুলুন
2. প্রতিটি ট্যাবে আলাদা মডেল নির্বাচন করুন
3. একই প্রম্পটের জন্য প্রতিক্রিয়াগুলোর তুলনা করুন

### ইন্টিগ্রেশন প্যাটার্ন

**উন্নয়ন কর্মপ্রবাহ**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## প্রোডাকশন ডিপ্লয়মেন্ট

### নিরাপদ সেটআপ

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### একাধিক ব্যবহারকারীর সেটআপ

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### পর্যবেক্ষণ ও লগিং

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## পরিষ্কার করা

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## পরবর্তী পদক্ষেপ

### উন্নত করার ধারণা

1. **নিজস্ব মডেল**: Foundry Local-এ আপনার নিজস্ব ফাইন-টিউন করা মডেল যোগ করুন
2. **API ইন্টিগ্রেশন**: Open WebUI ফাংশনের মাধ্যমে বাহ্যিক API-এর সঙ্গে সংযোগ করুন
3. **নথি প্রক্রিয়াকরণ**: উন্নত RAG পাইপলাইন সেট আপ করুন
4. **মাল্টিমোডাল**: ছবি বিশ্লেষণের জন্য ভিশন মডেল কনফিগার করুন

### স্কেলিং বিবেচনা

- **লোড ব্যালান্সিং**: রিভার্স প্রক্সির পেছনে একাধিক Foundry Local ইনস্ট্যান্স
- **মডেল রাউটিং**: ভিন্ন ব্যবহারের ক্ষেত্রে ভিন্ন মডেল
- **রিসোর্স ব্যবস্থাপনা**: একাধিক সমসাময়িক ব্যবহারকারীর জন্য GPU মেমরি অপ্টিমাইজেশন
- **ব্যাকআপ কৌশল**: কথোপকথনের ডেটা ও কনফিগারেশনের নিয়মিত ব্যাকআপ

## তথ্যসূত্র

- [Open WebUI ডকুমেন্টেশন](https://docs.openwebui.com/)
- [Open WebUI GitHub রিপোজিটরি](https://github.com/open-webui/open-webui)
- [Foundry Local ডকুমেন্টেশন](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker ইনস্টলেশন নির্দেশিকা](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->