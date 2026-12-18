# Průvodce vývojem Edge AI pro Windows

## Úvod

Vítejte ve světě vývoje Edge AI pro Windows – v komplexním průvodci tvorbou inteligentních aplikací, které využívají výkon umělé inteligence přímo v zařízení prostřednictvím platformy Microsoft Windows AI Foundry. Tento průvodce je určen vývojářům pro Windows, kteří chtějí do svých aplikací integrovat nejmodernější funkce Edge AI a současně využívat celý rozsah hardwarové akcelerace Windows.

### Výhody umělé inteligence ve Windows

Windows AI Foundry představuje jednotnou, spolehlivou a zabezpečenou platformu, která podporuje celý životní cyklus vývoje AI – od výběru a dolaďování modelů až po optimalizaci a nasazení na architekturách CPU, GPU, NPU a hybridního cloudu. Tato platforma zpřístupňuje vývoj AI všem díky následujícím možnostem:

- **Abstrakce hardwaru**: Bezproblémové nasazení na čipech AMD, Intel, NVIDIA a Qualcomm
- **Inteligence přímo v zařízení**: AI chránící soukromí, která běží výhradně na místním hardwaru
- **Optimalizovaný výkon**: Modely předem optimalizované pro hardwarové konfigurace Windows
- **Připraveno pro podnikové prostředí**: Zabezpečení a funkce zajišťující soulad s předpisy na produkční úrovni

### Windows ML 
Windows Machine Learning (ML) umožňuje vývojářům v jazycích C#, C++ a Python spouštět místně na počítačích s Windows modely AI ONNX prostřednictvím ONNX Runtime, s automatickou správou poskytovatelů spouštění pro různý hardware (CPU, GPU, NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) lze používat s modely z PyTorch, Tensorflow/Keras, TFLite, scikit-learn a dalších frameworků.


