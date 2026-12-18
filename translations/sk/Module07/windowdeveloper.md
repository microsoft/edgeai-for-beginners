# Sprievodca vývojom Edge AI pre Windows

## Úvod

Vitajte vo svete vývoja Edge AI pre Windows – v tomto komplexnom sprievodcovi tvorbou inteligentných aplikácií, ktoré využívajú výkon umelej inteligencie priamo v zariadení prostredníctvom platformy Microsoft Windows AI Foundry. Sprievodca je určený špeciálne vývojárom pre Windows, ktorí chcú do svojich aplikácií integrovať najmodernejšie možnosti Edge AI a zároveň naplno využívať akceleráciu hardvéru Windows.

### Výhody umelej inteligencie vo Windows

Windows AI Foundry predstavuje jednotnú, spoľahlivú a zabezpečenú platformu, ktorá podporuje celý životný cyklus vývoja umelej inteligencie – od výberu a dolaďovania modelov až po optimalizáciu a nasadenie v architektúrach CPU, GPU, NPU a hybridného cloudu. Táto platforma sprístupňuje vývoj umelej inteligencie všetkým tým, že ponúka:

- **Abstrakcia hardvéru**: Bezproblémové nasadenie na čipoch AMD, Intel, NVIDIA a Qualcomm
- **Inteligencia priamo v zariadení**: Umelá inteligencia chrániaca súkromie, ktorá beží výhradne na lokálnom hardvéri
- **Optimalizovaný výkon**: Modely vopred optimalizované pre hardvérové konfigurácie Windows
- **Pripravené pre podniky**: Funkcie zabezpečenia a súladu s predpismi na produkčnej úrovni

### Windows ML 
Windows Machine Learning (ML) umožňuje vývojárom v jazykoch C#, C++ a Python spúšťať lokálne na počítačoch s Windows modely umelej inteligencie ONNX prostredníctvom ONNX Runtime s automatickou správou poskytovateľov vykonávania pre rôzny hardvér (CPU, GPU, NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) možno používať s modelmi z PyTorch, Tensorflow/Keras, TFLite, scikit-learn a ďalších frameworkov.


