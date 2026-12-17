# មគ្គុទ្ទេសក៍សមាហរណកម្ម Open WebUI + Foundry Local

មគ្គុទ្ទេសក៍នេះបង្ហាញពីរបៀបភ្ជាប់ Open WebUI ទៅ Microsoft Foundry Local ដើម្បីទទួលបានចំណុចប្រទាក់ដូច ChatGPT ដែលមានលក្ខណៈវិជ្ជាជីវៈ និងដំណើរការដោយម៉ូដែល AI ក្នុងមូលដ្ឋានរបស់អ្នក។

## ទិដ្ឋភាពទូទៅ

Open WebUI ផ្តល់ចំណុចប្រទាក់ជជែកទំនើប និងងាយស្រួលប្រើ ដែលអាចភ្ជាប់ទៅ API ណាមួយដែលឆបគ្នាជាមួយ OpenAI។ តាមរយៈការភ្ជាប់វាទៅ Foundry Local អ្នកនឹងទទួលបាន៖

- **ចំណុចប្រទាក់វិជ្ជាជីវៈ**: ចំណុចប្រទាក់ដូច ChatGPT ជាមួយការរចនាទំនើប
- **ភាពឯកជនក្នុងមូលដ្ឋាន**: ដំណើរការទាំងអស់កើតឡើងនៅលើឧបករណ៍របស់អ្នក
- **ប្តូរម៉ូដែល**: ប្តូររវាងម៉ូដែលក្នុងមូលដ្ឋានផ្សេងៗបានយ៉ាងងាយស្រួល
- **ប្រវត្តិការសន្ទនា**: រក្សាទុកប្រវត្តិជជែក និងបរិបទជាបន្តបន្ទាប់
- **ផ្ទុកឯកសារឡើង**: សមត្ថភាពវិភាគឯកសារ និងដំណើរការឯកសារ
- **តួអង្គផ្ទាល់ខ្លួន**: ការកំណត់ប្រអប់បញ្ចូលប្រព័ន្ធ និងតួនាទីតាមបំណង

## តម្រូវការជាមុន

### កម្មវិធីដែលត្រូវការ

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### ផ្ទុកម៉ូដែល

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## ការដំឡើងរហ័ស (ណែនាំ)

### ជំហានទី 1៖ ដំណើរការ Open WebUI ដោយប្រើ Docker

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

### ជំហានទី 2៖ ការដំឡើងដំបូង

1. **បើកកម្មវិធីរុករក**: ចូលទៅកាន់ `http://localhost:3000`
2. **បង្កើតគណនី**: ដំឡើងអ្នកប្រើប្រាស់គ្រប់គ្រង (អ្នកប្រើប្រាស់ដំបូងនឹងក្លាយជាអ្នកគ្រប់គ្រង)
3. **ផ្ទៀងផ្ទាត់ការតភ្ជាប់**: ម៉ូដែលគួរតែបង្ហាញក្នុងបញ្ជីទម្លាក់ចុះដោយស្វ័យប្រវត្តិ

### ជំហានទី 3៖ សាកល្បងការតភ្ជាប់

1. ជ្រើសរើសម៉ូដែលរបស់អ្នកពីបញ្ជីទម្លាក់ចុះ (ឧ. «qwen3-0.6b»)
2. វាយសារសាកល្បង៖ «សួស្តី! តើអ្នកអាចណែនាំខ្លួនអ្នកបានទេ?»
3. អ្នកគួរតែឃើញការឆ្លើយតបបន្តផ្ទាល់ពីម៉ូដែលក្នុងមូលដ្ឋានរបស់អ្នក

## ការកំណត់រចនាសម្ព័ន្ធកម្រិតខ្ពស់

### អថេរបរិស្ថាន