![WindowsML Schéma znázorňující průchod modelu ONNX přes Windows ML k jednotkám NPU, GPU a CPU.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML poskytuje sdílenou kopii ONNX Runtime pro celý systém Windows a také možnost dynamicky stahovat poskytovatele spouštění (EP).

### Proč Windows pro Edge AI?

**Univerzální podpora hardwaru**
Windows ML zajišťuje automatickou optimalizaci hardwaru v celém ekosystému Windows, takže vaše aplikace AI dosahují optimálního výkonu bez ohledu na základní architekturu čipu.

**Integrované prostředí AI Runtime**
Vestavěný inferenční modul Windows ML odstraňuje složité požadavky na nastavení a umožňuje vývojářům soustředit se na logiku aplikace, nikoli na infrastrukturu.

**Optimalizace pro počítače Copilot+ PC**
Účelově vytvořená rozhraní API navržená speciálně pro zařízení Windows nové generace s vyhrazenými neurálními procesorovými jednotkami (NPU) zajišťující mimořádný výkon na watt.

**Ekosystém pro vývojáře**
Bohaté nástroje, včetně integrace s Visual Studio, rozsáhlé dokumentace a ukázkových aplikací, které urychlují vývoj.

## Cíle výuky

Po absolvování tohoto průvodce vývojem Edge AI pro Windows získáte nezbytné dovednosti pro tvorbu produkčně připravených aplikací AI na platformě Windows.

### Základní technické kompetence

**Ovládnutí Windows AI Foundry**
- Porozumět architektuře a komponentám platformy Windows AI Foundry
- Zorientovat se v celém životním cyklu vývoje AI v ekosystému Windows
- Uplatňovat osvědčené bezpečnostní postupy při vývoji aplikací AI pro zařízení
- Optimalizovat aplikace pro různé hardwarové konfigurace Windows

**Odbornost v integraci API**
- Ovládat rozhraní Windows AI API pro textové, obrazové a multimodální aplikace
- Implementovat integraci jazykového modelu Phi Silica pro generování textu a uvažování
- Nasazovat funkce počítačového vidění pomocí vestavěných rozhraní API pro zpracování obrazu
- Přizpůsobovat předtrénované modely pomocí LoRA (adaptace s nízkým řádem) technik

**Implementace Foundry Local**
- Procházet, vyhodnocovat a nasazovat jazykové modely s otevřeným zdrojovým kódem pomocí Foundry Local CLI
- Porozumět optimalizaci a kvantizaci modelů pro místní nasazení
- Implementovat funkce AI offline, které fungují bez připojení k internetu
- Spravovat životní cyklus modelů a jejich aktualizace v produkčním prostředí

**Nasazení Windows ML**
- Přinášet do aplikací pro Windows vlastní modely ONNX pomocí Windows ML
- Využívat automatickou hardwarovou akceleraci na architekturách CPU, GPU a NPU
- Implementovat inferenci v reálném čase s optimálním využitím prostředků
- Navrhovat škálovatelné aplikace AI pro různé kategorie zařízení s Windows

### Dovednosti vývoje aplikací

**Vývoj pro Windows napříč platformami**
- Vytvářet aplikace s podporou AI pomocí .NET MAUI pro univerzální nasazení ve Windows
- Integrovat funkce AI do aplikací Win32, UWP a progresivních webových aplikací
- Implementovat responzivní návrhy uživatelského rozhraní přizpůsobující se stavu zpracování AI
- Zpracovávat asynchronní operace AI pomocí vhodných vzorů uživatelského prostředí

**Optimalizace výkonu**
- Profilovat a optimalizovat výkon inference AI v různých hardwarových konfiguracích
- Implementovat efektivní správu paměti pro velké jazykové modely
- Navrhovat aplikace, které se elegantně přizpůsobí dostupným hardwarovým možnostem
- Používat strategie ukládání často využívaných operací AI do mezipaměti

**Připravenost pro produkční prostředí**
- Implementovat komplexní zpracování chyb a záložní mechanismy
- Navrhovat telemetrii a monitorování výkonu aplikací AI
- Uplatňovat osvědčené bezpečnostní postupy pro místní ukládání a spouštění modelů AI
- Plánovat strategie nasazení pro podnikové i spotřebitelské aplikace

### Obchodní a strategické porozumění

**Architektura aplikací AI**
- Navrhovat hybridní architektury, které optimalizují zpracování AI mezi místním prostředím a cloudem
- Vyhodnocovat kompromisy mezi velikostí modelu, přesností a rychlostí inference
- Plánovat architektury toku dat, které zachovávají soukromí a současně umožňují inteligentní funkce
- Implementovat nákladově efektivní řešení AI, která se škálují podle požadavků uživatelů

**Pozice na trhu**
- Porozumět konkurenčním výhodám aplikací AI nativních pro Windows
- Určit případy použití, ve kterých AI přímo v zařízení poskytuje lepší uživatelský zážitek
- Vytvářet strategie uvedení aplikací pro Windows s rozšířenými funkcemi AI na trh
- Umístit aplikace tak, aby využívaly výhody ekosystému Windows

## Ukázky AI pro Windows App SDK

Windows App SDK nabízí komplexní ukázky integrace AI napříč několika frameworky a scénáři nasazení. Tyto ukázky jsou důležitým zdrojem informací pro pochopení postupů vývoje AI pro Windows.

### Ukázky Windows AI Foundry

| Ukázka | Framework | Oblast zaměření | Klíčové funkce |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integrace Windows AI API | Kompletní aplikace WinUI demonstrující Windows AI API, optimalizaci ARM64 a nasazení jako balíčku |

**Klíčové technologie:**
- Windows AI API
- Framework WinUI 3
- Optimalizace platformy ARM64
- Kompatibilita s Copilot+ PC
- Nasazení aplikace jako balíčku

**Předpoklady:**
- Doporučuje se Windows 11 na počítači Copilot+ PC
- Visual Studio 2022
- Konfigurace sestavení ARM64
- Windows App SDK 1.8.1+

### Ukázky Windows ML

#### Ukázky C++

| Ukázka | Typ | Oblast zaměření | Klíčové funkce |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolová aplikace | Základy Windows ML | Zjišťování EP, možnosti příkazového řádku, kompilace modelu |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolová aplikace | Nasazení frameworku | Sdílené prostředí runtime, menší velikost nasazení |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Konzolová aplikace | Samostatné nasazení | Samostatné nasazení bez závislostí na prostředí runtime |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Použití knihovny | WindowsML ve sdílené knihovně, správa paměti |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Ukázka | Kurz ResNet | Konverze modelu, kompilace EP, kurz Build 2025 |

#### Ukázky jazyka C# Konzolové aplikace

**Konzolové aplikace**

| Ukázka | Typ | Oblast zaměření | Klíčové funkce |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Konzolová aplikace | Základy integrace C# Integrace | Použití sdílených pomocných funkcí, rozhraní příkazového řádku |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Ukázka | Kurz ResNet | Konverze modelu, kompilace EP, kurz Build 2025 |

**Aplikace s grafickým uživatelským rozhraním**

| Ukázka | Framework | Oblast zaměření | Klíčové funkce |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Desktopové grafické rozhraní | Klasifikace obrázků pomocí rozhraní WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Tradiční grafické rozhraní | Klasifikace obrázků pomocí Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Moderní grafické rozhraní | Klasifikace obrázků pomocí rozhraní WinUI 3 |

#### Ukázky Pythonu

| Ukázka | Jazyk | Oblast zaměření | Klíčové funkce |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Klasifikace obrázků | Vazby WinML pro Python, dávkové zpracování obrázků |

### Předpoklady ukázek

**Systémové požadavky:**
- Počítač s Windows 11 verze 24H2 (sestavení 26100) nebo novější
- Visual Studio 2022 s úlohami C++ a .NET
- Windows App SDK 1.8.1 nebo novější
- Python 3.10–3.13 pro ukázky Pythonu na zařízeních x64 a ARM64

**Specifické požadavky Windows AI Foundry:**
- Pro optimální výkon se doporučuje počítač Copilot+ PC
- Konfigurace sestavení ARM64 pro ukázky Windows AI
- Je vyžadována identita balíčku (nebalené aplikace již nejsou podporovány)

### Běžný postup práce s ukázkami

Většina ukázek Windows ML se řídí tímto standardním postupem:

1. **Inicializace prostředí** – Vytvoření prostředí ONNX Runtime
2. **Registrace poskytovatelů spouštění** – Vyhledání a registrace dostupných hardwarových akcelerátorů (CPU, GPU, NPU)
3. **Načtení modelu** – Načtení modelu ONNX, případně jeho kompilace pro cílový hardware
4. **Předzpracování vstupu** – Převod obrázků/dat do formátu vstupu modelu
5. **Spuštění inference** – Spuštění modelu a získání predikcí
6. **Zpracování výsledků** – Použití softmaxu a zobrazení predikcí s nejvyšším skóre

### Používané soubory modelů

| Model | Účel | Součástí | Poznámky |
|-------|---------|----------|-------|
| SqueezeNet | Lehká klasifikace obrázků | ✅ Součástí | Předtrénovaný, připravený k použití |
| ResNet-50 | Vysoce přesná klasifikace obrázků | ❌ Vyžaduje konverzi | Použijte [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) ke konverzi |

### Podpora hardwaru

Všechny ukázky automaticky zjišťují dostupný hardware a využívají jej:
- **CPU** – Univerzální podpora na všech zařízeních s Windows
- **GPU** – Automatické zjišťování a optimalizace dostupného grafického hardwaru
- **NPU** – Využívá neurální procesorové jednotky v podporovaných zařízeních (Copilot+ PC)

## Komponenty platformy Windows AI Foundry

### 1. Windows AI API

Windows AI API nabízejí připravené funkce AI využívající modely přímo v zařízení, optimalizované pro účinnost a výkon na počítačích Copilot+ PC s minimálními nároky na nastavení.

#### Hlavní kategorie API

**Jazykový model Phi Silica**
- Malý, ale výkonný jazykový model pro generování textu a uvažování
- Optimalizováno pro inferenci v reálném čase s minimální spotřebou energie
- Podpora vlastního dolaďování pomocí technik LoRA
- Integrace se sémantickým vyhledáváním a získáváním znalostí ve Windows

**Rozhraní API pro počítačové vidění**
- **Rozpoznávání textu (OCR)**: Extrahuje text z obrázků s vysokou přesností
- **Zvýšení rozlišení obrázku**: Zvětšování obrázků pomocí místních modelů AI
- **Segmentace obrázků**: Rozpoznávání a izolace konkrétních objektů v obrázcích
- **Popis obrázku**: Generování podrobných textových popisů vizuálního obsahu
- **Odstranění objektu**: Odstraňování nežádoucích objektů z obrázků pomocí doplňování obrazu s podporou AI

**Multimodální funkce**
- **Integrace vidění a jazyka**: Kombinace porozumění textu a obrázkům
- **Sémantické vyhledávání**: Povolení dotazů v přirozeném jazyce napříč multimediálním obsahem
- **Získávání znalostí**: Tvorba inteligentních vyhledávacích prostředí s místními daty

### 2. Foundry Local

Foundry Local poskytuje vývojářům rychlý přístup k připraveným jazykovým modelům s otevřeným zdrojovým kódem na hardwaru Windows a umožňuje modely procházet, testovat, používat a nasazovat v místních aplikacích.

#### Ukázkové aplikace Foundry Local

Úložiště [Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) nabízí komplexní ukázky v několika programovacích jazycích a frameworcích, které představují různé způsoby integrace a případy použití.

| Ukázka | Jazyk/Framework | Oblast zaměření | Klíčové funkce |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Implementace RAG | Integrace Semantic Kernel, vektorové úložiště Qdrant, vektory JINA, příjem dokumentů, streamovaný chat |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Desktopová chatovací aplikace | Multiplatformní chat, přepínání mezi místním a/cloudovým modelem, integrace OpenAI SDK, streamování v reálném čase |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Základní integrace | Jednoduché použití SDK, inicializace modelu, základní funkce chatu |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Základní integrace | Použití Python SDK, streamované odpovědi, API kompatibilní s OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Integrace systémů | Nízkourovňové použití SDK, asynchronní operace, HTTP klient reqwest |

#### Kategorie ukázek podle případu použití

**RAG (generování s rozšířeným vyhledáváním)**
- **dotNET/rag**: Kompletní implementace RAG pomocí Semantic Kernel, vektorové databáze Qdrant a vektorů JINA
- **Architektura**: Příjem dokumentů → dělení textu na části → vektorové reprezentace → vyhledávání podobnosti → odpovědi zohledňující kontext
- **Technologie**: Microsoft.SemanticKernel, Qdrant.Client, vektory BERT ONNX, streamované dokončování chatu

**Desktopové aplikace**
- **electron/foundry-chat**: Chatovací aplikace připravená pro produkční prostředí s přepínáním mezi místním a/cloudovým modelem
- **Funkce**: Výběr modelu, streamované odpovědi, zpracování chyb, multiplatformní nasazení
- **Architektura**: Hlavní proces Electron, komunikace IPC, zabezpečené skripty preload

**Příklady integrace SDK**
- **JavaScript (Node.js)**: Základní interakce s modelem a streamované odpovědi
- **Python**: Použití API kompatibilního s OpenAI s asynchronním streamováním
- **Rust**: Nízkourovňová integrace s reqwest a tokio pro asynchronní operace

#### Předpoklady ukázek Foundry Local

**Systémové požadavky:**
- Windows 11 s nainstalovaným Foundry Local
- Node.js v16+ pro ukázky v JavaScriptu/ukázky Electronu
- .NET 8.0+ pro ukázky v C# ukázky
- Python 3.10+ pro ukázky v Pythonu
- Rust 1.70+ pro ukázky v Rustu

**Instalace:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Nastavení specifické pro ukázky

**Ukázka RAG v dotNET:**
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

**Ukázka chatu v Electronu:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Ukázky v Rustu:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Klíčové funkce

**Katalog modelů**
- Komplexní kolekce předem optimalizovaných modelů s otevřeným zdrojovým kódem
- Modely optimalizované pro CPU, GPU a NPU, připravené k okamžitému nasazení
- Podpora oblíbených rodin modelů včetně Llama, Mistral, Phi a specializovaných doménových modelů

**Integrace CLI**
- Rozhraní příkazového řádku pro správu a nasazování modelů
- Automatizované pracovní postupy optimalizace a kvantizace
- Integrace s oblíbenými vývojovými prostředími a kanály CI/CD

**Místní nasazení**
- Plně offline provoz bez závislostí na cloudu
- Podpora vlastních formátů a konfigurací modelů
- Efektivní poskytování modelů s automatickou optimalizací hardwaru

### 3. Windows ML

Windows ML slouží jako základní platforma AI a integrované prostředí pro inferenci ve Windows a umožňuje vývojářům efektivně nasazovat vlastní modely v širokém ekosystému hardwaru Windows.

#### Výhody architektury

**Univerzální podpora hardwaru**
- Automatická optimalizace pro čipy AMD, Intel, NVIDIA a Qualcomm
- Podpora spouštění na CPU, GPU a NPU s transparentním přepínáním
- Abstrakce hardwaru, která eliminuje nutnost optimalizace pro konkrétní platformu

**Flexibilita modelů**
- Podpora formátu modelů ONNX s automatickým převodem z oblíbených frameworků
- Nasazování vlastních modelů s výkonem na úrovni produkčního prostředí
- Integrace se stávajícími architekturami aplikací Windows

**Integrace do podnikového prostředí**
- Kompatibilita s rámci zabezpečení a dodržování předpisů Windows
- Podpora nástrojů pro podnikové nasazení a správu
- Integrace se systémy správy a monitorování zařízení Windows

## Vývojový proces

### Fáze 1: Příprava prostředí a konfigurace nástrojů

**Příprava vývojového prostředí**
1. Nainstalujte Visual Studio 2022 s úlohami pro C++ a .NET
2. Nainstalujte Windows App SDK 1.8.1 nebo novější
3. Nakonfigurujte nástroje CLI Windows AI Foundry
4. Nastavte rozšíření AI Toolkit pro Visual Studio Code
5. Zaveďte nástroje pro profilování a monitorování výkonu
6. Zajistěte konfiguraci sestavení ARM64 pro optimalizaci Copilot+ PC

**Nastavení ukázkového úložiště**
1. Naklonujte úložiště [ukázek Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Přejděte do `Samples/WindowsAIFoundry/cs-winui` pro příklady rozhraní Windows AI API
3. Přejděte do `Samples/WindowsML` pro komplexní příklady Windows ML
4. Projděte si [požadavky na sestavení](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) pro cílové platformy

**Prozkoumání AI Dev Gallery**
- Prozkoumejte ukázkové aplikace a referenční implementace
- Vyzkoušejte rozhraní Windows AI API v interaktivních ukázkách
- Projděte si zdrojový kód a seznamte se s osvědčenými postupy a vzory
- Určete relevantní ukázky pro konkrétní případ použití

### Fáze 2: Výběr a integrace modelu

**Analýza požadavků**
- Definujte funkční požadavky na možnosti AI
- Stanovte omezení výkonu a cíle optimalizace
- Vyhodnoťte požadavky na ochranu soukromí a zabezpečení
- Naplánujte architekturu nasazení a strategie škálování

**Vyhodnocení modelů**
- Pomocí Foundry Local otestujte modely s otevřeným zdrojovým kódem pro svůj případ použití
- Porovnejte rozhraní Windows AI API s požadavky na vlastní modely
- Vyhodnoťte kompromisy mezi velikostí modelu, přesností a rychlostí inference
- Vytvořte prototypy přístupů k integraci vybraných modelů

### Fáze 3: Vývoj aplikace

**Základní integrace**
- Implementujte integraci rozhraní Windows AI API s odpovídajícím ošetřením chyb
- Navrhněte uživatelská rozhraní, která zohledňují pracovní postupy zpracování AI
- Implementujte strategie ukládání do mezipaměti a optimalizace inference modelu
- Přidejte telemetrii a monitorování výkonu operací AI

**Testování a ověření**
- Otestujte aplikace v různých hardwarových konfiguracích Windows
- Ověřte metriky výkonu při různém zatížení
- Zaveďte automatizované testování spolehlivosti funkcí AI
- Otestujte uživatelský dojem u funkcí rozšířených o AI

### Fáze 4: Optimalizace a nasazení

**Optimalizace výkonu**
- Profilujte výkon aplikace v cílových hardwarových konfiguracích
- Optimalizujte využití paměti a způsoby načítání modelů
- Implementujte adaptivní chování podle dostupných hardwarových možností
- Vylaďte uživatelský dojem pro různé výkonnostní scénáře

**Nasazení do produkčního prostředí**
- Zabalte aplikace včetně odpovídajících závislostí modelů AI
- Implementujte mechanismy aktualizace modelů a logiky aplikace
- Nakonfigurujte monitorování a analytiku pro produkční prostředí
- Naplánujte strategie zavádění pro podnikové i spotřebitelské nasazení

## Praktické příklady implementace

### Příklad 1: Aplikace pro inteligentní zpracování dokumentů

Vytvořte aplikaci Windows, která zpracovává dokumenty pomocí několika funkcí AI:

**Použité technologie:**
- Phi Silica pro shrnutí dokumentů a odpovídání na otázky
- Rozhraní OCR API pro extrakci textu z naskenovaných dokumentů
- Rozhraní API pro popis obrázků k analýze grafů a diagramů
- Vlastní modely ONNX pro klasifikaci dokumentů

**Postup implementace:**
- Navrhněte modulární architekturu s vyměnitelnými komponentami AI
- Implementujte asynchronní zpracování velkých dávek dokumentů
- Přidejte indikátory průběhu a možnost zrušení dlouhotrvajících operací
- Zajistěte offline provoz pro zpracování citlivých dokumentů

### Příklad 2: Systém pro správu maloobchodních zásob

Vytvořte systém správy zásob s podporou AI pro maloobchodní aplikace:

**Použité technologie:**
- Segmentace obrázků pro identifikaci produktů
- Vlastní modely počítačového vidění pro klasifikaci značek a kategorií
- Nasazení specializovaných jazykových modelů pro maloobchod pomocí Foundry Local
- Integrace se stávajícími systémy POS a správy zásob

**Postup implementace:**
- Vytvořte integraci kamery pro skenování produktů v reálném čase
- Implementujte rozpoznávání čárových kódů a produktů podle vzhledu
- Přidejte dotazy na zásoby v přirozeném jazyce pomocí místních jazykových modelů
- Navrhněte škálovatelnou architekturu pro nasazení ve více prodejnách

### Příklad 3: Asistent pro zdravotnickou dokumentaci

Vyviňte nástroj pro zdravotnickou dokumentaci, který chrání soukromí:

**Použité technologie:**
- Phi Silica pro generování lékařských poznámek a podporu klinického rozhodování
- OCR pro digitalizaci ručně psaných zdravotnických záznamů
- Vlastní lékařské jazykové modely nasazené prostřednictvím Windows ML
- Místní vektorové úložiště pro vyhledávání zdravotnických znalostí

**Postup implementace:**
- Zajistěte úplný offline provoz na ochranu soukromí pacientů
- Implementujte ověřování a návrhy lékařské terminologie
- Přidejte auditní protokolování pro dodržování předpisů
- Navrhněte integraci se stávajícími systémy elektronické zdravotní dokumentace

## Strategie optimalizace výkonu

### Vývoj s ohledem na hardware

**Optimalizace NPU**
- Navrhujte aplikace tak, aby využívaly možnosti NPU v počítačích Copilot+ PC
- Zajistěte plynulý přechod na GPU/a CPU v zařízeních bez NPU
- Optimalizujte formáty modelů pro akceleraci specifickou pro NPU
- Sledujte využití NPU a tepelné charakteristiky

**Správa paměti**
- Implementujte efektivní strategie načítání modelů a ukládání do mezipaměti
- U velkých modelů použijte mapování paměti a zkraťte tak dobu spouštění
- Navrhujte aplikace s ohledem na paměť pro zařízení s omezenými prostředky
- Implementujte kvantizaci modelů pro optimalizaci paměti

**Účinnost baterie**
- Optimalizujte operace AI pro minimální spotřebu energie
- Implementujte adaptivní zpracování podle stavu baterie
- Navrhujte efektivní zpracování na pozadí pro průběžné operace AI
- K optimalizaci spotřeby energie používejte nástroje pro profilování spotřeby

### Aspekty škálovatelnosti

**Vícevláknové zpracování**
- Navrhujte operace AI bezpečné pro vlákna a podporující souběžné zpracování
- Implementujte efektivní rozdělování práce mezi dostupná jádra
- Používejte vzory async/a await pro neblokující operace AI
- Naplánujte optimalizaci fondu vláken pro různé hardwarové konfigurace

**Strategie ukládání do mezipaměti**
- Implementujte inteligentní ukládání často používaných operací AI do mezipaměti
- Navrhněte strategie zneplatnění mezipaměti při aktualizacích modelů
- Pro náročné operace předzpracování používejte trvalou mezipaměť
- Implementujte distribuované ukládání do mezipaměti pro scénáře s více uživateli

## Osvědčené postupy pro zabezpečení a ochranu soukromí

### Ochrana dat

**Místní zpracování**
- Zajistěte, aby citlivá data nikdy neopustila místní zařízení
- Implementujte zabezpečené úložiště pro modely AI a dočasná data
- K izolaci aplikací používejte funkce zabezpečení Windows
- Šifrujte uložené modely a průběžné výsledky zpracování

**Zabezpečení modelů**
- Před načtením a spuštěním ověřte integritu modelu
- Implementujte zabezpečené mechanismy aktualizace modelů
- Používejte podepsané modely, abyste zabránili neoprávněným úpravám
- Nastavte řízení přístupu k souborům modelů a konfiguraci

### Aspekty dodržování předpisů

**Soulad s předpisy**
- Navrhujte aplikace tak, aby splňovaly požadavky GDPR, HIPAA a dalších předpisů
- Implementujte auditní protokolování procesů rozhodování AI
- Zajistěte transparentnost výsledků generovaných AI
- Umožněte uživatelům řídit zpracování dat pomocí AI

**Podnikové zabezpečení**
- Integrujte podnikové zásady zabezpečení Windows
- Podporujte spravované nasazení prostřednictvím podnikových nástrojů pro správu
- Implementujte řízení přístupu k funkcím AI na základě rolí
- Zajistěte administrativní řízení funkcí AI

## Řešení potíží a ladění

### Běžné vývojové výzvy

**Problémy s konfigurací sestavení**
- U ukázek Windows AI API zajistěte konfiguraci platformy ARM64
- Ověřte kompatibilitu verze Windows App SDK (Je vyžadována verze 1.8.1 nebo novější)
- Zkontrolujte správné nakonfigurování identity balíčku (vyžadováno pro rozhraní Windows AI API)
- Ověřte, že nástroje pro sestavení podporují verzi cílového frameworku

**Problémy s načítáním modelů**
- Ověřte kompatibilitu modelu ONNX s Windows ML
- Zkontrolujte integritu souboru modelu a požadavky na jeho formát
- Ověřte požadavky konkrétních modelů na hardwarové možnosti
- Laděním řešte problémy s přidělováním paměti při načítání modelů
- Zajistěte registraci poskytovatele spuštění pro hardwarovou akceleraci

**Aspekty režimu nasazení**
- **Samostatný režim**: Plně podporován, ale výsledná aplikace je větší
- **Režim závislý na frameworku**: Menší velikost, ale vyžaduje sdílené běhové prostředí
- **Zabalené aplikace**: Rozhraní Windows AI API je již nepodporují
- Použijte `dotnet run -p:Platform=ARM64 -p:SelfContained=true` pro samostatné nasazení ARM64

**Problémy s výkonem**
- Profilujte výkon aplikace v různých hardwarových konfiguracích
- Určete úzká místa v kanálech zpracování AI
- Optimalizujte operace předzpracování a následného zpracování dat
- Implementujte monitorování výkonu a upozorňování

**Potíže s integrací**
- Laděním a odpovídajícím ošetřením chyb řešte problémy s integrací API
- Ověřte formáty vstupních dat a požadavky na předzpracování
- Důkladně otestujte okrajové případy a chybové stavy
- Zaveďte komplexní protokolování pro ladění problémů v produkčním prostředí

### Nástroje a techniky ladění

**Integrace s Visual Studio**
- K analýze spuštění modelu použijte ladicí nástroj AI Toolkit
- Profilujte výkon operací AI
- Laděte asynchronní operace AI s odpovídajícím ošetřením výjimek
- K optimalizaci používejte nástroje pro profilování paměti

**Nástroje Windows AI Foundry**
- K testování a ověřování modelů využijte Foundry Local CLI
- K ověření integrace používejte nástroje pro testování rozhraní Windows AI API
- Implementujte vlastní protokolování pro monitorování operací AI
- Vytvořte automatizované testy spolehlivosti funkcí AI

## Příprava aplikací na budoucnost

### Nové technologie

**Hardware nové generace**
- Navrhujte aplikace tak, aby využívaly budoucí možnosti NPU
- Počítejte s většími a složitějšími modely
- Implementujte adaptivní architektury pro vyvíjející se hardware
- Zvažte algoritmy připravené na kvantové počítače pro budoucí kompatibilitu

**Pokročilé možnosti AI**
- Připravte se na integraci multimodální AI napříč širší škálou typů dat
- Počítejte se spolupracující AI mezi více zařízeními v reálném čase
- Navrhujte s ohledem na možnosti federovaného učení
- Zvažte hybridní architektury inteligence na okraji sítě a v cloudu

### Průběžné učení a přizpůsobování

**Aktualizace modelů**
- Implementujte bezproblémové mechanismy aktualizace modelů
- Navrhujte aplikace tak, aby se přizpůsobovaly vylepšeným možnostem modelů
- Zajistěte zpětnou kompatibilitu se stávajícími modely
- Implementujte A/B testování pro vyhodnocení výkonu modelů

**Vývoj funkcí**
- Navrhujte modulární architektury, které umožňují přidávat nové funkce AI
- Počítejte s integrací nově vznikajících rozhraní Windows AI API
- Implementujte příznaky funkcí pro postupné zavádění možností
- Navrhujte uživatelská rozhraní, která se přizpůsobují vylepšeným funkcím AI

## Závěr

Vývoj řešení Edge AI pro Windows představuje spojení výkonných funkcí AI s robustní, zabezpečenou a škálovatelnou platformou Windows. Osvojením ekosystému Windows AI Foundry mohou vývojáři vytvářet inteligentní aplikace, které nabízejí výjimečný uživatelský dojem a zároveň splňují nejvyšší standardy ochrany soukromí, zabezpečení a výkonu.

Kombinace rozhraní Windows AI API, Foundry Local a Windows ML poskytuje bezkonkurenční základ pro vývoj nové generace inteligentních aplikací Windows. Platforma Windows zajistí, že se vaše aplikace budou vyvíjet spolu s novými technologiemi a zároveň si zachovají kompatibilitu a výkon napříč rozmanitým ekosystémem hardwaru Windows.

Ať už vytváříte spotřebitelské aplikace, podniková řešení nebo specializované nástroje pro konkrétní odvětví, vývoj Edge AI pro Windows vám umožňuje vytvářet inteligentní, pohotové a hluboce integrované prostředí, které naplno využívá možnosti moderních zařízení Windows.

## Další zdroje

### Dokumentace a vzdělávání
- [Dokumentace Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Referenční příručka Windows AI API](https://learn.microsoft.com/windows/ai/apis/)
- [Začínáme s vývojem aplikace pomocí rozhraní Windows AI API](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Začínáme s Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Přehled Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Systémové požadavky Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Nastavení vývojového prostředí Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Ukázková úložiště a kód
- [Ukázky Windows App SDK – Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Ukázky Windows App SDK – Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Příklady inference ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Úložiště ukázek Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples)

### Vývojářské nástroje
- [AI Toolkit pro Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Ukázky Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Nástroje pro převod modelů](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Technická podpora
- [Dokumentace Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Dokumentace ONNX Runtime](https://onnxruntime.ai/docs/)
- [Dokumentace Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Nahlásit problém – ukázky Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Komunita a podpora
- [Komunita vývojářů Windows](https://developer.microsoft.com/en-us/windows/)
- [Blog Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Školení AI na Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Tato příručka se bude vyvíjet spolu s rychle se rozvíjejícím ekosystémem AI ve Windows. Pravidelné aktualizace zajistí soulad s nejnovějšími možnostmi platformy a osvědčenými vývojovými postupy.*

[08. Praktická práce s Microsoft Foundry Local – kompletní sada nástrojů pro vývojáře](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->