# Open WebUI + Foundry Local ပေါင်းစည်းအသုံးပြုမှု လမ်းညွှန်

ဤလမ်းညွှန်တွင် သင့်စက်တွင်းရှိ AI မော်ဒယ်များကို အသုံးပြုထားသော ChatGPT နှင့်ဆင်တူသည့် ပရော်ဖက်ရှင်နယ် မျက်နှာပြင်တစ်ခုအတွက် Open WebUI ကို Microsoft Foundry Local နှင့် မည်သို့ချိတ်ဆက်ရမည်ကို ဖော်ပြထားသည်။

## အနှစ်ချုပ်

Open WebUI သည် OpenAI နှင့် ကိုက်ညီသော မည်သည့် API နှင့်မဆို ချိတ်ဆက်နိုင်သည့် ခေတ်မီပြီး အသုံးပြုရလွယ်ကူသော စကားပြောမျက်နှာပြင်ကို ပံ့ပိုးပေးသည်။ ၎င်းကို Foundry Local နှင့် ချိတ်ဆက်ခြင်းဖြင့် အောက်ပါတို့ကို ရရှိနိုင်သည်-

- **ပရော်ဖက်ရှင်နယ် UI**: ခေတ်မီဒီဇိုင်းပါသော ChatGPT နှင့်ဆင်တူသည့် မျက်နှာပြင်
- **စက်တွင်း ကိုယ်ရေးလုံခြုံမှု**: လုပ်ဆောင်မှုအားလုံးကို သင့်စက်ပေါ်တွင် လုပ်ဆောင်သည်
- **မော်ဒယ်ပြောင်းလဲအသုံးပြုခြင်း**: စက်တွင်းရှိ မတူညီသော မော်ဒယ်များအကြား အလွယ်တကူ ပြောင်းလဲအသုံးပြုနိုင်ခြင်း
- **စကားဝိုင်းမှတ်တမ်း**: စကားဝိုင်းမှတ်တမ်းနှင့် အကြောင်းအရာကို ဆက်လက်သိမ်းဆည်းထားခြင်း
- **ဖိုင်တင်ခြင်း**: စာရွက်စာတမ်းများကို ဆန်းစစ်ခြင်းနှင့် ဖိုင်များကို လုပ်ဆောင်ခြင်းဆိုင်ရာ စွမ်းရည်များ
- **စိတ်ကြိုက် ပုဂ္ဂိုလ်သွင်ပြင်များ**: စနစ်ညွှန်ကြားချက်များနှင့် အခန်းကဏ္ဍများကို စိတ်ကြိုက်ပြင်ဆင်ခြင်း

## လိုအပ်ချက်များ

### လိုအပ်သော ဆော့ဖ်ဝဲ

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### မော်ဒယ်တစ်ခု တင်ပါ

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## အမြန်တပ်ဆင်ခြင်း (အကြံပြုထားသည်)

### အဆင့် ၁: Docker ဖြင့် Open WebUI ကို စတင်အသုံးပြုပါ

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

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### အဆင့် ၂: ကနဦးသတ်မှတ်ခြင်း

1. **ဘရောက်ဆာကို ဖွင့်ပါ**: ဤလိပ်စာသို့ သွားပါ `http://localhost:3000`
2. **အကောင့်ဖန်တီးပါ**: အက်ဒမင်အသုံးပြုသူကို သတ်မှတ်ပါ (ပထမဆုံးအသုံးပြုသူသည် အက်ဒမင်ဖြစ်လာမည်)
3. **ချိတ်ဆက်မှုကို အတည်ပြုပါ**: မော်ဒယ်များသည် ဒေါင်းလုပ်စာရင်းတွင် အလိုအလျောက် ပေါ်လာသင့်သည်

### အဆင့် ၃: ချိတ်ဆက်မှုကို စမ်းသပ်ပါ

1. ဒေါင်းလုပ်စာရင်းမှ သင့်မော်ဒယ်ကို ရွေးပါ (ဥပမာ၊ "qwen3-0.6b")
2. စမ်းသပ်ရန် မက်ဆေ့ချ်တစ်ခု ရိုက်ပါ- "မင်္ဂလာပါ! သင့်ကိုယ်သင် မိတ်ဆက်ပေးနိုင်မလား။"
3. သင့်စက်တွင်းမော်ဒယ်ထံမှ တိုက်ရိုက်ထုတ်လွှင့်သည့် တုံ့ပြန်မှုကို မြင်ရပါမည်

## အဆင့်မြင့် သတ်မှတ်ချက်များ

### ပတ်ဝန်းကျင် ကိန်းရှင်များ

