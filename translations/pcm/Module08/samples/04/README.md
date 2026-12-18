# Sample 04: Production Chat Applications wey use Chainlit

Sample wey show different ways to build chat applications wey ready for production, using Microsoft Foundry Local. E get modern web interfaces, streaming responses, and advanced browser technologies.

## Wetín Dey Inside

- **🚀 Chainlit Chat App** (`app.py`): Chat application wey ready for production, with streaming
- **🌐 WebGPU Demo** (`webgpu-demo/`): AI inference for browser with hardware acceleration
- **🎨 Open WebUI Integration** (`open-webui-guide.md`): Professional interface wey resemble ChatGPT
- **📚 Educational Notebook** (`chainlit_app.ipynb`): Learning materials wey you fit interact with

## Quick Start

### 1. Chainlit Chat Application

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

E go open for: `http://localhost:8080`

### 2. WebGPU Browser Demo

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

E go open for: `http://localhost:5173`

### 3. Open WebUI Setup

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

E go open for: `http://localhost:3000`

## Architecture Patterns

### Decision Matrix for Local vs Cloud

| Scenario | Wetin We Recommend | Reason |
|----------|----------------|--------|
| **Data Wey Need Privacy** | 🏠 Local (Foundry) | Data no dey ever comot from device |
| **Complex Reasoning** | ☁️ Cloud (Azure OpenAI) | Access to bigger models |
| **Real-time Chat** | 🏠 Local (Foundry) | Lower latency, responses dey faster |
| **Document Analysis** | 🔄 Hybrid | Use Local to extract, use cloud to analyze |
| **Code Generation** | 🏠 Local (Foundry) | Privacy + special models |
| **Research Tasks** | ☁️ Cloud (Azure OpenAI) | E need wide knowledge base |

### Technology Comparison

| Technology | Use Case | Advantages | Disadvantages |
|------------|----------|------|------|
| **Chainlit** | Python developers, quick prototyping | Easy to set up, e support streaming | Na Python only |
| **WebGPU** | Maximum privacy, offline use | E dey work inside browser, no server needed | Model size dey limited |
| **Open WebUI** | Production deployment, teams | Professional UI, user management | E need Docker |

## Wetin You Need Before You Start

- **Foundry Local**: Don install am and e dey run ([Download](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 to 3.13 with virtual environment
- **Chainlit**: 2.12.0, install am from `Module08/requirements.txt`
- **Model**: Local model wey compatible, like `qwen3-0.6b`
- **Browser**: Chrome/Edge wey support WebGPU for demos
- **Docker**: For Open WebUI (no compulsory)

## Installation & Setup

### 1. Set Up Python Environment

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Set Up Foundry Local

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

## Sample Applications

### Chainlit Chat Application

**Features:**
- 🚀 **Real-time Streaming**: Tokens dey appear as dem dey generate am
- 🛡️ **Strong Error Handling**: E fit recover well and continue work when problem happen
- 🎨 **Modern UI**: Professional chat interface wey ready to use
- 🔧 **Flexible Configuration**: Environment variables and automatic detection
- 📱 **Responsive Design**: E dey work for desktop and mobile devices

**Quick Start:**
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

### WebGPU Browser Demo

**Features:**
- 🌐 **AI wey dey run inside browser**: No server needed; e dey run completely inside browser
- ⚡ **WebGPU Acceleration**: Hardware acceleration when e dey available
- 🔒 **Maximum Privacy**: Data no dey ever comot from your device
- 🎯 **No Installation Needed**: E dey work for any compatible browser
- 🔄 **Smooth Fallback**: E go use CPU if WebGPU no dey available

**How to Run Am:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI Integration

**Features:**
- 🎨 **Interface wey resemble ChatGPT**: Professional, familiar UI
- 👥 **Support for Multiple Users**: User accounts and conversation history
- 📁 **File Processing**: Upload and analyze documents
- 🔄 **Model Switching**: E easy to switch between different models
- 🐳 **Docker Deployment**: Containerized setup wey ready for production

**Quick Setup:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Configuration Reference

### Environment Variables

| Variable | Description | Default | Example |
|----------|-------------|---------|----------|
| `MODEL` | Model alias wey you go use | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local endpoint | E detect am automatically | `http://localhost:<port>` |
| `API_KEY` | API key (no compulsory for local use) | `""` | `your-api-key` |

## Troubleshooting

### Common Problems

**Chainlit Application:**

1. **Service no dey available:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Port conflicts:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python environment problems:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU Demo:**

1. **WebGPU no dey supported:**
   - Update to Chrome/Edge 113+
   - Enable WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Check GPU status: `chrome://gpu`
   - Demo go switch to CPU automatically

2. **Problems loading model:**
   - Make sure say internet dey for model download
   - Check browser console make you find CORS errors
   - Make sure say you dey serve am through HTTP (no be file://)

**Open WebUI:**

1. **Connection no gree:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Models no dey show:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Validation Checklist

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

## Advanced Usage

### Make Performance Better

**Chainlit:**
- Use streaming make e feel say e dey perform better
- Use connection pooling make e handle plenty users at once
- Cache model responses for queries wey repeat
- Monitor memory usage when conversation history long

**WebGPU:**
- Use WebGPU for maximum privacy and speed
- Use model quantization make smaller models fit work
- Use Web Workers for background processing
- Cache compiled models for browser storage

**Open WebUI:**
- Use persistent volumes to keep conversation history
- Set resource limits for Docker container
- Use backup plans for user data
- Set up reverse proxy to handle SSL termination

### Integration Patterns

**Local Hybrid/Cloud:**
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

**Multi-Modal Pipeline:**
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

## Production Deployment

### Security Matters

- **API Keys**: Use environment variables; no put am directly for code
- **Network**: Use HTTPS for production; think about VPN for team access
- **Access Control**: Set up authentication for Open WebUI
- **Data Privacy**: Check which data dey stay local and which one dey go cloud
- **Updates**: Keep Foundry Local and containers up to date

### Monitoring and Maintenance

- **Health Checks**: Set up endpoint monitoring
- **Logging**: Gather logs from all components for one place
- **Metrics**: Track response times, error rates, and resource usage
- **Backup**: Back up conversation data and configurations regularly

## References and Resources

### Documentation
- [Chainlit Documentation](https://docs.chainlit.io/) - Complete guide to the framework
- [Foundry Local Documentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Official Microsoft docs
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU integration
- [Open WebUI Documentation](https://docs.openwebui.com/) - Advanced configuration

### Sample Files
- [`app.py`](../../../../../Module08/samples/04/app.py) - Chainlit application wey ready for production
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Educational notebook
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - AI inference wey run inside browser
- [`open-webui-guide.md`](./open-webui-guide.md) - Complete Open WebUI setup

### Related Samples
- [Session 4 Documentation](../../04.CuttingEdgeModels.md) - Complete guide for the session
- [Foundry Local Samples](https://github.com/microsoft/foundry-local/tree/main/samples) - Official samples

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->