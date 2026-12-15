# Open WebUI + Foundry Local ਏਕੀਕਰਨ ਗਾਈਡ

ਇਹ ਗਾਈਡ ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ ਆਪਣੇ ਸਥਾਨਕ AI ਮਾਡਲਾਂ ਨਾਲ ਚੱਲਣ ਵਾਲੇ ਪੇਸ਼ੇਵਰ ChatGPT-ਵਰਗੇ ਇੰਟਰਫੇਸ ਲਈ Open WebUI ਨੂੰ Microsoft Foundry Local ਨਾਲ ਕਿਵੇਂ ਜੋੜਨਾ ਹੈ।

## ਝਲਕ

Open WebUI ਇੱਕ ਆਧੁਨਿਕ, ਵਰਤੋਂਕਾਰ-ਅਨੁਕੂਲ ਚੈਟ ਇੰਟਰਫੇਸ ਦਿੰਦਾ ਹੈ, ਜੋ ਕਿਸੇ ਵੀ OpenAI-ਅਨੁਕੂਲ API ਨਾਲ ਜੁੜ ਸਕਦਾ ਹੈ। ਇਸਨੂੰ Foundry Local ਨਾਲ ਜੋੜਨ ਨਾਲ ਤੁਹਾਨੂੰ ਇਹ ਸਹੂਲਤਾਂ ਮਿਲਦੀਆਂ ਹਨ:

- **ਪੇਸ਼ੇਵਰ UI**: ਆਧੁਨਿਕ ਡਿਜ਼ਾਈਨ ਵਾਲਾ ChatGPT-ਵਰਗਾ ਇੰਟਰਫੇਸ
- **ਸਥਾਨਕ ਗੋਪਨੀਯਤਾ**: ਸਾਰੀ ਪ੍ਰਕਿਰਿਆ ਤੁਹਾਡੀ ਡਿਵਾਈਸ ਉੱਤੇ ਹੁੰਦੀ ਹੈ
- **ਮਾਡਲ ਬਦਲਣਾ**: ਵੱਖ-ਵੱਖ ਸਥਾਨਕ ਮਾਡਲਾਂ ਵਿਚਕਾਰ ਆਸਾਨੀ ਨਾਲ ਬਦਲੋ
- **ਗੱਲਬਾਤ ਦਾ ਇਤਿਹਾਸ**: ਗੱਲਬਾਤ ਦਾ ਇਤਿਹਾਸ ਅਤੇ ਸੰਦਰਭ ਸੰਭਾਲ ਕੇ ਰੱਖੋ
- **ਫ਼ਾਈਲਾਂ ਅੱਪਲੋਡ ਕਰਨਾ**: ਦਸਤਾਵੇਜ਼ਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਅਤੇ ਫ਼ਾਈਲਾਂ ਦੀ ਪ੍ਰਕਿਰਿਆ ਕਰਨ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ
- **ਕਸਟਮ ਪਰਸੋਨਾ**: ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਅਤੇ ਭੂਮਿਕਾ ਨੂੰ ਆਪਣੀ ਮਰਜ਼ੀ ਮੁਤਾਬਕ ਬਣਾਉਣਾ

## ਪੂਰਵ-ਲੋੜਾਂ

### ਲੋੜੀਂਦਾ ਸਾਫਟਵੇਅਰ

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### ਮਾਡਲ ਲੋਡ ਕਰੋ

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## ਤੁਰੰਤ ਸੈੱਟਅੱਪ (ਸਿਫ਼ਾਰਸ਼ੀ)

### ਕਦਮ 1: Docker ਨਾਲ Open WebUI ਚਲਾਓ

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

### ਕਦਮ 2: ਸ਼ੁਰੂਆਤੀ ਸੈੱਟਅੱਪ

1. **ਬ੍ਰਾਊਜ਼ਰ ਖੋਲ੍ਹੋ**: ਇਸ ਪਤੇ 'ਤੇ ਜਾਓ `http://localhost:3000`
2. **ਖਾਤਾ ਬਣਾਓ**: ਐਡਮਿਨ ਵਰਤੋਂਕਾਰ ਸੈੱਟ ਅੱਪ ਕਰੋ (ਪਹਿਲਾ ਵਰਤੋਂਕਾਰ ਐਡਮਿਨ ਬਣ ਜਾਂਦਾ ਹੈ)
3. **ਕਨੈਕਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ**: ਮਾਡਲ ਆਪਣੇ ਆਪ ਡ੍ਰੌਪਡਾਊਨ ਵਿੱਚ ਦਿਖਾਈ ਦੇਣੇ ਚਾਹੀਦੇ ਹਨ

