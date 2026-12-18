# „Windows Edge AI“ kūrimo vadovas

## Įvadas

Sveiki atvykę į „Windows Edge AI“ kūrimo vadovą – išsamų vadovą, kaip kurti išmaniąsias programas, išnaudojančias įrenginyje veikiančio DI galimybes naudojant „Microsoft Windows AI Foundry“ platformą. Šis vadovas skirtas „Windows“ kūrėjams, norintiems į savo programas integruoti pažangiausias „Edge AI“ galimybes ir išnaudoti visą „Windows“ aparatinės įrangos spartinimo potencialą.

### „Windows AI“ pranašumai

„Windows AI Foundry“ – tai vieninga, patikima ir saugi platforma, palaikanti visą DI kūrimo ciklą: nuo modelio pasirinkimo ir tikslinimo iki optimizavimo bei diegimo CPU, GPU, NPU ir hibridinėse debesijos architektūrose. Ši platforma daro DI kūrimą prieinamą visiems, nes suteikia:

- **Aparatinės įrangos abstrakcija**: Sklandų diegimą AMD, Intel, NVIDIA ir Qualcomm lustuose
- **Įrenginyje veikiantis intelektas**: Privatumą užtikrinantį DI, veikiantį tik vietinėje aparatinėje įrangoje
- **Optimizuotas našumas**: Modelius, iš anksto optimizuotus „Windows“ aparatinės įrangos konfigūracijoms
- **Parengtis įmonėms**: Gamybinio lygio saugos ir atitikties funkcijas

### „Windows ML“ 
„Windows Machine Learning“ (ML) leidžia C#, C++ ir Python kūrėjams vietoje, „Windows“ kompiuteriuose, paleisti ONNX DI modelius per „ONNX Runtime“, automatiškai valdant skirtingos aparatinės įrangos vykdymo teikėjus (CPU, GPU ir NPU). [„ONNX Runtime“](https://onnxruntime.ai/docs/) galima naudoti su modeliais iš PyTorch, Tensorflow/Keras, TFLite, scikit-learn ir kitų karkasų.


