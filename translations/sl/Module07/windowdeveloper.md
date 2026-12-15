# Vodnik za razvoj robne umetne inteligence v sistemu Windows

## Uvod

Dobrodošli v vodniku za razvoj robne umetne inteligence v sistemu Windows – obsežnem vodniku za izdelavo inteligentnih aplikacij, ki izkoriščajo moč umetne inteligence v napravi s platformo Microsoft Windows AI Foundry. Vodnik je namenjen razvijalcem za Windows, ki želijo v svoje aplikacije vključiti najsodobnejše zmogljivosti robne umetne inteligence in hkrati izkoristiti celoten nabor strojnega pospeševanja sistema Windows.

### Prednosti umetne inteligence v sistemu Windows

Windows AI Foundry je enotna, zanesljiva in varna platforma, ki podpira celoten življenjski cikel razvoja umetne inteligence – od izbire in prilagajanja modelov do optimizacije in uvajanja v arhitekturah CPU, GPU, NPU ter hibridnega oblaka. Platforma demokratizira razvoj umetne inteligence in zagotavlja:

- **Abstrakcija strojne opreme**: Nemoteno uvajanje na silicijevih čipih AMD, Intel, NVIDIA in Qualcomm
- **Inteligenca v napravi**: Umetna inteligenca, ki varuje zasebnost in deluje v celoti na lokalni strojni opremi
- **Optimizirana zmogljivost**: Modeli, vnaprej optimizirani za konfiguracije strojne opreme sistema Windows
- **Pripravljeno za podjetja**: Varnostne funkcije in funkcije skladnosti, primerne za produkcijsko okolje

### Windows ML 
Windows Machine Learning (ML) omogoča razvijalcem C#, C++ in Python izvajanje lokalnih modelov umetne inteligence ONNX v računalnikih s sistemom Windows prek ONNX Runtime, s samodejnim upravljanjem ponudnikov izvajanja za različno strojno opremo (CPU, GPU in NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) je mogoče uporabljati z modeli iz ogrodij PyTorch, Tensorflow/Keras, TFLite, scikit-learn in drugih.


