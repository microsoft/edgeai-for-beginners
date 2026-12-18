# Ghid de dezvoltare Edge AI pentru Windows

## Introducere

Bine ați venit la Dezvoltarea Edge AI pentru Windows — ghidul complet pentru crearea de aplicații inteligente care valorifică puterea inteligenței artificiale pe dispozitiv, folosind platforma Windows AI Foundry de la Microsoft. Acest ghid este conceput special pentru dezvoltatorii Windows care doresc să integreze în aplicațiile lor capabilități Edge AI de ultimă generație, valorificând întregul spectru de accelerare hardware Windows.

### Avantajul Windows AI

Windows AI Foundry este o platformă unificată, fiabilă și sigură, care acceptă întregul ciclu de viață al dezvoltării AI — de la selectarea și ajustarea fină a modelelor până la optimizarea și implementarea pe arhitecturi CPU, GPU, NPU și cloud hibrid. Această platformă democratizează dezvoltarea AI prin furnizarea de:

- **Abstractizarea hardware-ului**: Implementare fără întreruperi pe procesoare AMD, Intel, NVIDIA și Qualcomm
- **Inteligență pe dispozitiv**: AI care protejează confidențialitatea și rulează complet pe hardware local
- **Performanță optimizată**: Modele preoptimizate pentru configurațiile hardware Windows
- **Pregătit pentru întreprinderi**: Funcții de securitate și conformitate de nivel de producție

### Windows ML 
Windows Machine Learning (ML) le permite dezvoltatorilor C#, C++ și Python să ruleze local modele AI ONNX pe PC-uri Windows prin ONNX Runtime, cu gestionarea automată a furnizorilor de execuție pentru diferite componente hardware (CPU-uri, GPU-uri, NPU-uri). [ONNX Runtime](https://onnxruntime.ai/docs/) poate fi utilizat cu modele din PyTorch, Tensorflow/Keras, TFLite, scikit-learn și alte cadre de lucru.


