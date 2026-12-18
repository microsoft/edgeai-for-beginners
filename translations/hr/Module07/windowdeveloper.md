# Vodič za razvoj rubnih AI rješenja za Windows

## Uvod

Dobro došli u razvoj rubnih AI rješenja za Windows – sveobuhvatan vodič za izradu inteligentnih aplikacija koje koriste mogućnosti AI-ja na uređaju putem Microsoftove platforme Windows AI Foundry. Ovaj je vodič namijenjen razvojnim inženjerima za Windows koji žele integrirati najsuvremenije mogućnosti rubnog AI-ja u svoje aplikacije i pritom iskoristiti cijeli raspon hardverskog ubrzanja u sustavu Windows.

### Prednosti AI-ja u sustavu Windows

Windows AI Foundry objedinjuje pouzdanu i sigurnu platformu koja podržava cijeli životni ciklus razvoja AI-ja – od odabira i preciznog ugađanja modela do optimizacije i implementacije u arhitekturama s procesorima CPU, GPU, NPU i hibridnim oblakom. Platforma demokratizira razvoj AI-ja nudeći:

- **Hardverska apstrakcija**: Besprijekornu implementaciju na čipovima AMD, Intel, NVIDIA i Qualcomm
- **Inteligencija na uređaju**: AI koji štiti privatnost i u cijelosti se izvršava na lokalnom hardveru
- **Optimizirane performanse**: Modele unaprijed optimizirane za hardverske konfiguracije sustava Windows
- **Spremnost za tvrtke**: Sigurnosne značajke i značajke usklađenosti na razini produkcijskih sustava

### Windows ML 
Windows Machine Learning (ML) omogućuje programerima u jeziku C#, C++ i Pythonu lokalno pokretanje ONNX AI modela na računalima sa sustavom Windows putem ONNX Runtimea, uz automatsko upravljanje pružateljima izvršavanja za različiti hardver (procesorima CPU, GPU i NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) može se koristiti s modelima iz okvira PyTorch, Tensorflow/Keras, TFLite, scikit-learn i drugih okvira.


