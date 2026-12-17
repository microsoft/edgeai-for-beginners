# ម៉ូឌុល 08៖ អនុវត្តជាក់ស្តែងជាមួយ Microsoft Foundry Local — ប្រអប់ឧបករណ៍អ្នកអភិវឌ្ឍន៍ពេញលេញ

## ទិដ្ឋភាពទូទៅ

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) តំណាងឱ្យជំនាន់បន្ទាប់នៃការអភិវឌ្ឍ AI នៅគែមបណ្ដាញ ដោយផ្ដល់ឧបករណ៍ដ៏មានសមត្ថភាពដល់អ្នកអភិវឌ្ឍន៍ ដើម្បីបង្កើត ដាក់ឱ្យប្រើប្រាស់ និងពង្រីកកម្មវិធី AI ក្នុងមូលដ្ឋាន ខណៈពេលរក្សាការរួមបញ្ចូលយ៉ាងរលូនជាមួយ Azure AI Foundry។ ម៉ូឌុលនេះគ្របដណ្ដប់យ៉ាងទូលំទូលាយលើ Foundry Local ចាប់ពីការដំឡើង រហូតដល់ការអភិវឌ្ឍ agent កម្រិតខ្ពស់។

**បច្ចេកវិទ្យាសំខាន់ៗ:**
- CLI និង SDK របស់ Microsoft Foundry Local
- ការរួមបញ្ចូល Azure AI Foundry
- ការសន្និដ្ឋានលទ្ធផលពីម៉ូដែលលើឧបករណ៍
- ការរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ និងការបង្កើនប្រសិទ្ធភាពម៉ូដែលក្នុងមូលដ្ឋាន
- ស្ថាបត្យកម្មផ្អែកលើ agent

## គោលបំណងសិក្សា

បន្ទាប់ពីបញ្ចប់ម៉ូឌុលនេះ អ្នកនឹងអាច៖

- **ស្ទាត់ជំនាញ Foundry Local**: ដំឡើង កំណត់រចនាសម្ព័ន្ធ និងបង្កើនប្រសិទ្ធភាពសម្រាប់ការអភិវឌ្ឍលើ Windows 11
- **ដាក់ប្រើប្រាស់ម៉ូដែលចម្រុះ**: ដំណើរការម៉ូដែល phi, qwen, deepseek និង GPT ក្នុងមូលដ្ឋានដោយប្រើពាក្យបញ្ជា CLI
- **បង្កើតដំណោះស្រាយសម្រាប់ប្រើប្រាស់ក្នុងផលិតកម្ម**: បង្កើតកម្មវិធី AI ដោយប្រើវិស្វកម្ម prompt កម្រិតខ្ពស់ និងការរួមបញ្ចូលទិន្នន័យ
- **ប្រើប្រាស់ប្រព័ន្ធអេកូ Open Source**: រួមបញ្ចូលម៉ូដែល Hugging Face និងការចូលរួមពីសហគមន៍
- **អភិវឌ្ឍ AI Agent**: បង្កើត agent ឆ្លាតវៃដែលមានសមត្ថភាព grounding និង orchestration
- **អនុវត្តលំនាំសម្រាប់សហគ្រាស**: បង្កើតដំណោះស្រាយ AI ជាម៉ូឌុល ដែលអាចពង្រីកបានសម្រាប់ដាក់ប្រើប្រាស់ក្នុងផលិតកម្ម

## រចនាសម្ព័ន្ធវគ្គសិក្សា

### [1៖ ចាប់ផ្ដើមប្រើ Foundry Local](./01.FoundryLocalSetup.md)
**ចំណុចផ្ដោត**: ការដំឡើង ការរៀបចំ CLI ការដាក់ប្រើម៉ូដែល និងការបង្កើនប្រសិទ្ធភាពផ្នែករឹង

**ប្រធានបទសំខាន់ៗ**: ការដំឡើងពេញលេញ • ពាក្យបញ្ជា CLI • ឃ្លាំងសម្ងាត់ម៉ូដែល • ការបង្កើនល្បឿនផ្នែករឹង • ការដាក់ប្រើម៉ូដែលច្រើន

