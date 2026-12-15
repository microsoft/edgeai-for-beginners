# ਨਮੂਨਾ 04: Chainlit ਨਾਲ ਪ੍ਰੋਡਕਸ਼ਨ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ

Microsoft Foundry Local ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਪ੍ਰੋਡਕਸ਼ਨ ਲਈ ਤਿਆਰ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਉਣ ਦੇ ਕਈ ਤਰੀਕਿਆਂ ਦਾ ਵਿਸਤ੍ਰਿਤ ਨਮੂਨਾ। ਇਸ ਵਿੱਚ ਆਧੁਨਿਕ ਵੈੱਬ ਇੰਟਰਫੇਸ, ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬ ਅਤੇ ਨਵੀਨਤਮ ਬ੍ਰਾਊਜ਼ਰ ਤਕਨਾਲੋਜੀਆਂ ਸ਼ਾਮਲ ਹਨ।

## ਇਸ ਵਿੱਚ ਕੀ ਸ਼ਾਮਲ ਹੈ

- **🚀 Chainlit ਚੈਟ ਐਪ** (`app.py`): ਸਟ੍ਰੀਮਿੰਗ ਸਮੇਤ ਪ੍ਰੋਡਕਸ਼ਨ ਲਈ ਤਿਆਰ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ
- **🌐 WebGPU ਡੈਮੋ** (`webgpu-demo/`): ਹਾਰਡਵੇਅਰ ਐਕਸਲੇਰੇਸ਼ਨ ਨਾਲ ਬ੍ਰਾਊਜ਼ਰ-ਆਧਾਰਿਤ AI ਇਨਫਰੈਂਸ
- **🎨 Open WebUI ਇੰਟੀਗ੍ਰੇਸ਼ਨ** (`open-webui-guide.md`): ChatGPT ਵਰਗਾ ਪੇਸ਼ੇਵਰ ਇੰਟਰਫੇਸ
- **📚 ਸਿੱਖਿਆਤਮਕ ਨੋਟਬੁੱਕ** (`chainlit_app.ipynb`): ਇੰਟਰਐਕਟਿਵ ਸਿੱਖਣ ਸਮੱਗਰੀ

## ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ

### 1. Chainlit ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

ਇੱਥੇ ਖੁੱਲ੍ਹਦੀ ਹੈ: `http://localhost:8080`

### 2. WebGPU ਬ੍ਰਾਊਜ਼ਰ ਡੈਮੋ

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

ਇੱਥੇ ਖੁੱਲ੍ਹਦਾ ਹੈ: `http://localhost:5173`

### 3. Open WebUI ਸੈੱਟਅੱਪ

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

ਇੱਥੇ ਖੁੱਲ੍ਹਦਾ ਹੈ: `http://localhost:3000`

## ਆਰਕੀਟੈਕਚਰ ਪੈਟਰਨ

### ਲੋਕਲ ਜਾਂ ਕਲਾਊਡ ਚੋਣ ਮੈਟ੍ਰਿਕਸ