![WindowsML Dijagram koji prikazuje ONNX model koji prolazi kroz Windows ML, a zatim dolazi do jedinica NPU, GPU i CPU.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML pruža zajedničku kopiju ONNX Runtimea za cijeli sustav Windows i mogućnost dinamičkog preuzimanja pružatelja izvršavanja (EP-ova).

### Zašto odabrati Windows za rubni AI?

**Univerzalna hardverska podrška**
Windows ML automatski optimizira hardver u cijelom ekosustavu sustava Windows, čime se osiguravaju optimalne performanse vaših AI aplikacija bez obzira na temeljnu arhitekturu čipa.

**Integrirano okruženje za izvršavanje AI-ja**
Ugrađeni modul za zaključivanje Windows ML uklanja potrebu za složenim postavljanjem, pa se razvojni inženjeri mogu usredotočiti na logiku aplikacije, a ne na infrastrukturu.

**Optimizacija za Copilot+ PC**
Namjenski izrađeni API-ji osmišljeni posebno za novu generaciju uređaja sa sustavom Windows i posebnim jedinicama za neuronsku obradu (NPU-ovima) koji pružaju iznimne performanse po vatu.

**Ekosustav za razvojne inženjere**
Bogati alati, uključujući integraciju sa sustavom Visual Studio, opsežnu dokumentaciju i ogledne aplikacije koje ubrzavaju razvojne cikluse.

## Ciljevi učenja

Po završetku ovog vodiča za razvoj rubnih AI rješenja za Windows ovladat ćete ključnim vještinama za izradu produkcijskih AI aplikacija na platformi Windows.

### Temeljne tehničke kompetencije

**Ovladavanje platformom Windows AI Foundry**
- Razumjeti arhitekturu i komponente platforme Windows AI Foundry
- Snalaženje u cijelom životnom ciklusu razvoja AI-ja u ekosustavu sustava Windows
- Primjena najboljih sigurnosnih praksi za AI aplikacije na uređaju
- Optimizacija aplikacija za različite hardverske konfiguracije sustava Windows

**Stručnost u integraciji API-ja**
- Ovladati Windows AI API-jima za tekstualne, vizualne i multimodalne aplikacije
- Integrirati jezični model Phi Silica za generiranje teksta i zaključivanje
- Implementirati mogućnosti računalnog vida pomoću ugrađenih API-ja za obradu slika
- Prilagoditi unaprijed uvježbane modele pomoću tehnika LoRA (prilagodbe niskog ranga) tehnika

**Implementacija platforme Foundry Local**
- Pregledavati, procjenjivati i implementirati jezične modele otvorenog koda pomoću sučelja naredbenog retka Foundry Local
- Razumjeti optimizaciju i kvantizaciju modela za lokalnu implementaciju
- Implementirati izvanmrežne AI mogućnosti koje rade bez internetske veze
- Upravljati životnim ciklusima modela i ažuriranjima u produkcijskim okruženjima

**Implementacija Windows ML-a**
- Prenijeti prilagođene ONNX modele u aplikacije sustava Windows pomoću Windows ML-a
- Iskoristiti automatsko hardversko ubrzanje na arhitekturama CPU, GPU i NPU
- Implementirati zaključivanje u stvarnom vremenu uz optimalno korištenje resursa
- Osmisliti skalabilne AI aplikacije za razne kategorije uređaja sa sustavom Windows

### Vještine razvoja aplikacija

**Razvoj za više platformi u sustavu Windows**
- Izraditi aplikacije s AI-jem pomoću .NET MAUI-ja za univerzalnu implementaciju u sustavu Windows
- Integrirati mogućnosti AI-ja u aplikacije Win32, UWP i progresivne web-aplikacije
- Implementirati responzivne dizajne korisničkog sučelja koji se prilagođavaju stanjima obrade AI-ja
- Obrađivati asinkrone AI operacije uz odgovarajuće obrasce korisničkog iskustva

**Optimizacija performansi**
- Profilirati i optimizirati performanse zaključivanja AI-ja u različitim hardverskim konfiguracijama
- Implementirati učinkovito upravljanje memorijom za velike jezične modele
- Osmisliti aplikacije koje se prilagođavaju dostupnim hardverskim mogućnostima
- Primijeniti strategije predmemoriranja za često korištene AI operacije

**Spremnost za produkciju**
- Implementirati sveobuhvatnu obradu pogrešaka i rezervne mehanizme
- Osmisliti telemetriju i praćenje performansi AI aplikacija
- Primijeniti najbolje sigurnosne prakse za pohranu i izvršavanje lokalnih AI modela
- Planirati strategije implementacije za poslovne i potrošačke aplikacije

### Poslovno i strateško razumijevanje

**Arhitektura AI aplikacija**
- Osmisliti hibridne arhitekture koje optimiziraju obradu AI-ja na uređaju i u oblaku
- Procijeniti kompromise između veličine modela, točnosti i brzine zaključivanja
- Planirati arhitekture tijeka podataka koje čuvaju privatnost i omogućuju inteligentnu obradu
- Implementirati isplativa AI rješenja koja se prilagođavaju zahtjevima korisnika

**Pozicioniranje na tržištu**
- Razumjeti konkurentske prednosti AI aplikacija izvornih za Windows
- Prepoznati slučajeve upotrebe u kojima AI na uređaju pruža bolje korisničko iskustvo
- Razviti strategije izlaska na tržište za AI-obogaćene aplikacije za Windows
- Pozicionirati aplikacije tako da iskoriste prednosti ekosustava sustava Windows

## Ogledni primjeri AI-ja u Windows App SDK-u

Windows App SDK nudi sveobuhvatne ogledne primjere koji prikazuju integraciju AI-ja u više okvira i scenarija implementacije. Ti su primjeri ključne referencije za razumijevanje obrazaca razvoja AI-ja za Windows.

### Ogledni primjeri platforme Windows AI Foundry

| Ogledni primjer | Okvir | Područje primjene | Ključne značajke |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integracija API-ja sustava Windows AI | Cjelovita aplikacija WinUI koja demonstrira Windows AI API-je, optimizaciju ARM64 i implementaciju u paketu |

**Ključne tehnologije:**
- Windows AI API-ji
- Okvir WinUI 3
- Optimizacija platforme ARM64
- Kompatibilnost s Copilot+ PC-jem
- Implementacija aplikacija u paketu

**Preduvjeti:**
- Preporučuje se Windows 11 na računalu Copilot+ PC
- Visual Studio 2022
- Konfiguracija međuverzije ARM64
- Windows App SDK 1.8.1 ili noviji

### Ogledni primjeri Windows ML-a

#### Ogledni primjeri za C++

| Ogledni primjer | Vrsta | Područje primjene | Ključne značajke |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolna aplikacija | Osnove Windows ML-a | Otkrivanje EP-ova, mogućnosti naredbenog retka, kompilacija modela |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolna aplikacija | Implementacija okvira | Zajedničko okruženje za izvršavanje, manji otisak implementacije |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolna aplikacija | Samostalna implementacija | Samostalna implementacija bez ovisnosti o okruženju za izvršavanje |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Upotreba biblioteke | WindowsML u zajedničkoj biblioteci, upravljanje memorijom |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demonstracija | Vodič za ResNet | Pretvorba modela, kompilacija EP-a, vodič za Build 2025 |

#### C# ogledni primjeri

**Konzolne aplikacije**

| Ogledni primjer | Vrsta | Područje primjene | Ključne značajke |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Konzolna aplikacija | Osnovna integracija za C# # | Upotreba zajedničkog pomoćnog programa, sučelje naredbenog retka |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demonstracija | Vodič za ResNet | Pretvorba modela, kompilacija EP-a, vodič za Build 2025 |

**Aplikacije s grafičkim sučeljem**

| Ogledni primjer | Okvir | Područje primjene | Ključne značajke |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Grafičko sučelje za stolna računala | Klasifikacija slika uz sučelje WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Tradicionalno grafičko sučelje | Klasifikacija slika uz Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Moderno grafičko sučelje | Klasifikacija slika uz sučelje WinUI 3 |

#### Ogledni primjeri za Python

| Ogledni primjer | Jezik | Područje primjene | Ključne značajke |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Klasifikacija slika | Povezivanja WinML-a za Python, skupna obrada slika |

### Preduvjeti za ogledne primjere

**Zahtjevi sustava:**
- Računalo sa sustavom Windows 11, verzija 24H2 (međuverzija 26100) ili novija
- Visual Studio 2022 s radnim opterećenjima za C++ i .NET
- Windows App SDK 1.8.1 ili noviji
- Python 3.10–3.13 za ogledne primjere za Python na uređajima x64 i ARM64

**Posebni zahtjevi za Windows AI Foundry:**
- Preporučuje se Copilot+ PC za optimalne performanse
- Konfiguracija međuverzije ARM64 za ogledne primjere Windows AI-ja
- Potreban je identitet paketa (nepakirane aplikacije više nisu podržane)

### Uobičajeni tijek rada oglednih primjera

Većina oglednih primjera za Windows ML slijedi ovaj standardni obrazac:

1. **Inicijalizacija okruženja** - Stvoriti okruženje ONNX Runtime
2. **Registracija pružatelja izvršavanja** - Otkriti i registrirati dostupne hardverske akceleratore (CPU, GPU, NPU)
3. **Učitavanje modela** - Učitati ONNX model i po želji ga kompilirati za ciljnu platformu
4. **Predobrada ulaza** - Pretvoriti slikovne/podatke u ulazni format modela
5. **Pokretanje zaključivanja** - Izvršiti model i dobiti predviđanja
6. **Obrada rezultata** - Primijeniti softmax i prikazati najbolja predviđanja

### Datoteke modela koje se koriste

| Model | Namjena | Uključen | Napomene |
|-------|---------|----------|-------|
| SqueezeNet | Klasifikacija slika male težine | ✅ Uključen | Unaprijed uvježban, spreman za upotrebu |
| ResNet-50 | Visokotočna klasifikacija slika | ❌ Potrebna je pretvorba | Upotrijebite [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) za pretvorbu |

### Hardverska podrška

Svi ogledni primjeri automatski otkrivaju dostupan hardver i koriste ga:
- **CPU** - Univerzalna podrška na svim uređajima sa sustavom Windows
- **GPU** - Automatsko otkrivanje i optimizacija za dostupan grafički hardver
- **NPU** - Koriste se jedinice za neuronsku obradu na podržanim uređajima (Copilot+ PC)

## Komponente platforme Windows AI Foundry

### 1. Windows AI API-ji

Windows AI API-ji pružaju AI mogućnosti spremne za upotrebu, koje pokreću modeli na uređaju i optimizirane su za učinkovitost i performanse na uređajima Copilot+ PC uz minimalno potrebno postavljanje.

#### Osnovne kategorije API-ja

**Jezični model Phi Silica**
- Malen, ali snažan jezični model za generiranje teksta i zaključivanje
- Optimiziran za zaključivanje u stvarnom vremenu uz minimalnu potrošnju energije
- Podrška za prilagođeno precizno ugađanje pomoću tehnika LoRA
- Integracija sa semantičkim pretraživanjem i dohvaćanjem znanja u sustavu Windows

**API-ji za računalni vid**
- **Prepoznavanje teksta (OCR)**: Izdvajanje teksta iz slika uz visoku točnost
- **Povećanje razlučivosti slika**: Povećavanje slika pomoću lokalnih AI modela
- **Segmentacija slika**: Prepoznavanje i izdvajanje određenih objekata na slikama
- **Opisivanje slika**: Generiranje detaljnih tekstualnih opisa vizualnog sadržaja
- **Uklanjanje objekata**: Uklanjanje neželjenih objekata sa slika ispunjavanjem područja uz pomoć AI-ja

**Multimodalne mogućnosti**
- **Integracija vida i jezika**: Kombiniranje razumijevanja teksta i slika
- **Semantičko pretraživanje**: Omogućivanje upita prirodnim jezikom za multimedijski sadržaj
- **Dohvaćanje znanja**: Izrada inteligentnih mogućnosti pretraživanja s lokalnim podacima

### 2. Foundry Local

Foundry Local razvojnim inženjerima omogućuje brz pristup jezičnim modelima otvorenog koda spremnima za upotrebu na čipovima za Windows te pregledavanje, testiranje, interakciju s modelima i njihovu implementaciju u lokalnim aplikacijama.

#### Ogledne aplikacije Foundry Local

U [spremištu Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) nalaze se sveobuhvatni ogledni primjeri za više programskih jezika i okvira koji prikazuju razne obrasce integracije i slučajeve upotrebe.

| Ogledni primjer | Jezik/Okvir | Područje primjene | Ključne značajke |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Implementacija RAG-a | Integracija sa Semantic Kernelom, vektorska baza Qdrant, ugrađivanja JINA, unos dokumenata, razgovor u strujanju |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Aplikacija za razgovor na stolnom računalu | Razgovor na više platformi, prebacivanje između lokalnih i/oblačnih modela, integracija s OpenAI SDK-om, strujanje u stvarnom vremenu |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Osnovna integracija | Jednostavna upotreba SDK-a, inicijalizacija modela, osnovna funkcionalnost razgovora |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Osnovna integracija | Upotreba Python SDK-a, odgovori u strujanju, API kompatibilan s OpenAI-jem |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Integracija sustava | Niskorazinska upotreba SDK-a, asinkrone operacije, HTTP klijent reqwest |

#### Kategorije oglednih primjera prema slučaju upotrebe

**RAG (Generiranje uz dohvaćanje)**
- **dotNET/rag**: Cjelovita implementacija RAG-a pomoću Semantic Kernela, vektorske baze podataka Qdrant i ugrađivanja JINA
- **Arhitektura**: Unos dokumenata → podjela teksta u odsječke → vektorska ugrađivanja → pretraživanje sličnosti → odgovori koji uvažavaju kontekst
- **Tehnologije**: Microsoft.SemanticKernel, Qdrant.Client, BERT ONNX ugrađivanja, dovršavanje razgovora u strujanju

**Aplikacije za stolna računala**
- **electron/foundry-chat**: Aplikacija za razgovor spremna za produkciju s prebacivanjem između lokalnih i/oblačnih modela
- **Značajke**: Odabir modela, odgovori u strujanju, obrada pogrešaka, implementacija na više platformi
- **Arhitektura**: Glavni proces Electron, komunikacija IPC, sigurne skripte za preload

**Primjeri integracije SDK-a**
- **JavaScript (Node.js)**: Osnovna interakcija s modelom i odgovori u strujanju
- **Python**: Upotreba API-ja kompatibilnog s OpenAI-jem uz asinkrono strujanje
- **Rust**: Niskorazinska integracija s reqwestom i tokiom za asinkrone operacije

#### Preduvjeti za ogledne primjere Foundry Local

**Zahtjevi sustava:**
- Windows 11 s instaliranim Foundry Localom
- Node.js v16+ za JavaScript/primjeri za Electron
- .NET 8.0+ za C# primjeri
- Python 3.10+ za Python primjere
- Rust 1.70+ za Rust primjere

**Instalacija:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Postavljanje specifično za primjer

**dotNET RAG primjer:**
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

**Electron Chat primjer:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Rust primjeri:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Ključne značajke

**Katalog modela**
- Opsežna zbirka unaprijed optimiziranih modela otvorenog koda
- Modeli optimizirani za CPU-ove, GPU-ove i NPU-ove, spremni za neposrednu implementaciju
- Podrška za popularne obitelji modela, uključujući Llamu, Mistral, Phi i specijalizirane modele za pojedine domene

**Integracija s CLI-jem**
- Sučelje naredbenog retka za upravljanje modelima i njihovu implementaciju
- Automatizirani tijekovi rada za optimizaciju i kvantizaciju
- Integracija s popularnim razvojnim okruženjima i CI/CD cjevovodima

**Lokalna implementacija**
- Potpuno izvanmrežni rad bez ovisnosti o oblaku
- Podrška za prilagođene formate modela i konfiguracije
- Učinkovito posluživanje modela uz automatsku optimizaciju hardvera

### 3. Windows ML

Windows ML služi kao temeljna platforma za AI i integrirano okruženje za zaključivanje u sustavu Windows te razvojnim inženjerima omogućuje učinkovitu implementaciju prilagođenih modela na širokom ekosustavu hardvera sustava Windows.

#### Prednosti arhitekture

**Univerzalna podrška za hardver**
- Automatska optimizacija za čipove AMD-a, Intela, NVIDIA-e i Qualcomma
- Podrška za izvršavanje na CPU-u, GPU-u i NPU-u uz neprimjetno prebacivanje
- Apstrakcija hardvera kojom se uklanja potreba za optimizacijom specifičnom za platformu

**Fleksibilnost modela**
- Podrška za format modela ONNX uz automatsku pretvorbu iz popularnih okvira
- Implementacija prilagođenih modela uz performanse na razini produkcije
- Integracija s postojećim arhitekturama aplikacija za Windows

**Integracija u poduzeću**
- Kompatibilnost sa sigurnosnim okvirima i okvirima usklađenosti sustava Windows
- Podrška za alate za implementaciju i upravljanje u poduzeću
- Integracija sa sustavima za upravljanje i nadzor uređaja sa sustavom Windows

## Tijek rada za razvoj

### Faza 1: Postavljanje okruženja i konfiguracija alata

**Priprema razvojnog okruženja**
1. Instalirajte Visual Studio 2022 s radnim opterećenjima za C++ i .NET
2. Instalirajte Windows App SDK 1.8.1 ili noviji
3. Konfigurirajte alate Windows AI Foundry CLI
4. Postavite proširenje AI Toolkit za Visual Studio Code
5. Postavite alate za profiliranje i nadzor performansi
6. Osigurajte konfiguraciju međuverzije ARM64 radi optimizacije za Copilot+ PC

**Postavljanje repozitorija primjera**
1. Klonirajte repozitorij [Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Otvorite `Samples/WindowsAIFoundry/cs-winui` za primjere Windows AI API-ja
3. Otvorite `Samples/WindowsML` za opsežne primjere za Windows ML
4. Pregledajte [zahtjeve za međuverziju](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) za ciljne platforme

**Istraživanje galerije AI Dev Gallery**
- Istražite ogledne aplikacije i referentne implementacije
- Isprobajte Windows AI API-je uz interaktivne demonstracije
- Pregledajte izvorni kod radi uvida u najbolje prakse i obrasce
- Pronađite relevantne primjere za svoj konkretni slučaj upotrebe

### Faza 2: Odabir i integracija modela

**Analiza zahtjeva**
- Definirajte funkcionalne zahtjeve za mogućnosti AI-ja
- Utvrdite ograničenja performansi i ciljeve optimizacije
- Procijenite zahtjeve za privatnost i sigurnost
- Isplanirajte arhitekturu implementacije i strategije skaliranja

**Procjena modela**
- Upotrijebite Foundry Local za testiranje modela otvorenog koda za svoj slučaj upotrebe
- Usporedite Windows AI API-je s potrebama prilagođenih modela
- Procijenite kompromise između veličine modela, točnosti i brzine zaključivanja
- Izradite prototip pristupa integraciji s odabranim modelima

### Faza 3: Razvoj aplikacije

**Temeljna integracija**
- Implementirajte integraciju s Windows AI API-jima uz pravilnu obradu pogrešaka
- Osmislite korisnička sučelja prilagođena tijekovima rada za obradu pomoću AI-ja
- Implementirajte strategije predmemoriranja i optimizacije zaključivanja modela
- Dodajte telemetriju i nadzor performansi AI operacija

**Testiranje i provjera valjanosti**
- Testirajte aplikacije na različitim hardverskim konfiguracijama sustava Windows
- Provjerite metrike performansi pri različitim opterećenjima
- Implementirajte automatizirano testiranje pouzdanosti funkcionalnosti AI-ja
- Provedite testiranje korisničkog iskustva za značajke poboljšane AI-jem

### Faza 4: Optimizacija i implementacija

**Optimizacija performansi**
- Profilirajte performanse aplikacije na ciljnim hardverskim konfiguracijama
- Optimizirajte upotrebu memorije i strategije učitavanja modela
- Implementirajte prilagodljivo ponašanje ovisno o dostupnim mogućnostima hardvera
- Prilagodite korisničko iskustvo različitim scenarijima performansi

**Implementacija u produkciju**
- Zapakirajte aplikacije s odgovarajućim ovisnostima o AI modelima
- Implementirajte mehanizme ažuriranja modela i logike aplikacije
- Konfigurirajte nadzor i analitiku za produkcijska okruženja
- Isplanirajte strategije postupnog uvođenja za poduzeća i potrošače

## Primjeri praktične implementacije

### Primjer 1: Aplikacija za inteligentnu obradu dokumenata

Izradite aplikaciju za Windows koja obrađuje dokumente pomoću više mogućnosti AI-ja:

**Upotrijebljene tehnologije:**
- Phi Silica za sažimanje dokumenata i odgovaranje na pitanja
- OCR API-ji za izdvajanje teksta iz skeniranih dokumenata
- API-ji za opis slika za analizu grafikona i dijagrama
- Prilagođeni ONNX modeli za klasifikaciju dokumenata

**Pristup implementaciji:**
- Osmislite modularnu arhitekturu s priključivim AI komponentama
- Implementirajte asinkronu obradu velikih skupova dokumenata
- Dodajte indikatore napretka i mogućnost otkazivanja dugotrajnih operacija
- Uključite izvanmrežni rad za obradu osjetljivih dokumenata

### Primjer 2: Sustav za upravljanje zalihama u maloprodaji

Izradite sustav zaliha za maloprodajne aplikacije koji pokreće AI:

**Upotrijebljene tehnologije:**
- Segmentacija slika za prepoznavanje proizvoda
- Prilagođeni modeli računalnog vida za klasifikaciju robnih marki i kategorija
- Implementacija specijaliziranih jezičnih modela za maloprodaju putem Foundry Local
- Integracija s postojećim POS sustavima i sustavima zaliha

**Pristup implementaciji:**
- Izradite integraciju kamere za skeniranje proizvoda u stvarnom vremenu
- Implementirajte prepoznavanje barkodova i vizualno prepoznavanje proizvoda
- Dodajte upite o zalihama na prirodnom jeziku pomoću lokalnih jezičnih modela
- Osmislite skalabilnu arhitekturu za implementaciju u više trgovina

### Primjer 3: Pomoćnik za medicinsku dokumentaciju

Razvijte alat za medicinsku dokumentaciju koji štiti privatnost:

**Upotrijebljene tehnologije:**
- Phi Silica za izradu medicinskih bilješki i podršku kliničkom odlučivanju
- OCR za digitalizaciju rukom pisanih medicinskih zapisa
- Prilagođeni medicinski jezični modeli implementirani putem Windows ML-a
- Lokalna pohrana vektora za dohvat medicinskog znanja

**Pristup implementaciji:**
- Osigurajte potpuno izvanmrežni rad radi zaštite privatnosti pacijenata
- Implementirajte provjeru i predlaganje medicinske terminologije
- Dodajte zapisivanje revizijskog traga radi usklađenosti s propisima
- Osmislite integraciju s postojećim sustavima elektroničkih zdravstvenih kartona

## Strategije optimizacije performansi

### Razvoj prilagođen hardveru

**Optimizacija za NPU**
- Osmislite aplikacije koje iskorištavaju mogućnosti NPU-a na računalima Copilot+ PC
- Implementirajte neometan povratak na GPU/CPU na uređajima bez NPU-a
- Optimizirajte formate modela za ubrzanje specifično za NPU
- Pratite iskorištenost NPU-a i toplinske karakteristike

**Upravljanje memorijom**
- Implementirajte učinkovite strategije učitavanja i predmemoriranja modela
- Upotrijebite mapiranje memorije za velike modele kako biste skratili vrijeme pokretanja
- Osmislite aplikacije koje štedljivo koriste memoriju za uređaje s ograničenim resursima
- Implementirajte kvantizaciju modela radi optimizacije memorije

**Učinkovitost baterije**
- Optimizirajte AI operacije radi minimalne potrošnje energije
- Implementirajte prilagodljivu obradu ovisno o stanju baterije
- Osmislite učinkovitu pozadinsku obradu za neprekidne AI operacije
- Upotrijebite alate za profiliranje potrošnje energije radi optimizacije

### Razmatranja skalabilnosti

**Višenitnost**
- Osmislite sigurne AI operacije za istodobnu obradu
- Implementirajte učinkovitu raspodjelu rada na dostupne jezgre
- Upotrijebite async/await obrasce za neblokirajuće AI operacije
- Planirajte optimizaciju skupa dretvi za različite hardverske konfiguracije

**Strategije predmemoriranja**
- Implementirajte inteligentno predmemoriranje često korištenih AI operacija
- Osmislite strategije za poništavanje predmemorije pri ažuriranju modela
- Upotrijebite trajnu predmemoriju za zahtjevne operacije predobrade
- Implementirajte distribuirano predmemoriranje za scenarije s više korisnika

## Najbolje prakse za sigurnost i privatnost

### Zaštita podataka

**Lokalna obrada**
- Osigurajte da osjetljivi podaci nikad ne napuste lokalni uređaj
- Implementirajte sigurnu pohranu AI modela i privremenih podataka
- Upotrijebite sigurnosne značajke sustava Windows za izolaciju aplikacija
- Primijenite šifriranje na pohranjene modele i međurezultate obrade

**Sigurnost modela**
- Provjerite cjelovitost modela prije učitavanja i izvršavanja
- Implementirajte sigurne mehanizme ažuriranja modela
- Upotrijebite potpisane modele radi sprječavanja neovlaštenih izmjena
- Primijenite kontrole pristupa datotekama modela i konfiguraciji

### Razmatranja usklađenosti

**Usklađenost s propisima**
- Osmislite aplikacije koje ispunjavaju zahtjeve GDPR-a, HIPAA-e i drugih propisa
- Implementirajte zapisivanje revizijskog traga za procese donošenja odluka pomoću AI-ja
- Omogućite transparentnost rezultata koje generira AI
- Omogućite korisnicima kontrolu nad obradom podataka pomoću AI-ja

**Sigurnost u poduzeću**
- Integrirajte se sa sigurnosnim pravilima za poduzeća u sustavu Windows
- Podržite upravljanu implementaciju putem alata za upravljanje u poduzeću
- Implementirajte kontrole pristupa AI značajkama na temelju uloga
- Omogućite administrativne kontrole za funkcionalnosti AI-ja

## Otklanjanje poteškoća i uklanjanje pogrešaka

### Uobičajeni razvojni izazovi

**Problemi s konfiguracijom međuverzije**
- Osigurajte konfiguraciju platforme ARM64 za primjere Windows AI API-ja
- Provjerite kompatibilnost verzije Windows App SDK-a (Potrebna je verzija 1.8.1 ili novija)
- Provjerite je li identitet paketa pravilno konfiguriran (potrebno za Windows AI API-je)
- Provjerite podržavaju li alati za međuverziju verziju ciljnog okvira

**Problemi s učitavanjem modela**
- Provjerite kompatibilnost ONNX modela sa sustavom Windows ML
- Provjerite cjelovitost datoteke modela i zahtjeve za format
- Provjerite zahtjeve za hardverske mogućnosti za određene modele
- Otklonite pogreške pri dodjeli memorije tijekom učitavanja modela
- Osigurajte registraciju pružatelja izvršavanja za hardversko ubrzanje

**Razmatranja načina implementacije**
- **Samostalni način rada**: Potpuno podržan, ali zahtijeva veći prostor za implementaciju
- **Način rada ovisan o okviru**: Manji instalacijski paket, ali zahtijeva zajedničko okruženje izvođenja
- **Aplikacije bez paketa**: Više nije podržano za Windows AI API-je
- Upotrijebite `dotnet run -p:Platform=ARM64 -p:SelfContained=true` za samostalnu implementaciju ARM64

**Problemi s performansama**
- Profilirajte performanse aplikacije na različitim hardverskim konfiguracijama
- Pronađite uska grla u cjevovodima AI obrade
- Optimizirajte operacije predobrade i naknadne obrade podataka
- Implementirajte nadzor performansi i upozorenja

**Poteškoće s integracijom**
- Otklonite poteškoće s integracijom API-ja uz pravilnu obradu pogrešaka
- Provjerite formate ulaznih podataka i zahtjeve za predobradu
- Temeljito testirajte rubne slučajeve i uvjete pogrešaka
- Implementirajte opsežno zapisivanje radi otklanjanja poteškoća u produkciji

### Alati i tehnike za uklanjanje pogrešaka

**Integracija s Visual Studiom**
- Upotrijebite program za ispravljanje pogrešaka AI Toolkit za analizu izvršavanja modela
- Implementirajte profiliranje performansi AI operacija
- Otklanjajte pogreške u asinkronim AI operacijama uz pravilno rukovanje iznimkama
- Upotrijebite alate za profiliranje memorije radi optimizacije

**Alati Windows AI Foundry**
- Iskoristite Foundry Local CLI za testiranje i provjeru valjanosti modela
- Upotrijebite alate za testiranje Windows AI API-ja radi provjere integracije
- Implementirajte prilagođeno zapisivanje za nadzor AI operacija
- Izradite automatizirane testove za pouzdanost funkcionalnosti AI-ja

## Priprema aplikacija za budućnost

### Tehnologije u nastajanju

**Hardver sljedeće generacije**
- Osmislite aplikacije koje iskorištavaju buduće mogućnosti NPU-a
- Planirajte povećanje veličine i složenosti modela
- Implementirajte prilagodljive arhitekture za hardver koji se razvija
- Razmotrite algoritme spremne za kvantna računala radi buduće kompatibilnosti

**Napredne mogućnosti AI-ja**
- Pripremite se za integraciju multimodalnog AI-ja s više vrsta podataka
- Planirajte suradnički AI u stvarnom vremenu na više uređaja
- Osmislite podršku za federirano učenje
- Razmotrite hibridne arhitekture inteligencije na rubu mreže i u oblaku

### Kontinuirano učenje i prilagodba

**Ažuriranja modela**
- Implementirajte neometane mehanizme ažuriranja modela
- Osmislite aplikacije koje se prilagođavaju poboljšanim mogućnostima modela
- Planirajte povratnu kompatibilnost s postojećim modelima
- Implementirajte A/B testiranje za procjenu performansi modela

**Razvoj značajki**
- Osmislite modularne arhitekture koje podržavaju nove mogućnosti AI-ja
- Planirajte integraciju nadolazećih Windows AI API-ja
- Implementirajte zastavice značajki za postupno uvođenje mogućnosti
- Osmislite korisnička sučelja koja se prilagođavaju poboljšanim značajkama AI-ja

## Zaključak

Razvoj rubnog AI-ja za Windows objedinjuje moćne mogućnosti AI-ja s robusnom, sigurnom i skalabilnom platformom Windows. Ovladavanjem ekosustavom Windows AI Foundry razvojni inženjeri mogu izrađivati inteligentne aplikacije koje pružaju iznimno korisničko iskustvo, uz najviše standarde privatnosti, sigurnosti i performansi.

Kombinacija Windows AI API-ja, Foundry Local i Windows ML-a pruža jedinstven temelj za izradu nove generacije inteligentnih aplikacija za Windows. Kako se AI nastavlja razvijati, platforma Windows osigurava da će vaše aplikacije pratiti nove tehnologije, a istodobno zadržati kompatibilnost i performanse na raznolikom ekosustavu hardvera sustava Windows.

Bilo da izrađujete potrošačke aplikacije, rješenja za poduzeća ili specijalizirane alate za pojedine djelatnosti, razvoj rubnog AI-ja za Windows omogućuje vam stvaranje inteligentnih, responzivnih i duboko integriranih iskustava koja iskorištavaju puni potencijal modernih uređaja sa sustavom Windows.

## Dodatni resursi

### Dokumentacija i učenje
- [Dokumentacija za Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Referenca za Windows AI API-je](https://learn.microsoft.com/windows/ai/apis/)
- [Početak izrade aplikacije pomoću Windows AI API-ja](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Početak rada s Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Pregled sustava Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Zahtjevi sustava za Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Postavljanje razvojnog okruženja za Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Primjeri repozitorija i koda
- [Windows App SDK Samples – Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples – Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Primjeri zaključivanja u ONNX Runtimeu](https://github.com/microsoft/onnxruntime-inference-examples)
- [Repozitorij Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)

### Razvojni alati
- [AI Toolkit za Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Primjeri za Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Alati za pretvorbu modela](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Tehnička podrška
- [Dokumentacija za Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Dokumentacija za ONNX Runtime](https://onnxruntime.ai/docs/)
- [Dokumentacija za Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Prijava problema – Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Zajednica i podrška
- [Zajednica razvojnih inženjera za Windows](https://developer.microsoft.com/en-us/windows/)
- [Blog Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Microsoft Learn – obuka za AI](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Ovaj je vodič osmišljen tako da se razvija zajedno s brzorastućim ekosustavom Windows AI-ja. Redovita ažuriranja osiguravaju usklađenost s najnovijim mogućnostima platforme i najboljim razvojnim praksama.*

[08. Praktičan rad s Microsoft Foundry Local – cjelovit komplet alata za razvojne inženjere](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->