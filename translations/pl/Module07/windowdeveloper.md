# Przewodnik tworzenia aplikacji Edge AI dla systemu Windows

## Wprowadzenie

Witamy w świecie tworzenia aplikacji Edge AI dla systemu Windows — kompleksowym przewodniku po tworzeniu inteligentnych aplikacji wykorzystujących możliwości sztucznej inteligencji działającej na urządzeniu za pomocą platformy Windows AI Foundry firmy Microsoft. Przewodnik jest przeznaczony dla deweloperów systemu Windows, którzy chcą zintegrować z aplikacjami najnowocześniejsze funkcje Edge AI, wykorzystując pełen zakres akceleracji sprzętowej systemu Windows.

### Zalety AI w systemie Windows

Windows AI Foundry to ujednolicona, niezawodna i bezpieczna platforma obsługująca pełny cykl życia tworzenia rozwiązań AI — od wyboru i dostrajania modeli po ich optymalizację i wdrażanie w architekturach CPU, GPU, NPU i chmurach hybrydowych. Platforma demokratyzuje tworzenie rozwiązań AI, zapewniając:

- **Abstrakcja sprzętu**: Bezproblemowe wdrażanie na układach AMD, Intel, NVIDIA i Qualcomm
- **Inteligencja na urządzeniu**: AI chroniąca prywatność, działająca całkowicie na lokalnym sprzęcie
- **Zoptymalizowana wydajność**: Modele wstępnie zoptymalizowane pod kątem konfiguracji sprzętowych systemu Windows
- **Gotowość do wdrożeń w przedsiębiorstwach**: Funkcje zabezpieczeń i zgodności klasy produkcyjnej

### Windows ML 
Windows Machine Learning (ML) umożliwia deweloperom języków C#, C++ i Python lokalne uruchamianie modeli AI ONNX na komputerach z systemem Windows za pośrednictwem ONNX Runtime, z automatycznym zarządzaniem dostawcami wykonania dla różnych typów sprzętu (CPU, GPU, NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) można używać z modelami z PyTorch, Tensorflow/Keras, TFLite, scikit-learn i innych platform.