| ကိန်းရှင် | ရည်ရွယ်ချက် | မူလတန်ဖိုး | ဥပမာ |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local endpoint | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API သော့ (လိုအပ်သော်လည်း စက်တွင်းတွင် အသုံးမပြုပါ) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | ဆက်ရှင်စာဝှက်ကီး | အလိုအလျောက် ထုတ်ပေးသည် | `your-secret-key` |
| `ENABLE_SIGNUP` | အသုံးပြုသူအသစ် စာရင်းသွင်းခွင့်ပြုပါ | `True` | `False` |

### လက်ဖြင့် သတ်မှတ်ခြင်း (အခြားနည်းလမ်း)

ပတ်ဝန်းကျင် ကိန်းရှင်များ အလုပ်မလုပ်ပါက လက်ဖြင့် သတ်မှတ်ပါ-

1. **ဆက်တင်များကို ဖွင့်ပါ**: ဆက်တင်များကို နှိပ်ပါ (ဂီယာပုံသင်္ကေတ)
2. **ချိတ်ဆက်မှုများသို့ သွားပါ**: ဆက်တင်များ → ချိတ်ဆက်မှုများ → OpenAI
3. **API အသေးစိတ်များကို သတ်မှတ်ပါ**:
   - API အခြေခံ URL- `http://host.docker.internal:<port>/v1`
   - API သော့- `foundry-local-key` (မည်သည့်တန်ဖိုးမဆို အလုပ်လုပ်သည်)
4. **သိမ်းဆည်းပြီး စမ်းသပ်ပါ**: "သိမ်းဆည်းရန်" ကို နှိပ်ပြီး မော်ဒယ်တစ်ခုဖြင့် စမ်းသပ်ပါ

### အမြဲတမ်းဒေတာ သိုလှောင်မှု

စကားဝိုင်းများနှင့် ဆက်တင်များကို ဆက်လက်သိမ်းဆည်းရန်-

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

## ပြဿနာဖြေရှင်းခြင်း

### ချိတ်ဆက်မှုဆိုင်ရာ ပြဿနာများ

**ပြဿနာ**: "ချိတ်ဆက်မှုကို ငြင်းပယ်ထားသည်" သို့မဟုတ် မော်ဒယ်များ မတင်နိုင်ပါ

**ဖြေရှင်းနည်းများ**:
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

### မော်ဒယ် မပေါ်လာခြင်း

**ပြဿနာ**: Open WebUI ၏ ဒေါင်းလုပ်စာရင်းတွင် မော်ဒယ်များ မပေါ်ပါ

**ပြဿနာရှာဖွေသည့် အဆင့်များ**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**ပြင်ဆင်ချက်**: မော်ဒယ်ကို မှန်ကန်စွာ တင်ထားကြောင်း သေချာပါစေ-
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker ကွန်ရက်ဆိုင်ရာ ပြဿနာများ

**ပြဿနာ**: `host.docker.internal` အမည်ကို ဖြေရှင်းမရပါ

**Windows ဖြေရှင်းနည်း**:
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

**အခြားနည်းလမ်း**: သင့်စက်၏ IP ကို ရှာပါ-
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### စွမ်းဆောင်ရည်ဆိုင်ရာ ပြဿနာများ

**တုံ့ပြန်မှု နှေးကွေးခြင်း**:
1. မော်ဒယ်သည် GPU အရှိန်မြှင့်စနစ်ကို အသုံးပြုနေကြောင်း စစ်ဆေးပါ- `foundry model ls`
2. စနစ်ရင်းမြစ်များ လုံလောက်ကြောင်း အတည်ပြုပါ (RAM/GPU မမ်မိုရီ)
3. စမ်းသပ်ရန်အတွက် ပိုမိုသေးငယ်သော မော်ဒယ်ကို အသုံးပြုရန် စဉ်းစားပါ

**မမ်မိုရီဆိုင်ရာ ပြဿနာများ**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## အသုံးပြုနည်း လမ်းညွှန်

### အခြေခံစကားပြောခြင်း

1. **မော်ဒယ်ရွေးပါ**: ဒေါင်းလုပ်စာရင်းမှ ရွေးပါ (Foundry Local မော်ဒယ်များကို ပြသသည်)
2. **မက်ဆေ့ချ် ရိုက်ပါ**: အောက်ခြေရှိ စာသားထည့်သွင်းရန်နေရာကို အသုံးပြုပါ
3. **ပို့ပါ**: Enter ကို နှိပ်ပါ သို့မဟုတ် ပို့ရန်ခလုတ်ကို နှိပ်ပါ
4. **တုံ့ပြန်မှုကို ကြည့်ပါ**: တိုက်ရိုက်ထုတ်လွှင့်သည့် တုံ့ပြန်မှုကို အချိန်နှင့်တစ်ပြေးညီ ကြည့်ပါ

### အဆင့်မြင့် လုပ်ဆောင်ချက်များ

