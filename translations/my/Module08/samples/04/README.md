# နမူနာ 04: Chainlit ဖြင့် ထုတ်လုပ်မှုပတ်ဝန်းကျင်သုံး ချတ်အက်ပ်များ

ခေတ်မီဝဘ်အင်တာဖေ့စ်များ၊ တိုက်ရိုက်ထုတ်လွှင့်တုံ့ပြန်မှုများနှင့် ခေတ်မီဘရောက်ဇာနည်းပညာများကို အသုံးပြု၍ Microsoft Foundry Local ဖြင့် ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် အသုံးပြုနိုင်သော ချတ်အက်ပ်များ တည်ဆောက်ပုံနည်းလမ်းများစွာကို ပြသထားသည့် ပြည့်စုံသောနမူနာ။

## ပါဝင်သည့်အရာများ

- **🚀 Chainlit ချတ်အက်ပ်** (`app.py`): တိုက်ရိုက်ထုတ်လွှင့်မှုပါဝင်သော ထုတ်လုပ်မှုပတ်ဝန်းကျင်သုံး ချတ်အက်ပ်
- **🌐 WebGPU ဒီမို** (`webgpu-demo/`): ဟာ့ဒ်ဝဲအရှိန်မြှင့်စနစ်ဖြင့် ဘရောက်ဇာအခြေပြု AI ခန့်မှန်းတွက်ချက်မှု
- **🎨 Open WebUI ပေါင်းစည်းမှု** (`open-webui-guide.md`): ChatGPT ကဲ့သို့ ပရော်ဖက်ရှင်နယ်အင်တာဖေ့စ်
- **📚 ပညာရေးဆိုင်ရာ Notebook** (`chainlit_app.ipynb`): အပြန်အလှန်လေ့လာနိုင်သော သင်ထောက်ကူပစ္စည်းများ

## အမြန်စတင်ရန်

### 1. Chainlit ချတ်အက်ပ်

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

ဤလိပ်စာတွင် ဖွင့်မည်: `http://localhost:8080`

### 2. WebGPU ဘရောက်ဇာဒီမို

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

ဤလိပ်စာတွင် ဖွင့်မည်: `http://localhost:5173`

### 3. Open WebUI တပ်ဆင်ပြင်ဆင်ခြင်း

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

ဤလိပ်စာတွင် ဖွင့်မည်: `http://localhost:3000`

## ဗိသုကာပုံစံများ

### စက်တွင်းနှင့် Cloud အသုံးပြုမှု ဆုံးဖြတ်ချက်ဇယား

| အခြေအနေ | အကြံပြုချက် | အကြောင်းရင်း |
|----------|----------------|--------|
| **ကိုယ်ရေးကိုယ်တာအချက်အလက် ထိခိုက်လွယ်သောဒေတာ** | 🏠 စက်တွင်း (Foundry) | ဒေတာသည် စက်ပစ္စည်းမှ ဘယ်တော့မှ ထွက်မသွားပါ |
| **ရှုပ်ထွေးသော ဆင်ခြင်တွေးခေါ်မှု** | ☁️ Cloud (Azure OpenAI) | ပိုကြီးသော မော်ဒယ်များကို အသုံးပြုနိုင်သည် |
| **အချိန်နှင့်တပြေးညီ ချတ်** | 🏠 စက်တွင်း (Foundry) | နှောင့်နှေးမှုနည်းပြီး တုံ့ပြန်မှု ပိုမြန်သည် |
| **စာရွက်စာတမ်း ခွဲခြမ်းစိတ်ဖြာခြင်း** | 🔄 ပေါင်းစပ် | ထုတ်ယူခြင်းအတွက် စက်တွင်း၊ ခွဲခြမ်းစိတ်ဖြာခြင်းအတွက် Cloud |
| **ကုဒ်ထုတ်လုပ်ခြင်း** | 🏠 စက်တွင်း (Foundry) | ကိုယ်ရေးကိုယ်တာလုံခြုံမှု + အထူးပြုမော်ဒယ်များ |
| **သုတေသနလုပ်ငန်းများ** | ☁️ Cloud (Azure OpenAI) | ကျယ်ပြန့်သော အသိပညာအခြေခံ လိုအပ်သည် |