![WindowsML Shema prikazuje model ONNX, ki gre skozi Windows ML in nato doseže enote NPU, GPU in CPU.l](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML zagotavlja skupno sistemsko kopijo ONNX Runtime za Windows in možnost dinamičnega prenosa ponudnikov izvajanja (EP).

### Zakaj Windows za robno umetno inteligenco?

**Univerzalna podpora strojni opremi**
Windows ML samodejno optimizira delovanje na celotnem ekosistemu Windows, zato vaše aplikacije umetne inteligence delujejo optimalno ne glede na arhitekturo uporabljenega silicija.

**Vgrajeno izvajalno okolje za umetno inteligenco**
Vgrajeni mehanizem za sklepanje Windows ML odpravlja zahtevno nastavitev, zato se lahko razvijalci osredotočijo na logiko aplikacije namesto na infrastrukturo.

**Optimizacija za Copilot+ PC**
Namenski API-ji, zasnovani posebej za naprave Windows naslednje generacije z namenskim nevronskim procesorjem (NPU) za izjemno zmogljivost na vat.

**Ekosistem za razvijalce**
Bogata zbirka orodij, vključno z integracijo v Visual Studio, obsežno dokumentacijo in vzorčnimi aplikacijami, ki pospešujejo razvojne cikle.

## Cilji učenja

Po končanem vodniku za razvoj robne umetne inteligence v sistemu Windows boste obvladali ključna znanja za izdelavo produkcijsko pripravljenih aplikacij umetne inteligence na platformi Windows.

### Temeljne tehnične kompetence

**Obvladovanje Windows AI Foundry**
- Razumeti arhitekturo in komponente platforme Windows AI Foundry
- Usvojiti celoten življenjski cikel razvoja umetne inteligence v ekosistemu Windows
- Uvesti najboljše varnostne prakse za aplikacije umetne inteligence v napravi
- Optimizirati aplikacije za različne konfiguracije strojne opreme sistema Windows

**Strokovno znanje o integraciji API-jev**
- Obvladati API-je Windows AI za besedilne, vizualne in večmodalne aplikacije
- Vključiti jezikovni model Phi Silica za ustvarjanje besedila in sklepanje
- Uvesti zmogljivosti računalniškega vida z vgrajenimi API-ji za obdelavo slik
- Prilagoditi vnaprej naučene modele s tehnikami LoRA (prilagajanje z nizkim rangom) tehnike

**Uvedba Foundry Local**
- Brskati po odprtokodnih jezikovnih modelih, jih ovrednotiti in uvesti z vmesnikom CLI Foundry Local
- Razumeti optimizacijo modelov in kvantizacijo za lokalno uvajanje
- Uvesti zmogljivosti umetne inteligence brez povezave, ki delujejo brez internetne povezave
- Upravljati življenjske cikle modelov in njihove posodobitve v produkcijskih okoljih

**Uvajanje Windows ML**
- Vključiti modele ONNX po meri v aplikacije Windows z uporabo Windows ML
- Izkoristiti samodejno strojno pospeševanje v arhitekturah CPU, GPU in NPU
- Uvesti sklepanje v realnem času z optimalno uporabo virov
- Načrtovati razširljive aplikacije umetne inteligence za različne kategorije naprav Windows

### Znanja za razvoj aplikacij

**Razvoj za več platform Windows**
- Izdelati aplikacije z umetno inteligenco z uporabo .NET MAUI za univerzalno uvajanje v sistemu Windows
- Vključiti zmogljivosti umetne inteligence v aplikacije Win32, UWP in progresivne spletne aplikacije
- Uvesti odzivne zasnove uporabniškega vmesnika, ki se prilagajajo stanju obdelave umetne inteligence
- Upravljati asinhrone operacije umetne inteligence z ustreznimi vzorci uporabniške izkušnje

**Optimizacija zmogljivosti**
- Profilirati in optimizirati zmogljivost sklepanja umetne inteligence v različnih konfiguracijah strojne opreme
- Uvesti učinkovito upravljanje pomnilnika za velike jezikovne modele
- Zasnovati aplikacije, ki se ustrezno prilagodijo glede na razpoložljive zmogljivosti strojne opreme
- Uporabiti strategije predpomnjenja za pogosto uporabljene operacije umetne inteligence

**Pripravljenost za produkcijo**
- Uvesti celovito obravnavo napak in nadomestne mehanizme
- Zasnovati telemetrijo in spremljanje zmogljivosti aplikacij umetne inteligence
- Uporabiti najboljše varnostne prakse za shranjevanje in izvajanje lokalnih modelov umetne inteligence
- Načrtovati strategije uvajanja za podjetniške in potrošniške aplikacije

### Poslovno in strateško razumevanje

**Arhitektura aplikacij umetne inteligence**
- Zasnovati hibridne arhitekture, ki optimizirajo porazdelitev obdelave umetne inteligence med napravo in oblakom
- Oceniti kompromise med velikostjo modela, natančnostjo in hitrostjo sklepanja
- Načrtovati arhitekture pretoka podatkov, ki ohranjajo zasebnost in omogočajo inteligentno obdelavo
- Uvesti stroškovno učinkovite rešitve umetne inteligence, ki se prilagajajo potrebam uporabnikov

**Pozicioniranje na trgu**
- Razumeti konkurenčne prednosti aplikacij umetne inteligence, zasnovanih izvirno za Windows
- Prepoznati primere uporabe, pri katerih umetna inteligenca v napravi zagotavlja boljšo uporabniško izkušnjo
- Razviti strategije vstopa na trg za aplikacije Windows z umetno inteligenco
- Pozicionirati aplikacije tako, da izkoristijo prednosti ekosistema Windows

## Vzorci umetne inteligence v Windows App SDK

Windows App SDK ponuja obsežne vzorce, ki prikazujejo integracijo umetne inteligence v več ogrodjih in scenarijih uvajanja. Ti vzorci so ključni viri za razumevanje razvojnih vzorcev umetne inteligence v sistemu Windows.

### Vzorci Windows AI Foundry

| Vzorec | Ogrodje | Področje uporabe | Ključne funkcije |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integracija API-jev Windows AI | Celovita aplikacija WinUI, ki prikazuje API-je Windows AI, optimizacijo ARM64 in paketno uvajanje |

**Ključne tehnologije:**
- API-ji Windows AI
- ogrodje WinUI 3
- optimizacija platforme ARM64
- združljivost s Copilot+ PC
- uvajanje paketnih aplikacij

**Predpogoji:**
- Priporočen je Windows 11 s Copilot+ PC
- Visual Studio 2022
- konfiguracija gradnje ARM64
- Windows App SDK 1.8.1 ali novejši

### Vzorci Windows ML

#### Vzorci C++

| Vzorec | Vrsta | Področje uporabe | Ključne funkcije |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolna aplikacija | Osnove Windows ML | odkrivanje EP, možnosti ukazne vrstice, prevajanje modelov |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolna aplikacija | Uvajanje ogrodja | skupno izvajalno okolje, manjši obseg uvajanja |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolna aplikacija | Samostojno uvajanje | samostojno uvajanje, brez odvisnosti od izvajalnega okolja |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Uporaba knjižnice | WindowsML v knjižnici v skupni rabi, upravljanje pomnilnika |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Predstavitev | Vadnica za ResNet | pretvorba modela, prevajanje EP, vadnica Build 2025 |

#### C# vzorci

**Konzolne aplikacije**

| Vzorec | Vrsta | Področje uporabe | Ključne funkcije |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Konzolna aplikacija | Osnove integracije C# integracija | uporaba skupnih pomožnih funkcij, vmesnik ukazne vrstice |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Predstavitev | Vadnica za ResNet | pretvorba modela, prevajanje EP, vadnica Build 2025 |

**Aplikacije z grafičnim uporabniškim vmesnikom**

| Vzorec | Ogrodje | Področje uporabe | Ključne funkcije |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Namizni grafični uporabniški vmesnik | klasifikacija slik z vmesnikom WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Tradicionalni grafični uporabniški vmesnik | klasifikacija slik z Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Sodoben grafični uporabniški vmesnik | klasifikacija slik z vmesnikom WinUI 3 |

#### Vzorci Python

| Vzorec | Jezik | Področje uporabe | Ključne funkcije |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Klasifikacija slik | vezave WinML za Python, paketna obdelava slik |

### Predpogoji za vzorce

**Sistemske zahteve:**
- Računalnik s sistemom Windows 11, različica 24H2 (gradnja 26100) ali novejšo
- Visual Studio 2022 z delovnimi obremenitvami C++ in .NET
- Windows App SDK 1.8.1 ali novejši
- Python 3.10–3.13 za vzorce Python v napravah x64 in ARM64

**Posebne zahteve za Windows AI Foundry:**
- Za optimalno zmogljivost je priporočen Copilot+ PC
- konfiguracija gradnje ARM64 za vzorce Windows AI
- Zahtevana je identiteta paketa (nepakirane aplikacije niso več podprte)

### Pogost potek dela z vzorci

Večina vzorcev Windows ML sledi temu standardnemu vzorcu:

1. **Inicializacija okolja** - Ustvarite okolje ONNX Runtime
2. **Registracija ponudnikov izvajanja** - Odkrijte in registrirajte razpoložljive strojne pospeševalnike (CPU, GPU in NPU)
3. **Nalaganje modela** - Naložite model ONNX in ga po želji prevedite za ciljno strojno opremo
4. **Predobdelava vhoda** - Pretvorite slikovne/podatke v vhodno obliko modela
5. **Izvajanje sklepanja** - Zaženite model in pridobite napovedi
6. **Obdelava rezultatov** - Uporabite softmax in prikažite najvišje uvrščene napovedi

### Uporabljene datoteke modelov

| Model | Namen | Vključen | Opombe |
|-------|---------|----------|-------|
| SqueezeNet | Lahka klasifikacija slik | ✅ Vključen | Vnaprej naučen in pripravljen za uporabo |
| ResNet-50 | Visokonatančna klasifikacija slik | ❌ Zahteva pretvorbo | Uporabite [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) za pretvorbo |

### Podpora strojni opremi

Vsi vzorci samodejno zaznajo in uporabijo razpoložljivo strojno opremo:
- **CPU** - Univerzalna podpora v vseh napravah Windows
- **GPU** - Samodejno zaznavanje in optimizacija za razpoložljivo grafično strojno opremo
- **NPU** - Uporablja nevronske procesne enote v podprtih napravah (Copilot+ PC)

## Komponente platforme Windows AI Foundry

### 1. API-ji Windows AI

API-ji Windows AI ponujajo zmogljivosti umetne inteligence, pripravljene za uporabo in podprte z modeli v napravi, optimizirane za učinkovitost in zmogljivost v napravah Copilot+ PC ter zahtevajo le minimalno nastavitev.

#### Osnovne kategorije API-jev

**Jezikovni model Phi Silica**
- Majhen, a zmogljiv jezikovni model za ustvarjanje besedila in sklepanje
- Optimiziran za sklepanje v realnem času z minimalno porabo energije
- Podpora za prilagojeno fino nastavitev s tehnikami LoRA
- Integracija s semantičnim iskanjem in pridobivanjem znanja v sistemu Windows

**API-ji za računalniški vid**
- **Prepoznavanje besedila (OCR)**: Z visoko natančnostjo izvleče besedilo iz slik
- **Povečanje ločljivosti slik**: Poveča ločljivost slik z uporabo lokalnih modelov umetne inteligence
- **Segmentacija slik**: Prepozna in izloči določene predmete na slikah
- **Opisovanje slik**: Ustvari podrobne besedilne opise vizualne vsebine
- **Odstranjevanje predmetov**: Z odstranjevanjem neželenih predmetov s slik s pomočjo umetne inteligence

**Večmodalne zmogljivosti**
- **Integracija vida in jezika**: Združuje razumevanje besedila in slik
- **Semantično iskanje**: Omogoča poizvedbe v naravnem jeziku po večpredstavnostni vsebini
- **Pridobivanje znanja**: Ustvarja inteligentne izkušnje iskanja z lokalnimi podatki

### 2. Foundry Local

Foundry Local razvijalcem omogoča hiter dostop do odprtokodnih jezikovnih modelov, pripravljenih za uporabo v sistemu Windows Silicon, ter ponuja možnost brskanja po modelih, njihovega preizkušanja, uporabe in uvajanja v lokalnih aplikacijah.

#### Vzorčne aplikacije Foundry Local

Repozitorij [Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) ponuja obsežne vzorce v več programskih jezikih in ogrodjih, ki prikazujejo različne vzorce integracije in primere uporabe.

| Vzorec | Jezik/Ogrodje | Področje uporabe | Ključne funkcije |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Izvedba RAG | integracija Semantic Kernel, vektorska shramba Qdrant, vdelave JINA, vnos dokumentov, pretočni klepet |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Namizna aplikacija za klepet | večplatformski klepet, preklapljanje med lokalnim in/oblačnim modelom, integracija OpenAI SDK, pretočno predvajanje v realnem času |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Osnovna integracija | preprosta uporaba SDK-ja, inicializacija modela, osnovne funkcije klepeta |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Osnovna integracija | uporaba SDK-ja Python, pretočni odgovori, API, združljiv z OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Sistemska integracija | nizkonivojska uporaba SDK-ja, asinhrone operacije, odjemalec HTTP reqwest |

#### Kategorije vzorcev glede na primer uporabe

**RAG (generiranje, podprto s priklicem)**
- **dotNET/rag**: Celovita izvedba RAG z uporabo Semantic Kernel, vektorske podatkovne zbirke Qdrant in vdelav JINA
- **Arhitektura**: Vnos dokumentov → razdelitev besedila na odseke → vektorske vdelave → iskanje podobnosti → odzivi, prilagojeni kontekstu
- **Tehnologije**: Microsoft.SemanticKernel, Qdrant.Client, vdelave BERT ONNX, pretočno dokončanje klepeta

**Namizne aplikacije**
- **electron/foundry-chat**: Aplikacija za klepet, pripravljena za produkcijsko uporabo, z lokalnim/preklapljanjem med oblačnimi modeli
- **Funkcije**: izbirnik modela, pretočni odzivi, obravnava napak, večplatformsko uvajanje
- **Arhitektura**: glavni proces Electron, komunikacija IPC, varni skripti preload

**Primeri integracije SDK-jev**
- **JavaScript (Node.js)**: Osnovna interakcija z modelom in pretočni odgovori
- **Python**: Uporaba API-ja, združljivega z OpenAI, z asinhrim pretočnim prenosom
- **Rust**: Nizkonivojska integracija z reqwest in tokio za asinhrone operacije

#### Predpogoji za vzorce Foundry Local

**Sistemske zahteve:**
- Windows 11 z nameščenim Foundry Local
- Node.js v16+ za vzorce JavaScript/vzorci Electron
- .NET 8.0+ za vzorce C# vzorci
- Python 3.10+ za vzorce Python
- Rust 1.70+ za vzorce Rust

**Namestitev:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Nastavitev, značilna za vzorec

**Vzorec RAG za dotNET:**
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

**Vzorec klepeta Electron:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/vzorci Rust:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Ključne funkcije

**Katalog modelov**
- Obsežna zbirka vnaprej optimiziranih odprtokodnih modelov
- Modeli, optimizirani za procesorje, grafične procesorje in NPU-je, pripravljeni za takojšnjo uvedbo
- Podpora priljubljenim družinam modelov, vključno z Llama, Mistral, Phi in specializiranimi domenskimi modeli

**Integracija CLI**
- Vmesnik ukazne vrstice za upravljanje modelov in uvedbo
- Samodejni poteki dela za optimizacijo in kvantizacijo
- Integracija s priljubljenimi razvojnimi okolji in cevovodi/CI

**Lokalna uvedba**
- Popolno delovanje brez povezave, brez odvisnosti od oblaka
- Podpora oblikam in konfiguracijam modelov po meri
- Učinkovito streženje modelov s samodejno optimizacijo strojne opreme

### 3. Windows ML

Windows ML je osrednja platforma za umetno inteligenco in integrirano izvajalno okolje za sklepanje v sistemu Windows, ki razvijalcem omogoča učinkovito uvajanje modelov po meri v širokem ekosistemu strojne opreme Windows.

#### Prednosti arhitekture

**Univerzalna podpora za strojno opremo**
- Samodejna optimizacija za silicijeve čipe AMD, Intel, NVIDIA in Qualcomm
- Podpora izvajanju na procesorju, grafičnem procesorju in NPU-ju s preglednim preklapljanjem
- Abstrakcija strojne opreme, ki odpravlja potrebo po optimizacijskem delu za posamezne platforme

**Prilagodljivost modelov**
- Podpora obliki modelov ONNX s samodejno pretvorbo iz priljubljenih ogrodij
- Uvajanje modelov po meri z zmogljivostjo za produkcijsko rabo
- Integracija z obstoječimi arhitekturami aplikacij Windows

**Integracija v podjetja**
- Združljivost z varnostnimi in skladnostnimi ogrodji Windows
- Podpora orodjem za uvajanje in upravljanje v podjetjih
- Integracija s sistemi za upravljanje in spremljanje naprav Windows

## Potek razvoja

### 1. faza: priprava okolja in konfiguracija orodij

**Priprava razvojnega okolja**
1. Namestite Visual Studio 2022 z delovnimi obremenitvami C++ in .NET
2. Namestite Windows App SDK 1.8.1 ali novejšo različico
3. Konfigurirajte orodja CLI Windows AI Foundry
4. Namestite razširitev AI Toolkit za Visual Studio Code
5. Pripravite orodja za profiliranje in spremljanje zmogljivosti
6. Zagotovite konfiguracijo gradnje ARM64 za optimizacijo Copilot+ PC

**Priprava vzorčnega skladišča**
1. Klonirajte [skladišče Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Pomaknite se do `Samples/WindowsAIFoundry/cs-winui` za primere uporabe API-ja Windows AI
3. Pomaknite se do `Samples/WindowsML` za obsežne primere Windows ML
4. Preglejte [zahteve za gradnjo](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) za ciljne platforme

**Raziskovanje galerije AI Dev Gallery**
- Raziščite vzorčne aplikacije in referenčne izvedbe
- Preizkusite API-je Windows AI z interaktivnimi predstavitvami
- Preglejte izvorno kodo in dobre prakse ter vzorce
- Določite ustrezne vzorce za svoj primer uporabe

### 2. faza: izbira in integracija modela

**Analiza zahtev**
- Določite funkcionalne zahteve za zmogljivosti umetne inteligence
- Določite omejitve zmogljivosti in cilje optimizacije
- Ocenite zahteve glede zasebnosti in varnosti
- Načrtujte arhitekturo uvajanja in strategije za prilagajanje obremenitvi

**Ocenjevanje modelov**
- Uporabite Foundry Local za preizkušanje odprtokodnih modelov za svoj primer uporabe
- Primerjajte API-je Windows AI z zahtevami modelov po meri
- Ocenite kompromise med velikostjo modela, natančnostjo in hitrostjo sklepanja
- Izdelajte prototipe pristopov integracije z izbranimi modeli

### 3. faza: razvoj aplikacije

**Osrednja integracija**
- Vključite API Windows AI z ustrezno obravnavo napak
- Oblikujte uporabniške vmesnike, prilagojene potekom dela z obdelavo umetne inteligence
- Uvedite strategije predpomnjenja in optimizacije za sklepanje modelov
- Dodajte telemetrijo in spremljanje zmogljivosti delovanja umetne inteligence

**Preizkušanje in potrjevanje**
- Preizkusite aplikacije v različnih konfiguracijah strojne opreme Windows
- Preverite meritve zmogljivosti pri različnih obremenitvah
- Uvedite samodejno preizkušanje zanesljivosti funkcij umetne inteligence
- Izvedite preizkuse uporabniške izkušnje s funkcijami, izboljšanimi z umetno inteligenco

### 4. faza: optimizacija in uvedba

**Optimizacija zmogljivosti**
- Profilirajte zmogljivost aplikacije v ciljnih konfiguracijah strojne opreme
- Optimizirajte porabo pomnilnika in strategije nalaganja modelov
- Uvedite prilagodljivo delovanje glede na razpoložljive zmogljivosti strojne opreme
- Prilagodite uporabniško izkušnjo različnim scenarijem zmogljivosti

**Uvedba v produkcijo**
- Zapakirajte aplikacije z ustreznimi odvisnostmi modelov umetne inteligence
- Uvedite mehanizme za posodabljanje modelov in logike aplikacije
- Konfigurirajte spremljanje in analitiko za produkcijska okolja
- Načrtujte strategije postopne uvedbe za podjetja in potrošnike

## Primeri praktične izvedbe

### Primer 1: aplikacija za inteligentno obdelavo dokumentov

Izdelajte aplikacijo Windows, ki obdeluje dokumente z več zmogljivostmi umetne inteligence:

**Uporabljene tehnologije:**
- Phi Silica za povzemanje dokumentov in odgovarjanje na vprašanja
- API-ji OCR za pridobivanje besedila iz optično prebranih dokumentov
- API-ji za opisovanje slik za analizo grafikonov in diagramov
- Modeli ONNX po meri za razvrščanje dokumentov

**Pristop k izvedbi:**
- Oblikujte modularno arhitekturo z zamenljivimi komponentami umetne inteligence
- Uvedite asinhrono obdelavo velikih serij dokumentov
- Dodajte kazalnike napredka in možnost preklica dolgotrajnih opravil
- Zagotovite delovanje brez povezave za obdelavo občutljivih dokumentov

### Primer 2: sistem za upravljanje zalog v maloprodaji

Ustvarite sistem zalog za maloprodajne aplikacije, ki ga poganja umetna inteligenca:

**Uporabljene tehnologije:**
- Segmentacija slik za prepoznavanje izdelkov
- Modeli vida po meri za razvrščanje blagovnih znamk in kategorij
- Uvedba specializiranih jezikovnih modelov za maloprodajo prek Foundry Local
- Integracija z obstoječimi sistemi POS in sistemi za upravljanje zalog

**Pristop k izvedbi:**
- Vzpostavite integracijo kamere za sprotno skeniranje izdelkov
- Uvedite prepoznavanje črtnih kod in vizualno prepoznavanje izdelkov
- Dodajte poizvedbe o zalogah v naravnem jeziku z uporabo lokalnih jezikovnih modelov
- Oblikujte prilagodljivo arhitekturo za uvedbo v več trgovinah

### Primer 3: pomočnik za zdravstveno dokumentacijo

Razvijte orodje za zdravstveno dokumentacijo, ki varuje zasebnost:

**Uporabljene tehnologije:**
- Phi Silica za ustvarjanje zdravstvenih zapisov in podporo kliničnemu odločanju
- OCR za digitalizacijo ročno napisanih zdravstvenih zapisov
- Medicinski jezikovni modeli po meri, uvedeni prek Windows ML
- Lokalna vektorska shramba za iskanje zdravstvenega znanja

**Pristop k izvedbi:**
- Zagotovite popolno delovanje brez povezave za varovanje zasebnosti pacientov
- Uvedite preverjanje in predloge medicinske terminologije
- Dodajte beleženje revizijskih sledi za skladnost s predpisi
- Oblikujte integracijo z obstoječimi sistemi elektronskih zdravstvenih zapisov

## Strategije optimizacije zmogljivosti

### Razvoj ob upoštevanju strojne opreme

**Optimizacija NPU**
- Oblikujte aplikacije tako, da izkoristijo zmogljivosti NPU v računalnikih Copilot+ PC
- Uvedite nemoten preklop na grafični procesor/in procesor v napravah brez NPU
- Optimizirajte oblike modelov za pospeševanje, značilno za NPU
- Spremljajte izkoriščenost NPU in toplotne značilnosti

**Upravljanje pomnilnika**
- Uvedite učinkovite strategije nalaganja in predpomnjenja modelov
- Za velike modele uporabite preslikavo pomnilnika, da skrajšate čas zagona
- Oblikujte aplikacije z majhno porabo pomnilnika za naprave z omejenimi viri
- Za optimizacijo pomnilnika uvedite kvantizacijo modelov

**Učinkovitost porabe baterije**
- Optimizirajte postopke umetne inteligence za čim manjšo porabo energije
- Uvedite prilagodljivo obdelavo glede na stanje baterije
- Oblikujte učinkovito obdelavo v ozadju za neprekinjeno delovanje umetne inteligence
- Za optimizacijo porabe energije uporabite orodja za profiliranje porabe

### Vidiki razširljivosti

**Večnitnost**
- Oblikujte varne operacije umetne inteligence za sočasno obdelavo
- Uvedite učinkovito porazdelitev dela med razpoložljiva jedra
- Uporabite vzorce/async/await za neblokirne operacije umetne inteligence
- Načrtujte optimizacijo skupine niti za različne konfiguracije strojne opreme

**Strategije predpomnjenja**
- Uvedite inteligentno predpomnjenje pogosto uporabljenih operacij umetne inteligence
- Oblikujte strategije razveljavljanja predpomnilnika za posodobitve modelov
- Za zahtevne operacije predobdelave uporabite trajno predpomnjenje
- Uvedite porazdeljeno predpomnjenje za scenarije z več uporabniki

## Dobre varnostne prakse in prakse varovanja zasebnosti

### Varstvo podatkov

**Lokalna obdelava**
- Zagotovite, da občutljivi podatki nikoli ne zapustijo lokalne naprave
- Uvedite varno shranjevanje modelov umetne inteligence in začasnih podatkov
- Za peskovniško izvajanje aplikacij uporabite varnostne funkcije Windows
- Šifrirajte shranjene modele in vmesne rezultate obdelave

**Varnost modelov**
- Pred nalaganjem in izvajanjem preverite celovitost modelov
- Uvedite varne mehanizme za posodabljanje modelov
- Za preprečevanje nedovoljenih sprememb uporabite podpisane modele
- Uvedite nadzor dostopa do datotek modelov in konfiguracije

### Vidiki skladnosti

**Usklajenost s predpisi**
- Oblikujte aplikacije tako, da izpolnjujejo zahteve GDPR, HIPAA in drugih predpisov
- Uvedite beleženje revizijskih sledi za procese odločanja umetne inteligence
- Zagotovite funkcije za preglednost rezultatov, ustvarjenih z umetno inteligenco
- Omogočite uporabnikom nadzor nad obdelavo podatkov z umetno inteligenco

**Varnost v podjetjih**
- Integrirajte se z varnostnimi pravilniki podjetij Windows
- Podprite upravljano uvajanje z orodji za upravljanje v podjetjih
- Uvedite nadzor dostopa do funkcij umetne inteligence na podlagi vlog
- Zagotovite skrbniški nadzor nad funkcionalnostjo umetne inteligence

## Odpravljanje težav in razhroščevanje

### Pogosti razvojni izzivi

**Težave s konfiguracijo gradnje**
- Za vzorce API-ja Windows AI zagotovite konfiguracijo platforme ARM64
- Preverite združljivost različice Windows App SDK (potrebna je različica 1.8.1 ali novejša)
- Preverite, ali je identiteta paketa pravilno konfigurirana (potrebno za API-je Windows AI)
- Preverite, ali orodja za gradnjo podpirajo različico ciljnega ogrodja

**Težave pri nalaganju modelov**
- Preverite združljivost modela ONNX z Windows ML
- Preverite celovitost datoteke modela in zahteve glede oblike
- Preverite zahteve glede zmogljivosti strojne opreme za posamezne modele
- Odpravite težave z dodeljevanjem pomnilnika med nalaganjem modela
- Zagotovite registracijo ponudnika izvajanja za pospeševanje strojne opreme

**Premisleki glede načina uvajanja**
- **Samostojni način**: V celoti podprt, vendar poveča velikost uvedbe
- **Način, odvisen od ogrodja**: Manjši obseg, vendar zahteva skupno izvajalno okolje
- **Aplikacije brez paketa**: Za API-je Windows AI ni več podprt
- Uporabite `dotnet run -p:Platform=ARM64 -p:SelfContained=true` za samostojno uvedbo ARM64

**Težave z zmogljivostjo**
- Profilirajte zmogljivost aplikacije v različnih konfiguracijah strojne opreme
- Poiščite ozka grla v cevovodih obdelave umetne inteligence
- Optimizirajte operacije predobdelave in naknadne obdelave podatkov
- Uvedite spremljanje zmogljivosti in opozarjanje

**Težave pri integraciji**
- Odpravite težave pri integraciji API-jev z ustrezno obravnavo napak
- Preverite oblike vhodnih podatkov in zahteve za predobdelavo
- Temeljito preizkusite robne primere in pogoje napak
- Uvedite obsežno beleženje za razhroščevanje težav v produkciji

### Orodja in tehnike za razhroščevanje

**Integracija s programom Visual Studio**
- Za analizo izvajanja modelov uporabite razhroščevalnik AI Toolkit
- Uvedite profiliranje zmogljivosti operacij umetne inteligence
- Razhroščujte asinhrone operacije umetne inteligence z ustrezno obravnavo izjem
- Za optimizacijo uporabite orodja za profiliranje pomnilnika

**Orodja Windows AI Foundry**
- Za preizkušanje in preverjanje modelov uporabite CLI Foundry Local
- Za preverjanje integracije uporabite orodja za preizkušanje API-jev Windows AI
- Uvedite beleženje po meri za spremljanje operacij umetne inteligence
- Ustvarite samodejne preizkuse za zagotavljanje zanesljivosti funkcij umetne inteligence

## Priprava aplikacij na prihodnost

### Nastajajoče tehnologije

**Strojna oprema naslednje generacije**
- Oblikujte aplikacije tako, da bodo izkoristile prihodnje zmogljivosti NPU
- Predvidite večje modele in večjo kompleksnost
- Uvedite prilagodljive arhitekture za razvijajočo se strojno opremo
- Za prihodnjo združljivost upoštevajte algoritme, pripravljene na kvantno računalništvo

**Napredne zmogljivosti umetne inteligence**
- Pripravite se na multimodalno integracijo umetne inteligence z več vrstami podatkov
- Načrtujte sodelovalno umetno inteligenco v realnem času med več napravami
- Oblikujte rešitve za zmožnosti združenega učenja
- Upoštevajte hibridne arhitekture inteligence na robu omrežja in v oblaku

### Nenehno učenje in prilagajanje

**Posodobitve modelov**
- Uvedite nemotene mehanizme za posodabljanje modelov
- Oblikujte aplikacije, ki se prilagajajo izboljšanim zmogljivostim modelov
- Načrtujte združljivost za nazaj z obstoječimi modeli
- Uvedite testiranje/A/B za ocenjevanje zmogljivosti modelov

**Razvoj funkcij**
- Oblikujte modularne arhitekture, ki omogočajo dodajanje novih zmogljivosti umetne inteligence
- Načrtujte integracijo nastajajočih API-jev Windows AI
- Uvedite zastavice funkcij za postopno uvajanje zmogljivosti
- Oblikujte uporabniške vmesnike, ki se prilagajajo izboljšanim funkcijam umetne inteligence

## Zaključek

Razvoj robne umetne inteligence za Windows združuje zmogljive zmožnosti umetne inteligence z robustno, varno in prilagodljivo platformo Windows. Z obvladovanjem ekosistema Windows AI Foundry lahko razvijalci ustvarijo inteligentne aplikacije, ki zagotavljajo izjemno uporabniško izkušnjo ter hkrati izpolnjujejo najvišje standarde zasebnosti, varnosti in zmogljivosti.

Kombinacija API-jev Windows AI, Foundry Local in Windows ML zagotavlja neprekosljivo osnovo za izdelavo naslednje generacije inteligentnih aplikacij Windows. Ker se umetna inteligenca še naprej razvija, platforma Windows zagotavlja, da bodo vaše aplikacije sledile nastajajočim tehnologijam, pri tem pa ohranile združljivost in zmogljivost v raznolikem ekosistemu strojne opreme Windows.

Ne glede na to, ali izdelujete potrošniške aplikacije, poslovne rešitve ali specializirana orodja za posamezne panoge, vam razvoj robne umetne inteligence za Windows omogoča ustvarjanje inteligentnih, odzivnih in tesno integriranih izkušenj, ki izkoristijo ves potencial sodobnih naprav Windows.

## Dodatni viri

### Dokumentacija in učenje
- [Dokumentacija Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Referenca za API-je Windows AI](https://learn.microsoft.com/windows/ai/apis/)
- [Začnite izdelovati aplikacijo z API-ji Windows AI](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Uvod v Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Pregled Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Sistemske zahteve za Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Nastavitev razvojnega okolja za Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Vzorčna skladišča in koda
- [Vzorci Windows App SDK – Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Vzorci Windows App SDK – Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Primeri sklepanja z ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Skladišče vzorcev Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples)

### Razvojna orodja
- [AI Toolkit za Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Vzorci Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Orodja za pretvorbo modelov](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Tehnična podpora
- [Dokumentacija Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Dokumentacija ONNX Runtime](https://onnxruntime.ai/docs/)
- [Dokumentacija Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Prijavite težave – vzorci Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Skupnost in podpora
- [Skupnost razvijalcev Windows](https://developer.microsoft.com/en-us/windows/)
- [Spletni dnevnik Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Usposabljanje za umetno inteligenco v Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Ta vodnik se bo razvijal skupaj s hitro napredujočim ekosistemom umetne inteligence Windows. Z rednimi posodobitvami zagotavljamo usklajenost z najnovejšimi zmogljivostmi platforme in najboljšimi praksami razvoja.*

[08. Praktično delo z Microsoft Foundry Local – celovit nabor orodij za razvijalce](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->