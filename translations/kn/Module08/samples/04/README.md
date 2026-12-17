# ಮಾದರಿ 04: Chainlit ಜೊತೆಗೆ ಉತ್ಪಾದನಾ ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು

Microsoft Foundry Local ಬಳಸಿ ಉತ್ಪಾದನೆಗೆ ಸಿದ್ಧವಾಗಿರುವ ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವ ಹಲವು ವಿಧಾನಗಳನ್ನು ತೋರಿಸುವ ಸಮಗ್ರ ಮಾದರಿ. ಇದರಲ್ಲಿ ಆಧುನಿಕ ವೆಬ್ ಇಂಟರ್‌ಫೇಸ್‌ಗಳು, ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರತಿಕ್ರಿಯೆಗಳು ಮತ್ತು ಅತ್ಯಾಧುನಿಕ ಬ್ರೌಸರ್ ತಂತ್ರಜ್ಞಾನಗಳು ಸೇರಿವೆ.

## ಇದರಲ್ಲಿ ಏನಿದೆ

- **🚀 Chainlit ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್** (`app.py`): ಸ್ಟ್ರೀಮಿಂಗ್ ಹೊಂದಿರುವ ಉತ್ಪಾದನೆಗೆ ಸಿದ್ಧವಾದ ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್
- **🌐 WebGPU ಡೆಮೊ** (`webgpu-demo/`): ಹಾರ್ಡ್‌ವೇರ್ ವೇಗವರ್ಧನೆಯೊಂದಿಗೆ ಬ್ರೌಸರ್ ಆಧಾರಿತ AI ನಿರ್ಣಯ
- **🎨 Open WebUI ಏಕೀಕರಣ** (`open-webui-guide.md`): ChatGPT ಮಾದರಿಯ ವೃತ್ತಿಪರ ಇಂಟರ್‌ಫೇಸ್
- **📚 ಶೈಕ್ಷಣಿಕ ನೋಟ್‌ಬುಕ್** (`chainlit_app.ipynb`): ಸಂವಾದಾತ್ಮಕ ಕಲಿಕಾ ಸಾಮಗ್ರಿಗಳು

## ತ್ವರಿತ ಪ್ರಾರಂಭ

### 1. Chainlit ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

ಇಲ್ಲಿ ತೆರೆಯುತ್ತದೆ: `http://localhost:8080`

### 2. WebGPU ಬ್ರೌಸರ್ ಡೆಮೊ

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

ಇಲ್ಲಿ ತೆರೆಯುತ್ತದೆ: `http://localhost:5173`

### 3. Open WebUI ಹೊಂದಿಕೆ

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

ಇಲ್ಲಿ ತೆರೆಯುತ್ತದೆ: `http://localhost:3000`

## ಆರ್ಕಿಟೆಕ್ಚರ್ ಮಾದರಿಗಳು

### ಸ್ಥಳೀಯ vs ಕ್ಲೌಡ್ ನಿರ್ಧಾರ ಮ್ಯಾಟ್ರಿಕ್ಸ್

| ಸನ್ನಿವೇಶ | ಶಿಫಾರಸು | ಕಾರಣ |
|----------|----------------|--------|
| **ಗೌಪ್ಯತೆಗೆ ಸಂವೇದನಾಶೀಲ ಡೇಟಾ** | 🏠 ಸ್ಥಳೀಯ (Foundry) | ಡೇಟಾ ಎಂದಿಗೂ ಸಾಧನದಿಂದ ಹೊರಹೋಗುವುದಿಲ್ಲ |
| **ಸಂಕೀರ್ಣ ತಾರ್ಕಿಕ ವಿಶ್ಲೇಷಣೆ** | ☁️ ಕ್ಲೌಡ್ (Azure OpenAI) | ದೊಡ್ಡ ಮಾದರಿಗಳಿಗೆ ಪ್ರವೇಶ |
| **ನೈಜ-ಸಮಯದ ಚಾಟ್** | 🏠 ಸ್ಥಳೀಯ (Foundry) | ಕಡಿಮೆ ವಿಳಂಬ, ವೇಗವಾದ ಪ್ರತಿಕ್ರಿಯೆಗಳು |
| **ದಾಖಲೆಗಳ ವಿಶ್ಲೇಷಣೆ** | 🔄 ಹೈಬ್ರಿಡ್ | ಮಾಹಿತಿ ಹೊರತೆಗೆಯಲು ಸ್ಥಳೀಯ, ವಿಶ್ಲೇಷಣೆಗೆ ಕ್ಲೌಡ್ |
| **ಕೋಡ್ ರಚನೆ** | 🏠 ಸ್ಥಳೀಯ (Foundry) | ಗೌಪ್ಯತೆ + ವಿಶೇಷ ಮಾದರಿಗಳು |
| **ಸಂಶೋಧನಾ ಕಾರ್ಯಗಳು** | ☁️ ಕ್ಲೌಡ್ (Azure OpenAI) | ವಿಸ್ತೃತ ಜ್ಞಾನಾಧಾರ ಅಗತ್ಯ |

