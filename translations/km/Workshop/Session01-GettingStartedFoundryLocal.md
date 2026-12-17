# វគ្គទី 1៖ ចាប់ផ្តើមប្រើ Foundry Local

## សេចក្តីសង្ខេប

សិក្សាពីរបៀបដំឡើង កំណត់រចនាសម្ព័ន្ធ និងដំណើរការម៉ូដែល AI ដំបូងរបស់អ្នកដោយប្រើ Microsoft Foundry Local។ វគ្គអនុវត្តផ្ទាល់នេះណែនាំជាជំហានៗអំពីការសន្និដ្ឋានក្នុងមូលដ្ឋាន ចាប់ពីការដំឡើង រហូតដល់ការបង្កើតកម្មវិធីជជែកដំបូងរបស់អ្នកដោយប្រើម៉ូដែលដូចជា Phi-4, Qwen និង DeepSeek។

**ស្ថានភាពការចេញផ្សាយ:** Foundry Local គឺជាផលិតផល GA ប៉ុន្តែ Python SDK បច្ចុប្បន្ន
ត្រូវបានចាត់ថ្នាក់ជា Alpha នៅលើ PyPI ហើយ CLI ស្ថិតក្នុងស្ថានភាព Preview។ សិក្ខាសាលានេះ
ប្រើកញ្ចប់ SDK បច្ចុប្បន្នសម្រាប់ឧទាហរណ៍របស់វា។ សូមពិនិត្យមើល [ស្ថានភាពកញ្ចប់](https://pypi.org/project/foundry-local-sdk/)
និង [វដ្តជីវិតរបស់ CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
មុនពេលប្រើចំណុចប្រទាក់ទាំងនេះក្នុងបរិស្ថានផលិតកម្ម។

## គោលបំណងសិក្សា

នៅចុងបញ្ចប់នៃវគ្គនេះ អ្នកនឹងអាច៖

- **ដំឡើង និងកំណត់រចនាសម្ព័ន្ធ**: ដំឡើង Foundry Local ដោយផ្ទៀងផ្ទាត់ការដំឡើងឱ្យបានត្រឹមត្រូវ
- **ស្ទាត់ជំនាញប្រតិបត្តិការ CLI**: ប្រើ CLI របស់ Foundry Local សម្រាប់គ្រប់គ្រង និងដាក់ឱ្យប្រើប្រាស់ម៉ូដែល
- **ដំណើរការម៉ូដែលដំបូងរបស់អ្នក**: ដាក់ឱ្យប្រើប្រាស់ និងធ្វើអន្តរកម្មជាមួយម៉ូដែល AI ក្នុងមូលដ្ឋានដោយជោគជ័យ
- **បង្កើតកម្មវិធីជជែក**: បង្កើតកម្មវិធីជជែកមូលដ្ឋានដោយប្រើ Foundry Local Python SDK
- **ស្វែងយល់អំពី AI ក្នុងមូលដ្ឋាន**: យល់ដឹងអំពីមូលដ្ឋានគ្រឹះនៃការសន្និដ្ឋានក្នុងមូលដ្ឋាន និងការគ្រប់គ្រងម៉ូដែល

## តម្រូវការជាមុន

### តម្រូវការប្រព័ន្ធ

- **Windows**: Windows 11 (22H2 ឬថ្មីជាងនេះ) ឬ **macOS**: macOS 11+ (មានការគាំទ្រកម្រិតកំណត់)
- **អង្គចងចាំ RAM**: យ៉ាងតិច 8GB, ណែនាំឱ្យប្រើ 16GB ឬច្រើនជាងនេះ
- **ទំហំផ្ទុក**: មានទំហំទំនេរ 10GB+ សម្រាប់ម៉ូដែល
- **Python**: បានដំឡើងកំណែ 3.11 ឬថ្មីជាងនេះ
- **សិទ្ធិអ្នកគ្រប់គ្រង**: ត្រូវមានសិទ្ធិជាអ្នកគ្រប់គ្រងសម្រាប់ការដំឡើង

### បរិស្ថានអភិវឌ្ឍន៍

- Visual Studio Code ដែលមានផ្នែកបន្ថែម Python (ណែនាំ)
- ការចូលប្រើបន្ទាត់ពាក្យបញ្ជា (PowerShell នៅលើ Windows, Terminal នៅលើ macOS)
- Git សម្រាប់ក្លូនឃ្លាំងកូដ (ជាជម្រើស)

## លំហូរសិក្ខាសាលា (30 នាទី)

### ជំហានទី 1៖ ដំឡើង Foundry Local (5 នាទី)

#### ការដំឡើងលើ Windows

ដំឡើង Foundry Local ដោយប្រើកម្មវិធីគ្រប់គ្រងកញ្ចប់របស់ Windows៖

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

ជម្រើសផ្សេង៖ ទាញយកដោយផ្ទាល់ពី [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### ការដំឡើងលើ macOS (ការគាំទ្រមានកម្រិត)

> [!NOTE]
> បច្ចុប្បន្ន ការគាំទ្រ macOS កំពុងស្ថិតក្នុងដំណាក់កាល preview។ សូមពិនិត្យឯកសារផ្លូវការដើម្បីមើលភាពអាចប្រើបានចុងក្រោយបំផុត។

ប្រសិនបើមាន សូមដំឡើងដោយប្រើ Homebrew៖

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**ជម្រើសផ្សេងសម្រាប់អ្នកប្រើ macOS:**
- ប្រើម៉ាស៊ីននិម្មិត Windows 11 (Parallels/UTM) ហើយអនុវត្តតាមជំហានរបស់ Windows
- ប្រសិនបើមាន សូមដំណើរការតាមរយៈ container ហើយកំណត់រចនាសម្ព័ន្ធវា `FOUNDRY_LOCAL_ENDPOINT`

### ជំហានទី 2៖ ផ្ទៀងផ្ទាត់ការដំឡើង (3 នាទី)

បន្ទាប់ពីដំឡើងរួច សូមចាប់ផ្តើម terminal ឡើងវិញ ហើយផ្ទៀងផ្ទាត់ថា Foundry Local ដំណើរការត្រឹមត្រូវ៖

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

លទ្ធផលដែលរំពឹងទុកគួរបង្ហាញព័ត៌មានអំពីកំណែ និងពាក្យបញ្ជាដែលអាចប្រើបាន។

### ជំហានទី 3៖ រៀបចំបរិស្ថាន Python (5 នាទី)

បង្កើតបរិស្ថាន Python ដាច់ដោយឡែកសម្រាប់សិក្ខាសាលានេះ៖

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### ជំហានទី 4៖ ដំណើរការម៉ូដែលដំបូងរបស់អ្នក (7 នាទី)

ឥឡូវនេះ តោះដំណើរការម៉ូដែល AI ដំបូងរបស់យើងក្នុងមូលដ្ឋាន!

#### ចាប់ផ្តើមជាមួយ Phi-4 Mini (ម៉ូដែលដំបូងដែលណែនាំ)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> ពាក្យបញ្ជានេះនឹងទាញយកម៉ូដែល (នៅពេលប្រើលើកដំបូង) ហើយចាប់ផ្តើមសេវា Foundry Local ដោយស្វ័យប្រវត្តិ។

#### ពិនិត្យមើលអ្វីដែលកំពុងដំណើរការ

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### សាកល្បងម៉ូដែលផ្សេងៗ

នៅពេល phi-4-mini ដំណើរការហើយ សូមសាកល្បងម៉ូដែលផ្សេងទៀត៖

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### ជំហានទី 5៖ បង្កើតកម្មវិធីជជែកដំបូងរបស់អ្នក (10 នាទី)

ឥឡូវនេះ តោះបង្កើតកម្មវិធី Python ដែលប្រើម៉ូដែលដែលយើងទើបតែចាប់ផ្តើម។

#### បង្កើតស្គ្រីបជជែក

បង្កើតឯកសារថ្មីមួយដែលមានឈ្មោះថា `my_first_chat.py` (ឬប្រើឧទាហរណ៍ដែលបានផ្តល់ជូន):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **ឧទាហរណ៍ពាក់ព័ន្ធ**: សម្រាប់ការប្រើប្រាស់កម្រិតខ្ពស់បន្ថែម សូមមើល៖
>
> - **ឧទាហរណ៍ Python**: `Workshop/samples/session01/chat_bootstrap.py` - រួមបញ្ចូលការឆ្លើយតបជាបន្តបន្ទាប់ និងការដោះស្រាយកំហុស
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - កំណែអន្តរកម្មដែលមានការពន្យល់លម្អិត

#### សាកល្បងកម្មវិធីជជែករបស់អ្នក

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

ជម្រើសផ្សេង៖ ប្រើឧទាហរណ៍ដែលបានផ្តល់ដោយផ្ទាល់

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

ឬស្វែងយល់ពី notebook អន្តរកម្ម
បើកថតសិក្ខាសាលា/notebooks/session01_chat_bootstrap.ipynb នៅក្នុង VS Code

សាកល្បងការសន្ទនាឧទាហរណ៍ទាំងនេះ៖

- «តើ Microsoft Foundry Local ជាអ្វី?»
- «រាយបញ្ជីអត្ថប្រយោជន៍ 3 យ៉ាងនៃការដំណើរការម៉ូដែល AI ក្នុងមូលដ្ឋាន»
- «ជួយពន្យល់ឱ្យខ្ញុំយល់អំពី AI នៅគែមបណ្តាញ»

## អ្វីដែលអ្នកបានសម្រេច

សូមអបអរសាទរ! អ្នកបានសម្រេចដោយជោគជ័យនូវ៖

1. ✅ **ដំឡើង Foundry Local** និងផ្ទៀងផ្ទាត់ថាវាដំណើរការត្រឹមត្រូវ
2. ✅ **ចាប់ផ្តើមម៉ូដែល AI ដំបូងរបស់អ្នក** (qwen3-0.6b) ក្នុងមូលដ្ឋាន
3. ✅ **សាកល្បងម៉ូដែលផ្សេងៗ** តាមរយៈបន្ទាត់ពាក្យបញ្ជា
4. ✅ **បង្កើតកម្មវិធីជជែក** ដែលភ្ជាប់ទៅ AI ក្នុងមូលដ្ឋានរបស់អ្នក
5. ✅ **ទទួលបានបទពិសោធន៍សន្និដ្ឋាន AI ក្នុងមូលដ្ឋាន** ដោយមិនពឹងផ្អែកលើ cloud

## ស្វែងយល់ពីអ្វីដែលបានកើតឡើង

### ការសន្និដ្ឋាន AI ក្នុងមូលដ្ឋាន

- ម៉ូដែល AI របស់អ្នកដំណើរការទាំងស្រុងលើកុំព្យូទ័ររបស់អ្នក
- គ្មានទិន្នន័យណាមួយត្រូវបានផ្ញើទៅ cloud ទេ
- ការឆ្លើយតបត្រូវបានបង្កើតក្នុងមូលដ្ឋាន ដោយប្រើ CPU របស់អ្នក/GPU
- ភាពឯកជន និងសុវត្ថិភាពត្រូវបានរក្សា

### ការគ្រប់គ្រងម៉ូដែល

- `foundry run` ទាញយក និងចាប់ផ្តើមម៉ូដែល
- **Foundry Local SDK 2.5.0** ចាប់ផ្តើមកម្មវិធីគ្រប់គ្រង សេវា web ជាជម្រើស និងម៉ូដែលពីកាតាឡុក
- ម៉ូដែលត្រូវបានរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ក្នុងមូលដ្ឋាន សម្រាប់ប្រើនៅពេលក្រោយ
- អាចទាញយកម៉ូដែលច្រើនបាន ប៉ុន្តែជាធម្មតាដំណើរការម៉ូដែលមួយក្នុងពេលតែមួយ
- សេវានេះគ្រប់គ្រងវដ្តជីវិតរបស់ម៉ូដែលដោយស្វ័យប្រវត្តិ

### វិធីសាស្ត្រ SDK និង CLI

- **វិធីសាស្ត្រ CLI**: គ្រប់គ្រងម៉ូដែលដោយដៃជាមួយ `foundry run <model>`
- **វិធីសាស្ត្រ SDK**: ចាប់ផ្តើម `FoundryLocalManager` ជាមួយ `Configuration`, បន្ទាប់មកទាញយក/និងផ្ទុកម៉ូដែលពីកាតាឡុក
- **អនុសាសន៍**: ប្រើ SDK សម្រាប់កម្មវិធី និង CLI សម្រាប់ការសាកល្បង និងស្វែងយល់

## បញ្ជីយោងពាក្យបញ្ជាទូទៅ

### ពាក្យបញ្ជា CLI សំខាន់ៗ

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### អនុសាសន៍ម៉ូដែល

- **qwen3-0.6b**: ម៉ូដែលចាប់ផ្តើមតូច ដែលអាចដំណើរការលើ CPU
- **phi-4-mini**: ម៉ូដែលគោលបំណងទូទៅដែលមានទំហំធំជាង
- **qwen2.5-0.5b**: ការសន្និដ្ឋានលឿនបំផុត និងប្រើអង្គចងចាំតិចបំផុត
- **gpt-oss-20b**: ការឆ្លើយតបមានគុណភាពខ្ពស់ជាង ប៉ុន្តែត្រូវការធនធានច្រើន
- **qwen2.5-coder-0.5b**: បានបង្កើនប្រសិទ្ធភាពសម្រាប់ការសរសេរកម្មវិធី និងកិច្ចការកូដ

## ការដោះស្រាយបញ្ហា

### «រកមិនឃើញពាក្យបញ្ជា Foundry»

**ដំណោះស្រាយ:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### «ផ្ទុកម៉ូដែលមិនបានសម្រេច»

**ដំណោះស្រាយ:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### «ការតភ្ជាប់ត្រូវបានបដិសេធនៅ localhost»

**ដំណោះស្រាយ:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## ជំហានបន្ទាប់

### សកម្មភាពបន្ទាប់ភ្លាមៗ

1. **សាកល្បង** ម៉ូដែល និង prompt ផ្សេងៗ
2. **កែប្រែ** កម្មវិធីជជែករបស់អ្នក ដើម្បីសាកល្បងម៉ូដែលផ្សេងៗ
3. **បង្កើត** prompt ផ្ទាល់ខ្លួនរបស់អ្នក ហើយសាកល្បងការឆ្លើយតប
4. **ស្វែងយល់ពី** វគ្គទី 2៖ បង្កើតកម្មវិធី RAG

### ផ្លូវសិក្សាកម្រិតខ្ពស់

1. **វគ្គទី 2**: បង្កើតដំណោះស្រាយ AI ដោយប្រើ RAG (ការបង្កើតអត្ថបទបន្ថែមដោយការទាញយកព័ត៌មាន)
2. **វគ្គទី 3**: ប្រៀបធៀបម៉ូដែលប្រភពបើកចំហផ្សេងៗ
3. **វគ្គទី 4**: ធ្វើការជាមួយម៉ូដែលទំនើបទាន់សម័យ
4. **វគ្គទី 5**: បង្កើតប្រព័ន្ធ AI ដែលមានភ្នាក់ងារច្រើន

## អថេរបរិស្ថាន (ជាជម្រើស)

សម្រាប់ការប្រើប្រាស់កម្រិតខ្ពស់បន្ថែម អ្នកអាចកំណត់អថេរបរិស្ថានទាំងនេះ៖

| អថេរ | គោលបំណង | ឧទាហរណ៍ |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | ម៉ូដែលលំនាំដើមដែលត្រូវប្រើ | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | បដិសេធ URL របស់ endpoint | `http://localhost:<port>/v1` |

បង្កើតឯកសារ `.env` នៅក្នុងថតគម្រោងរបស់អ្នក៖
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

ជំនួស `<port>` ដោយប្រើច្រកដែលបង្ហាញដោយ `foundry server status`.

## ធនធានបន្ថែម

### ឯកសារណែនាំ

- [ឯកសារយោង Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [មគ្គុទ្ទេសក៍ដំឡើង Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [កាតាឡុកម៉ូដែល](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### កូដឧទាហរណ៍

- **ឧទាហរណ៍ Python សម្រាប់ Session01**: `Workshop/samples/session01/chat_bootstrap.py` - កម្មវិធីជជែកពេញលេញដែលមានការឆ្លើយតបជាបន្តបន្ទាប់
- **Notebook សម្រាប់ Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - មេរៀនអន្តរកម្ម
- [ឧទាហរណ៍ Module08 Sample 01](../Module08/samples/01/README.md) - ការចាប់ផ្តើមរហ័សសម្រាប់ REST Chat
- [ឧទាហរណ៍ Module08 Sample 02](../Module08/samples/02/README.md) - ការរួមបញ្ចូល OpenAI SDK
- [ឧទាហរណ៍ Module08 Sample 03](../Module08/samples/03/README.md) - ការស្វែងរក និងវាស់ស្ទង់ប្រសិទ្ធភាពម៉ូដែល

### សហគមន៍

- [ការពិភាក្សា Foundry Local នៅលើ GitHub](https://github.com/microsoft/Foundry-Local/discussions)
- [សហគមន៍ Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**រយៈពេលវគ្គ**: 30 នាទីអនុវត្តផ្ទាល់ + 15 នាទីសម្រាប់សំណួរ និងចម្លើយ
**កម្រិតពិបាក**: អ្នកចាប់ផ្តើម
**តម្រូវការជាមុន**: Windows 11/macOS 11+, Python 3.11+, សិទ្ធិអ្នកគ្រប់គ្រង

## សេណារីយ៉ូឧទាហរណ៍សិក្ខាសាលា

### បរិបទក្នុងពិភពពិត

**សេណារីយ៉ូ**: ក្រុម IT របស់សហគ្រាសត្រូវវាយតម្លៃការសន្និដ្ឋាន AI នៅលើឧបករណ៍ សម្រាប់ដំណើរការមតិយោបល់សម្ងាត់របស់បុគ្គលិក ដោយមិនផ្ញើទិន្នន័យទៅសេវាខាងក្រៅ។

**គោលដៅរបស់អ្នក**: បង្ហាញថាម៉ូដែល AI ក្នុងមូលដ្ឋានអាចផ្តល់ការឆ្លើយតបប្រកបដោយគុណភាព ក្នុងរយៈពេលតិចជាងមួយវិនាទី ខណៈពេលរក្សាភាពឯកជនទិន្នន័យពេញលេញ។

### Prompt សម្រាប់សាកល្បង

ប្រើ prompt ទាំងនេះដើម្បីផ្ទៀងផ្ទាត់ការរៀបចំរបស់អ្នក៖

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### លក្ខណៈវិនិច្ឆ័យជោគជ័យ

- ✅ Prompt ទាំងអស់ទទួលបានការឆ្លើយតបក្នុងរយៈពេលតិចជាង 2 វិនាទី
- ✅ គ្មានទិន្នន័យណាមួយចាកចេញពីម៉ាស៊ីនក្នុងមូលដ្ឋានរបស់អ្នកទេ
- ✅ ការឆ្លើយតបពាក់ព័ន្ធ និងមានប្រយោជន៍
- ✅ កម្មវិធីជជែករបស់អ្នកដំណើរការយ៉ាងរលូន

ការផ្ទៀងផ្ទាត់នេះធានាថាការរៀបចំ Foundry Local របស់អ្នករួចរាល់សម្រាប់សិក្ខាសាលាកម្រិតខ្ពស់នៅក្នុងវគ្គទី 2-6។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->