**ឧទាហរណ៍**: [ការចាប់ផ្ដើមរហ័ស REST Chat](./samples/01/README.md) • [ការរួមបញ្ចូល OpenAI SDK](./samples/02/README.md) • [ការស្វែងរក និងវាយតម្លៃសមត្ថភាពម៉ូដែល](./samples/03/README.md)

**រយៈពេល**: 2-3 ម៉ោង | **កម្រិត**: អ្នកចាប់ផ្ដើម

---

### [2៖ បង្កើតដំណោះស្រាយ AI ជាមួយ Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**ចំណុចផ្ដោត**: វិស្វកម្ម prompt កម្រិតខ្ពស់ ការរួមបញ្ចូលទិន្នន័យ និងការតភ្ជាប់ Cloud

**ប្រធានបទសំខាន់ៗ**: វិស្វកម្ម prompt • ការរួមបញ្ចូលទិន្នន័យ • លំហូរការងារ Azure • ការបង្កើនប្រសិទ្ធភាព • ការត្រួតពិនិត្យ

**ឧទាហរណ៍**: [កម្មវិធី RAG ជាមួយ Chainlit](./samples/04/README.md)

**រយៈពេល**: 2-3 ម៉ោង | **កម្រិត**: មធ្យម

---

### [3៖ ម៉ូដែល Open Source ជាមួយ Foundry Local](./03.OpenSourceModels.md)
**ចំណុចផ្ដោត**: ការរួមបញ្ចូល Hugging Face យុទ្ធសាស្ត្រ BYOM និងម៉ូដែលពីសហគមន៍

**ប្រធានបទសំខាន់ៗ**: ការរួមបញ្ចូល HuggingFace • នាំយកម៉ូដែលផ្ទាល់ខ្លួន • ចំណេះដឹងពី Model Mondays • ការចូលរួមពីសហគមន៍ • ការជ្រើសរើសម៉ូដែល

**ឧទាហរណ៍**: [ការសម្របសម្រួល Multi-Agent](./samples/05/README.md)

**រយៈពេល**: 2-3 ម៉ោង | **កម្រិត**: មធ្យម

---

### [4៖ ស្វែងយល់ពីម៉ូដែលទំនើបបំផុត](./04.CuttingEdgeModels.md)
**ចំណុចផ្ដោត**: LLM និង SLM ការអនុវត្ត EdgeAI និងការបង្ហាញជាក់ស្ដែងកម្រិតខ្ពស់

**ប្រធានបទសំខាន់ៗ**: ការប្រៀបធៀបម៉ូដែល • ការសន្និដ្ឋានលទ្ធផលនៅគែមបណ្ដាញទល់នឹង Cloud • Phi + ONNX Runtime • កម្មវិធី RAG ជាមួយ Chainlit • ការបង្កើនប្រសិទ្ធភាព WebGPU

**ឧទាហរណ៍**: [កម្មវិធីបញ្ជូន Models-as-Tools](./samples/06/README.md)

**រយៈពេល**: 3-4 ម៉ោង | **កម្រិត**: កម្រិតខ្ពស់

---

### [5៖ បង្កើត Agent ដំណើរការដោយ AI យ៉ាងរហ័ស](./05.AIPoweredAgents.md)
**ចំណុចផ្ដោត**: ស្ថាបត្យកម្ម agent, system prompt, grounding និង orchestration

**ប្រធានបទសំខាន់ៗ**: លំនាំរចនា agent • វិស្វកម្ម system prompt • បច្ចេកទេស grounding • ប្រព័ន្ធ Multi-Agent • ការដាក់ប្រើប្រាស់ក្នុងផលិតកម្ម

**ឧទាហរណ៍**: [ការសម្របសម្រួល Multi-Agent](./samples/05/README.md) • [ប្រព័ន្ធ Multi-Agent កម្រិតខ្ពស់](./samples/09/README.md)

**រយៈពេល**: 3-4 ម៉ោង | **កម្រិត**: កម្រិតខ្ពស់

---

### [6៖ Foundry Local — ម៉ូដែលជាឧបករណ៍](./06.ModelsAsTools.md)
**ចំណុចផ្ដោត**: ដំណោះស្រាយ AI ជាម៉ូឌុល ការពង្រីកសម្រាប់សហគ្រាស និងលំនាំសម្រាប់ផលិតកម្ម