![WindowsML Diagram pokazujący, jak model ONNX przechodzi przez Windows ML, a następnie trafia do jednostek NPU, GPU i CPU.l](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML zapewnia wspólną dla całego systemu Windows kopię ONNX Runtime oraz możliwość dynamicznego pobierania dostawców wykonania (EP).

### Dlaczego Windows do Edge AI?

**Uniwersalna obsługa sprzętu**
Windows ML zapewnia automatyczną optymalizację sprzętową w całym ekosystemie Windows, dzięki czemu aplikacje AI działają optymalnie niezależnie od architektury układu.

**Zintegrowane środowisko wykonawcze AI**
Wbudowany aparat wnioskowania Windows ML eliminuje konieczność skomplikowanej konfiguracji, pozwalając deweloperom skupić się na logice aplikacji, a nie na kwestiach infrastruktury.

**Optymalizacja pod kątem komputerów Copilot+ PC**
Specjalnie zaprojektowane interfejsy API dla urządzeń Windows nowej generacji z dedykowanymi jednostkami przetwarzania neuronowego (NPU) zapewniającymi wyjątkową wydajność na wat.

**Ekosystem deweloperski**
Bogaty zestaw narzędzi, w tym integracja z Visual Studio, obszerna dokumentacja i przykładowe aplikacje przyspieszające cykle tworzenia oprogramowania.

## Cele edukacyjne

Po ukończeniu tego przewodnika po tworzeniu aplikacji Windows Edge AI opanujesz podstawowe umiejętności potrzebne do tworzenia gotowych do wdrożenia aplikacji AI na platformie Windows.

### Podstawowe kompetencje techniczne

**Biegłość w Windows AI Foundry**
- Poznaj architekturę i składniki platformy Windows AI Foundry
- Poznaj pełny cykl tworzenia rozwiązań AI w ekosystemie Windows
- Stosuj najlepsze praktyki zabezpieczeń w aplikacjach AI działających na urządzeniu
- Optymalizuj aplikacje pod kątem różnych konfiguracji sprzętowych systemu Windows

**Biegłość w integracji interfejsów API**
- Opanuj interfejsy API Windows AI dla aplikacji tekstowych, wizyjnych i multimodalnych
- Zintegruj model językowy Phi Silica na potrzeby generowania tekstu i rozumowania
- Wdrażaj funkcje widzenia komputerowego za pomocą wbudowanych interfejsów API przetwarzania obrazów
- Dostosowuj wstępnie wytrenowane modele za pomocą LoRA (adaptacji niskiego rzędu) techniki

**Implementacja Foundry Local**
- Przeglądaj, oceniaj i wdrażaj modele językowe typu open source za pomocą interfejsu wiersza polecenia Foundry Local
- Poznaj optymalizację i kwantyzację modeli na potrzeby wdrażania lokalnego
- Wdrażaj funkcje AI działające bez połączenia z internetem
- Zarządzaj cyklem życia modeli i ich aktualizacjami w środowiskach produkcyjnych

**Wdrażanie Windows ML**
- Wprowadzaj niestandardowe modele ONNX do aplikacji Windows za pomocą Windows ML
- Wykorzystuj automatyczną akcelerację sprzętową w architekturach CPU, GPU i NPU
- Wdrażaj wnioskowanie w czasie rzeczywistym przy optymalnym wykorzystaniu zasobów
- Projektuj skalowalne aplikacje AI dla różnych kategorii urządzeń z systemem Windows

### Umiejętności tworzenia aplikacji

**Tworzenie aplikacji wieloplatformowych dla systemu Windows**
- Twórz aplikacje oparte na AI za pomocą .NET MAUI, aby wdrażać je w całym ekosystemie Windows
- Integruj funkcje AI z aplikacjami Win32, UWP i progresywnymi aplikacjami internetowymi
- Projektuj responsywne interfejsy użytkownika dostosowujące się do stanu przetwarzania AI
- Obsługuj asynchroniczne operacje AI zgodnie z dobrymi wzorcami obsługi użytkownika

**Optymalizacja wydajności**
- Profiluj i optymalizuj wydajność wnioskowania AI w różnych konfiguracjach sprzętowych
- Wdrażaj efektywne zarządzanie pamięcią dla dużych modeli językowych
- Projektuj aplikacje, które płynnie dostosowują działanie do dostępnych możliwości sprzętu
- Stosuj strategie buforowania często używanych operacji AI

**Gotowość do wdrożenia produkcyjnego**
- Wdrażaj kompleksową obsługę błędów i mechanizmy awaryjne
- Projektuj telemetrię i monitorowanie wydajności aplikacji AI
- Stosuj najlepsze praktyki zabezpieczania lokalnego przechowywania i wykonywania modeli AI
- Planuj strategie wdrażania aplikacji dla przedsiębiorstw i konsumentów

### Wiedza biznesowa i strategiczna

**Architektura aplikacji AI**
- Projektuj architektury hybrydowe, które optymalizują podział przetwarzania AI między urządzenie lokalne a chmurę
- Oceniaj kompromisy między rozmiarem modelu, dokładnością i szybkością wnioskowania
- Planuj architekturę przepływu danych, która chroni prywatność, a jednocześnie umożliwia inteligentne przetwarzanie
- Wdrażaj ekonomiczne rozwiązania AI skalujące się wraz z potrzebami użytkowników

**Pozycjonowanie na rynku**
- Poznaj przewagi konkurencyjne aplikacji AI natywnych dla systemu Windows
- Określaj przypadki użycia, w których AI działająca na urządzeniu zapewnia lepsze doświadczenia użytkownika
- Opracowuj strategie wprowadzania na rynek aplikacji Windows wzbogaconych o AI
- Pozycjonuj aplikacje tak, aby wykorzystywały zalety ekosystemu Windows

## Przykłady AI z Windows App SDK

Windows App SDK udostępnia kompleksowe przykłady pokazujące integrację AI w wielu strukturach i scenariuszach wdrażania. Są one niezbędnym źródłem informacji pozwalającym poznać wzorce tworzenia rozwiązań Windows AI.

### Przykłady Windows AI Foundry

| Przykład | Struktura | Obszar zastosowania | Najważniejsze funkcje |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integracja interfejsów API Windows AI | Kompletna aplikacja WinUI demonstrująca interfejsy API Windows AI, optymalizację ARM64 i wdrażanie w postaci pakietu |

**Kluczowe technologie:**
- Interfejsy API Windows AI
- Struktura WinUI 3
- Optymalizacja platformy ARM64
- Zgodność z Copilot+ PC
- Wdrażanie aplikacji w postaci pakietu

**Wymagania wstępne:**
- Zalecany system Windows 11 na komputerze Copilot+ PC
- Visual Studio 2022
- Konfiguracja kompilacji ARM64
- Windows App SDK 1.8.1 lub nowszy

### Przykłady Windows ML

#### Przykłady w języku C++

| Przykład | Typ | Obszar zastosowania | Najważniejsze funkcje |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplikacja konsolowa | Podstawy Windows ML | Wyszukiwanie EP, opcje wiersza polecenia, kompilacja modelu |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplikacja konsolowa | Wdrażanie zależne od struktury | Wspólne środowisko wykonawcze, mniejszy rozmiar wdrożenia |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplikacja konsolowa | Wdrażanie samodzielne | Wdrożenie autonomiczne, bez zależności od środowiska wykonawczego |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Użycie biblioteki | WindowsML w bibliotece współdzielonej, zarządzanie pamięcią |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demo | Samouczek ResNet | Konwersja modelu, kompilacja EP, samouczek Build 2025 |

#### Przykłady w języku C# Aplikacje konsolowe

**Aplikacje konsolowe**

| Przykład | Typ | Obszar zastosowania | Najważniejsze funkcje |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Aplikacja konsolowa | Podstawowa integracja C# Integracja | Użycie współdzielonych funkcji pomocniczych, interfejs wiersza polecenia |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demo | Samouczek ResNet | Konwersja modelu, kompilacja EP, samouczek Build 2025 |

**Aplikacje z graficznym interfejsem użytkownika**

| Przykład | Struktura | Obszar zastosowania | Najważniejsze funkcje |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Graficzny interfejs aplikacji klasycznej | Klasyfikacja obrazów z interfejsem WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Tradycyjny graficzny interfejs użytkownika | Klasyfikacja obrazów z interfejsem Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Nowoczesny graficzny interfejs użytkownika | Klasyfikacja obrazów z interfejsem WinUI 3 |

#### Przykłady w języku Python

| Przykład | Język | Obszar zastosowania | Najważniejsze funkcje |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Klasyfikacja obrazów | Powiązania WinML dla języka Python, przetwarzanie obrazów partiami |

### Wymagania wstępne dotyczące przykładów

**Wymagania systemowe:**
- Komputer z systemem Windows 11 w wersji 24H2 (kompilacja 26100) lub nowszej
- Visual Studio 2022 z obciążeniami C++ i .NET
- Windows App SDK 1.8.1 lub nowszy
- Python 3.10–3.13 dla przykładów w języku Python na urządzeniach x64 i ARM64

**Wymagania dotyczące Windows AI Foundry:**
- Aby uzyskać optymalną wydajność, zalecany jest komputer Copilot+ PC
- Konfiguracja kompilacji ARM64 dla przykładów Windows AI
- Wymagana tożsamość pakietu (aplikacje niewchodzące w skład pakietu nie są już obsługiwane)

### Typowy przepływ pracy z przykładem

Większość przykładów Windows ML realizuje następujący standardowy schemat:

1. **Inicjowanie środowiska** - Utwórz środowisko ONNX Runtime
2. **Rejestrowanie dostawców wykonania** - Wykryj i zarejestruj dostępne akceleratory sprzętowe (CPU, GPU, NPU)
3. **Ładowanie modelu** - Załaduj model ONNX i opcjonalnie skompiluj go pod kątem docelowego sprzętu
4. **Wstępne przetwarzanie danych wejściowych** - Konwertuj obrazy/dane na format wejściowy modelu
5. **Uruchamianie wnioskowania** - Uruchom model i uzyskaj przewidywania
6. **Przetwarzanie wyników** - Zastosuj funkcję softmax i wyświetl najlepsze przewidywania

### Używane pliki modeli

| Model | Przeznaczenie | Dołączony | Uwagi |
|-------|---------|----------|-------|
| SqueezeNet | Lekka klasyfikacja obrazów | ✅ Dołączony | Wstępnie wytrenowany, gotowy do użycia |
| ResNet-50 | Klasyfikacja obrazów o wysokiej dokładności | ❌ Wymaga konwersji | Użyj [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) do konwersji |

### Obsługa sprzętu

Wszystkie przykłady automatycznie wykrywają dostępny sprzęt i korzystają z niego:
- **CPU** - Uniwersalna obsługa na wszystkich urządzeniach z systemem Windows
- **GPU** - Automatyczne wykrywanie i optymalizacja pod kątem dostępnego sprzętu graficznego
- **NPU** - Wykorzystuje jednostki przetwarzania neuronowego w obsługiwanych urządzeniach (Komputery Copilot+ PC)

## Składniki platformy Windows AI Foundry

### 1. Interfejsy API Windows AI

Interfejsy API Windows AI zapewniają gotowe do użycia funkcje AI oparte na modelach działających na urządzeniu, zoptymalizowane pod kątem wydajności na komputerach Copilot+ PC i wymagające minimalnej konfiguracji.

#### Podstawowe kategorie interfejsów API

**Model językowy Phi Silica**
- Niewielki, ale potężny model językowy do generowania tekstu i rozumowania
- Zoptymalizowany pod kątem wnioskowania w czasie rzeczywistym przy minimalnym zużyciu energii
- Obsługa niestandardowego dostrajania za pomocą technik LoRA
- Integracja z semantycznym wyszukiwaniem i pobieraniem informacji w systemie Windows

**Interfejsy API widzenia komputerowego**
- **Rozpoznawanie tekstu (OCR)**: Wyodrębniaj tekst z obrazów z wysoką dokładnością
- **Zwiększanie rozdzielczości obrazów**: Zwiększaj rozdzielczość obrazów za pomocą lokalnych modeli AI
- **Segmentacja obrazów**: Identyfikuj i wyodrębniaj określone obiekty z obrazów
- **Opisywanie obrazów**: Generuj szczegółowe opisy tekstowe treści wizualnych
- **Usuwanie obiektów**: Usuwaj niepożądane obiekty z obrazów za pomocą uzupełniania obrazu wspomaganego przez AI

**Możliwości multimodalne**
- **Integracja wizji i języka**: Łącz rozumienie tekstu i obrazów
- **Wyszukiwanie semantyczne**: Umożliwiaj wyszukiwanie treści multimedialnych za pomocą zapytań w języku naturalnym
- **Pobieranie informacji**: Twórz inteligentne funkcje wyszukiwania wykorzystujące dane lokalne

### 2. Foundry Local

Foundry Local zapewnia deweloperom szybki dostęp do gotowych do użycia modeli językowych typu open source na układach Windows, umożliwiając przeglądanie, testowanie, interakcję i wdrażanie modeli w aplikacjach lokalnych.

#### Przykładowe aplikacje Foundry Local

Repozytorium [Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) udostępnia kompleksowe przykłady dla wielu języków programowania i struktur, demonstrujące różne wzorce integracji i przypadki użycia.

| Przykład | Język/Struktura | Obszar zastosowania | Najważniejsze funkcje |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Implementacja RAG | Integracja z Semantic Kernel, magazyn wektorów Qdrant, osadzenia JINA, pozyskiwanie dokumentów, czat strumieniowy |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Aplikacja czatu na komputery | Czat wieloplatformowy, przełączanie między modelami lokalnymi/i chmurowymi, integracja z OpenAI SDK, strumieniowanie w czasie rzeczywistym |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Podstawowa integracja | Proste użycie SDK, inicjowanie modelu, podstawowe funkcje czatu |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Podstawowa integracja | Użycie Python SDK, odpowiedzi strumieniowe, interfejs API zgodny z OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Integracja systemowa | Niskopoziomowe użycie SDK, operacje asynchroniczne, klient HTTP reqwest |

#### Kategorie przykładów według przypadków użycia

**RAG (Generowanie wspomagane wyszukiwaniem)**
- **dotNET/rag**: Kompletna implementacja RAG z użyciem Semantic Kernel, wektorowej bazy danych Qdrant i osadzeń JINA
- **Architektura**: Pozyskiwanie dokumentów → Podział tekstu na fragmenty → Osadzenia wektorowe → Wyszukiwanie podobieństwa → Odpowiedzi uwzględniające kontekst
- **Technologie**: Microsoft.SemanticKernel, Qdrant.Client, osadzenia BERT ONNX, strumieniowe generowanie odpowiedzi czatu

**Aplikacje klasyczne**
- **electron/foundry-chat**: Gotowa do wdrożenia aplikacja czatu z przełączaniem między modelami lokalnymi/i chmurowymi
- **Funkcje**: Wybór modelu, odpowiedzi strumieniowe, obsługa błędów, wdrażanie wieloplatformowe
- **Architektura**: Proces główny Electron, komunikacja IPC, bezpieczne skrypty preload

**Przykłady integracji SDK**
- **JavaScript (Node.js)**: Podstawowa interakcja z modelem i odpowiedzi strumieniowe
- **Python**: Użycie interfejsu API zgodnego z OpenAI z asynchronicznym strumieniowaniem
- **Rust**: Niskopoziomowa integracja z reqwest i tokio na potrzeby operacji asynchronicznych

#### Wymagania wstępne dotyczące przykładów Foundry Local

**Wymagania systemowe:**
- Windows 11 z zainstalowanym Foundry Local
- Node.js v16+ dla przykładów JavaScript/przykładów Electron
- .NET 8.0+ dla przykładów C# przykładów
- Python 3.10+ dla przykładów Python
- Rust 1.70+ dla przykładów Rust

**Instalacja:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Konfiguracja właściwa dla przykładów

**Przykład RAG w dotNET:**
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

**Przykład czatu Electron:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Przykłady Rust:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Najważniejsze funkcje

**Katalog modeli**
- Obszerna kolekcja wstępnie zoptymalizowanych modeli open source
- Modele zoptymalizowane pod kątem procesorów CPU, GPU i NPU, gotowe do natychmiastowego wdrożenia
- Obsługa popularnych rodzin modeli, w tym Llama, Mistral, Phi, oraz wyspecjalizowanych modeli dziedzinowych

**Integracja z CLI**
- Interfejs wiersza poleceń do zarządzania modelami i ich wdrażania
- Zautomatyzowane procesy optymalizacji i kwantyzacji
- Integracja z popularnymi środowiskami programistycznymi i potokami CI/CD

**Wdrażanie lokalne**
- Pełna praca offline bez zależności od chmury
- Obsługa niestandardowych formatów i konfiguracji modeli
- Wydajne udostępnianie modeli z automatyczną optymalizacją sprzętową

### 3. Windows ML

Windows ML pełni funkcję podstawowej platformy AI i zintegrowanego środowiska wykonawczego wnioskowania w systemie Windows, umożliwiając deweloperom wydajne wdrażanie niestandardowych modeli w rozbudowanym ekosystemie sprzętowym Windows.

#### Zalety architektury

**Uniwersalna obsługa sprzętu**
- Automatyczna optymalizacja dla układów AMD, Intel, NVIDIA i Qualcomm
- Obsługa wykonywania na CPU, GPU i NPU z przezroczystym przełączaniem
- Abstrakcja sprzętu eliminująca konieczność optymalizacji specyficznej dla platformy

**Elastyczność modeli**
- Obsługa formatu modelu ONNX z automatyczną konwersją z popularnych platform
- Wdrażanie niestandardowych modeli z wydajnością klasy produkcyjnej
- Integracja z istniejącymi architekturami aplikacji Windows

**Integracja z rozwiązaniami dla przedsiębiorstw**
- Zgodność z mechanizmami zabezpieczeń i zgodności systemu Windows
- Obsługa narzędzi do wdrażania i zarządzania w przedsiębiorstwie
- Integracja z systemami zarządzania urządzeniami i monitorowania Windows

## Przepływ pracy programistycznej

### Faza 1: Konfiguracja środowiska i narzędzi

**Przygotowanie środowiska programistycznego**
1. Zainstaluj Visual Studio 2022 z obciążeniami C++ i .NET
2. Zainstaluj Windows App SDK 1.8.1 lub nowszy
3. Skonfiguruj narzędzia CLI Windows AI Foundry
4. Skonfiguruj rozszerzenie AI Toolkit dla Visual Studio Code
5. Skonfiguruj narzędzia do profilowania i monitorowania wydajności
6. Zapewnij konfigurację kompilacji ARM64 na potrzeby optymalizacji Copilot+ PC

**Konfiguracja repozytorium przykładów**
1. Sklonuj repozytorium [Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Przejdź do `Samples/WindowsAIFoundry/cs-winui` z przykładami interfejsów API Windows AI
3. Przejdź do `Samples/WindowsML` z obszernymi przykładami Windows ML
4. Zapoznaj się z [wymaganiami kompilacji](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) dla platform docelowych

**Poznaj AI Dev Gallery**
- Poznaj przykładowe aplikacje i implementacje referencyjne
- Testuj interfejsy API Windows AI za pomocą interaktywnych demonstracji
- Zapoznaj się z kodem źródłowym, aby poznać dobre praktyki i wzorce
- Wybierz przykłady odpowiednie dla konkretnego zastosowania

### Faza 2: Wybór i integracja modelu

**Analiza wymagań**
- Określ wymagania funkcjonalne dotyczące możliwości AI
- Ustal ograniczenia wydajności i cele optymalizacji
- Oceń wymagania dotyczące prywatności i bezpieczeństwa
- Zaplanuj architekturę wdrożenia i strategie skalowania

**Ocena modeli**
- Użyj Foundry Local, aby przetestować modele open source pod kątem danego zastosowania
- Porównaj interfejsy API Windows AI z wymaganiami niestandardowych modeli
- Oceń kompromisy między rozmiarem modelu, dokładnością i szybkością wnioskowania
- Przygotuj prototypy podejść do integracji z wybranymi modelami

### Faza 3: Tworzenie aplikacji

**Integracja podstawowa**
- Zaimplementuj integrację z interfejsami API Windows AI i właściwą obsługę błędów
- Zaprojektuj interfejsy użytkownika uwzględniające przepływy pracy przetwarzania AI
- Zaimplementuj strategie buforowania i optymalizacji wnioskowania modelu
- Dodaj telemetrię i monitorowanie wydajności operacji AI

**Testowanie i weryfikacja**
- Testuj aplikacje w różnych konfiguracjach sprzętowych Windows
- Weryfikuj wskaźniki wydajności przy różnych poziomach obciążenia
- Zaimplementuj zautomatyzowane testy niezawodności funkcji AI
- Przeprowadź testy użyteczności funkcji wspieranych przez AI

### Faza 4: Optymalizacja i wdrażanie

**Optymalizacja wydajności**
- Profiluj wydajność aplikacji na docelowych konfiguracjach sprzętowych
- Zoptymalizuj użycie pamięci i strategie ładowania modeli
- Zaimplementuj adaptacyjne działanie zależne od dostępnych możliwości sprzętu
- Dostosuj środowisko użytkownika do różnych scenariuszy wydajności

**Wdrażanie produkcyjne**
- Spakuj aplikacje wraz z wymaganymi modelami AI
- Zaimplementuj mechanizmy aktualizacji modeli i logiki aplikacji
- Skonfiguruj monitorowanie i analitykę w środowiskach produkcyjnych
- Zaplanuj strategie wdrażania dla przedsiębiorstw i użytkowników indywidualnych

## Praktyczne przykłady implementacji

### Przykład 1: Aplikacja do inteligentnego przetwarzania dokumentów

Utwórz aplikację Windows, która przetwarza dokumenty z wykorzystaniem wielu funkcji AI:

**Wykorzystane technologie:**
- Phi Silica do podsumowywania dokumentów i odpowiadania na pytania
- Interfejsy API OCR do wyodrębniania tekstu ze zeskanowanych dokumentów
- Interfejsy API opisywania obrazów do analizy wykresów i diagramów
- Niestandardowe modele ONNX do klasyfikacji dokumentów

**Podejście do implementacji:**
- Zaprojektuj modułową architekturę z wymiennymi komponentami AI
- Zaimplementuj przetwarzanie asynchroniczne dużych partii dokumentów
- Dodaj wskaźniki postępu i możliwość anulowania długotrwałych operacji
- Zapewnij działanie offline przy przetwarzaniu poufnych dokumentów

### Przykład 2: System zarządzania zapasami w handlu detalicznym

Utwórz system zarządzania zapasami oparty na AI dla handlu detalicznego:

**Wykorzystane technologie:**
- Segmentacja obrazów do identyfikacji produktów
- Niestandardowe modele wizyjne do klasyfikacji marek i kategorii
- Wdrażanie wyspecjalizowanych modeli językowych dla handlu detalicznego za pomocą Foundry Local
- Integracja z istniejącymi systemami POS i zarządzania zapasami

**Podejście do implementacji:**
- Zintegruj kamerę do skanowania produktów w czasie rzeczywistym
- Zaimplementuj rozpoznawanie kodów kreskowych i produktów na podstawie obrazu
- Dodaj zapytania dotyczące zapasów w języku naturalnym, wykorzystujące lokalne modele językowe
- Zaprojektuj skalowalną architekturę do wdrożeń w wielu sklepach

### Przykład 3: Asystent dokumentacji medycznej

Opracuj narzędzie do dokumentacji medycznej chroniące prywatność:

**Wykorzystane technologie:**
- Phi Silica do tworzenia notatek medycznych i wspomagania decyzji klinicznych
- OCR do digitalizacji odręcznych dokumentacji medycznych
- Niestandardowe medyczne modele językowe wdrażane za pomocą Windows ML
- Lokalny magazyn wektorowy do wyszukiwania informacji medycznych

**Podejście do implementacji:**
- Zapewnij pełne działanie offline w celu ochrony prywatności pacjentów
- Zaimplementuj weryfikację i podpowiadanie terminologii medycznej
- Dodaj rejestrowanie audytowe na potrzeby zgodności z przepisami
- Zaprojektuj integrację z istniejącymi systemami elektronicznej dokumentacji medycznej

## Strategie optymalizacji wydajności

### Programowanie uwzględniające sprzęt

**Optymalizacja NPU**
- Zaprojektuj aplikacje wykorzystujące możliwości NPU w komputerach Copilot+ PC
- Zaimplementuj płynne przejście awaryjne na GPU/i CPU na urządzeniach bez NPU
- Zoptymalizuj formaty modeli pod kątem przyspieszenia specyficznego dla NPU
- Monitoruj wykorzystanie NPU i parametry termiczne

**Zarządzanie pamięcią**
- Zaimplementuj wydajne strategie ładowania i buforowania modeli
- Używaj mapowania pamięci dla dużych modeli, aby skrócić czas uruchamiania
- Projektuj aplikacje oszczędnie gospodarujące pamięcią na urządzenia z ograniczonymi zasobami
- Zaimplementuj kwantyzację modeli w celu optymalizacji pamięci

**Efektywność energetyczna**
- Optymalizuj operacje AI, aby minimalizować zużycie energii
- Dostosuj przetwarzanie do stanu baterii
- Zaprojektuj wydajne przetwarzanie w tle dla ciągłych operacji AI
- Korzystaj z narzędzi do profilowania mocy, aby optymalizować zużycie energii

### Kwestie skalowalności

**Wielowątkowość**
- Projektuj bezpieczne wątkowo operacje AI do przetwarzania współbieżnego
- Zaimplementuj wydajny podział zadań między dostępne rdzenie
- Stosuj wzorce/async i await do nieblokujących operacji AI
- Zaplanuj optymalizację puli wątków dla różnych konfiguracji sprzętowych

**Strategie buforowania**
- Zaimplementuj inteligentne buforowanie często używanych operacji AI
- Zaprojektuj strategie unieważniania pamięci podręcznej przy aktualizacjach modeli
- Stosuj trwałe buforowanie kosztownych operacji przetwarzania wstępnego
- Zaimplementuj rozproszone buforowanie dla scenariuszy wielu użytkowników

## Najlepsze praktyki w zakresie bezpieczeństwa i prywatności

### Ochrona danych

**Przetwarzanie lokalne**
- Dopilnuj, aby wrażliwe dane nigdy nie opuszczały urządzenia lokalnego
- Zaimplementuj bezpieczne przechowywanie modeli AI i danych tymczasowych
- Korzystaj z funkcji zabezpieczeń Windows do izolowania aplikacji
- Szyfruj przechowywane modele i pośrednie wyniki przetwarzania

**Bezpieczeństwo modeli**
- Weryfikuj integralność modeli przed ich załadowaniem i wykonaniem
- Zaimplementuj bezpieczne mechanizmy aktualizacji modeli
- Korzystaj z podpisanych modeli, aby zapobiegać manipulacjom
- Zastosuj kontrolę dostępu do plików modeli i konfiguracji

### Kwestie zgodności

**Zgodność z przepisami**
- Projektuj aplikacje zgodne z RODO, HIPAA i innymi wymogami regulacyjnymi
- Zaimplementuj rejestrowanie audytowe procesów podejmowania decyzji przez AI
- Zapewnij funkcje przejrzystości wyników generowanych przez AI
- Umożliw użytkownikom kontrolę nad przetwarzaniem danych przez AI

**Bezpieczeństwo przedsiębiorstwa**
- Zintegruj z firmowymi zasadami zabezpieczeń Windows
- Obsłuż zarządzane wdrażanie za pomocą narzędzi do zarządzania w przedsiębiorstwie
- Zaimplementuj kontrolę dostępu opartą na rolach do funkcji AI
- Zapewnij administratorom możliwość kontrolowania funkcji AI

## Rozwiązywanie problemów i debugowanie

### Typowe wyzwania programistyczne

**Problemy z konfiguracją kompilacji**
- Upewnij się, że przykłady interfejsów API Windows AI są skonfigurowane dla platformy ARM64
- Sprawdź zgodność wersji Windows App SDK (Wymagana wersja 1.8.1 lub nowsza)
- Sprawdź, czy tożsamość pakietu jest prawidłowo skonfigurowana (wymagana dla interfejsów API Windows AI)
- Upewnij się, że narzędzia kompilacji obsługują docelową wersję platformy

**Problemy z ładowaniem modeli**
- Zweryfikuj zgodność modelu ONNX z Windows ML
- Sprawdź integralność pliku modelu i wymagania dotyczące jego formatu
- Zweryfikuj wymagania dotyczące możliwości sprzętu dla konkretnych modeli
- Diagnozuj problemy z przydzielaniem pamięci podczas ładowania modelu
- Upewnij się, że dostawca wykonawczy jest zarejestrowany na potrzeby akceleracji sprzętowej

**Kwestie trybu wdrażania**
- **Tryb samodzielny**: W pełni obsługiwany, ale powoduje zwiększenie rozmiaru wdrożenia
- **Tryb zależny od platformy**: Mniejszy rozmiar, ale wymaga współdzielonego środowiska wykonawczego
- **Aplikacje niespakowane**: Nie są już obsługiwane przez interfejsy API Windows AI
- Użyj `dotnet run -p:Platform=ARM64 -p:SelfContained=true` do samodzielnego wdrożenia ARM64

**Problemy z wydajnością**
- Profiluj wydajność aplikacji na różnych konfiguracjach sprzętowych
- Wykrywaj wąskie gardła w potokach przetwarzania AI
- Optymalizuj operacje wstępnego i końcowego przetwarzania danych
- Zaimplementuj monitorowanie wydajności i alerty

**Trudności z integracją**
- Diagnozuj problemy z integracją interfejsów API, stosując właściwą obsługę błędów
- Weryfikuj formaty danych wejściowych i wymagania dotyczące ich wstępnego przetwarzania
- Dokładnie testuj przypadki brzegowe i warunki błędów
- Zaimplementuj kompleksowe rejestrowanie, aby diagnozować problemy produkcyjne

### Narzędzia i techniki debugowania

**Integracja z Visual Studio**
- Użyj debugera AI Toolkit do analizy wykonywania modeli
- Zaimplementuj profilowanie wydajności operacji AI
- Debuguj asynchroniczne operacje AI, stosując właściwą obsługę wyjątków
- Korzystaj z narzędzi do profilowania pamięci w celu optymalizacji

**Narzędzia Windows AI Foundry**
- Wykorzystaj CLI Foundry Local do testowania i weryfikowania modeli
- Użyj narzędzi do testowania interfejsów API Windows AI w celu weryfikacji integracji
- Zaimplementuj niestandardowe rejestrowanie do monitorowania operacji AI
- Utwórz zautomatyzowane testy niezawodności funkcji AI

## Przygotowanie aplikacji na przyszłość

### Nowe technologie

**Sprzęt nowej generacji**
- Projektuj aplikacje wykorzystujące przyszłe możliwości NPU
- Przygotuj się na większe i bardziej złożone modele
- Zaimplementuj adaptacyjne architektury dostosowujące się do rozwoju sprzętu
- Rozważ algorytmy gotowe na komputery kwantowe, aby zapewnić przyszłą zgodność

**Zaawansowane możliwości AI**
- Przygotuj się na integrację multimodalnej AI z obsługą większej liczby typów danych
- Zaplanuj współpracę AI w czasie rzeczywistym między wieloma urządzeniami
- Projektuj z myślą o możliwościach uczenia federacyjnego
- Rozważ hybrydowe architektury inteligencji brzegowej i chmurowej

### Ciągłe uczenie i adaptacja

**Aktualizacje modeli**
- Zaimplementuj płynne mechanizmy aktualizacji modeli
- Projektuj aplikacje dostosowujące się do ulepszonych możliwości modeli
- Zaplanuj zgodność wsteczną z istniejącymi modelami
- Zaimplementuj testy/A/B służące do oceny wydajności modeli

**Rozwój funkcji**
- Projektuj modułowe architektury umożliwiające dodawanie nowych możliwości AI
- Zaplanuj integrację z nowymi interfejsami API Windows AI
- Zaimplementuj przełączniki funkcji umożliwiające stopniowe udostępnianie możliwości
- Projektuj interfejsy użytkownika dostosowujące się do ulepszonych funkcji AI

## Podsumowanie

Tworzenie rozwiązań Edge AI dla Windows łączy zaawansowane możliwości AI z solidną, bezpieczną i skalowalną platformą Windows. Opanowanie ekosystemu Windows AI Foundry pozwala deweloperom tworzyć inteligentne aplikacje zapewniające wyjątkowe wrażenia użytkownika przy jednoczesnym zachowaniu najwyższych standardów prywatności, bezpieczeństwa i wydajności.

Połączenie interfejsów API Windows AI, Foundry Local i Windows ML zapewnia niezrównane podstawy do tworzenia nowej generacji inteligentnych aplikacji Windows. Wraz z rozwojem AI platforma Windows gwarantuje, że aplikacje będą nadążać za nowymi technologiami, zachowując zgodność i wydajność w zróżnicowanym ekosystemie sprzętowym Windows.

Niezależnie od tego, czy tworzysz aplikacje konsumenckie, rozwiązania dla przedsiębiorstw czy wyspecjalizowane narzędzia branżowe, programowanie Edge AI dla Windows umożliwia tworzenie inteligentnych, responsywnych i głęboko zintegrowanych rozwiązań, które w pełni wykorzystują możliwości nowoczesnych urządzeń Windows.

## Dodatkowe zasoby

### Dokumentacja i materiały edukacyjne
- [Dokumentacja Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Dokumentacja referencyjna interfejsów API Windows AI](https://learn.microsoft.com/windows/ai/apis/)
- [Pierwsze kroki w tworzeniu aplikacji z interfejsami API Windows AI](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Pierwsze kroki z Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Omówienie Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Wymagania systemowe Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Konfiguracja środowiska programistycznego Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Repozytoria przykładów i kod
- [Windows App SDK Samples — Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples — Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Przykłady wnioskowania ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Repozytorium Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)

### Narzędzia programistyczne
- [AI Toolkit dla Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Przykłady Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Narzędzia do konwersji modeli](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Pomoc techniczna
- [Dokumentacja Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Dokumentacja ONNX Runtime](https://onnxruntime.ai/docs/)
- [Dokumentacja Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Zgłaszanie problemów — Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Społeczność i pomoc techniczna
- [Społeczność deweloperów Windows](https://developer.microsoft.com/en-us/windows/)
- [Blog Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Szkolenia AI w Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Ten przewodnik będzie rozwijany wraz z szybko zmieniającym się ekosystemem Windows AI. Regularne aktualizacje zapewniają zgodność z najnowszymi możliwościami platformy i najlepszymi praktykami programistycznymi.*

[08. Praktyczne zastosowanie Microsoft Foundry Local — kompletny zestaw narzędzi dla deweloperów](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->