# Foundry Local ជា ឧទាហរណ៍ API

ឧទាហរណ៍នេះប្រើ Foundry Local v2 Python SDK ដើម្បីផ្ទុកម៉ូដែលក្នុងកាតាឡុក និងចាប់ផ្ដើមសេវា HTTP ជាជម្រើសរបស់វា បន្ទាប់មកបង្ហាញលំនាំនៃការរួមបញ្ចូល HTTP ដោយផ្ទាល់។

## ទិដ្ឋភាពទូទៅ

យោងទៅតាមគំរូផ្លូវការរបស់ Microsoft សម្រាប់ Foundry Local, ឧទាហរណ៍នេះផ្តល់នូវ:
- ការតភ្ជាប់ REST API ដោយផ្ទាល់ ជាមួយ FoundryLocalManager
- ការអនុវត្ត​អតិថិជន HTTP ផ្ទាល់ខ្លួន
- ការគ្រប់គ្រងម៉ូឌែល និងការតាមដានសុខភាព
- ការដោះស្រាយចម្លើយទាំងទ្រង់ទ្រាយស្ទ្រីម និងអត់ស្ទ្រីម
- ការគ្រប់គ្រងកំហុស និងយុទ្ធសាស្រ្តព្យាយាមឡើងវិញដែលរួចរាល់សម្រាប់ផលិតកម្ម

## តម.requirementsមុន

1. **ការដំឡើង Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **ភាពអាស្រ័យរបស់ Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   ប្រើ Python 3.11–3.13 ជាមួយតម្រូវការរួមរបស់ Module08។

## ស្ថាបត្យកម្ម

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## លក្ខណៈពិសេសសំខាន់

### 1. **ការតភ្ជាប់ HTTP ដោយផ្ទាល់**
- ការហៅ REST API ដោយសុទ្ធ ដោយមិនពឹងផ្អែកលើយាន SDK
- ការផ្ទៀងផ្ទាត់ និង headers ផ្ទាល់ខ្លួន
- ការគ្រប់គ្រងពេញលេញលើការដោះស្រាយសំណើ/ចម្លើយ

### 2. **ការគ្រប់គ្រងម៉ូឌែល**
- ការផ្ទុក និងដោះបញ្ចេញម៉ូឌែលយ៉ាងឌីណាមិច
- ការតាមដានសុខភាព និងពិនិត្យស្ថានភាព
- ការប្រមូលមាត្រដ្ឋានសមត្ថភាព

### 3. **គំរូសម្រាប់ផលិតកម្ម**
- មេកានីស៊ីមព្យាយាមឡើងវិញជាមួយការពន្យារពេល exponential backoff
- Circuit breaker សម្រាប់ធន់ទ្រាំកំហុស
- ការចុះបញ្ជី និងតាមដានដ៏ទូលំទូលាយ

### 4. **ការដោះស្រាយចម្លើយដែលអាចបត់បែនបាន**
- ចម្លើយស្ទ្រីមសម្រាប់កម្មវិធីពេលពិត
- ដំណើរការប្លុកសម្រាប់លក្ខខណ្ឌដែលមាន throughput ខ្ពស់
- ការបំបែកចម្លើយ និងបញ្ជាក់ភាពត្រឹមត្រូវផ្ទាល់ខ្លួន

## ឧទាហរណ៍ការប្រើប្រាស់