| ਸਥਿਤੀ | ਸਿਫ਼ਾਰਸ਼ | ਕਾਰਨ |
|----------|----------------|--------|
| **ਗੋਪਨੀਯਤਾ-ਸੰਵੇਦਨਸ਼ੀਲ ਡੇਟਾ** | 🏠 ਲੋਕਲ (Foundry) | ਡੇਟਾ ਕਦੇ ਵੀ ਡਿਵਾਈਸ ਤੋਂ ਬਾਹਰ ਨਹੀਂ ਜਾਂਦਾ |
| **ਗੁੰਝਲਦਾਰ ਤਰਕ-ਵਿਚਾਰ** | ☁️ ਕਲਾਊਡ (Azure OpenAI) | ਵੱਡੇ ਮਾਡਲਾਂ ਤੱਕ ਪਹੁੰਚ |
| **ਰੀਅਲ-ਟਾਈਮ ਚੈਟ** | 🏠 ਲੋਕਲ (Foundry) | ਘੱਟ ਲੇਟੈਂਸੀ, ਤੇਜ਼ ਜਵਾਬ |
| **ਦਸਤਾਵੇਜ਼ ਵਿਸ਼ਲੇਸ਼ਣ** | 🔄 ਹਾਈਬ੍ਰਿਡ | ਐਕਸਟ੍ਰੈਕਸ਼ਨ ਲਈ ਲੋਕਲ, ਵਿਸ਼ਲੇਸ਼ਣ ਲਈ ਕਲਾਊਡ |
| **ਕੋਡ ਬਣਾਉਣਾ** | 🏠 ਲੋਕਲ (Foundry) | ਗੋਪਨੀਯਤਾ + ਵਿਸ਼ੇਸ਼ ਮਾਡਲ |
| **ਖੋਜ ਕਾਰਜ** | ☁️ ਕਲਾਊਡ (Azure OpenAI) | ਵਿਸ਼ਾਲ ਗਿਆਨ ਅਧਾਰ ਦੀ ਲੋੜ |

### ਤਕਨਾਲੋਜੀ ਦੀ ਤੁਲਨਾ

| ਤਕਨਾਲੋਜੀ | ਵਰਤੋਂ ਦਾ ਮਾਮਲਾ | ਫ਼ਾਇਦੇ | ਨੁਕਸਾਨ |
|------------|----------|------|------|
| **Chainlit** | Python ਡਿਵੈਲਪਰ, ਤੇਜ਼ ਪ੍ਰੋਟੋਟਾਈਪਿੰਗ | ਆਸਾਨ ਸੈੱਟਅੱਪ, ਸਟ੍ਰੀਮਿੰਗ ਸਹਾਇਤਾ | ਸਿਰਫ਼ Python |
| **WebGPU** | ਵੱਧ ਤੋਂ ਵੱਧ ਗੋਪਨੀਯਤਾ, ਔਫ਼ਲਾਈਨ ਸਥਿਤੀਆਂ | ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਮੂਲ ਤੌਰ 'ਤੇ ਚੱਲਦਾ ਹੈ, ਸਰਵਰ ਦੀ ਲੋੜ ਨਹੀਂ | ਮਾਡਲ ਦਾ ਆਕਾਰ ਸੀਮਿਤ |
| **Open WebUI** | ਪ੍ਰੋਡਕਸ਼ਨ ਡਿਪਲਾਇਮੈਂਟ, ਟੀਮਾਂ | ਪੇਸ਼ੇਵਰ UI, ਵਰਤੋਂਕਾਰ ਪ੍ਰਬੰਧਨ | Docker ਦੀ ਲੋੜ ਹੈ |

## ਪੂਰਵ-ਲੋੜਾਂ