![WindowsML Diagram znázorňujúci, ako model ONNX prechádza cez Windows ML a následne sa dostáva do jednotiek NPU, GPU a CPU.l](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML poskytuje zdieľanú kópiu ONNX Runtime pre celý systém Windows a tiež možnosť dynamicky sťahovať poskytovateľov vykonávania (EP).

### Prečo Windows pre Edge AI?

**Univerzálna podpora hardvéru**
Windows ML automaticky optimalizuje hardvér v celom ekosystéme Windows a zaisťuje optimálny výkon aplikácií umelej inteligencie bez ohľadu na použitú architektúru čipu.

**Integrované prostredie umelej inteligencie**
Zabudovaný inferenčný modul Windows ML odstraňuje zložité požiadavky na nastavenie a umožňuje vývojárom sústrediť sa na logiku aplikácie namiesto riešenia infraštruktúry.

**Optimalizácia pre Copilot+ PC**
Účelovo vytvorené rozhrania API navrhnuté špeciálne pre zariadenia Windows novej generácie s vyhradenými neurónovými procesorovými jednotkami (NPU) ktoré poskytujú výnimočný výkon na watt.

**Ekosystém pre vývojárov**
Rozsiahle nástroje vrátane integrácie s Visual Studio, komplexnej dokumentácie a ukážkových aplikácií, ktoré urýchľujú vývojové cykly.

## Ciele vzdelávania

Po dokončení tohto sprievodcu vývojom Edge AI pre Windows si osvojíte základné zručnosti potrebné na tvorbu produkčne pripravených aplikácií umelej inteligencie na platforme Windows.

### Základné technické kompetencie

**Ovládanie Windows AI Foundry**
- Pochopiť architektúru a súčasti platformy Windows AI Foundry
- Zvládnuť celý životný cyklus vývoja umelej inteligencie v ekosystéme Windows
- Uplatňovať osvedčené postupy zabezpečenia v aplikáciách umelej inteligencie priamo v zariadení
- Optimalizovať aplikácie pre rôzne hardvérové konfigurácie Windows

**Odborné znalosti integrácie rozhraní API**
- Ovládať rozhrania API Windows AI pre textové, obrazové a multimodálne aplikácie
- Integrovať jazykový model Phi Silica na generovanie textu a uvažovanie
- Nasadzovať funkcie počítačového videnia pomocou vstavaných rozhraní API na spracovanie obrázkov
- Prispôsobovať vopred trénované modely pomocou LoRA (techník Low-Rank Adaptation) techník

**Implementácia Foundry Local**
- Prehliadať, vyhodnocovať a nasadzovať jazykové modely s otvoreným zdrojovým kódom pomocou rozhrania CLI Foundry Local
- Pochopiť optimalizáciu a kvantizáciu modelov na lokálne nasadenie
- Implementovať funkcie umelej inteligencie offline, ktoré fungujú bez internetového pripojenia
- Spravovať životný cyklus modelov a aktualizácie v produkčnom prostredí

**Nasadenie Windows ML**
- Prinášať vlastné modely ONNX do aplikácií pre Windows pomocou Windows ML
- Využívať automatickú hardvérovú akceleráciu naprieč architektúrami CPU, GPU a NPU
- Implementovať inferenciu v reálnom čase s optimálnym využitím prostriedkov
- Navrhovať škálovateľné aplikácie umelej inteligencie pre rôzne kategórie zariadení Windows

### Zručnosti pri vývoji aplikácií

**Vývoj aplikácií pre viacero platforiem Windows**
- Vytvárať aplikácie s umelou inteligenciou pomocou .NET MAUI na univerzálne nasadenie vo Windows
- Integrovať funkcie umelej inteligencie do aplikácií Win32, UWP a progresívnych webových aplikácií
- Implementovať responzívne návrhy používateľského rozhrania, ktoré sa prispôsobujú stavom spracovania umelej inteligencie
- Spracúvať asynchrónne operácie umelej inteligencie podľa osvedčených postupov používateľského prostredia

**Optimalizácia výkonu**
- Profilovať a optimalizovať výkon inferencie umelej inteligencie v rôznych hardvérových konfiguráciách
- Implementovať efektívnu správu pamäte pre veľké jazykové modely
- Navrhovať aplikácie, ktoré sa vhodne prispôsobia dostupným hardvérovým možnostiam
- Uplatňovať stratégie ukladania do vyrovnávacej pamäte pri často používaných operáciách umelej inteligencie

**Pripravenosť na produkčné nasadenie**
- Implementovať komplexné spracovanie chýb a záložné mechanizmy
- Navrhovať telemetriu a monitorovanie výkonu aplikácií umelej inteligencie
- Uplatňovať osvedčené postupy zabezpečenia pri lokálnom ukladaní a spúšťaní modelov umelej inteligencie
- Plánovať stratégie nasadenia pre podnikové aj spotrebiteľské aplikácie

### Obchodné a strategické porozumenie

**Architektúra aplikácií umelej inteligencie**
- Navrhovať hybridné architektúry, ktoré optimalizujú spracovanie umelej inteligencie medzi lokálnym prostredím a cloudom
- Vyhodnocovať kompromisy medzi veľkosťou modelu, presnosťou a rýchlosťou inferencie
- Plánovať architektúry toku údajov, ktoré zachovávajú súkromie a zároveň umožňujú inteligentné spracovanie
- Implementovať cenovo efektívne riešenia umelej inteligencie, ktoré sa škálujú podľa požiadaviek používateľov

**Umiestnenie na trhu**
- Pochopiť konkurenčné výhody aplikácií umelej inteligencie vytvorených natívne pre Windows
- Identifikovať prípady použitia, v ktorých umelá inteligencia priamo v zariadení prináša lepšie používateľské prostredie
- Vytvárať stratégie vstupu na trh pre aplikácie Windows rozšírené o umelú inteligenciu
- Umiestňovať aplikácie tak, aby využívali výhody ekosystému Windows

## Ukážky umelej inteligencie pre Windows App SDK

Windows App SDK poskytuje rozsiahle ukážky integrácie umelej inteligencie naprieč viacerými frameworkmi a scenármi nasadenia. Tieto ukážky sú dôležitými referenciami na pochopenie vzorov vývoja umelej inteligencie pre Windows.

### Ukážky Windows AI Foundry

| Ukážka | Framework | Oblasť zamerania | Kľúčové funkcie |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integrácia rozhraní API Windows AI | Kompletná aplikácia WinUI demonštrujúca rozhrania API Windows AI, optimalizáciu ARM64 a nasadenie v balíku |

**Kľúčové technológie:**
- Rozhrania API Windows AI
- Framework WinUI 3
- Optimalizácia platformy ARM64
- Kompatibilita s Copilot+ PC
- Nasadenie aplikácie v balíku

**Predpoklady:**
- Odporúča sa Windows 11 a počítač Copilot+ PC
- Visual Studio 2022
- Konfigurácia zostavenia ARM64
- Windows App SDK 1.8.1 alebo novší

### Ukážky Windows ML

#### Ukážky v jazyku C++

| Ukážka | Typ | Oblasť zamerania | Kľúčové funkcie |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolová aplikácia | Základy Windows ML | Vyhľadávanie EP, možnosti príkazového riadka, kompilácia modelu |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolová aplikácia | Nasadenie frameworku | Zdieľané prostredie, menšie nároky na nasadenie |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolová aplikácia | Samostatné nasadenie | Samostatné nasadenie bez závislostí od prostredia |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Použitie knižnice | WindowsML v zdieľanej knižnici, správa pamäte |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Ukážka | Kurz ResNet | Konverzia modelu, kompilácia EP, kurz Build 2025 |

#### C# Ukážky

**Konzolové aplikácie**

| Ukážka | Typ | Oblasť zamerania | Kľúčové funkcie |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Konzolová aplikácia | Základná integrácia# C# | Použitie zdieľaných pomocných funkcií, rozhranie príkazového riadka |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Ukážka | Kurz ResNet | Konverzia modelu, kompilácia EP, kurz Build 2025 |

**Aplikácie s grafickým používateľským rozhraním**

| Ukážka | Framework | Oblasť zamerania | Kľúčové funkcie |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Grafické používateľské rozhranie pre počítače | Klasifikácia obrázkov s rozhraním WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Tradičné grafické používateľské rozhranie | Klasifikácia obrázkov s Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Moderné grafické používateľské rozhranie | Klasifikácia obrázkov s rozhraním WinUI 3 |

#### Ukážky v jazyku Python

| Ukážka | Jazyk | Oblasť zamerania | Kľúčové funkcie |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Klasifikácia obrázkov | Väzby WinML pre Python, dávkové spracovanie obrázkov |

### Predpoklady ukážok

**Systémové požiadavky:**
- Počítač s Windows 11 verzie 24H2 (zostavenie 26100) alebo novšie
- Visual Studio 2022 s pracovnými záťažami C++ a .NET
- Windows App SDK 1.8.1 alebo novší
- Python 3.10 – 3.13 pre ukážky Pythonu na zariadeniach x64 a ARM64

**Špecifické požiadavky pre Windows AI Foundry:**
- Na dosiahnutie optimálneho výkonu sa odporúča Copilot+ PC
- Konfigurácia zostavenia ARM64 pre ukážky Windows AI
- Vyžaduje sa identita balíka (nebalené aplikácie už nie sú podporované)

### Bežný postup práce s ukážkami

Väčšina ukážok Windows ML sa riadi týmto štandardným postupom:

1. **Inicializácia prostredia** - Vytvorenie prostredia ONNX Runtime
2. **Registrácia poskytovateľov vykonávania** - Vyhľadanie a registrácia dostupných hardvérových akcelerátorov (CPU, GPU, NPU)
3. **Načítanie modelu** - Načítanie modelu ONNX a prípadná kompilácia pre cieľový hardvér
4. **Predspracovanie vstupu** - Konverzia obrázkov/a údajov do vstupného formátu modelu
5. **Spustenie inferencie** - Spustenie modelu a získanie predikcií
6. **Spracovanie výsledkov** - Použitie funkcie softmax a zobrazenie najlepších predikcií

### Používané súbory modelov

| Model | Účel | Zahrnutý | Poznámky |
|-------|---------|----------|-------|
| SqueezeNet | Ľahká klasifikácia obrázkov | ✅ Zahrnutý | Vopred natrénovaný, pripravený na použitie |
| ResNet-50 | Vysoko presná klasifikácia obrázkov | ❌ Vyžaduje konverziu | Použite [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) na konverziu |

### Podpora hardvéru

Všetky ukážky automaticky rozpoznajú a využijú dostupný hardvér:
- **CPU** - Univerzálna podpora na všetkých zariadeniach Windows
- **GPU** - Automatické rozpoznanie a optimalizácia dostupného grafického hardvéru
- **NPU** - Využíva neurónové procesorové jednotky v podporovaných zariadeniach (Copilot+ PC)

## Súčasti platformy Windows AI Foundry

### 1. Rozhrania API Windows AI

Rozhrania API Windows AI poskytujú pripravené funkcie umelej inteligencie využívajúce modely priamo v zariadení, optimalizované na efektívnosť a výkon v počítačoch Copilot+ PC s minimálnymi nárokmi na nastavenie.

#### Základné kategórie rozhraní API

**Jazykový model Phi Silica**
- Malý, no výkonný jazykový model na generovanie textu a uvažovanie
- Optimalizovaný na inferenciu v reálnom čase s minimálnou spotrebou energie
- Podpora vlastného dolaďovania pomocou techník LoRA
- Integrácia so sémantickým vyhľadávaním a vyhľadávaním znalostí vo Windows

**Rozhrania API počítačového videnia**
- **Rozpoznávanie textu (OCR)**: Presné získavanie textu z obrázkov
- **Zvýšenie rozlíšenia obrázkov**: Zväčšovanie obrázkov pomocou lokálnych modelov umelej inteligencie
- **Segmentácia obrázkov**: Rozpoznávanie a izolovanie konkrétnych objektov v obrázkoch
- **Popis obrázkov**: Generovanie podrobných textových opisov vizuálneho obsahu
- **Odstránenie objektov**: Odstraňovanie nežiaducich objektov z obrázkov pomocou dopĺňania obrazu s podporou umelej inteligencie

**Multimodálne funkcie**
- **Integrácia obrazu a jazyka**: Kombinovanie porozumenia textu a obrázkov
- **Sémantické vyhľadávanie**: Umožňuje dopyty v prirodzenom jazyku naprieč multimediálnym obsahom
- **Vyhľadávanie znalostí**: Tvorba inteligentných vyhľadávacích funkcií s lokálnymi údajmi

### 2. Foundry Local

Foundry Local poskytuje vývojárom rýchly prístup k pripraveným jazykovým modelom s otvoreným zdrojovým kódom na čipoch Windows a umožňuje modely prehliadať, testovať, používať a nasadzovať v lokálnych aplikáciách.

#### Ukážkové aplikácie Foundry Local

Úložisko [Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) ponúka komplexné ukážky pre viaceré programovacie jazyky a frameworky, ktoré demonštrujú rôzne vzory integrácie a prípady použitia.

| Ukážka | Jazyk/Framework | Oblasť zamerania | Kľúčové funkcie |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Implementácia RAG | Integrácia so Semantic Kernel, vektorové úložisko Qdrant, vektorizácia JINA, príjem dokumentov, streamovaný chat |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Počítačová chatovacia aplikácia | Chatovanie naprieč platformami, prepínanie medzi lokálnymi a/cloudovými modelmi, integrácia OpenAI SDK, streamovanie v reálnom čase |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Základná integrácia | Jednoduché použitie SDK, inicializácia modelu, základné funkcie chatu |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Základná integrácia | Použitie Python SDK, streamované odpovede, API kompatibilné s OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Integrácia na úrovni systému | Použitie nízkoúrovňového SDK, asynchrónne operácie, HTTP klient reqwest |

#### Kategórie ukážok podľa prípadu použitia

**RAG (Generovanie rozšírené o vyhľadávanie)**
- **dotNET/rag**: Kompletná implementácia RAG pomocou Semantic Kernel, vektorovej databázy Qdrant a vektorizácie JINA
- **Architektúra**: Príjem dokumentov → Delenie textu na časti → Vektorové reprezentácie → Vyhľadávanie podobnosti → Odpovede zohľadňujúce kontext
- **Technológie**: Microsoft.SemanticKernel, Qdrant.Client, vektorové reprezentácie BERT ONNX, streamované dokončovanie chatu

**Počítačové aplikácie**
- **electron/foundry-chat**: Chatovacia aplikácia pripravená na produkčné nasadenie s prepínaním medzi lokálnymi a/cloudovými modelmi
- **Funkcie**: Výber modelu, streamované odpovede, spracovanie chýb, nasadenie naprieč platformami
- **Architektúra**: Hlavný proces Electron, komunikácia IPC, zabezpečené skripty preload

**Príklady integrácie SDK**
- **JavaScript (Node.js)**: Základná interakcia s modelom a streamované odpovede
- **Python**: Použitie API kompatibilného s OpenAI s asynchrónnym streamovaním
- **Rust**: Nízkoúrovňová integrácia s reqwest a tokio na asynchrónne operácie

#### Predpoklady pre ukážky Foundry Local

**Systémové požiadavky:**
- Windows 11 s nainštalovaným Foundry Local
- Node.js v16+ pre JavaScript/ukážky Electron
- .NET 8.0+ pre C# ukážky
- Python 3.10+ pre ukážky Pythonu
- Rust 1.70+ pre ukážky Rustu

**Inštalácia:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Nastavenie špecifické pre ukážku

**Ukážka RAG v dotNET:**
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

**Ukážka chatu v Electron:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/ukážky Rustu:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Kľúčové funkcie

**Katalóg modelov**
- Rozsiahla kolekcia optimalizovaných modelov s otvoreným zdrojovým kódom
- Modely optimalizované pre procesory CPU, GPU a NPU, pripravené na okamžité nasadenie
- Podpora obľúbených rodín modelov vrátane Llama, Mistral, Phi a špecializovaných doménových modelov

**Integrácia s CLI**
- Rozhranie príkazového riadka na správu a nasadzovanie modelov
- Automatizované pracovné postupy optimalizácie a kvantizácie
- Integrácia s obľúbenými vývojovými prostrediami a kanálmi CI/CD

**Lokálne nasadenie**
- Úplná prevádzka offline bez závislostí od cloudu
- Podpora vlastných formátov a konfigurácií modelov
- Efektívne poskytovanie modelov s automatickou optimalizáciou hardvéru

### 3. Windows ML

Windows ML slúži ako základná platforma umelej inteligencie a integrované prostredie na inferenciu v systéme Windows. Vývojárom umožňuje efektívne nasadzovať vlastné modely v širokom ekosystéme hardvéru Windows.

#### Výhody architektúry

**Univerzálna podpora hardvéru**
- Automatická optimalizácia pre čipy AMD, Intel, NVIDIA a Qualcomm
- Podpora vykonávania na CPU, GPU a NPU s transparentným prepínaním
- Abstrakcia hardvéru, ktorá odstraňuje potrebu optimalizácie špecifickej pre jednotlivé platformy

**Flexibilita modelov**
- Podpora formátu modelov ONNX s automatickým prevodom z obľúbených frameworkov
- Nasadzovanie vlastných modelov s výkonom na úrovni produkčného prostredia
- Integrácia s existujúcimi architektúrami aplikácií pre Windows

**Integrácia do podnikového prostredia**
- Kompatibilita s rámcami zabezpečenia a súladu systému Windows
- Podpora podnikových nástrojov na nasadzovanie a správu
- Integrácia so systémami na správu a monitorovanie zariadení Windows

## Pracovný postup vývoja

### Fáza 1: Nastavenie prostredia a konfigurácia nástrojov

**Príprava vývojového prostredia**
1. Nainštalujte Visual Studio 2022 s pracovnými záťažami C++ a .NET
2. Nainštalujte Windows App SDK 1.8.1 alebo novšiu verziu
3. Nakonfigurujte nástroje CLI Windows AI Foundry
4. Nastavte rozšírenie AI Toolkit pre Visual Studio Code
5. Pripravte nástroje na profilovanie a monitorovanie výkonu
6. Nastavte konfiguráciu zostavenia ARM64 na optimalizáciu pre Copilot+ PC

**Nastavenie úložiska ukážok**
1. Naklonujte úložisko [Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Prejdite do `Samples/WindowsAIFoundry/cs-winui` s ukážkami rozhraní Windows AI API
3. Prejdite do `Samples/WindowsML` s komplexnými ukážkami Windows ML
4. Pozrite si [požiadavky na zostavenie](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) pre cieľové platformy

**Preskúmanie AI Dev Gallery**
- Preskúmajte ukážkové aplikácie a referenčné implementácie
- Vyskúšajte rozhrania Windows AI API prostredníctvom interaktívnych ukážok
- Pozrite si zdrojový kód a oboznámte sa s osvedčenými postupmi a vzormi
- Nájdite ukážky relevantné pre váš konkrétny prípad použitia

### Fáza 2: Výber a integrácia modelu

**Analýza požiadaviek**
- Definujte funkčné požiadavky na možnosti umelej inteligencie
- Stanovte výkonnostné obmedzenia a ciele optimalizácie
- Vyhodnoťte požiadavky na ochranu súkromia a zabezpečenie
- Naplánujte architektúru nasadenia a stratégie škálovania

**Vyhodnotenie modelu**
- Pomocou Foundry Local otestujte modely s otvoreným zdrojovým kódom pre váš prípad použitia
- Porovnajte rozhrania Windows AI API s požiadavkami na vlastné modely
- Vyhodnoťte kompromisy medzi veľkosťou modelu, presnosťou a rýchlosťou inferencie
- Vytvorte prototypy prístupov k integrácii s vybranými modelmi

### Fáza 3: Vývoj aplikácie

**Základná integrácia**
- Implementujte integráciu s rozhraniami Windows AI API a správne ošetrenie chýb
- Navrhnite používateľské rozhrania, ktoré zohľadňujú pracovné postupy spracovania pomocou AI
- Implementujte stratégie ukladania do vyrovnávacej pamäte a optimalizácie inferencie modelov
- Pridajte telemetriu a monitorovanie výkonu operácií AI

**Testovanie a overenie**
- Otestujte aplikácie v rôznych hardvérových konfiguráciách Windows
- Overte výkonnostné metriky pri rôznych podmienkach zaťaženia
- Implementujte automatizované testovanie spoľahlivosti funkcií AI
- Otestujte používateľskú skúsenosť s funkciami vylepšenými pomocou AI

### Fáza 4: Optimalizácia a nasadenie

**Optimalizácia výkonu**
- Profilujte výkon aplikácie v cieľových hardvérových konfiguráciách
- Optimalizujte využitie pamäte a stratégie načítavania modelov
- Implementujte prispôsobivé správanie podľa dostupných hardvérových možností
- Vylaďte používateľskú skúsenosť pre rôzne výkonnostné scenáre

**Nasadenie do produkčného prostredia**
- Zabaľte aplikácie spolu s príslušnými závislosťami modelov AI
- Implementujte mechanizmy aktualizácie modelov a logiky aplikácie
- Nakonfigurujte monitorovanie a analytiku pre produkčné prostredia
- Naplánujte stratégie postupného zavádzania pre podnikové aj spotrebiteľské nasadenia

## Praktické príklady implementácie

### Príklad 1: Aplikácia na inteligentné spracovanie dokumentov

Vytvorte aplikáciu pre Windows, ktorá spracúva dokumenty pomocou viacerých funkcií AI:

**Použité technológie:**
- Phi Silica na sumarizáciu dokumentov a odpovedanie na otázky
- Rozhrania OCR API na extrakciu textu z naskenovaných dokumentov
- Rozhrania API na opis obrázkov na analýzu grafov a diagramov
- Vlastné modely ONNX na klasifikáciu dokumentov

**Postup implementácie:**
- Navrhnite modulárnu architektúru s vymeniteľnými komponentmi AI
- Implementujte asynchrónne spracovanie veľkých dávok dokumentov
- Pridajte indikátory priebehu a podporu zrušenia dlhotrvajúcich operácií
- Zahrňte možnosť prevádzky offline na spracovanie citlivých dokumentov

### Príklad 2: Systém správy maloobchodných zásob

Vytvorte systém správy zásob s podporou AI pre maloobchodné aplikácie:

**Použité technológie:**
- Segmentácia obrázkov na identifikáciu produktov
- Vlastné modely počítačového videnia na klasifikáciu značiek a kategórií
- Nasadenie špecializovaných jazykových modelov pre maloobchod pomocou Foundry Local
- Integrácia s existujúcimi systémami POS a systémami správy zásob

**Postup implementácie:**
- Vytvorte integráciu s kamerou na skenovanie produktov v reálnom čase
- Implementujte rozpoznávanie čiarových kódov a vizuálne rozpoznávanie produktov
- Pridajte dotazy na zásoby v prirodzenom jazyku pomocou lokálnych jazykových modelov
- Navrhnite škálovateľnú architektúru pre nasadenie vo viacerých predajniach

### Príklad 3: Asistent na tvorbu zdravotnej dokumentácie

Vyviňte nástroj na tvorbu zdravotnej dokumentácie, ktorý chráni súkromie:

**Použité technológie:**
- Phi Silica na generovanie lekárskych poznámok a podporu klinického rozhodovania
- OCR na digitalizáciu ručne písaných zdravotných záznamov
- Vlastné medicínske jazykové modely nasadené prostredníctvom Windows ML
- Lokálne vektorové úložisko na vyhľadávanie medicínskych poznatkov

**Postup implementácie:**
- Zabezpečte úplnú prevádzku offline na ochranu súkromia pacientov
- Implementujte overovanie a navrhovanie medicínskej terminológie
- Pridajte protokolovanie auditu na zaistenie súladu s regulačnými požiadavkami
- Navrhnite integráciu s existujúcimi systémami elektronických zdravotných záznamov

## Stratégie optimalizácie výkonu

### Vývoj s ohľadom na hardvér

**Optimalizácia pre NPU**
- Navrhujte aplikácie tak, aby využívali možnosti NPU v počítačoch Copilot+ PC
- Implementujte plynulé prepnutie na GPU/a CPU v zariadeniach bez NPU
- Optimalizujte formáty modelov pre akceleráciu špecifickú pre NPU
- Monitorujte využitie NPU a tepelné charakteristiky

**Správa pamäte**
- Implementujte efektívne stratégie načítavania modelov a ukladania do vyrovnávacej pamäte
- Pri veľkých modeloch používajte mapovanie pamäte, aby ste skrátili čas spustenia
- Navrhujte aplikácie s nízkymi nárokmi na pamäť pre zariadenia s obmedzenými zdrojmi
- Implementujte kvantizáciu modelov na optimalizáciu pamäte

**Efektívne využitie batérie**
- Optimalizujte operácie AI s cieľom minimalizovať spotrebu energie
- Implementujte prispôsobivé spracovanie podľa stavu batérie
- Navrhujte efektívne spracovanie na pozadí pre nepretržité operácie AI
- Pomocou nástrojov na profilovanie spotreby energie optimalizujte jej využitie

### Aspekty škálovateľnosti

**Viacvláknové spracovanie**
- Navrhujte operácie AI bezpečné pre vlákna, aby podporovali súbežné spracovanie
- Implementujte efektívne rozdeľovanie úloh medzi dostupné jadrá
- Používajte async/a vzory await na neblokujúce operácie AI
- Naplánujte optimalizáciu fondu vlákien pre rôzne hardvérové konfigurácie

**Stratégie ukladania do vyrovnávacej pamäte**
- Implementujte inteligentné ukladanie často používaných operácií AI do vyrovnávacej pamäte
- Navrhnite stratégie zneplatnenia vyrovnávacej pamäte pri aktualizáciách modelov
- Pri náročných operáciách predspracovania používajte trvalú vyrovnávaciu pamäť
- Implementujte distribuované ukladanie do vyrovnávacej pamäte pre scenáre s viacerými používateľmi

## Osvedčené postupy v oblasti zabezpečenia a ochrany súkromia

### Ochrana údajov

**Lokálne spracovanie**
- Zabezpečte, aby citlivé údaje nikdy neopustili lokálne zariadenie
- Implementujte zabezpečené úložisko pre modely AI a dočasné údaje
- Používajte funkcie zabezpečenia systému Windows na izoláciu aplikácií
- Šifrujte uložené modely a priebežné výsledky spracovania

**Zabezpečenie modelov**
- Pred načítaním a spustením overte integritu modelu
- Implementujte zabezpečené mechanizmy aktualizácie modelov
- Používajte podpísané modely, aby ste zabránili neoprávneným úpravám
- Uplatňujte riadenie prístupu k súborom modelov a konfigurácii

### Aspekty súladu s predpismi

**Súlad s predpismi**
- Navrhujte aplikácie tak, aby spĺňali požiadavky nariadení GDPR, HIPAA a ďalších predpisov
- Implementujte protokolovanie auditu procesov rozhodovania AI
- Poskytnite funkcie transparentnosti výsledkov generovaných AI
- Umožnite používateľom kontrolovať spracovanie údajov pomocou AI

**Podnikové zabezpečenie**
- Integrujte aplikácie s podnikovými politikami zabezpečenia systému Windows
- Podporujte spravované nasadzovanie prostredníctvom podnikových nástrojov na správu
- Implementujte riadenie prístupu k funkciám AI na základe rolí
- Poskytnite správcovské ovládacie prvky pre funkcie AI

## Riešenie problémov a ladenie

### Bežné vývojové problémy

**Problémy s konfiguráciou zostavenia**
- V ukážkach rozhraní Windows AI API nastavte platformu ARM64
- Overte kompatibilitu verzie Windows App SDK (Vyžaduje sa verzia 1.8.1 alebo novšia)
- Skontrolujte, či je identita balíka správne nakonfigurovaná (vyžaduje sa pre rozhrania Windows AI API)
- Overte, či nástroje na zostavovanie podporujú verziu cieľového frameworku

**Problémy s načítavaním modelov**
- Overte kompatibilitu modelu ONNX so systémom Windows ML
- Skontrolujte integritu súboru modelu a požiadavky na jeho formát
- Overte požiadavky na hardvérové možnosti konkrétnych modelov
- Ladte problémy s prideľovaním pamäte počas načítavania modelu
- Zabezpečte registráciu poskytovateľa vykonávania na hardvérovú akceleráciu

**Aspekty režimu nasadenia**
- **Samostatný režim**: Plne podporovaný, ale výsledkom je väčší balík nasadenia
- **Režim závislý od frameworku**: Menšie nároky, ale vyžaduje zdieľané prostredie runtime
- **Aplikácie bez balíka**: Rozhrania Windows AI API ich už nepodporujú
- Použite `dotnet run -p:Platform=ARM64 -p:SelfContained=true` na samostatné nasadenie ARM64

**Problémy s výkonom**
- Profilujte výkon aplikácie v rôznych hardvérových konfiguráciách
- Identifikujte úzke miesta v kanáloch spracovania AI
- Optimalizujte operácie predspracovania a následného spracovania údajov
- Implementujte monitorovanie výkonu a upozorňovanie

**Problémy s integráciou**
- Ladte problémy s integráciou rozhraní API a správne ošetrujte chyby
- Overte formáty vstupných údajov a požiadavky na predspracovanie
- Dôkladne otestujte okrajové prípady a chybové stavy
- Implementujte komplexné protokolovanie na ladenie problémov v produkčnom prostredí

### Nástroje a techniky ladenia

**Integrácia s Visual Studio**
- Pomocou nástroja na ladenie AI Toolkit analyzujte vykonávanie modelov
- Implementujte profilovanie výkonu operácií AI
- Ladte asynchrónne operácie AI so správnym ošetrením výnimiek
- Na optimalizáciu používajte nástroje na profilovanie pamäte

**Nástroje Windows AI Foundry**
- Na testovanie a overovanie modelov využívajte CLI Foundry Local
- Na overenie integrácie používajte testovacie nástroje Windows AI API
- Implementujte vlastné protokolovanie na monitorovanie operácií AI
- Vytvorte automatizované testy spoľahlivosti funkcií AI

## Príprava aplikácií na budúcnosť

### Nové technológie

**Hardvér novej generácie**
- Navrhujte aplikácie tak, aby využívali budúce možnosti NPU
- Počítajte s väčšími modelmi a vyššou zložitosťou
- Implementujte prispôsobivé architektúry pre vyvíjajúci sa hardvér
- Zvážte algoritmy pripravené na kvantové výpočty, ktoré zaistia kompatibilitu v budúcnosti

**Pokročilé možnosti AI**
- Pripravte sa na integráciu multimodálnej AI s ďalšími typmi údajov
- Počítajte s kolaboratívnou AI v reálnom čase medzi viacerými zariadeniami
- Navrhujte aplikácie s podporou federovaného učenia
- Zvážte architektúry kombinujúce inteligenciu na okraji siete a v cloude

### Neustále učenie a prispôsobovanie

**Aktualizácie modelov**
- Implementujte bezproblémové mechanizmy aktualizácie modelov
- Navrhujte aplikácie tak, aby sa prispôsobovali vylepšeným možnostiam modelov
- Zabezpečte spätnú kompatibilitu s existujúcimi modelmi
- Implementujte testovanie/A/B na vyhodnotenie výkonu modelov

**Vývoj funkcií**
- Navrhujte modulárne architektúry, ktoré umožňujú pridávať nové funkcie AI
- Plánujte integráciu nových rozhraní Windows AI API
- Implementujte príznaky funkcií na postupné zavádzanie možností
- Navrhujte používateľské rozhrania, ktoré sa prispôsobujú vylepšeným funkciám AI

## Záver

Vývoj umelej inteligencie na okraji siete v systéme Windows spája výkonné funkcie AI s robustnou, bezpečnou a škálovateľnou platformou Windows. Vďaka zvládnutiu ekosystému Windows AI Foundry môžu vývojári vytvárať inteligentné aplikácie, ktoré poskytujú výnimočné používateľské skúsenosti a zároveň spĺňajú najvyššie štandardy ochrany súkromia, zabezpečenia a výkonu.

Kombinácia rozhraní Windows AI API, Foundry Local a Windows ML poskytuje bezkonkurenčný základ na vytváranie novej generácie inteligentných aplikácií pre Windows. Platforma Windows zabezpečuje, že vaše aplikácie budú držať krok s vývojom AI a novými technológiami, pričom si zachovajú kompatibilitu a výkon v rozmanitom ekosystéme hardvéru Windows.

Či už vytvárate spotrebiteľské aplikácie, podnikové riešenia alebo špecializované nástroje pre konkrétne odvetvia, vývoj umelej inteligencie na okraji siete v systéme Windows vám umožňuje vytvárať inteligentné, pohotové a dôkladne integrované prostredia, ktoré naplno využívajú možnosti moderných zariadení Windows.

## Ďalšie zdroje

### Dokumentácia a vzdelávanie
- [Dokumentácia Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Referenčná príručka Windows AI APIs](https://learn.microsoft.com/windows/ai/apis/)
- [Začnite vytvárať aplikáciu pomocou rozhraní Windows AI APIs](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Začíname s Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Prehľad Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Systémové požiadavky Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Nastavenie vývojového prostredia Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Ukážkové úložiská a kód
- [Windows App SDK Samples – Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples – Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Príklady inferencie ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Úložisko Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)

### Vývojové nástroje
- [AI Toolkit pre Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Ukážky Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Nástroje na prevod modelov](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Technická podpora
- [Dokumentácia Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Dokumentácia ONNX Runtime](https://onnxruntime.ai/docs/)
- [Dokumentácia Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Nahlásenie problémov – Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Komunita a podpora
- [Komunita vývojárov Windows](https://developer.microsoft.com/en-us/windows/)
- [Blog Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Školenia AI v Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Táto príručka sa bude vyvíjať spolu s rýchlym napredovaním ekosystému Windows AI. Pravidelné aktualizácie zabezpečujú súlad s najnovšími možnosťami platformy a osvedčenými postupmi vývoja.*

[08. Praktická práca s Microsoft Foundry Local – kompletná súprava nástrojov pre vývojárov](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->