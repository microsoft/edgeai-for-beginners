# គំរូ 04៖ កម្មវិធីជជែកផលិតកម្មជាមួយ Chainlit

គំរូដ៏ទូលំទូលាយដែលបង្ហាញវិធីសាស្ត្រជាច្រើនសម្រាប់បង្កើតកម្មវិធីជជែកដែលរួចរាល់សម្រាប់ការដាក់ឱ្យប្រើប្រាស់ក្នុងផលិតកម្ម ដោយប្រើ Microsoft Foundry Local និងមានចំណុចប្រទាក់បណ្ដាញទំនើប ការឆ្លើយតបជាបន្តបន្ទាប់ និងបច្ចេកវិទ្យាកម្មវិធីរុករកទំនើបបំផុត។

## អ្វីដែលរួមបញ្ចូល

- **🚀 កម្មវិធីជជែក Chainlit** (`app.py`)៖ កម្មវិធីជជែករួចរាល់សម្រាប់ផលិតកម្មដែលមានការឆ្លើយតបជាបន្តបន្ទាប់
- **🌐 ការបង្ហាញ WebGPU** (`webgpu-demo/`)៖ ការសន្និដ្ឋាន AI តាមកម្មវិធីរុករកដោយមានការបង្កើនល្បឿនផ្នែករឹង
- **🎨 ការរួមបញ្ចូល Open WebUI** (`open-webui-guide.md`)៖ ចំណុចប្រទាក់វិជ្ជាជីវៈស្រដៀង ChatGPT
- **📚 សៀវភៅកត់ត្រាសិក្សា** (`chainlit_app.ipynb`)៖ សម្ភារៈសិក្សាអន្តរកម្ម

## ចាប់ផ្ដើមរហ័ស

### 1. កម្មវិធីជជែក Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

បើកនៅ៖ `http://localhost:8080`

### 2. ការបង្ហាញ WebGPU តាមកម្មវិធីរុករក

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

បើកនៅ៖ `http://localhost:5173`

### 3. ការរៀបចំ Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

បើកនៅ៖ `http://localhost:3000`

## លំនាំស្ថាបត្យកម្ម

### តារាងសម្រេចចិត្តរវាងក្នុងម៉ាស៊ីន និងលើពពក

| ស្ថានភាព | អនុសាសន៍ | មូលហេតុ |
|----------|----------------|--------|
| **ទិន្នន័យដែលត្រូវការភាពឯកជន** | 🏠 ក្នុងម៉ាស៊ីន (Foundry) | ទិន្នន័យមិនចាកចេញពីឧបករណ៍ឡើយ |
| **ការវែកញែកស្មុគស្មាញ** | ☁️ លើពពក (Azure OpenAI) | អាចប្រើម៉ូដែលធំជាងបាន |
| **ការជជែកតាមពេលវេលាជាក់ស្ដែង** | 🏠 ក្នុងម៉ាស៊ីន (Foundry) | ភាពយឺតយ៉ាវទាប និងការឆ្លើយតបលឿនជាង |
| **ការវិភាគឯកសារ** | 🔄 កូនកាត់ | ប្រើក្នុងម៉ាស៊ីនសម្រាប់ស្រង់ព័ត៌មាន និងលើពពកសម្រាប់វិភាគ |
| **ការបង្កើតកូដ** | 🏠 ក្នុងម៉ាស៊ីន (Foundry) | ភាពឯកជន + ម៉ូដែលឯកទេស |
| **កិច្ចការស្រាវជ្រាវ** | ☁️ លើពពក (Azure OpenAI) | ត្រូវការឃ្លាំងចំណេះដឹងទូលំទូលាយ |

### ការប្រៀបធៀបបច្ចេកវិទ្យា

