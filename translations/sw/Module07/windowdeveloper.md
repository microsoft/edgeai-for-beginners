# Mwongozo wa Uendelezaji wa Edge AI kwenye Windows

## Utangulizi

Karibu kwenye Uendelezaji wa Edge AI kwenye Windows—mwongozo wako wa kina wa kujenga programu mahiri zinazotumia nguvu za AI inayotekelezwa kwenye kifaa kupitia jukwaa la Microsoft's Windows AI Foundry. Mwongozo huu umeundwa mahususi kwa ajili ya wasanidi wa Windows wanaotaka kujumuisha uwezo wa kisasa wa Edge AI kwenye programu zao huku wakitumia kikamilifu uharakishaji wa maunzi ya Windows.

### Faida za Windows AI

Windows AI Foundry ni jukwaa jumuishi, linalotegemeka na salama linalosaidia mzunguko mzima wa uendelezaji wa AI—kuanzia kuchagua na kurekebisha modeli hadi kuiboresha na kuisambaza kwenye usanifu wa CPU, GPU, NPU na wingu mseto. Jukwaa hili huwezesha uendelezaji wa AI kwa kutoa:

- **Ufichaji wa Maunzi**: Usambazaji rahisi kwenye silikoni za AMD, Intel, NVIDIA na Qualcomm
- **Akili ya Kwenye Kifaa**: AI inayolinda faragha na kuendeshwa kabisa kwenye maunzi ya ndani
- **Utendaji Ulioboreshwa**: Modeli zilizoboreshwa mapema kwa usanidi wa maunzi ya Windows
- **Tayari kwa Biashara**: Vipengele vya usalama na uzingatiaji vya kiwango cha uzalishaji

### Windows ML 
Windows Machine Learning (ML) huwezesha wasanidi wa C#, C++, na Python kuendesha modeli za ONNX AI kwenye Kompyuta za Windows kupitia ONNX Runtime, huku usimamizi wa watoa utekelezaji ukifanyika kiotomatiki kwa maunzi tofauti (CPU, GPU, NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) inaweza kutumiwa pamoja na modeli kutoka PyTorch, Tensorflow/Keras, TFLite, scikit-learn, na mifumo mingine.