| អថេរ | គោលបំណង | តម្លៃលំនាំដើម | ឧទាហរណ៍ |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | ចំណុចបញ្ចប់ Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | សោ API (ត្រូវការ ប៉ុន្តែមិនប្រើក្នុងមូលដ្ឋានទេ) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | សោអ៊ិនគ្រីបសម័យ | បង្កើតដោយស្វ័យប្រវត្តិ | `your-secret-key` |
| `ENABLE_SIGNUP` | អនុញ្ញាតឱ្យចុះឈ្មោះអ្នកប្រើប្រាស់ថ្មី | `True` | `False` |

### ការកំណត់រចនាសម្ព័ន្ធដោយដៃ (ជម្រើសផ្សេង)

ប្រសិនបើអថេរបរិស្ថានមិនដំណើរការ សូមកំណត់រចនាសម្ព័ន្ធដោយដៃ៖

1. **បើកការកំណត់**: ចុចលើ «Settings» (រូបតំណាងស្ពឺ)
2. **ចូលទៅកាន់ Connections**: Settings → Connections → OpenAI
3. **កំណត់ព័ត៌មានលម្អិត API**:
   - URL មូលដ្ឋាន API៖ `http://host.docker.internal:<port>/v1`
   - សោ API៖ `foundry-local-key` (តម្លៃណាមួយក៏ដំណើរការបាន)
4. **រក្សាទុក និងសាកល្បង**: ចុច «Save» រួចសាកល្បងជាមួយម៉ូដែលមួយ

### ការរក្សាទុកទិន្នន័យជាបន្តបន្ទាប់

ដើម្បីរក្សាទុកការសន្ទនា និងការកំណត់៖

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

## ការដោះស្រាយបញ្ហា

### បញ្ហាការតភ្ជាប់

**បញ្ហា**: "«ការតភ្ជាប់ត្រូវបានបដិសេធ» ឬម៉ូដែលមិនផ្ទុកឡើង

**ដំណោះស្រាយ**:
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

### ម៉ូដែលមិនបង្ហាញ

**បញ្ហា**: Open WebUI មិនបង្ហាញម៉ូដែលក្នុងបញ្ជីទម្លាក់ចុះទេ

**ជំហានត្រួតពិនិត្យបញ្ហា**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**ដំណោះស្រាយ**: ត្រូវប្រាកដថាម៉ូដែលត្រូវបានផ្ទុកត្រឹមត្រូវ៖
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### បញ្ហាបណ្តាញ Docker

**បញ្ហា**: `host.docker.internal` មិនអាចបកស្រាយឈ្មោះបាន

**ដំណោះស្រាយសម្រាប់ Windows**:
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

**ជម្រើសផ្សេង**: ស្វែងរក IP របស់ម៉ាស៊ីនអ្នក៖
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### បញ្ហាដំណើរការ

**ការឆ្លើយតបយឺត**:
1. ពិនិត្យមើលថាម៉ូដែលកំពុងប្រើការបង្កើនល្បឿន GPU៖ `foundry model ls`
2. ផ្ទៀងផ្ទាត់ថាធនធានប្រព័ន្ធមានគ្រប់គ្រាន់ (RAM/អង្គចងចាំ GPU)
3. ពិចារណាប្រើម៉ូដែលតូចជាងនេះសម្រាប់សាកល្បង

**បញ្ហាអង្គចងចាំ**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## មគ្គុទ្ទេសក៍ប្រើប្រាស់

### ការជជែកមូលដ្ឋាន

1. **ជ្រើសរើសម៉ូដែល**: ជ្រើសរើសពីបញ្ជីទម្លាក់ចុះ (បង្ហាញម៉ូដែល Foundry Local)
2. **វាយសារ**: ប្រើប្រអប់បញ្ចូលអត្ថបទនៅខាងក្រោម
3. **ផ្ញើ**: ចុច Enter ឬចុចប៊ូតុង Send
4. **មើលការឆ្លើយតប**: មើលការឆ្លើយតបបន្តផ្ទាល់ក្នុងពេលជាក់ស្តែង

### មុខងារកម្រិតខ្ពស់