![WindowsML Diagramă care ilustrează un model ONNX care trece prin Windows ML pentru a ajunge apoi la NPU-uri, GPU-uri și CPU-uri.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML oferă o copie partajată a ONNX Runtime la nivelul întregului sistem Windows, precum și posibilitatea de a descărca dinamic furnizori de execuție (EP-uri).

### De ce Windows pentru Edge AI?

**Compatibilitate universală cu hardware-ul**
Windows ML oferă optimizare hardware automată în întregul ecosistem Windows, asigurând performanța optimă a aplicațiilor AI, indiferent de arhitectura de siliciu subiacentă.

**Runtime AI integrat**
Motorul de inferență Windows ML încorporat elimină cerințele complexe de configurare, permițând dezvoltatorilor să se concentreze asupra logicii aplicației, nu asupra infrastructurii.

**Optimizare pentru PC-urile Copilot+**
API-uri concepute special pentru dispozitivele Windows de generație următoare, cu unități dedicate de procesare neuronală (NPU-uri) care oferă performanțe excepționale per watt.

**Ecosistemul dezvoltatorilor**
Instrumente bogate, inclusiv integrare cu Visual Studio, documentație cuprinzătoare și aplicații demonstrative care accelerează ciclurile de dezvoltare.

## Obiective de învățare

Parcurgând acest ghid de dezvoltare Edge AI pentru Windows, veți dobândi competențele esențiale pentru crearea de aplicații AI pregătite pentru producție pe platforma Windows.

### Competențe tehnice de bază

**Stăpânirea Windows AI Foundry**
- Înțelegerea arhitecturii și a componentelor platformei Windows AI Foundry
- Parcurgerea întregului ciclu de dezvoltare AI în ecosistemul Windows
- Implementarea celor mai bune practici de securitate pentru aplicațiile AI pe dispozitiv
- Optimizarea aplicațiilor pentru diferite configurații hardware Windows

**Expertiză în integrarea API-urilor**
- Stăpânirea API-urilor Windows AI pentru aplicații de text, viziune și multimodale
- Implementarea integrării modelului lingvistic Phi Silica pentru generarea de text și raționament
- Implementarea capabilităților de viziune computerizată folosind API-uri integrate de procesare a imaginilor
- Personalizarea modelelor preantrenate folosind LoRA (Adaptare de rang redus) tehnici

**Implementarea Foundry Local**
- Răsfoirea, evaluarea și implementarea modelelor lingvistice open-source folosind CLI-ul Foundry Local
- Înțelegerea optimizării și cuantizării modelelor pentru implementarea locală
- Implementarea capabilităților AI offline, care funcționează fără conectivitate la internet
- Gestionarea ciclurilor de viață și a actualizărilor modelelor în mediile de producție

**Implementarea Windows ML**
- Integrarea modelelor ONNX personalizate în aplicațiile Windows folosind Windows ML
- Valorificarea accelerării hardware automate pe arhitecturi CPU, GPU și NPU
- Implementarea inferenței în timp real cu utilizarea optimă a resurselor
- Proiectarea aplicațiilor AI scalabile pentru diverse categorii de dispozitive Windows

### Competențe de dezvoltare a aplicațiilor

**Dezvoltare Windows multiplatformă**
- Crearea de aplicații bazate pe AI folosind .NET MAUI pentru implementarea universală pe Windows
- Integrarea capabilităților AI în aplicații Win32, UWP și Progressive Web
- Implementarea unor interfețe responsive, care se adaptează la stările de procesare AI
- Gestionarea operațiilor AI asincrone folosind modele adecvate pentru experiența utilizatorului

**Optimizarea performanței**
- Profilarea și optimizarea performanței inferenței AI pe diferite configurații hardware
- Implementarea gestionării eficiente a memoriei pentru modelele lingvistice mari
- Proiectarea aplicațiilor care se adaptează elegant în funcție de capabilitățile hardware disponibile
- Aplicarea strategiilor de memorare în cache pentru operațiile AI utilizate frecvent

**Pregătirea pentru producție**
- Implementarea gestionării cuprinzătoare a erorilor și a mecanismelor de rezervă
- Proiectarea telemetriei și monitorizării performanței aplicațiilor AI
- Aplicarea celor mai bune practici de securitate pentru stocarea și execuția modelelor AI locale
- Planificarea strategiilor de implementare pentru aplicații de întreprindere și de consum

### Înțelegere comercială și strategică

**Arhitectura aplicațiilor AI**
- Proiectarea arhitecturilor hibride care optimizează procesarea AI locală și în cloud
- Evaluarea compromisurilor dintre dimensiunea modelului, precizie și viteza inferenței
- Planificarea arhitecturilor fluxurilor de date care mențin confidențialitatea și permit inteligența
- Implementarea unor soluții AI eficiente din punctul de vedere al costurilor, care se adaptează cererii utilizatorilor

**Poziționarea pe piață**
- Înțelegerea avantajelor competitive ale aplicațiilor AI native pentru Windows
- Identificarea cazurilor de utilizare în care AI pe dispozitiv oferă experiențe superioare utilizatorilor
- Dezvoltarea strategiilor de lansare pe piață pentru aplicații Windows îmbunătățite cu AI
- Poziționarea aplicațiilor pentru a valorifica avantajele ecosistemului Windows

## Exemple AI pentru Windows App SDK

Windows App SDK oferă exemple cuprinzătoare care demonstrează integrarea AI în mai multe cadre de lucru și scenarii de implementare. Aceste exemple sunt referințe esențiale pentru înțelegerea modelelor de dezvoltare AI pentru Windows.

### Exemple Windows AI Foundry

| Exemplu | Cadru de lucru | Domeniu de interes | Caracteristici principale |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integrarea API-urilor Windows AI | Aplicație WinUI completă care demonstrează API-urile Windows AI, optimizarea ARM64 și implementarea cu pachet |

**Tehnologii principale:**
- API-uri Windows AI
- Cadru de lucru WinUI 3
- Optimizare pentru platforma ARM64
- Compatibilitate cu PC-urile Copilot+
- Implementarea aplicațiilor cu pachet

**Cerințe preliminare:**
- Windows 11, se recomandă un PC Copilot+
- Visual Studio 2022
- Configurație de compilare ARM64
- Windows App SDK 1.8.1+

### Exemple Windows ML

#### Exemple C++

| Exemplu | Tip | Domeniu de interes | Caracteristici principale |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplicație de consolă | Windows ML de bază | Descoperirea EP-urilor, opțiuni pentru linia de comandă, compilarea modelelor |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplicație de consolă | Implementare dependentă de cadru | Runtime partajat, amprentă de implementare mai mică |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplicație de consolă | Implementare autonomă | Implementare independentă, fără dependențe de runtime |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Utilizarea bibliotecii | WindowsML într-o bibliotecă partajată, gestionarea memoriei |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demonstrație | Tutorial ResNet | Conversia modelului, compilarea EP-urilor, tutorial Build 2025 |

#### Exemple C# Aplicații

**Aplicații de consolă**

| Exemplu | Tip | Domeniu de interes | Caracteristici principale |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Aplicație de consolă | Integrare C# de bază | Utilizarea funcțiilor auxiliare partajate, interfață pentru linia de comandă |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demonstrație | Tutorial ResNet | Conversia modelului, compilarea EP-urilor, tutorial Build 2025 |

**Aplicații GUI**

| Exemplu | Cadru de lucru | Domeniu de interes | Caracteristici principale |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | GUI desktop | Clasificarea imaginilor cu interfață WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | GUI tradițional | Clasificarea imaginilor cu Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | GUI modern | Clasificarea imaginilor cu interfață WinUI 3 |

#### Exemple Python

| Exemplu | Limbaj | Domeniu de interes | Caracteristici principale |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Clasificarea imaginilor | Legături Python pentru WinML, procesarea imaginilor în lot |

### Cerințe preliminare pentru exemple

**Cerințe de sistem:**
- PC cu Windows 11, versiunea 24H2 (compilarea 26100) sau o versiune ulterioară
- Visual Studio 2022 cu încărcăturile de lucru C++ și .NET
- Windows App SDK 1.8.1 sau o versiune ulterioară
- Python 3.10-3.13 pentru exemplele Python pe dispozitive x64 și ARM64

**Specifice Windows AI Foundry:**
- Se recomandă un PC Copilot+ pentru performanță optimă
- Configurație de compilare ARM64 pentru exemplele Windows AI
- Este necesară identitatea pachetului (aplicațiile fără pachet nu mai sunt acceptate)

### Flux de lucru comun pentru exemple

Majoritatea exemplelor Windows ML urmează acest tipar standard:

1. **Inițializarea mediului** - Crearea mediului ONNX Runtime
2. **Înregistrarea furnizorilor de execuție** - Descoperirea și înregistrarea acceleratoarelor hardware disponibile (CPU, GPU, NPU)
3. **Încărcarea modelului** - Încărcarea modelului ONNX, cu posibilitatea compilării pentru hardware-ul vizat
4. **Preprocesarea intrării** - Conversia imaginilor/datelor în formatul de intrare al modelului
5. **Executarea inferenței** - Executarea modelului și obținerea predicțiilor
6. **Procesarea rezultatelor** - Aplicarea softmax și afișarea predicțiilor principale

### Fișiere de model utilizate

| Model | Scop | Inclus | Note |
|-------|---------|----------|-------|
| SqueezeNet | Clasificare ușoară a imaginilor | ✅ Inclus | Preantrenat, gata de utilizare |
| ResNet-50 | Clasificare a imaginilor de înaltă precizie | ❌ Necesită conversie | Folosiți [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) pentru conversie |

### Compatibilitate hardware

Toate exemplele detectează și utilizează automat hardware-ul disponibil:
- **CPU** - Compatibilitate universală cu toate dispozitivele Windows
- **GPU** - Detectare automată și optimizare pentru hardware-ul grafic disponibil
- **NPU** - Valorifică unitățile de procesare neuronală pe dispozitivele compatibile (PC-uri Copilot+)

## Componentele platformei Windows AI Foundry

### 1. API-uri Windows AI

API-urile Windows AI oferă capabilități AI gata de utilizare, bazate pe modele de pe dispozitiv și optimizate pentru eficiență și performanță pe PC-urile Copilot+, cu o configurare minimă.

#### Categorii principale de API-uri

**Modelul lingvistic Phi Silica**
- Model lingvistic compact, dar puternic, pentru generarea de text și raționament
- Optimizat pentru inferență în timp real, cu un consum minim de energie
- Acceptă ajustarea fină personalizată folosind tehnici LoRA
- Integrare cu căutarea semantică și regăsirea cunoștințelor din Windows

**API-uri de viziune computerizată**
- **Recunoașterea textului (OCR)**: Extragerea textului din imagini cu precizie ridicată
- **Super-rezoluție a imaginilor**: Mărirea imaginilor folosind modele AI locale
- **Segmentarea imaginilor**: Identificarea și izolarea anumitor obiecte din imagini
- **Descrierea imaginilor**: Generarea unor descrieri textuale detaliate pentru conținutul vizual
- **Ștergerea obiectelor**: Eliminarea obiectelor nedorite din imagini prin completare inteligentă cu AI

**Capabilități multimodale**
- **Integrare între viziune și limbaj**: Combinarea înțelegerii textului și a imaginilor
- **Căutare semantică**: Activarea interogărilor în limbaj natural pentru conținut multimedia
- **Regăsirea cunoștințelor**: Crearea unor experiențe de căutare inteligente cu date locale

### 2. Foundry Local

Foundry Local le oferă dezvoltatorilor acces rapid la modele lingvistice open-source, gata de utilizare, pe dispozitivele Windows cu procesoare de siliciu, permițându-le să răsfoiască, să testeze, să interacționeze cu și să implementeze modele în aplicații locale.

#### Aplicații demonstrative Foundry Local

Depozitul [Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) oferă exemple cuprinzătoare pentru mai multe limbaje de programare și cadre de lucru, demonstrând diverse modele de integrare și cazuri de utilizare.

| Exemplu | Limbaj/Cadru de lucru | Domeniu de interes | Caracteristici principale |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Implementare RAG | Integrare Semantic Kernel, depozit vectorial Qdrant, încorporări JINA, ingestia documentelor, chat în flux continuu |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Aplicație desktop de chat | Chat multiplatformă, comutare locală/între modele cloud, integrare OpenAI SDK, flux în timp real |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Integrare de bază | Utilizare simplă a SDK-ului, inițializarea modelului, funcționalități de bază pentru chat |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Integrare de bază | Utilizarea SDK-ului Python, răspunsuri în flux continuu, API compatibil cu OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Integrare de sistem | Utilizarea SDK-ului de nivel inferior, operații asincrone, client HTTP reqwest |

#### Categorii de exemple în funcție de cazul de utilizare

**RAG (Generare cu regăsire augmentată)**
- **dotNET/rag**: Implementare RAG completă folosind Semantic Kernel, baza de date vectorială Qdrant și încorporări JINA
- **Arhitectură**: Ingestia documentelor → Segmentarea textului → Încorporări vectoriale → Căutare după similaritate → Răspunsuri cu context
- **Tehnologii**: Microsoft.SemanticKernel, Qdrant.Client, încorporări BERT ONNX, completare de chat în flux continuu

**Aplicații desktop**
- **electron/foundry-chat**: Aplicație de chat pregătită pentru producție, cu comutare între modele locale și/cloud
- **Caracteristici**: Selector de modele, răspunsuri în flux continuu, gestionarea erorilor, implementare multiplatformă
- **Arhitectură**: Proces principal Electron, comunicație IPC, scripturi preload securizate

**Exemple de integrare SDK**
- **JavaScript (Node.js)**: Interacțiune de bază cu modelul și răspunsuri în flux continuu
- **Python**: Utilizarea API-ului compatibil cu OpenAI, cu flux asincron
- **Rust**: Integrare de nivel inferior cu reqwest și tokio pentru operații asincrone

#### Cerințe preliminare pentru exemplele Foundry Local

**Cerințe de sistem:**
- Windows 11 cu Foundry Local instalat
- Node.js v16+ pentru JavaScript/exemple Electron
- .NET 8.0+ pentru C# exemple
- Python 3.10+ pentru exemple Python
- Rust 1.70+ pentru exemple Rust

**Instalare:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Configurare specifică exemplelor

**Exemplu RAG dotNET:**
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

**Exemplu de chat Electron:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Exemple Rust:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Caracteristici cheie

**Catalog de modele**
- Colecție cuprinzătoare de modele open-source preoptimizate
- Modele optimizate pentru CPU-uri, GPU-uri și NPU-uri, gata pentru implementare imediată
- Compatibilitate cu familii populare de modele, inclusiv Llama, Mistral, Phi și modele specializate pentru domenii specifice

**Integrare CLI**
- Interfață de linie de comandă pentru gestionarea și implementarea modelelor
- Fluxuri de lucru automatizate pentru optimizare și cuantizare
- Integrare cu medii populare de dezvoltare și cu pipeline-uri/CI/CD

**Implementare locală**
- Funcționare complet offline, fără dependențe de cloud
- Compatibilitate cu formate și configurații de modele personalizate
- Servire eficientă a modelelor, cu optimizare automată pentru hardware

### 3. Windows ML

Windows ML servește drept platformă AI de bază și runtime integrat pentru inferență în Windows, permițând dezvoltatorilor să implementeze eficient modele personalizate pe întregul ecosistem hardware Windows.

#### Avantajele arhitecturii

**Compatibilitate universală cu hardware-ul**
- Optimizare automată pentru procesoare AMD, Intel, NVIDIA și Qualcomm
- Compatibilitate cu execuția pe CPU, GPU și NPU, cu comutare transparentă
- Abstracție hardware care elimină necesitatea optimizării specifice platformei

**Flexibilitatea modelelor**
- Compatibilitate cu formatul de model ONNX și conversie automată din cadre de lucru populare
- Implementarea modelelor personalizate cu performanță de nivel de producție
- Integrare cu arhitecturile de aplicații Windows existente

**Integrare enterprise**
- Compatibilitate cu cadrele de securitate și conformitate Windows
- Compatibilitate cu instrumentele enterprise de implementare și gestionare
- Integrare cu sistemele Windows de gestionare și monitorizare a dispozitivelor

## Fluxul de lucru pentru dezvoltare

### Etapa 1: Configurarea mediului și a instrumentelor

**Pregătirea mediului de dezvoltare**
1. Instalați Visual Studio 2022 cu componentele de lucru C++ și .NET
2. Instalați Windows App SDK 1.8.1 sau o versiune ulterioară
3. Configurați instrumentele CLI Windows AI Foundry
4. Configurați extensia AI Toolkit pentru Visual Studio Code
5. Configurați instrumente de profilare și monitorizare a performanței
6. Asigurați configurarea compilării ARM64 pentru optimizarea Copilot+ PC

**Configurarea depozitului de exemple**
1. Clonați depozitul [Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Navigați la `Samples/WindowsAIFoundry/cs-winui` pentru exemple de API Windows AI
3. Navigați la `Samples/WindowsML` pentru exemple Windows ML cuprinzătoare
4. Consultați [cerințele de compilare](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) pentru platformele vizate

**Explorarea AI Dev Gallery**
- Explorați aplicațiile demonstrative și implementările de referință
- Testați API-urile Windows AI cu demonstrații interactive
- Consultați codul sursă pentru bune practici și modele de implementare
- Identificați exemplele relevante pentru cazul dvs. specific de utilizare

### Etapa 2: Selectarea și integrarea modelelor

**Analiza cerințelor**
- Definiți cerințele funcționale pentru capabilitățile AI
- Stabiliți limitele de performanță și obiectivele de optimizare
- Evaluați cerințele de confidențialitate și securitate
- Planificați arhitectura de implementare și strategiile de scalare

**Evaluarea modelelor**
- Folosiți Foundry Local pentru a testa modele open-source pentru cazul dvs. de utilizare
- Comparați API-urile Windows AI cu cerințele modelelor personalizate
- Evaluați compromisurile dintre dimensiunea modelului, precizie și viteza de inferență
- Prototipați abordări de integrare cu modelele selectate

### Etapa 3: Dezvoltarea aplicației

**Integrarea de bază**
- Implementați integrarea API-urilor Windows AI cu gestionarea adecvată a erorilor
- Proiectați interfețe de utilizator care să țină cont de fluxurile de lucru pentru procesarea AI
- Implementați strategii de memorare în cache și optimizare pentru inferența modelelor
- Adăugați telemetrie și monitorizare pentru performanța operațiunilor AI

**Testare și validare**
- Testați aplicațiile pe diferite configurații hardware Windows
- Validați indicatorii de performanță în diverse condiții de încărcare
- Implementați testarea automatizată pentru a asigura fiabilitatea funcționalității AI
- Testați experiența utilizatorului pentru caracteristicile îmbunătățite cu AI

### Etapa 4: Optimizare și implementare

**Optimizarea performanței**
- Profilați performanța aplicației pe configurațiile hardware vizate
- Optimizați utilizarea memoriei și strategiile de încărcare a modelelor
- Implementați un comportament adaptiv în funcție de capabilitățile hardware disponibile
- Ajustați experiența utilizatorului pentru diferite scenarii de performanță

**Implementarea în producție**
- Împachetați aplicațiile cu dependențele corespunzătoare ale modelelor AI
- Implementați mecanisme de actualizare pentru modele și logica aplicației
- Configurați monitorizarea și analiza pentru mediile de producție
- Planificați strategiile de lansare pentru implementări enterprise și destinate consumatorilor

## Exemple practice de implementare

### Exemplul 1: Aplicație inteligentă pentru procesarea documentelor

Creați o aplicație Windows care procesează documente folosind mai multe capabilități AI:

**Tehnologii utilizate:**
- Phi Silica pentru rezumarea documentelor și răspunsuri la întrebări
- API-uri OCR pentru extragerea textului din documente scanate
- API-uri de descriere a imaginilor pentru analiza diagramelor și graficelor
- Modele ONNX personalizate pentru clasificarea documentelor

**Abordarea implementării:**
- Proiectați o arhitectură modulară cu componente AI interschimbabile
- Implementați procesarea asincronă pentru loturi mari de documente
- Adăugați indicatori de progres și suport pentru anularea operațiilor de durată
- Includeți funcționarea offline pentru procesarea documentelor sensibile

### Exemplul 2: Sistem de gestionare a inventarului pentru retail

Creați un sistem de inventar bazat pe AI pentru aplicații de retail:

**Tehnologii utilizate:**
- Segmentarea imaginilor pentru identificarea produselor
- Modele de viziune personalizate pentru clasificarea mărcilor și categoriilor
- Implementarea Foundry Local a modelelor lingvistice specializate pentru retail
- Integrare cu sistemele POS și de inventar existente

**Abordarea implementării:**
- Construiți integrarea camerei pentru scanarea produselor în timp real
- Implementați recunoașterea codurilor de bare și a produselor vizuale
- Adăugați interogări în limbaj natural despre inventar, folosind modele lingvistice locale
- Proiectați o arhitectură scalabilă pentru implementarea în mai multe magazine

### Exemplul 3: Asistent pentru documentația medicală

Dezvoltați un instrument de documentare medicală care protejează confidențialitatea:

**Tehnologii utilizate:**
- Phi Silica pentru generarea notelor medicale și sprijinirea deciziilor clinice
- OCR pentru digitizarea fișelor medicale scrise de mână
- Modele lingvistice medicale personalizate implementate prin Windows ML
- Stocare locală de vectori pentru regăsirea informațiilor medicale

**Abordarea implementării:**
- Asigurați funcționarea complet offline pentru protejarea confidențialității pacienților
- Implementați validarea și sugerarea terminologiei medicale
- Adăugați jurnalizarea de audit pentru conformitatea cu reglementările
- Proiectați integrarea cu sistemele existente de dosare medicale electronice

## Strategii de optimizare a performanței

### Dezvoltare adaptată la hardware

**Optimizarea NPU**
- Proiectați aplicații care să folosească capabilitățile NPU ale PC-urilor Copilot+
- Implementați revenirea fără întreruperi la GPU/și CPU pe dispozitivele fără NPU
- Optimizați formatele modelelor pentru accelerarea specifică NPU
- Monitorizați utilizarea NPU și caracteristicile termice

**Gestionarea memoriei**
- Implementați strategii eficiente de încărcare și memorare în cache a modelelor
- Folosiți maparea memoriei pentru modelele mari, reducând astfel timpul de pornire
- Proiectați aplicații cu consum redus de memorie pentru dispozitive cu resurse limitate
- Implementați cuantizarea modelelor pentru optimizarea memoriei

**Eficiența bateriei**
- Optimizați operațiunile AI pentru un consum minim de energie
- Implementați procesarea adaptivă în funcție de nivelul bateriei
- Proiectați procesarea eficientă în fundal pentru operațiunile AI continue
- Folosiți instrumente de profilare a consumului pentru a optimiza utilizarea energiei

### Considerații privind scalabilitatea

**Execuția cu mai multe fire**
- Proiectați operațiuni AI sigure pentru fire de execuție, destinate procesării concurente
- Implementați distribuirea eficientă a sarcinilor între nucleele disponibile
- Folosiți modele/async/await pentru operațiuni AI neblocante
- Planificați optimizarea pool-ului de fire de execuție pentru diferite configurații hardware

**Strategii de memorare în cache**
- Implementați memorarea inteligentă în cache pentru operațiunile AI utilizate frecvent
- Proiectați strategii de invalidare a cache-ului pentru actualizările modelelor
- Folosiți memorarea persistentă în cache pentru operațiunile costisitoare de preprocesare
- Implementați memorarea distribuită în cache pentru scenarii cu mai mulți utilizatori

## Cele mai bune practici de securitate și confidențialitate

### Protecția datelor

**Procesare locală**
- Asigurați-vă că datele sensibile nu părăsesc niciodată dispozitivul local
- Implementați stocarea securizată pentru modelele AI și datele temporare
- Folosiți caracteristicile de securitate Windows pentru izolarea aplicațiilor
- Aplicați criptarea modelelor stocate și a rezultatelor intermediare ale procesării

**Securitatea modelelor**
- Validați integritatea modelelor înainte de încărcare și execuție
- Implementați mecanisme securizate de actualizare a modelelor
- Folosiți modele semnate pentru a preveni modificarea neautorizată
- Aplicați controale de acces pentru fișierele modelelor și configurații

### Considerații privind conformitatea

**Alinierea la reglementări**
- Proiectați aplicații care să respecte GDPR, HIPAA și alte cerințe de reglementare
- Implementați jurnalizarea de audit pentru procesele de luare a deciziilor AI
- Asigurați transparența rezultatelor generate de AI
- Permiteți utilizatorilor să controleze procesarea datelor de către AI

**Securitate enterprise**
- Integrați-vă cu politicile de securitate enterprise Windows
- Asigurați suport pentru implementarea gestionată prin instrumente de management enterprise
- Implementați controale de acces bazate pe roluri pentru caracteristicile AI
- Furnizați controale administrative pentru funcționalitatea AI

## Depanare și diagnosticare

### Provocări comune în dezvoltare

**Probleme de configurare a compilării**
- Asigurați configurarea platformei ARM64 pentru exemplele de API Windows AI
- Verificați compatibilitatea versiunii Windows App SDK (Este necesară versiunea 1.8.1 sau ulterioară)
- Verificați dacă identitatea pachetului este configurată corect (necesară pentru API-urile Windows AI)
- Validați dacă instrumentele de compilare acceptă versiunea cadrului de lucru vizat

**Probleme la încărcarea modelelor**
- Validați compatibilitatea modelelor ONNX cu Windows ML
- Verificați integritatea fișierelor modelului și cerințele de format
- Verificați cerințele privind capabilitățile hardware pentru anumite modele
- Depanați problemele de alocare a memoriei în timpul încărcării modelelor
- Asigurați înregistrarea furnizorului de execuție pentru accelerarea hardware

**Considerații privind modul de implementare**
- **Mod autonom**: Complet acceptat, dar cu o dimensiune mai mare a implementării
- **Mod dependent de cadru de lucru**: Amprentă redusă, dar necesită un runtime partajat
- **Aplicații fără pachet**: Nu mai sunt acceptate pentru API-urile Windows AI
- Folosiți `dotnet run -p:Platform=ARM64 -p:SelfContained=true` pentru implementarea ARM64 autonomă

**Probleme de performanță**
- Profilați performanța aplicației pe diferite configurații hardware
- Identificați blocajele din pipeline-urile de procesare AI
- Optimizați operațiunile de preprocesare și postprocesare a datelor
- Implementați monitorizarea performanței și alertele

**Dificultăți de integrare**
- Depanați problemele de integrare a API-urilor cu gestionarea adecvată a erorilor
- Validați formatele datelor de intrare și cerințele de preprocesare
- Testați temeinic cazurile-limită și condițiile de eroare
- Implementați jurnalizarea cuprinzătoare pentru depanarea problemelor din producție

### Instrumente și tehnici de depanare

**Integrarea cu Visual Studio**
- Folosiți depanatorul AI Toolkit pentru analiza execuției modelelor
- Implementați profilarea performanței pentru operațiunile AI
- Depanați operațiunile AI asincrone cu gestionarea adecvată a excepțiilor
- Folosiți instrumente de profilare a memoriei pentru optimizare

**Instrumente Windows AI Foundry**
- Folosiți CLI-ul Foundry Local pentru testarea și validarea modelelor
- Folosiți instrumentele de testare a API-urilor Windows AI pentru verificarea integrării
- Implementați jurnalizarea personalizată pentru monitorizarea operațiunilor AI
- Creați teste automatizate pentru a asigura fiabilitatea funcționalității AI

## Pregătirea aplicațiilor pentru viitor

### Tehnologii emergente

**Hardware de generație următoare**
- Proiectați aplicații care să folosească viitoarele capabilități NPU
- Planificați creșterea dimensiunii și complexității modelelor
- Implementați arhitecturi adaptive pentru hardware-ul în continuă evoluție
- Luați în considerare algoritmi pregătiți pentru calculul cuantic, pentru compatibilitate viitoare

**Capabilități AI avansate**
- Pregătiți-vă pentru integrarea AI multimodală, cu suport pentru mai multe tipuri de date
- Planificați colaborarea AI în timp real între mai multe dispozitive
- Proiectați pentru capabilități de învățare federată
- Luați în considerare arhitecturi hibride de inteligență edge-cloud

### Învățare și adaptare continuă

**Actualizări ale modelelor**
- Implementați mecanisme de actualizare fără întreruperi a modelelor
- Proiectați aplicații care să se adapteze la capabilitățile îmbunătățite ale modelelor
- Planificați compatibilitatea inversă cu modelele existente
- Implementați testarea/A/B pentru evaluarea performanței modelelor

**Evoluția caracteristicilor**
- Proiectați arhitecturi modulare care să permită adăugarea de capabilități AI noi
- Planificați integrarea viitoarelor API-uri Windows AI
- Implementați indicatoare de caracteristici pentru lansarea treptată a capabilităților
- Proiectați interfețe de utilizator care să se adapteze la caracteristicile AI îmbunătățite

## Concluzie

Dezvoltarea Edge AI pentru Windows reprezintă convergența dintre capabilitățile AI puternice și platforma Windows robustă, sigură și scalabilă. Stăpânind ecosistemul Windows AI Foundry, dezvoltatorii pot crea aplicații inteligente care oferă experiențe excepționale utilizatorilor, respectând în același timp cele mai înalte standarde de confidențialitate, securitate și performanță.

Combinația dintre API-urile Windows AI, Foundry Local și Windows ML oferă o bază fără egal pentru dezvoltarea următoarei generații de aplicații Windows inteligente. Pe măsură ce AI continuă să evolueze, platforma Windows garantează că aplicațiile dvs. vor putea scala odată cu tehnologiile emergente, păstrând compatibilitatea și performanța pe diversul ecosistem hardware Windows.

Indiferent dacă dezvoltați aplicații pentru consumatori, soluții enterprise sau instrumente specializate pentru anumite industrii, dezvoltarea Edge AI pentru Windows vă permite să creați experiențe inteligente, receptive și profund integrate, care valorifică pe deplin potențialul dispozitivelor Windows moderne.

## Resurse suplimentare

### Documentație și învățare
- [Documentația Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Referință pentru API-urile Windows AI](https://learn.microsoft.com/windows/ai/apis/)
- [Începeți să creați o aplicație cu API-urile Windows AI](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Introducere în Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Prezentare generală Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Cerințe de sistem pentru Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Configurarea mediului de dezvoltare Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Depozite de exemple și cod
- [Exemple Windows App SDK - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Exemple Windows App SDK - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Exemple de inferență ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Depozitul de exemple Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples)

### Instrumente de dezvoltare
- [AI Toolkit pentru Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Exemple Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Instrumente de conversie a modelelor](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Asistență tehnică
- [Documentația Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Documentația ONNX Runtime](https://onnxruntime.ai/docs/)
- [Documentația Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Raportați probleme - Exemple Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Comunitate și asistență
- [Comunitatea dezvoltatorilor Windows](https://developer.microsoft.com/en-us/windows/)
- [Blogul Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Formare AI Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Acest ghid este conceput să evolueze odată cu ecosistemul Windows AI, care avansează rapid. Actualizările regulate asigură alinierea la cele mai recente capabilități ale platformei și la cele mai bune practici de dezvoltare.*

[08. Practică cu Microsoft Foundry Local - Set complet de instrumente pentru dezvoltatori](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->