![WindowsML Mchoro unaoonyesha modeli ya ONNX ikipitia Windows ML na kisha kufikia NPU, GPU na CPU.l](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML hutoa nakala ya pamoja ya ONNX Runtime katika Windows nzima, pamoja na uwezo wa kupakua watoa utekelezaji kwa nguvu (EP).

### Kwa nini Windows kwa Edge AI?

**Usaidizi wa Jumla wa Maunzi**
Windows ML hutoa uboreshaji wa maunzi kiotomatiki katika mfumo mzima wa Windows, na kuhakikisha programu zako za AI zinafanya kazi vizuri bila kujali usanifu wa silikoni ulio chini yake.

**Mazingira Jumuishi ya Uendeshaji wa AI**
Injini ya uelekezaji ya Windows ML iliyojengewa ndani huondoa hitaji la usanidi changamano, na kuwawezesha wasanidi kuzingatia mantiki ya programu badala ya masuala ya miundombinu.

**Uboreshaji kwa Copilot+ PC**
API zilizoundwa mahsusi kwa vifaa vya Windows vya kizazi kijacho vyenye Vitengo maalumu vya Uchakataji wa Neva (NPU) vinavyotoa utendaji wa kipekee kwa kila wati.

**Mfumo wa Ikolojia wa Wasanidi**
Zana nyingi zikiwemo ujumuishaji wa Visual Studio, nyaraka za kina na programu za mfano zinazoharakisha mizunguko ya uendelezaji.

## Malengo ya Kujifunza

Kwa kukamilisha mwongozo huu wa uendelezaji wa Edge AI kwenye Windows, utapata ujuzi muhimu wa kujenga programu za AI zilizo tayari kwa uzalishaji kwenye jukwaa la Windows.

### Uwezo Mkuu wa Kiufundi

**Uelewa wa Windows AI Foundry**
- Elewa usanifu na vipengele vya jukwaa la Windows AI Foundry
- Pitia mzunguko mzima wa uendelezaji wa AI katika mfumo wa ikolojia wa Windows
- Tekeleza mbinu bora za usalama kwa programu za AI za kwenye kifaa
- Boresha programu kwa usanidi tofauti wa maunzi ya Windows

**Utaalamu wa Ujumuishaji wa API**
- Bobea katika API za Windows AI kwa programu za maandishi, maono na za aina nyingi
- Tekeleza ujumuishaji wa modeli ya lugha ya Phi Silica kwa uzalishaji wa maandishi na hoja
- Sambaza uwezo wa kuona kwa kompyuta kwa kutumia API zilizojengewa ndani za uchakataji wa picha
- Geuza modeli zilizofunzwa mapema ukitumia LoRA (Urekebishaji wa Kiwango cha Chini) mbinu

**Utekelezaji wa Foundry Local**
- Vinjari, tathmini na sambaza modeli za lugha za chanzo huria ukitumia CLI ya Foundry Local
- Elewa uboreshaji na ukwantishaji wa modeli kwa ajili ya usambazaji wa ndani
- Tekeleza uwezo wa AI wa nje ya mtandao unaofanya kazi bila muunganisho wa intaneti
- Simamia mizunguko ya maisha ya modeli na masasisho katika mazingira ya uzalishaji

**Usambazaji wa Windows ML**
- Leta modeli maalumu za ONNX kwenye programu za Windows ukitumia Windows ML
- Tumia uharakishaji wa maunzi kiotomatiki kwenye usanifu wa CPU, GPU na NPU
- Tekeleza uelekezaji wa wakati halisi kwa matumizi bora ya rasilimali
- Sanifu programu za AI zinazoweza kupanuka kwa aina mbalimbali za vifaa vya Windows

### Ujuzi wa Uendelezaji wa Programu

**Uendelezaji wa Windows wa Mfumo Mtambuka**
- Jenga programu zinazotumia AI kwa kutumia .NET MAUI ili zisambazwe kote kwenye Windows
- Jumuisha uwezo wa AI kwenye programu za Win32, UWP na Progressive Web
- Tekeleza miundo ya UI inayojibadilisha kulingana na hali za uchakataji wa AI
- Shughulikia shughuli za AI zisizolingana kwa kutumia mifumo inayofaa ya matumizi ya mtumiaji

**Uboreshaji wa Utendaji**
- Pima na uboreshe utendaji wa uelekezaji wa AI kwenye usanidi tofauti wa maunzi
- Tekeleza usimamizi bora wa kumbukumbu kwa modeli kubwa za lugha
- Sanifu programu zinazoweza kupunguza utendaji vizuri kulingana na uwezo wa maunzi uliopo
- Tumia mikakati ya akiba kwa shughuli za AI zinazotumiwa mara kwa mara

**Utayari wa Uzalishaji**
- Tekeleza ushughulikiaji kamili wa hitilafu na mbinu za kurudia
- Sanifu telemetry na ufuatiliaji wa utendaji wa programu za AI
- Tumia mbinu bora za usalama kwa hifadhi na utekelezaji wa modeli za AI za ndani
- Panga mikakati ya usambazaji kwa programu za biashara na za watumiaji

### Uelewa wa Biashara na Mkakati

**Usanifu wa Programu za AI**
- Sanifu usanifu mseto unaoboresha uchakataji wa AI wa ndani na wa wingu
- Tathmini maelewano kati ya ukubwa wa modeli, usahihi na kasi ya uelekezaji
- Panga usanifu wa mtiririko wa data unaodumisha faragha huku ukiwezesha akili
- Tekeleza suluhisho za AI zenye gharama nafuu zinazopanuka kulingana na mahitaji ya watumiaji

**Nafasi Sokoni**
- Elewa faida za ushindani za programu za AI asilia za Windows
- Tambua matumizi ambapo AI ya kwenye kifaa hutoa matumizi bora zaidi kwa mtumiaji
- Tengeneza mikakati ya kupeleka sokoni programu za Windows zilizoboreshwa kwa AI
- Weka programu katika nafasi inayotumia faida za mfumo wa ikolojia wa Windows

## Sampuli za AI za Windows App SDK

Windows App SDK hutoa sampuli za kina zinazoonyesha ujumuishaji wa AI katika mifumo na hali mbalimbali za usambazaji. Sampuli hizi ni marejeleo muhimu ya kuelewa mifumo ya uendelezaji wa Windows AI.

### Sampuli za Windows AI Foundry

| Sampuli | Mfumo | Eneo Kuu | Vipengele Muhimu |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Ujumuishaji wa API za Windows AI | Programu kamili ya WinUI inayoonyesha API za Windows AI, uboreshaji wa ARM64 na usambazaji wa kifurushi |

**Teknolojia Muhimu:**
- API za Windows AI
- Mfumo wa WinUI 3
- Uboreshaji wa jukwaa la ARM64
- Uoanifu na Copilot+ PC
- Usambazaji wa programu zilizofungashwa

**Mahitaji ya Awali:**
- Windows 11, inapendekezwa Copilot+ PC
- Visual Studio 2022
- Usanidi wa ujenzi wa ARM64
- Windows App SDK 1.8.1+

### Sampuli za Windows ML

#### Sampuli za C++

| Sampuli | Aina | Eneo Kuu | Vipengele Muhimu |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Programu ya Dashibodi | Misingi ya Windows ML | Ugunduzi wa EP, chaguo za mstari wa amri, ukusanyaji wa modeli |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Programu ya Dashibodi | Usambazaji wa Mfumo | Mazingira ya uendeshaji ya pamoja, alama ndogo ya usambazaji |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Programu ya Dashibodi | Usambazaji Unaojitosheleza | Usambazaji wa pekee, bila vitegemezi vya mazingira ya uendeshaji |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Matumizi ya Maktaba | WindowsML katika maktaba ya pamoja, usimamizi wa kumbukumbu |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Onyesho | Mafunzo ya ResNet | Ugeuzaji wa modeli, ukusanyaji wa EP, mafunzo ya Build 2025 |

#### C# Sampuli

**Programu za Dashibodi**

| Sampuli | Aina | Eneo Kuu | Vipengele Muhimu |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Programu ya Dashibodi | Misingi ya C# Ujumuishaji | Matumizi ya kisaidizi cha pamoja, kiolesura cha mstari wa amri |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Onyesho | Mafunzo ya ResNet | Ugeuzaji wa modeli, ukusanyaji wa EP, mafunzo ya Build 2025 |

**Programu za GUI**

| Sampuli | Mfumo | Eneo Kuu | Vipengele Muhimu |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | GUI ya Kompyuta ya Mezani | Uainishaji wa picha kupitia kiolesura cha WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | GUI ya Kawaida | Uainishaji wa picha kupitia Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | GUI ya Kisasa | Uainishaji wa picha kupitia kiolesura cha WinUI 3 |

#### Sampuli za Python

| Sampuli | Lugha | Eneo Kuu | Vipengele Muhimu |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Uainishaji wa Picha | Vifungamanishi vya WinML vya Python, uchakataji wa picha kwa makundi |

### Mahitaji ya Awali ya Sampuli

**Mahitaji ya Mfumo:**
- Kompyuta ya Windows 11 yenye toleo la 24H2 (build 26100) au toleo jipya zaidi
- Visual Studio 2022 yenye vipengele vya C++ na .NET
- Windows App SDK 1.8.1 au toleo jipya zaidi
- Python 3.10-3.13 kwa sampuli za Python kwenye vifaa vya x64 na ARM64

**Mahitaji Maalumu ya Windows AI Foundry:**
- Inapendekezwa Copilot+ PC kwa utendaji bora
- Usanidi wa ujenzi wa ARM64 kwa sampuli za Windows AI
- Utambulisho wa kifurushi unahitajika (programu zisizofungashwa hazitumiki tena)

### Mtiririko wa Kawaida wa Sampuli

Sampuli nyingi za Windows ML hufuata utaratibu huu wa kawaida:

1. **Anzisha Mazingira** - Unda mazingira ya ONNX Runtime
2. **Sajili Watoa Utekelezaji** - Gundua na usajili vichapuzi vya maunzi vinavyopatikana (CPU, GPU, NPU)
3. **Pakia Modeli** - Pakia modeli ya ONNX, ikiwezekana ikusanye kwa maunzi lengwa
4. **Chakata Ingizo Mapema** - Geuza picha/data kuwa umbizo la ingizo la modeli
5. **Tekeleza Uelekezaji** - Endesha modeli na upate utabiri
6. **Chakata Matokeo** - Tumia softmax na uonyeshe utabiri bora zaidi

### Faili za Modeli Zinazotumika

| Modeli | Madhumuni | Imejumuishwa | Maelezo |
|-------|---------|----------|-------|
| SqueezeNet | Uainishaji mwepesi wa picha | ✅ Imejumuishwa | Imefunzwa mapema, iko tayari kutumika |
| ResNet-50 | Uainishaji wa picha wenye usahihi wa juu | ❌ Inahitaji ugeuzaji | Tumia [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) kwa ajili ya ugeuzaji |

### Usaidizi wa Maunzi

Sampuli zote hutambua na kutumia kiotomatiki maunzi yanayopatikana:
- **CPU** - Usaidizi wa jumla kwenye vifaa vyote vya Windows
- **GPU** - Utambuzi na uboreshaji wa kiotomatiki kwa maunzi ya michoro yanayopatikana
- **NPU** - Hutumia Vitengo vya Uchakataji wa Neva kwenye vifaa vinavyotumika (Copilot+ PC)

## Vipengele vya Jukwaa la Windows AI Foundry

### 1. API za Windows AI

API za Windows AI hutoa uwezo wa AI ulio tayari kutumika unaotumia modeli za kwenye kifaa, zilizoboreshwa kwa ufanisi na utendaji kwenye vifaa vya Copilot+ PC na zinazohitaji usanidi mdogo.

#### Aina Kuu za API

**Modeli ya Lugha ya Phi Silica**
- Modeli ndogo lakini yenye nguvu ya lugha kwa uzalishaji wa maandishi na hoja
- Imeboreshwa kwa uelekezaji wa wakati halisi kwa matumizi madogo ya nishati
- Usaidizi wa urekebishaji maalumu kwa kutumia mbinu za LoRA
- Ujumuishaji na utafutaji wa kisemantiki na upatikanaji wa maarifa wa Windows

**API za Maono ya Kompyuta**
- **Utambuzi wa Maandishi (OCR)**: Toa maandishi kutoka kwenye picha kwa usahihi wa juu
- **Ubora wa Juu wa Picha**: Ongeza ukubwa wa picha kwa kutumia modeli za AI za ndani
- **Ugawaji wa Picha**: Tambua na tenganisha vitu mahususi kwenye picha
- **Maelezo ya Picha**: Tengeneza maelezo ya kina ya maandishi kuhusu maudhui ya picha
- **Futa Kitu**: Ondoa vitu visivyotakikana kwenye picha kwa uchoraji upya unaotumia AI

**Uwezo wa Aina Nyingi**
- **Ujumuishaji wa Maono na Lugha**: Unganisha uelewa wa maandishi na picha
- **Utafutaji wa Kisemantiki**: Wezesha hoja za lugha asilia kwenye maudhui ya midia nyingi
- **Upatikanaji wa Maarifa**: Jenga matumizi mahiri ya utafutaji kwa kutumia data ya ndani

### 2. Foundry Local

Foundry Local huwapa wasanidi ufikiaji wa haraka wa modeli za lugha za chanzo huria zilizo tayari kutumika kwenye silikoni za Windows, na uwezo wa kuvinjari, kujaribu, kuingiliana nazo na kuzisambaza kwenye programu za ndani.

#### Programu za Mfano za Foundry Local

Hifadhi ya [Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) hutoa sampuli za kina katika lugha na mifumo mbalimbali ya programu, zinazoonyesha mifumo mbalimbali ya ujumuishaji na matumizi.

| Sampuli | Lugha/Mfumo | Eneo Kuu | Vipengele Muhimu |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Utekelezaji wa RAG | Ujumuishaji wa Semantic Kernel, hifadhi ya vekta ya Qdrant, embedding za JINA, uingizaji wa hati, gumzo la mtiririko |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Programu ya Gumzo ya Kompyuta ya Mezani | Gumzo la mifumo mbalimbali, kubadilisha modeli ya ndani/na ya wingu, ujumuishaji wa OpenAI SDK, utiririshaji wa wakati halisi |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Ujumuishaji wa Msingi | Matumizi rahisi ya SDK, uanzishaji wa modeli, utendaji wa msingi wa gumzo |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Ujumuishaji wa Msingi | Matumizi ya Python SDK, majibu ya mtiririko, API inayooana na OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Ujumuishaji wa Mifumo | Matumizi ya SDK ya kiwango cha chini, shughuli zisizosawazishwa, mteja wa HTTP wa reqwest |

#### Aina za Sampuli kwa Kesi za Matumizi

**RAG (Uzalishaji Ulioongezewa kwa Upataji)**
- **dotNET/rag**: Utekelezaji kamili wa RAG kwa kutumia Semantic Kernel, hifadhidata ya vekta ya Qdrant na embedding za JINA
- **Usanifu**: Uingizaji wa hati → Kugawa maandishi vipande → Embedding za vekta → Utafutaji wa ufanano → Majibu yanayozingatia muktadha
- **Teknolojia**: Microsoft.SemanticKernel, Qdrant.Client, embedding za BERT ONNX, ukamilishaji wa gumzo la mtiririko

**Programu za Kompyuta ya Mezani**
- **electron/foundry-chat**: Programu ya gumzo iliyo tayari kwa uzalishaji yenye ubadilishaji wa modeli za ndani/na za wingu
- **Vipengele**: Kiteuzi cha modeli, majibu ya mtiririko, ushughulikiaji wa hitilafu, usambazaji wa mifumo mbalimbali
- **Usanifu**: Mchakato mkuu wa Electron, mawasiliano ya IPC, hati salama za preload

**Mifano ya Ujumuishaji wa SDK**
- **JavaScript (Node.js)**: Mwingiliano wa msingi na modeli na majibu ya mtiririko
- **Python**: Matumizi ya API inayooana na OpenAI yenye utiririshaji usiosawazishwa
- **Rust**: Ujumuishaji wa kiwango cha chini na reqwest na tokio kwa shughuli zisizosawazishwa

#### Mahitaji ya Awali kwa Sampuli za Foundry Local

**Mahitaji ya Mfumo:**
- Windows 11 yenye Foundry Local iliyosakinishwa
- Node.js v16+ kwa JavaScript/mifano ya Electron
- .NET 8.0+ kwa C# mifano
- Python 3.10+ kwa mifano ya Python
- Rust 1.70+ kwa mifano ya Rust

**Usakinishaji:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Usanidi Mahususi wa Sampuli

**Sampuli ya dotNET RAG:**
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

**Sampuli ya Gumzo ya Electron:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Mifano ya Rust:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Vipengele Muhimu

**Katalogi ya Miundo**
- Mkusanyiko wa kina wa miundo huria iliyoboreshwa mapema
- Miundo iliyoboreshwa kwa CPU, GPU na NPU kwa ajili ya kusambazwa mara moja
- Usaidizi kwa familia maarufu za miundo ikiwemo Llama, Mistral, Phi na miundo maalum ya vikoa

**Muunganisho wa CLI**
- Kiolesura cha mstari wa amri cha kusimamia na kusambaza miundo
- Mitiririko ya kazi ya uboreshaji na upunguzaji wa usahihi kiotomatiki
- Muunganisho na mazingira maarufu ya uundaji na mabomba ya CI/CD

**Usambazaji wa Ndani**
- Uendeshaji kamili bila mtandao, bila kutegemea huduma za wingu
- Usaidizi wa miundo na usanidi maalum wa miundo
- Utoaji huduma bora wa miundo kwa uboreshaji wa maunzi kiotomatiki

### 3. Windows ML

Windows ML hutumika kama jukwaa kuu la AI na mazingira jumuishi ya uendeshaji wa makisio katika Windows, na huwawezesha wasanidi programu kusambaza miundo maalum kwa ufanisi katika mfumo mpana wa maunzi wa Windows.

#### Manufaa ya Usanifu

**Usaidizi kwa Maunzi Yote**
- Uboreshaji kiotomatiki kwa silikoni ya AMD, Intel, NVIDIA na Qualcomm
- Usaidizi wa utekelezaji wa CPU, GPU na NPU kwa ubadilishaji usioonekana kwa mtumiaji
- Utoaji wa muhtasari wa maunzi unaoondoa kazi ya uboreshaji mahususi kwa jukwaa

**Unyumbufu wa Miundo**
- Usaidizi wa umbizo la miundo ya ONNX pamoja na ubadilishaji kiotomatiki kutoka kwa mifumo maarufu
- Usambazaji wa miundo maalum wenye utendaji wa kiwango cha uzalishaji
- Muunganisho na usanifu uliopo wa programu za Windows

**Muunganisho wa Biashara**
- Inaoana na mifumo ya usalama na uzingatiaji ya Windows
- Usaidizi wa zana za usambazaji na usimamizi wa biashara
- Muunganisho na mifumo ya usimamizi na ufuatiliaji wa vifaa vya Windows

## Mtiririko wa Kazi wa Uundaji

### Awamu ya 1: Usanidi wa Mazingira na Usanidi wa Zana

**Maandalizi ya Mazingira ya Uundaji**
1. Sakinisha Visual Studio 2022 pamoja na mizigo ya kazi ya C++ na .NET
2. Sakinisha Windows App SDK 1.8.1 au toleo la baadaye
3. Sanidi zana za CLI za Windows AI Foundry
4. Sanidi kiendelezi cha AI Toolkit cha Visual Studio Code
5. Sanidi zana za kuchanganua utendaji na ufuatiliaji
6. Hakikisha usanidi wa ujenzi wa ARM64 umewekwa kwa ajili ya uboreshaji wa Copilot+ PC

**Usanidi wa Hifadhi ya Sampuli**
1. Nakili hifadhi ya [hifadhi ya Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Nenda kwenye `Samples/WindowsAIFoundry/cs-winui` kwa mifano ya Windows AI API
3. Nenda kwenye `Samples/WindowsML` kwa mifano ya kina ya Windows ML
4. Kagua [mahitaji ya ujenzi](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) ya mifumo unayolenga

**Kuchunguza AI Dev Gallery**
- Chunguza programu za sampuli na utekelezaji wa marejeleo
- Jaribu Windows AI APIs kwa kutumia maonyesho shirikishi
- Kagua msimbo chanzo ili kuona mbinu na mifumo bora
- Tambua sampuli zinazofaa kwa matumizi yako mahususi

### Awamu ya 2: Uchaguzi na Muunganisho wa Miundo

**Uchambuzi wa Mahitaji**
- Fafanua mahitaji ya kiutendaji ya uwezo wa AI
- Weka vikwazo vya utendaji na malengo ya uboreshaji
- Tathmini mahitaji ya faragha na usalama
- Panga usanifu wa usambazaji na mikakati ya upanuzi

**Tathmini ya Miundo**
- Tumia Foundry Local kujaribu miundo huria kwa matumizi yako
- Linganisha Windows AI APIs na mahitaji ya miundo maalum
- Tathmini uwiano kati ya ukubwa wa modeli, usahihi na kasi ya makisio
- Tengeneza mifano ya mbinu za kuunganisha miundo iliyochaguliwa

### Awamu ya 3: Uundaji wa Programu

**Muunganisho wa Msingi**
- Tekeleza muunganisho wa Windows AI API pamoja na ushughulikiaji sahihi wa hitilafu
- Buni violesura vya mtumiaji vinavyowezesha mitiririko ya kazi ya uchakataji wa AI
- Tekeleza mikakati ya kuhifadhi akiba na uboreshaji wa makisio ya miundo
- Ongeza telemetry na ufuatiliaji wa utendaji wa shughuli za AI

**Upimaji na Uthibitishaji**
- Jaribu programu katika usanidi mbalimbali wa maunzi ya Windows
- Thibitisha vipimo vya utendaji katika hali mbalimbali za mzigo
- Tekeleza upimaji wa kiotomatiki ili kuhakikisha kutegemewa kwa utendaji wa AI
- Fanya majaribio ya uzoefu wa mtumiaji kwa vipengele vilivyoboreshwa na AI

### Awamu ya 4: Uboreshaji na Usambazaji

**Uboreshaji wa Utendaji**
- Changanua utendaji wa programu katika usanidi wa maunzi unaolengwa
- Boresha matumizi ya kumbukumbu na mikakati ya kupakia miundo
- Tekeleza tabia inayojirekebisha kulingana na uwezo wa maunzi uliopo
- Rekebisha uzoefu wa mtumiaji kwa hali mbalimbali za utendaji

**Usambazaji wa Uzalishaji**
- Fungasha programu pamoja na vitegemezi sahihi vya miundo ya AI
- Tekeleza mbinu za kusasisha miundo na mantiki ya programu
- Sanidi ufuatiliaji na uchanganuzi wa mazingira ya uzalishaji
- Panga mikakati ya utoaji kwa awamu kwa usambazaji wa biashara na watumiaji

## Mifano ya Utekelezaji wa Kivitendo

### Mfano wa 1: Programu Mahiri ya Kuchakata Hati

Tengeneza programu ya Windows inayochakata hati kwa kutumia uwezo mbalimbali wa AI:

**Teknolojia Zinazotumika:**
- Phi Silica kwa ajili ya kufupisha hati na kujibu maswali
- API za OCR za kutoa maandishi kutoka kwa hati zilizochanganuliwa
- API za Maelezo ya Picha za kuchanganua chati na michoro
- Miundo maalum ya ONNX ya kuainisha hati

**Mbinu ya Utekelezaji:**
- Buni usanifu wa moduli wenye vipengele vya AI vinavyoweza kubadilishwa
- Tekeleza uchakataji usiosubiri kwa makundi makubwa ya hati
- Ongeza viashiria vya maendeleo na uwezo wa kughairi shughuli zinazochukua muda mrefu
- Jumuisha uwezo wa kufanya kazi bila mtandao kwa uchakataji wa hati nyeti

### Mfano wa 2: Mfumo wa Kusimamia Orodha ya Bidhaa Rejareja

Unda mfumo wa orodha ya bidhaa unaotumia AI kwa programu za rejareja:

**Teknolojia Zinazotumika:**
- Ugawaji wa Picha kwa ajili ya kutambua bidhaa
- Miundo maalum ya kuona kwa ajili ya kuainisha chapa na kategoria
- Usambazaji wa miundo maalum ya lugha ya rejareja kupitia Foundry Local
- Muunganisho na mifumo iliyopo ya POS na orodha ya bidhaa

**Mbinu ya Utekelezaji:**
- Tengeneza muunganisho wa kamera kwa ajili ya kuchanganua bidhaa kwa wakati halisi
- Tekeleza utambuzi wa misimbo pau na bidhaa kwa picha
- Ongeza maswali ya orodha ya bidhaa kwa lugha ya kawaida ukitumia miundo ya lugha ya ndani
- Buni usanifu unaoweza kupanuliwa kwa usambazaji katika maduka mengi

### Mfano wa 3: Msaidizi wa Nyaraka za Huduma za Afya

Tengeneza zana ya nyaraka za huduma za afya inayolinda faragha:

**Teknolojia Zinazotumika:**
- Phi Silica kwa ajili ya kuandaa madokezo ya matibabu na kusaidia maamuzi ya kitabibu
- OCR ya kuweka rekodi za matibabu zilizoandikwa kwa mkono katika mfumo wa dijitali
- Miundo maalum ya lugha ya matibabu inayosambazwa kupitia Windows ML
- Hifadhi ya vekta ya ndani kwa ajili ya kupata maarifa ya matibabu

**Mbinu ya Utekelezaji:**
- Hakikisha mfumo unafanya kazi kikamilifu bila mtandao ili kulinda faragha ya wagonjwa
- Tekeleza uthibitishaji na mapendekezo ya istilahi za matibabu
- Ongeza kumbukumbu za ukaguzi kwa ajili ya uzingatiaji wa kanuni
- Buni muunganisho na mifumo iliyopo ya Rekodi za Kielektroniki za Afya

## Mikakati ya Uboreshaji wa Utendaji

### Uundaji Unaotambua Maunzi

**Uboreshaji wa NPU**
- Buni programu zitakazotumia uwezo wa NPU katika Copilot+ PCs
- Tekeleza urejeshaji laini kwenda kwa GPU/CPU kwenye vifaa visivyo na NPU
- Boresha miundo ya modeli kwa ajili ya uharakishaji mahususi wa NPU
- Fuatilia matumizi ya NPU na sifa za joto

**Usimamizi wa Kumbukumbu**
- Tekeleza mikakati bora ya kupakia na kuhifadhi miundo kwenye akiba
- Tumia upangaji wa kumbukumbu kwa miundo mikubwa ili kupunguza muda wa kuanza
- Buni programu zinazotumia kumbukumbu kwa uangalifu kwa vifaa vyenye rasilimali chache
- Tekeleza upunguzaji wa usahihi wa modeli ili kuboresha matumizi ya kumbukumbu

**Ufanisi wa Betri**
- Boresha shughuli za AI ili zitumie nishati kidogo
- Tekeleza uchakataji unaojirekebisha kulingana na hali ya betri
- Buni uchakataji bora wa chinichini kwa shughuli endelevu za AI
- Tumia zana za kuchanganua matumizi ya nishati ili kuboresha matumizi yake

### Mazingatio ya Upanuzi

**Utekelezaji wa Nyuzi Nyingi**
- Buni shughuli za AI zisizoathiriwa na nyuzi nyingi kwa uchakataji wa wakati mmoja
- Tekeleza ugawaji bora wa kazi katika viini vilivyopo
- Tumia async/await kwa shughuli za AI zisizozuia utekelezaji
- Panga uboreshaji wa kundi la nyuzi kwa usanidi mbalimbali wa maunzi

**Mikakati ya Kuhifadhi Akiba**
- Tekeleza uhifadhi mahiri wa akiba kwa shughuli za AI zinazotumiwa mara kwa mara
- Buni mikakati ya kufuta akiba ya zamani modeli zinaposasishwa
- Tumia uhifadhi endelevu wa akiba kwa shughuli ghali za uchakataji wa awali
- Tekeleza uhifadhi wa akiba uliosambazwa kwa hali za watumiaji wengi

## Mbinu Bora za Usalama na Faragha

### Ulinzi wa Data

**Uchakataji wa Ndani**
- Hakikisha data nyeti haitoki kamwe kwenye kifaa cha ndani
- Tekeleza hifadhi salama ya miundo ya AI na data ya muda
- Tumia vipengele vya usalama vya Windows kuweka programu kwenye sandbox
- Tumia usimbaji fiche kwa miundo iliyohifadhiwa na matokeo ya uchakataji wa kati

**Usalama wa Miundo**
- Thibitisha uadilifu wa modeli kabla ya kuipakia na kuiendesha
- Tekeleza mbinu salama za kusasisha miundo
- Tumia miundo iliyotiwa sahihi ili kuzuia kuchezewa
- Tumia vidhibiti vya ufikiaji kwa faili na usanidi wa miundo

### Mazingatio ya Uzingatiaji

**Ulinganifu na Kanuni**
- Buni programu zinazokidhi GDPR, HIPAA na mahitaji mengine ya kanuni
- Tekeleza kumbukumbu za ukaguzi kwa michakato ya kufanya maamuzi ya AI
- Toa vipengele vya uwazi kuhusu matokeo yaliyotengenezwa na AI
- Wezesha watumiaji kudhibiti uchakataji wa data ya AI

**Usalama wa Biashara**
- Unganisha na sera za usalama wa biashara za Windows
- Tumia usambazaji unaosimamiwa kupitia zana za usimamizi wa biashara
- Tekeleza vidhibiti vya ufikiaji vinavyotegemea majukumu kwa vipengele vya AI
- Toa vidhibiti vya msimamizi kwa utendaji wa AI

## Utatuzi wa Matatizo na Utatuzi wa Hitilafu

### Changamoto za Kawaida za Uundaji

**Matatizo ya Usanidi wa Ujenzi**
- Hakikisha usanidi wa jukwaa la ARM64 kwa sampuli za Windows AI API
- Thibitisha uoanifu wa toleo la Windows App SDK (Toleo la 1.8.1 au la baadaye linahitajika)
- Hakikisha utambulisho wa kifurushi umesanidiwa ipasavyo (inahitajika kwa Windows AI APIs)
- Thibitisha kuwa zana za ujenzi zinaunga mkono toleo la mfumo lengwa

**Matatizo ya Kupakia Miundo**
- Thibitisha uoanifu wa modeli ya ONNX na Windows ML
- Kagua uadilifu wa faili ya modeli na mahitaji ya umbizo
- Thibitisha mahitaji ya uwezo wa maunzi kwa miundo mahususi
- Tafuta hitilafu za ugawaji wa kumbukumbu wakati wa kupakia modeli
- Hakikisha mtoa huduma wa utekelezaji amesajiliwa kwa ajili ya uharakishaji wa maunzi

**Mazingatio ya Hali ya Usambazaji**
- **Hali Inayojitosheleza**: Inaungwa mkono kikamilifu, lakini ukubwa wa usambazaji ni mkubwa zaidi
- **Hali Inayotegemea Mfumo**: Ukubwa mdogo, lakini inahitaji mazingira ya uendeshaji ya pamoja
- **Programu Zisizofungashwa**: Hazitumiki tena kwa Windows AI APIs
- Tumia `dotnet run -p:Platform=ARM64 -p:SelfContained=true` kwa usambazaji wa ARM64 unaojitosheleza

**Matatizo ya Utendaji**
- Changanua utendaji wa programu katika usanidi mbalimbali wa maunzi
- Tambua vikwazo katika mabomba ya uchakataji wa AI
- Boresha shughuli za uchakataji wa awali na wa baada ya data
- Tekeleza ufuatiliaji wa utendaji na arifa

**Matatizo ya Muunganisho**
- Tatua matatizo ya muunganisho wa API kwa ushughulikiaji sahihi wa hitilafu
- Thibitisha miundo ya data ya ingizo na mahitaji ya uchakataji wa awali
- Jaribu hali za kingo na hitilafu kwa kina
- Tekeleza kumbukumbu za kina ili kutatua matatizo ya uzalishaji

### Zana na Mbinu za Utatuzi wa Hitilafu

**Muunganisho wa Visual Studio**
- Tumia kitatuzi cha AI Toolkit kuchanganua utekelezaji wa modeli
- Tekeleza uchanganuzi wa utendaji kwa shughuli za AI
- Tatua shughuli za AI zisizosubiri kwa ushughulikiaji sahihi wa vighairi
- Tumia zana za kuchanganua kumbukumbu kwa ajili ya uboreshaji

**Zana za Windows AI Foundry**
- Tumia CLI ya Foundry Local kupima na kuthibitisha miundo
- Tumia zana za kupima Windows AI API ili kuthibitisha muunganisho
- Tekeleza kumbukumbu maalum kwa ufuatiliaji wa shughuli za AI
- Unda upimaji wa kiotomatiki ili kuhakikisha kutegemewa kwa utendaji wa AI

## Kufanya Programu Zako Ziwe Tayari kwa Mustakabali

### Teknolojia Zinazoibuka

**Maunzi ya Kizazi Kijacho**
- Buni programu zitakazotumia uwezo wa NPU wa baadaye
- Panga kwa ajili ya miundo mikubwa na changamano zaidi
- Tekeleza usanifu unaojirekebisha kulingana na maunzi yanayobadilika
- Fikiria algoriti zinazotayarisha uoanifu wa kompyuta za quantum siku zijazo

**Uwezo wa Juu wa AI**
- Jiandae kwa muunganisho wa AI ya aina nyingi katika aina zaidi za data
- Panga AI shirikishi ya wakati halisi kati ya vifaa vingi
- Buni kwa ajili ya uwezo wa ujifunzaji ulioshirikishwa
- Fikiria usanifu mseto wa akili unaochanganya vifaa vya ukingoni na wingu

### Ujifunzaji na Urekebishaji Endelevu

**Masasisho ya Miundo**
- Tekeleza mbinu zisizokatiza kazi za kusasisha miundo
- Buni programu zinazoweza kuendana na uwezo bora wa miundo
- Panga uoanifu wa nyuma na miundo iliyopo
- Tekeleza upimaji wa/A/B wa kutathmini utendaji wa modeli

**Mabadiliko ya Vipengele**
- Buni usanifu wa moduli unaoweza kujumuisha uwezo mpya wa AI
- Panga muunganisho wa Windows AI APIs zinazoibuka
- Tekeleza alama za vipengele kwa utoaji wa uwezo mpya hatua kwa hatua
- Buni violesura vya mtumiaji vinavyojirekebisha kwa vipengele bora vya AI

## Hitimisho

Uundaji wa Edge AI katika Windows unawakilisha muunganiko wa uwezo mkubwa wa AI na jukwaa la Windows lililo imara, salama na linaloweza kupanuliwa. Kwa kuifahamu vyema mifumo ikolojia ya Windows AI Foundry, wasanidi programu wanaweza kuunda programu mahiri zinazotoa uzoefu wa kipekee kwa watumiaji huku zikidumisha viwango vya juu zaidi vya faragha, usalama na utendaji.

Mchanganyiko wa Windows AI APIs, Foundry Local na Windows ML hutoa msingi usio na kifani wa kujenga kizazi kijacho cha programu mahiri za Windows. AI inapoendelea kubadilika, jukwaa la Windows huhakikisha kuwa programu zako zitaweza kupanuka kulingana na teknolojia zinazoibuka huku zikidumisha uoanifu na utendaji katika mfumo mbalimbali wa maunzi ya Windows.

Iwe unaunda programu za watumiaji, suluhisho za biashara au zana mahususi za sekta, uundaji wa Edge AI katika Windows hukuwezesha kuunda uzoefu mahiri, wa kuitikia na uliounganishwa kwa kina unaotumia kikamilifu uwezo wa vifaa vya kisasa vya Windows.

## Rasilimali za Ziada

### Nyaraka na Mafunzo
- [Nyaraka za Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Marejeleo ya Windows AI APIs](https://learn.microsoft.com/windows/ai/apis/)
- [Anza kujenga programu kwa kutumia Windows AI APIs](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Mwongozo wa Kuanza na Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Muhtasari wa Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Mahitaji ya Mfumo ya Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Usanidi wa Mazingira ya Uundaji wa Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Hifadhi za Sampuli na Msimbo
- [Windows App SDK Samples - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Mifano ya Makisio ya ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Hifadhi ya Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)

### Zana za Uundaji
- [AI Toolkit ya Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Sampuli za Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Zana za Kubadilisha Miundo](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Usaidizi wa Kiufundi
- [Nyaraka za Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Nyaraka za ONNX Runtime](https://onnxruntime.ai/docs/)
- [Nyaraka za Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Ripoti Matatizo - Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Jumuiya na Usaidizi
- [Jumuiya ya Wasanidi wa Windows](https://developer.microsoft.com/en-us/windows/)
- [Blogu ya Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Mafunzo ya AI kwenye Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Mwongozo huu umeundwa kubadilika sambamba na ukuaji wa haraka wa mfumo ikolojia wa Windows AI. Masasisho ya mara kwa mara huhakikisha kuwa unaendana na uwezo wa hivi karibuni wa jukwaa na mbinu bora za uundaji.*

[08. Jifunze kwa Vitendo kuhusu Microsoft Foundry Local - Zana Kamili za Wasanidi](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->