**ផ្ទុកឯកសារឡើង**:
1. ចុចរូបតំណាងខ្ទាស់ក្រដាស
2. ផ្ទុកឯកសារឡើង (PDF, TXT ជាដើម)
3. សួរសំណួរអំពីខ្លឹមសារ
4. ម៉ូដែលនឹងវិភាគ និងឆ្លើយតបដោយផ្អែកលើឯកសារ

**ប្រអប់បញ្ចូលប្រព័ន្ធផ្ទាល់ខ្លួន**:
1. Settings → Personalization
2. កំណត់ប្រអប់បញ្ចូលប្រព័ន្ធផ្ទាល់ខ្លួន
3. បង្កើតបុគ្គលិកលក្ខណៈ AI/និងអាកប្បកិរិយាបានស្របគ្នា

**ការគ្រប់គ្រងការសន្ទនា**:
- **ជជែកថ្មី**: ចុច «+» ដើម្បីចាប់ផ្តើមការសន្ទនាថ្មី
- **ប្រវត្តិជជែក**: ចូលប្រើការសន្ទនាមុនៗពីរបារចំហៀង
- **នាំចេញ**: ទាញយកប្រវត្តិជជែកជាអត្ថបទ/JSON

**ការប្រៀបធៀបម៉ូដែល**:
1. បើកផ្ទាំងកម្មវិធីរុករកច្រើនទៅកាន់ Open WebUI ដូចគ្នា
2. ជ្រើសរើសម៉ូដែលផ្សេងៗគ្នាក្នុងផ្ទាំងនីមួយៗ
3. ប្រៀបធៀបការឆ្លើយតបទៅនឹងប្រអប់បញ្ចូលដូចគ្នា

### លំនាំសមាហរណកម្ម

**លំហូរការងារអភិវឌ្ឍន៍**:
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

## ការដាក់ឱ្យប្រើប្រាស់ក្នុងផលិតកម្ម

### ការដំឡើងប្រកបដោយសុវត្ថិភាព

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

### ការដំឡើងសម្រាប់អ្នកប្រើប្រាស់ច្រើន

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

### ការត្រួតពិនិត្យ និងកំណត់ហេតុ

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## ការសម្អាត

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

## ជំហានបន្ទាប់

### គំនិតសម្រាប់ការកែលម្អ

1. **ម៉ូដែលផ្ទាល់ខ្លួន**: បន្ថែមម៉ូដែលដែលបានកែសម្រួលដោយអ្នកទៅ Foundry Local
2. **សមាហរណកម្ម API**: ភ្ជាប់ទៅ API ខាងក្រៅតាមរយៈមុខងារ Open WebUI
3. **ដំណើរការឯកសារ**: ដំឡើងខ្សែសង្វាក់ RAG កម្រិតខ្ពស់
4. **ពហុទម្រង់**: កំណត់រចនាសម្ព័ន្ធម៉ូដែលចក្ខុវិស័យសម្រាប់វិភាគរូបភាព

### ការពិចារណាអំពីការពង្រីកទំហំ

- **ការចែកចាយបន្ទុក**: ដាក់ instance Foundry Local ច្រើននៅពីក្រោយ reverse proxy
- **ការបញ្ជូនទៅម៉ូដែល**: ម៉ូដែលផ្សេងៗសម្រាប់ករណីប្រើប្រាស់ផ្សេងៗ
- **ការគ្រប់គ្រងធនធាន**: ការបង្កើនប្រសិទ្ធភាពអង្គចងចាំ GPU សម្រាប់អ្នកប្រើប្រាស់ដំណាលគ្នា
- **យុទ្ធសាស្ត្របម្រុងទុក**: បម្រុងទុកទិន្នន័យការសន្ទនា និងការកំណត់ជាប្រចាំ

## ឯកសារយោង

- [ឯកសារ Open WebUI](https://docs.openwebui.com/)
- [ឃ្លាំង GitHub របស់ Open WebUI](https://github.com/open-webui/open-webui)
- [ឯកសារ Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [មគ្គុទ្ទេសក៍ដំឡើង Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->