### ਕਦਮ 3: ਕਨੈਕਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ

1. ਡ੍ਰੌਪਡਾਊਨ ਵਿੱਚੋਂ ਆਪਣਾ ਮਾਡਲ ਚੁਣੋ (ਜਿਵੇਂ, "qwen3-0.6b")
2. ਇੱਕ ਟੈਸਟ ਸੁਨੇਹਾ ਲਿਖੋ: "ਸਤ ਸ੍ਰੀ ਅਕਾਲ! ਕੀ ਤੁਸੀਂ ਆਪਣੀ ਜਾਣ-ਪਛਾਣ ਕਰਵਾ ਸਕਦੇ ਹੋ?"
3. ਤੁਹਾਨੂੰ ਆਪਣੇ ਸਥਾਨਕ ਮਾਡਲ ਵੱਲੋਂ ਲਗਾਤਾਰ ਆਉਂਦਾ ਜਵਾਬ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ

## ਉੱਨਤ ਸੰਰਚਨਾ

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

| ਵੇਰੀਏਬਲ | ਮਕਸਦ | ਮੂਲ ਮੁੱਲ | ਉਦਾਹਰਨ |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local ਐਂਡਪੌਇੰਟ | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API ਕੁੰਜੀ (ਲੋੜੀਂਦੀ ਹੈ, ਪਰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਵਰਤੀ ਨਹੀਂ ਜਾਂਦੀ) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | ਸੈਸ਼ਨ ਇਨਕ੍ਰਿਪਸ਼ਨ ਕੁੰਜੀ | ਆਪਣੇ ਆਪ ਤਿਆਰ ਹੁੰਦੀ ਹੈ | `your-secret-key` |
| `ENABLE_SIGNUP` | ਨਵੇਂ ਵਰਤੋਂਕਾਰਾਂ ਦੀ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਦੀ ਇਜਾਜ਼ਤ ਦਿਓ | `True` | `False` |

### ਹੱਥੀਂ ਸੰਰਚਨਾ (ਵਿਕਲਪਕ ਤਰੀਕਾ)

ਜੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਕੰਮ ਨਾ ਕਰਨ, ਤਾਂ ਹੱਥੀਂ ਸੰਰਚਨਾ ਕਰੋ:

1. **ਸੈਟਿੰਗਾਂ ਖੋਲ੍ਹੋ**: ਸੈਟਿੰਗਾਂ 'ਤੇ ਕਲਿੱਕ ਕਰੋ (ਗੀਅਰ ਆਈਕਨ)
2. **ਕਨੈਕਸ਼ਨਾਂ 'ਤੇ ਜਾਓ**: ਸੈਟਿੰਗਾਂ → ਕਨੈਕਸ਼ਨ → OpenAI
3. **API ਵੇਰਵੇ ਸੈੱਟ ਕਰੋ**:
   - API ਬੇਸ URL: `http://host.docker.internal:<port>/v1`
   - API ਕੁੰਜੀ: `foundry-local-key` (ਕੋਈ ਵੀ ਮੁੱਲ ਕੰਮ ਕਰੇਗਾ)
4. **ਸੰਭਾਲੋ ਅਤੇ ਜਾਂਚੋ**: "ਸੰਭਾਲੋ" 'ਤੇ ਕਲਿੱਕ ਕਰੋ, ਫਿਰ ਕਿਸੇ ਮਾਡਲ ਨਾਲ ਜਾਂਚ ਕਰੋ

### ਸਥਾਈ ਡਾਟਾ ਸਟੋਰੇਜ

ਗੱਲਬਾਤਾਂ ਅਤੇ ਸੈਟਿੰਗਾਂ ਨੂੰ ਸਥਾਈ ਤੌਰ 'ਤੇ ਸੰਭਾਲਣ ਲਈ:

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

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

### ਕਨੈਕਸ਼ਨ ਸਮੱਸਿਆਵਾਂ

**ਸਮੱਸਿਆ**: "ਕਨੈਕਸ਼ਨ ਰੱਦ ਹੋ ਗਿਆ" ਜਾਂ ਮਾਡਲ ਲੋਡ ਨਹੀਂ ਹੋ ਰਹੇ

**ਹੱਲ**:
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

### ਮਾਡਲ ਦਿਖਾਈ ਨਹੀਂ ਦੇ ਰਿਹਾ

**ਸਮੱਸਿਆ**: Open WebUI ਦੇ ਡ੍ਰੌਪਡਾਊਨ ਵਿੱਚ ਕੋਈ ਮਾਡਲ ਨਹੀਂ ਦਿਖਦਾ