**ប្រធានបទសំខាន់ៗ**: ម៉ូដែលជាឧបករណ៍ • ការដាក់ប្រើលើឧបករណ៍ • SDK/ការរួមបញ្ចូល API • ស្ថាបត្យកម្មសហគ្រាស • យុទ្ធសាស្ត្រពង្រីក

**ឧទាហរណ៍**: [កម្មវិធីបញ្ជូន Models-as-Tools](./samples/06/README.md) • [ក្របខណ្ឌ Foundry Tools](./samples/10/README.md)

**រយៈពេល**: 3-4 ម៉ោង | **កម្រិត**: អ្នកជំនាញ

---

### [7៖ លំនាំរួមបញ្ចូល API ដោយផ្ទាល់](./samples/07/README.md)
**ចំណុចផ្ដោត**: ការរួមបញ្ចូល REST API សុទ្ធ ដោយមិនពឹងផ្អែកលើ SDK ដើម្បីទទួលបានការគ្រប់គ្រងអតិបរមា

**ប្រធានបទសំខាន់ៗ**: ការអនុវត្ត HTTP client • ការផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវផ្ទាល់ខ្លួន • ការត្រួតពិនិត្យស្ថានភាពម៉ូដែល • ការឆ្លើយតបជាបន្ត • ការដោះស្រាយកំហុសក្នុងផលិតកម្ម

**ឧទាហរណ៍**: [API Client ដោយផ្ទាល់](./samples/07/README.md)

**រយៈពេល**: 2-3 ម៉ោង | **កម្រិត**: មធ្យម

---

### [8៖ កម្មវិធីជជែកដើមកំណើតសម្រាប់ Windows 11](./samples/08/README.md)
**ចំណុចផ្ដោត**: ការបង្កើតកម្មវិធីជជែកដើមកំណើតទំនើប ដោយរួមបញ្ចូល Foundry Local

**ប្រធានបទសំខាន់ៗ**: ការអភិវឌ្ឍ Electron • Fluent Design System • ការរួមបញ្ចូលដើមកំណើតជាមួយ Windows • ការបញ្ជូនទិន្នន័យបន្តក្នុងពេលជាក់ស្ដែង • ការរចនាចំណុចប្រទាក់ជជែក

**ឧទាហរណ៍**: [កម្មវិធីជជែក Windows 11](./samples/08/README.md)

**រយៈពេល**: 3-4 ម៉ោង | **កម្រិត**: កម្រិតខ្ពស់

---

### [9៖ ការសម្របសម្រួល Multi-Agent កម្រិតខ្ពស់](./samples/09/README.md)
**ចំណុចផ្ដោត**: ការសម្របសម្រួល agent ស្មុគ្រស្មាញ ការប្រគល់ភារកិច្ចជាក់លាក់ និងលំហូរការងារ AI សហការគ្នា

**ប្រធានបទសំខាន់ៗ**: ការសម្របសម្រួល agent ឆ្លាតវៃ • លំនាំការហៅមុខងារ • ការទំនាក់ទំនងរវាង agent • ការសម្របសម្រួលលំហូរការងារ • យន្តការធានាគុណភាព

**ឧទាហរណ៍**: [ប្រព័ន្ធ Multi-Agent កម្រិតខ្ពស់](./samples/09/README.md)

**រយៈពេល**: 4-5 ម៉ោង | **កម្រិត**: អ្នកជំនាញ

---

### [10៖ Foundry Local ជាក្របខណ្ឌ Tools](./samples/10/README.md)
**ចំណុចផ្ដោត**: ស្ថាបត្យកម្មផ្ដោតលើឧបករណ៍ ដើម្បីរួមបញ្ចូល Foundry Local ទៅក្នុងកម្មវិធី និងក្របខណ្ឌដែលមានស្រាប់

**ប្រធានបទសំខាន់ៗ**: ការរួមបញ្ចូល LangChain • មុខងារ Semantic Kernel • ក្របខណ្ឌ REST API • ឧបករណ៍ CLI • ការរួមបញ្ចូល Jupyter • លំនាំដាក់ប្រើប្រាស់ក្នុងផលិតកម្ម

**ឧទាហរណ៍**: [ក្របខណ្ឌ Foundry Tools](./samples/10/README.md)

**រយៈពេល**: 4-5 ម៉ោង | **កម្រិត**: អ្នកជំនាញ

