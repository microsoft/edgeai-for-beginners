# Rozdział 07: Przykłady EdgeAI

Edge AI łączy sztuczną inteligencję z przetwarzaniem brzegowym, umożliwiając inteligentne przetwarzanie bezpośrednio na urządzeniach, bez konieczności korzystania z chmury. W tym rozdziale omówiono pięć różnych implementacji EdgeAI wykorzystujących różne platformy i środowiska, ukazujących wszechstronność i możliwości uruchamiania modeli AI na brzegu sieci.

## 1. EdgeAI na NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano to przełomowe, przystępne cenowo urządzenie do obliczeń brzegowych AI, zapewniające wydajność do 67 TOPS w kompaktowej obudowie wielkości karty kredytowej. Ta wydajna platforma brzegowego AI upowszechnia tworzenie generatywnej AI, czyniąc je dostępnym dla hobbystów, studentów i zawodowych programistów.

### Najważniejsze funkcje
- Zapewnia wydajność do 67 TOPS w obliczeniach AI — o 1,7 raza większą niż poprzednik
- 1024 rdzenie CUDA i do 32 rdzeni Tensor do przetwarzania AI
- 6-rdzeniowy 64-bitowy procesor Arm Cortex-A78AE v8.2 o maksymalnej częstotliwości 1,5 GHz
- W cenie zaledwie $249, zapewniając programistom, studentom i twórcom najbardziej przystępną cenowo i dostępną platformę

### Zastosowania
Jetson Orin Nano świetnie sprawdza się przy uruchamianiu nowoczesnych generatywnych modeli AI, w tym transformerów wizyjnych, dużych modeli językowych i modeli wizyjno-językowych. Urządzenie zaprojektowano specjalnie z myślą o zastosowaniach GenAI, a teraz można uruchamiać kilka LLM-ów na urządzeniu mieszczącym się w dłoni. Popularne zastosowania obejmują robotykę wspieraną przez AI, inteligentne drony i kamery oraz autonomiczne urządzenia brzegowe.