### ತಂತ್ರಜ್ಞಾನ ಹೋಲಿಕೆ

| ತಂತ್ರಜ್ಞಾನ | ಬಳಕೆಯ ಸಂದರ್ಭ | ಅನುಕೂಲಗಳು | ಅನನುಕೂಲಗಳು |
|------------|----------|------|------|
| **Chainlit** | Python ಡೆವಲಪರ್‌ಗಳು, ತ್ವರಿತ ಪ್ರೋಟೋಟೈಪಿಂಗ್ | ಸುಲಭ ಹೊಂದಿಕೆ, ಸ್ಟ್ರೀಮಿಂಗ್ ಬೆಂಬಲ | Python ಮಾತ್ರ |
| **WebGPU** | ಗರಿಷ್ಠ ಗೌಪ್ಯತೆ, ಆಫ್‌ಲೈನ್ ಸನ್ನಿವೇಶಗಳು | ಬ್ರೌಸರ್‌ನಲ್ಲೇ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ, ಸರ್ವರ್ ಅಗತ್ಯವಿಲ್ಲ | ಮಾದರಿಯ ಗಾತ್ರ ಸೀಮಿತ |
| **Open WebUI** | ಉತ್ಪಾದನಾ ನಿಯೋಜನೆ, ತಂಡಗಳು | ವೃತ್ತಿಪರ UI, ಬಳಕೆದಾರ ನಿರ್ವಹಣೆ | Docker ಅಗತ್ಯವಿದೆ |

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- **Foundry Local**: ಸ್ಥಾಪಿಸಿ ಚಾಲನೆಯಲ್ಲಿರಬೇಕು ([ಡೌನ್‌ಲೋಡ್](https://aka.ms/foundry-local-installer))
- **Python**: ವರ್ಚುವಲ್ ಪರಿಸರದೊಂದಿಗೆ 3.11 ರಿಂದ 3.13
- **Chainlit**: 2.12.0, ಇಲ್ಲಿಂದ ಸ್ಥಾಪಿಸಿ `Module08/requirements.txt`
- **ಮಾದರಿ**: ಹೊಂದಾಣಿಕೆಯ ಸ್ಥಳೀಯ ಮಾದರಿ, ಉದಾಹರಣೆಗೆ `qwen3-0.6b`
- **ಬ್ರೌಸರ್**: Chrome/ಡೆಮೊಗಳಿಗಾಗಿ WebGPU ಬೆಂಬಲವಿರುವ Edge
- **Docker**: Open WebUI ಗಾಗಿ (ಐಚ್ಛಿಕ)

## ಸ್ಥಾಪನೆ ಮತ್ತು ಹೊಂದಿಕೆ

### 1. Python ಪರಿಸರದ ಹೊಂದಿಕೆ

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local ಹೊಂದಿಕೆ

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

## ಮಾದರಿ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು

### Chainlit ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್

**ವೈಶಿಷ್ಟ್ಯಗಳು:**
- 🚀 **ನೈಜ-ಸಮಯದ ಸ್ಟ್ರೀಮಿಂಗ್**: ಟೋಕನ್‌ಗಳು ರಚನೆಯಾಗುವಂತೆಯೇ ಕಾಣಿಸುತ್ತವೆ
- 🛡️ **ದೃಢವಾದ ದೋಷ ನಿರ್ವಹಣೆ**: ತೊಂದರೆ ಬಂದಾಗಲೂ ಸರಾಗವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವಿಕೆ ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆ
- 🎨 **ಆಧುನಿಕ UI**: ತಕ್ಷಣ ಬಳಸಬಹುದಾದ ವೃತ್ತಿಪರ ಚಾಟ್ ಇಂಟರ್‌ಫೇಸ್
- 🔧 **ಹೊಂದಿಕೊಳ್ಳುವ ಸಂರಚನೆ**: ಪರಿಸರ ಚರಗಳು ಮತ್ತು ಸ್ವಯಂ ಪತ್ತೆ
- 📱 **ಪ್ರತಿಕ್ರಿಯಾಶೀಲ ವಿನ್ಯಾಸ**: ಡೆಸ್ಕ್‌ಟಾಪ್ ಮತ್ತು ಮೊಬೈಲ್ ಸಾಧನಗಳಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ

**ತ್ವರಿತ ಪ್ರಾರಂಭ:**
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

### WebGPU ಬ್ರೌಸರ್ ಡೆಮೊ

**ವೈಶಿಷ್ಟ್ಯಗಳು:**
- 🌐 **ಬ್ರೌಸರ್‌ನಲ್ಲೇ ಕಾರ್ಯನಿರ್ವಹಿಸುವ AI**: ಸರ್ವರ್ ಅಗತ್ಯವಿಲ್ಲ, ಸಂಪೂರ್ಣವಾಗಿ ಬ್ರೌಸರ್‌ನಲ್ಲೇ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ
- ⚡ **WebGPU ವೇಗವರ್ಧನೆ**: ಲಭ್ಯವಿದ್ದಾಗ ಹಾರ್ಡ್‌ವೇರ್ ವೇಗವರ್ಧನೆ
- 🔒 **ಗರಿಷ್ಠ ಗೌಪ್ಯತೆ**: ಯಾವುದೇ ಡೇಟಾ ನಿಮ್ಮ ಸಾಧನದಿಂದ ಹೊರಹೋಗುವುದಿಲ್ಲ
- 🎯 **ಸ್ಥಾಪನೆ ಅಗತ್ಯವಿಲ್ಲ**: ಯಾವುದೇ ಹೊಂದಾಣಿಕೆಯ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ
- 🔄 **ತೊಂದರೆ ಬಂದಾಗ ಸರಾಗ ಪರ್ಯಾಯ**: WebGPU ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ CPU ಬಳಕೆಗೆ ಬದಲಾಗುತ್ತದೆ

**ಚಾಲನೆ:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI ಏಕೀಕರಣ

**ವೈಶಿಷ್ಟ್ಯಗಳು:**
- 🎨 **ChatGPT ಮಾದರಿಯ ಇಂಟರ್‌ಫೇಸ್**: ವೃತ್ತಿಪರ, ಪರಿಚಿತ UI
- 👥 **ಬಹು-ಬಳಕೆದಾರರ ಬೆಂಬಲ**: ಬಳಕೆದಾರ ಖಾತೆಗಳು ಮತ್ತು ಸಂಭಾಷಣೆ ಇತಿಹಾಸ
- 📁 **ಫೈಲ್ ಪ್ರಕ್ರಿಯೆಗೊಳಿಸುವಿಕೆ**: ದಾಖಲೆಗಳನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ ವಿಶ್ಲೇಷಿಸಿ
- 🔄 **ಮಾದರಿ ಬದಲಾವಣೆ**: ವಿವಿಧ ಮಾದರಿಗಳ ನಡುವೆ ಸುಲಭವಾಗಿ ಬದಲಾಯಿಸುವಿಕೆ
- 🐳 **Docker ನಿಯೋಜನೆ**: ಉತ್ಪಾದನೆಗೆ ಸಿದ್ಧವಾದ ಕಂಟೇನರ್ ಆಧಾರಿತ ಹೊಂದಿಕೆ

**ತ್ವರಿತ ಹೊಂದಿಕೆ:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## ಸಂರಚನೆ ಉಲ್ಲೇಖ

### ಪರಿಸರ ಚರಗಳು

| ಚರ | ವಿವರಣೆ | ಡೀಫಾಲ್ಟ್ | ಉದಾಹರಣೆ |
|----------|-------------|---------|----------|
| `MODEL` | ಬಳಸಬೇಕಾದ ಮಾದರಿ ಅಲಿಯಾಸ್ | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local ಎಂಡ್‌ಪಾಯಿಂಟ್ | ಸ್ವಯಂ ಪತ್ತೆಮಾಡಲಾಗಿದೆ | `http://localhost:<port>` |
| `API_KEY` | API ಕೀ (ಸ್ಥಳೀಯ ಬಳಕೆಗೆ ಐಚ್ಛಿಕ) | `""` | `your-api-key` |

## ದೋಷನಿವಾರಣೆ

### ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು

**Chainlit ಅಪ್ಲಿಕೇಶನ್:**

1. **ಸೇವೆ ಲಭ್ಯವಿಲ್ಲ:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **ಪೋರ್ಟ್ ಸಂಘರ್ಷಗಳು:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python ಪರಿಸರದ ಸಮಸ್ಯೆಗಳು:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU ಡೆಮೊ:**

1. **WebGPU ಬೆಂಬಲಿತವಲ್ಲ:**
   - Chrome ಗೆ ನವೀಕರಿಸಿ/Edge 113+
   - WebGPU ಸಕ್ರಿಯಗೊಳಿಸಿ: `chrome://flags/#enable-unsafe-webgpu`
   - GPU ಸ್ಥಿತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ: `chrome://gpu`
   - ಡೆಮೊ ಸ್ವಯಂಚಾಲಿತವಾಗಿ CPU ಗೆ ಬದಲಾಗುತ್ತದೆ

2. **ಮಾದರಿ ಲೋಡ್ ಮಾಡುವ ದೋಷಗಳು:**
   - ಮಾದರಿ ಡೌನ್‌ಲೋಡ್ ಮಾಡಲು ಇಂಟರ್ನೆಟ್ ಸಂಪರ್ಕವಿದೆಯೆಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ
   - CORS ದೋಷಗಳಿಗಾಗಿ ಬ್ರೌಸರ್ ಕನ್ಸೋಲ್ ಪರಿಶೀಲಿಸಿ
   - HTTP ಮೂಲಕ ಸೇವೆ ನೀಡುತ್ತಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ (file: ಮೂಲಕ ಅಲ್ಲ//)

**Open WebUI:**

1. **ಸಂಪರ್ಕ ನಿರಾಕರಿಸಲಾಗಿದೆ:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **ಮಾದರಿಗಳು ಕಾಣಿಸುತ್ತಿಲ್ಲ:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### ಪರಿಶೀಲನಾ ಪಟ್ಟಿ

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

## ಸುಧಾರಿತ ಬಳಕೆ

### ಕಾರ್ಯಕ್ಷಮತೆ ಸುಧಾರಣೆ

**Chainlit:**
- ಅನುಭವಕ್ಕೆ ಉತ್ತಮ ಕಾರ್ಯಕ್ಷಮತೆ ನೀಡಲು ಸ್ಟ್ರೀಮಿಂಗ್ ಬಳಸಿ
- ಹೆಚ್ಚಿನ ಸಮಕಾಲೀನ ಬಳಕೆಗೆ ಸಂಪರ್ಕ ಪೂಲಿಂಗ್ ಅಳವಡಿಸಿ
- ಪುನರಾವರ್ತಿತ ಪ್ರಶ್ನೆಗಳಿಗಾಗಿ ಮಾದರಿ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಕ್ಯಾಶ್ ಮಾಡಿ
- ದೊಡ್ಡ ಸಂಭಾಷಣೆ ಇತಿಹಾಸಗಳೊಂದಿಗೆ ಮೆಮೊರಿ ಬಳಕೆಯನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಿ

**WebGPU:**
- ಗರಿಷ್ಠ ಗೌಪ್ಯತೆ ಮತ್ತು ವೇಗಕ್ಕಾಗಿ WebGPU ಬಳಸಿ
- ಚಿಕ್ಕ ಮಾದರಿಗಳಿಗಾಗಿ ಮಾದರಿ ಕ್ವಾಂಟೈಸೇಶನ್ ಅಳವಡಿಸಿ
- ಹಿನ್ನೆಲೆ ಪ್ರಕ್ರಿಯೆಗಾಗಿ Web Workers ಬಳಸಿ
- ಸಂಕಲಿತ ಮಾದರಿಗಳನ್ನು ಬ್ರೌಸರ್ ಸಂಗ್ರಹಣೆಯಲ್ಲಿ ಕ್ಯಾಶ್ ಮಾಡಿ

**Open WebUI:**
- ಸಂಭಾಷಣೆ ಇತಿಹಾಸಕ್ಕಾಗಿ ಶಾಶ್ವತ ವಾಲ್ಯೂಮ್‌ಗಳನ್ನು ಬಳಸಿ
- Docker ಕಂಟೇನರ್‌ಗಾಗಿ ಸಂಪನ್ಮೂಲ ಮಿತಿಗಳನ್ನು ಸಂರಚಿಸಿ
- ಬಳಕೆದಾರರ ಡೇಟಾಕ್ಕಾಗಿ ಬ್ಯಾಕಪ್ ತಂತ್ರಗಳನ್ನು ಅಳವಡಿಸಿ
- SSL ಮುಕ್ತಾಯಕ್ಕಾಗಿ ರಿವರ್ಸ್ ಪ್ರಾಕ್ಸಿ ಹೊಂದಿಸಿ

### ಏಕೀಕರಣ ಮಾದರಿಗಳು

**ಹೈಬ್ರಿಡ್ ಸ್ಥಳೀಯ/ಕ್ಲೌಡ್:**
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

**ಬಹು-ಮಾದರಿ ಪೈಪ್‌ಲೈನ್:**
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

## ಉತ್ಪಾದನಾ ನಿಯೋಜನೆ

### ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು

- **API ಕೀಗಳು**: ಪರಿಸರ ಚರಗಳನ್ನು ಬಳಸಿ, ಕೋಡ್‌ನಲ್ಲಿ ಎಂದಿಗೂ ನೇರವಾಗಿ ಸೇರಿಸಬೇಡಿ
- **ನೆಟ್‌ವರ್ಕ್**: ಉತ್ಪಾದನೆಯಲ್ಲಿ HTTPS ಬಳಸಿ, ತಂಡದ ಪ್ರವೇಶಕ್ಕಾಗಿ VPN ಪರಿಗಣಿಸಿ
- **ಪ್ರವೇಶ ನಿಯಂತ್ರಣ**: Open WebUI ಗಾಗಿ ದೃಢೀಕರಣ ಅಳವಡಿಸಿ
- **ಡೇಟಾ ಗೌಪ್ಯತೆ**: ಯಾವ ಡೇಟಾ ಸ್ಥಳೀಯವಾಗಿ ಉಳಿಯುತ್ತದೆ ಮತ್ತು ಯಾವುದು ಕ್ಲೌಡ್‌ಗೆ ಹೋಗುತ್ತದೆ ಎಂಬುದನ್ನು ಪರಿಶೀಲಿಸಿ
- **ನವೀಕರಣಗಳು**: Foundry Local ಮತ್ತು ಕಂಟೇನರ್‌ಗಳನ್ನು ನವೀಕೃತವಾಗಿರಿಸಿ

### ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ನಿರ್ವಹಣೆ

- **ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಗಳು**: ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮೇಲ್ವಿಚಾರಣೆ ಅಳವಡಿಸಿ
- **ಲಾಗಿಂಗ್**: ಎಲ್ಲಾ ಘಟಕಗಳ ಲಾಗ್‌ಗಳನ್ನು ಕೇಂದ್ರೀಕರಿಸಿ
- **ಮೆಟ್ರಿಕ್‌ಗಳು**: ಪ್ರತಿಕ್ರಿಯೆ ಸಮಯ, ದೋಷ ಪ್ರಮಾಣ ಮತ್ತು ಸಂಪನ್ಮೂಲ ಬಳಕೆಯನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಿ
- **ಬ್ಯಾಕಪ್**: ಸಂಭಾಷಣೆ ಡೇಟಾ ಮತ್ತು ಸಂರಚನೆಗಳ ನಿಯಮಿತ ಬ್ಯಾಕಪ್

## ಉಲ್ಲೇಖಗಳು ಮತ್ತು ಸಂಪನ್ಮೂಲಗಳು

### ದಸ್ತಾವೇಜೀಕರಣ
- [Chainlit ದಸ್ತಾವೇಜೀಕರಣ](https://docs.chainlit.io/) - ಸಂಪೂರ್ಣ ಫ್ರೇಮ್‌ವರ್ಕ್ ಮಾರ್ಗದರ್ಶಿ
- [Foundry Local ದಸ್ತಾವೇಜೀಕರಣ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - ಅಧಿಕೃತ Microsoft ದಸ್ತಾವೇಜುಗಳು
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU ಏಕೀಕರಣ
- [Open WebUI ದಸ್ತಾವೇಜೀಕರಣ](https://docs.openwebui.com/) - ಸುಧಾರಿತ ಸಂರಚನೆ

### ಮಾದರಿ ಫೈಲ್‌ಗಳು
- [`app.py`](../../../../../Module08/samples/04/app.py) - ಉತ್ಪಾದನೆಗೆ ಸಿದ್ಧವಾದ Chainlit ಅಪ್ಲಿಕೇಶನ್
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - ಶೈಕ್ಷಣಿಕ ನೋಟ್‌ಬುಕ್
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - ಬ್ರೌಸರ್ ಆಧಾರಿತ AI ನಿರ್ಣಯ
- [`open-webui-guide.md`](./open-webui-guide.md) - ಸಂಪೂರ್ಣ Open WebUI ಹೊಂದಿಕೆ

### ಸಂಬಂಧಿತ ಮಾದರಿಗಳು
- [ಅಧಿವೇಶನ 4 ದಸ್ತಾವೇಜೀಕರಣ](../../04.CuttingEdgeModels.md) - ಸಂಪೂರ್ಣ ಅಧಿವೇಶನ ಮಾರ್ಗದರ್ಶಿ
- [Foundry Local ಮಾದರಿಗಳು](https://github.com/microsoft/foundry-local/tree/main/samples) - ಅಧಿಕೃತ ಮಾದರಿಗಳು

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->