- **Foundry Local**: ਇੰਸਟਾਲ ਅਤੇ ਚੱਲ ਰਿਹਾ ਹੋਵੇ ([ਡਾਊਨਲੋਡ](https://aka.ms/foundry-local-installer))
- **Python**: ਵਰਚੁਅਲ ਇਨਵਾਇਰਨਮੈਂਟ ਨਾਲ 3.11 ਤੋਂ 3.13
- **Chainlit**: 2.12.0, ਇੱਥੋਂ ਇੰਸਟਾਲ ਕੀਤਾ ਗਿਆ `Module08/requirements.txt`
- **ਮਾਡਲ**: ਇੱਕ ਅਨੁਕੂਲ ਲੋਕਲ ਮਾਡਲ, ਜਿਵੇਂ ਕਿ `qwen3-0.6b`
- **ਬ੍ਰਾਊਜ਼ਰ**: Chrome/ਡੈਮੋ ਲਈ WebGPU ਸਹਾਇਤਾ ਵਾਲਾ Edge
- **Docker**: Open WebUI ਲਈ (ਵਿਕਲਪਿਕ)

## ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਸੈੱਟਅੱਪ

### 1. Python ਇਨਵਾਇਰਨਮੈਂਟ ਸੈੱਟਅੱਪ

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local ਸੈੱਟਅੱਪ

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

## ਨਮੂਨਾ ਐਪਲੀਕੇਸ਼ਨਾਂ

### Chainlit ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ

**ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ:**
- 🚀 **ਰੀਅਲ-ਟਾਈਮ ਸਟ੍ਰੀਮਿੰਗ**: ਟੋਕਨ ਬਣਦੇ ਹੀ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ
- 🛡️ **ਮਜ਼ਬੂਤ ਤਰੁੱਟੀ ਸੰਭਾਲ**: ਸੁਚਾਰੂ ਤੌਰ 'ਤੇ ਕੰਮ ਘਟਾਉਣਾ ਅਤੇ ਮੁੜ-ਪ੍ਰਾਪਤੀ
- 🎨 **ਆਧੁਨਿਕ UI**: ਪਹਿਲਾਂ ਤੋਂ ਹੀ ਪੇਸ਼ੇਵਰ ਚੈਟ ਇੰਟਰਫੇਸ
- 🔧 **ਲਚਕਦਾਰ ਸੰਰਚਨਾ**: ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲ ਅਤੇ ਆਟੋ-ਡਿਟੈਕਸ਼ਨ
- 📱 **ਜਵਾਬਦੇਹ ਡਿਜ਼ਾਈਨ**: ਡੈਸਕਟਾਪ ਅਤੇ ਮੋਬਾਈਲ ਡਿਵਾਈਸਾਂ 'ਤੇ ਕੰਮ ਕਰਦਾ ਹੈ

**ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ:**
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

### WebGPU ਬ੍ਰਾਊਜ਼ਰ ਡੈਮੋ

**ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ:**
- 🌐 **ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਮੂਲ ਰੂਪ ਵਿੱਚ AI**: ਸਰਵਰ ਦੀ ਲੋੜ ਨਹੀਂ, ਪੂਰੀ ਤਰ੍ਹਾਂ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਚੱਲਦਾ ਹੈ
- ⚡ **WebGPU ਐਕਸਲੇਰੇਸ਼ਨ**: ਉਪਲਬਧ ਹੋਣ 'ਤੇ ਹਾਰਡਵੇਅਰ ਐਕਸਲੇਰੇਸ਼ਨ
- 🔒 **ਵੱਧ ਤੋਂ ਵੱਧ ਗੋਪਨੀਯਤਾ**: ਕੋਈ ਵੀ ਡੇਟਾ ਕਦੇ ਵੀ ਤੁਹਾਡੀ ਡਿਵਾਈਸ ਤੋਂ ਬਾਹਰ ਨਹੀਂ ਜਾਂਦਾ
- 🎯 **ਇੰਸਟਾਲੇਸ਼ਨ ਦੀ ਲੋੜ ਨਹੀਂ**: ਕਿਸੇ ਵੀ ਅਨੁਕੂਲ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਕੰਮ ਕਰਦਾ ਹੈ
- 🔄 **ਸੁਚਾਰੂ ਵਿਕਲਪਿਕ ਪ੍ਰਬੰਧ**: WebGPU ਉਪਲਬਧ ਨਾ ਹੋਣ 'ਤੇ CPU 'ਤੇ ਚੱਲਦਾ ਹੈ

**ਚਲਾਉਣਾ:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI ਇੰਟੀਗ੍ਰੇਸ਼ਨ

**ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ:**
- 🎨 **ChatGPT ਵਰਗਾ ਇੰਟਰਫੇਸ**: ਪੇਸ਼ੇਵਰ ਅਤੇ ਜਾਣ-ਪਛਾਣ ਵਾਲਾ UI
- 👥 **ਕਈ ਵਰਤੋਂਕਾਰਾਂ ਲਈ ਸਹਾਇਤਾ**: ਵਰਤੋਂਕਾਰ ਖਾਤੇ ਅਤੇ ਗੱਲਬਾਤ ਦਾ ਇਤਿਹਾਸ
- 📁 **ਫ਼ਾਈਲ ਪ੍ਰੋਸੈਸਿੰਗ**: ਦਸਤਾਵੇਜ਼ ਅੱਪਲੋਡ ਕਰੋ ਅਤੇ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ
- 🔄 **ਮਾਡਲ ਬਦਲਣਾ**: ਵੱਖ-ਵੱਖ ਮਾਡਲਾਂ ਵਿਚਕਾਰ ਆਸਾਨੀ ਨਾਲ ਬਦਲੋ
- 🐳 **Docker ਡਿਪਲਾਇਮੈਂਟ**: ਪ੍ਰੋਡਕਸ਼ਨ ਲਈ ਤਿਆਰ ਕੰਟੇਨਰਾਈਜ਼ਡ ਸੈੱਟਅੱਪ

**ਤੁਰੰਤ ਸੈੱਟਅੱਪ:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## ਸੰਰਚਨਾ ਸੰਦਰਭ

### ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲ

| ਵੇਰੀਏਬਲ | ਵੇਰਵਾ | ਡਿਫ਼ਾਲਟ | ਉਦਾਹਰਨ |
|----------|-------------|---------|----------|
| `MODEL` | ਵਰਤਣ ਲਈ ਮਾਡਲ ਉਪਨਾਮ | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local ਐਂਡਪੌਇੰਟ | ਆਪੇ ਪਛਾਣਿਆ ਗਿਆ | `http://localhost:<port>` |
| `API_KEY` | API ਕੁੰਜੀ (ਲੋਕਲ ਵਰਤੋਂ ਲਈ ਵਿਕਲਪਿਕ) | `""` | `your-api-key` |

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

### ਆਮ ਸਮੱਸਿਆਵਾਂ

**Chainlit ਐਪਲੀਕੇਸ਼ਨ:**

1. **ਸੇਵਾ ਉਪਲਬਧ ਨਹੀਂ:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **ਪੋਰਟ ਟਕਰਾਅ:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python ਇਨਵਾਇਰਨਮੈਂਟ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU ਡੈਮੋ:**

1. **WebGPU ਸਮਰਥਿਤ ਨਹੀਂ:**
   - Chrome ਨੂੰ ਅੱਪਡੇਟ ਕਰੋ/Edge 113+
   - WebGPU ਚਾਲੂ ਕਰੋ: `chrome://flags/#enable-unsafe-webgpu`
   - GPU ਸਥਿਤੀ ਦੀ ਜਾਂਚ ਕਰੋ: `chrome://gpu`
   - ਡੈਮੋ ਆਪਣੇ ਆਪ CPU 'ਤੇ ਚੱਲੇਗਾ

2. **ਮਾਡਲ ਲੋਡ ਕਰਨ ਦੀਆਂ ਤਰੁੱਟੀਆਂ:**
   - ਮਾਡਲ ਡਾਊਨਲੋਡ ਕਰਨ ਲਈ ਇੰਟਰਨੈੱਟ ਕਨੈਕਸ਼ਨ ਯਕੀਨੀ ਬਣਾਓ
   - CORS ਤਰੁੱਟੀਆਂ ਲਈ ਬ੍ਰਾਊਜ਼ਰ ਕੰਸੋਲ ਦੀ ਜਾਂਚ ਕਰੋ
   - ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਸੀਂ HTTP ਰਾਹੀਂ ਸਰਵ ਕਰ ਰਹੇ ਹੋ (file: ਨਹੀਂ//)

**Open WebUI:**

1. **ਕਨੈਕਸ਼ਨ ਅਸਵੀਕਾਰ ਕੀਤਾ ਗਿਆ:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **ਮਾਡਲ ਦਿਖਾਈ ਨਹੀਂ ਦੇ ਰਹੇ:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### ਪੁਸ਼ਟੀਕਰਨ ਚੈੱਕਲਿਸਟ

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

## ਉੱਨਤ ਵਰਤੋਂ

### ਕਾਰਗੁਜ਼ਾਰੀ ਅਨੁਕੂਲਨ

**Chainlit:**
- ਕਾਰਗੁਜ਼ਾਰੀ ਹੋਰ ਤੇਜ਼ ਮਹਿਸੂਸ ਕਰਵਾਉਣ ਲਈ ਸਟ੍ਰੀਮਿੰਗ ਵਰਤੋ
- ਵੱਧ ਸਮਕਾਲੀ ਵਰਤੋਂ ਲਈ ਕਨੈਕਸ਼ਨ ਪੂਲਿੰਗ ਲਾਗੂ ਕਰੋ
- ਦੁਹਰਾਏ ਗਏ ਸਵਾਲਾਂ ਲਈ ਮਾਡਲ ਦੇ ਜਵਾਬ ਕੈਸ਼ ਕਰੋ
- ਲੰਬੇ ਗੱਲਬਾਤੀ ਇਤਿਹਾਸ ਨਾਲ ਮੈਮੋਰੀ ਦੀ ਵਰਤੋਂ 'ਤੇ ਨਜ਼ਰ ਰੱਖੋ

**WebGPU:**
- ਵੱਧ ਤੋਂ ਵੱਧ ਗੋਪਨੀਯਤਾ ਅਤੇ ਗਤੀ ਲਈ WebGPU ਵਰਤੋ
- ਛੋਟੇ ਮਾਡਲਾਂ ਲਈ ਮਾਡਲ ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਲਾਗੂ ਕਰੋ
- ਬੈਕਗ੍ਰਾਊਂਡ ਪ੍ਰੋਸੈਸਿੰਗ ਲਈ Web Workers ਵਰਤੋ
- ਕੰਪਾਇਲ ਕੀਤੇ ਮਾਡਲਾਂ ਨੂੰ ਬ੍ਰਾਊਜ਼ਰ ਸਟੋਰੇਜ ਵਿੱਚ ਕੈਸ਼ ਕਰੋ

**Open WebUI:**
- ਗੱਲਬਾਤ ਦਾ ਇਤਿਹਾਸ ਸੰਭਾਲਣ ਲਈ ਸਥਾਈ ਵਾਲਿਊਮ ਵਰਤੋ
- Docker ਕੰਟੇਨਰ ਲਈ ਸਰੋਤ ਸੀਮਾਵਾਂ ਸੰਰਚਿਤ ਕਰੋ
- ਵਰਤੋਂਕਾਰ ਡੇਟਾ ਲਈ ਬੈਕਅੱਪ ਰਣਨੀਤੀਆਂ ਲਾਗੂ ਕਰੋ
- SSL ਸਮਾਪਤੀ ਲਈ ਰਿਵਰਸ ਪ੍ਰੌਕਸੀ ਸੈੱਟ ਅੱਪ ਕਰੋ

### ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਪੈਟਰਨ

**ਹਾਈਬ੍ਰਿਡ ਲੋਕਲ/ਕਲਾਊਡ:**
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

**ਮਲਟੀ-ਮੋਡਲ ਪਾਈਪਲਾਈਨ:**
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

## ਪ੍ਰੋਡਕਸ਼ਨ ਡਿਪਲਾਇਮੈਂਟ

### ਸੁਰੱਖਿਆ ਸੰਬੰਧੀ ਵਿਚਾਰ

- **API ਕੁੰਜੀਆਂ**: ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲ ਵਰਤੋ, ਕਦੇ ਵੀ ਕੋਡ ਵਿੱਚ ਸਿੱਧੀ ਕੁੰਜੀ ਨਾ ਲਿਖੋ
- **ਨੈੱਟਵਰਕ**: ਪ੍ਰੋਡਕਸ਼ਨ ਵਿੱਚ HTTPS ਵਰਤੋ; ਟੀਮ ਦੀ ਪਹੁੰਚ ਲਈ VPN ਬਾਰੇ ਵਿਚਾਰ ਕਰੋ
- **ਪਹੁੰਚ ਨਿਯੰਤਰਣ**: Open WebUI ਲਈ ਪ੍ਰਮਾਣੀਕਰਨ ਲਾਗੂ ਕਰੋ
- **ਡੇਟਾ ਗੋਪਨੀਯਤਾ**: ਜਾਂਚੋ ਕਿ ਕਿਹੜਾ ਡੇਟਾ ਲੋਕਲ ਰਹਿੰਦਾ ਹੈ ਅਤੇ ਕਿਹੜਾ ਕਲਾਊਡ 'ਤੇ ਜਾਂਦਾ ਹੈ
- **ਅੱਪਡੇਟ**: Foundry Local ਅਤੇ ਕੰਟੇਨਰਾਂ ਨੂੰ ਅੱਪਡੇਟ ਰੱਖੋ

### ਨਿਗਰਾਨੀ ਅਤੇ ਰੱਖ-ਰਖਾਅ

- **ਹੈਲਥ ਜਾਂਚਾਂ**: ਐਂਡਪੌਇੰਟ ਨਿਗਰਾਨੀ ਲਾਗੂ ਕਰੋ
- **ਲੌਗਿੰਗ**: ਸਾਰੇ ਕੰਪੋਨੈਂਟਾਂ ਦੇ ਲੌਗ ਕੇਂਦਰੀਕ੍ਰਿਤ ਕਰੋ
- **ਮੈਟ੍ਰਿਕਸ**: ਜਵਾਬ ਸਮਾਂ, ਤਰੁੱਟੀ ਦਰਾਂ ਅਤੇ ਸਰੋਤ ਵਰਤੋਂ ਨੂੰ ਟ੍ਰੈਕ ਕਰੋ
- **ਬੈਕਅੱਪ**: ਗੱਲਬਾਤੀ ਡੇਟਾ ਅਤੇ ਸੰਰਚਨਾਵਾਂ ਦਾ ਨਿਯਮਿਤ ਬੈਕਅੱਪ

## ਹਵਾਲੇ ਅਤੇ ਸਰੋਤ

### ਦਸਤਾਵੇਜ਼ੀਕਰਨ
- [Chainlit ਦਸਤਾਵੇਜ਼ੀਕਰਨ](https://docs.chainlit.io/) - ਪੂਰੀ ਫ੍ਰੇਮਵਰਕ ਗਾਈਡ
- [Foundry Local ਦਸਤਾਵੇਜ਼ੀਕਰਨ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - ਅਧਿਕਾਰਤ Microsoft ਦਸਤਾਵੇਜ਼
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU ਇੰਟੀਗ੍ਰੇਸ਼ਨ
- [Open WebUI ਦਸਤਾਵੇਜ਼ੀਕਰਨ](https://docs.openwebui.com/) - ਉੱਨਤ ਸੰਰਚਨਾ

### ਨਮੂਨਾ ਫ਼ਾਈਲਾਂ
- [`app.py`](../../../../../Module08/samples/04/app.py) - ਪ੍ਰੋਡਕਸ਼ਨ Chainlit ਐਪਲੀਕੇਸ਼ਨ
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - ਸਿੱਖਿਆਤਮਕ ਨੋਟਬੁੱਕ
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - ਬ੍ਰਾਊਜ਼ਰ-ਆਧਾਰਿਤ AI ਇਨਫਰੈਂਸ
- [`open-webui-guide.md`](./open-webui-guide.md) - ਪੂਰਾ Open WebUI ਸੈੱਟਅੱਪ

### ਸੰਬੰਧਿਤ ਨਮੂਨੇ
- [ਸੈਸ਼ਨ 4 ਦਸਤਾਵੇਜ਼ੀਕਰਨ](../../04.CuttingEdgeModels.md) - ਪੂਰੀ ਸੈਸ਼ਨ ਗਾਈਡ
- [Foundry Local ਨਮੂਨੇ](https://github.com/microsoft/foundry-local/tree/main/samples) - ਅਧਿਕਾਰਤ ਨਮੂਨੇ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->