### ការតភ្ជាប់ API មូលដ្ឋាន
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### ការតភ្ជាប់ស្ទ្រីម
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### ការតាមដានសុខភាព
```python
# ពិនិត្យសុខភាពសេវាកម្ម
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## រចនាសម្ព័ន្ធ​ឯកសារ

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## ការរួមបញ្ចូល Microsoft Foundry Local

គំរូនេះអនុវត្តតាមលំនាំរបស់ Python SDK សម្រាប់ Foundry Local v2.5.0៖

1. **ការរួមបញ្ចូល SDK**: ចាប់ផ្តើមដំណើរការ `Configuration` និងប្រើប្រាស់ `FoundryLocalManager` ឯកតាតែមួយ
2. **ចំណុចបញ្ចប់ REST**: ការហៅដោយផ្ទាល់ទៅកាន់ `/v1/chat/completions` និងចំណុចបញ្ចប់ផ្សេងទៀត
3. **ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ**: ប្រើតម្លៃ API key របស់សេវាកម្មមូលដ្ឋាន `none`
4. **ការគ្រប់គ្រងម៉ូដែល**: ស្វែងរកក្នុងកាតាឡុក ទាញយក ផ្ទុក និងដកចេញ តាមរយៈ handles របស់ម៉ូដែល
5. **ការដោះស្រាយកំហុស**: កូដ និងការឆ្លើយតបកំហុសដែល Microsoft ណែនាំ

## ចាប់ផ្តើម

1. **ដំឡើងការ​ពឹងផ្អែក**
   ```bash
   pip install -r requirements.txt
   ```

2. **រត់ឧទាហរណ៍មូលដ្ឋាន**
   ```bash
   python examples/basic_usage.py
   ```

3. **សាកល្បងស្ទ្រីម**
   ```bash
   python examples/streaming.py
   ```

4. **ការកំណត់សម្រាប់ផលិតកម្ម**
   ```bash
   python examples/production.py
   ```

## ការកំណត់

អថេរស្ថានបរិយាកាសសម្រាប់ការប្តូរតាមចំណង់ចំណូលចិត្ត៖
- `FOUNDRY_MODEL`: ម៉ូដែលលំនាំដើមដែលត្រូវប្រើ (default: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: ពេលអស់កំណត់សម្រាប់សំណើ គិតជាវិនាទី (default: 30)
- `FOUNDRY_RETRIES`: ចំនួនដងនៃការព្យាយាមម្ដងទៀត (default: 3)
- `FOUNDRY_LOG_LEVEL`: កម្រិតកំណត់ហេតុ (default: "INFO")

## គន្លឹះអនុវត្តល្អបំផុត

1. **ការគ្រប់គ្រងការតភ្ជាប់**: ប្រើការតភ្ជាប់ HTTP ម្តងទៀតសម្រាប់ប្រសិទ្ធភាពកាន់តែប្រសើរ
2. **ការគ្រប់គ្រងកំហុស**: អនុវត្តយុទ្ធសាស្រ្តព្យាយាមឡើងវិញដោយត្រឹមត្រូវជាមួយ exponential backoff
3. **ការតាមដានធនធាន**: តាមដានការប្រើប្រាស់ចងចាំម៉ូឌែល និងសមត្ថភាព
4. **សុវត្ថិភាព**: ប្រើការផ្ទៀងផ្ទាត់យ៉ាងត្រឹមត្រូវ ទោះបីសម្រាប់សេវាកម្មក្នុងស្រុកក៏ដោយ
5. **ការ​តេស្ត**: រួមបញ្ចូលទាំងការធ្វើតេស្តឯកត្តា និងការធ្វើតេស្តការរួមបញ្ចូល

## ការដោះស្រាយបញ្ហា

### បញ្ហាសម្គាល់ទូទៅ

**សេវាកម្មមិនឆ្លើយតប**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**បញ្ហាក្នុងការផ្ទុកម៉ូឌែល**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**កំហុសការតភ្ជាប់**
- ពិនិត្យមើលថា ឈ្មោះហៅក្រៅម៉ូដែលដែលបានជ្រើសរើសមាននៅក្នុងកាតាឡុក SDK ឬអត់
- ពិនិត្យមើលការកំណត់ជញ្ជាំងភ្លើង
- ត្រូវប្រាកដថាបឋមកថាផ្ទៀងផ្ទាត់អត្តសញ្ញាណត្រឹមត្រូវ

## ការបង្កើនសមិទ្ធភាព

1. **Connection Pooling**: ប្រើ session objects សម្រាប់សំណើជាច្រើន
2. **Async Operations**: ប្រើ asyncio សម្រាប់សំណើដំណើរការជាបន្ត
3. **Caching**: ការកែចាំចម្លើយម៉ូឌែលនៅកន្លែងដែលសមស្រប
4. **Monitoring**: តាមដានពេលឆ្លើយតប ហើយកែប្រែពេលកំណត់ (timeouts)

## លទ្ធផលនៃការរៀន

បន្ទាប់ពីបញ្ចប់ឧទាហរណ៍នេះ អ្នកនឹងយល់ដឹងអំពី៖
- ការតភ្ជាប់ REST API ដោយផ្ទាល់ជាមួយ Foundry Local
- គំរូអនុវត្តអតិថិជន HTTP ផ្ទាល់ខ្លួន
- ការគ្រប់គ្រងកំហុស និងការតាមដានដែលរួចរាល់សម្រាប់ផលិតកម្ម
- ស្ថាបត្យកម្មសេវា Microsoft Foundry Local
- វិធីសាស្ត្របង្កើនសមិទ្ធភាពសម្រាប់សេវា AI ក្នុងស្រុក

## ជំហានបន្ទាប់

- ស្វែងយល់អំពី ឧទាហរណ៍ 08: Windows 11 Chat Application
- សាកល្បង ឧទាហរណ៍ 09: Multi-Agent Orchestration
- រៀន ឧទាហរណ៍ 10: Foundry Local ជាការរួមបញ្ចូលជាមួយ Tools

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->