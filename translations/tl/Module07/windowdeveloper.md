# Gabay sa Pagbuo ng Edge AI para sa Windows

## Panimula

Maligayang pagdating sa Pagbuo ng Edge AI para sa Windows—ang komprehensibong gabay mo sa pagbuo ng matatalinong application na ginagamit ang kapangyarihan ng AI sa mismong device sa pamamagitan ng platform na Windows AI Foundry ng Microsoft. Partikular na ginawa ang gabay na ito para sa mga developer ng Windows na gustong isama sa kanilang mga application ang makabagong kakayahan ng Edge AI habang ginagamit ang buong hanay ng hardware acceleration ng Windows.

### Mga Bentahe ng Windows AI

Nagbibigay ang Windows AI Foundry ng pinag-isa, maaasahan, at ligtas na platform na sumusuporta sa buong siklo ng buhay ng pagbuo ng AI—mula sa pagpili at pagsasaayos ng modelo hanggang sa pag-optimize at pag-deploy sa mga arkitekturang CPU, GPU, NPU, at hybrid cloud. Ginagawang bukas sa lahat ng developer ang pagbuo ng AI sa pamamagitan ng pagbibigay ng:

- **Abstraksiyon ng Hardware**: Walang sagabal na pag-deploy sa mga chip ng AMD, Intel, NVIDIA, at Qualcomm
- **Intelligence sa Device**: AI na nangangalaga sa privacy at ganap na tumatakbo sa lokal na hardware
- **Na-optimize na Performance**: Mga modelong paunang na-optimize para sa mga configuration ng hardware ng Windows
- **Handa para sa Enterprise**: Mga feature sa seguridad at pagsunod sa mga pamantayan na pang-production

### Windows ML 
Pinapahintulutan ng Windows Machine Learning (ML) ang mga developer ng C#, C++, at Python na lokal na magpatakbo ng mga ONNX AI model sa mga Windows PC gamit ang ONNX Runtime, na awtomatikong namamahala sa mga execution provider para sa iba't ibang hardware (mga CPU, GPU, NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) ay magagamit kasama ng mga modelong mula sa PyTorch, Tensorflow/Keras, TFLite, scikit-learn, at iba pang framework.