**Dowiedz się więcej**: [Superkomputer NVIDIA Jetson Orin Nano: kolejny przełom w EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI w aplikacjach mobilnych z .NET MAUI i ONNX Runtime GenAI

To rozwiązanie pokazuje, jak zintegrować generatywną AI i duże modele językowe (LLM-y) z aplikacjami mobilnymi wieloplatformowymi przy użyciu .NET MAUI (wieloplatformowego interfejsu aplikacji) i ONNX Runtime GenAI. Takie podejście umożliwia programistom .NET tworzenie zaawansowanych aplikacji mobilnych opartych na AI, które działają natywnie na urządzeniach z Androidem i iOS.

### Najważniejsze funkcje
- Oparte na platformie .NET MAUI, zapewniającej wspólną bazę kodu dla aplikacji na Androida i iOS
- Integracja z ONNX Runtime GenAI umożliwia uruchamianie generatywnych modeli AI bezpośrednio na urządzeniach mobilnych
- Obsługa różnych akceleratorów sprzętowych dostosowanych do urządzeń mobilnych, w tym CPU, GPU i wyspecjalizowanych mobilnych procesorów AI
- Optymalizacje specyficzne dla platform, takie jak CoreML dla iOS i NNAPI dla Androida, dostępne za pośrednictwem ONNX Runtime
- Implementuje cały cykl generatywnej AI, obejmujący przetwarzanie wstępne i końcowe, wnioskowanie, przetwarzanie logits, wyszukiwanie i próbkowanie oraz zarządzanie pamięcią podręczną KV

### Korzyści dla programistów
Podejście oparte na .NET MAUI pozwala programistom wykorzystać dotychczasową wiedzę z zakresu C# i .NET podczas tworzenia wieloplatformowych aplikacji AI. Środowisko ONNX Runtime GenAI obsługuje wiele architektur modeli, w tym Llama, Mistral, Phi, Gemma i wiele innych. Zoptymalizowane jądra ARM64 przyspieszają mnożenie macierzy z kwantyzacją INT4, zapewniając wydajne działanie na sprzęcie mobilnym i zachowując znajome środowisko programistyczne .NET.

### Przypadki użycia
To rozwiązanie jest idealne dla programistów, którzy chcą tworzyć aplikacje mobilne oparte na AI z wykorzystaniem technologii .NET, w tym inteligentne chatboty, aplikacje do rozpoznawania obrazów, narzędzia do tłumaczenia języków i spersonalizowane systemy rekomendacji, działające w całości na urządzeniu, co zwiększa prywatność i umożliwia pracę w trybie offline.

**Dowiedz się więcej**: [Przykład .NET MAUI z ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI na platformie Azure z silnikiem małych modeli językowych

Rozwiązanie EdgeAI firmy Microsoft oparte na platformie Azure koncentruje się na wydajnym wdrażaniu małych modeli językowych (SLM-ów) w hybrydowych środowiskach chmurowo-brzegowych. Takie podejście wypełnia lukę między usługami AI działającymi na skalę chmury a wymaganiami wdrożeń brzegowych.

### Zalety architektury
- Bezproblemowa integracja z usługami Azure AI
- Uruchamianie SLM-ów/LLM-ów i modeli multimodalnych na urządzeniu oraz w chmurze za pomocą ONNX Runtime
- Optymalizacja pod kątem wdrożeń w skali przedsiębiorstwa
- Obsługa ciągłych aktualizacji i zarządzania modelami

### Przypadki użycia
Implementacja Azure EdgeAI sprawdza się w scenariuszach wymagających wdrożeń AI klasy korporacyjnej z funkcjami zarządzania w chmurze. Obejmuje to inteligentne przetwarzanie dokumentów, analitykę w czasie rzeczywistym i hybrydowe przepływy pracy AI wykorzystujące zasoby obliczeniowe zarówno chmury, jak i brzegu sieci.

**Dowiedz się więcej**: [Silnik Azure EdgeAI SLM](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI z Windows ML](./windowdeveloper.md)

Windows ML to nowoczesne środowisko uruchomieniowe firmy Microsoft, zoptymalizowane pod kątem wydajnego wnioskowania na modelach na urządzeniu i uproszczonego wdrażania; stanowi ono podstawę Windows AI Foundry. Platforma umożliwia programistom tworzenie aplikacji Windows opartych na AI, które wykorzystują pełnię możliwości sprzętu komputerowego.

### Możliwości platformy
- Działa na wszystkich komputerach z systemem Windows 11 w wersji 24H2 (kompilacja 26100) lub nowszej
- Działa na wszystkich komputerach z procesorami x64 i ARM64, również tych bez układów NPU lub GPU
- Umożliwia programistom korzystanie z własnych modeli i ich wydajne wdrażanie w ekosystemie partnerów sprzętowych, w tym AMD, Intel, NVIDIA i Qualcomm, obejmującym procesory CPU, GPU i NPU
- Dzięki interfejsom API infrastruktury programiści nie muszą już tworzyć wielu wersji aplikacji dla różnych układów krzemowych

### Korzyści dla programistów
Windows ML ukrywa złożoność sprzętu i dostawców wykonawczych, dzięki czemu możesz skupić się na pisaniu kodu. Ponadto Windows ML aktualizuje się automatycznie, aby obsługiwać najnowsze układy NPU, GPU i CPU zaraz po ich wprowadzeniu. Platforma zapewnia ujednolicone środowisko tworzenia AI dla zróżnicowanego ekosystemu sprzętowego Windows.

**Dowiedz się więcej**: 
- [Przegląd Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Przewodnik tworzenia rozwiązań Windows EdgeAI](./windowdeveloper.md) - Kompleksowy przewodnik po tworzeniu rozwiązań Windows Edge AI

## [5. EdgeAI z aplikacjami Foundry Local](./foundrylocal.md)

Foundry Local umożliwia programistom systemów Windows i Mac tworzenie aplikacji opartych na generowaniu wspomaganym wyszukiwaniem (RAG) z wykorzystaniem lokalnych zasobów w .NET, łącząc lokalne modele językowe z możliwościami wyszukiwania semantycznego. Takie podejście zapewnia rozwiązania AI skoncentrowane na prywatności, działające w całości w lokalnej infrastrukturze.

### Architektura techniczna
- Łączy model językowy Phi, lokalne osadzenia i Semantic Kernel, aby utworzyć scenariusz RAG
- Wykorzystuje osadzenia jako wektory (tablice) wartości zmiennoprzecinkowych reprezentujących treść i jej znaczenie semantyczne
- Semantic Kernel pełni rolę głównego koordynatora, integrując Phi i Smart Components w celu utworzenia płynnego potoku RAG
- Obsługa lokalnych wektorowych baz danych, w tym SQLite i Qdrant

### Korzyści z implementacji
RAG, czyli generowanie wspomagane wyszukiwaniem, to po prostu wymyślny sposób powiedzenia „wyszukaj kilka informacji i umieść je w prompcie”. Ta lokalna implementacja zapewnia prywatność danych, a jednocześnie generuje inteligentne odpowiedzi oparte na niestandardowych bazach wiedzy. Podejście to jest szczególnie przydatne w przedsiębiorstwach wymagających suwerenności danych i możliwości pracy offline.

**Dowiedz się więcej**: 
- [Foundry Local](./foundrylocal.md)
- [Przykłady RAG dla Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local udostępnia zgodny z OpenAI serwer REST oparty na ONNX Runtime, który umożliwia lokalne uruchamianie modeli w systemie Windows. Poniżej znajduje się krótkie, zweryfikowane podsumowanie; pełne informacje można znaleźć w oficjalnej dokumentacji.

- Pierwsze kroki: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architektura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Dokumentacja CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Pełny przewodnik dla Windows w tym repozytorium: [foundrylocal.md](./foundrylocal.md)

Instalacja lub aktualizacja w systemie Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Przegląd kategorii CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Uruchom model i poznaj dynamiczny punkt końcowy:
```cmd
foundry run qwen3-0.6b
foundry server status
```

W przykładzie Windows Foundry Local v2.5.0 `qwen3-0.6b` to alias CLI. Dostępność modeli i wariantów może zależeć od urządzenia docelowego; szczegóły znajdziesz w [przewodniku Foundry Local](./foundrylocal.md) zawierającym informacje o katalogu.

Szybki test REST wyświetlający listę modeli (zastąp PORT wartością ze statusu):
```cmd
curl -s http://localhost:PORT/v1/models
```

Wskazówki:
- Integracja z SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Użyj własnego modelu (kompiluj): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Zasoby dla programistów Windows EdgeAI

Dla programistów tworzących rozwiązania specjalnie na platformę Windows przygotowaliśmy kompleksowy przewodnik obejmujący cały ekosystem Windows EdgeAI. Zawiera on szczegółowe informacje o Windows AI Foundry, w tym interfejsach API, narzędziach i najlepszych praktykach tworzenia rozwiązań EdgeAI w systemie Windows.

### Platforma Windows AI Foundry
Platforma Windows AI Foundry udostępnia kompleksowy zestaw narzędzi i interfejsów API zaprojektowanych specjalnie do tworzenia rozwiązań Edge AI na urządzeniach z systemem Windows. Obejmuje to wyspecjalizowaną obsługę sprzętu z akceleracją NPU, integrację z Windows ML i techniki optymalizacji specyficzne dla platformy.

**Kompleksowy przewodnik**: [Przewodnik tworzenia rozwiązań Windows EdgeAI](./windowdeveloper.md)

Przewodnik obejmuje:
- przegląd platformy Windows AI Foundry i jej składników
- interfejs API Phi Silica do wydajnego wnioskowania na sprzęcie NPU
- interfejsy API widzenia komputerowego do przetwarzania obrazów i OCR
- integrację i optymalizację środowiska uruchomieniowego Windows ML
- interfejs CLI Foundry Local do lokalnego programowania i testowania
- strategie optymalizacji sprzętu dla urządzeń z systemem Windows
- praktyczne przykłady implementacji i najlepsze praktyki

### [AI Toolkit do tworzenia rozwiązań Edge AI](./aitoolkit.md)
Programistom korzystającym z Visual Studio Code rozszerzenie AI Toolkit udostępnia kompleksowe środowisko programistyczne zaprojektowane specjalnie do tworzenia, testowania i wdrażania aplikacji Edge AI. Zestaw narzędzi usprawnia cały proces tworzenia rozwiązań Edge AI w VS Code.

**Przewodnik dla programistów**: [AI Toolkit do tworzenia rozwiązań Edge AI](./aitoolkit.md)

Przewodnik AI Toolkit obejmuje:
- wyszukiwanie i wybór modeli do wdrożeń brzegowych
- przepływy pracy związane z lokalnym testowaniem i optymalizacją
- integrację ONNX i Ollama z modelami brzegowymi
- techniki konwersji i kwantyzacji modeli
- tworzenie agentów na potrzeby scenariuszy brzegowych
- ocenę i monitorowanie wydajności
- przygotowanie do wdrożenia i najlepsze praktyki

## Podsumowanie

Te pięć implementacji EdgeAI pokazuje dojrzałość i różnorodność dostępnych obecnie rozwiązań brzegowej sztucznej inteligencji. Od urządzeń brzegowych z akceleracją sprzętową, takich jak Jetson Orin Nano, po środowiska programowe, takie jak ONNX Runtime GenAI i Windows ML — programiści mają niespotykanie szeroki wybór możliwości wdrażania inteligentnych aplikacji na brzegu sieci. 

Wspólnym mianownikiem wszystkich tych platform jest upowszechnianie możliwości AI, dzięki któremu zaawansowane uczenie maszynowe staje się dostępne dla programistów o różnym poziomie umiejętności i w różnych zastosowaniach. Niezależnie od tego, czy tworzysz aplikacje mobilne, oprogramowanie komputerowe czy systemy wbudowane, te rozwiązania EdgeAI stanowią podstawę nowej generacji inteligentnych aplikacji, które działają wydajnie i z poszanowaniem prywatności na brzegu sieci.

Każda platforma oferuje wyjątkowe zalety: Jetson Orin Nano do obliczeń brzegowych z akceleracją sprzętową, ONNX Runtime GenAI do wieloplatformowego tworzenia aplikacji mobilnych, Azure EdgeAI do integracji środowisk chmurowych i brzegowych w przedsiębiorstwach, Windows ML do tworzenia natywnych aplikacji dla systemu Windows oraz Foundry Local do implementacji RAG z naciskiem na prywatność. Razem tworzą kompleksowy ekosystem do tworzenia rozwiązań EdgeAI.

[Dalej: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->