**ဖိုင်တင်ခြင်း**:
1. စက္ကူညှပ်ပုံသင်္ကေတကို နှိပ်ပါ
2. စာရွက်စာတမ်းကို တင်ပါ (PDF၊ TXT စသည်)
3. အကြောင်းအရာနှင့်ပတ်သက်၍ မေးခွန်းများ မေးပါ
4. မော်ဒယ်သည် စာရွက်စာတမ်းကို ဆန်းစစ်ပြီး အခြေခံ၍ တုံ့ပြန်မည်

**စိတ်ကြိုက် စနစ်ညွှန်ကြားချက်များ**:
1. ဆက်တင်များ → ကိုယ်ပိုင်ပြင်ဆင်မှု
2. စိတ်ကြိုက် စနစ်ညွှန်ကြားချက် သတ်မှတ်ပါ
3. တစ်သမတ်တည်းရှိသော AI ပုဂ္ဂိုလ်သွင်ပြင်ကို ဖန်တီးပေးသည်/အပြုအမူ

**စကားဝိုင်း စီမံခန့်ခွဲမှု**:
- **စကားဝိုင်းအသစ်**: စကားဝိုင်းအသစ် စတင်ရန် "+" ကို နှိပ်ပါ
- **စကားဝိုင်းမှတ်တမ်း**: ဘေးဘားမှ ယခင်စကားဝိုင်းများကို ဝင်ရောက်ကြည့်ရှုပါ
- **ထုတ်ယူရန်**: စကားဝိုင်းမှတ်တမ်းကို စာသားအဖြစ် ဒေါင်းလုဒ်လုပ်ပါ/JSON

**မော်ဒယ်နှိုင်းယှဉ်ခြင်း**:
1. တူညီသော Open WebUI ကို ဘရောက်ဆာတက်ဘ်များစွာတွင် ဖွင့်ပါ
2. တက်ဘ်တစ်ခုစီတွင် မတူညီသော မော်ဒယ်များကို ရွေးပါ
3. တူညီသော ညွှန်ကြားချက်များအပေါ် တုံ့ပြန်ချက်များကို နှိုင်းယှဉ်ပါ

### ပေါင်းစည်းအသုံးပြုမှုပုံစံများ

**ဖွံ့ဖြိုးရေး လုပ်ငန်းစဉ်**:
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

## ထုတ်လုပ်ရေး ပတ်ဝန်းကျင်တွင် ဖြန့်ချိခြင်း

### လုံခြုံသော သတ်မှတ်မှု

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

### အသုံးပြုသူများစွာအတွက် သတ်မှတ်မှု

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

### စောင့်ကြည့်ခြင်းနှင့် မှတ်တမ်းတင်ခြင်း

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## ရှင်းလင်းဖယ်ရှားခြင်း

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

## နောက်တစ်ဆင့်များ

### တိုးချဲ့နိုင်သော အကြံဉာဏ်များ

1. **စိတ်ကြိုက်မော်ဒယ်များ**: သင့်ကိုယ်ပိုင် fine-tune လုပ်ထားသော မော်ဒယ်များကို Foundry Local သို့ ထည့်ပါ
2. **API ပေါင်းစည်းချိတ်ဆက်မှု**: Open WebUI လုပ်ဆောင်ချက်များမှတစ်ဆင့် ပြင်ပ API များနှင့် ချိတ်ဆက်ပါ
3. **စာရွက်စာတမ်း လုပ်ဆောင်ခြင်း**: အဆင့်မြင့် RAG လုပ်ငန်းစဉ်များကို သတ်မှတ်ပါ
4. **မီဒီယာအမျိုးအစားစုံ**: ပုံများကို ဆန်းစစ်ရန် မြင်ကွင်းမော်ဒယ်များကို သတ်မှတ်ပါ

### ချဲ့ထွင်နိုင်မှုဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ

- **ဝန်ချိန်ခွဲဝေခြင်း**: ပြောင်းပြန်ပရောက်စီနောက်တွင် Foundry Local အင်စတန့်များစွာ ထားရှိခြင်း
- **မော်ဒယ်လမ်းကြောင်းသတ်မှတ်ခြင်း**: အသုံးပြုမှုအမျိုးမျိုးအတွက် မတူညီသော မော်ဒယ်များ
- **ရင်းမြစ်စီမံခန့်ခွဲမှု**: တစ်ပြိုင်နက် အသုံးပြုသူများအတွက် GPU မမ်မိုရီကို အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း
- **အရန်သိမ်းဆည်းမှု မဟာဗျူဟာ**: စကားဝိုင်းဒေတာနှင့် သတ်မှတ်ချက်များကို ပုံမှန်အရန်သိမ်းဆည်းပါ

## ကိုးကားချက်များ

- [Open WebUI စာရွက်စာတမ်းများ](https://docs.openwebui.com/)
- [Open WebUI GitHub သိုလှောင်ရုံ](https://github.com/open-webui/open-webui)
- [Foundry Local စာရွက်စာတမ်းများ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker တပ်ဆင်ခြင်း လမ်းညွှန်](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->