### နည်းပညာများကို နှိုင်းယှဉ်ခြင်း

| နည်းပညာ | အသုံးပြုမှု | အားသာချက်များ | အားနည်းချက်များ |
|------------|----------|------|------|
| **Chainlit** | Python ဆော့ဖ်ဝဲရေးသူများ၊ လျင်မြန်သော နမူနာတည်ဆောက်မှု | လွယ်ကူစွာ စတင်တပ်ဆင်နိုင်ပြီး တိုက်ရိုက်ထုတ်လွှင့်မှုကို ပံ့ပိုးသည် | Python သာ အသုံးပြုနိုင်သည် |
| **WebGPU** | အမြင့်ဆုံးကိုယ်ရေးကိုယ်တာလုံခြုံမှု၊ အော့ဖ်လိုင်းအခြေအနေများ | ဘရောက်ဇာတွင် တိုက်ရိုက်အသုံးပြုနိုင်ပြီး ဆာဗာမလိုအပ် | မော်ဒယ်အရွယ်အစား ကန့်သတ်ချက်ရှိသည် |
| **Open WebUI** | ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် ဖြန့်ချိအသုံးပြုခြင်း၊ အဖွဲ့များ | ပရော်ဖက်ရှင်နယ် UI၊ အသုံးပြုသူစီမံခန့်ခွဲမှု | Docker လိုအပ်သည် |

## ကြိုတင်လိုအပ်ချက်များ