## តម្រូវការជាមុន

តាមលំនាំដើម Foundry Local កំណត់ port ថាមវន្តមួយ។ ឧទាហរណ៍ Python ដែលប្រើ v2
SDK ចាប់ផ្ដើមសេវា HTTP ជាជម្រើស ហើយអាន URL របស់វាពី `manager.urls`; កម្មវិធីខាងក្រៅ
អាចត្រូវការលេខ port ដែលបង្ហាញដោយ `foundry server status`.

### តម្រូវការប្រព័ន្ធ
- **ប្រព័ន្ធប្រតិបត្តិការ**: Windows 11 (22H2 ឬថ្មីជាងនេះ)
- **អង្គចងចាំ**: RAM 16GB (ណែនាំឱ្យមាន 32GB សម្រាប់ម៉ូដែលធំៗ)
- **ទំហំផ្ទុក**: មានទំហំទំនេរ 50GB សម្រាប់ឃ្លាំងសម្ងាត់ម៉ូដែល
- **ផ្នែករឹង**: ណែនាំឱ្យប្រើឧបករណ៍ដែលមាន NPU (Copilot+ PC), GPU ជាជម្រើស
- **បណ្ដាញ**: អ៊ីនធឺណិតល្បឿនលឿនសម្រាប់ទាញយកម៉ូដែលលើកដំបូង

### បរិស្ថានអភិវឌ្ឍន៍
- Visual Studio Code ជាមួយផ្នែកបន្ថែម AI Toolkit
- Python 3.11–3.13 និង pip (អាចប្រើជាមួយតម្រូវការ Module08 ដែលចែករំលែក)
- Git សម្រាប់គ្រប់គ្រងកំណែ
- PowerShell ឬ Command Prompt
- Azure CLI (ជាជម្រើសសម្រាប់ការរួមបញ្ចូល Cloud)

### ចំណេះដឹងដែលត្រូវមាន
- ការយល់ដឹងមូលដ្ឋានអំពី AI/គោលគំនិត ML
- ស្គាល់ការប្រើបន្ទាត់ពាក្យបញ្ជា
- មូលដ្ឋានគ្រឹះនៃការសរសេរកម្មវិធី Python
- គោលគំនិត REST API
- ចំណេះដឹងមូលដ្ឋានអំពីការសរសេរ prompt និងការសន្និដ្ឋានលទ្ធផលពីម៉ូដែល

## តារាងពេលវេលាម៉ូឌុល

**ការប៉ាន់ស្មានរយៈពេលសរុបតាមផ្នែក**: 28-38 ម៉ោង នៅពេលបូករយៈពេលប៉ាន់ស្មានរបស់ផ្នែកទាំងដប់។ ផ្នែកជាច្រើនប្រើឧទាហរណ៍ដូចគ្នាឡើងវិញ ដូច្នេះផលបូកនេះមិនតំណាងឱ្យពេលវេលាដែលត្រូវការដើម្បីបញ្ចប់ឧទាហរណ៍នីមួយៗម្តងទេ។

| វគ្គ | ផ្នែកផ្ដោត | ឧទាហរណ៍ | ពេលវេលា | ភាពស្មុគស្មាញ |
|---------|------------|---------|------|------------|
|  1 | ការរៀបចំ និងមូលដ្ឋានគ្រឹះ | 01, 02, 03 | 2-3 ម៉ោង | អ្នកចាប់ផ្ដើម |
|  2 | ដំណោះស្រាយ AI | 04 | 2-3 ម៉ោង | មធ្យម |
|  3 | Open Source | 05 | 2-3 ម៉ោង | មធ្យម |
|  4 | ម៉ូដែលកម្រិតខ្ពស់ | 06 | 3-4 ម៉ោង | កម្រិតខ្ពស់ |
|  5 | AI Agent | 05, 09 | 3-4 ម៉ោង | កម្រិតខ្ពស់ |
|  6 | ឧបករណ៍សហគ្រាស | 06, 10 | 3-4 ម៉ោង | អ្នកជំនាញ |
|  7 | ការរួមបញ្ចូល API ដោយផ្ទាល់ | 07 | 2-3 ម៉ោង | មធ្យម |
|  8 | កម្មវិធីជជែក Windows 11 | 08 | 3-4 ម៉ោង | កម្រិតខ្ពស់ |
|  9 | Multi-Agent កម្រិតខ្ពស់ | 09 | 4-5 ម៉ោង | អ្នកជំនាញ |
| 10 | ក្របខណ្ឌ Tools | 10 | 4-5 ម៉ោង | អ្នកជំនាញ |