![„WindowsML“ diagrama, kurioje pavaizduota, kaip ONNX modelis apdorojamas per „Windows ML“, o tada perduodamas NPU, GPU ir CPU.l](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

„Windows ML“ suteikia visoje „Windows“ sistemoje bendrinamą „ONNX Runtime“ kopiją ir galimybę dinamiškai atsisiųsti vykdymo teikėjus (EP).

### Kodėl verta rinktis „Windows“ kraštiniam DI?

**Universalus aparatinės įrangos palaikymas**
„Windows ML“ automatiškai optimizuoja aparatinę įrangą visoje „Windows“ ekosistemoje, todėl jūsų DI programos veikia optimaliai, nepaisant pagrindinės lusto architektūros.

**Integruota DI vykdymo aplinka**
Integruotas „Windows ML“ išvadų variklis panaikina sudėtingos sąrankos poreikį ir leidžia kūrėjams susitelkti į programos logiką, o ne infrastruktūrą.

**Optimizavimas „Copilot+ PC“ kompiuteriams**
Specialiai naujos kartos „Windows“ įrenginiams su dedikuotais neuroniniais procesoriais sukurtos API (NPU) užtikrina išskirtinį našumą vienam vatui.

**Kūrėjų ekosistema**
Platus įrankių rinkinys, įskaitant „Visual Studio“ integraciją, išsamią dokumentaciją ir pavyzdines programas, spartinančias kūrimo ciklus.

## Mokymosi tikslai

Baigę šį „Windows Edge AI“ kūrimo vadovą, įvaldysite svarbiausius įgūdžius, reikalingus gamybai parengtoms DI programoms „Windows“ platformoje kurti.

### Pagrindinės techninės kompetencijos

**„Windows AI Foundry“ įvaldymas**
- Suprasti „Windows AI Foundry“ platformos architektūrą ir komponentus
- Išmanyti visą DI kūrimo ciklą „Windows“ ekosistemoje
- Taikyti įrenginyje veikiančių DI programų saugos geriausią praktiką
- Optimizuoti programas skirtingoms „Windows“ aparatinės įrangos konfigūracijoms

**API integravimo įgūdžiai**
- Įvaldyti „Windows AI“ API, skirtas tekstui, vaizdams ir multimodalinėms programoms
- Integruoti „Phi Silica“ kalbos modelį tekstui generuoti ir samprotauti
- Diegti kompiuterinės regos galimybes naudojant integruotas vaizdų apdorojimo API
- Tinkinti iš anksto parengtus modelius naudojant LoRA (mažo rango adaptavimo) metodus

**„Foundry Local“ įgyvendinimas**
- Naršyti, vertinti ir diegti atvirojo kodo kalbos modelius naudojant „Foundry Local CLI“
- Suprasti modelių optimizavimą ir kvantavimą vietiniam diegimui
- Įgyvendinti neprisijungus veikiančias DI galimybes, kurioms nereikia interneto ryšio
- Valdyti modelių gyvavimo ciklus ir naujinimus gamybinėje aplinkoje

**„Windows ML“ diegimas**
- Įtraukti pasirinktinius ONNX modelius į „Windows“ programas naudojant „Windows ML“
- Išnaudoti automatinį aparatinės įrangos spartinimą CPU, GPU ir NPU architektūrose
- Įgyvendinti išvadas realiuoju laiku ir optimaliai naudoti išteklius
- Kurti keičiamo masto DI programas įvairių kategorijų „Windows“ įrenginiams

### Programų kūrimo įgūdžiai

**Kelių platformų „Windows“ kūrimas**
- Kurti DI pagrįstas programas su .NET MAUI, skirtas universaliam diegimui „Windows“ sistemoje
- Integruoti DI galimybes į Win32, UWP ir progresyvias žiniatinklio programas
- Kurti adaptyvias vartotojo sąsajas, prisitaikančias prie DI apdorojimo būsenų
- Tinkamai apdoroti asinchronines DI operacijas, atsižvelgiant į naudotojo patirtį

**Našumo optimizavimas**
- Profiliuoti ir optimizuoti DI išvadų našumą naudojant skirtingas aparatinės įrangos konfigūracijas
- Efektyviai valdyti didelių kalbos modelių atmintį
- Kurti programas, kurios sklandžiai prisitaiko prie turimų aparatinės įrangos galimybių
- Taikyti dažnai naudojamų DI operacijų podėliavimo strategijas

**Parengtis gamybinei aplinkai**
- Įgyvendinti išsamų klaidų apdorojimą ir atsarginius mechanizmus
- Kurti DI programų našumo telemetriją ir stebėseną
- Taikyti vietinių DI modelių saugojimo ir vykdymo saugos geriausią praktiką
- Planuoti diegimo strategijas įmonių ir vartotojų programoms

### Verslo ir strateginis supratimas

**DI programų architektūra**
- Kurti hibridines architektūras, optimizuojančias vietinio ir debesijos DI apdorojimo santykį
- Įvertinti modelio dydžio, tikslumo ir išvadų spartos kompromisus
- Planuoti duomenų srautų architektūras, užtikrinančias privatumą ir kartu suteikiančias išmaniųjų funkcijų
- Įgyvendinti ekonomiškai efektyvius DI sprendimus, kurie plečiasi pagal naudotojų poreikius

**Pozicionavimas rinkoje**
- Suprasti savųjų „Windows“ DI programų konkurencinius pranašumus
- Nustatyti atvejus, kai įrenginyje veikiantis DI užtikrina geresnę naudotojo patirtį
- Kurti DI patobulintų „Windows“ programų pateikimo rinkai strategijas
- Pozicionuoti programas taip, kad jos išnaudotų „Windows“ ekosistemos pranašumus

## „Windows App SDK“ DI pavyzdžiai

„Windows App SDK“ pateikia išsamius pavyzdžius, kuriuose demonstruojama DI integracija su įvairiais karkasais ir diegimo scenarijais. Šie pavyzdžiai yra svarbios nuorodos, padedančios suprasti „Windows“ DI kūrimo šablonus.

### „Windows AI Foundry“ pavyzdžiai

| Pavyzdys | Karkasas | Pagrindinė sritis | Pagrindinės funkcijos |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | „Windows AI“ API integravimas | Išsami „WinUI“ programa, demonstruojanti „Windows AI“ API, ARM64 optimizavimą ir paketinį diegimą |

**Pagrindinės technologijos:**
- „Windows AI“ API
- „WinUI 3“ karkasas
- ARM64 platformos optimizavimas
- Suderinamumas su „Copilot+ PC“
- Paketinis programos diegimas

**Būtinosios sąlygos:**
- Rekomenduojama „Windows 11“ sistema su „Copilot+ PC“
- „Visual Studio 2022“
- ARM64 komponavimo konfigūracija
- „Windows App SDK“ 1.8.1+

### „Windows ML“ pavyzdžiai

#### C++ pavyzdžiai

| Pavyzdys | Tipas | Pagrindinė sritis | Pagrindinės funkcijos |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolinė programa | „Windows ML“ pagrindai | EP aptikimas, komandų eilutės parinktys, modelio kompiliavimas |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolinė programa | Karkaso diegimas | Bendrinama vykdymo aplinka, mažesnė diegimo apimtis |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konsolinė programa | Savarankiškas diegimas | Savarankiškas diegimas be vykdymo aplinkos priklausomybių |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Bibliotekos naudojimas | „WindowsML“ bendrinamojoje bibliotekoje, atminties valdymas |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demonstracinė versija | „ResNet“ mokomoji medžiaga | Modelio konvertavimas, EP kompiliavimas, „Build 2025“ mokomoji medžiaga |

#### C# pavyzdžiai

**Konsolinės programos**

| Pavyzdys | Tipas | Pagrindinė sritis | Pagrindinės funkcijos |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Konsolinė programa | C# integravimas | Bendrinamos pagalbinės funkcijos naudojimas, komandų eilutės sąsaja |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demonstracinė versija | „ResNet“ mokomoji medžiaga | Modelio konvertavimas, EP kompiliavimas, „Build 2025“ mokomoji medžiaga |

**Grafinės sąsajos programos**

| Pavyzdys | Karkasas | Pagrindinė sritis | Pagrindinės funkcijos |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Darbalaukio grafinė sąsaja | Vaizdų klasifikavimas naudojant WPF sąsają |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | „Windows Forms“ | Tradicinė grafinė sąsaja | Vaizdų klasifikavimas naudojant „Windows Forms“ |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Šiuolaikinė grafinė sąsaja | Vaizdų klasifikavimas naudojant „WinUI 3“ sąsają |

#### Python pavyzdžiai

| Pavyzdys | Kalba | Pagrindinė sritis | Pagrindinės funkcijos |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Vaizdų klasifikavimas | „WinML“ Python susiejimai, paketinis vaizdų apdorojimas |

### Pavyzdžių būtinosios sąlygos

**Sistemos reikalavimai:**
- „Windows 11“ kompiuteris su 24H2 versija (versijos komponavimo numeris 26100) arba naujesne
- „Visual Studio 2022“ su C++ ir .NET darbo krūviais
- „Windows App SDK“ 1.8.1 arba naujesnė versija
- Python 3.10–3.13 Python pavyzdžiams x64 ir ARM64 įrenginiuose

**„Windows AI Foundry“ specifiniai reikalavimai:**
- Optimaliam našumui rekomenduojamas „Copilot+ PC“
- ARM64 komponavimo konfigūracija „Windows AI“ pavyzdžiams
- Reikalinga paketo tapatybė (nebepakuojamos programos nebepalaikomos)

### Įprasta pavyzdžio darbo eiga

Dauguma „Windows ML“ pavyzdžių veikia pagal šį standartinį šabloną:

1. **Inicijuoti aplinką** - Sukurti ONNX Runtime aplinką
2. **Užregistruoti vykdymo teikėjus** - Aptikti ir užregistruoti galimus aparatinės įrangos spartintuvus (CPU, GPU ir NPU)
3. **Įkelti modelį** - Įkelti ONNX modelį ir, jei reikia, sukompiliuoti jį tikslinei aparatinei įrangai
4. **Iš anksto apdoroti įvestį** - Konvertuoti vaizdų/duomenis į modelio įvesties formatą
5. **Vykdyti išvadas** - Paleisti modelį ir gauti prognozes
6. **Apdoroti rezultatus** - Taikyti softmax funkciją ir rodyti geriausias prognozes

### Naudojami modelių failai

| Modelis | Paskirtis | Įtrauktas | Pastabos |
|-------|---------|----------|-------|
| SqueezeNet | Lengvas vaizdų klasifikavimas | ✅ Įtrauktas | Iš anksto parengtas, galima naudoti iškart |
| ResNet-50 | Didelio tikslumo vaizdų klasifikavimas | ❌ Reikia konvertuoti | Naudokite [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) konvertavimui |

### Aparatinės įrangos palaikymas

Visi pavyzdžiai automatiškai aptinka ir naudoja prieinamą aparatinę įrangą:
- **CPU** - Universalus palaikymas visuose „Windows“ įrenginiuose
- **GPU** - Automatinis aptikimas ir optimizavimas pagal prieinamą grafinę aparatinę įrangą
- **NPU** - Panaudojami palaikomuose įrenginiuose esantys neuroniniai procesoriai („Copilot+ PC“ kompiuteriai)

## „Windows AI Foundry“ platformos komponentai

### 1. „Windows AI“ API

„Windows AI“ API suteikia parengtas naudoti DI galimybes, kurias palaiko įrenginyje veikiantys modeliai, optimizuoti efektyvumui ir našumui „Copilot+ PC“ įrenginiuose, o sąrankos reikia minimaliai.

#### Pagrindinės API kategorijos

**„Phi Silica“ kalbos modelis**
- Nedidelis, bet galingas kalbos modelis tekstui generuoti ir samprotauti
- Optimizuotas išvadoms realiuoju laiku ir minimaliam energijos suvartojimui
- Palaikomas individualus tikslinimas naudojant LoRA metodus
- Integracija su „Windows“ semantine paieška ir žinių gavimu

**Kompiuterinės regos API**
- **Teksto atpažinimas (OCR)**: Dideliu tikslumu išgauti tekstą iš vaizdų
- **Vaizdo raiškos didinimas**: Didinti vaizdų raišką naudojant vietinius DI modelius
- **Vaizdų segmentavimas**: Atpažinti ir atskirti konkrečius objektus vaizduose
- **Vaizdo aprašymas**: Generuoti išsamius vaizdinio turinio tekstinius aprašymus
- **Objektų šalinimas**: Pašalinti nepageidaujamus objektus iš vaizdų naudojant DI pagrįstą užpildymą

**Multimodalinės galimybės**
- **Regos ir kalbos integracija**: Sujungti teksto ir vaizdų supratimą
- **Semantinė paieška**: Įgalinti natūralios kalbos užklausas multimedijos turinyje
- **Žinių gavimas**: Kurti išmaniąsias paieškos funkcijas naudojant vietinius duomenis

### 2. „Foundry Local“

„Foundry Local“ suteikia kūrėjams greitą prieigą prie parengtų naudoti atvirojo kodo kalbos modelių „Windows“ silicyje, leidžia juos naršyti, išbandyti, naudoti ir diegti vietinėse programose.

#### „Foundry Local“ pavyzdinės programos

„ [Foundry Local“ saugykloje](https://github.com/microsoft/Foundry-Local/tree/main/samples) pateikiami išsamūs pavyzdžiai, apimantys kelias programavimo kalbas ir karkasus bei demonstruojantys įvairius integravimo šablonus ir naudojimo atvejus.

| Pavyzdys | Kalba/Karkasas | Pagrindinė sritis | Pagrindinės funkcijos |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG įgyvendinimas | „Semantic Kernel“ integracija, „Qdrant“ vektorių saugykla, JINA įterpiniai, dokumentų įtraukimas, srautinis pokalbis |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Darbalaukio pokalbių programa | Kelių platformų pokalbiai, vietinio ir/debesijos modelio perjungimas, „OpenAI SDK“ integracija, srautinis perdavimas realiuoju laiku |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Pagrindinė integracija | Paprastas SDK naudojimas, modelio inicijavimas, pagrindinės pokalbių funkcijos |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Pagrindinė integracija | Python SDK naudojimas, srautiniai atsakymai, su „OpenAI“ suderinama API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Sistemų integracija | Žemo lygio SDK naudojimas, asinchroninės operacijos, „reqwest“ HTTP klientas |

#### Pavyzdžių kategorijos pagal naudojimo atvejus

**RAG (Gavimu papildytas generavimas)**
- **dotNET/rag**: Visapusiškas RAG įgyvendinimas naudojant „Semantic Kernel“, „Qdrant“ vektorių duomenų bazę ir JINA įterpinius
- **Architektūra**: Dokumentų įtraukimas → Teksto skaidymas → Vektoriniai įterpiniai → Panašumo paieška → Kontekstą atitinkantys atsakymai
- **Technologijos**: Microsoft.SemanticKernel, Qdrant.Client, BERT ONNX įterpiniai, srautinis pokalbio užbaigimas

**Darbalaukio programos**
- **electron/foundry-chat**: Gamybai parengta pokalbių programa su vietinio ir/debesijos modelio perjungimu
- **Funkcijos**: Modelio parinkiklis, srautiniai atsakymai, klaidų apdorojimas, kelių platformų diegimas
- **Architektūra**: Electron pagrindinis procesas, IPC ryšys, saugūs išankstinio įkėlimo scenarijai

**SDK integravimo pavyzdžiai**
- **JavaScript (Node.js)**: Pagrindinė sąveika su modeliu ir srautiniai atsakymai
- **Python**: Su „OpenAI“ suderinamos API naudojimas su asinchroniniu srautiniu perdavimu
- **Rust**: Žemo lygio integracija su reqwest ir tokio asinchroninėms operacijoms

#### „Foundry Local“ pavyzdžių būtinosios sąlygos

**Sistemos reikalavimai:**
- „Windows 11“ su įdiegta „Foundry Local“
- Node.js v16+ JavaScript pavyzdžiams/Electron pavyzdžiams
- .NET 8.0+ C# pavyzdžiai
- Python 3.10+ Python pavyzdžiams
- Rust 1.70+ Rust pavyzdžiams

**Diegimas:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Konkretaus pavyzdžio paruošimas

**dotNET RAG pavyzdys:**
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

**Electron pokalbio pavyzdys:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Rust pavyzdžiai:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Pagrindinės funkcijos

**Modelių katalogas**
- Plati iš anksto optimizuotų atvirojo kodo modelių kolekcija
- Modeliai, optimizuoti CPU, GPU ir NPU, paruošti naudoti iškart
- Populiarių modelių šeimų, įskaitant Llama, Mistral, Phi, ir specializuotų sričių modelių palaikymas

**CLI integracija**
- Komandų eilutės sąsaja modeliams valdyti ir diegti
- Automatizuotos optimizavimo ir kvantavimo darbo eigos
- Integracija su populiariomis kūrimo aplinkomis ir CI/CD konvejeriais

**Vietinis diegimas**
- Visiškas veikimas neprisijungus, be priklausomybės nuo debesijos
- Pasirinktinių modelių formatų ir konfigūracijų palaikymas
- Efektyvus modelių aptarnavimas su automatiniu aparatinės įrangos optimizavimu

### 3. Windows ML

Windows ML yra pagrindinė AI platforma ir integruota išvadų vykdymo aplinka sistemoje Windows, leidžianti kūrėjams efektyviai diegti pasirinktinius modelius įvairioje Windows aparatinės įrangos ekosistemoje.

#### Architektūros privalumai

**Universalus aparatinės įrangos palaikymas**
- Automatinis AMD, Intel, NVIDIA ir Qualcomm lustų optimizavimas
- CPU, GPU ir NPU vykdymo palaikymas su skaidriu perjungimu
- Aparatinės įrangos abstrakcija, panaikinanti platformai būtiną optimizavimo darbą

**Modelių lankstumas**
- ONNX modelio formato palaikymas su automatiniu konvertavimu iš populiarių karkasų
- Pasirinktinių modelių diegimas su gamybinei aplinkai tinkamu našumu
- Integracija su esamomis Windows programų architektūromis

**Integracija įmonėje**
- Suderinamumas su Windows saugos ir atitikties karkasais
- Įmonių diegimo ir valdymo įrankių palaikymas
- Integracija su Windows įrenginių valdymo ir stebėjimo sistemomis

## Kūrimo darbo eiga

### 1 etapas: aplinkos paruošimas ir įrankių konfigūravimas

**Kūrimo aplinkos paruošimas**
1. Įdiekite Visual Studio 2022 su C++ ir .NET darbo krūviais
2. Įdiekite Windows App SDK 1.8.1 arba naujesnę versiją
3. Sukonfigūruokite Windows AI Foundry CLI įrankius
4. Nustatykite AI Toolkit plėtinį, skirtą Visual Studio Code
5. Paruoškite našumo profiliavimo ir stebėjimo įrankius
6. Užtikrinkite ARM64 komponavimo konfigūraciją Copilot+ PC optimizavimui

**Pavyzdžių saugyklos paruošimas**
1. Klonuokite [Windows App SDK Samples saugyklą](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Pereikite į `Samples/WindowsAIFoundry/cs-winui` Windows AI API pavyzdžius
3. Pereikite į `Samples/WindowsML` išsamius Windows ML pavyzdžius
4. Peržiūrėkite [komponavimo reikalavimus](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) tikslinėms platformoms

**AI Dev Gallery tyrinėjimas**
- Tyrinėkite pavyzdines programas ir etalonines realizacijas
- Išbandykite Windows AI API naudodami interaktyvias demonstracijas
- Peržiūrėkite išeities kodą, kad susipažintumėte su geriausiomis praktikomis ir šablonais
- Nustatykite jūsų konkrečiam atvejui aktualius pavyzdžius

### 2 etapas: modelio pasirinkimas ir integravimas

**Reikalavimų analizė**
- Apibrėžkite AI galimybių funkcinius reikalavimus
- Nustatykite našumo apribojimus ir optimizavimo tikslus
- Įvertinkite privatumo ir saugumo reikalavimus
- Suplanuokite diegimo architektūrą ir mastelio keitimo strategijas

**Modelio vertinimas**
- Naudokite Foundry Local, kad išbandytumėte atvirojo kodo modelius savo naudojimo atvejui
- Palyginkite Windows AI API su pasirinktinio modelio reikalavimais
- Įvertinkite modelio dydžio, tikslumo ir išvadų vykdymo spartos kompromisus
- Sukurkite pasirinktų modelių integravimo būdų prototipus

### 3 etapas: programų kūrimas

**Pagrindinė integracija**
- Įgyvendinkite Windows AI API integraciją su tinkamu klaidų apdorojimu
- Kurkite naudotojo sąsajas, pritaikytas AI apdorojimo darbo eigoms
- Įgyvendinkite modelio išvadų vykdymo spartinančiosios atminties ir optimizavimo strategijas
- Pridėkite AI operacijų našumo telemetriją ir stebėjimą

**Testavimas ir tikrinimas**
- Testuokite programas įvairiose Windows aparatinės įrangos konfigūracijose
- Patikrinkite našumo metrikas esant įvairioms apkrovoms
- Įgyvendinkite automatizuotą AI funkcijų patikimumo testavimą
- Atlikite naudotojų patirties bandymus su AI patobulintomis funkcijomis

### 4 etapas: optimizavimas ir diegimas

**Našumo optimizavimas**
- Profiliuokite programos našumą tikslinėse aparatinės įrangos konfigūracijose
- Optimizuokite atminties naudojimą ir modelių įkėlimo strategijas
- Įgyvendinkite adaptyvų veikimą pagal turimos aparatinės įrangos galimybes
- Tiksliai suderinkite naudotojo patirtį skirtingiems našumo scenarijams

**Diegimas gamybinėje aplinkoje**
- Supakuokite programas su reikiamomis AI modelių priklausomybėmis
- Įgyvendinkite modelių ir programos logikos atnaujinimo mechanizmus
- Sukonfigūruokite stebėjimą ir analizę gamybinėje aplinkoje
- Suplanuokite diegimo strategijas įmonėms ir vartotojams

## Praktinio įgyvendinimo pavyzdžiai

### 1 pavyzdys: išmanioji dokumentų apdorojimo programa

Sukurkite Windows programą, kuri apdoroja dokumentus pasitelkdama kelias AI galimybes:

**Naudojamos technologijos:**
- Phi Silica dokumentams apibendrinti ir į klausimus atsakyti
- OCR API tekstui iš nuskaitytų dokumentų išgauti
- Vaizdų aprašymo API diagramoms ir schemoms analizuoti
- Pasirinktiniai ONNX modeliai dokumentams klasifikuoti

**Įgyvendinimo būdas:**
- Sukurkite modulinę architektūrą su prijungiamais AI komponentais
- Įgyvendinkite asinchroninį didelių dokumentų paketų apdorojimą
- Pridėkite eigos indikatorius ir ilgai trunkančių operacijų atšaukimo palaikymą
- Įtraukite galimybę apdoroti jautrius dokumentus neprisijungus

### 2 pavyzdys: mažmeninės prekybos atsargų valdymo sistema

Sukurkite mažmeninei prekybai skirtą AI pagrįstą atsargų sistemą:

**Naudojamos technologijos:**
- Vaizdų segmentavimas produktams atpažinti
- Pasirinktiniai kompiuterinės regos modeliai prekių ženklams ir kategorijoms klasifikuoti
- Specializuotų mažmeninės prekybos kalbos modelių diegimas naudojant Foundry Local
- Integracija su esamomis POS ir atsargų sistemomis

**Įgyvendinimo būdas:**
- Įgyvendinkite kameros integraciją produktams realiuoju laiku nuskaityti
- Įgyvendinkite brūkšninių kodų ir vizualinį produktų atpažinimą
- Pridėkite natūralios kalbos atsargų užklausas naudodami vietinius kalbos modelius
- Sukurkite mastelį keičiančią architektūrą, skirtą diegti keliose parduotuvėse

### 3 pavyzdys: sveikatos priežiūros dokumentavimo asistentas

Sukurkite privatumą užtikrinantį sveikatos priežiūros dokumentavimo įrankį:

**Naudojamos technologijos:**
- Phi Silica medicininių įrašų generavimui ir klinikinių sprendimų palaikymui
- OCR ranka rašytiems medicininiams įrašams skaitmeninti
- Pasirinktiniai medicininiai kalbos modeliai, diegiami naudojant Windows ML
- Vietinė vektorinė saugykla medicinos žinioms gauti

**Įgyvendinimo būdas:**
- Užtikrinkite visišką veikimą neprisijungus, kad būtų apsaugotas pacientų privatumas
- Įgyvendinkite medicinos terminijos tikrinimą ir siūlymus
- Pridėkite audito žurnalus, kad būtų užtikrinta atitiktis reglamentams
- Sukurkite integraciją su esamomis elektroninių sveikatos įrašų sistemomis

## Našumo optimizavimo strategijos

### Aparatinę įrangą atitinkantis kūrimas

**NPU optimizavimas**
- Kurkite programas taip, kad jos išnaudotų Copilot+ PC įrenginių NPU galimybes
- Įgyvendinkite sklandų perėjimą prie GPU/CPU įrenginiuose be NPU
- Optimizuokite modelių formatus NPU specifiniam spartinimui
- Stebėkite NPU naudojimą ir šilumines charakteristikas

**Atminties valdymas**
- Įgyvendinkite efektyvias modelių įkėlimo ir spartinančiosios atminties strategijas
- Naudokite atminties susiejimą dideliems modeliams, kad sutrumpintumėte paleidimo laiką
- Kurkite programas, taupiai naudojančias atmintį, ribotų išteklių įrenginiams
- Įgyvendinkite modelių kvantavimą atminties naudojimui optimizuoti

**Energijos taupymas**
- Optimizuokite AI operacijas, kad būtų sunaudojama kuo mažiau energijos
- Įgyvendinkite adaptyvų apdorojimą pagal akumuliatoriaus būseną
- Kurkite efektyvų foninį nuolatinių AI operacijų apdorojimą
- Naudokite energijos profiliavimo įrankius energijos sąnaudoms optimizuoti

### Mastelio keitimo aspektai

**Daugiagijiškumas**
- Kurkite gijų saugias AI operacijas lygiagrečiam apdorojimui
- Įgyvendinkite efektyvų darbo paskirstymą turimiems branduoliams
- Naudokite async/await šablonus neblokuojančioms AI operacijoms
- Suplanuokite gijų telkinio optimizavimą įvairioms aparatinės įrangos konfigūracijoms

**Spartinančiosios atminties strategijos**
- Įgyvendinkite išmaniąją dažnai naudojamų AI operacijų spartinančiąją atmintį
- Kurkite modelių atnaujinimams skirtas spartinančiosios atminties negaliojimo strategijas
- Naudokite nuolatinę spartinančiąją atmintį brangioms išankstinio apdorojimo operacijoms
- Įgyvendinkite paskirstytąją spartinančiąją atmintį kelių naudotojų scenarijams

## Geriausios saugumo ir privatumo praktikos

### Duomenų apsauga

**Vietinis apdorojimas**
- Užtikrinkite, kad jautrūs duomenys niekada nepaliktų vietinio įrenginio
- Įgyvendinkite saugią AI modelių ir laikinųjų duomenų saugyklą
- Naudokite Windows saugos funkcijas programų smėliadėžei izoliuoti
- Šifruokite saugomus modelius ir tarpinius apdorojimo rezultatus

**Modelių saugumas**
- Prieš įkeldami ir vykdydami patikrinkite modelio vientisumą
- Įgyvendinkite saugius modelių atnaujinimo mechanizmus
- Naudokite pasirašytus modelius, kad būtų išvengta klastojimo
- Taikykite modelių failų ir konfigūracijos prieigos valdiklius

### Atitikties aspektai

**Atitiktis reglamentams**
- Kurkite programas, atitinkančias BDAR, HIPAA ir kitus teisės aktų reikalavimus
- Įgyvendinkite AI sprendimų priėmimo procesų audito žurnalus
- Užtikrinkite AI sugeneruotų rezultatų skaidrumą
- Suteikite naudotojams galimybę valdyti AI atliekamą duomenų apdorojimą

**Įmonių saugumas**
- Integruokite Windows įmonių saugos strategijas
- Palaikykite valdomą diegimą naudojant įmonių valdymo įrankius
- Įgyvendinkite AI funkcijų vaidmenimis pagrįstą prieigos valdymą
- Suteikite administravimo valdiklius AI funkcijoms

## Trikčių šalinimas ir derinimas

### Dažnos kūrimo problemos

**Komponavimo konfigūracijos problemos**
- Užtikrinkite ARM64 platformos konfigūraciją Windows AI API pavyzdžiams
- Patikrinkite Windows App SDK versijos suderinamumą (Reikalinga 1.8.1 arba naujesnė versija)
- Patikrinkite, ar tinkamai sukonfigūruota paketo tapatybė (reikalinga Windows AI API)
- Patikrinkite, ar komponavimo įrankiai palaiko tikslinę karkaso versiją

**Modelių įkėlimo problemos**
- Patikrinkite ONNX modelio suderinamumą su Windows ML
- Patikrinkite modelio failo vientisumą ir formato reikalavimus
- Patikrinkite konkretiems modeliams keliamus aparatinės įrangos reikalavimus
- Derinkite atminties paskirstymo problemas įkeliant modelius
- Užtikrinkite, kad aparatinės įrangos spartinimui būtų užregistruotas vykdymo teikėjas

**Diegimo režimo aspektai**
- **Savarankiškas režimas**: Visiškai palaikomas, tačiau diegimo dydis didesnis
- **Nuo karkaso priklausantis režimas**: Mažesnė apimtis, tačiau būtina bendra vykdymo aplinka
- **Nepakuotos programos**: Nebepalaikoma Windows AI API
- Naudokite `dotnet run -p:Platform=ARM64 -p:SelfContained=true` savarankiškam ARM64 diegimui

**Našumo problemos**
- Profiliuokite programos našumą įvairiose aparatinės įrangos konfigūracijose
- Nustatykite AI apdorojimo konvejerių siaurąsias vietas
- Optimizuokite duomenų išankstinio ir vėlesnio apdorojimo operacijas
- Įgyvendinkite našumo stebėjimą ir įspėjimus

**Integravimo sunkumai**
- Derinkite API integravimo problemas taikydami tinkamą klaidų apdorojimą
- Patikrinkite įvesties duomenų formatus ir išankstinio apdorojimo reikalavimus
- Kruopščiai testuokite kraštinius atvejus ir klaidų sąlygas
- Įgyvendinkite išsamų žurnalų registravimą gamybinės aplinkos problemoms derinti

### Derinimo įrankiai ir metodai

**Visual Studio integracija**
- Naudokite AI Toolkit derintuvą modelio vykdymui analizuoti
- Profiliuokite AI operacijų našumą
- Derinkite asinchronines AI operacijas tinkamai apdorodami išimtis
- Optimizuodami naudokite atminties profiliavimo įrankius

**Windows AI Foundry įrankiai**
- Naudokite Foundry Local CLI modeliams testuoti ir tikrinti
- Naudokite Windows AI API testavimo įrankius integracijai patikrinti
- Įgyvendinkite pasirinktinį žurnalų registravimą AI operacijoms stebėti
- Sukurkite automatizuotą AI funkcijų patikimumo testavimą

## Programų paruošimas ateičiai

### Naujos technologijos

**Naujos kartos aparatinė įranga**
- Kurkite programas taip, kad jos išnaudotų būsimas NPU galimybes
- Numatykite didesnius modelius ir didesnį jų sudėtingumą
- Įgyvendinkite adaptyvias architektūras, pritaikomas besikeičiančiai aparatinei įrangai
- Apsvarstykite kvantiniams kompiuteriams pritaikytus algoritmus suderinamumui ateityje

**Pažangios AI galimybės**
- Pasiruoškite multimodalinei AI integracijai su daugiau duomenų tipų
- Numatykite kelių įrenginių bendradarbiavimą naudojant AI realiuoju laiku
- Kurkite federacinio mokymosi galimybėms
- Apsvarstykite mišrias išmaniąsias architektūras, veikiančias įrenginiuose ir debesijoje

### Nuolatinis mokymasis ir prisitaikymas

**Modelių atnaujinimai**
- Įgyvendinkite sklandžius modelių atnaujinimo mechanizmus
- Kurkite programas, prisitaikančias prie patobulintų modelių galimybių
- Numatykite atgalinį suderinamumą su esamais modeliais
- Įgyvendinkite A/B testavimą modelių našumui įvertinti

**Funkcijų plėtra**
- Kurkite modulines architektūras, pritaikomas naujoms AI galimybėms
- Numatykite naujų Windows AI API integravimą
- Įgyvendinkite funkcijų vėliavėles, kad galimybes būtų galima diegti palaipsniui
- Kurkite naudotojo sąsajas, prisitaikančias prie patobulintų AI funkcijų

## Išvada

Windows Edge AI kūrimas sujungia galingas AI galimybes su patikima, saugia ir mastelį keičiančia Windows platforma. Įvaldę Windows AI Foundry ekosistemą, kūrėjai gali kurti išmaniąsias programas, užtikrinančias išskirtinę naudotojo patirtį ir kartu atitinkančias aukščiausius privatumo, saugumo bei našumo standartus.

Windows AI API, Foundry Local ir Windows ML derinys suteikia neprilygstamą pagrindą naujos kartos išmaniosioms Windows programoms kurti. AI toliau tobulėjant, Windows platforma užtikrina, kad jūsų programos galės prisitaikyti prie naujų technologijų ir išlaikys suderinamumą bei našumą įvairioje Windows aparatinės įrangos ekosistemoje.

Nesvarbu, ar kuriate vartotojams skirtas programas, įmonių sprendimus, ar specializuotus pramonės įrankius, Windows Edge AI kūrimas suteikia galimybę kurti išmaniąsias, greitai reaguojančias ir glaudžiai integruotas funkcijas, išnaudojančias visą šiuolaikinių Windows įrenginių potencialą.

## Papildomi ištekliai

### Dokumentacija ir mokymasis
- [Windows AI Foundry dokumentacija](https://learn.microsoft.com/windows/ai/)
- [Windows AI API nuoroda](https://learn.microsoft.com/windows/ai/apis/)
- [Pradėkite kurti programą naudodami Windows AI API](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Darbo su Foundry Local pradžia](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Windows ML apžvalga](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Windows App SDK sistemos reikalavimai](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Windows App SDK kūrimo aplinkos paruošimas](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Pavyzdžių saugyklos ir kodas
- [Windows App SDK Samples – Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples – Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [ONNX Runtime išvadų vykdymo pavyzdžiai](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK Samples saugykla](https://github.com/microsoft/WindowsAppSDK-Samples)

### Kūrimo įrankiai
- [AI Toolkit, skirtas Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AI pavyzdžiai](https://learn.microsoft.com/windows/ai/samples/)
- [Modelių konvertavimo įrankiai](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Techninė pagalba
- [Windows ML dokumentacija](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [ONNX Runtime dokumentacija](https://onnxruntime.ai/docs/)
- [Windows App SDK dokumentacija](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Pranešti apie problemas – Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Bendruomenė ir palaikymas
- [Windows kūrėjų bendruomenė](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry tinklaraštis](https://blogs.windows.com/windowsdeveloper/)
- [Microsoft Learn AI mokymai](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Šis vadovas skirtas tobulėti kartu su sparčiai besivystančia Windows AI ekosistema. Reguliarūs atnaujinimai užtikrina atitiktį naujausioms platformos galimybėms ir geriausioms kūrimo praktikoms.*

[08. Praktinis darbas su Microsoft Foundry Local – išsamus kūrėjų įrankių rinkinys](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->