**ਡੀਬੱਗ ਕਰਨ ਦੇ ਕਦਮ**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**ਹੱਲ**: ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਮਾਡਲ ਠੀਕ ਤਰ੍ਹਾਂ ਲੋਡ ਕੀਤਾ ਗਿਆ ਹੈ:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker ਨੈੱਟਵਰਕ ਸਮੱਸਿਆਵਾਂ

**ਸਮੱਸਿਆ**: `host.docker.internal` ਨਾਮ ਰਿਜ਼ੌਲਵ ਨਹੀਂ ਹੋ ਰਿਹਾ

**Windows ਹੱਲ**:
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

**ਵਿਕਲਪਕ ਤਰੀਕਾ**: ਆਪਣੀ ਮਸ਼ੀਨ ਦਾ IP ਲੱਭੋ:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### ਕਾਰਗੁਜ਼ਾਰੀ ਸਮੱਸਿਆਵਾਂ

**ਜਵਾਬ ਹੌਲੀ ਆਉਂਦੇ ਹਨ**:
1. ਜਾਂਚੋ ਕਿ ਮਾਡਲ GPU ਐਕਸਲਰੇਸ਼ਨ ਵਰਤ ਰਿਹਾ ਹੈ: `foundry model ls`
2. ਜਾਂਚੋ ਕਿ ਸਿਸਟਮ ਸਰੋਤ ਕਾਫ਼ੀ ਹਨ (RAM/GPU ਮੈਮੋਰੀ)
3. ਜਾਂਚ ਲਈ ਛੋਟਾ ਮਾਡਲ ਵਰਤਣ ਬਾਰੇ ਸੋਚੋ

**ਮੈਮੋਰੀ ਸਮੱਸਿਆਵਾਂ**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## ਵਰਤੋਂ ਗਾਈਡ

### ਮੂਲ ਚੈਟ

1. **ਮਾਡਲ ਚੁਣੋ**: ਡ੍ਰੌਪਡਾਊਨ ਵਿੱਚੋਂ ਚੁਣੋ (ਇੱਥੇ Foundry Local ਮਾਡਲ ਦਿਖਦੇ ਹਨ)
2. **ਸੁਨੇਹਾ ਲਿਖੋ**: ਹੇਠਾਂ ਦਿੱਤਾ ਟੈਕਸਟ ਇਨਪੁੱਟ ਵਰਤੋ
3. **ਭੇਜੋ**: Enter ਦਬਾਓ ਜਾਂ ਭੇਜੋ ਬਟਨ 'ਤੇ ਕਲਿੱਕ ਕਰੋ
4. **ਜਵਾਬ ਵੇਖੋ**: ਰੀਅਲ-ਟਾਈਮ ਵਿੱਚ ਲਗਾਤਾਰ ਆਉਂਦਾ ਜਵਾਬ ਵੇਖੋ

### ਉੱਨਤ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

**ਫ਼ਾਈਲ ਅੱਪਲੋਡ**:
1. ਪੇਪਰਕਲਿੱਪ ਆਈਕਨ 'ਤੇ ਕਲਿੱਕ ਕਰੋ
2. ਦਸਤਾਵੇਜ਼ ਅੱਪਲੋਡ ਕਰੋ (PDF, TXT ਆਦਿ)
3. ਸਮੱਗਰੀ ਬਾਰੇ ਸਵਾਲ ਪੁੱਛੋ
4. ਮਾਡਲ ਦਸਤਾਵੇਜ਼ ਦੇ ਆਧਾਰ 'ਤੇ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੇਗਾ ਅਤੇ ਜਵਾਬ ਦੇਵੇਗਾ

**ਕਸਟਮ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ**:
1. ਸੈਟਿੰਗਾਂ → ਵਿਅਕਤੀਗਤ ਬਣਾਉਣਾ
2. ਕਸਟਮ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਸੈੱਟ ਕਰੋ
3. AI ਦੀ ਇਕਸਾਰ ਸ਼ਖ਼ਸੀਅਤ ਅਤੇ/ਵਿਹਾਰ ਬਣਾਉਂਦਾ ਹੈ