| បច្ចេកវិទ្យា | ករណីប្រើប្រាស់ | គុណសម្បត្តិ | គុណវិបត្តិ |
|------------|----------|------|------|
| **Chainlit** | អ្នកអភិវឌ្ឍ Python ការបង្កើតគំរូដើមរហ័ស | ងាយស្រួលរៀបចំ គាំទ្រការបញ្ជូនជាបន្តបន្ទាប់ | ប្រើតែ Python ប៉ុណ្ណោះ |
| **WebGPU** | ភាពឯកជនអតិបរមា និងស្ថានភាពក្រៅបណ្ដាញ | ដំណើរការដោយផ្ទាល់ក្នុងកម្មវិធីរុករក មិនត្រូវការម៉ាស៊ីនមេ | ទំហំម៉ូដែលមានកម្រិត |
| **Open WebUI** | ការដាក់ឱ្យប្រើប្រាស់ក្នុងផលិតកម្ម ក្រុមការងារ | ចំណុចប្រទាក់វិជ្ជាជីវៈ ការគ្រប់គ្រងអ្នកប្រើប្រាស់ | ត្រូវការ Docker |

## តម្រូវការជាមុន

- **Foundry Local**: បានដំឡើង និងកំពុងដំណើរការ ([ទាញយក](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 ដល់ 3.13 ជាមួយបរិស្ថាននិម្មិត
- **Chainlit**: 2.12.0 ដំឡើងពី `Module08/requirements.txt`
- **ម៉ូដែល**: ម៉ូដែលក្នុងម៉ាស៊ីនដែលឆបគ្នា ដូចជា `qwen3-0.6b`
- **កម្មវិធីរុករក**: Chrome/Edge ដែលគាំទ្រ WebGPU សម្រាប់ការបង្ហាញ
- **Docker**: សម្រាប់ Open WebUI (ជាជម្រើស)

## ការដំឡើង និងការរៀបចំ

### 1. ការរៀបចំបរិស្ថាន Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. ការរៀបចំ Foundry Local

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

## កម្មវិធីគំរូ

### កម្មវិធីជជែក Chainlit

**លក្ខណៈពិសេស:**
- 🚀 **ការបញ្ជូនជាបន្តបន្ទាប់តាមពេលវេលាជាក់ស្ដែង**: ថូខឹនបង្ហាញនៅពេលកំពុងបង្កើត
- 🛡️ **ការដោះស្រាយកំហុសប្រកបដោយភាពរឹងមាំ**: ការបន្តដំណើរការ និងស្ដារឡើងវិញដោយរលូន
- 🎨 **ចំណុចប្រទាក់ទំនើប**: មានចំណុចប្រទាក់ជជែកវិជ្ជាជីវៈស្រាប់
- 🔧 **ការកំណត់រចនាសម្ព័ន្ធបត់បែន**: អថេរបរិស្ថាន និងការរកឃើញដោយស្វ័យប្រវត្តិ
- 📱 **រចនាសម្របតាមអេក្រង់**: ដំណើរការលើឧបករណ៍កុំព្យូទ័រ និងទូរសព្ទ

**ចាប់ផ្ដើមរហ័ស:**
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

### ការបង្ហាញ WebGPU តាមកម្មវិធីរុករក

**លក្ខណៈពិសេស:**
- 🌐 **AI ដំណើរការដោយផ្ទាល់ក្នុងកម្មវិធីរុករក**: មិនត្រូវការម៉ាស៊ីនមេ ដំណើរការទាំងស្រុងក្នុងកម្មវិធីរុករក
- ⚡ **ការបង្កើនល្បឿន WebGPU**: ការបង្កើនល្បឿនផ្នែករឹងនៅពេលមាន
- 🔒 **ភាពឯកជនអតិបរមា**: គ្មានទិន្នន័យណាមួយចាកចេញពីឧបករណ៍របស់អ្នកឡើយ
- 🎯 **មិនចាំបាច់ដំឡើង**: ដំណើរការក្នុងកម្មវិធីរុករកដែលឆបគ្នាណាមួយ
- 🔄 **ការប្ដូរទៅជម្រើសផ្សេងដោយរលូន**: ប្ដូរទៅប្រើ CPU ប្រសិនបើ WebGPU មិនមាន

**កំពុងដំណើរការ:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### ការរួមបញ្ចូល Open WebUI

**លក្ខណៈពិសេស:**
- 🎨 **ចំណុចប្រទាក់ស្រដៀង ChatGPT**: ចំណុចប្រទាក់វិជ្ជាជីវៈ និងធ្លាប់ស្គាល់
- 👥 **គាំទ្រអ្នកប្រើច្រើននាក់**: គណនីអ្នកប្រើ និងប្រវត្តិសន្ទនា
- 📁 **ដំណើរការឯកសារ**: ផ្ទុកឡើង និងវិភាគឯកសារ
- 🔄 **ប្ដូរម៉ូដែល**: ងាយស្រួលប្ដូររវាងម៉ូដែលផ្សេងៗ
- 🐳 **ការដាក់ឱ្យប្រើប្រាស់ Docker**: ការរៀបចំជាកុងតឺន័រដែលរួចរាល់សម្រាប់ផលិតកម្ម

**ការរៀបចំរហ័ស:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## ឯកសារយោងការកំណត់រចនាសម្ព័ន្ធ

### អថេរបរិស្ថាន

| អថេរ | ការពិពណ៌នា | លំនាំដើម | ឧទាហរណ៍ |
|----------|-------------|---------|----------|
| `MODEL` | ឈ្មោះហៅក្រៅម៉ូដែលដែលត្រូវប្រើ | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | ចំណុចបញ្ចប់ Foundry Local | រកឃើញដោយស្វ័យប្រវត្តិ | `http://localhost:<port>` |
| `API_KEY` | សោ API (ជាជម្រើសសម្រាប់ការប្រើក្នុងម៉ាស៊ីន) | `""` | `your-api-key` |

## ការដោះស្រាយបញ្ហា

### បញ្ហាទូទៅ

**កម្មវិធី Chainlit:**

1. **សេវាកម្មមិនអាចប្រើបាន:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **ការប៉ះទង្គិចច្រក:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **បញ្ហាបរិស្ថាន Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**ការបង្ហាញ WebGPU:**

1. **មិនគាំទ្រ WebGPU:**
   - ធ្វើបច្ចុប្បន្នភាពទៅ Chrome/Edge 113+
   - បើក WebGPU៖ `chrome://flags/#enable-unsafe-webgpu`
   - ពិនិត្យស្ថានភាព GPU៖ `chrome://gpu`
   - ការបង្ហាញនឹងប្ដូរទៅប្រើ CPU ដោយស្វ័យប្រវត្តិ

2. **កំហុសពេលផ្ទុកម៉ូដែល:**
   - ត្រូវប្រាកដថាមានការតភ្ជាប់អ៊ីនធឺណិតសម្រាប់ទាញយកម៉ូដែល
   - ពិនិត្យកុងសូលកម្មវិធីរុករករកកំហុស CORS
   - ផ្ទៀងផ្ទាត់ថាអ្នកកំពុងបម្រើតាម HTTP (មិនមែន file://)

**Open WebUI:**

1. **ការតភ្ជាប់ត្រូវបានបដិសេធ:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **មិនបង្ហាញម៉ូដែល:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### បញ្ជីត្រួតពិនិត្យការផ្ទៀងផ្ទាត់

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

## ការប្រើប្រាស់កម្រិតខ្ពស់

### ការបង្កើនប្រសិទ្ធភាពដំណើរការ

**Chainlit:**
- ប្រើការបញ្ជូនជាបន្តបន្ទាប់ ដើម្បីឱ្យអ្នកប្រើមានអារម្មណ៍ថាដំណើរការលឿនជាង
- អនុវត្តការប្រើប្រាស់បណ្ដុំការតភ្ជាប់សម្រាប់ការប្រើប្រាស់ដំណាលគ្នាច្រើន
- ដាក់ចម្លើយម៉ូដែលក្នុងឃ្លាំងសម្ងាត់សម្រាប់សំណួរដែលសួរដដែលៗ
- តាមដានការប្រើប្រាស់អង្គចងចាំ នៅពេលប្រវត្តិសន្ទនាមានទំហំធំ

**WebGPU:**
- ប្រើ WebGPU ដើម្បីទទួលបានភាពឯកជន និងល្បឿនអតិបរមា
- អនុវត្តការបង្រួមបរិមាណម៉ូដែល ដើម្បីឱ្យម៉ូដែលមានទំហំតូចជាង
- ប្រើ Web Workers សម្រាប់ដំណើរការនៅផ្ទៃខាងក្រោយ
- ដាក់ម៉ូដែលដែលបានចងក្រងក្នុងឃ្លាំងសម្ងាត់របស់កម្មវិធីរុករក

**Open WebUI:**
- ប្រើទំហំផ្ទុកអចិន្ត្រៃយ៍សម្រាប់ប្រវត្តិសន្ទនា
- កំណត់ដែនកំណត់ធនធានសម្រាប់កុងតឺន័រ Docker
- អនុវត្តយុទ្ធសាស្ត្របម្រុងទុកទិន្នន័យអ្នកប្រើ
- រៀបចំប្រូកស៊ីបញ្ច្រាសសម្រាប់បញ្ចប់ SSL

### លំនាំនៃការរួមបញ្ចូល

**កូនកាត់ក្នុងម៉ាស៊ីន/លើពពក:**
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

**បំពង់ដំណើរការច្រើនទម្រង់:**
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

## ការដាក់ឱ្យប្រើប្រាស់ក្នុងផលិតកម្ម

### ការពិចារណាអំពីសុវត្ថិភាព

- **សោ API**: ប្រើអថេរបរិស្ថាន កុំសរសេរកូដកំណត់តម្លៃផ្ទាល់ជាដាច់ខាត
- **បណ្ដាញ**: ប្រើ HTTPS ក្នុងផលិតកម្ម និងពិចារណាប្រើ VPN សម្រាប់ការចូលប្រើរបស់ក្រុម
- **ការគ្រប់គ្រងការចូលប្រើ**: អនុវត្តការផ្ទៀងផ្ទាត់អត្តសញ្ញាណសម្រាប់ Open WebUI
- **ភាពឯកជនទិន្នន័យ**: ធ្វើសវនកម្មថាទិន្នន័យណាខ្លះនៅក្នុងម៉ាស៊ីន និងទិន្នន័យណាខ្លះទៅកាន់ពពក
- **បច្ចុប្បន្នភាព**: រក្សា Foundry Local និងកុងតឺន័រឱ្យទាន់សម័យ

### ការតាមដាន និងថែទាំ

- **ការត្រួតពិនិត្យសុខភាពប្រព័ន្ធ**: អនុវត្តការតាមដានចំណុចបញ្ចប់
- **ការកត់ត្រា**: ប្រមូលផ្ដុំកំណត់ហេតុពីសមាសធាតុទាំងអស់
- **រង្វាស់**: តាមដានរយៈពេលឆ្លើយតប អត្រាកំហុស និងការប្រើប្រាស់ធនធាន
- **ការបម្រុងទុក**: បម្រុងទុកទិន្នន័យសន្ទនា និងការកំណត់រចនាសម្ព័ន្ធជាប្រចាំ

## ឯកសារយោង និងធនធាន

### ឯកសារ
- [ឯកសារ Chainlit](https://docs.chainlit.io/) - មគ្គុទ្ទេសក៍ក្របខណ្ឌពេញលេញ
- [ឯកសារ Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - ឯកសារផ្លូវការរបស់ Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - ការរួមបញ្ចូល WebGPU
- [ឯកសារ Open WebUI](https://docs.openwebui.com/) - ការកំណត់រចនាសម្ព័ន្ធកម្រិតខ្ពស់

### ឯកសារគំរូ
- [`app.py`](../../../../../Module08/samples/04/app.py) - កម្មវិធី Chainlit សម្រាប់ផលិតកម្ម
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - សៀវភៅកត់ត្រាសិក្សា
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - ការសន្និដ្ឋាន AI តាមកម្មវិធីរុករក
- [`open-webui-guide.md`](./open-webui-guide.md) - ការរៀបចំ Open WebUI ពេញលេញ

### គំរូពាក់ព័ន្ធ
- [ឯកសារវគ្គ 4](../../04.CuttingEdgeModels.md) - មគ្គុទ្ទេសក៍វគ្គពេញលេញ
- [គំរូ Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - គំរូផ្លូវការ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->