- **Foundry Local**: ထည့်သွင်းပြီး လုပ်ဆောင်နေခြင်း ([ဒေါင်းလုဒ်လုပ်ရန်](https://aka.ms/foundry-local-installer))
- **Python**: သီးခြား virtual environment ဖြင့် 3.11 မှ 3.13 အထိ
- **Chainlit**: 2.12.0၊ အောက်ပါနေရာမှ ထည့်သွင်းထားသည် `Module08/requirements.txt`
- **မော်ဒယ်**: ကဲ့သို့သော တွဲဖက်အသုံးပြုနိုင်သည့် စက်တွင်းမော်ဒယ်တစ်ခု `qwen3-0.6b`
- **ဘရောက်ဇာ**: Chrome/ဒီမိုများအတွက် WebGPU ပံ့ပိုးမှုပါသော Edge
- **Docker**: Open WebUI အတွက် (ရွေးချယ်နိုင်သည်)

## ထည့်သွင်းခြင်းနှင့် စတင်ပြင်ဆင်ခြင်း

### 1. Python ပတ်ဝန်းကျင် စတင်ပြင်ဆင်ခြင်း

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local စတင်ပြင်ဆင်ခြင်း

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

## နမူနာအက်ပ်များ

### Chainlit ချတ်အက်ပ်

**အင်္ဂါရပ်များ:**
- 🚀 **အချိန်နှင့်တပြေးညီ တိုက်ရိုက်ထုတ်လွှင့်မှု**: တိုကင်များကို ထုတ်ပေးနေချိန်တွင် ချက်ချင်းပြသသည်
- 🛡️ **ခိုင်မာသော အမှားကိုင်တွယ်မှု**: ပြေပြစ်စွာ ဆက်လက်လုပ်ဆောင်ခြင်းနှင့် ပြန်လည်ရယူခြင်း
- 🎨 **ခေတ်မီ UI**: အသင့်အသုံးပြုနိုင်သော ပရော်ဖက်ရှင်နယ် ချတ်အင်တာဖေ့စ်
- 🔧 **ပြောင်းလွယ်ပြင်လွယ်ရှိသော ပြင်ဆင်သတ်မှတ်မှု**: ပတ်ဝန်းကျင်ပြောင်းလဲနိုင်သည့်တန်ဖိုးများနှင့် အလိုအလျောက်ရှာဖွေသတ်မှတ်မှု
- 📱 **စက်မျက်နှာပြင်နှင့် လိုက်လျောညီထွေဖြစ်သော ဒီဇိုင်း**: ဒက်စ်တော့ပ်နှင့် မိုဘိုင်းစက်ပစ္စည်းများတွင် အလုပ်လုပ်သည်

**အမြန်စတင်ရန်:**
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

### WebGPU ဘရောက်ဇာဒီမို

**အင်္ဂါရပ်များ:**
- 🌐 **ဘရောက်ဇာတွင် တိုက်ရိုက်အသုံးပြုနိုင်သော AI**: ဆာဗာမလိုအပ်ဘဲ ဘရောက်ဇာအတွင်းတွင်သာ အပြည့်အဝ လုပ်ဆောင်သည်
- ⚡ **WebGPU အရှိန်မြှင့်စနစ်**: ရရှိနိုင်ပါက ဟာ့ဒ်ဝဲအရှိန်မြှင့်စနစ်ကို အသုံးပြုသည်
- 🔒 **အမြင့်ဆုံးကိုယ်ရေးကိုယ်တာလုံခြုံမှု**: ဒေတာသည် သင့်စက်ပစ္စည်းမှ ဘယ်တော့မှ ထွက်မသွားပါ
- 🎯 **ထည့်သွင်းရန်မလို**: တွဲဖက်အသုံးပြုနိုင်သည့် မည်သည့်ဘရောက်ဇာတွင်မဆို အလုပ်လုပ်သည်
- 🔄 **အဆင်ပြေစွာ အစားထိုးလုပ်ဆောင်မှု**: WebGPU မရရှိပါက CPU ကို အစားထိုးအသုံးပြုသည်

**လုပ်ဆောင်နေခြင်း:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI ပေါင်းစည်းမှု

**အင်္ဂါရပ်များ:**
- 🎨 **ChatGPT ကဲ့သို့ အင်တာဖေ့စ်**: ပရော်ဖက်ရှင်နယ်ဆန်ပြီး ရင်းနှီးလွယ်သော UI
- 👥 **အသုံးပြုသူအများအပြား ပံ့ပိုးမှု**: အသုံးပြုသူအကောင့်များနှင့် စကားဝိုင်းမှတ်တမ်း
- 📁 **ဖိုင်စီမံဆောင်ရွက်ခြင်း**: စာရွက်စာတမ်းများ တင်ပြီး ခွဲခြမ်းစိတ်ဖြာပါ
- 🔄 **မော်ဒယ်ပြောင်းလဲခြင်း**: မတူညီသော မော်ဒယ်များအကြား အလွယ်တကူ ပြောင်းနိုင်သည်
- 🐳 **Docker ဖြင့် ဖြန့်ချိခြင်း**: ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် အသင့်ဖြစ်သော ကွန်တိန်နာတပ်ဆင်မှု

**အမြန်တပ်ဆင်ပြင်ဆင်ခြင်း:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## ပြင်ဆင်သတ်မှတ်မှု အကိုးအကား

### ပတ်ဝန်းကျင်ပြောင်းလဲနိုင်သည့်တန်ဖိုးများ

| ပြောင်းလဲနိုင်သည့်တန်ဖိုး | ဖော်ပြချက် | မူလတန်ဖိုး | ဥပမာ |
|----------|-------------|---------|----------|
| `MODEL` | အသုံးပြုမည့် မော်ဒယ်အမည်ပြောင် | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local endpoint | အလိုအလျောက် ရှာဖွေသတ်မှတ်သည် | `http://localhost:<port>` |
| `API_KEY` | API ကီး (စက်တွင်းအသုံးပြုမှုအတွက် ရွေးချယ်နိုင်သည်) | `""` | `your-api-key` |

## ပြဿနာဖြေရှင်းခြင်း

### အဖြစ်များသော ပြဿနာများ

**Chainlit အက်ပ်:**

1. **ဝန်ဆောင်မှုကို မရရှိနိုင်ပါ:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **ပို့တ် ပဋိပက္ခများ:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python ပတ်ဝန်းကျင်ဆိုင်ရာ ပြဿနာများ:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU ဒီမို:**

1. **WebGPU ကို ပံ့ပိုးမထားပါ:**
   - Chrome သို့ အပ်ဒိတ်လုပ်ပါ/Edge 113+
   - WebGPU ကို ဖွင့်ပါ: `chrome://flags/#enable-unsafe-webgpu`
   - GPU အခြေအနေကို စစ်ဆေးပါ: `chrome://gpu`
   - ဒီမိုသည် CPU သို့ အလိုအလျောက် အစားထိုးပြောင်းလဲလုပ်ဆောင်မည်

2. **မော်ဒယ်တင်ရာတွင် အမှားများ:**
   - မော်ဒယ်ဒေါင်းလုဒ်လုပ်ရန် အင်တာနက်ချိတ်ဆက်မှု ရှိကြောင်း သေချာပါစေ
   - CORS အမှားများရှိမရှိ ဘရောက်ဇာ console ကို စစ်ဆေးပါ
   - HTTP မှတစ်ဆင့် ဝန်ဆောင်မှုပေးနေကြောင်း အတည်ပြုပါ (file: မဟုတ်ပါ//)

**Open WebUI:**

1. **ချိတ်ဆက်မှုကို ငြင်းပယ်ခံရသည်:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **မော်ဒယ်များ မပေါ်လာပါ:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### အတည်ပြုစစ်ဆေးရန် စာရင်း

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

## အဆင့်မြင့်အသုံးပြုမှု

### စွမ်းဆောင်ရည် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း

**Chainlit:**
- အသုံးပြုသူမြင်ရသည့် စွမ်းဆောင်ရည် ပိုကောင်းစေရန် တိုက်ရိုက်ထုတ်လွှင့်မှုကို အသုံးပြုပါ
- တစ်ပြိုင်နက်တည်း ချိတ်ဆက်မှုများ များပြားပါက connection pooling ကို အကောင်အထည်ဖော်ပါ
- ထပ်ခါတလဲလဲ မေးမြန်းမှုများအတွက် မော်ဒယ်တုံ့ပြန်ချက်များကို cache လုပ်ပါ
- စကားဝိုင်းမှတ်တမ်းများ ရှည်လျားလာပါက မမ်မိုရီအသုံးပြုမှုကို စောင့်ကြည့်ပါ

**WebGPU:**
- ကိုယ်ရေးကိုယ်တာလုံခြုံမှုနှင့် အမြန်နှုန်း အမြင့်ဆုံးရရှိရန် WebGPU ကို အသုံးပြုပါ
- မော်ဒယ်ငယ်များအတွက် မော်ဒယ် quantization ကို အကောင်အထည်ဖော်ပါ
- နောက်ကွယ်တွင် စီမံဆောင်ရွက်ရန် Web Workers ကို အသုံးပြုပါ
- ကွန်ပိုင်လုပ်ပြီးသော မော်ဒယ်များကို ဘရောက်ဇာသိုလှောင်မှုတွင် cache လုပ်ပါ

**Open WebUI:**
- စကားဝိုင်းမှတ်တမ်းအတွက် အမြဲတမ်းတည်ရှိသော volumes များကို အသုံးပြုပါ
- Docker ကွန်တိန်နာအတွက် ရင်းမြစ်ကန့်သတ်ချက်များ သတ်မှတ်ပါ
- အသုံးပြုသူဒေတာအတွက် အရန်သိမ်းဆည်းမှုနည်းဗျူဟာများ အကောင်အထည်ဖော်ပါ
- SSL ကို အဆုံးသတ်ရန် reverse proxy တပ်ဆင်ပါ

### ပေါင်းစည်းမှုပုံစံများ

**ပေါင်းစပ် စက်တွင်း/Cloud:**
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

**မီဒီယာအမျိုးအစားစုံ ပိုက်လိုင်း:**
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

## ထုတ်လုပ်မှုပတ်ဝန်းကျင်သို့ ဖြန့်ချိခြင်း

### လုံခြုံရေးဆိုင်ရာ ထည့်သွင်းစဉ်းစားရမည့်အချက်များ

- **API ကီးများ**: ပတ်ဝန်းကျင်ပြောင်းလဲနိုင်သည့်တန်ဖိုးများကို အသုံးပြုပြီး ကုဒ်ထဲတွင် တိုက်ရိုက်မထည့်ပါနှင့်
- **ကွန်ရက်**: ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် HTTPS အသုံးပြုပြီး အဖွဲ့ဝင်များ ဝင်ရောက်သုံးစွဲရန် VPN ကို စဉ်းစားပါ
- **ဝင်ရောက်အသုံးပြုခွင့် ထိန်းချုပ်မှု**: Open WebUI အတွက် အထောက်အထားစိစစ်ခြင်းကို အကောင်အထည်ဖော်ပါ
- **ဒေတာကိုယ်ရေးကိုယ်တာလုံခြုံမှု**: မည်သည့်ဒေတာများ စက်တွင်းတွင်ရှိနေပြီး မည်သည့်ဒေတာများ Cloud သို့ ရောက်သွားသည်ကို စာရင်းစစ်ပါ
- **အပ်ဒိတ်များ**: Foundry Local နှင့် ကွန်တိန်နာများကို အပ်ဒိတ်ဖြစ်နေအောင် ထိန်းသိမ်းပါ

### စောင့်ကြည့်ခြင်းနှင့် ထိန်းသိမ်းပြုပြင်ခြင်း

- **ကျန်းမာရေးစစ်ဆေးမှုများ**: endpoint စောင့်ကြည့်မှုကို အကောင်အထည်ဖော်ပါ
- **မှတ်တမ်းများ**: အစိတ်အပိုင်းအားလုံးမှ မှတ်တမ်းများကို ဗဟိုတစ်နေရာတည်းတွင် စုစည်းပါ
- **မက်ထရစ်များ**: တုံ့ပြန်ချိန်၊ အမှားဖြစ်နှုန်းနှင့် ရင်းမြစ်အသုံးပြုမှုကို မှတ်တမ်းတင်ပါ
- **အရန်သိမ်းဆည်းမှု**: စကားဝိုင်းဒေတာနှင့် ပြင်ဆင်သတ်မှတ်မှုများကို ပုံမှန်အရန်သိမ်းပါ

## ကိုးကားချက်များနှင့် ရင်းမြစ်များ

### စာရွက်စာတမ်းများ
- [Chainlit စာရွက်စာတမ်းများ](https://docs.chainlit.io/) - မူဘောင်အသုံးပြုမှုဆိုင်ရာ လမ်းညွှန်အပြည့်အစုံ
- [Foundry Local စာရွက်စာတမ်းများ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Microsoft ၏ တရားဝင်စာရွက်စာတမ်းများ
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU ပေါင်းစည်းမှု
- [Open WebUI စာရွက်စာတမ်းများ](https://docs.openwebui.com/) - အဆင့်မြင့်ပြင်ဆင်သတ်မှတ်မှု

### နမူနာဖိုင်များ
- [`app.py`](../../../../../Module08/samples/04/app.py) - ထုတ်လုပ်မှုပတ်ဝန်းကျင်သုံး Chainlit အက်ပ်
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - ပညာရေးဆိုင်ရာ Notebook
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - ဘရောက်ဇာအခြေပြု AI ခန့်မှန်းတွက်ချက်မှု
- [`open-webui-guide.md`](./open-webui-guide.md) - Open WebUI တပ်ဆင်ပြင်ဆင်မှု အပြည့်အစုံ

### ဆက်စပ်နမူနာများ
- [သင်ခန်းစာ 4 စာရွက်စာတမ်းများ](../../04.CuttingEdgeModels.md) - သင်ခန်းစာလမ်းညွှန် အပြည့်အစုံ
- [Foundry Local နမူနာများ](https://github.com/microsoft/foundry-local/tree/main/samples) - တရားဝင်နမူနာများ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->