**ਗੱਲਬਾਤ ਪ੍ਰਬੰਧਨ**:
- **ਨਵੀਂ ਚੈਟ**: ਨਵੀਂ ਗੱਲਬਾਤ ਸ਼ੁਰੂ ਕਰਨ ਲਈ "+" 'ਤੇ ਕਲਿੱਕ ਕਰੋ
- **ਚੈਟ ਇਤਿਹਾਸ**: ਸਾਈਡਬਾਰ ਤੋਂ ਪਿਛਲੀਆਂ ਗੱਲਬਾਤਾਂ ਤੱਕ ਪਹੁੰਚੋ
- **ਨਿਰਯਾਤ**: ਚੈਟ ਇਤਿਹਾਸ ਨੂੰ ਟੈਕਸਟ ਵਜੋਂ ਡਾਊਨਲੋਡ ਕਰੋ/JSON

**ਮਾਡਲ ਦੀ ਤੁਲਨਾ**:
1. ਇੱਕੋ Open WebUI ਨੂੰ ਕਈ ਬ੍ਰਾਊਜ਼ਰ ਟੈਬਾਂ ਵਿੱਚ ਖੋਲ੍ਹੋ
2. ਹਰ ਟੈਬ ਵਿੱਚ ਵੱਖਰੇ ਮਾਡਲ ਚੁਣੋ
3. ਇੱਕੋ ਪ੍ਰੌਂਪਟ ਦੇ ਜਵਾਬਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ

### ਏਕੀਕਰਨ ਦੇ ਰੂਪ

**ਵਿਕਾਸ ਕਾਰਜ-ਪ੍ਰਵਾਹ**:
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

## ਉਤਪਾਦਨ ਲਈ ਤੈਨਾਤੀ

### ਸੁਰੱਖਿਅਤ ਸੈੱਟਅੱਪ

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

### ਬਹੁ-ਵਰਤੋਂਕਾਰ ਸੈੱਟਅੱਪ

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

### ਨਿਗਰਾਨੀ ਅਤੇ ਲੌਗਿੰਗ

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## ਸਫ਼ਾਈ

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

## ਅਗਲੇ ਕਦਮ

### ਸੁਧਾਰ ਲਈ ਵਿਚਾਰ

1. **ਕਸਟਮ ਮਾਡਲ**: Foundry Local ਵਿੱਚ ਆਪਣੇ ਫਾਈਨ-ਟਿਊਨ ਕੀਤੇ ਮਾਡਲ ਸ਼ਾਮਲ ਕਰੋ
2. **API ਏਕੀਕਰਨ**: Open WebUI ਫੰਕਸ਼ਨਾਂ ਰਾਹੀਂ ਬਾਹਰੀ APIs ਨਾਲ ਜੁੜੋ
3. **ਦਸਤਾਵੇਜ਼ ਪ੍ਰਕਿਰਿਆ**: ਉੱਨਤ RAG ਪਾਈਪਲਾਈਨਾਂ ਸੈੱਟ ਅੱਪ ਕਰੋ
4. **ਮਲਟੀਮੋਡਲ**: ਚਿੱਤਰ ਵਿਸ਼ਲੇਸ਼ਣ ਲਈ ਵਿਜ਼ਨ ਮਾਡਲ ਸੰਰਚਿਤ ਕਰੋ

### ਸਕੇਲਿੰਗ ਸੰਬੰਧੀ ਵਿਚਾਰ

- **ਲੋਡ ਬੈਲੈਂਸਿੰਗ**: ਰਿਵਰਸ ਪ੍ਰੌਕਸੀ ਦੇ ਪਿੱਛੇ ਕਈ Foundry Local ਇੰਸਟੈਂਸ
- **ਮਾਡਲ ਰਾਊਟਿੰਗ**: ਵੱਖ-ਵੱਖ ਵਰਤੋਂ ਮਾਮਲਿਆਂ ਲਈ ਵੱਖਰੇ ਮਾਡਲ
- **ਸਰੋਤ ਪ੍ਰਬੰਧਨ**: ਇੱਕੋ ਸਮੇਂ ਕਈ ਵਰਤੋਂਕਾਰਾਂ ਲਈ GPU ਮੈਮੋਰੀ ਦਾ ਅਨੁਕੂਲਨ
- **ਬੈਕਅੱਪ ਰਣਨੀਤੀ**: ਗੱਲਬਾਤੀ ਡਾਟਾ ਅਤੇ ਸੰਰਚਨਾਵਾਂ ਦਾ ਨਿਯਮਿਤ ਬੈਕਅੱਪ

## ਹਵਾਲੇ

- [Open WebUI ਦਸਤਾਵੇਜ਼](https://docs.openwebui.com/)
- [Open WebUI GitHub ਰਿਪੋਜ਼ਟਰੀ](https://github.com/open-webui/open-webui)
- [Foundry Local ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->