## ធនធានសំខាន់ៗ

**ឯកសារផ្លូវការ:**
- [GitHub របស់ Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - កូដប្រភព និងឧទាហរណ៍ផ្លូវការ
- [ឯកសារ Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - សេចក្ដីណែនាំពេញលេញអំពីការរៀបចំ និងការប្រើប្រាស់
- [ស៊េរី Model Mondays](https://aka.ms/model-mondays) - ការណែនាំ និងចំណុចគួរឱ្យចាប់អារម្មណ៍អំពីម៉ូដែលប្រចាំសប្ដាហ៍

**សហគមន៍ និងជំនួយ:**
- [ការពិភាក្សា Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - សំណួរ និងចម្លើយពីសហគមន៍ និងសំណើមុខងារ
- [សហគមន៍អ្នកអភិវឌ្ឍន៍ Microsoft AI](https://techcommunity.microsoft.com/category/artificialintelligence) - ព័ត៌មានថ្មីៗ និងការអនុវត្តល្អៗ

## លទ្ធផលសិក្សា

នៅពេលបញ្ចប់ម៉ូឌុលនេះ អ្នកនឹងមានសមត្ថភាព៖

### ជំនាញបច្ចេកទេស
- **ដាក់ប្រើ និងគ្រប់គ្រង**: ការដំឡើង Foundry Local នៅក្នុងបរិស្ថានអភិវឌ្ឍន៍ និងផលិតកម្ម
- **រួមបញ្ចូលម៉ូដែល**: ធ្វើការយ៉ាងរលូនជាមួយក្រុមម៉ូដែលចម្រុះពី Microsoft, Hugging Face និងប្រភពសហគមន៍
- **បង្កើតកម្មវិធី**: បង្កើតកម្មវិធី AI ដែលត្រៀមប្រើក្នុងផលិតកម្ម ជាមួយមុខងារ និងការបង្កើនប្រសិទ្ធភាពកម្រិតខ្ពស់
- **អភិវឌ្ឍ Agent**: អនុវត្ត agent AI ស្មុគ្រស្មាញដែលមាន grounding ការវែកញែក និងការរួមបញ្ចូលឧបករណ៍

### ការយល់ដឹងជាយុទ្ធសាស្ត្រ
- **ការសម្រេចចិត្តលើស្ថាបត្យកម្ម**: ជ្រើសរើសដោយមានព័ត៌មានគ្រប់គ្រាន់រវាងការដាក់ប្រើក្នុងមូលដ្ឋាន និងលើ Cloud
- **ការបង្កើនប្រសិទ្ធភាពដំណើរការ**: បង្កើនប្រសិទ្ធភាពការសន្និដ្ឋានលទ្ធផលលើការកំណត់រចនាសម្ព័ន្ធផ្នែករឹងផ្សេងៗ
- **ការពង្រីកសម្រាប់សហគ្រាស**: រចនាកម្មវិធីដែលអាចពង្រីកពីគំរូដើមក្នុងមូលដ្ឋាន រហូតដល់ការដាក់ប្រើប្រាស់កម្រិតសហគ្រាស
- **ឯកជនភាព និងសុវត្ថិភាព**: អនុវត្តដំណោះស្រាយ AI ដែលការពារឯកជនភាព ដោយប្រើការសន្និដ្ឋានលទ្ធផលក្នុងមូលដ្ឋាន

### សមត្ថភាពច្នៃប្រឌិត
- **បង្កើតគំរូដើមយ៉ាងរហ័ស**: បង្កើត និងសាកល្បងគំនិតកម្មវិធី AI យ៉ាងឆាប់រហ័ស តាមលំនាំគំរូទាំង 10
- **ការរួមចំណែកក្នុងសហគមន៍**: ប្រើប្រាស់ម៉ូដែល Open Source និងចូលរួមចំណែកក្នុងប្រព័ន្ធអេកូ
- **លំនាំកម្រិតខ្ពស់**: អនុវត្តលំនាំ AI ទំនើប រួមទាំង RAG, agent និងការរួមបញ្ចូលឧបករណ៍
- **ជំនាញក្របខណ្ឌ**: ការរួមបញ្ចូលកម្រិតអ្នកជំនាញជាមួយ LangChain, Semantic Kernel, Chainlit និង Electron
- **ការដាក់ប្រើប្រាស់ក្នុងផលិតកម្ម**: ដាក់ប្រើដំណោះស្រាយ AI ដែលអាចពង្រីកបាន ចាប់ពីគំរូដើមក្នុងមូលដ្ឋាន រហូតដល់ប្រព័ន្ធសហគ្រាស
- **ការអភិវឌ្ឍត្រៀមខ្លួនសម្រាប់អនាគត**: បង្កើតកម្មវិធីដែលត្រៀមរួចជាស្រេចសម្រាប់បច្ចេកវិទ្យា និងលំនាំ AI ដែលកំពុងលេចឡើង

## ចាប់ផ្ដើម

1. **រៀបចំបរិស្ថាន**: ត្រូវប្រាកដថាមាន Windows 11 និងផ្នែករឹងតាមការណែនាំ (មើលតម្រូវការជាមុន)
2. **ដំឡើង Foundry Local**: អនុវត្តតាមវគ្គទី 1 ដើម្បីដំឡើង និងកំណត់រចនាសម្ព័ន្ធពេញលេញ
3. **ដំណើរការឧទាហរណ៍ 01**: ចាប់ផ្ដើមជាមួយការរួមបញ្ចូល REST API មូលដ្ឋាន ដើម្បីផ្ទៀងផ្ទាត់ការរៀបចំ
4. **អនុវត្តឧទាហរណ៍ជាបន្តបន្ទាប់**: បញ្ចប់ឧទាហរណ៍ 01-10 ដើម្បីទទួលបានជំនាញទូលំទូលាយ

## សូចនាករជោគជ័យ

តាមដានវឌ្ឍនភាពរបស់អ្នកតាមរយៈឧទាហរណ៍ទូលំទូលាយទាំង 10៖

### កម្រិតមូលដ្ឋានគ្រឹះ (ឧទាហរណ៍ 01-03)
- [ ] ដំឡើង និងកំណត់រចនាសម្ព័ន្ធ Foundry Local បានដោយជោគជ័យ
- [ ] បញ្ចប់ការរួមបញ្ចូល REST API (ឧទាហរណ៍ 01)
- [ ] អនុវត្តភាពឆបគ្នាជាមួយ OpenAI SDK (ឧទាហរណ៍ 02)
- [ ] ស្វែងរក និងវាយតម្លៃសមត្ថភាពម៉ូដែល (ឧទាហរណ៍ 03)

### កម្រិតកម្មវិធី (ឧទាហរណ៍ 04-06)
- [ ] ដាក់ប្រើ និងដំណើរការក្រុមម៉ូដែលយ៉ាងតិច 4 ប្រភេទផ្សេងគ្នា
- [ ] បង្កើតកម្មវិធីជជែក RAG ដែលដំណើរការបាន (ឧទាហរណ៍ 04)
- [ ] បង្កើតប្រព័ន្ធសម្របសម្រួល Multi-Agent (ឧទាហរណ៍ 05)
- [ ] អនុវត្តការបញ្ជូនម៉ូដែលដោយឆ្លាតវៃ (ឧទាហរណ៍ 06)

### កម្រិតរួមបញ្ចូលកម្រិតខ្ពស់ (ឧទាហរណ៍ 07-10)
- [ ] បង្កើត API client ដែលត្រៀមរួចសម្រាប់ផលិតកម្ម (ឧទាហរណ៍ 07)
- [ ] អភិវឌ្ឍកម្មវិធីជជែកដើមកំណើតសម្រាប់ Windows 11 (ឧទាហរណ៍ 08)
- [ ] អនុវត្តប្រព័ន្ធ Multi-Agent កម្រិតខ្ពស់ (ឧទាហរណ៍ 09)
- [ ] បង្កើតក្របខណ្ឌ Tools ពេញលេញ (ឧទាហរណ៍ 10)

### សូចនាករជំនាញ
- [ ] ដំណើរការឧទាហរណ៍ទាំង 10 ដោយជោគជ័យ និងគ្មានកំហុស
- [ ] កែសម្រួលឧទាហរណ៍យ៉ាងតិច 3 សម្រាប់ករណីប្រើប្រាស់ជាក់លាក់
- [ ] ដាក់ប្រើឧទាហរណ៍ 2 ឬច្រើនក្នុងបរិស្ថានដែលស្រដៀងនឹងផលិតកម្ម
- [ ] ចូលរួមកែលម្អ ឬពង្រីកកូដឧទាហរណ៍
- [ ] រួមបញ្ចូលលំនាំ Foundry Local ទៅក្នុងគម្រោងផ្ទាល់ខ្លួន និង/គម្រោងវិជ្ជាជីវៈ

## មគ្គុទ្ទេសក៍ចាប់ផ្ដើមរហ័ស — ឧទាហរណ៍ទាំង 10

### រៀបចំបរិស្ថាន (ត្រូវការសម្រាប់ឧទាហរណ៍ទាំងអស់)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### ឧទាហរណ៍មូលដ្ឋានគ្រឹះស្នូល (01-06)

**ឧទាហរណ៍ 01៖ ការចាប់ផ្ដើមរហ័ស REST Chat**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**ឧទាហរណ៍ 02៖ ការរួមបញ្ចូល OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**ឧទាហរណ៍ 03៖ ការស្វែងរក និងវាយតម្លៃសមត្ថភាពម៉ូដែល**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**ឧទាហរណ៍ 04៖ កម្មវិធី RAG ជាមួយ Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**ឧទាហរណ៍ 05៖ ការសម្របសម្រួល Multi-Agent**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**ឧទាហរណ៍ 06៖ កម្មវិធីបញ្ជូន Models-as-Tools**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### ឧទាហរណ៍រួមបញ្ចូលកម្រិតខ្ពស់ (07-10)

**ឧទាហរណ៍ 07៖ API Client ដោយផ្ទាល់**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**ឧទាហរណ៍ 08៖ កម្មវិធីជជែក Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**ឧទាហរណ៍ 09៖ ប្រព័ន្ធ Multi-Agent កម្រិតខ្ពស់**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**គំរូទី 10៖ ក្របខណ្ឌ Foundry Tools**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### ការដោះស្រាយបញ្ហាទូទៅ

**កំហុសក្នុងការតភ្ជាប់ Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**បញ្ហាក្នុងការផ្ទុកម៉ូដែល**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**បញ្ហាភាពអាស្រ័យ**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## សេចក្តីសង្ខេប

ម៉ូឌុលនេះតំណាងឱ្យភាពជឿនលឿនបំផុតនៃការអភិវឌ្ឍ AI នៅគែមបណ្តាញ ដោយរួមបញ្ចូលឧបករណ៍កម្រិតសហគ្រាសរបស់ Microsoft ជាមួយនឹងភាពបត់បែន និងនវានុវត្តន៍នៃប្រព័ន្ធអេកូឡូស៊ីប្រភពបើកចំហ។ តាមរយៈការស្ទាត់ជំនាញ Foundry Local តាមរយៈគំរូដ៏ទូលំទូលាយទាំង 10 នេះ អ្នកនឹងស្ថិតនៅជួរមុខនៃការអភិវឌ្ឍកម្មវិធី AI។

**ផ្លូវសិក្សាពេញលេញ:**
- **មូលដ្ឋានគ្រឹះ** (គំរូ 01-03)៖ ការរួមបញ្ចូល API និងការគ្រប់គ្រងម៉ូដែល
- **កម្មវិធី** (គំរូ 04-06)៖ RAG, ភ្នាក់ងារ និងការបញ្ជូនឆ្លាតវៃ 
- **កម្រិតខ្ពស់** (គំរូ 07-10)៖ ក្របខណ្ឌសម្រាប់ប្រព័ន្ធផលិតកម្ម និងការរួមបញ្ចូលកម្រិតសហគ្រាស

សម្រាប់ការរួមបញ្ចូល Azure OpenAI (វគ្គទី 2)សូមមើលឯកសារ README របស់គំរូនីមួយៗ ដើម្បីដឹងអំពីអថេរបរិស្ថានដែលត្រូវការ និងការកំណត់កំណែ API។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->