![WindowsML Isang diagram na nagpapakita ng ONNX model na dumaraan sa Windows ML at pagkatapos ay umaabot sa mga NPU, GPU, at CPU.l](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Nagbibigay ang Windows ML ng iisang kopya ng ONNX Runtime na pinagsasaluhan sa buong Windows, pati ng kakayahang dynamic na mag-download ng mga execution provider (EP).

### Bakit Windows para sa Edge AI?

**Pangkalahatang Suporta sa Hardware**
Nagbibigay ang Windows ML ng awtomatikong pag-optimize ng hardware sa buong ecosystem ng Windows, upang matiyak na mahusay ang performance ng mga AI application mo anuman ang arkitektura ng chip na ginagamit.

**Pinagsamang AI Runtime**
Inaalis ng built-in na inference engine ng Windows ML ang pangangailangan sa masalimuot na pagse-setup, kaya makapagtutuon ang mga developer sa lohika ng application sa halip na sa mga usapin sa imprastraktura.

**Pag-optimize para sa Copilot+ PC**
Mga API na sadyang ginawa para sa mga susunod na henerasyong Windows device na may nakalaang Neural Processing Unit (NPU) na nagbibigay ng pambihirang performance kada watt.

**Ecosystem ng Developer**
Mayamang mga tool, kabilang ang integrasyon sa Visual Studio, komprehensibong dokumentasyon, at mga halimbawang application na nagpapabilis sa mga yugto ng pagbuo.

## Mga Layunin sa Pagkatuto

Sa pagkumpleto ng gabay na ito sa pagbuo ng Edge AI para sa Windows, magkakaroon ka ng mahahalagang kasanayan sa pagbuo ng mga AI application na handa para sa production sa platform ng Windows.

### Mga Pangunahing Kakayahang Teknikal

**Kadalubhasaan sa Windows AI Foundry**
- Unawain ang arkitektura at mga bahagi ng platform na Windows AI Foundry
- Sundan ang buong siklo ng pagbuo ng AI sa loob ng ecosystem ng Windows
- Ipatupad ang mga pinakamahuhusay na kasanayan sa seguridad para sa mga AI application sa device
- I-optimize ang mga application para sa iba't ibang configuration ng hardware ng Windows

**Kadalubhasaan sa Integrasyon ng API**
- Maging bihasa sa mga Windows AI API para sa mga application ng text, vision, at multimodal
- Ipatupad ang integrasyon ng language model na Phi Silica para sa pagbuo ng text at pangangatwiran
- Mag-deploy ng mga kakayahan ng computer vision gamit ang mga built-in na API sa pagproseso ng larawan
- I-customize ang mga paunang sinanay na modelo gamit ang LoRA (Low-Rank Adaptation) mga teknik

**Pagpapatupad ng Foundry Local**
- Mag-browse, magsuri, at mag-deploy ng mga open-source language model gamit ang Foundry Local CLI
- Unawain ang pag-optimize at quantization ng modelo para sa lokal na pag-deploy
- Ipatupad ang mga kakayahan ng AI na gumagana offline nang walang koneksiyon sa internet
- Pamahalaan ang mga siklo ng buhay at update ng modelo sa mga production environment

**Pag-deploy gamit ang Windows ML**
- Isama ang mga custom na ONNX model sa mga Windows application gamit ang Windows ML
- Gamitin ang awtomatikong hardware acceleration sa mga arkitekturang CPU, GPU, at NPU
- Ipatupad ang real-time inference na may mahusay na paggamit ng mga resource
- Magdisenyo ng mga scalable na AI application para sa iba't ibang kategorya ng Windows device

### Mga Kasanayan sa Pagbuo ng Application

**Cross-Platform na Pagbuo para sa Windows**
- Bumuo ng mga application na pinapagana ng AI gamit ang .NET MAUI para sa pangkalahatang pag-deploy sa Windows
- Isama ang mga kakayahan ng AI sa Win32, UWP, at Progressive Web Applications
- Magpatupad ng mga responsive na disenyo ng UI na umaangkop sa mga estado ng pagproseso ng AI
- Pamahalaan ang mga asynchronous na operasyon ng AI gamit ang angkop na mga pattern para sa karanasan ng user

**Pag-optimize ng Performance**
- Sukatin at i-optimize ang performance ng AI inference sa iba't ibang configuration ng hardware
- Magpatupad ng mahusay na pamamahala ng memory para sa malalaking language model
- Magdisenyo ng mga application na maayos na nag-aangkop ng kakayahan batay sa magagamit na hardware
- Gumamit ng mga diskarte sa caching para sa mga AI operation na madalas gamitin

**Kahandaan para sa Production**
- Magpatupad ng komprehensibong pangangasiwa ng error at mga mekanismo ng fallback
- Magdisenyo ng telemetry at monitoring para sa performance ng AI application
- Ilapat ang mga pinakamahuhusay na kasanayan sa seguridad para sa lokal na pag-iimbak at pagpapatakbo ng mga AI model
- Magplano ng mga diskarte sa pag-deploy para sa mga enterprise at consumer application

### Pag-unawa sa Negosyo at Estratehiya

**Arkitektura ng AI Application**
- Magdisenyo ng mga hybrid na arkitektura na nagbabalanse sa lokal at cloud AI processing
- Suriin ang mga kompromiso sa pagitan ng laki ng modelo, katumpakan, at bilis ng inference
- Magplano ng mga arkitektura ng daloy ng data na nangangalaga sa privacy habang nagbibigay-daan sa intelligence
- Magpatupad ng mga AI solution na matipid at lumalawak kasabay ng pangangailangan ng mga user

**Pagpoposisyon sa Merkado**
- Unawain ang mga mapagkumpitensyang bentahe ng mga AI application na likas sa Windows
- Tukuyin ang mga gamit kung saan nagbibigay ng mas mahusay na karanasan sa user ang AI sa device
- Bumuo ng mga diskarte sa pagpasok sa merkado para sa mga application ng Windows na pinahusay ng AI
- Iposisyon ang mga application upang mapakinabangan ang mga benepisyo ng ecosystem ng Windows

## Mga Sample ng Windows App SDK AI

Nagbibigay ang Windows App SDK ng komprehensibong mga sample na nagpapakita ng integrasyon ng AI sa iba't ibang framework at sitwasyon ng pag-deploy. Mahahalagang sanggunian ang mga sample na ito para maunawaan ang mga pattern sa pagbuo ng Windows AI.

### Mga Sample ng Windows AI Foundry

| Sample | Framework | Pokus | Mga Pangunahing Feature |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integrasyon ng Windows AI APIs | Kumpletong WinUI app na nagpapakita ng Windows AI APIs, pag-optimize para sa ARM64, at pag-deploy bilang package |

**Mga Pangunahing Teknolohiya:**
- Windows AI APIs
- WinUI 3 framework
- Pag-optimize ng platform para sa ARM64
- Pagiging tugma sa Copilot+ PC
- Pag-deploy ng app bilang package

**Mga Kinakailangan:**
- Inirerekomenda ang Windows 11 na may Copilot+ PC
- Visual Studio 2022
- Configuration ng ARM64 build
- Windows App SDK 1.8.1+

### Mga Sample ng Windows ML

#### Mga Sample ng C++

| Sample | Uri | Pokus | Mga Pangunahing Feature |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Console App | Pangunahing Windows ML | Pagtuklas ng EP, mga opsiyon sa command line, pag-compile ng modelo |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Console App | Pag-deploy ng Framework | Pinagsasaluhang runtime, mas maliit na footprint ng pag-deploy |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Console App | Sariling-laman na Pag-deploy | Nakabukod na pag-deploy, walang dependency sa runtime |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Paggamit ng Library | WindowsML sa pinagsasaluhang library, pamamahala ng memory |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demo | Tutorial sa ResNet | Pag-convert ng modelo, pag-compile ng EP, tutorial ng Build 2025 |

#### C# Mga Sample

**Mga Console Application**

| Sample | Uri | Pokus | Mga Pangunahing Feature |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Console App | Pangunahing Integrasyon ng C# Integrasyon | Paggamit ng pinagsasaluhang helper, interface ng command line |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demo | Tutorial sa ResNet | Pag-convert ng modelo, pag-compile ng EP, tutorial ng Build 2025 |

**Mga GUI Application**

| Sample | Framework | Pokus | Mga Pangunahing Feature |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Desktop GUI | Pag-uuri ng larawan gamit ang interface ng WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Tradisyonal na GUI | Pag-uuri ng larawan gamit ang Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Makabagong GUI | Pag-uuri ng larawan gamit ang interface ng WinUI 3 |

#### Mga Sample ng Python

| Sample | Wika | Pokus | Mga Pangunahing Feature |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Pag-uuri ng Larawan | Mga binding ng WinML para sa Python, pagproseso ng batch ng mga larawan |

### Mga Kinakailangan sa Sample

**Mga Kinakailangan sa System:**
- PC na may Windows 11 na nagpapatakbo ng bersiyong 24H2 (build 26100) o mas bago
- Visual Studio 2022 na may mga workload na C++ at .NET
- Windows App SDK 1.8.1 o mas bago
- Python 3.10-3.13 para sa mga sample ng Python sa mga x64 at ARM64 device

**Mga Tiyak na Kinakailangan para sa Windows AI Foundry:**
- Inirerekomenda ang Copilot+ PC para sa pinakamahusay na performance
- Configuration ng ARM64 build para sa mga sample ng Windows AI
- Kinakailangan ang pagkakakilanlan ng package (Hindi na sinusuportahan ang mga app na walang package)

### Karaniwang Daloy ng Paggawa sa mga Sample

Karamihan sa mga sample ng Windows ML ay sumusunod sa karaniwang pattern na ito:

1. **I-initialize ang Environment** - Gumawa ng ONNX Runtime environment
2. **Irehistro ang mga Execution Provider** - Tuklasin at irehistro ang mga magagamit na hardware accelerator (CPU, GPU, NPU)
3. **I-load ang Modelo** - I-load ang ONNX model at, kung nais, i-compile ito para sa target na hardware
4. **I-preprocess ang Input** - I-convert ang data ng larawan/sa format ng input ng modelo
5. **Patakbuhin ang Inference** - Isagawa ang modelo at kunin ang mga prediksiyon
6. **Iproseso ang mga Resulta** - Ilapat ang softmax at ipakita ang mga prediksiyong may pinakamataas na marka

### Mga File ng Modelong Ginagamit

| Modelo | Layunin | Kasama | Mga Tala |
|-------|---------|----------|-------|
| SqueezeNet | Magaan na pag-uuri ng larawan | ✅ Kasama | Paunang sinanay at handa nang gamitin |
| ResNet-50 | Pag-uuri ng larawan na may mataas na katumpakan | ❌ Nangangailangan ng conversion | Gamitin ang [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) para sa conversion |

### Suporta sa Hardware

Awtomatikong natutukoy at nagagamit ng lahat ng sample ang magagamit na hardware:
- **CPU** - Pangkalahatang suporta sa lahat ng Windows device
- **GPU** - Awtomatikong pagtuklas at pag-optimize para sa magagamit na graphics hardware
- **NPU** - Ginagamit ang Neural Processing Unit sa mga sinusuportahang device (Copilot+ PC)

## Mga Bahagi ng Platform na Windows AI Foundry

### 1. Windows AI APIs

Nagbibigay ang Windows AI APIs ng mga handa nang gamitin na kakayahan ng AI na pinapagana ng mga modelo sa device at na-optimize para sa kahusayan at performance sa mga Copilot+ PC device, nang kaunti lamang ang kailangang i-setup.

#### Mga Pangunahing Kategorya ng API

**Language Model na Phi Silica**
- Maliit ngunit makapangyarihang language model para sa pagbuo ng text at pangangatwiran
- Na-optimize para sa real-time inference na may kaunting konsumo ng kuryente
- Suporta sa custom na fine-tuning gamit ang mga teknik na LoRA
- Integrasyon sa semantikong paghahanap at pagkuha ng kaalaman ng Windows

**Mga API para sa Computer Vision**
- **Pagkilala sa Text (OCR)**: Kumuha ng text mula sa mga larawan nang may mataas na katumpakan
- **Super Resolution ng Larawan**: Palakihin ang resolusyon ng mga larawan gamit ang mga lokal na AI model
- **Pagse-segment ng Larawan**: Tukuyin at ihiwalay ang mga partikular na bagay sa mga larawan
- **Paglalarawan ng Larawan**: Bumuo ng detalyadong mga paglalarawan ng biswal na nilalaman sa anyong text
- **Pagbura ng Bagay**: Alisin sa mga larawan ang mga hindi gustong bagay gamit ang AI-powered na pagpipinta sa loob

**Mga Kakayahang Multimodal**
- **Integrasyon ng Vision at Language**: Pagsamahin ang pag-unawa sa text at larawan
- **Semantikong Paghahanap**: Paganahin ang mga query sa natural na wika sa nilalamang multimedia
- **Pagkuha ng Kaalaman**: Bumuo ng matatalinong karanasan sa paghahanap gamit ang lokal na data

### 2. Foundry Local

Nagbibigay ang Foundry Local sa mga developer ng mabilis na access sa mga handa nang gamitin na open-source language model sa Windows Silicon, na nagbibigay-daan sa pag-browse, pagsubok, pakikipag-ugnayan, at pag-deploy ng mga modelo sa mga lokal na application.

#### Mga Halimbawang Application ng Foundry Local

Ang [repositoryo ng Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) ay nagbibigay ng komprehensibong mga sample para sa iba't ibang programming language at framework, na nagpapakita ng iba't ibang pattern ng integrasyon at gamit.

| Sample | Wika/Framework | Pokus | Mga Pangunahing Feature |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Pagpapatupad ng RAG | Integrasyon sa Semantic Kernel, Qdrant vector store, JINA embeddings, pagpasok ng dokumento, streaming chat |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Desktop Chat App | Chat na cross-platform, pagpapalit sa pagitan ng lokal at/cloud na modelo, integrasyon ng OpenAI SDK, real-time streaming |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Pangunahing Integrasyon | Payak na paggamit ng SDK, pagsisimula ng modelo, pangunahing kakayahan sa chat |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Pangunahing Integrasyon | Paggamit ng Python SDK, streaming response, API na tugma sa OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Integrasyon sa System | Mababang antas na paggamit ng SDK, mga async operation, HTTP client na reqwest |

#### Mga Kategorya ng Sample ayon sa Gamit

**RAG (Retrieval-Augmented Generation)**
- **dotNET/rag**: Kumpletong pagpapatupad ng RAG gamit ang Semantic Kernel, Qdrant vector database, at JINA embeddings
- **Arkitektura**: Pagpasok ng dokumento → Paghahati ng text → Mga vector embedding → Paghahanap ng pagkakatulad → Mga tugong isinasaalang-alang ang konteksto
- **Mga Teknolohiya**: Microsoft.SemanticKernel, Qdrant.Client, mga BERT ONNX embedding, streaming na pagkumpleto ng chat

**Mga Desktop Application**
- **electron/foundry-chat**: Handa para sa production na chat application na may pagpapalit sa pagitan ng lokal at/cloud na modelo
- **Mga Feature**: Pumipili ng modelo, streaming response, pangangasiwa ng error, cross-platform na pag-deploy
- **Arkitektura**: Pangunahing proseso ng Electron, komunikasyon sa IPC, mga ligtas na preload script

**Mga Halimbawa ng Integrasyon ng SDK**
- **JavaScript (Node.js)**: Pangunahing pakikipag-ugnayan sa modelo at mga streaming response
- **Python**: Paggamit ng API na tugma sa OpenAI na may asynchronous na streaming
- **Rust**: Mababang antas na integrasyon sa reqwest at tokio para sa mga async operation

#### Mga Kinakailangan para sa mga Sample ng Foundry Local

**Mga Kinakailangan sa System:**
- Windows 11 na may naka-install na Foundry Local
- Node.js v16+ para sa JavaScript/mga sample ng Electron
- .NET 8.0+ para sa C# mga sample
- Python 3.10+ para sa mga sample ng Python
- Rust 1.70+ para sa mga sample ng Rust

**Pag-install:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Pag-setup na Partikular sa Sample

**dotNET RAG Sample:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Electron Chat Sample:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Mga Sample ng Rust:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Mga Pangunahing Tampok

**Katalogo ng mga Modelo**
- Komprehensibong koleksiyon ng mga open-source na modelong paunang na-optimize
- Mga modelong na-optimize para sa mga CPU, GPU, at NPU para sa agarang pag-deploy
- Suporta para sa mga sikat na pamilya ng modelo kabilang ang Llama, Mistral, Phi, at mga modelong espesyalisado sa partikular na domain

**Integrasyon ng CLI**
- Interface ng command line para sa pamamahala at pag-deploy ng mga modelo
- Mga awtomatikong daloy ng trabaho sa pag-optimize at quantization
- Integrasyon sa mga sikat na kapaligiran sa pag-develop at/mga pipeline ng CI/CD

**Lokal na Pag-deploy**
- Ganap na operasyon offline nang walang mga dependency sa cloud
- Suporta para sa mga custom na format at configuration ng modelo
- Mahusay na paghahatid ng modelo na may awtomatikong pag-optimize ng hardware

### 3. Windows ML

Nagsisilbi ang Windows ML bilang pangunahing AI platform at pinagsamang inferencing runtime sa Windows, na nagbibigay-daan sa mga developer na mahusay na mag-deploy ng mga custom na modelo sa malawak na ecosystem ng Windows hardware.

#### Mga Benepisyo ng Arkitektura

**Pangkalahatang Suporta sa Hardware**
- Awtomatikong pag-optimize para sa mga chip ng AMD, Intel, NVIDIA, at Qualcomm
- Suporta para sa pagpapatakbo sa CPU, GPU, at NPU na may tuluy-tuloy na pagpapalit
- Abstraksiyon ng hardware na nag-aalis sa pangangailangan para sa pag-optimize na partikular sa platform

**Kakayahang Pumili ng Modelo**
- Suporta para sa format ng modelo ng ONNX na may awtomatikong conversion mula sa mga sikat na framework
- Pag-deploy ng custom na modelo na may performance na angkop sa produksyon
- Integrasyon sa mga kasalukuyang arkitektura ng Windows application

**Integrasyon sa Enterprise**
- Tugma sa mga framework ng seguridad at pagsunod sa regulasyon ng Windows
- Suporta para sa mga tool sa pag-deploy at pamamahala ng enterprise
- Integrasyon sa mga sistema ng pamamahala at pagsubaybay sa mga Windows device

## Daloy ng Trabaho sa Pag-develop

### Yugto 1: Pag-setup ng Kapaligiran at Pag-configure ng mga Tool

**Paghahanda ng Kapaligiran sa Pag-develop**
1. I-install ang Visual Studio 2022 kasama ang mga workload para sa C++ at .NET
2. I-install ang Windows App SDK 1.8.1 o mas bago
3. I-configure ang mga tool ng Windows AI Foundry CLI
4. I-setup ang extension ng AI Toolkit para sa Visual Studio Code
5. I-setup ang mga tool sa pag-profile at pagsubaybay ng performance
6. Tiyaking naka-configure ang ARM64 build para sa pag-optimize sa Copilot+ PC

**Pag-setup ng Sample Repository**
1. I-clone ang [Windows App SDK Samples repository](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Pumunta sa `Samples/WindowsAIFoundry/cs-winui` para sa mga halimbawa ng Windows AI API
3. Pumunta sa `Samples/WindowsML` para sa komprehensibong mga halimbawa ng Windows ML
4. Suriin ang [mga kinakailangan sa build](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) para sa iyong mga target na platform

**Paggalugad sa AI Dev Gallery**
- Galugarin ang mga sample application at reference implementation
- Subukan ang mga Windows AI API gamit ang mga interaktibong demonstrasyon
- Suriin ang source code para sa pinakamahuhusay na kasanayan at pattern
- Tukuyin ang mga nauugnay na sample para sa partikular mong gamit

### Yugto 2: Pagpili at Integrasyon ng Modelo

**Pagsusuri ng mga Kinakailangan**
- Tukuyin ang mga kinakailangang function para sa mga kakayahan ng AI
- Itakda ang mga limitasyon sa performance at mga target sa pag-optimize
- Suriin ang mga kinakailangan sa privacy at seguridad
- Planuhin ang arkitektura ng pag-deploy at mga estratehiya sa pag-scale

**Pagsusuri ng Modelo**
- Gamitin ang Foundry Local upang subukan ang mga open-source na modelo para sa iyong gamit
- I-benchmark ang mga Windows AI API batay sa mga kinakailangan ng custom na modelo
- Suriin ang mga kompromiso sa pagitan ng laki ng modelo, katumpakan, at bilis ng inference
- Gumawa ng prototype ng mga paraan ng integrasyon gamit ang mga napiling modelo

### Yugto 3: Pag-develop ng Application

**Pangunahing Integrasyon**
- Ipatupad ang integrasyon ng Windows AI API na may wastong pangangasiwa ng error
- Magdisenyo ng mga user interface na angkop sa mga daloy ng pagproseso ng AI
- Ipatupad ang mga estratehiya sa caching at pag-optimize para sa inference ng modelo
- Magdagdag ng telemetry at pagsubaybay sa performance ng mga operasyon ng AI

**Pagsubok at Pagpapatunay**
- Subukan ang mga application sa iba't ibang configuration ng Windows hardware
- Patunayan ang mga sukatan ng performance sa iba't ibang kondisyon ng load
- Ipatupad ang awtomatikong pagsubok para matiyak ang pagiging maaasahan ng mga function ng AI
- Magsagawa ng pagsubok sa karanasan ng user para sa mga pinahusay na feature gamit ang AI

### Yugto 4: Pag-optimize at Pag-deploy

**Pag-optimize ng Performance**
- I-profile ang performance ng application sa mga target na configuration ng hardware
- I-optimize ang paggamit ng memory at mga estratehiya sa pag-load ng modelo
- Magpatupad ng adaptive na gawi batay sa mga kakayahan ng magagamit na hardware
- Iangkop ang karanasan ng user sa iba't ibang sitwasyon ng performance

**Pag-deploy sa Produksyon**
- I-package ang mga application kasama ang mga wastong dependency ng modelo ng AI
- Magpatupad ng mga mekanismo ng pag-update para sa mga modelo at lohika ng application
- I-configure ang pagsubaybay at analytics para sa mga kapaligiran sa produksyon
- Planuhin ang mga estratehiya sa pagpapalabas para sa mga pag-deploy sa enterprise at consumer

## Mga Praktikal na Halimbawa ng Implementasyon

### Halimbawa 1: Application para sa Matalinong Pagproseso ng Dokumento

Bumuo ng Windows application na nagpoproseso ng mga dokumento gamit ang maraming kakayahan ng AI:

**Mga Teknolohiyang Ginamit:**
- Phi Silica para sa pagbubuod ng dokumento at pagsagot sa mga tanong
- Mga OCR API para sa pagkuha ng teksto mula sa mga na-scan na dokumento
- Mga API sa Paglalarawan ng Larawan para sa pagsusuri ng mga tsart at diagram
- Mga custom na ONNX model para sa pag-uuri ng dokumento

**Paraan ng Implementasyon:**
- Magdisenyo ng modular na arkitektura na may mga AI component na maaaring isaksak
- Magpatupad ng asynchronous na pagproseso para sa malalaking batch ng dokumento
- Magdagdag ng mga tagapagpahiwatig ng progreso at suporta sa pagkansela para sa matagal na operasyon
- Magsama ng kakayahang gumana offline para sa pagproseso ng sensitibong dokumento

### Halimbawa 2: Sistema ng Pamamahala ng Imbentaryo sa Tingiang Kalakalan

Gumawa ng sistemang pang-imbentaryong pinapagana ng AI para sa mga retail application:

**Mga Teknolohiyang Ginamit:**
- Image Segmentation para sa pagtukoy ng produkto
- Mga custom na vision model para sa pag-uuri ng brand at kategorya
- Pag-deploy ng mga espesyalisadong language model para sa retail gamit ang Foundry Local
- Integrasyon sa mga kasalukuyang sistema ng POS at imbentaryo

**Paraan ng Implementasyon:**
- Bumuo ng integrasyon ng kamera para sa real-time na pag-scan ng produkto
- Magpatupad ng pagkilala sa barcode at biswal na produkto
- Magdagdag ng mga tanong sa imbentaryo sa natural na wika gamit ang mga lokal na language model
- Magdisenyo ng nasusukat na arkitektura para sa pag-deploy sa maraming tindahan

### Halimbawa 3: Katulong sa Dokumentasyong Pangkalusugan

Bumuo ng tool sa dokumentasyong pangkalusugan na nangangalaga sa privacy:

**Mga Teknolohiyang Ginamit:**
- Phi Silica para sa pagbuo ng mga medikal na tala at suporta sa klinikal na pagpapasya
- OCR para sa pag-digitize ng sulat-kamay na mga rekord medikal
- Mga custom na medical language model na dine-deploy gamit ang Windows ML
- Lokal na vector storage para sa pagkuha ng kaalamang medikal

**Paraan ng Implementasyon:**
- Tiyakin ang ganap na operasyon offline upang mapangalagaan ang privacy ng pasyente
- Magpatupad ng pagpapatunay at mungkahi para sa mga terminong medikal
- Magdagdag ng audit logging para sa pagsunod sa regulasyon
- Magdisenyo ng integrasyon sa mga kasalukuyang sistema ng Electronic Health Record

## Mga Estratehiya sa Pag-optimize ng Performance

### Pag-develop na Isinasaalang-alang ang Hardware

**Pag-optimize ng NPU**
- Magdisenyo ng mga application upang mapakinabangan ang mga kakayahan ng NPU sa mga Copilot+ PC
- Magpatupad ng maayos na fallback sa GPU/at CPU sa mga device na walang NPU
- I-optimize ang mga format ng modelo para sa pagpapabilis na partikular sa NPU
- Subaybayan ang paggamit ng NPU at mga katangiang thermal

**Pamamahala ng Memory**
- Magpatupad ng mahusay na mga estratehiya sa pag-load at pag-cache ng modelo
- Gumamit ng memory mapping para sa malalaking modelo upang paikliin ang oras ng pagsisimula
- Magdisenyo ng mga application na matipid sa memory para sa mga device na limitado ang resource
- Magpatupad ng model quantization para sa pag-optimize ng memory

**Episyensiya ng Baterya**
- I-optimize ang mga operasyon ng AI upang mabawasan ang konsumo ng kuryente
- Magpatupad ng adaptive na pagproseso batay sa katayuan ng baterya
- Magdisenyo ng mahusay na pagproseso sa background para sa tuluy-tuloy na mga operasyon ng AI
- Gumamit ng mga tool sa pag-profile ng kuryente upang i-optimize ang paggamit ng enerhiya

### Mga Pagsasaalang-alang sa Scalability

**Multi-Threading**
- Magdisenyo ng mga operasyong AI na ligtas sa thread para sa sabayang pagproseso
- Magpatupad ng mahusay na pamamahagi ng gawain sa mga magagamit na core
- Gumamit ng mga pattern na async/await para sa mga operasyong AI na hindi humaharang
- Planuhin ang pag-optimize ng thread pool para sa iba't ibang configuration ng hardware

**Mga Estratehiya sa Caching**
- Magpatupad ng matalinong caching para sa mga operasyong AI na madalas gamitin
- Magdisenyo ng mga estratehiya sa pagpapawalang-bisa ng cache kapag ina-update ang mga modelo
- Gumamit ng persistent caching para sa mga magastos na operasyon sa paunang pagproseso
- Magpatupad ng distributed caching para sa mga sitwasyong maraming user

## Pinakamahuhusay na Kasanayan sa Seguridad at Privacy

### Proteksiyon ng Data

**Lokal na Pagproseso**
- Tiyaking hindi kailanman umaalis sa lokal na device ang sensitibong data
- Magpatupad ng ligtas na storage para sa mga modelo ng AI at pansamantalang data
- Gamitin ang mga feature ng seguridad ng Windows para i-sandbox ang application
- Maglapat ng encryption sa mga nakaimbak na modelo at resulta ng intermediate na pagproseso

**Seguridad ng Modelo**
- Patunayan ang integridad ng modelo bago ito i-load at patakbuhin
- Magpatupad ng mga ligtas na mekanismo sa pag-update ng modelo
- Gumamit ng mga pirmadong modelo upang maiwasan ang pakikialam
- Maglapat ng mga kontrol sa pag-access para sa mga file at configuration ng modelo

### Mga Pagsasaalang-alang sa Pagsunod

**Pagsunod sa mga Regulasyon**
- Magdisenyo ng mga application upang matugunan ang GDPR, HIPAA, at iba pang kinakailangan sa regulasyon
- Magpatupad ng audit logging para sa mga proseso ng pagpapasya ng AI
- Magbigay ng mga feature na nagpapaliwanag sa mga resultang binuo ng AI
- Bigyan ang user ng kontrol sa pagproseso ng data ng AI

**Seguridad ng Enterprise**
- Isama sa mga patakaran sa seguridad ng Windows enterprise
- Suportahan ang pinamamahalaang pag-deploy sa pamamagitan ng mga tool sa pamamahala ng enterprise
- Magpatupad ng mga kontrol sa pag-access batay sa tungkulin para sa mga feature ng AI
- Magbigay ng mga kontrol na pang-administratibo para sa mga function ng AI

## Pag-troubleshoot at Pag-debug

### Mga Karaniwang Hamon sa Pag-develop

**Mga Isyu sa Configuration ng Build**
- Tiyaking naka-configure ang platform na ARM64 para sa mga sample ng Windows AI API
- Tiyakin ang pagiging tugma ng bersyon ng Windows App SDK (Kinakailangan ang 1.8.1+)
- Tiyaking maayos ang pagkaka-configure ng identity ng package (kinakailangan para sa mga Windows AI API)
- Tiyaking sinusuportahan ng mga build tool ang bersyon ng target na framework

**Mga Isyu sa Pag-load ng Modelo**
- Tiyakin ang pagiging tugma ng ONNX model sa Windows ML
- Suriin ang integridad ng file ng modelo at mga kinakailangan sa format
- Tiyakin ang mga kinakailangan sa kakayahan ng hardware para sa mga partikular na modelo
- I-debug ang mga isyu sa paglalaan ng memory habang naglo-load ng modelo
- Tiyaking nakarehistro ang execution provider para sa hardware acceleration

**Mga Pagsasaalang-alang sa Deployment Mode**
- **Self-Contained Mode**: Ganap na sinusuportahan ngunit mas malaki ang laki ng deployment
- **Framework-Dependent Mode**: Mas maliit ang footprint ngunit nangangailangan ng shared runtime
- **Mga Application na Walang Package**: Hindi na sinusuportahan para sa mga Windows AI API
- Gamitin ang `dotnet run -p:Platform=ARM64 -p:SelfContained=true` para sa self-contained na pag-deploy ng ARM64

**Mga Problema sa Performance**
- I-profile ang performance ng application sa iba't ibang configuration ng hardware
- Tukuyin ang mga bottleneck sa mga pipeline ng pagproseso ng AI
- I-optimize ang mga operasyon ng paunang pagproseso at kasunod na pagproseso ng data
- Magpatupad ng pagsubaybay at mga alerto sa performance

**Mga Kahirapan sa Integrasyon**
- I-debug ang mga isyu sa integrasyon ng API gamit ang wastong pangangasiwa ng error
- Tiyakin ang mga format ng input data at mga kinakailangan sa paunang pagproseso
- Masusing subukan ang mga edge case at kondisyon ng error
- Magpatupad ng komprehensibong logging upang i-debug ang mga isyu sa produksyon

### Mga Tool at Teknik sa Pag-debug

**Integrasyon sa Visual Studio**
- Gamitin ang AI Toolkit debugger para suriin ang pagpapatakbo ng modelo
- Magpatupad ng pag-profile ng performance para sa mga operasyon ng AI
- I-debug ang mga asynchronous na operasyon ng AI gamit ang wastong pangangasiwa ng exception
- Gumamit ng mga tool sa pag-profile ng memory para sa pag-optimize

**Mga Tool ng Windows AI Foundry**
- Gamitin ang Foundry Local CLI para sa pagsubok at pagpapatunay ng modelo
- Gamitin ang mga tool sa pagsubok ng Windows AI API upang beripikahin ang integrasyon
- Magpatupad ng custom na logging para sa pagsubaybay sa mga operasyon ng AI
- Gumawa ng awtomatikong pagsubok upang matiyak ang pagiging maaasahan ng mga function ng AI

## Paghahanda sa Hinaharap ng Iyong mga Application

### Mga Umuusbong na Teknolohiya

**Hardware ng Susunod na Henerasyon**
- Magdisenyo ng mga application upang mapakinabangan ang mga kakayahan ng NPU sa hinaharap
- Magplano para sa paglaki ng mga modelo at pagtaas ng pagiging komplikado ng mga ito
- Magpatupad ng mga adaptive na arkitektura para sa umuunlad na hardware
- Isaalang-alang ang mga algorithm na handa para sa quantum upang matiyak ang pagiging tugma sa hinaharap

**Mga Advanced na Kakayahan ng AI**
- Maghanda para sa integrasyon ng multimodal AI sa mas maraming uri ng data
- Magplano para sa real-time na kolaboratibong AI sa maraming device
- Magdisenyo para sa mga kakayahan ng federated learning
- Isaalang-alang ang mga arkitekturang hybrid na edge-cloud intelligence

### Patuloy na Pagkatuto at Pag-angkop

**Mga Update ng Modelo**
- Magpatupad ng tuluy-tuloy na mga mekanismo sa pag-update ng modelo
- Magdisenyo ng mga application na umaangkop sa mga pinahusay na kakayahan ng modelo
- Magplano para sa backward compatibility sa mga kasalukuyang modelo
- Magpatupad ng A/B testing para sa pagsusuri ng performance ng modelo

**Pagbabago ng mga Feature**
- Magdisenyo ng mga modular na arkitektura na kayang tumanggap ng mga bagong kakayahan ng AI
- Planuhin ang integrasyon ng mga umuusbong na Windows AI API
- Magpatupad ng mga feature flag para sa unti-unting pagpapalabas ng mga kakayahan
- Magdisenyo ng mga user interface na umaangkop sa mga pinahusay na feature ng AI

## Konklusyon

Pinagsasama ng pag-develop ng Windows Edge AI ang makapangyarihang mga kakayahan ng AI at ang matatag, ligtas, at nasusukat na Windows platform. Sa pamamagitan ng paghusay sa ecosystem ng Windows AI Foundry, makakagawa ang mga developer ng matatalinong application na nagbibigay ng pambihirang karanasan sa user habang pinananatili ang pinakamataas na pamantayan sa privacy, seguridad, at performance.

Nagbibigay ang kombinasyon ng mga Windows AI API, Foundry Local, at Windows ML ng natatanging pundasyon para sa pagbuo ng susunod na henerasyon ng mga matatalinong Windows application. Habang patuloy na umuunlad ang AI, tinitiyak ng Windows platform na makakasabay ang iyong mga application sa mga umuusbong na teknolohiya habang nananatiling tugma at mahusay sa magkakaibang ecosystem ng Windows hardware.

Bumubuo ka man ng mga consumer application, solusyon para sa enterprise, o espesyalisadong tool para sa industriya, binibigyang-kakayahan ka ng pag-develop ng Windows Edge AI na lumikha ng matatalino, madaling tumugon, at malalim na pinagsamang karanasan na lubos na nakikinabang sa mga modernong Windows device.

## Karagdagang Mga Mapagkukunan

### Dokumentasyon at Pag-aaral
- [Dokumentasyon ng Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Sanggunian ng mga Windows AI API](https://learn.microsoft.com/windows/ai/apis/)
- [Magsimula sa pagbuo ng app gamit ang mga Windows AI API](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Pagsisimula sa Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Pangkalahatang-ideya ng Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Mga Kinakailangan sa System ng Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Pag-setup ng Kapaligiran sa Pag-develop ng Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Mga Sample Repository at Code
- [Windows App SDK Samples - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Mga Halimbawa ng ONNX Runtime Inference](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK Samples Repository](https://github.com/microsoft/WindowsAppSDK-Samples)

### Mga Tool sa Pag-develop
- [AI Toolkit para sa Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Mga Sample ng Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Mga Tool sa Conversion ng Modelo](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Teknikal na Suporta
- [Dokumentasyon ng Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Dokumentasyon ng ONNX Runtime](https://onnxruntime.ai/docs/)
- [Dokumentasyon ng Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Mag-ulat ng mga Isyu - Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Komunidad at Suporta
- [Komunidad ng mga Developer ng Windows](https://developer.microsoft.com/en-us/windows/)
- [Blog ng Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Pagsasanay sa AI sa Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Dinisenyo ang gabay na ito upang umunlad kasabay ng mabilis na pagsulong ng ecosystem ng Windows AI. Tinitiyak ng mga regular na update ang pagsunod sa pinakabagong mga kakayahan ng platform at pinakamahuhusay na kasanayan sa pag-develop.*

[08. Praktikal na Paggamit ng Microsoft Foundry Local - Kumpletong Toolkit para sa Developer](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->